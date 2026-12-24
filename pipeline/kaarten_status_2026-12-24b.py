import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
D = "2026-12-24"
P = ['cca-biliair', 'conduit-enkelj', 'crc-tare', 'ect-wervel', 'effusie-drainage', 'gastrostomie']
n = json.load(open('pipeline/nagelopen.json'))
for p in P:
    n[p] = D
json.dump(n, open('pipeline/nagelopen.json', 'w'), ensure_ascii=False, indent=1)
s = json.load(open('pipeline/status.json'))
s.setdefault('rondes', {})['kaarten'] = {"datum": D, "geslaagd": True, "venster_van": "2026-12-19", "venster_tot": D,
 "bekeken": 507, "opgenomen": 19, "tekstwijzigingen": 32,
 "toelichting": "Tweede run van vandaag, zes pagina's door zes werkers: cca-biliair (5 opgenomen plus 2 lopende studies, 6 tekstwijzigingen; omvang weer binnen de grens), conduit-enkelj (1, 5), crc-tare (4, 6), ect-wervel (1, 3; omvang weer binnen de grens), effusie-drainage (3, 6; TACTIC), gastrostomie (5, 6; omvang weer binnen de grens). Tien getal_herleiden-taken op andere kaarten (bc-cryo, bot-consolidatie, crc-ablatie, crc-ire, desmoid-cryo, ect) afgehandeld: getallen stonden in het abstract van een andere bron op dezelfde regel (koppeling in slim.py neemt alleen de laatste bron). Archief niveau A op alle zes pagina's compleet. Crossref, OpenAlex en PubTator via curl door de proxy geweigerd, meerdere WebFetch-pogingen geweigerd; nieuwe publicaties daardoor zonder volledige auteurslijst. Open: FOXFIRE-getallen (crc-tare), Wang 2020 en Machnik (effusie-drainage), Sundbom 2023 (gastrostomie) niet in abstract; TESLA-RCT (cca-biliair) wacht_op_index."}
json.dump(s, open('pipeline/status.json', 'w'), ensure_ascii=False, indent=1)
