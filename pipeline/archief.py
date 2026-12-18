#!/usr/bin/env python3
"""Archief: tien jaar IR-oncologieliteratuur, per jaar opgehaald, gefilterd en aan kaarten gekoppeld.

Los van de dagelijkse stroom (data/bronnen/nieuw.json): het archief is een voorraad waar
de kaartenronde uit put, de sterkste studies per kaart eerst. Abstracts worden alleen
tijdens het rekenen gebruikt en niet bewaard (op de beste na: die haalt abstracts.json).

Bronnen per jaar:
  - PubMed met de zoekvraag uit pipeline/bronnen.json (publicatiedatum in dat jaar),
    per maand als een jaar meer dan 9000 treffers heeft;
  - Crossref voor de interventieradiologische tijdschriften (groep A).

Schrijft data/archief/JJJJ.json (compact) en, met --overzicht, data/archief/overzicht.json:
per kaart het aantal treffers per jaar en opzet, en de 40 sterkste die nog niet op de site
of in gezien.json staan.

Gebruik: python3 pipeline/archief.py --jaar 2019
         python3 pipeline/archief.py --overzicht
"""
import json, os, re, sys, time, urllib.parse
from collections import Counter, defaultdict
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ophalen as O  # noqa: E402
from sneeuwbal import TERMEN, ONCO, lees, norm_doi  # noqa: E402

ROOT = O.ROOT
ARCH = os.path.join(ROOT, 'data', 'archief')

OPZET_PM = [('meta_rct', r'meta-analysis.*randomi|randomi.*meta-analysis'), ('meta', r'Meta-Analysis|Systematic Review'),
            ('rct', r'Randomized Controlled Trial'), ('prosp', r'Clinical Trial|Multicenter Study|Comparative Study'),
            ('review', r'^Review$'), ('serie', r'Case Reports')]
OPZET_TITEL = [('meta_rct', r'meta-analys\w* of randomi'), ('rct', r'randomi[sz]ed|phase (iii|3)\b'),
               ('meta', r'meta-analys|systematic review'), ('prosp', r'prospective|phase (ii|2)\b'),
               ('retro', r'retrospective|cohort|propensity|population-based|registry|national database'),
               ('review', r'\breview\b|state of the art|update on|overview'), ('serie', r'case report|case series')]
GEWICHT = {'meta_rct': 10, 'rct': 9, 'meta': 7, 'prosp': 5, 'retro': 3, 'serie': 0, 'review': 1, None: 2}
WEG = re.compile(r'^(erratum|correction|corrigendum|reply|response to|comment on|retraction|letter)', re.I)


def opzet(titel, typen):
    t = ' | '.join(typen or [])
    for naam, rx in OPZET_TITEL[:3]:
        if re.search(rx, titel, re.I):
            return naam
    for naam, rx in OPZET_PM:
        if re.search(rx, t, re.I if naam not in ('review',) else 0):
            if naam == 'review' and 'Systematic' in t:
                continue
            return naam
    for naam, rx in OPZET_TITEL[3:]:
        if re.search(rx, titel, re.I):
            return naam
    return None


def pubmed_jaar(term, jaar):
    ids = []
    vensters = [(f'{jaar}/01/01', f'{jaar}/12/31')]
    r = O.haal('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=0&datetype=pdat'
               f'&mindate={jaar}/01/01&maxdate={jaar}/12/31&term=' + urllib.parse.quote(term))
    n = int((r or {}).get('esearchresult', {}).get('count', 0))
    if n > 9000:
        vensters = [(f'{jaar}/{m:02d}/01', f'{jaar}/{m:02d}/31') for m in range(1, 13)]
    for van, tot in vensters:
        start = 0
        while True:
            r = O.haal('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=5000'
                       f'&retstart={start}&datetype=pdat&mindate={van}&maxdate={tot}&term=' + urllib.parse.quote(term))
            blok = (r or {}).get('esearchresult', {}).get('idlist', [])
            ids += blok
            start += 5000
            if len(blok) < 5000 or start >= 9999:
                break
            time.sleep(0.4)
        time.sleep(0.4)
    return n, sorted(set(ids))


def crossref_jaar(issns, jaar):
    uit = []
    f = ','.join([f'from-pub-date:{jaar}-01-01', f'until-pub-date:{jaar}-12-31', 'type:journal-article'] + [f'issn:{x}' for x in issns])
    cursor = '*'
    for _ in range(80):
        r = O.haal('https://api.crossref.org/works?filter=' + urllib.parse.quote(f, safe=':,-') + '&rows=1000&cursor='
                   + urllib.parse.quote(cursor) + '&select=DOI,title,container-title,ISSN,published,abstract')
        if not r:
            break
        items = r.get('message', {}).get('items', [])
        uit += items
        cursor = r.get('message', {}).get('next-cursor')
        if not items or not cursor:
            break
        time.sleep(1)
    return uit


