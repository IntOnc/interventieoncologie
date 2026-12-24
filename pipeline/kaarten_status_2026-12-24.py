import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
D = "2026-12-24"
P = ['bc-cryo', 'bc-lever', 'biopsie', 'bot-ablatie', 'bot-consolidatie', 'cca-arterieel']
n = json.load(open('pipeline/nagelopen.json'))
for p in P:
    n[p] = D
json.dump(n, open('pipeline/nagelopen.json', 'w'), ensure_ascii=False, indent=1)
s = json.load(open('pipeline/status.json'))
s.setdefault('rondes', {})['kaarten'] = {"datum": D, "geslaagd": True, "venster_van": "2026-12-20", "venster_tot": D,
 "bekeken": 649, "opgenomen": 30, "tekstwijzigingen": 34,
 "toelichting": "Zes pagina's door zes werkers: bc-cryo (2 opgenomen, 6 tekstwijzigingen), bc-lever (6, 4), biopsie (5, 6; omvang weer binnen de grens), bot-ablatie (5, 6), bot-consolidatie (6, 6), cca-arterieel (6, 6). Getal_herleiden-taken op de zes pagina's plus tien op andere kaarten afgehandeld (adrenal-ablatie, cca-biliair, conduit-enkelj, crc-ablatie, crc-ire). Archief niveau A op deze pagina's compleet; bot-consolidatie ontbreekt in data/archief/overzicht.json. Veel WebFetch-pogingen geweigerd (Springer, Frontiers, RSNA, nature.com); Radiology 2025 RCT RFA/MWA/cryo bij borstkanker staat op wacht_op_index. Sun 2021 (bc-lever) zonder n: aantal patienten staat niet in het abstract."}
json.dump(s, open('pipeline/status.json', 'w'), ensure_ascii=False, indent=1)
