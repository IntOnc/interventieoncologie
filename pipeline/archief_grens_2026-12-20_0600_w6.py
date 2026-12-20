#!/usr/bin/env python3
# Archiefronde 2026-12-20 06:00, werker 6: 60 grensgevallen uit data/archief/grens.json met jaar 1996 tot en met 2007,
# na aftrek van pipeline/gezien.json. Volgorde: eerst alle 22 open items van "sterke opzet maar geen kaart op regels"
# (11 uit 2003, 11 uit 1999), daarna de eerste 38 van "n rond de grens A/B" (2007 tot 2004, nieuwste eerst).
# Twee regels in grens.json delen dezelfde DOI (liposarcoom-biopsie, jaar 2004 en 2005): een besluit, dus 59 records.
# Een opname: Lu et al., Radiology 2005 (histologische validatie van RFA bij HCC in de explantatielever) op hcc-ablatie.
# Geen tekstwijzigingen. Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/grens.json; geen volledige tekst beschikbaar.
# Eerste auteur uit het veld 'auteurs' in data/archief/screening/2005.json.
import json, re, sys

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


RJ = 'buiten IR: radiojodium of follow-up bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'

PUB = dict(
    kaart='hcc-ablatie', lijst='latest',
    titel='Radiofrequency ablation of hepatocellular carcinoma: treatment success as defined by histologic examination of the explanted liver',
    tijdschrift='Radiology', jaar=2005, doi='10.1148/radiol.2343040153', pmid='15681691', sk=200503, auteur='Lu et al.',
    score={'d': 'retro', 'n': 24, 'cmp': 0, 't': 'A'},
    vs=[], vsreden='eenarmige histologische serie RFA voor levertransplantatie, geen vergelijkingsarm',
    nl='<b>Opzet:</b> retrospectieve studie in één centrum: 47 HCC-nodi bij 24 patiënten, behandeld met een of twee RFA-sessies voor levertransplantatie, beoordeeld met histologisch onderzoek van de explantatielever na gemiddeld 7,5 maanden; geslaagd betekende geen vitale tumorcellen op de ablatieplaats. <b>Resultaten:</b> 35 van 47 tumoren (74%) waren histologisch geslaagd behandeld, waaronder 29 van 35 tumoren kleiner dan 3 cm (83%). Geslaagd behandelde nodi waren gemiddeld 2,0 cm, niet geslaagde 3,1 cm (p=0,014). Perivasculair (een aanliggend vat van 3 mm of meer) was 7 van 15 laesies (47%) geslaagd tegen 28 van 32 (88%) niet-perivasculair (p<0,01). CT of MRI na ablatie had een specificiteit van 100% (33 van 33) maar een sensitiviteit van 36% (4 van 11) voor rest- of recidieftumor. <b>Betekenis:</b> directe histologische bevestiging dat RFA kleine HCC (onder 3 cm) meestal volledig vernietigt, en vroeg bewijs voor het warmteafvoereffect bij grote vaten. Ongunstig voor de praktijk: beeldvorming na ablatie miste de meeste resttumoren. <b>Kanttekening:</b> klein aantal patiënten, één centrum, transplantatiekandidaten en RFA-techniek van rond 2000, zonder margemeting.',
    en='<b>Design:</b> retrospective single-centre study: 47 HCC nodules in 24 patients, treated with one or two RFA sessions before liver transplantation, assessed by histologic examination of the explanted liver after a mean of 7.5 months; success meant no viable tumour cells at the ablation site. <b>Results:</b> 35 of 47 tumours (74%) were successfully treated on histology, including 29 of 35 tumours smaller than 3 cm (83%). Successfully treated nodules measured a mean of 2.0 cm, unsuccessfully treated nodules 3.1 cm (p=0.014). Perivascular lesions (an abutting vessel of 3 mm or more) were successfully treated in 7 of 15 (47%) versus 28 of 32 (88%) non-perivascular lesions (p<0.01). CT or MRI after ablation had a specificity of 100% (33 of 33) but a sensitivity of 36% (4 of 11) for residual or recurrent tumour. <b>Meaning:</b> direct histologic confirmation that RFA usually destroys small HCC (under 3 cm) completely, and early evidence of the heat-sink effect near large vessels. Unfavourable for practice: imaging after ablation missed most residual tumours. <b>Caveat:</b> small number of patients, single centre, transplant candidates and RFA technique from around 2000, without margin measurement.',
    pop={'geen': True, 'bewijs': ['Forty-seven HCC nodules in 24 patients (18 men, six women; age range, 33-71 years; mean age, 56 years) were treated with single or double RF ablation sessions prior to liver transplantation.'], 'door': DOOR},
)

