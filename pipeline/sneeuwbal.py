#!/usr/bin/env python3
"""Sneeuwbal: vindt kandidaat-publicaties en -tijdschriften rond wat al op de site staat.

Draait wekelijks als GitHub Action (.github/workflows/sneeuwbal.yml). Geen taalmodel:
dit script ontdekt en rangschikt, de Claude-rondes beoordelen en verifieren.

Bronnen (OpenAlex), uitgaand van de publicaties op de site:
  vooruit   artikelen die een site-publicatie citeren (laatste twee jaar)
  terug     artikelen die een site-publicatie aanhaalt
  auteurs   recent werk van auteurs met minstens twee publicaties op de site
  instituten recent werk van Nederlandse koepelinstituten met minstens drie publicaties
  trial     publicaties die het NCT-nummer van een lopende studie op een kaart noemen

Filter: de titel bevat een interventieterm en een oncologieterm (niet voor de
trialroute). Al op de site of al beoordeeld (pipeline/gezien.json) valt af.

Rangschikking:
  - koppeling: hoeveel verschillende site-publicaties een kandidaat citeert of
    door hoeveel hij wordt geciteerd. Twee of meer is een sterk signaal.
  - routegewicht: geleerd uit eerdere besluiten. data/sneeuwbal-historie.json
    onthoudt via welke routes elke kandidaat kwam; gezien.json zegt of hij werd
    opgenomen. Routes die vaker tot opname leiden wegen zwaarder.

Schrijft:
  data/kandidaten.json               gerangschikte kandidaten met waarschijnlijke kaarten
  data/tijdschriften-kandidaten.json bladen die vaak opduiken en niet in de bronnenlijst staan
"""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
from collections import Counter, defaultdict
from datetime import date, timedelta

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
UA = 'interventieoncologie.nl sneeuwbal (https://github.com/IntOnc/interventieoncologie)'
SEL = 'id,doi,title,publication_year,publication_date,primary_location,type,cited_by_count'

TERMEN = re.compile(r'\b(ablat\w*|radiofrequen\w*|microwave|cryoablat\w*|cryotherap\w*|electroporation|'
                    r'electrochemotherap\w*|emboli[sz]\w*|chemoemboli\w*|radioemboli\w*|sirt|yttrium|y-?90|'
                    r'tace|tare|transarterial|intra-?arterial|hepatic arterial|catheter-directed|percutaneous|'
                    r'image-guided|vertebroplast\w*|kyphoplast\w*|cementoplast\w*|histotripsy|hepatic perfusion|'
                    r'chemosaturation|locoregional|liver-directed|nephrostom\w*|biliary drainage|biliary stent\w*|'
                    r'gastrostom\w*|neurolysis|celiac plexus|thoracic duct|lymphatic emboli\w*|pleural catheter|'
                    r'portal vein emboli\w*|interventional (radiolog|oncolog)\w*|stent\w*)\b', re.I)
ONCO = re.compile(r'\b(cancer|carcinom\w*|tumou?r\w*|metasta\w*|malignan\w*|neoplas\w*|oncolog\w*|sarcom\w*|'
                  r'hcc|crlm|myelom\w*|lymphom\w*|desmoid)\b', re.I)
OPZET = [(re.compile(r'randomi[sz]ed|phase (iii|3)', re.I), 6), (re.compile(r'meta-analys|systematic review', re.I), 5),
         (re.compile(r'prospective|phase (ii|2)', re.I), 3), (re.compile(r'multicent', re.I), 2),
         (re.compile(r'case report|letter|erratum|correction|reply', re.I), -10)]


def get(url, pogingen=4):
    for i in range(pogingen):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(5 * (i + 1))
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5 * (i + 1))
    return None


def lijst(filter_, max_pag=2, extra='', sel=None):
    uit, cursor = [], '*'
    for _ in range(max_pag):
        url = ('https://api.openalex.org/works?filter=' + urllib.parse.quote(filter_, safe=':,|<>-.')
               + '&per_page=200&select=' + (sel or SEL) + '&cursor=' + cursor + extra)
        r = get(url)
        if not r:
            break
        uit += r.get('results', [])
        cursor = (r.get('meta') or {}).get('next_cursor')
        if not cursor:
            break
        time.sleep(0.12)
    return uit


