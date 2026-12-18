#!/usr/bin/env python3
"""Volledige tekst voor open-access-studies van niveau A (Europe PMC).

Een abstract kan rooskleuriger zijn dan het artikel: subgroepen, complicaties, uitval en
lange follow-up staan vaak alleen in de tekst. Voor niveau-A-kandidaten die nog niet
beoordeeld zijn halen we, als het artikel open access is met een licentie die hergebruik
toestaat (CC BY, CC BY-NC, CC0), de secties Methoden, Resultaten en Discussie op.
Niet-open artikelen blijven bij het abstract.

Schrijft data/archief/volledig/<PMCID>.json met bron, licentie en de secties (ingekort),
en data/archief/volledig/index.json (PMID/DOI -> PMCID). Per run maximaal --max artikelen,
zodat het in porties gaat; wat al opgehaald is wordt overgeslagen.
"""
import json, os, re, sys, time, urllib.parse
import xml.etree.ElementTree as ET
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ophalen as O  # noqa: E402

ROOT = O.ROOT
DOEL = os.path.join(ROOT, 'data', 'archief', 'volledig')
TOEGESTAAN = re.compile(r'^cc[ -]?(by|0)(?![ -]?nd)', re.I)
SECTIES = [('methoden', re.compile(r'method|patients and|materials|study design|statistic', re.I)),
           ('resultaten', re.compile(r'result', re.I)),
           ('discussie', re.compile(r'discussion|limitation|conclusion', re.I))]
MAX_TEKENS = {'methoden': 6000, 'resultaten': 9000, 'discussie': 5000}


def tekst(el):
    return re.sub(r'\s+', ' ', ''.join(el.itertext())).strip()


def secties(xml):
    root = ET.fromstring(xml)
    body = root.find('.//body')
    uit = {}
    if body is None:
        return uit
    for sec in body.findall('./sec'):
        titel = tekst(sec.find('title')) if sec.find('title') is not None else ''
        for naam, rx in SECTIES:
            if rx.search(titel):
                stuk = tekst(sec)
                uit[naam] = (uit.get(naam, '') + ' ' + stuk).strip()[:MAX_TEKENS[naam]]
                break
    tabellen = [tekst(t)[:1500] for t in root.findall('.//table-wrap')][:4]
    if tabellen:
        uit['tabellen'] = tabellen
    return uit


def main():
    maxi = int(sys.argv[sys.argv.index('--max') + 1]) if '--max' in sys.argv else 300
    overz = json.load(open(os.path.join(ROOT, 'data', 'archief', 'overzicht.json'), encoding='utf-8'))
    os.makedirs(DOEL, exist_ok=True)
    idxpad = os.path.join(DOEL, 'index.json')
    index = json.load(open(idxpad)) if os.path.exists(idxpad) else {'gezocht': {}, 'artikelen': {}}
    pmids = []
    for k, v in overz['kaarten'].items():
        for c in v['kandidaten']:
            if c.get('niveau') == 'A' and c.get('pmid') and str(c['pmid']) not in index['gezocht']:
                pmids.append(str(c['pmid']))
    pmids = list(dict.fromkeys(pmids))[:maxi * 3]
    print(f'{len(pmids)} niveau-A-kandidaten nog niet gezocht')
    gevonden = 0
    for i in range(0, len(pmids), 80):
        blok = pmids[i:i + 80]
        q = ' OR '.join(f'EXT_ID:{p}' for p in blok) + ' AND SRC:MED'
        r = O.haal('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=core&pageSize=100&query='
                   + urllib.parse.quote(q))
        for p in blok:
            index['gezocht'][p] = date.today().isoformat()
        for res in (r or {}).get('resultList', {}).get('result', []):
            pmcid, lic = res.get('pmcid'), (res.get('license') or '')
            if not pmcid or res.get('isOpenAccess') != 'Y' or not TOEGESTAAN.search(lic) or gevonden >= maxi:
                continue
            x = O.haal(f'https://www.ebi.ac.uk/europepmc/webservices/rest/{pmcid}/fullTextXML', soort='bytes', timeout=60)
            time.sleep(0.3)
            if not x:
                continue
            try:
                s = secties(x)
            except ET.ParseError:
                continue
            if not s:
                continue
            with open(os.path.join(DOEL, f'{pmcid}.json'), 'w', encoding='utf-8') as f:
                json.dump({'pmcid': pmcid, 'pmid': res.get('pmid'), 'doi': (res.get('doi') or '').lower() or None,
                           'titel': res.get('title'), 'licentie': lic, 'bron': f'https://europepmc.org/article/PMC/{pmcid}',
                           'opgehaald': date.today().isoformat(), **s}, f, ensure_ascii=False, separators=(',', ':'))
            index['artikelen'][res.get('pmid') or pmcid] = pmcid
            gevonden += 1
        time.sleep(0.3)
        if gevonden >= maxi:
            break
    json.dump(index, open(idxpad, 'w'), ensure_ascii=False, separators=(',', ':'))
    print(f'{gevonden} volledige teksten opgehaald; totaal {len(index["artikelen"])}')


if __name__ == '__main__':
    main()
