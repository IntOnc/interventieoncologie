#!/usr/bin/env python3
"""Vult de eerste auteur aan bij publicaties op de kaarten waar die ontbreekt.

Veel verwijzingen staan als uitgeverslink zonder DOI (bijvoorbeeld .../article/S1051-0443(...)/fulltext);
die vindt de auteursdatabase niet. Hier zoeken we per titel bij Crossref, accepteren alleen een
(vrijwel) identieke titel, en schrijven "Achternaam et al." in het zesde veld van de verwijzing,
in de Nederlandse en Engelse versie. Lopende trials en richtlijnen slaan we over: die hebben geen
eerste auteur, maar een opdrachtgever of organisatie.
"""
import difflib, json, os, re, sys, time, urllib.parse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ophalen as O  # noqa: E402

PAD = os.path.join(O.ROOT, 'content.json')


def norm(t):
    return re.sub(r'[^a-z0-9 ]', '', re.sub(r'<[^>]+>', '', (t or '').lower())).strip()


def main():
    c = json.load(open(PAD, encoding='utf-8'))
    web = O.lees(os.path.join(O.ROOT, 'data', 'web.json'), {}).get('pubs', {})
    gedaan = gevonden = 0
    for cid, card in c['cards'].items():
        for kind in ('core', 'latest'):
            nl, en = card['nl'].get(kind, []), card['en'].get(kind, [])
            for i, p in enumerate(nl):
                if len(p) > 5 and p[5]:
                    continue
                u = re.sub(r'^https?://(www\.)?', '', p[2] or '').rstrip('/').lower()
                if u in web or 'clinicaltrials.gov' in u:
                    continue   # de site haalt de auteur dan zelf uit web.json
                gedaan += 1
                r = O.haal('https://api.crossref.org/works?rows=3&select=DOI,title,author&query.bibliographic='
                           + urllib.parse.quote(re.sub(r'<[^>]+>', '', p[0])[:250]))
                time.sleep(0.4)
                for w in (r or {}).get('message', {}).get('items', []):
                    t = (w.get('title') or [''])[0]
                    if difflib.SequenceMatcher(None, norm(t), norm(p[0])).ratio() < 0.92:
                        continue
                    au = [a for a in w.get('author') or [] if a.get('family')]
                    if not au:
                        break
                    label = au[0]['family'] + (' et al.' if len(au) > 1 else '')
                    while len(p) < 6:
                        p.append('')
                    p[5] = label
                    if i < len(en) and en[i][2] == p[2]:
                        while len(en[i]) < 6:
                            en[i].append('')
                        en[i][5] = label
                    gevonden += 1
                    print(f'{cid}/{kind}: {label} — {p[0][:60]}')
                    break
    if gevonden:
        with open(PAD, 'w', encoding='utf-8') as f:
            json.dump(c, f, ensure_ascii=False, indent=1)
            f.write('\n')
    print(f'{gedaan} verwijzingen zonder auteur gezocht, {gevonden} aangevuld')


if __name__ == '__main__':
    main()