# sleutel (doi, of pmid:NUMMER zonder doi) -> (kaart, besluit, reden)
BESLUITEN = {
 # sterke opzet maar geen kaart op regels, 2003
 '10.7326/0003-4819-139-5_part_1-200309020-00010': (None, 'afgewezen', RJ + ' (schildklierantistoffen na thyreoidectomie en radiojodium)'),
 '10.1177/030089160308900515': (None, 'afgewezen', RJ + ' (recombinant TSH, overzicht)'),
 '10.1007/s11864-003-0037-4': (None, 'afgewezen', 'buiten IR: narratief overzicht cytoreductieve nefrectomie; embolisatie alleen genoemd als palliatieve aanvulling'),
 '10.1016/s1074-3804(05)60159-4': (None, 'afgewezen', 'geen oncologie: endometriumablatie bij menorragie'),
 '10.1046/j.1464-410x.2003.04314.x': (None, 'afgewezen', 'geen kaart: transarteriele embolisatie van niercelcarcinoom (25 patienten, retrospectief, 1991 tot 1999)'),
 '10.1177/107327480301000402': (None, 'afgewezen', RT + ' (overzicht beeldgeleide conforme bestraling bij NSCLC)'),
 '10.2174/1389450033491163': (None, 'afgewezen', 'buiten IR: overzicht moleculaire therapie (Par-4) bij prostaatcarcinoom'),
 '10.1007/s11912-003-0066-y': (None, 'afgewezen', RT + ' (overzicht bij wekedelensarcoom)'),
 '10.1097/01.rvi.0000096773.74047.5a': (None, 'afgewezen', 'geen oncologie: uterusarterie-embolisatie bij myomen'),
 '10.1016/s1040-8428(02)00175-0': ('hcc-tace', 'afgewezen', 'narratief overzicht van transarteriele behandelingen bij HCC tot mei 2002 (screening noemde het een RCT); achterhaald door de trials en meta-analyses op de pagina (Wang et al., BMC Gastroenterol 2024)'),
 '10.1097/00005537-200305000-00003': (None, 'afgewezen', 'geen oncologie: juveniel angiofibroom (benigne), endoscopische resectie na embolisatie (15 patienten)'),
 # sterke opzet maar geen kaart op regels, 1999
 '10.1016/s0009-9260(99)91155-8': ('haic-hcc', 'afgewezen', 'geen klinische uitkomst: technische factoren voor doorgankelijkheid van de arteria hepatica bij een percutaan geplaatst poortsysteem (90 patienten, gemengde levertumoren)'),
 'pmid:10212788': (None, 'afgewezen', 'geen kaart: intra-arteriele chemotherapie bij invasief blaascarcinoom (37 patienten)'),
 '10.1016/s0002-9610(99)00068-9': ('crc-ablatie', 'afgewezen', 'zwak bewijs: RFA van levermetastasen gevolgd door resectie, alleen histologie (10 patienten, 12 tumoren)'),
 '10.1210/jcem.84.7.5827': (None, 'afgewezen', RJ + ' (FDG-PET bij negatieve jodiumscan)'),
 '10.1067/msy.2099.102267': (None, 'afgewezen', 'buiten IR: trachearesectie bij invasief schildkliercarcinoom'),
 'pmid:10629627': (None, 'afgewezen', 'buiten IR: uitwendige capacitieve diepe hyperthermie bij colorectale levermetastasen, geen percutane ablatie (eenarmig)'),
 '10.1093/ajcp/112.1.50': (None, 'afgewezen', 'buiten IR: hormoonreceptorbepaling op cytologie van mammapuncties (pathologietechniek)'),
 '10.1016/s0090-4295(99)00038-2': ('prostaat-ablatie', 'afgewezen', 'zwak bewijs: transurethrale microwave-thermotherapie voor prostatectomie (9 patienten), alleen histologie; geen beeldgeleide focale ablatie'),
 '10.1016/s1051-0443(99)70465-3': ('prostaat-ablatie', 'afgewezen', 'verkeerde interventie: primaire cryotherapie van de hele prostaat, niet focaal (71 patienten, eenarmig, PSA-eindpunt)'),
 '10.1007/s000660050035': (None, 'afgewezen', RT + ' (palliatief bij melanoom, 121 patienten; screening las het registeraantal als n)'),
 'pmid:10533140': ('cca-biliair', 'afgewezen', 'verkeerde populatie: percutane transjejunale galweginterventies na hepaticojejunostomie, overwegend galstenen (39 van 53 patienten)'),
 # n rond de grens A/B, 2007
 '10.1016/j.jvir.2007.02.024': ('long-ablatie', 'gezien_archief', 'vroege serie RFA van longtumoren bij hart of aorta (42 tumoren), primaire technische effectiviteit 45,9% na 12 maanden; lokale controle en veiligheid staan met grotere series op de pagina (de Baere et al., Ann Oncol 2015)'),
 'pmid:17475118': ('gastrostomie', 'afgewezen', 'verkeerde populatie: endoscopische gastrostomie, overwegend neurologische indicatie (82%)'),
 '10.1016/j.injury.2007.06.019': ('vertebroplastiek', 'afgewezen', 'verkeerde populatie: biopsie tijdens cementaugmentatie van compressiefracturen, overwegend osteoporose (50 patienten)'),
 'pmid:17450257': (None, 'afgewezen', 'buiten IR: tumormarker CYFRA 21-1 bij longcarcinoom'),
 '10.1016/j.amjsurg.2006.07.015': ('pve', 'afgewezen', 'zwak bewijs: selectieve tegen totale galwegdrainage voor vena porta-embolisatie (42 patienten, 15 tegen 27, retrospectief), alleen hypertrofie en bilirubineklaring als eindpunt'),
 '10.1111/j.1440-1673.2007.01869.x': (None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van hypervasculaire hoofd-halstumoren (46 patienten, retrospectief)'),
 '10.1007/s00270-007-9225-0': ('long-ablatie', 'gezien_archief', 'complicaties na CT-geleide RFA van longtumoren (57 patienten, 112 sessies, majeure complicaties 8%); de pagina laat veiligheid met grotere en recentere series zien (de Baere et al., Ann Oncol 2015; Zhong et al., J Vasc Interv Radiol 2026)'),
 '10.1016/j.jvir.2007.06.027': ('long-ablatie', 'gezien_archief', 'RFA van colorectale longmetastasen (27 patienten), primaire technische effectiviteit 72% na 1 jaar; de prospectieve studie bij resectabele colorectale longmetastasen op de pagina laat dit beter zien (Hasegawa et al., Radiology 2020)'),
 '10.1016/j.jvir.2007.07.035': ('hcc-tace', 'gezien_archief', 'TACE bij hoog risico (52 patienten, verhoogd bilirubine of slechte leverfunctie), retrospectief zonder vergelijking; de pagina laat TACE bij beperkte leverfunctie beter zien (Jiang et al., J Hepatocell Carcinoma 2023)'),
 'pmid:17353338': ('vertebroplastiek', 'afgewezen', 'verkeerde populatie: arteriele zuurstofspanning na vertebroplastiek, 54 van 59 patienten met osteoporose'),
 '10.2214/ajr.06.0356': ('biopsie', 'gezien_archief', 'opbrengst van 58 beeldgeleide biopten van solide niermassa’s, eencentrumsserie; de meta-analyse op de pagina laat dit beter zien (Mjaess et al., Eur Urol 2026)'),
 '10.1093/jjco/hym086': ('hcc-ablatie', 'afgewezen', 'zwak bewijs: risicofactoren voor recidief na RFA van HCC tot 3,5 cm (40 patienten, 30 factoren getoetst)'),
 '10.1097/01.coc.0000239138.64949.0a': (None, 'afgewezen', RJ + ' (thyreoglobuline voor radiojodiumablatie)'),
 '10.1007/s00268-007-9001-y': (None, 'afgewezen', 'buiten IR: chirurgische resectie van perihilair cholangiocarcinoom; geen patient kreeg vena porta-embolisatie'),
 '10.1089/end.2006.0308': ('rcc-ablatie', 'afgewezen', 'zwak bewijs: pijnmedicatie na percutane RFA van niertumoren (46 patienten), afstand tot de buikwand als enige factor'),
 '10.1111/j.1478-3231.2007.01550.x': (None, 'afgewezen', 'buiten IR: CRP als prognostische factor bij HCC'),
 '10.1016/j.jvir.2007.01.004': ('long-ablatie', 'gezien_archief', 'cavitatie na RFA van longtumoren (48 patienten, 100 laesies), meestal zonder klachten; de pagina laat complicaties na longablatie met grotere en recentere series zien (Zhong et al., J Vasc Interv Radiol 2026)'),
 '10.2214/ajr.06.1152': ('rcc-ablatie', 'gezien_archief', 'vroege serie cryoablatie van niertumoren van 3 cm of groter (40 patienten), follow-up gemiddeld 9 maanden en bij 26 van 40; de pagina laat cT1b en lange follow-up beter zien (Morkos et al., Radiology 2020)'),
 '10.1148/radiol.2431052133': ('rcc-ablatie', 'gezien_archief', 'eerste ervaring met percutane cryoablatie van 40 solide niertumoren; de prospectieve 10-jaarsstudie op de pagina laat dit beter zien (Morkos et al., Radiology 2020)'),
 '10.1016/j.bjps.2006.11.005': (None, 'afgewezen', 'buiten IR: reconstructie na resectie van het os temporale'),
 # n rond de grens A/B, 2006 tot 2004
 '10.3171/ped.2006.105.4.252': (None, 'afgewezen', 'buiten IR: chirurgie van primaire bottumoren van de wervelkolom bij kinderen'),
 '10.1097/01.rvi.0000161377.33557.20': ('hcc-ablatie', 'gezien_archief', 'bland embolisatie plus RFA of ethanolinjectie tegen resectie bij solitair HCC tot 7 cm (33 tegen 40 patienten), niet gecorrigeerd voor verschillen; de gerandomiseerde vergelijking op de pagina laat dit beter zien (Kawaguchi et al., J Clin Oncol 2025)'),
 '10.2214/ajr.04.1593': ('pve', 'gezien_archief', 'vena porta-embolisatie met PVA bij levermetastasen (58 patienten), links zonder relevante hypertrofie; de meta-analyses op de pagina laten hypertrofie en veiligheid beter zien (van Lienden et al., CVIR 2013; Soykan et al., CVIR 2021)'),
 '10.1007/s00330-004-2501-3': ('biopsie', 'gezien_archief', 'subtypering van liposarcoom met percutane naaldbiopsie bij bekende ziekte (44 patienten, opbrengst 81%); de pagina laat weke delen beter zien (Weigl et al., Cancers 2021). Staat twee keer in grens.json (2004 en 2005)'),
 '10.1111/j.1464-410x.2005.05461.x': ('rcc-ablatie', 'gezien_archief', 'kostenvergelijking percutane RFA tegen laparoscopische en open partiele nefrectomie (46 patienten), RFA goedkoper; de recentere kostenstudies op de pagina laten dit beter zien (Castle et al., Urol Oncol 2012; Wu et al., Eur Radiol 2023)'),
 '10.1055/s-2005-863071': ('tumorbloeding', 'gezien_archief', 'bronchiale arterie-embolisatie met platinaspiralen (52 patienten, 30 met longcarcinoom), overlevingsvergelijking met een ander ziekenhuis zonder correctie; de pagina laat maligne hemoptoe beter zien (Geevarghese et al., Clin Lung Cancer 2024; Li et al., Diagn Interv Radiol 2026)'),
 '10.4103/0028-3886.16400': ('vertebroplastiek', 'afgewezen', 'verkeerde populatie: vertebroplastiek overwegend bij osteoporose en hemangioom, 15 van 65 procedures voor tumoren'),
 '10.1007/s00270-004-0153-y': ('hcc-tace', 'gezien_archief', 'bland embolisatie met microsferen, lipiodol en cyanoacrylaat bij HCC (46 patienten, eenarmig); de meta-analyse van RCT’s op de pagina laat bland embolisatie tegen TACE beter zien (Wang et al., BMC Gastroenterol 2024)'),
 '10.1080/13651820510028846': ('hcc-ablatie', 'gezien_archief', 'RFA tegen resectie bij solitair HCC (40 tegen 47 patienten), groepen volgens de auteurs niet vergelijkbaar en zonder correctie; de gerandomiseerde vergelijking op de pagina laat dit beter zien (Kawaguchi et al., J Clin Oncol 2025)'),
 '10.1590/s1677-55382005000200005': ('urineweg-drainage', 'gezien_archief', 'nefrostomie bij maligne obstructieve uropathie (43 patienten), overleving 40% na 6 maanden; selectie en prognose staan op de pagina beter (Ishioka et al., J Urol 2008; New et al., J Clin Med 2021)'),
 '10.1186/1471-2385-5-7': ('crc-tare', 'gezien_archief', 'MAA-opname voorspelde de respons na SIRT bij colorectale levermetastasen niet (58 patienten); dosimetrie staat op de pagina met recentere bronnen (Schneider et al., Br J Radiol 2026)'),
 '10.1007/bf02716593': ('vertebroplastiek', 'afgewezen', 'zwak bewijs: wervelmetastasen van cervixcarcinoom (58 patienten), vertebroplastiek alleen in een kleine subgroep zonder eigen uitkomstmaten'),
 '10.1002/lt.20469': ('hcc-ablatie', 'gezien_archief', 'ethanolinjectie en RFA voor levertransplantatie met histologie (40 patienten, 46 nodi); dezelfde vraag zonder ethanolinjectie en met beeldcorrelatie in de opgenomen studie (Lu et al., Radiology 2005)'),
 '10.1148/radiol.2343040153': ('hcc-ablatie', 'opgenomen', 'histologische validatie van RFA in de explantatielever (24 patienten, 47 nodi): 83% geslaagd onder 3 cm, perivasculair 47% tegen 88%, beeldvorming na ablatie sensitiviteit 36%; mijlpaal en ongunstige bevinding over beeldvorming'),
 'pmid:15266879': ('gastrostomie', 'gezien_archief', 'endoscopische gastrostomie bij hoofd-halskanker (55 patienten, complicaties 10,9%); de pagina laat dit met prospectieve en vergelijkende gegevens beter zien (Alqutub et al., Support Care Cancer 2026)'),
 '10.1097/01.rvi.0000109397.74740.8d': ('biopsie', 'gezien_archief', 'niet-maligne uitslag van transthoracale longbiopsie: 13% van de benigne-aspecifieke en 29% van de niet-diagnostische biopten bleek maligne; hetzelfde punt staat op de pagina met recentere gegevens (Chae et al., Sci Rep 2019)'),
 '10.1055/s-2004-813669': ('hcc-tace', 'gezien_archief', 'TACE plus ethanolinjectie tegen TACE alleen bij groot HCC (50 patienten, niet gerandomiseerd); de gerandomiseerde gegevens over TACE plus lokale ablatie op de pagina laten dit beter zien (Lyu et al., JAMA Oncol 2026)'),
}


def sleutel(it):
    if it.get('doi'):
        return it['doi'].lower()
    if it.get('pmid'):
        return 'pmid:' + str(it['pmid'])
    return None


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    for k, (_, _, r) in BESLUITEN.items():
        if '\u2013' in r or '\u2014' in r:
            sys.exit(f'DASH IN REDEN: {k}')
    titels, pmids = {}, {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        k = sleutel(it)
        if k in BESLUITEN:
            titels.setdefault(k, it['titel'].rstrip('.'))
            pmids.setdefault(k, it.get('pmid'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')
    if titels[PUB['doi']] != PUB['titel']:
        sys.exit('TITEL WIJKT AF')

    # 1. opname in content.json
    d = json.load(open('content.json'))
    c = d['cards'][PUB['kaart']]
    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    bestaand |= {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    url = 'https://doi.org/' + PUB['doi']
    if norm(url) not in bestaand and PUB['titel'].lower() not in bestaand:
        venue = f"{PUB['tijdschrift']} · {PUB['jaar']}"
        c['nl'][PUB['lijst']].append([PUB['titel'], venue, url, PUB['nl'], PUB['sk'], PUB['auteur'], PUB['score']])
        c['en'][PUB['lijst']].append([PUB['titel'], venue, url, PUB['en'], PUB['sk'], PUB['auteur'], PUB['score']])
        d['bijgewerkt'] = DATUM
        json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)
        print('opgenomen:', PUB['doi'])
    else:
        print('al op de kaart:', PUB['doi'])

    # 2. gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for k, (kaart, besluit, reden) in BESLUITEN.items():
        doi = None if k.startswith('pmid:') else k
        pmid = pmids[k]
        if (doi and doi in al_doi) or (pmid and str(pmid) in al_pmid):
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = str(pmid)
        rec.update({'titel': titels[k], 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)

    # 3. populatie en vergelijking
    pc = json.load(open('pipeline/populatie-correcties.json'))
    pc['pubs'].setdefault(norm(url), PUB['pop'])
    schrijf(pc, 'pipeline/populatie-correcties.json')
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    vc['pubs'].setdefault(norm(url), {'vs': PUB['vs'], 'reden': PUB['vsreden'], 'door': DOOR})
    schrijf(vc, 'pipeline/vergelijkingen-correcties.json')


if __name__ == '__main__':
    main()
