#!/usr/bin/env python3
"""Screening van het archief op abstract, zoals bij een systematische review.

Waarom: een vaste top-N per kaart is een willekeurige grens, en screenen op titel mist
studies met een vage titel. Een hoogleraar die volledig wil zijn doet drie dingen:

  1. Screent ALLES wat de zoekvraag vindt op titel én abstract, met vaste criteria
     (populatie, interventie, opzet, omvang), en sluit in op criteria, niet op quotum.
  2. Controleert de volledigheid: de studies die de meta-analyses over een onderwerp
     zelf includeerden (backward citation) en wat de belangrijkste RCT's citeert
     (forward citation). Wat daarin zit en bij ons ontbreekt, is gemist.
  3. Laat de echte beoordeling (validiteit, bias, relevantie voor de praktijk) aan de
     kaartenronde, die nu met abstract en al werkt.

Gebruik:
  python3 pipeline/screening.py --jaar 2019     screent data/archief/2019.json
  python3 pipeline/screening.py --volledigheid   voegt samen, sneeuwbalt, schrijft overzicht

Schrijft:
  data/archief/screening/JJJJ.json   per publicatie: kaart(en), besluit en reden, opzet, n,
                                     niveau (A/B/C), vergelijkend, abstract (alleen A en B)
  data/archief/overzicht.json        per kaart ALLE ingesloten publicaties die nog niet op de
                                     site of in gezien.json staan, niveau A eerst; geen plafond
  data/archief/volledigheid.json     per kaart: hoeveel van de studies uit meta-analyses en
                                     citerende artikelen wij al hadden (recall) en wat er mist
"""
import json, os, re, sys, time, urllib.parse
from collections import Counter, defaultdict
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ophalen as O  # noqa: E402
from sneeuwbal import TERMEN, ONCO, lees, norm_doi  # noqa: E402
from trialkoppeling import kaarten_voor  # noqa: E402
# geen IR in de oncologie: hart, gynaecologie, goedaardig, endoscopisch (voor de weesonderwerpen)
NIET_IR_ONC = re.compile(r'atrial|arrhythm|cardiac|catheter ablation|pulmonary vein|endometri|cervical intraepithelial|\bCIN\b|\bHPV\b|barrett|varic|benign|thyroid nodul|goit|fibroid|leiomyom|menorrh|osteoid|endoscop|\bEUS\b|bronchoscop|chatbot|language model', re.I)
from archief import tijdweging, GEWICHT, ARCH  # noqa: E402

SCR = os.path.join(ARCH, 'screening')
R = lambda p: re.compile(p, re.I)

