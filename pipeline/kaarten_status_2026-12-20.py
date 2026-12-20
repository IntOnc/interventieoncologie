import json
D="2026-12-20"
P=['long-ablatie','crc-ablatie','histotripsie','hcc-tace','haic-hcc','rcc-ablatie']
n=json.load(open('pipeline/nagelopen.json'))
for p in P: n[p]=D
json.dump(n,open('pipeline/nagelopen.json','w'),ensure_ascii=False,indent=1)
s=json.load(open('pipeline/status.json'))
s.setdefault('rondes',{})['kaarten']={"datum":D,"geslaagd":True,"venster_van":"2026-12-19","venster_tot":D,
 "bekeken":740,"opgenomen":21,"tekstwijzigingen":29,
 "toelichting":"Zes pagina's door zes werkers: long-ablatie (3 opgenomen, 5 tekstwijzigingen), crc-ablatie (4, 6), histotripsie (2, 3), hcc-tace (2, 5), haic-hcc (2 plus 4 lopende trials, 4), rcc-ablatie (8, 6). Tien taken op andere kaarten nagelopen, negen afgehandeld (55048b11bc biopsie niet). data/kandidaten.json ontbreekt in het repo; api.crossref.org en api.openalex.org gaven 403, dus geen auteurs- of instituutlijsten bij nieuwe publicaties en geen referenties van reviews; diverse WebFetch-pogingen geweigerd."}
json.dump(s,open('pipeline/status.json','w'),ensure_ascii=False,indent=1)
