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
A=sum(tot.values()); print(A,og,tot.most_common(10))
W=[("hcc-tace",40,2,19,18,0,1,4),("hcc-ablatie",40,3,20,17,0,0,6),("hcc-tare",40,2,23,14,1,0,3),("cca-biliair",40,4,13,18,1,4,4),("crc-tare",25,2,8,15,0,0,4),("grensgevallen",60,1,7,51,0,1,3)]
ks=["kaart","beoordeeld","opgenomen","gezien_archief","afgewezen","uitgesteld","wacht_op_index","tekstwijzigingen"]
werk=[dict(werker=i+1,**dict(zip(ks,w))) for i,w in enumerate(W)]
s=lambda f:sum(w[f] for w in werk)
st=json.load(open('pipeline/status.json'))
st['rondes']['archief']={"datum":"2026-12-19","geslaagd":True,"klaar":False,
 "kaart":"hcc-tace, hcc-ablatie, hcc-tare, cca-biliair, crc-tare + grensgevallen","venster_van":"1996-01-01","venster_tot":"2026-12-31",
 "bekeken":s("beoordeeld"),"beoordeeld":s("beoordeeld"),"opgenomen":s("opgenomen"),"gezien_archief":s("gezien_archief"),"afgewezen":s("afgewezen"),
 "uitgesteld":s("uitgesteld"),"wacht_op_index":s("wacht_op_index"),"tekstwijzigingen":s("tekstwijzigingen"),
 "open_niveau_A":A,"open_grensgevallen":og,"werkers":werk,
 "toelichting":"Run 23:01, zes werkers parallel op volledige (niet ondiepe) klonen, alle zes gepubliceerd zonder CONFLICTEN (werkers 3, 4 en 5 hadden een tweede aanroep van veilig_publiceren.py nodig na geweigerde pushes door gelijktijdige rondes). hcc-tace: 2020 deels (21 open), Fukami Ann Surg 2020 en Midorikawa World J Surg 2020 opgenomen (resectie beter dan TACE, niet gerandomiseerd). hcc-ablatie: 2019 af, 2018 deels; Lee RCT Ann Surg Treat Res 2018, Rajyaguru JCO 2018, Liu APT 2018 opgenomen; zichtbare tekst 925 woorden, nog boven de grens van 900 (cureren vgl_sam en sterk). hcc-tare: 2016 en 2015 af; pilot-RCT's Pitton CVIR 2015 (leverfalen na SIRT) en Kolligs Liver Int 2015 opgenomen; SEER-Medicare JNCCN 2015 uitgesteld (noemer uit volledige tekst nodig). cca-biliair: tot 2010; Lee CGH 2016 (EUS beter dan PTBD), Wiggers ASO 2015, Li JVIR 2016, Dolak Surg Endosc 2014 opgenomen; Yao RCT stent tegen bypass uitgesteld (noemers kloppen niet). crc-tare: geen open niveau-A meer; Townsend 2016 en fase 2 BJC 2010 opgenomen. Grensgevallen: sterke opzet 2013 af, 2012 deels (17 open); RCT CT-biopsie tegen EBUS (Intern Med J 2012) op biopsie. Nalopen: JVIR-congresabstracts zonder tekst deels als afgewezen in plaats van wacht_op_index; hcc-tace, hcc-ablatie en hcc-tare hebben geen publicaties met bron auto meer. Geen aanvullende webbronnen gebruikt."}
json.dump(st,open('pipeline/status.json','w'),ensure_ascii=False,indent=2)
