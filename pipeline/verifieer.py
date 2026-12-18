#!/usr/bin/env python3
"""Haalt exacte bibliografische gegevens op voor de verwijzingen die de integriteitscontrole
markeerde (titel_afwijkend, titel_onvindbaar): PubMed (PMID uit de link), Europe PMC (PMCID),
Crossref (DOI uit de link) en anders de drie beste Crossref-treffers op titel.
Schrijft data/bronnen/verificatie.json; corrigeren gebeurt door een mens of de maandronde."""
import json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ophalen as O  # noqa: E402

def crossref_doi(doi):
    r = O.haal('https://api.crossref.org/works/' + urllib.parse.quote(doi))
    m = (r or {}).get('message') or {}
    return {'bron': 'crossref', 'doi': m.get('DOI'), 'titel': (m.get('title') or [''])[0],
            'tijdschrift': (m.get('container-title') or [''])[0], 'jaar': ((m.get('issued') or {}).get('date-parts') or [[None]])[0][0],
            'eerste_auteur': ((m.get('author') or [{}])[0]).get('family')} if m else None

def main():
    d = json.load(open(os.path.join(O.BRON, 'integriteit.json')))
    uit = []
    for x in d.get('titel_afwijkend', []) + d.get('titel_onvindbaar', []):
        u, res = x['url'], []
        m = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', u)
        if m:
            for p in O.pubmed_details([m.group(1)]).values():
                res.append({'bron': 'pubmed', 'pmid': p['pmid'], 'doi': p['doi'], 'titel': p['titel'], 'tijdschrift': p['tijdschrift'],
                            'jaar': p['jaar'], 'eerste_auteur': (p['auteurs'] or [''])[0]})
        m = re.search(r'(PMC\d+)', u)
        if m:
            r = O.haal('https://www.ebi.ac.uk/europepmc/webservices/rest/search?format=json&resultType=lite&query=PMCID:' + m.group(1))
            for w in (r or {}).get('resultList', {}).get('result', [])[:1]:
                res.append({'bron': 'europepmc', 'pmid': w.get('pmid'), 'doi': w.get('doi'), 'titel': w.get('title'),
                            'tijdschrift': w.get('journalTitle'), 'jaar': w.get('pubYear'), 'eerste_auteur': (w.get('authorString') or '').split(',')[0]})
        m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', u)
        if m:
            c = crossref_doi(m.group(1))
            if c: res.append(c)
        if not res:
            r = O.haal('https://api.crossref.org/works?rows=3&select=DOI,title,container-title,issued,author&query.bibliographic='
                       + urllib.parse.quote(x['titel_site'][:250]))
            for w in (r or {}).get('message', {}).get('items', []):
                res.append({'bron': 'crossref-zoek', 'doi': w.get('DOI'), 'titel': (w.get('title') or [''])[0],
                            'tijdschrift': (w.get('container-title') or [''])[0],
                            'jaar': ((w.get('issued') or {}).get('date-parts') or [[None]])[0][0],
                            'eerste_auteur': ((w.get('author') or [{}])[0]).get('family')})
        uit.append({**x, 'gevonden': res})
        time.sleep(0.4)
    O.schrijf('verificatie.json', {'items': uit})
    for i in uit:
        print('\n#', i['kaart'], '|', i['titel_site'][:90])
        for g in i['gevonden']:
            print('   ', g['bron'], '|', g.get('eerste_auteur'), '|', g.get('jaar'), '|', g.get('tijdschrift'), '|', g.get('doi'), '|', (g.get('titel') or '')[:150])

if __name__ == '__main__':
    main()
