"""Archiefronde 2026-12-20, werker 3: grensgevallen publicatiejaar 2006-2008.
Herhaalbaar: voegt besluiten toe aan pipeline/gezien.json als doi/pmid er nog niet staat.
Geen opnames, geen tekstwijzigingen in content.json."""
import json, os
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DATUM = '2026-12-20'
GK = 'geen kaart: '
# pmid -> (kaart, besluit, reden)
B = {
 '19033699': (None, 'afgewezen', GK + 'overzicht systemische conversietherapie bij irresectabele levermetastasen, geen eigen data, geen IR'),
 '17609306': (None, 'afgewezen', GK + 'radiojodium-restablatie na thyreoidectomie (rhTSH, 1850 tegen 3700 MBq); nucleaire geneeskunde, niet beeldgeleide ablatie'),
 '17509302': (None, 'afgewezen', GK + 'systemische chemotherapie bij castratieresistent prostaatcarcinoom'),
 '17426102': (None, 'afgewezen', GK + 'thyreoglobulinebepalingen in follow-up schildkliercarcinoom'),
 '17468188': (None, 'afgewezen', GK + 'ziekteverzuim bij rhTSH-stimulatie in follow-up schildkliercarcinoom'),
 '19450345': (None, 'afgewezen', GK + 'systematisch overzicht behandeling niet-gemetastaseerd mammacarcinoom, geen cryoablatie'),
 '17607042': (None, 'wacht_op_index', 'geen abstract in de bestanden (radiojodium-restablatie, meta-analyse)'),
 '17375975': (None, 'afgewezen', GK + 'stereotactische radiotherapie bij wervelmetastasen (buiten IR)'),
 '17032718': (None, 'afgewezen', GK + 'activiteit radiojodium voor restablatie, systematische review'),
 '17362642': (None, 'wacht_op_index', 'geen abstract in de bestanden (adjuvante transarteriele chemotherapie na HCC-resectie)'),
 '17845692': ('hcc-ablatie', 'gezien_archief', 'propensity-gematcht cohort resectie tegen percutane ethanolinjectie (116 tegen 116); PEI is geen thermale ablatie en verouderd, de vergelijking ablatie tegen resectie staat beter in de RCT Chen 2006 (Ann Surg) en de recente meta-analyses op de kaart'),
 '17223992': (None, 'afgewezen', GK + 'prognose slecht gedifferentieerd schildkliercarcinoom (chirurgie, radiojodium)'),
 '17085007': (None, 'afgewezen', GK + 'DCE-MRI-planning van borstsparende chirurgie na neoadjuvante chemotherapie'),
 '17437789': (None, 'afgewezen', GK + 'chirurgie bij niercelcarcinoom met tumortrombus in de vena cava inferior'),
 '17394062': ('haic-hcc', 'afgewezen', 'zwak bewijs: retrospectief cohort 1992-2003 bij HCC met portatrombose, behandelgroepen (chirurgie, CHAIC, TAI/TAE, ondersteunend) niet gecorrigeerd voor selectie'),
 '17574976': (None, 'afgewezen', GK + 'diagnostische 123I- tegen 131I-scintigrafie voor radiojodiumablatie'),
 '17122980': (None, 'afgewezen', GK + 'RF-coagulatie bij laparoscopische leverresectie (chirurgische techniek)'),
 '17202942': (None, 'afgewezen', GK + 'sialendoscopie bij sialoadenitis na radiojodium'),
 '17898554': ('hcc-tace', 'afgewezen', 'zwak bewijs: retrospectief, 49 patienten, niet-gerandomiseerde vergelijking transarteriele chemolipiodolisatie met of zonder 3D-conformale radiotherapie bij groot HCC met portatrombose'),
 '17021903': ('leverperfusie', 'afgewezen', 'zwak bewijs: serie van 12 patienten, TACE bij levermetastasen van uveamelanoom'),
 '17312068': ('crc-tare', 'afgewezen', 'verkeerde vraag: responsbeoordeling op CT en PET na Y-90 bij gemengde levermetastasen (42 patienten), geen uitkomst voor de kaart'),
 '18063081': (None, 'afgewezen', GK + 'FDG-PET/CT bij jodiumnegatief recidief schildkliercarcinoom'),
 '17460543': (None, 'wacht_op_index', 'geen abstract in de bestanden (radiojodium-restablatie 1,1 tegen 3,7 GBq)'),
 '17561294': (None, 'afgewezen', GK + 'positioneringsprecisie bij IMRT van wervelmetastasen (planningsstudie, buiten IR)'),
 '17150416': ('ect', 'afgewezen', 'zwak bewijs: 8 patienten, elektrochemotherapie met interferon-alfa bij mycosis fungoides, niet de standaardprocedure met bleomycine of cisplatine'),
 '17356889': (None, 'afgewezen', GK + 'PET bij hersentumoren bij kinderen'),
 '17702325': (None, 'afgewezen', 'case report: ziekte van Castleman, drie casussen'),
 '18041360': (None, 'afgewezen', GK + 'echografische weefseldifferentiatie bij prostaatbiopsie'),
 '17438640': (None, 'wacht_op_index', 'geen abstract in de bestanden (pro en contra laparoscopische partiele nefrectomie tegen percutane ablatie)'),
 '17653655': (None, 'afgewezen', 'geen oncologie: percutane galblaasaspiratie bij acute cholecystitis'),
 '17898555': ('hcc-tace', 'afgewezen', 'zwak bewijs: retrospectieve serie van 41 patienten (1987-2004) met HCC en invasie van vena cava inferior of atrium, gemengde behandelingen'),
 '17988197': (None, 'afgewezen', GK + 'enquete over adjuvant radiojodium bij schildkliercarcinoom'),
 '17553654': (None, 'afgewezen', GK + 'TSH-stimulatie voor radiojodium bij schildkliercarcinoom'),
 '17164755': ('net-embolisatie', 'gezien_archief', 'retrospectieve serie van 67 patienten, voorspellers van respons op TACE bij NET-levermetastasen; prognostische factoren staan beter in de multicenterstudie CVIR 2016 (155 patienten) en streptozotocine-TACE in Endocr Relat Cancer 2025 op de kaart'),
 '17235512': (None, 'afgewezen', 'geen oncologie: infecties van centraal veneuze katheters bij kinderen op de IC'),
 '17465865': ('thyroid-ablatie', 'gezien_archief', 'serie van 16 patienten (24 laesies) met ethanolinjectie bij lokaal recidief papillair schildkliercarcinoom; RFA en ethanol bij lokaal recidief staan beter in Thyroid 2016 en de meta-analyse Surg Oncol 2024 op de kaart'),
 '17510436': (None, 'afgewezen', GK + 'androgeendeprivatie bij prostaatcarcinoom (translationeel)'),
 '17638566': (None, 'afgewezen', 'geen oncologie: holmiumlaserablatie bij overwegend benigne prostaathyperplasie, 17 patienten'),
 '17986938': (None, 'afgewezen', 'geen oncologie: benigne juveniel nasofaryngeaal angiofibroom, multimodale behandeling met preoperatieve embolisatie'),
 '18031373': (None, 'afgewezen', GK + 'extracorporale HIFU bij gevorderd HCC (bovendien niet-gerandomiseerd, toewijzing naar voorkeur patient)'),
 '17614957': (None, 'afgewezen', 'geen oncologie: patency-capsule bij darmstricturen'),
 '18260743': (None, 'afgewezen', GK + 'incidenteel papillair microcarcinoom van de schildklier'),
 '17917631': (None, 'afgewezen', GK + 'chirurgie en radiojodium bij gedifferentieerd schildkliercarcinoom'),
 '17657157': (None, 'afgewezen', GK + 'RF-geassisteerde leverparenchymdissectie (chirurgische techniek)'),
 '17679462': ('biopsie', 'afgewezen', 'zwak bewijs: voorlopige studie bij 42 patienten met bijnierincidentaloom, beeldvorming en dunnenaaldcytologie'),
 '17343986': (None, 'afgewezen', GK + 'overzicht systemische behandeling gevorderd pancreascarcinoom'),
 '17513211': (None, 'afgewezen', 'geen oncologie: stenting van de arteria carotis'),
 '18018569': (None, 'afgewezen', GK + 'radiojodiumtherapie bij schildkliercarcinoom (overzicht)'),
 '17533090': (None, 'afgewezen', GK + 'endoscopische palliatie van pancreascarcinoom (overzicht)'),
 '17305259': (None, 'afgewezen', GK + 'speekselkliertoxiciteit na radiojodium'),
 '17337154': (None, 'afgewezen', GK + 'radiojodium-restablatie na rhTSH (overzicht)'),
 '17629063': (None, 'afgewezen', GK + 'RF-precoagulatie bij leverresectie (chirurgische techniek, 12 patienten)'),
 '17634010': (None, 'afgewezen', GK + 'RF-geassisteerde leverresectie (chirurgische techniek)'),
 '17075113': (None, 'afgewezen', GK + 'ovariele ablatie door bestraling tegen CMF bij premenopauzaal mammacarcinoom'),
 '16791814': (None, 'afgewezen', GK + 'radiojodiumtherapie bij gedifferentieerd schildkliercarcinoom'),
 '16894419': (None, 'wacht_op_index', 'geen abstract in de bestanden (radiojodium bij gemetastaseerd schildkliercarcinoom)'),
 '16495695': ('hcc-ablatie', 'gezien_archief', 'staat al als kernpublicatie op de kaart (RCT Chen 2006)'),
 '16680591': (None, 'afgewezen', GK + 'papillair microcarcinoom van de schildklier, klinisch tegen occult'),
}
# items zonder pmid: op doi
BD = {
 '10.1080/02656730701553260': (None, 'afgewezen', GK + 'radiotherapie met lokale hyperthermie bij lokaal gevorderd prostaatcarcinoom'),
 '10.1016/s1051-0443(07)61088-4': (None, 'wacht_op_index', 'geen abstract in de bestanden (commentaar op EMMY-trial, uterusmyomen)'),
}

