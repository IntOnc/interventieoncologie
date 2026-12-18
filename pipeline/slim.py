#!/usr/bin/env python3
"""Slim: de laag die van opslag een database maakt. Geen netwerk, geen taalmodel.

Draait als GitHub Action na elke nachtelijke ophaalronde en na elke wijziging van
content.json. Leest content.json, data/bronnen/* en pipeline/gezien.json en schrijft:

  data/controle.json        zelfcontrole: staat elk getal op de site in het abstract van
                            de bron, zijn de Nederlandse en Engelse getallen gelijk,
                            welke kaarten verouderen.
  data/uitkomsten.json      elk resultaat op een kaart als record: kaart, bron, soort
                            uitkomst, tijdstip, getallen, studiegrootte, geverifieerd.
  data/netwerk.json         het bewijsnetwerk: publicatie <-> kaart <-> resultaatregel,
                            trial <-> publicatie, richtlijn -> publicaties waarop hij steunt,
                            en welke site-publicaties elkaar citeren.
  data/leerstatistiek.json  per tijdschrift, groep, route en afwijsreden: hoeveel is
                            beoordeeld en opgenomen. De ophaalronde weegt hiermee.
  data/taken.json           de takenlijst voor de rondes, belangrijkste eerst, gevuld
                            door gebeurtenissen (trial gewijzigd, richtlijn gewijzigd,
                            sterk verbonden nieuwe publicatie, getal niet te herleiden).

Gebruik: python3 pipeline/slim.py
"""
import hashlib, json, os, re, sys
from collections import Counter, defaultdict
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
BRON = os.path.join(DATA, 'bronnen')
VANDAAG = date.today()
TALEN = ('nl', 'en')


def lees(pad, standaard):
    try:
        with open(pad, encoding='utf-8') as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return standaard


def schrijf(naam, obj):
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, naam), 'w', encoding='utf-8') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)


def sleutel(url):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', (url or '').lower()).rstrip('/')


def doi_uit(url):
    m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url or '')
    return m.group(1).lower().rstrip('/.') if m else None


def kaal(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t or '')).strip()


# ---------- getallen ----------
GETAL = re.compile(r'(?<![\w.,])\d+(?:[.,]\d+)*')


def norm_getal(g):
    """'4,310' en '4.310' -> '4310'; '28,5' -> '28.5'; '0,60' -> '0.6'."""
    if re.fullmatch(r'\d{1,3}(?:[.,]\d{3})+', g):
        return re.sub(r'[.,]', '', g)
    g = g.replace(',', '.')
    if g.count('.') > 1:
        return g.replace('.', '')
    if '.' in g:
        g = g.rstrip('0').rstrip('.')
    return g or '0'


def getallen(tekst, alleen_kern=False):
    """Getallen in een tekst, zonder jaartallen en zonder de bronvermelding aan het eind."""
    t = tekst or ''
    if alleen_kern:
        t = ' '.join(re.findall(r'<b>(.*?)</b>', t, flags=re.S))
    t = kaal(t)
    t = re.sub(r'\([^()]*(et al\.|\b(19|20)\d\d)\)?[^()]*\)\s*\.?\s*$', '', t)
    t = re.sub(r'\b(Y-?90|90Y|T1[ab]|cT1[ab]|CA ?19-9|I-?131|COVID-19|[A-Z]{2,}-\d+)\b', ' ', t)
    uit = []
    for m in GETAL.finditer(t):
        g = norm_getal(m.group(0))
        if re.fullmatch(r'(19[5-9]\d|20[0-3]\d)', g):
            continue
        uit.append(g)
    return uit


def in_abstract(g, abs_set, abs_floats):
    if g in abs_set:
        return True
    try:
        x = float(g)
    except ValueError:
        return False
    dec = len(g.split('.')[1]) if '.' in g else 0
    return any(round(a, dec) == x for a in abs_floats)  # afronding: 89.63 in abstract, 89.6 op de site


def abstract_getallen(tekst):
    s = {norm_getal(m.group(0)) for m in GETAL.finditer(tekst or '')}
    fl = []
    for g in s:
        try:
            fl.append(float(g))
        except ValueError:
            pass
    return s, fl


