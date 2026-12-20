import json
p=json.load(open('pipeline/paginamodel.json'))
assert all(x['status']=='af' and x.get('opzet2') for x in p['paginas'])
p['klaar']=True
json.dump(p,open('pipeline/paginamodel.json','w'),ensure_ascii=False,indent=1); open('pipeline/paginamodel.json','a').write('\n')
s=json.load(open('pipeline/status.json'))
s['rondes']['paginamodel']={"datum":"2026-12-20","geslaagd":True,"venster_van":"2026-12-20","venster_tot":"2026-12-20","bekeken":2,"opgenomen":0,"tekstwijzigingen":31,
 "toelichting":"Inhaalslag paginamodel (ronde per kaart, 02:37): twee werkers parallel. crc-ire en lymfocele naar status af met opzet2 (lay 2) in nl en en; crc-ire met vgl_sam ire|rfa (kleine RCT, ongunstig), lymfocele met Moussa (ongecorrigeerd) als vgl_res met kanttekening. Geen omvangoverschrijding op beide pagina's. Alle 41 pagina's af en in opzet 2: klaar op true. Richtlijnendatabase en CIRSE (Springer) niet te openen via WebFetch; gl_kort crc-ire volgt het bestaande standpunt. Nog over een omvanggrens (al af): crc-ablatie, hcc-tace, hcc-ablatie, hcc-tare, cca-biliair, long-ablatie, biopsie, gastrostomie."}
json.dump(s,open('pipeline/status.json','w'),ensure_ascii=False,indent=2); open('pipeline/status.json','a').write('\n')