# ---------- uitsluiten ----------
UIT = [
    ('dier of model', R(r'\b(rats?|mice|murine|porcine|swine|pigs?|rabbits?|canine|dogs?|bovine|ovine|sheep|animal model|xenograft)\b|ex vivo|in vitro|phantom|cadaver|simulation study|finite element')),
    ('casus', R(r'\bcase report\b|we (?:report|present|describe) (?:a|an|the|two|three) (?:case|patient)|\ba (?:\d{2}|\w+)-year-old (?:man|woman|male|female|patient|boy|girl)\b')),
    ('geen originele data', R(r'^\s*(?:editorial|letter|comment|commentary|reply|erratum|correction|retraction)\b|\bin this editorial\b|\bthis commentary\b')),
    ('protocol', R(r'\bstudy protocol\b|\bprotocol for (?:a|an)\b|\btrial design\b|\bwill be randomi[sz]ed\b|\bwill be enrolled\b')),
    ('techniek of beeldvorming zonder patiëntuitkomst', R(r'\b(?:dosimetr\w* (?:model|calculation)|deep learning|radiomics|machine learning|segmentation)\b')),
]
# ---------- opzet uit het abstract ----------
OPZET = [
    ('meta_rct', R(r'meta-?analys\w*[^.]{0,80}randomi[sz]ed|randomi[sz]ed[^.]{0,80}meta-?analys')),
    ('meta', R(r'meta-?analys|systematic(?:ally)? review|pooled analysis')),
    ('rct', R(r'(?<!non-)(?<!non )\brandomi[sz]ed (?:controlled |clinical |phase \w+ |non-?inferiority |open-label |multicent\w* )*(?:trial|study)|\brandomly (?:assigned|allocated)\b|phase (?:iii|3) (?:randomi|trial)')),
    ('gecorrigeerd', R(r'propensity|inverse probability|\bIPTW\b|matched (?:cohort|pair|analysis)|instrumental variable|target trial emulation')),
    ('prosp', R(r'\bprospective(?!ly (?:maintained|collected|recorded|kept))(?! (?:database|registry|maintained))\w*|\bphase (?:i/ii|ii|2|1/2)\b|single-arm trial|pilot trial|registered (?:at|with) clinicaltrials')),
    ('retro', R(r'retrospective\w*|\bcohort\b|registry|national (?:cancer )?database|\bSEER\b|\bNCDB\b|population-based|medical records|consecutive patients')),
    ('review', R(r'\breview(?:ed|s)? (?:of|the) (?:literature|current|recent)|narrative review|state of the art|\boverview\b|this review')),
    ('richtlijn', R(r'\bguideline|consensus statement|position (?:paper|statement)|recommendations? (?:of|from) the')),
]
VERGELIJKEND = R(r'\b(?:versus|vs\.?|compared (?:with|to)|comparison (?:of|between)|than (?:those|patients) (?:who|treated))\b')
GETALLEN = R(r'\d+(?:\.\d+)?\s?%|\bHR\b|hazard ratio|\bOR\b \d|odds ratio|\bmonths?\b|\bp\s?[<=]\s?0\.\d|95%\s?CI')
N_RX = R(r'\b(\d{1,3}(?:,\d{3})|\d{2,6})\s+(?:consecutive\s+|eligible\s+|adult\s+|evaluable\s+)?(patients|participants|subjects|cases|individuals|people|tumou?rs|lesions|nodules|procedures|sessions|women|men)\b')
N_IS = R(r'\b[nN]\s?=\s?(\d{2,6})\b')
ZIEKTE = [('lever (HCC)', R(r'hepatocellular|\bHCC\b')), ('levermetastasen', R(r'liver metasta|hepatic metasta|\bCRLM\b')),
          ('galwegen/CCA', R(r'cholangio|biliary')), ('pancreas', R(r'pancrea')), ('nier', R(r'renal|kidney')), ('long', R(r'lung|pulmonary')),
          ('bot/wervel', R(r'bone|spin|vertebr|skeletal')), ('mamma', R(r'breast')), ('prostaat', R(r'prostat')), ('schildklier', R(r'thyroid')),
          ('hersenen', R(r'brain|glio|intracranial')), ('weke delen/sarcoom', R(r'sarcoma|soft tissue|desmoid')), ('hoofd-hals', R(r'head and neck|oral|laryn')),
          ('gyn', R(r'uter|cervical|ovar|endometri')), ('maag/darm', R(r'gastric|colorectal|colon|rectal|esophag|oesophag')),
          ('melanoom/huid', R(r'melanoma|skin|cutaneous')), ('lymfeklier', R(r'lymph node')), ('pijn/palliatie', R(r'pain|palliat'))]
STUDIES = R(r'\b(\d{1,3})\s+(?:studies|trials|articles|publications|RCTs)\b')


def opzet_uit(titel, abstract, oud):
    t = titel + ' ' + abstract
    for naam, rx in OPZET:
        if rx.search(t):
            if naam == 'review' and (oud in ('meta', 'meta_rct', 'rct') or OPZET[1][1].search(t)):
                continue
            return naam
    return oud or None


def aantal(abstract):
    kand = [int(m.group(1).replace(',', '')) for m in N_RX.finditer(abstract)]
    kand += [int(m.group(1)) for m in N_IS.finditer(abstract)]
    kand = [k for k in kand if 2 <= k <= 2_000_000 and not (1900 <= k <= 2100)]
    return max(kand) if kand else None