# ---------- site lezen ----------
class Site:
    def __init__(self):
        self.content = lees(os.path.join(ROOT, 'content.json'), {})
        self.auteurs = lees(os.path.join(DATA, 'auteurs.json'), {})
        self.abstracts = lees(os.path.join(BRON, 'abstracts.json'), {})
        self.pubs = {}  # sleutel -> info
        for kid, kaart in self.content.get('cards', {}).items():
            for l in ('core', 'latest', 'ongoing', 'guides'):
                nl, en = kaart.get('nl', {}).get(l, []), kaart.get('en', {}).get(l, [])
                for i, rij in enumerate(nl):
                    k = sleutel(rij[2] if len(rij) > 2 else '')
                    if not k:
                        continue
                    p = self.pubs.setdefault(k, {'titel': rij[0], 'url': rij[2], 'doi': doi_uit(rij[2]), 'kaarten': [],
                                                 'lijsten': [], 'openalex': (self.auteurs.get(k) or {}).get('openalex')})
                    if kid not in p['kaarten']:
                        p['kaarten'].append(kid)
                    p['lijsten'].append(l)
                    p.setdefault('rijen', []).append((kid, l, i, rij, en[i] if i < len(en) else None))

    def abstract(self, url):
        d = doi_uit(url)
        for k in ([d] if d else []) + ['url:' + sleutel(url)]:
            a = (self.abstracts.get(k) or {}).get('abstract')
            if a:
                return a
        m = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', url or '')
        if m:
            return (self.abstracts.get('pmid:' + m.group(1)) or {}).get('abstract')
        return None

    def eerste_auteurs(self, rij):
        """Achternamen waaronder een resultaatregel naar deze publicatie kan verwijzen."""
        namen = set()
        if len(rij) > 5 and rij[5]:
            namen.add(re.split(r'\s+et al|,|\s+en\s+|\s+and\s+', rij[5])[0].strip().lower())
        a = (self.auteurs.get(sleutel(rij[2])) or {}).get('auteurs') or []
        if a and a[0].get('naam'):
            delen = a[0]['naam'].split()
            namen.add(delen[-1].lower())
            if len(delen) > 2:
                namen.add(' '.join(delen[-2:]).lower())
        return {n for n in namen if n}


SOORT = [('opname', r'opname|ligduur|opnameduur|dagbehandeling|ontslag|verblijf'),
         ('veiligheid', r'complicat|pneumothorax|bijwerking|toxiciteit|sterfte|mortaliteit|bloeding|morbiditeit|drain'),
         ('lokale_controle', r'lokale controle|lokale progressie|lokaal recidief|recidief|lokale tumorprogressie|ablatiesucces|technische effectiviteit'),
         ('overleving', r'overleving|\bos\b|\bpfs\b|progressievrij'),
         ('respons', r'respons|ziektecontrole|volumereductie|krimp'),
         ('pijn', r'pijn|vas|nrs|kwaliteit van leven'),
         ('technisch', r'technisch succes|succespercentage|haalbaar|doorgankelijk|patency')]
TIJD = re.compile(r'(\d+(?:[.,]\d+)?)[- ]?(jaars?|jaar|maanden|maands|maand|dagen|daagse|weken)', re.I)


