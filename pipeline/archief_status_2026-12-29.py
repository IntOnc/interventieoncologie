import json
p='pipeline/status.json'
s=json.load(open(p))
s['rondes']['archief']={"datum":"2026-12-29","geslaagd":True,"klaar":False,
"kaart":"hcc-tace (niveau A, 2008 tot 2006) en grensgevallen 2025","venster_van":"1996-01-01","venster_tot":"2026-12-31",
"bekeken":80,"beoordeeld":80,"opgenomen":3,"gezien_archief":11,"afgewezen":66,"uitgesteld":0,"wacht_op_index":0,"tekstwijzigingen":2,
"open_niveau_A":154,"open_niveau_A_per_kaart":{"hcc-tace":154},"open_grensgevallen":13188,
"werkers":[{"werker":1,"kaart":"hcc-tace","beoordeeld":40,"opgenomen":2,"gezien_archief":6,"afgewezen":32,"tekstwijzigingen":2},
{"werker":2,"kaart":"grensgevallen 2025 (opzet onbekend met kaarthint)","beoordeeld":40,"opgenomen":1,"gezien_archief":5,"afgewezen":34,"tekstwijzigingen":0}],
"toelichting":"Twee werkers, geen conflicten, geen webophalingen. Opgenomen: FFCD 9402 en ionisch tegen niet-ionisch contrast (hcc-tace), pathologiestudie marges (thyroid-ablatie). Signalering: bl van hcc-tace noemt de negatieve FFCD 9402 niet."}
json.dump(s,open(p,'w'),ensure_ascii=False,indent=1);open(p,'a').write("\n")
