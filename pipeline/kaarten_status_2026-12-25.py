import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
D = "2026-12-25"
P = ['net-embolisatie', 'vertebroplastiek', 'wervel-ablatie', 'hcc-ablatie', 'hcc-tare', 'pve']
def schrijf(p, o):
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1); f.write('\n')
n = json.load(open('pipeline/nagelopen.json'))
for p in P: n[p] = D
schrijf('pipeline/nagelopen.json', n)
a = json.load(open('pipeline/taken-afgehandeld.json'))
if not any(x.get('id') == '76ec234582' for x in a):
    a.append({"id": "76ec234582", "datum": D, "reden": "Paginatitel van de AUA-richtlijn noemt nog de versie 2021 ('Follow Up (2021)'); de kaart citeert AUA 2021, dus geen nieuwe versie. Alleen de schrijfwijze van de titel verschilt."})
    schrijf('pipeline/taken-afgehandeld.json', a)
s = json.load(open('pipeline/status.json'))
s.setdefault('rondes', {})['kaarten'] = {"datum": D, "geslaagd": True, "venster_van": "2026-12-19", "venster_tot": D,
 "bekeken": 759, "opgenomen": 36, "tekstwijzigingen": 33,
 "toelichting": "Zuinige run, zes pagina's door zes werkers: net-embolisatie (8 opgenomen, 6 tekstwijzigingen), vertebroplastiek (3, 5), wervel-ablatie (10, 6; bl: drie kleine RCT's in plaats van 'de enige'), hcc-ablatie (3, 5; archief niveau A compleet, 233 besluiten), hcc-tare (6, 6; nieuwe vergelijking tare|chirurgie), pve (6, 5). Ruim 130 taken afgehandeld, waaronder tien getal_herleiden op andere kaarten en de AUA-richtlijntaak (rcc-ablatie, geen nieuwe versie). Crossref en OpenAlex door de proxy geweigerd (403): nieuwe publicaties zonder volledige auteurs- en instituutlijst, sorteersleutels deels alleen jaar. Signalering: EASL HCC staat op 2018 terwijl een abstract een EASL-richtlijn 2025 noemt (hcc-tare, hcc-ablatie, hcc-tace, pve), niet zelf gelezen; BCLC- en ENETS-links onbereikbaar; recall vertebroplastiek 0,84."}
schrijf('pipeline/status.json', s)
c = json.load(open('content.json'))
print('bijgewerkt was', c.get('bijgewerkt'))