def screen(it, abstract, kaart_ids, tfidf_kaarten):
    titel = it['titel']
    tekst = titel + ' ' + (abstract or '')
    reden = None
    for naam, rx in UIT:
        if rx.search(titel) or (abstract and rx.search(abstract[:600] if naam == 'casus' else abstract)):
            reden = naam
            break
    opz = opzet_uit(titel, abstract or '', it.get('opzet'))
    n = aantal(abstract or '') or it.get('n')
    studies = None
    if opz in ('meta', 'meta_rct'):
        m = STUDIES.search(abstract or '')
        studies = int(m.group(1)) if m else None
    # kaart op regels (techniek EN ziekte) uit titel+abstract; TF-IDF alleen als volgorde
    regel = kaarten_voor(titel, [], tekst, geldig=kaart_ids, score=lambda k: 1 if k in tfidf_kaarten else 0)
    if not reden and not regel:
        reden = 'geen passende kaart (techniek en ziekte)' if tfidf_kaarten else 'buiten onderwerp'
    if not reden and opz == 'review':
        reden = 'overzicht zonder eigen data (bron voor sneeuwbal)'
    if not reden and opz == 'richtlijn':
        reden = 'richtlijn (via richtlijnenronde)'
    if not reden and abstract and n is not None and n < 10 and opz not in ('meta', 'meta_rct', 'rct'):
        reden = 'te klein (n<10)'
    if not reden and abstract and not ONCO.search(tekst):
        reden = 'geen oncologie'
    vergelijkend = bool(VERGELIJKEND.search(tekst))
    if reden:
        besluit = 'uitsluiten'
    elif not abstract:
        besluit = 'twijfel'
        reden = 'geen abstract: beoordeel op volledige tekst'
    else:
        besluit = 'insluiten'
    niveau = None
    if besluit != 'uitsluiten':
        if opz in ('meta_rct', 'rct') or (opz == 'meta' and (studies or 3) >= 3) or opz == 'gecorrigeerd' \
                or (opz == 'prosp' and (n or 0) >= 30):
            niveau = 'A'
        elif (opz == 'retro' and (n or 0) >= 50) or (vergelijkend and opz in ('retro', 'prosp')) or opz == 'prosp':
            niveau = 'B'
        else:
            niveau = 'C'
    # grensgevallen: hier is de regel-screening het minst zeker; een model kijkt er nog naar
    grens = None
    if besluit == 'twijfel':
        grens = 'geen abstract'
    elif besluit == 'insluiten' and opz is None:
        grens = 'opzet onbekend'
    elif besluit == 'insluiten' and opz == 'retro' and n is not None and 40 <= n < 60:
        grens = 'n rond de grens A/B'
    elif reden == 'geen passende kaart (techniek en ziekte)' and opz in ('rct', 'meta_rct', 'meta', 'gecorrigeerd', 'prosp'):
        grens = 'sterke opzet maar geen kaart op regels'
    uit = {'kaarten': regel, 'besluit': besluit, 'reden': reden, 'opzet': opz, 'n': n, 'studies': studies,
           'niveau': niveau, 'vergelijkend': vergelijkend, 'getallen': bool(GETALLEN.search(abstract or ''))}
    if grens:
        uit['grens'] = grens
        uit['kaarten_tekst'] = sorted(tfidf_kaarten)
    if reden in ('geen passende kaart (techniek en ziekte)', 'buiten onderwerp') and abstract and TERMEN.search(tekst) and ONCO.search(tekst):
        from trialkoppeling import technieken
        uit['tech'] = sorted(technieken(tekst) - {'BIOP', 'STENT', 'DRAIN'} or technieken(tekst))
        uit['ziekte'] = next((z for z, rx in ZIEKTE if rx.search(tekst)), 'overig')
    return uit


def abstracts_voor(items):
    """PubMed per 150 PMID's; zonder PMID via OpenAlex (omgekeerde index)."""
    uit = {}
    pm = [it['pmid'] for it in items if it.get('pmid')]
    for i in range(0, len(pm), 1500):
        for p in O.pubmed_details(pm[i:i + 1500]).values():
            uit['pmid:' + p['pmid']] = (p['abstract'] or '', p.get('auteurs') or [])
    zonder = [it['doi'] for it in items if not it.get('pmid') and it.get('doi')]
    for doi, w in O.openalex_per_doi(zonder).items():
        uit['doi:' + doi] = (O.uit_omgekeerd(w.get('abstract_inverted_index')) if hasattr(O, 'uit_omgekeerd')
                             else omgekeerd(w.get('abstract_inverted_index')), [])
    return uit


def omgekeerd(idx):
    if not idx:
        return ''
    pos = {}
    for woord, plekken in idx.items():
        for p in plekken:
            pos[p] = woord
    return ' '.join(pos[i] for i in sorted(pos))