def jaar_ophalen(jaar):
    bronnen = lees(os.path.join(ROOT, 'pipeline', 'bronnen.json'), {})
    content = lees(os.path.join(ROOT, 'content.json'), {})
    slim = O.slimme_context(content)
    t0 = time.time()
    n_pm, ids = pubmed_jaar(bronnen['pubmed_zoekvraag'], jaar)
    print(f'{jaar}: PubMed {n_pm} treffers, {len(ids)} opgehaald')
    items = {}

    def voeg(doi, pmid, titel, abstract, blad, issn, typen, bron, groep):
        titel = O.schoon(titel)
        if not titel or WEG.search(titel):
            return
        tekst = titel + ' ' + (abstract or '')
        if groep == 'groep_a':
            if not ONCO.search(tekst):
                return
        elif not (TERMEN.search(tekst) and ONCO.search(tekst)):
            return
        doi = norm_doi(doi) or None
        k = doi or ('pmid:' + str(pmid))
        it = items.get(k)
        if not it:
            it = items[k] = {'doi': doi, 'pmid': pmid, 'titel': titel, 'blad': blad, 'issn': issn, 'jaar': jaar, 'bron': [], 'typen': typen or []}
        if bron not in it['bron']:
            it['bron'].append(bron)
        it['_t'] = (it.get('_t') or '') + ' ' + tekst
        if pmid and not it.get('pmid'):
            it['pmid'] = pmid

    for i in range(0, len(ids), 1000):
        for p in O.pubmed_details(ids[i:i + 1000]).values():
            voeg(p['doi'], p['pmid'], p['titel'], p['abstract'], p['tijdschrift'], p['issn'], p['pubmed_typen'], 'pubmed', 'pubmed')
        print(f'  PubMed {min(i + 1000, len(ids))}/{len(ids)}  ({round(time.time() - t0)} s)')
    groep_a = [t['issn'] for t in bronnen.get('groep_a', [])]
    for w in crossref_jaar(groep_a, jaar):
        issn = next((x for x in w.get('ISSN', []) if x in groep_a), None)
        voeg(w.get('DOI'), None, (w.get('title') or [''])[0], O.schoon(w.get('abstract')), (w.get('container-title') or [''])[0],
             issn, [], 'tijdschrift', 'groep_a')
    uit = []
    for it in items.values():
        t = it.pop('_t')
        best = slim['kaarten'].beste(t, top=3)
        it['kaarten'] = [k for sc, k in best if sc >= max(0.06, best[0][0] * 0.6)] if best else []
        it['kscore'] = best[0][0] if best else 0
        it['opzet'] = opzet(it['titel'], it.pop('typen'))
        n = re.search(r'\b(\d{2,5})\s+(patients|participants|subjects|tumou?rs|lesions)\b', t)
        it['n'] = int(n.group(1)) if n else None
        lijkt = slim['pubs'].beste(t, top=1)
        if lijkt and lijkt[0][0] >= 0.5:
            it['lijkt_op'] = lijkt[0][1]
        it['score'] = round(GEWICHT.get(it['opzet'], 2) + 8 * min(it['kscore'], 0.3) / 0.3 + (2 if it['issn'] in groep_a else 0)
                            + (min(4, (it['n'] or 0) // 100) if it['opzet'] not in ('review', 'serie') else 0), 1)
        uit.append(it)
    uit.sort(key=lambda x: -x['score'])
    os.makedirs(ARCH, exist_ok=True)
    with open(os.path.join(ARCH, f'{jaar}.json'), 'w', encoding='utf-8') as f:
        json.dump({'jaar': jaar, 'opgehaald': date.today().isoformat(), 'pubmed_treffers': n_pm, 'items': uit},
                  f, ensure_ascii=False, separators=(',', ':'))
    print(f'{jaar}: {len(uit)} relevante publicaties, {sum(1 for x in uit if x["kaarten"])} gekoppeld aan een kaart, '
          f'{round(time.time() - t0)} s')


def tijdweging(it, mijlpalen, nu):
    """Zoals een hoogleraar oude literatuur weegt: na tien jaar telt een studie steeds minder,
    RCT's en meta-analyses half zo snel, en een mijlpaal (aangehaald door minstens twee
    publicaties op de site) niet minder."""
    leeftijd = nu - it['jaar']
    if it.get('doi') in mijlpalen:
        return 2.0, 'mijlpaal'
    if leeftijd <= 10:
        return 0.0, None
    tempo = 0.2 if it['opzet'] in ('rct', 'meta_rct', 'meta') else 0.45
    return -round((leeftijd - 10) * tempo, 1), ('historisch' if leeftijd > 15 else 'ouder')


def overzicht():
    content = lees(os.path.join(ROOT, 'content.json'), {})
    nu = date.today().year
    mijlpalen = set()
    for c in lees(os.path.join(ROOT, 'data', 'kandidaten.json'), {}).get('kandidaten', []):
        if (c.get('routes') or {}).get('terug', 0) >= 2 and c.get('doi'):
            mijlpalen.add(c['doi'])
    gezien = {norm_doi(g.get('doi')) for g in lees(os.path.join(ROOT, 'pipeline', 'gezien.json'), []) if g.get('doi')}
    site, _, _ = O.site_inventaris(content)
    per_kaart = defaultdict(lambda: {'per_jaar': Counter(), 'per_opzet': Counter(), 'op_site': 0, 'kandidaten': []})
    totaal, jaren = Counter(), []
    for f in sorted(os.listdir(ARCH)):
        if not re.fullmatch(r'\d{4}\.json', f):
            continue
        d = json.load(open(os.path.join(ARCH, f), encoding='utf-8'))
        jaren.append({'jaar': d['jaar'], 'pubmed_treffers': d.get('pubmed_treffers'), 'relevant': len(d['items'])})
        for it in d['items']:
            totaal[it['opzet'] or 'onbekend'] += 1
            for k in it['kaarten'][:1]:
                pk = per_kaart[k]
                pk['per_jaar'][d['jaar']] += 1
                pk['per_opzet'][it['opzet'] or 'onbekend'] += 1
                if it['doi'] and it['doi'] in site:
                    pk['op_site'] += 1
                elif not (it['doi'] and it['doi'] in gezien) and it['opzet'] not in ('serie', 'review'):
                    w, label = tijdweging(it, mijlpalen, nu)
                    k_ = {x: it.get(x) for x in ('doi', 'pmid', 'titel', 'blad', 'jaar', 'opzet', 'n', 'lijkt_op')}
                    k_['score'] = round(it['score'] + w, 1)
                    if label:
                        k_['tijdperk'] = label
                    pk['kandidaten'].append(k_)
    kaarten = {}
    for k, pk in per_kaart.items():
        pk['kandidaten'].sort(key=lambda x: (-x['score'], -x['jaar']))
        kaarten[k] = {'totaal': sum(pk['per_jaar'].values()), 'op_site': pk['op_site'], 'per_jaar': dict(sorted(pk['per_jaar'].items())),
                      'per_opzet': dict(pk['per_opzet']),
                      'rct_meta_niet_op_site': sum(1 for x in pk['kandidaten'] if x['opzet'] in ('rct', 'meta', 'meta_rct')),
                      'kandidaten': pk['kandidaten'][:40]}
    zonder = sum(1 for f in os.listdir(ARCH) if re.fullmatch(r'\d{4}\.json', f))
    with open(os.path.join(ARCH, 'overzicht.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': date.today().isoformat(), 'jaren': jaren, 'per_opzet': dict(totaal),
                   'uitleg': 'Per kaart: hoeveel archiefpublicaties er (als eerste kaart) bij horen, hoeveel daarvan op de site staan, '
                             'en de 40 sterkste die nog niet op de site of in gezien.json staan. De kaartenronde put hieruit. '
                             'De score weegt de leeftijd: na 10 jaar telt een studie steeds minder (RCT en meta-analyse half zo snel); '
                             'tijdperk "mijlpaal" = aangehaald door minstens twee site-publicaties en niet afgewaardeerd; '
                             '"historisch" = ouder dan 15 jaar: beoordeel of techniek en zorgpad nog vergelijkbaar zijn.',
                   'kaarten': dict(sorted(kaarten.items(), key=lambda kv: -kv[1]['rct_meta_niet_op_site']))},
                  f, ensure_ascii=False, indent=1)
    print(f'overzicht: {zonder} jaren, {sum(totaal.values())} publicaties, {len(kaarten)} kaarten')


if __name__ == '__main__':
    if '--overzicht' in sys.argv:
        overzicht()
    else:
        jaar_ophalen(int(sys.argv[sys.argv.index('--jaar') + 1]))
