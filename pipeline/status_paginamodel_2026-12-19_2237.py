import json
p='pipeline/status.json'; s=json.load(open(p))
s.setdefault('rondes',{})['paginamodel']={"datum":"2026-12-19","geslaagd":True,"venster_van":"2026-12-19","venster_tot":"2026-12-19","bekeken":6,"opgenomen":0,"tekstwijzigingen":6,
 "toelichting":"Inhaalslag paginamodel 22:37, zes werkers: urineweg-drainage, pve, ire-pancreas, effusie-drainage, ect-wervel en bc-cryo herzien en omgezet naar lay 2 (af, opzet2, voordelen). Coordinator: lay 2 in nl en en, geen omvangoverschrijding, elke vergelijking met RCT, meta-analyse of gecorrigeerd cohort heeft vgl_sam. Correcties: ect-wervel Deschamps 2023 retrospectief (niet prospectief); bc-cryo ICE3 getal 96,3% vervangen door bronwaarden (recidief 4,3%, borstkankeroverleving 96,7%); ire-pancreas ESMO-standpunt gecorrigeerd. Niet te openen: NCCN (ire-pancreas), EASL (pve). Nog open: 8 pagina's."}
json.dump(s,open(p,'w'),ensure_ascii=False,indent=1)
