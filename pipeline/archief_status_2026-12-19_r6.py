import json,collections
o=json.load(open('data/archief/overzicht.json'));g=json.load(open('pipeline/gezien.json'))
n=lambda d:(d or '').lower().strip()
sd={n(x.get('doi')) for x in g if n(x.get('doi'))}; sp={str(x.get('pmid')) for x in g if x.get('pmid')}
seen=lambda c:(n(c.get('doi')) in sd) or (c.get('pmid') and str(c['pmid']) in sp)
tot=collections.Counter()
for k,v in o['kaarten'].items():
    for c in v.get('kandidaten',[]):
        if c.get('niveau')=='A' and not seen(c): tot[k]+=1
gr=json.load(open('data/archief/grens.json')); og=sum(1 for i in gr['items'] if not seen(i))
A=sum(tot.values()); print(A,og,tot.most_common(8))
W=[("hcc-tace",40,2,15,23,0,0,3),("hcc-ablatie",40,4,15,21,0,0,6),("crc-ablatie",40,1,14,23,0,0,0),("biopsie",40,2,23,15,0,0,2),("ect",22,6,8,8,0,0,4),("grensgevallen",60,2,3,52,1,2,2)]
ks=["kaart","beoordeeld","opgenomen","gezien_archief","afgewezen","uitgesteld","wacht_op_index","tekstwijzigingen"]
werk=[dict(werker=i+1,**dict(zip(ks,w))) for i,w in enumerate(W)]
s=lambda f:sum(w[f] for w in werk)
st=json.load(open('pipeline/status.json'))
st['rondes']['archief']={"datum":"2026-12-19","geslaagd":True,"klaar":False,
 "kaart":"hcc-tace, hcc-ablatie, crc-ablatie, biopsie, ect + grensgevallen","venster_van":"1996-01-01","venster_tot":"2026-12-31",
 "bekeken":s("beoordeeld"),"beoordeeld":s("beoordeeld"),"opgenomen":s("opgenomen"),"gezien_archief":s("gezien_archief"),"afgewezen":s("afgewezen"),
 "uitgesteld":s("uitgesteld"),"wacht_op_index":s("wacht_op_index"),"tekstwijzigingen":s("tekstwijzigingen"),
 "open_niveau_A":A,"open_grensgevallen":og,"werkers":werk,
 "toelichting":"Run 22:01, zes werkers parallel, alle zes gepubliceerd zonder CONFLICTEN. Open items nu geteld op DOI en PMID (lege DOI telt niet als gezien); werker 3 vond dat archiefrecords zonder DOI eerder stil open of onzichtbaar bleven en liet screening.py ook op PMID vergelijken. Werkermappen waren ondiepe klonen: veilig_publiceren.py kortte wijzigingen.json in, werker 1 herstelde hem met volledige geschiedenis (ffc886a, weer 500 regels); volgende runs eerst git fetch --unshallow. ect heeft geen open niveau-A meer. hcc-tace: 2021 af, 2020 deels; Chen HPB 2020 en Labgaa Liver Cancer 2020 opgenomen. hcc-ablatie: 2019 bijna af (8 open); Chu Liver Int 2019 en Kaibori Ann Surg 2019 (ongunstig voor RFA tegenover resectie), Chu JVIR 2019, Shi Radiology 2019; zichtbare tekst nu 963 woorden, boven de grens, cureren. crc-ablatie: 2004 tot 2018 af, 23 open (1999 tot 2003). biopsie: 2009 tot 2017 af, 34 open. Grensgevallen 2013 bijna af; ect-meta-analyse tumorgrootte (Radiol Oncol 2013) uitgesteld voor opname. Nalopen: sorteersleutel Feng et al. 202306 op hcc-tace was geschat uit PMID-volgorde. Geen aanvullende webbronnen gebruikt."}
json.dump(st,open('pipeline/status.json','w'),ensure_ascii=False,indent=2)