# ---------- 1. zelfcontrole + 2. uitkomsten ----------
def controle_en_uitkomsten(site):
    bevindingen, records = [], []
    tel = Counter()
    cards = site.content.get('cards', {})
    posd = site.content.get('pos', {})
    for kid, kaart in cards.items():
        nl, en = kaart.get('nl', {}), kaart.get('en', {})
        # a. NL en EN dezelfde getallen
        paren = [('bl', nl.get('bl'), en.get('bl'))]
        for veld in ('crit', 'results', 'lim'):
            a, b = nl.get(veld) or [], en.get(veld) or []
            if len(a) != len(b):
                bevindingen.append({'soort': 'nl_en_lengte', 'kaart': kid, 'veld': veld, 'wat': f'{len(a)} regels NL, {len(b)} EN'})
            paren += [(f'{veld}[{i}]', x, y) for i, (x, y) in enumerate(zip(a, b))]
        for r in ('g', 'l', 'v'):
            paren.append((f'pos.{r}', (posd.get(kid, {}).get('nl') or {}).get(r), (posd.get(kid, {}).get('en') or {}).get(r)))
        for l in ('core', 'latest', 'guides', 'ongoing'):
            a, b = nl.get(l) or [], en.get(l) or []
            if len(a) != len(b):
                bevindingen.append({'soort': 'nl_en_lengte', 'kaart': kid, 'veld': l, 'wat': f'{len(a)} rijen NL, {len(b)} EN'})
            paren += [(f'{l}[{i}]', x[3] if len(x) > 3 else '', y[3] if len(y) > 3 else '') for i, (x, y) in enumerate(zip(a, b))]
        for veld, a, b in paren:
            ga, gb = Counter(getallen(a)), Counter(getallen(b))
            tel['paren'] += 1
            if ga != gb:
                tel['nl_en_verschil'] += 1
                bevindingen.append({'soort': 'nl_en_getal', 'kaart': kid, 'veld': veld,
                                    'alleen_nl': sorted((ga - gb).elements()), 'alleen_en': sorted((gb - ga).elements())})
        # b. samenvatting van elke publicatie tegen haar eigen abstract
        for l in ('core', 'latest'):
            for i, rij in enumerate(nl.get(l) or []):
                if isinstance(rij[6] if len(rij) > 6 else None, dict) and rij[6].get('d') == 'review':
                    continue
                ab = site.abstract(rij[2])
                tel['publicaties'] += 1
                if not ab:
                    tel['zonder_abstract'] += 1
                    continue
                s, fl = abstract_getallen(ab)
                gs = [g for g in getallen(rij[3]) if ('.' in g or float(g) >= 10)]
                mis = sorted({g for g in gs if not in_abstract(g, s, fl)})
                tel['getallen_samenvatting'] += len(gs)
                tel['niet_herleid_samenvatting'] += len(mis)
                if len(mis) >= 2 or (gs and len(mis) / len(gs) > 0.34):
                    bevindingen.append({'soort': 'samenvatting_getal', 'kaart': kid, 'veld': f'{l}[{i}]', 'titel': rij[0][:90],
                                        'url': rij[2], 'niet_in_abstract': mis, 'van': len(gs)})
        # c. resultaatregels: bron zoeken, kerngetallen tegen het abstract, en record maken
        kandidaten = []
        for l in ('core', 'latest'):
            for i, rij in enumerate(nl.get(l) or []):
                jaar = re.search(r'((?:19|20)\d\d)', rij[1] or '')
                kandidaten.append((site.eerste_auteurs(rij), int(jaar.group(1)) if jaar else None, l, i, rij))
        for i, regel in enumerate(nl.get('results') or []):
            t = kaal(regel)
            rid = hashlib.sha1((kid + '|' + t).encode()).hexdigest()[:10]
            bron = None
            for deel in re.findall(r'\(([^()]*)\)', t)[::-1]:
                jr = re.search(r'((?:19|20)\d\d)', deel)
                jr = int(jr.group(1)) if jr else None
                for stuk in re.split(r'[;]', deel):
                    stuk = stuk.strip()
                    naam = re.split(r'\s+et al|,|\s+en\s+|\s+and\s+|\s+&\s+', stuk)[0].strip().lower()
                    acro = re.findall(r'\b([A-Z][A-Z0-9-]{3,})\b', stuk)
                    for namen, jaar, l, j, rij in kandidaten:
                        ok_jaar = jr is None or jaar is None or abs(jaar - jr) <= 1
                        if not ok_jaar:
                            continue
                        if (naam and len(naam) > 2 and any(naam == n or naam.split()[-1] == n.split()[-1] for n in namen)) or \
                           any(re.search(r'\b' + re.escape(a) + r'\b', rij[0]) for a in acro):
                            bron = (l, j, rij)
                            break
                    if bron:
                        break
                if bron:
                    break
            kern = getallen(regel, alleen_kern=True)
            alle = getallen(regel)
            rec = {'id': rid, 'kaart': kid, 'regel': i, 'tekst_nl': t, 'tekst_en': kaal((en.get('results') or [''] * (i + 1))[i] if i < len(en.get('results') or []) else ''),
                   'soort': next((s for s, rx in SOORT if re.search(rx, t, re.I)), 'overig'),
                   'tijdstip': [m.group(0) for m in TIJD.finditer(t)][:4], 'kerngetallen': kern, 'getallen': alle}
            tel['regels'] += 1
            if not kern and not alle:
                rec['status'] = 'zonder_getal'
                tel['regels_zonder_getal'] += 1
            elif not bron:
                rec['status'] = 'bron_onbekend'
                tel['regels_bron_onbekend'] += 1
                bevindingen.append({'soort': 'regel_zonder_bron', 'kaart': kid, 'veld': f'results[{i}]', 'id': rid, 'tekst': t[:160]})
            else:
                l, j, rij = bron
                sc = rij[6] if len(rij) > 6 and isinstance(rij[6], dict) else {}
                rec['bron'] = {'sleutel': sleutel(rij[2]), 'url': rij[2], 'titel': rij[0], 'lijst': l, 'opzet': sc.get('d'), 'n': sc.get('n')}
                ab = site.abstract(rij[2])
                if not ab:
                    rec['status'] = 'geen_abstract'
                    tel['regels_geen_abstract'] += 1
                else:
                    s, fl = abstract_getallen(ab)
                    te_toetsen = kern or [g for g in alle if '.' in g or float(g) >= 10]
                    mis = sorted({g for g in te_toetsen if not in_abstract(g, s, fl)})
                    rec['niet_in_abstract'] = mis
                    rec['status'] = 'geverifieerd' if not mis else 'niet_herleid'
                    tel['regels_' + rec['status']] += 1
                    if mis:
                        bevindingen.append({'soort': 'regel_getal', 'kaart': kid, 'veld': f'results[{i}]', 'id': rid,
                                            'bron': rij[0][:90], 'url': rij[2], 'niet_in_abstract': mis, 'tekst': t[:200]})
            records.append(rec)
    # d. veroudering
    idx = {x['id']: x for x in site.content.get('index', [])}
    for kid, kaart in cards.items():
        sk = [r[4] for l in ('core', 'latest') for r in kaart.get('nl', {}).get(l, []) if len(r) > 4 and isinstance(r[4], int)]
        if sk:
            nieuwste = max(sk)
            maanden = (VANDAAG.year - nieuwste // 100) * 12 + VANDAAG.month - nieuwste % 100
            if maanden > 12:
                bevindingen.append({'soort': 'verouderd', 'kaart': kid, 'nieuwste': nieuwste, 'maanden': maanden})
    schrijf('controle.json', {'bijgewerkt': VANDAAG.isoformat(),
                              'uitleg': 'Automatische zelfcontrole. Een getal dat niet in het abstract staat is niet per se fout '
                                        '(het kan uit de volledige tekst komen), maar moet een keer door een ronde zijn bekeken. '
                                        'Afgehandelde bevindingen staan in pipeline/taken-afgehandeld.json.',
                              'samenvatting': dict(tel), 'bevindingen': bevindingen})
    schrijf('uitkomsten.json', {'bijgewerkt': VANDAAG.isoformat(),
                                'uitleg': 'Elke resultaatregel op een kaart als record. status: geverifieerd (alle kerngetallen staan '
                                          'in het abstract van de bron), niet_herleid, geen_abstract, bron_onbekend, zonder_getal.',
                                'samenvatting': dict(Counter(r.get('status') for r in records)), 'records': records})
    return bevindingen, records, tel


# ---------- 3. netwerk ----------
def netwerk(site, records):
    verw = lees(os.path.join(BRON, 'verwijzingen.json'), {})
    trials = lees(os.path.join(BRON, 'trials.json'), {}).get('trials', [])
    w_naar = {p['openalex']: k for k, p in site.pubs.items() if p.get('openalex')}
    pubs = {}
    for k, p in site.pubs.items():
        pubs[k] = {'titel': p['titel'], 'kaarten': p['kaarten'], 'lijsten': sorted(set(p['lijsten'])), 'doi': p['doi'],
                   'openalex': p.get('openalex'), 'citeert': [], 'geciteerd_door': [], 'regels': []}
    for w, refs in (verw.get('site') or {}).items():
        a = w_naar.get(w)
        for r in refs:
            b = w_naar.get(r)
            if a and b and a != b:
                pubs[a]['citeert'].append(b)
                pubs[b]['geciteerd_door'].append(a)
    for r in records:
        b = (r.get('bron') or {}).get('sleutel')
        if b in pubs:
            pubs[b]['regels'].append(r['id'])
    richt = {}
    for url, refs in (verw.get('richtlijnen') or {}).items():
        k = sleutel(url)
        richt[k] = {'kaarten': (site.pubs.get(k) or {}).get('kaarten', []), 'steunt_op': sorted({w_naar[r] for r in refs if r in w_naar})}
    tr = {t['nct']: {'kaarten': t.get('kaarten', []), 'status': t.get('status'),
                     'publicaties': [p.get('doi') for p in t.get('publicaties', [])]} for t in trials}
    # dragende publicaties: veel geciteerd binnen de site, in een richtlijn, of bron van een resultaatregel
    in_richtlijn = Counter(p for r in richt.values() for p in r['steunt_op'])
    for k, p in pubs.items():
        p['gewicht'] = len(p['geciteerd_door']) + 3 * in_richtlijn.get(k, 0) + 2 * len(p['regels'])
    schrijf('netwerk.json', {'bijgewerkt': VANDAAG.isoformat(),
                             'uitleg': 'publicaties: per publicatie de kaarten, welke site-publicaties zij citeert en door welke zij '
                                       'geciteerd wordt, en welke resultaatregels (data/uitkomsten.json) erop steunen. gewicht = '
                                       'hoe dragend een publicatie is voor de site. richtlijnen: op welke site-publicaties een '
                                       'richtlijn steunt. trials: kaarten en publicaties per NCT.',
                             'publicaties': pubs, 'richtlijnen': richt, 'trials': tr})
    return pubs, richt


# ---------- 4. leerstatistiek ----------
def leerstatistiek():
    gezien = lees(os.path.join(ROOT, 'pipeline', 'gezien.json'), [])
    historie = lees(os.path.join(BRON, 'historie.json'), {})
    sneeuw = lees(os.path.join(DATA, 'sneeuwbal-historie.json'), {})
    per = {'tijdschrift': defaultdict(lambda: [0, 0, '']), 'groep': defaultdict(lambda: [0, 0, '']), 'route': defaultdict(lambda: [0, 0, ''])}
    redenen = Counter()
    for g in gezien:
        b = g.get('besluit')
        if b not in ('opgenomen', 'afgewezen', 'nieuwe_kaart'):
            continue
        ok = b != 'afgewezen'
        if not ok:
            redenen[(g.get('reden') or 'onbekend').lower()[:40]] += 1
        d = (g.get('doi') or '').lower()
        h = historie.get(d)
        routes = set()
        if h:
            for soort, k, naam in (('tijdschrift', h.get('issn'), h.get('tijdschrift')), ('groep', h.get('groep'), '')):
                if k:
                    per[soort][k][1] += 1
                    per[soort][k][0] += ok
                    per[soort][k][2] = naam or ''
            routes |= set(h.get('routes') or [])
        routes |= set((sneeuw.get(d) or {}).get('routes') or {})
        for r in routes:
            per['route'][r][1] += 1
            per['route'][r][0] += ok
    uit = {}
    for soort, dd in per.items():
        uit[soort] = {k: {'naam': v[2], 'opgenomen': v[0], 'beoordeeld': v[1], 'aandeel': round(v[0] / v[1], 2)}
                      for k, v in sorted(dd.items(), key=lambda kv: -kv[1][1])}
        if soort != 'tijdschrift':
            for v in uit[soort].values():
                v.pop('naam')
    schrap = [{'issn': k, **v} for k, v in uit['tijdschrift'].items() if v['beoordeeld'] >= 15 and v['opgenomen'] == 0]
    schrijf('leerstatistiek.json', {'bijgewerkt': VANDAAG.isoformat(),
                                    'uitleg': 'Geleerd uit pipeline/gezien.json. De ophaalronde weegt tijdschriften met minstens 15 '
                                              'besluiten: nooit opgenomen telt zwaar af, vaak opgenomen telt op. schrap_kandidaten: '
                                              'bladen die de verkenningsronde kan voorstellen om te schrappen.',
                                    **uit, 'afwijsredenen': dict(redenen.most_common(25)), 'schrap_kandidaten': schrap})
    return uit


# ---------- 5. taken ----------
def taken(site, bevindingen, records, pubs, richt):
    afgehandeld = {a.get('id') for a in lees(os.path.join(ROOT, 'pipeline', 'taken-afgehandeld.json'), [])}
    uit = []

    def taak(prio, soort, kaart, wat, sleutel_, **extra):
        tid = hashlib.sha1(f'{soort}|{kaart}|{sleutel_}'.encode()).hexdigest()[:10]
        if tid not in afgehandeld:
            uit.append({'id': tid, 'prioriteit': prio, 'soort': soort, 'kaart': kaart, 'wat': wat, **extra})

    for t in lees(os.path.join(BRON, 'integriteit.json'), {}).get('teruggetrokken', []):
        taak(1, 'teruggetrokken', None, f"Teruggetrokken publicatie op de site: {t.get('titel')}", t.get('doi'), doi=t.get('doi'))
    for t in lees(os.path.join(BRON, 'trials.json'), {}).get('trials', []):
        for kid in t.get('kaarten') or [None]:
            if t.get('nieuwe_publicatie') or t.get('resultaten_gepost'):
                p = (t.get('publicaties') or [{}])[0]
                taak(1, 'trial_resultaat', kid, f"{t['nct']} ({t.get('acroniem') or t.get('titel')}): nieuwe publicatie of geposte resultaten. "
                     f"Is dit de resultatenpublicatie? Zo ja: van lopend naar literatuur. Nieuwste: {p.get('titel')}",
                     t['nct'] + str(p.get('doi')) + str(t.get('resultaten_gepost')), nct=t['nct'], doi=p.get('doi'))
            if t.get('gewijzigd_sinds_vorige') or (t.get('wijzigingen') and t['wijzigingen'][0].get('datum', '') >= VANDAAG.replace(day=1).isoformat()):
                w = (t.get('wijzigingen') or [{}])[0]
                taak(2, 'trial_status', kid, f"{t['nct']}: {'; '.join(w.get('wat') or [])}. Werk de regel op de kaart bij.",
                     t['nct'] + json.dumps(w.get('wat')), nct=t['nct'])
    for r in lees(os.path.join(BRON, 'richtlijnen.json'), {}).get('links', []):
        for kid in r.get('kaarten') or [None]:
            if r.get('gewijzigd'):
                steun = (richt.get(sleutel(r['url'])) or {}).get('steunt_op', [])
                taak(1, 'richtlijn_gewijzigd', kid, f"Richtlijn lijkt herzien: {r.get('titel_site')} (nu: {r.get('paginatitel')}). "
                     'Controleer versie, aanbeveling en de positieregel.', r['url'] + str(r.get('paginatitel')) + str(r.get('jaren')),
                     url=r['url'], steunt_op=steun[:8])
    for l in lees(os.path.join(BRON, 'links.json'), {}).get('kapot', []):
        if l.get('keer', 0) >= 2:
            taak(3, 'link_kapot', l.get('kaart'), f"Link werkt niet ({l.get('code')}): {l.get('titel')}", l['url'], url=l['url'])
    # nieuwe publicaties die sterk met de site verbonden zijn of een bestaand getal kunnen raken
    for it in lees(os.path.join(BRON, 'nieuw.json'), {}).get('items', []):
        cit = it.get('citeert_site') or []
        zwaar = sorted(cit, key=lambda k: -(pubs.get(k, {}).get('gewicht', 0)))[:5]
        if len(cit) >= 3 or (it.get('opzet', 0) >= 5 and it.get('kaarten')) or it.get('lijkt_op'):
            kaarten = it.get('kaarten') or sorted({k for c in cit for k in pubs.get(c, {}).get('kaarten', [])})[:2]
            reden = []
            if len(cit) >= 3:
                reden.append(f'citeert {len(cit)} publicaties van de site')
            if it.get('opzet', 0) >= 5:
                reden.append('gerandomiseerd of meta-analyse')
            if it.get('lijkt_op'):
                reden.append('lijkt sterk op een publicatie die al op de site staat (zelfde cohort of update?)')
            for kid in kaarten[:1] or [None]:
                taak(1 if len(cit) >= 3 and it.get('opzet', 0) >= 5 else 2, 'nieuwe_publicatie', kid,
                     f"{it['titel']} ({it.get('tijdschrift')}): {', '.join(reden)}.", it.get('doi') or it.get('pmid'),
                     doi=it.get('doi'), raakt=[pubs[k]['titel'][:70] for k in zwaar if k in pubs], lijkt_op=it.get('lijkt_op'))
    for c in lees(os.path.join(DATA, 'kandidaten.json'), {}).get('kandidaten', [])[:150]:
        if c.get('koppeling', 0) >= 3 or (c.get('routes') or {}).get('trial'):
            taak(1 if (c.get('routes') or {}).get('trial') else 2, 'kandidaat', (c.get('kaarten') or [None])[0],
                 f"{c['titel']} ({c.get('tijdschrift')}, {c.get('jaar')}): verbonden met {c.get('koppeling', 0)} site-publicaties"
                 + (f", noemt {', '.join(c.get('nct') or [])}" if c.get('nct') else '') + '.', c.get('doi') or c.get('id'), doi=c.get('doi'))
    for b in bevindingen:
        s = b['soort']
        if s == 'nl_en_getal':
            taak(2, 'nl_en_verschil', b['kaart'], f"{b['veld']}: getallen verschillen tussen NL {b['alleen_nl']} en EN {b['alleen_en']}.",
                 b['veld'] + str(b['alleen_nl']) + str(b['alleen_en']), veld=b['veld'])
        elif s == 'nl_en_lengte':
            taak(1, 'nl_en_verschil', b['kaart'], f"{b['veld']}: {b['wat']}.", b['veld'] + b['wat'], veld=b['veld'])
        elif s == 'regel_getal':
            taak(2, 'getal_herleiden', b['kaart'], f"Resultaatregel: {b['niet_in_abstract']} staat niet in het abstract van '{b['bron']}'. "
                 'Controleer in de volledige tekst; klopt het, zet de taak dan in taken-afgehandeld.json met de vindplaats.',
                 b['id'], veld=b['veld'], url=b['url'], uitkomst=b['id'])
        elif s == 'samenvatting_getal':
            taak(3, 'getal_herleiden', b['kaart'], f"Samenvatting van '{b['titel']}': {b['niet_in_abstract']} (van {b['van']}) niet in het abstract.",
                 b['url'] + str(b['niet_in_abstract']), veld=b['veld'], url=b['url'])
        elif s == 'regel_zonder_bron':
            taak(3, 'bron_koppelen', b['kaart'], f"Resultaatregel zonder herkenbare bron in de literatuurlijst: {b['tekst']}", b['id'], veld=b['veld'])
        elif s == 'verouderd':
            taak(3, 'verouderd', b['kaart'], f"Nieuwste publicatie is {b['maanden']} maanden oud ({b['nieuwste']}).", str(b['nieuwste']))
    for r in records:
        if r.get('status') == 'zonder_getal':
            taak(3, 'getal_toevoegen', r['kaart'], f"Resultaatregel zonder getal: {r['tekst_nl'][:140]}", r['id'], veld=f"results[{r['regel']}]")
    belasting = lees(os.path.join(ROOT, 'pipeline', 'belasting.json'), {}).get('kaarten', {})
    for kid in site.content.get('cards', {}):
        b = belasting.get(kid) or {}
        if not all((b.get(v) or {}).get('waarde') for v in ('opname', 'verdoving', 'herstel', 'herhaalbaar')):
            taak(3, 'belasting_invullen', kid, 'Belastingprofiel onvolledig (opname, verdoving, herstel, herhaalbaar): vul in pipeline/belasting.json '
                 'met een bron per waarde.', 'belasting')
    uit.sort(key=lambda t: (t['prioriteit'], t['soort'], t['kaart'] or ''))
    schrijf('taken.json', {'bijgewerkt': VANDAAG.isoformat(),
                           'uitleg': 'Takenlijst voor de rondes, belangrijkste eerst (prioriteit 1 = vandaag). Een taak verdwijnt '
                                     'vanzelf als de aanleiding weg is. Is een taak bekeken en bewust zo gelaten, zet dan '
                                     '{"id","datum","reden"} in pipeline/taken-afgehandeld.json.',
                           'samenvatting': {'totaal': len(uit), 'per_prioriteit': dict(Counter(t['prioriteit'] for t in uit)),
                                            'per_soort': dict(Counter(t['soort'] for t in uit))},
                           'taken': uit})
    return uit


def main():
    site = Site()
    if not site.content.get('cards'):
        print('content.json niet leesbaar; niets gedaan')
        sys.exit(1)
    bev, rec, tel = controle_en_uitkomsten(site)
    pubs, richt = netwerk(site, rec)
    leerstatistiek()
    tk = taken(site, bev, rec, pubs, richt)
    print('controle:', dict(tel))
    print('uitkomsten:', dict(Counter(r.get('status') for r in rec)))
    print('taken:', dict(Counter((t['prioriteit'], t['soort']) for t in tk)))


if __name__ == '__main__':
    main()