def kort(x):
    return (x or '').rsplit('/', 1)[-1]


def lees(pad, standaard):
    try:
        with open(pad, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return standaard


def norm_doi(d):
    return (d or '').lower().replace('https://doi.org/', '').strip()


BASIS = {'vooruit': 3, 'terug': 2, 'auteur': 2, 'instituut': 1, 'trial': 10}
PROTOCOL = re.compile(r'\b(protocol|study design|rationale and design|design and rationale|trial in progress)\b', re.I)


def routegewichten(gezien, historie):
    """Basisgewicht maal (acceptatie van de route / gemiddelde acceptatie), begrensd 0,5-2.

    Pas vanaf 10 beoordeelde kandidaten per route; daaronder het basisgewicht.
    """
    besluit = {norm_doi(g.get('doi')): g.get('besluit') for g in gezien if g.get('doi')}
    tel = defaultdict(lambda: [0, 0])  # route -> [opgenomen, beoordeeld]
    for doi, h in historie.items():
        b = besluit.get(doi)
        if b not in ('opgenomen', 'afgewezen', 'nieuwe_kaart'):
            continue
        for r in h.get('routes', {}):
            tel[r][1] += 1
            tel[r][0] += b != 'afgewezen'
    totaal_o = sum(v[0] for v in tel.values())
    totaal_b = sum(v[1] for v in tel.values())
    gem = (totaal_o + 1) / (totaal_b + 2)
    uit, verslag = {}, {}
    for r, basis in BASIS.items():
        o, b = tel.get(r, [0, 0])
        factor = 1.0
        if b >= 10:
            factor = max(0.5, min(2.0, ((o + 1) / (b + 2)) / gem))
        uit[r] = basis * factor
        verslag[r] = {'opgenomen': o, 'beoordeeld': b, 'gewicht': round(uit[r], 2)}
    return uit, verslag


def main():
    vandaag = date.today()
    twee_jaar = (vandaag - timedelta(days=730)).isoformat()
    jaar = (vandaag - timedelta(days=365)).isoformat()
    auteurs = lees(os.path.join(DATA, 'auteurs.json'), {})
    personen = lees(os.path.join(DATA, 'personen.json'), {})
    instituten = lees(os.path.join(DATA, 'instituten.json'), {})
    gezien = lees(os.path.join(ROOT, 'pipeline', 'gezien.json'), [])
    gemeensch = open(os.path.join(ROOT, 'pipeline', 'rondes', 'gemeenschappelijk.md'), encoding='utf-8').read()
    bekende_issn = set(re.findall(r'\b(\d{4}-\d{3}[\dX])\b', gemeensch))

    # wat de site al heeft
    site_w, site_doi, kaart_van = set(), set(), {}
    content = lees(os.path.join(ROOT, 'content.json'), {})
    for kid, kaart in content.get('cards', {}).items():
        for l in ('core', 'latest', 'ongoing'):
            for rij in kaart.get('nl', {}).get(l, []):
                m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', rij[2] if len(rij) > 2 else '')
                if m:
                    site_doi.add(m.group(1).lower().rstrip('/'))
    for k, rec in auteurs.items():
        w = rec.get('openalex')
        if w:
            site_w.add(w)
    pub_kaarten = {}
    for kid, kaart in content.get('cards', {}).items():
        for l in ('core', 'latest'):
            for rij in kaart.get('nl', {}).get(l, []):
                k = re.sub(r'^(https?://)?(www\.|dx\.)?', '', (rij[2] or '').lower()).rstrip('/')
                w = (auteurs.get(k) or {}).get('openalex')
                if w:
                    pub_kaarten.setdefault(w, []).append(kid)
    gezien_doi = {norm_doi(g.get('doi')) for g in gezien if g.get('doi')}
    hpad = os.path.join(DATA, 'sneeuwbal-historie.json')
    historie = lees(hpad, {})
    gewicht, gewicht_verslag = routegewichten(gezien, historie)
    print('routegewichten:', gewicht_verslag)

    kand = {}

    def voeg(werk, route, bron_w=None, kaarten=(), nct=None):
        wid = kort(werk.get('id'))
        doi = norm_doi(werk.get('doi'))
        if not wid or wid in site_w or (doi and (doi in site_doi or doi in gezien_doi)):
            return
        titel = werk.get('title') or ''
        if route != 'trial' and (not TERMEN.search(titel) or not ONCO.search(titel)):
            return
        c = kand.setdefault(wid, {'id': wid, 'doi': doi or None, 'titel': titel, 'jaar': werk.get('publication_year'),
                                  'datum': werk.get('publication_date'), 'type': werk.get('type'),
                                  'tijdschrift': ((werk.get('primary_location') or {}).get('source') or {}).get('display_name'),
                                  'issn': ((werk.get('primary_location') or {}).get('source') or {}).get('issn_l'),
                                  'citaties': werk.get('cited_by_count') or 0,
                                  'routes': Counter(), 'kaarten': Counter(), 'via': [], 'bronnen': set(),
                                  'nct': []})
        c['routes'][route] += 1
        if bron_w:
            c['bronnen'].add(bron_w)
        if nct and nct not in c['nct']:
            c['nct'].append(nct)
        for k in kaarten:
            c['kaarten'][k] += 1
        if bron_w and len(c['via']) < 5 and bron_w not in c['via']:
            c['via'].append(bron_w)

    # 1. vooruit: artikelen die site-publicaties citeren, gebundeld per 40 (referenced_works zegt welke)
    site_l = sorted(site_w)
    for i in range(0, len(site_l), 40):
        blok = set(site_l[i:i + 40])
        for werk in lijst('cites:' + '|'.join(sorted(blok)) + f',from_publication_date:{twee_jaar}', max_pag=10,
                          sel=SEL + ',referenced_works'):
            for w in {kort(x) for x in werk.get('referenced_works', [])} & blok:
                voeg(werk, 'vooruit', w, pub_kaarten.get(w, []))
        print(f'  vooruit {min(i + 40, len(site_l))}/{len(site_l)}')

    # terug: wat de site-publicaties zelf aanhalen, eerst hun referentielijsten, dan de metadata
    door = defaultdict(set)
    for i in range(0, len(site_l), 50):
        for werk in lijst('openalex_id:' + '|'.join(site_l[i:i + 50]), max_pag=1, sel='id,referenced_works'):
            for x in werk.get('referenced_works', []):
                door[kort(x)].add(kort(werk.get('id')))
    refs = sorted(door)
    print(f'  terug: {len(refs)} referenties')
    for i in range(0, len(refs), 50):
        for werk in lijst('openalex_id:' + '|'.join(refs[i:i + 50]), max_pag=1):
            for w in door.get(kort(werk.get('id')), ()):
                voeg(werk, 'terug', w, pub_kaarten.get(w, []))

    # 2. auteurs met minstens twee publicaties op de site, gebundeld
    kaart_auteur = {pid: p.get('kaarten', []) for pid, p in personen.items()
                    if len(p.get('publicaties', [])) >= 2 and not p.get('groep')}
    aids = sorted(kaart_auteur)
    for i in range(0, len(aids), 40):
        blok = set(aids[i:i + 40])
        for werk in lijst('authorships.author.id:' + '|'.join(sorted(blok)) + f',from_publication_date:{jaar}', max_pag=5,
                          sel=SEL + ',authorships'):
            ks = [k for a in werk.get('authorships', []) if kort((a.get('author') or {}).get('id')) in blok
                  for k in kaart_auteur.get(kort(a['author']['id']), [])]
            voeg(werk, 'auteur', None, ks)
    print(f'  auteurs: {len(aids)}')

    # 3. Nederlandse koepelinstituten met minstens drie publicaties, gebundeld
    iids = sorted(iid for iid, v in instituten.items() if v.get('land') == 'NL' and len(v.get('publicaties', [])) >= 3)
    ikaart = {iid: instituten[iid].get('kaarten', []) for iid in iids}
    for i in range(0, len(iids), 40):
        blok = set(iids[i:i + 40])
        for werk in lijst('authorships.institutions.lineage:' + '|'.join(sorted(blok)) + f',from_publication_date:{jaar}',
                          max_pag=10, sel=SEL + ',authorships'):
            ks = {k for a in werk.get('authorships', []) for inst in a.get('institutions', [])
                  for l in inst.get('lineage', []) if kort(l) in blok for k in ikaart.get(kort(l), [])}
            voeg(werk, 'instituut', None, sorted(ks))
    print(f'  instituten: {len(iids)}')

    # 4. publicaties bij lopende studies op de kaarten (NCT-nummer)
    nct_kaarten = defaultdict(set)
    for kid, kaart in content.get('cards', {}).items():
        for rij in kaart.get('nl', {}).get('ongoing', []):
            for nct in set(re.findall(r'NCT\d{8}', ' '.join(str(x) for x in rij[:3]))):
                nct_kaarten[nct].add(kid)
    for nct, kids in sorted(nct_kaarten.items()):
        r = get('https://api.openalex.org/works?search=' + nct + '&per_page=25&select=' + SEL)
        for werk in (r or {}).get('results', []):
            if werk.get('type') in ('erratum', 'paratext', 'letter', 'editorial', 'peer-review'):
                continue
            voeg(werk, 'trial', None, sorted(kids), nct)
        time.sleep(0.15)
    print(f'{len(nct_kaarten)} trialnummers doorzocht')

    # rangschikken
    uit = []
    for c in kand.values():
        score = sum(gewicht.get(r, 1) * min(n, 5) for r, n in c['routes'].items())
        koppeling = len(c['bronnen'])
        score += min(25, 5 * (koppeling - 1)) if koppeling > 1 else 0
        if c['routes'].get('trial') and PROTOCOL.search(c['titel']):
            score -= 8  # protocolartikel: wel signaal, geen resultaten
        c['koppeling'] = koppeling
        del c['bronnen']
        for rx, pt in OPZET:
            if rx.search(c['titel']):
                score += pt
        if c['jaar'] and c['jaar'] >= vandaag.year - 1:
            score += 3
        score += min(5, (c['citaties'] or 0) // 20)
        c['score'] = round(score, 1)
        c['routes'] = dict(c['routes'])
        c['kaarten'] = [k for k, _ in c['kaarten'].most_common(3)]
        uit.append(c)
    uit.sort(key=lambda c: (-c['score'], -(c['jaar'] or 0)))
    os.makedirs(DATA, exist_ok=True)
    with open(os.path.join(DATA, 'kandidaten.json'), 'w', encoding='utf-8') as f:
        json.dump({'gegenereerd': vandaag.isoformat(), 'aantal': len(uit), 'routegewichten': gewicht_verslag,
                   'kandidaten': uit[:400]}, f, ensure_ascii=False, indent=1)
    # onthoud via welke routes elke aangeboden kandidaat kwam, om later van de besluiten te leren
    for c in uit[:400]:
        if c['doi']:
            h = historie.setdefault(c['doi'], {'eerst': vandaag.isoformat(), 'routes': {}})
            for r, n in c['routes'].items():
                h['routes'][r] = max(h['routes'].get(r, 0), n)
    with open(hpad, 'w', encoding='utf-8') as f:
        json.dump(historie, f, ensure_ascii=False, separators=(',', ':'))

    # tijdschriften die vaak opduiken en niet in de lijst staan
    blad = defaultdict(lambda: {'naam': None, 'aantal': 0, 'voorbeelden': []})
    for c in uit:
        if c['issn'] and c['issn'] not in bekende_issn and c['tijdschrift']:
            b = blad[c['issn']]
            b['naam'] = c['tijdschrift']
            b['aantal'] += 1
            if len(b['voorbeelden']) < 3:
                b['voorbeelden'].append(c['titel'])
    tb = sorted(({'issn': k, **v} for k, v in blad.items() if v['aantal'] >= 3), key=lambda x: -x['aantal'])
    with open(os.path.join(DATA, 'tijdschriften-kandidaten.json'), 'w', encoding='utf-8') as f:
        json.dump({'gegenereerd': vandaag.isoformat(), 'tijdschriften': tb[:60]}, f, ensure_ascii=False, indent=1)
    print(f'klaar: {len(uit)} kandidaten, {len(tb)} kandidaat-tijdschriften')


if __name__ == '__main__':
    main()