def jaar(j):
    content = lees(os.path.join(O.ROOT, 'content.json'), {})
    kaart_ids = {c['id'] for c in content.get('index', [])}
    d = json.load(open(os.path.join(ARCH, f'{j}.json'), encoding='utf-8'))
    items = d['items']
    t0 = time.time()
    abs_ = abstracts_voor(items)
    print(f'{j}: {len(items)} publicaties, {len(abs_)} abstracts ({round(time.time() - t0)} s)')
    uit, tel = [], Counter()
    for it in items:
        a, au = abs_.get('pmid:' + str(it.get('pmid')), abs_.get('doi:' + str(it.get('doi')), ('', [])))
        s = screen(it, a, kaart_ids, set(it.get('kaarten') or []))
        tel[(s['besluit'], s['niveau'])] += 1
        rec = {'doi': it.get('doi'), 'pmid': it.get('pmid'), 'titel': it['titel'], 'blad': it.get('blad'), 'jaar': j,
               'issn': it.get('issn'), 'lijkt_op': it.get('lijkt_op'), **s}
        if au:
            rec['auteurs'] = [au[0], au[-1]] if len(au) > 1 else au[:1]
        if (s['niveau'] in ('A', 'B') or s.get('grens')) and a:
            rec['abstract'] = a
        if s['besluit'] == 'uitsluiten':
            rec = {k: rec[k] for k in ('doi', 'pmid', 'titel', 'jaar', 'blad', 'besluit', 'reden', 'opzet', 'grens', 'kaarten_tekst',
                                        'tech', 'ziekte', 'abstract', 'n') if rec.get(k) not in (None, [], '')}
        uit.append(rec)
    os.makedirs(SCR, exist_ok=True)
    with open(os.path.join(SCR, f'{j}.json'), 'w', encoding='utf-8') as f:
        json.dump({'jaar': j, 'gescreend': date.today().isoformat(), 'telling': {f'{b}{"-" + n if n else ""}': v for (b, n), v in tel.items()},
                   'items': uit}, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{j}: ' + ', '.join(f'{b}{"-" + n if n else ""} {v}' for (b, n), v in sorted(tel.items(), key=lambda x: str(x))))


# ---------- volledigheid ----------
def oa_batch(ids, sel):
    uit = []
    for i in range(0, len(ids), 50):
        f = 'openalex:' + '|'.join(x.rsplit('/', 1)[-1] for x in ids[i:i + 50])
        r = O.haal('https://api.openalex.org/works?per_page=50&select=' + sel + '&filter=' + urllib.parse.quote(f, safe=':|'))
        uit += (r or {}).get('results', [])
        time.sleep(0.12)
    return uit


def volledigheid():
    content = lees(os.path.join(O.ROOT, 'content.json'), {})
    kaart_ids = {c['id'] for c in content.get('index', [])}
    site, _, _ = O.site_inventaris(content)
    gezien_lijst = lees(os.path.join(O.ROOT, 'pipeline', 'gezien.json'), [])
    gezien = {norm_doi(g.get('doi')) for g in gezien_lijst if g.get('doi')}
    # archiefrecords zonder DOI (alleen PMID) tellen anders altijd als open, ook na een besluit
    gezien |= {'pmid:' + str(g['pmid']).strip() for g in gezien_lijst if g.get('pmid')}
    mijlpalen = {c['doi'] for c in lees(os.path.join(O.ROOT, 'data', 'kandidaten.json'), {}).get('kandidaten', [])
                 if (c.get('routes') or {}).get('terug', 0) >= 2 and c.get('doi')}
    nu = date.today().year
    alles, per_kaart = {}, defaultdict(list)
    jaren, grens, wezen = [], [], defaultdict(list)
    for f in sorted(os.listdir(SCR)):
        if not re.fullmatch(r'\d{4}\.json', f):
            continue
        d = json.load(open(os.path.join(SCR, f), encoding='utf-8'))
        jaren.append({'jaar': d['jaar'], **d['telling']})
        for it in d['items']:
            if it.get('doi'):
                alles[it['doi']] = it
            if it.get('grens'):
                grens.append(it)
            if it.get('tech') is not None and it.get('besluit') == 'uitsluiten':
                for t in (it['tech'] or ['onbekend'])[:1]:
                    if not NIET_IR_ONC.search(it.get('titel') or ''):
                        wezen[(t, it.get('ziekte') or 'overig')].append(it)
            if it['besluit'] != 'uitsluiten':
                for k in it['kaarten'][:2]:
                    per_kaart[k].append(it)
    eerste_j = min((j['jaar'] for j in jaren), default=nu)
    # 1. backward: wat includeerden de meta-analyses per kaart?  2. forward: wat citeert de RCT's?
    vol, gemist_alle = {}, []
    sel = 'id,doi,title,publication_year,type,abstract_inverted_index,primary_location'
    for k in sorted(per_kaart):
        metas = sorted([x for x in per_kaart[k] if x.get('opzet') in ('meta', 'meta_rct') and x.get('doi')], key=lambda x: -x['jaar'])[:40]
        rcts = sorted([x for x in per_kaart[k] if x.get('opzet') in ('rct', 'meta_rct') and x.get('doi')], key=lambda x: -x['jaar'])[:30]
        if not metas and not rcts:
            continue
        refs = set()
        for w in O.openalex_per_doi([m['doi'] for m in metas]).values():
            refs |= set(w.get('referenced_works') or [])
        werken = oa_batch(sorted(refs), sel)
        oa_rct = [w['id'].rsplit('/', 1)[-1] for w in O.openalex_per_doi([r['doi'] for r in rcts]).values() if w.get('id')]
        for i in range(0, len(oa_rct), 40):
            r = O.haal('https://api.openalex.org/works?per_page=200&select=' + sel + '&filter='
                       + urllib.parse.quote('cites:' + '|'.join(oa_rct[i:i + 40]) + ',type:article', safe=':|,'))
            werken += (r or {}).get('results', [])
        relevant, gevonden, gemist = 0, 0, []
        gehad = set()
        for w in werken:
            doi = norm_doi(w.get('doi'))
            if not doi or doi in gehad or (w.get('publication_year') or 0) < eerste_j:
                continue
            gehad.add(doi)
            titel = O.schoon(w.get('title') or '')
            a = omgekeerd(w.get('abstract_inverted_index'))
            if not (TERMEN.search(titel + ' ' + a) and ONCO.search(titel + ' ' + a)):
                continue
            s = screen({'titel': titel, 'opzet': None}, a, kaart_ids, {k})
            if s['besluit'] == 'uitsluiten' or k not in s['kaarten']:
                continue
            relevant += 1
            if doi in alles or doi in site:
                gevonden += 1
            else:
                g = {'doi': doi, 'titel': titel, 'jaar': w.get('publication_year'),
                     'blad': ((w.get('primary_location') or {}).get('source') or {}).get('display_name'),
                     'bron': 'sneeuwbal', **s}
                if a and s['niveau'] in ('A', 'B'):
                    g['abstract'] = a
                gemist.append(g)
                per_kaart[k].append(g)
        vol[k] = {'meta_analyses': len(metas), 'rcts': len(rcts), 'relevant_via_sneeuwbal': relevant, 'al_gevonden': gevonden,
                  'recall': round(gevonden / relevant, 2) if relevant else None,
                  'gemist': [{x: g.get(x) for x in ('doi', 'titel', 'jaar', 'opzet', 'niveau')} for g in gemist]}
        gemist_alle += gemist
        print(f'{k}: {len(metas)} meta, {len(rcts)} RCT, {relevant} relevant via sneeuwbal, recall {vol[k]["recall"]}, gemist {len(gemist)}')
    dubbele_cohorten(per_kaart)
    schrijf_extra(grens, wezen, gemist_alle, per_kaart, site, gezien, nu)
    # overzicht zonder plafond: alles wat ingesloten is en nog niet beoordeeld
    kaarten = {}
    rang = {'A': 0, 'B': 1, 'C': 2, None: 3}
    for k, its in per_kaart.items():
        kand, op_site = [], 0
        dubbel = set()
        for it in its:
            sleutel = it.get('doi') or it.get('pmid') or it['titel']
            if sleutel in dubbel:
                continue
            dubbel.add(sleutel)
            if it.get('doi') and it['doi'] in site:
                op_site += 1
                continue
            if (it.get('doi') and it['doi'] in gezien) or (it.get('pmid') and 'pmid:' + str(it['pmid']) in gezien):
                continue
            w, label = tijdweging({'jaar': it['jaar'], 'opzet': it.get('opzet'), 'doi': it.get('doi')}, mijlpalen, nu)
            score = GEWICHT.get(it.get('opzet') if it.get('opzet') in GEWICHT else None, 2) + min(4, (it.get('n') or 0) // 100) \
                + (2 if it.get('vergelijkend') else 0) + (1 if it.get('getallen') else 0) + w
            c = {x: it.get(x) for x in ('doi', 'pmid', 'titel', 'blad', 'jaar', 'opzet', 'n', 'studies', 'niveau',
                                        'vergelijkend', 'besluit', 'reden', 'lijkt_op', 'bron') if it.get(x) not in (None, False)}
            c['score'] = round(score, 1)
            if label:
                c['tijdperk'] = label
            if it.get('zelfde_cohort'):
                c['mogelijk_zelfde_cohort_als'] = it['zelfde_cohort']
            kand.append(c)
        # nieuwste eerst: de recentste literatuur komt het eerst op de site
        kand.sort(key=lambda x: (rang.get(x.get('niveau')), -x['jaar'], -x['score']))
        kaarten[k] = {'ingesloten': len(dubbel), 'op_site': op_site, 'te_beoordelen': len(kand),
                      'per_niveau': dict(Counter(x.get('niveau') or '?' for x in kand)),
                      'volledigheid': {x: vol.get(k, {}).get(x) for x in ('recall', 'relevant_via_sneeuwbal', 'al_gevonden')},
                      'kandidaten': kand}
    with open(os.path.join(ARCH, 'overzicht.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(), 'jaren': jaren,
                   'uitleg': 'Gescreend op titel en abstract met vaste criteria (zie pipeline/screening.py), zonder plafond per kaart. '
                             'niveau A = (meta-analyse van) RCT, meta-analyse van ≥3 studies, gecorrigeerd vergelijkend cohort of '
                             'prospectief n≥30; B = retrospectief n≥50, vergelijkend of prospectief; C = overige ingesloten. '
                             'besluit "twijfel" = geen abstract. bron "sneeuwbal" = gevonden via de referenties van meta-analyses of '
                             'via artikelen die RCT\'s citeren, en niet via de zoekvraag. Abstracts van A en B staan in '
                             'data/archief/screening/JJJJ.json en data/archief/gemist.json. Tijdweging als in archief.py.',
                   'kaarten': dict(sorted(kaarten.items(), key=lambda kv: -kv[1]['per_niveau'].get('A', 0)))},
                  f, ensure_ascii=False, indent=1)
    with open(os.path.join(ARCH, 'volledigheid.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(),
                   'uitleg': 'recall = deel van de relevante studies uit de referenties van meta-analyses en uit artikelen die '
                             'RCT\'s citeren, dat onze zoekvraag al vond. Onder 0,9: zoekvraag of tijdschriftenlijst verbreden.',
                   'kaarten': vol}, f, ensure_ascii=False, indent=1)
    with open(os.path.join(ARCH, 'gemist.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(), 'items': gemist_alle}, f, ensure_ascii=False, separators=(',', ':'))
    tot = Counter()
    for v in kaarten.values():
        tot.update(v['per_niveau'])
    print('overzicht:', len(kaarten), 'kaarten;', dict(tot), '; gemist via sneeuwbal:', len(gemist_alle))


def woorden(t):
    return {w for w in re.findall(r'[a-z]{4,}', (t or '').lower())} - {'with', 'from', 'after', 'patients', 'study', 'treatment',
                                                                     'versus', 'outcomes', 'results', 'analysis', 'cancer'}


def dubbele_cohorten(per_kaart):
    """Zelfde groep, zelfde ziekte en techniek, kort na elkaar, vergelijkbare n: vaak hetzelfde
    cohort (update, subgroep of andere eindpunten). Markeren, niet weggooien."""
    paren = 0
    for k, its in per_kaart.items():
        groepen = defaultdict(list)
        for it in its:
            if it.get('opzet') in ('meta', 'meta_rct', 'review') or not it.get('auteurs'):
                continue
            for naam in set(it['auteurs']):
                groepen[naam.lower()].append(it)
        for naam, g in groepen.items():
            if len(g) < 2:
                continue
            g.sort(key=lambda x: x['jaar'])
            for i, a in enumerate(g):
                for b in g[i + 1:]:
                    if b['jaar'] - a['jaar'] > 5:
                        break
                    na, nb = a.get('n') or 0, b.get('n') or 0
                    n_ok = na and nb and min(na, nb) / max(na, nb) >= 0.5
                    wa, wb = woorden(a['titel']), woorden(b['titel'])
                    sim = len(wa & wb) / max(1, len(wa | wb))
                    if (n_ok and sim >= 0.2) or sim >= 0.45:
                        for x, y in ((a, b), (b, a)):
                            sl = y.get('doi') or y.get('pmid')
                            if sl and sl not in x.setdefault('zelfde_cohort', []):
                                x['zelfde_cohort'].append(sl)
                        paren += 1
    print('mogelijk dubbele cohorten:', paren, 'paren')


def schrijf_extra(grens, wezen, gemist, per_kaart, site, gezien, nu):
    # 2. grensgevallen voor de modelscreening in de archiefronde
    open_ = [g for g in grens if not ((g.get('doi') or '') in site or (g.get('doi') or '') in gezien
                                     or (g.get('pmid') and 'pmid:' + str(g['pmid']) in gezien))]
    rang = {'sterke opzet maar geen kaart op regels': 0, 'opzet onbekend': 1, 'n rond de grens A/B': 2, 'geen abstract': 3}
    open_.sort(key=lambda g: (rang.get(g['grens'], 9), -g['jaar']))
    with open(os.path.join(ARCH, 'grens.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(), 'telling': dict(Counter(g['grens'] for g in open_)),
                   'uitleg': 'Grensgevallen van de automatische screening: de archiefronde beslist hier zelf op abstract.',
                   'items': open_}, f, ensure_ascii=False, separators=(',', ':'))
    # 3. weesonderwerpen: IR-oncologie zonder kaart, geclusterd op techniek x ziekte
    clusters = []
    for (tech, ziekte), its in wezen.items():
        if len(its) < 15:
            continue
        recent = sum(1 for x in its if x['jaar'] >= nu - 3)
        sterk = [x for x in its if x.get('opzet') in ('rct', 'meta_rct', 'meta', 'gecorrigeerd')]
        clusters.append({'techniek': tech, 'ziekte': ziekte, 'aantal': len(its), 'laatste_3_jaar': recent,
                         'groei': round(recent / max(1, len(its) - recent) * (len({x['jaar'] for x in its}) / 3), 2),
                         'rct_meta': len(sterk),
                         'voorbeelden': [{x2: x.get(x2) for x2 in ('doi', 'pmid', 'titel', 'jaar', 'opzet')} for x in
                                         sorted(its, key=lambda x: (x.get('opzet') not in ('rct', 'meta_rct', 'meta'), -x['jaar']))[:8]]})
    clusters.sort(key=lambda c: -(c['rct_meta'] * 3 + c['laatste_3_jaar']))
    with open(os.path.join(ARCH, 'wezen.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(),
                   'uitleg': 'Literatuur over IR in de oncologie die bij geen enkele kaart past, per techniek en ziekte. '
                             'De verkenningsronde beoordeelt of een cluster een conceptkaart verdient.', 'clusters': clusters},
                  f, ensure_ascii=False, indent=1)
    # 4. zoekvraag-advies: waarom misten we de sneeuwbalvondsten?
    bladen = Counter(g.get('blad') for g in gemist if g.get('blad'))
    zonder_term = [g for g in gemist if not TERMEN.search(g['titel'])]
    termen = Counter()
    for g in zonder_term:
        termen.update(woorden(g['titel']))
    with open(os.path.join(ARCH, 'zoekvraag-advies.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(), 'gemist_totaal': len(gemist),
                   'uitleg': 'Tijdschriften waar we herhaaldelijk relevante studies misten (kandidaat voor bronnen.json), en '
                             'woorden in titels van gemiste studies zonder herkende IR-term (kandidaat voor de PubMed-zoekvraag). '
                             'De verkenningsronde past bronnen.json aan; de maandronde controleert het effect op de recall.',
                   'tijdschriften': [{'blad': b, 'gemist': n} for b, n in bladen.most_common(25) if n >= 2],
                   'zonder_ir_term': len(zonder_term),
                   'woorden': [{'woord': w, 'n': n} for w, n in termen.most_common(40) if n >= 3]}, f, ensure_ascii=False, indent=1)
    print('grens', len(open_), '; weesclusters', len(clusters), '; gemist zonder IR-term', len(zonder_term))


if __name__ == '__main__':
    if '--volledigheid' in sys.argv:
        volledigheid()
    else:
        jaar(int(sys.argv[sys.argv.index('--jaar') + 1]))
