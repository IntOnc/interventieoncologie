import json
p='pipeline/status.json'; s=json.load(open(p))
w=[
 {"werker":1,"kaart":"hcc-tace","beoordeeld":40,"opgenomen":4,"gezien_archief":10,"afgewezen":25,"uitgesteld":1,"wacht_op_index":0,"tekstwijzigingen":4},
 {"werker":2,"kaart":"hcc-ablatie","beoordeeld":41,"opgenomen":5,"gezien_archief":20,"afgewezen":16,"uitgesteld":0,"wacht_op_index":0,"tekstwijzigingen":2},
 {"werker":3,"kaart":"bc-cryo (0 open) + rcc-ablatie","beoordeeld":40,"opgenomen":6,"gezien_archief":28,"afgewezen":6,"uitgesteld":0,"wacht_op_index":0,"tekstwijzigingen":6},
 {"werker":4,"kaart":"hcc-tare","beoordeeld":40,"opgenomen":6,"gezien_archief":20,"afgewezen":14,"uitgesteld":0,"wacht_op_index":0,"tekstwijzigingen":3},
 {"werker":5,"kaart":"effusie-drainage + thyroid-ablatie","beoordeeld":40,"opgenomen":4,"gezien_archief":10,"afgewezen":20,"uitgesteld":6,"wacht_op_index":0,"tekstwijzigingen":5},
 {"werker":6,"kaart":"grensgevallen","beoordeeld":60,"opgenomen":0,"gezien_archief":9,"afgewezen":49,"uitgesteld":0,"wacht_op_index":2,"tekstwijzigingen":0},
]
som=lambda k:sum(x[k] for x in w)
s.setdefault('rondes',{})['archief']={
 "datum":"2026-12-19","geslaagd":True,"klaar":False,
 "kaart":"hcc-tace, hcc-ablatie, rcc-ablatie (bc-cryo leeg), hcc-tare, effusie-drainage + thyroid-ablatie + grensgevallen",
 "venster_van":"1996-01-01","venster_tot":"2026-12-31",
 "bekeken":som('beoordeeld'),"beoordeeld":som('beoordeeld'),"opgenomen":som('opgenomen'),
 "gezien_archief":som('gezien_archief'),"afgewezen":som('afgewezen'),"uitgesteld":som('uitgesteld'),
 "wacht_op_index":som('wacht_op_index'),"tekstwijzigingen":som('tekstwijzigingen'),
 "open_niveau_A":4559,"open_grensgevallen":16778,"werkers":w,
 "toelichting":"Run 4, zes parallelle werkers, geen CONFLICTEN. Open aantallen herteld na ophalen van main (niveau-A-rijen per kaart in overzicht.json, 3897 unieke publicaties; grens.json na aftrek van gezien.json). bc-cryo niveau A is leeg. Crossref en OpenAlex niet bereikbaar (403): sorteermaanden van enkele opnames geschat, auteurs volgen via de nachtelijke Action. Uitgesteld voor cca-biliair: 4 items PTBD tegen endoscopische drainage (o.a. meta-analyse uitzaaiing langs drainagekanaal, WJSO 2019), aanbevolen voor een cca-biliair-run; uitgesteld voor hcc-ablatie: Livraghi 1999; hcc-tace: ASCO-abstract 2024 SBRT+TACE+TKI wacht op volledige publicatie. Signaleringen: rcc-ablatie bl (gelijke kankerspecifieke overleving) staat onder druk van Rivero 2018 en Pecoraro (T1b); effusie-drainage bl '100% technisch succes' en lim overleving 18 dagen tegenover Robson (98%, 38 dagen); hcc-tace mist vergelijkingspaar resectie tegen TACE; hcc-tare results 7 regels (boven maximum); intraoperatieve elektrochemotherapie van levertumoren zonder kaart (verkenning)."}
json.dump(s,open(p,'w'),ensure_ascii=False,indent=1); open(p,'a').write('\n')