def norm(d):
    return (d or '').lower().strip().replace('https://', '').replace('http://', '').replace('dx.', '').replace('doi.org/', '')

items = [i for i in json.load(open('data/archief/grens.json'))['items'] if 2006 <= int(i['jaar']) <= 2008]
g = json.load(open('pipeline/gezien.json'))
sd = {norm(x.get('doi')) for x in g if x.get('doi')}
sp = {str(x.get('pmid')) for x in g if x.get('pmid')}
nieuw = 0
for it in items:
    key = B.get(str(it.get('pmid'))) if it.get('pmid') else None
    if key is None and it.get('doi'):
        key = BD.get(norm(it['doi']))
    if key is None:
        continue
    if (it.get('doi') and norm(it['doi']) in sd) or (it.get('pmid') and str(it['pmid']) in sp):
        continue
    kaart, besluit, reden = key
    e = {}
    if it.get('doi'): e['doi'] = it['doi']
    if it.get('pmid'): e['pmid'] = str(it['pmid'])
    e.update({'titel': it['titel'], 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    for t in (reden,):
        assert '\u2013' not in t and '\u2014' not in t
    g.append(e); nieuw += 1
    if e.get('doi'): sd.add(norm(e['doi']))
    if e.get('pmid'): sp.add(e['pmid'])
with open('pipeline/gezien.json', 'w') as f:
    json.dump(g, f, ensure_ascii=False, indent=1)
    f.write('\n')
print('toegevoegd', nieuw, 'van', len(B) + len(BD))
