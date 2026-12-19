#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6 (tweede portie): 60 grensgevallen uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst (2023, daarna 2022), na aftrek van gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is; items die al in gezien.json staan (doi of pmid)
# worden overgeslagen, zodat niets dubbel wordt beoordeeld.
# Alle getallen komen letterlijk uit het abstract in data/archief/grens.json / screening/2022.json.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart='biopsie', lijst='latest',
         titel='Systematic review and meta-analysis of percutaneous transluminal forceps biopsy for diagnosing malignant biliary strictures',
         venue_nl='European Radiology · 2022', venue_en='European Radiology · 2022',
         url='https://doi.org/10.1007/s00330-021-08301-1', sk=202201,
         score={'d': 'meta', 'n': 1762, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> systematische review en meta-analyse (random-effectsmodel) van 14 studies uit 2001 tot 2021 met 1762 patienten bij wie een percutane transluminale tangbiopsie (PTFB) van een galwegstenose werd verricht. <b>Resultaten:</b> sensitiviteit voor maligniteit 81% (95% BI 78-81%) en specificiteit 100% (95% BI 98-100%); oppervlakte onder de curve 0,948. De sensitiviteit was hoger bij intrinsieke (85%) dan bij extrinsieke stenosen (73%). Complicaties in totaal 10,3% (95% BI 7,0-14,2%), ernstige complicaties 3,1%. <b>Betekenis:</b> via de percutane galwegtoegang is een betrouwbare positieve weefseldiagnose te krijgen, vooral als endoscopische afname mislukt; een negatieve uitslag sluit maligniteit niet uit. Opzet van de gepoolde studies en heterogeniteit staan niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis (random-effects model) of 14 studies from 2001 to 2021 with 1762 patients undergoing percutaneous transluminal forceps biopsy (PTFB) of a biliary stricture. <b>Results:</b> sensitivity for malignancy 81% (95% CI 78-81%) and specificity 100% (95% CI 98-100%); area under the curve 0.948. Sensitivity was higher in intrinsic (85%) than in extrinsic strictures (73%). Overall complications 10.3% (95% CI 7.0-14.2%), major complications 3.1%. <b>Meaning:</b> the percutaneous biliary route yields a reliable positive tissue diagnosis, particularly when endoscopic sampling fails; a negative result does not exclude malignancy. Design of the pooled studies and heterogeneity are not given in the abstract.',
         pop={'geen': True, 'bewijs': ['Fourteen studies involving 1762 patients met the inclusion criteria and were included in the meta-analysis.'], 'door': DOOR}),
]

AFKORTINGEN = {'European Radiology': 'Eur Radiol'}

RJ = 'buiten IR: radiojodium'
# doi -> (pmid, kaart, besluit, reden); titels komen uit data/archief/grens.json
BESLUITEN = {
 '10.1016/j.bjoms.2023.10.006': ('37953107', None, 'afgewezen', 'buiten IR: chirurgische tracheostomie bij mondholtecarcinoom'),
 '10.1016/j.amjsurg.2022.10.017': ('36307334', 'hcc-tace', 'gezien_archief', 'NSQIP-register 8923 hepatectomieen, 192 met preoperatieve TACE of Y-90, primaire en secundaire tumoren gemengd en zonder tumorgegevens; na propensity matching geen toename van complicaties. De HCC-specifieke vergelijkingen op de pagina (J Hepatocell Carcinoma 2026, Eur Radiol 2026) laten preoperatieve transarteriele behandeling beter zien'),
 '10.1016/j.euf.2022.10.010': ('36372735', None, 'afgewezen', 'geen kaart: HIFU als focale therapie bij prostaatcarcinoom'),
 '10.1016/j.urology.2023.01.024': ('36736917', None, 'afgewezen', 'geen kaart: focale ablatie prostaatcarcinoom (IRE tegen HIFU, registerstudie)'),
 '10.1016/j.ctarc.2023.100692': ('36842365', None, 'afgewezen', 'buiten IR: SBRT van de nier bij gemetastaseerd niercelcarcinoom (narratief overzicht)'),
 '10.1245/s10434-023-13976-5': ('37552349', None, 'afgewezen', 'geen kaart: elektromagnetische lokalisatie van borstlaesies voor chirurgie'),
 '10.17998/jlc.2023.08.03': ('37705145', 'hcc-tace', 'gezien_archief', 'Koreaans register (15.186), ouderen tegen jongeren per stadium en behandeling; transarteriele behandeling in intermediair stadium mediane OS 36,5 tegen 37,2 maanden; vergelijkt leeftijdsgroepen, niet TACE met een alternatief; TARE tegen TACE bij ouderen (Korean J Radiol 2026) staat op de pagina'),
 '10.1136/wjps-2022-000523': ('38328394', None, 'afgewezen', 'geen kaart: centraal veneuze toegang (subclaviakatheters bij kinderen), geen oncologische IR-uitkomst'),
 '10.1016/j.spinee.2022.09.008': ('36182070', None, 'afgewezen', 'buiten IR: augmented reality bij percutane pedikelschroeven (wervelchirurgie)'),
 '10.1093/ejendo/lvad006': ('36655579', None, 'afgewezen', RJ),
 '10.1186/s13014-023-02316-2': ('37507808', None, 'afgewezen', 'geen kaart: CT-geleide HDR-brachytherapie bij HCC (biomarkerstudie miR-21, 24 patienten)'),
 '10.21037/apm-23-433': ('37872129', 'neurolyse', 'afgewezen', 'geen getallen: scoping review interventionele pijnbehandeling bij kanker, geen eigen data (screening noemde RCT)'),
 '10.1007/s12029-022-00900-5': ('36652155', 'crc-ablatie', 'afgewezen', 'geen getallen: narratief overzicht van definities en selectie bij oligometastatisch colorectaal carcinoom'),
 '10.1016/j.jmig.2023.07.004': ('37451504', None, 'afgewezen', 'buiten IR: sentinelprocedure bij vulvacarcinoom'),
 '10.1016/j.ijsu.2021.106194': ('34958968', 'rcc-ablatie', 'gezien_archief', 'dubbel: staat al op de pagina (core)'),
 '10.1155/2022/8028846': ('36110571', None, 'afgewezen', RJ),
 '10.1056/nejmoa2111953': ('35263518', None, 'afgewezen', RJ),
 '10.1186/s12957-022-02832-7': ('36397082', 'tumorbloeding', 'gezien_archief', 'meta-analyse 9 studies (681) bij overlevenden van geruptureerd HCC: hogere ziekenhuismortaliteit na spoedhepatectomie (RR 2,17) en geen verschil in 1- en 3-jaarsoverleving; de meta-analyses Front Oncol 2022 (zelfde bevinding) en Clin Transl Oncol 2024 (18 studies, 871) staan op de pagina'),
 '10.1007/s00330-021-08301-1': ('34537877', 'biopsie', 'opgenomen', 'meta-analyse 14 studies (1762): percutane transluminale tangbiopsie bij galwegstenose, sensitiviteit 81%, specificiteit 100%, ernstige complicaties 3,1%; percutane weefseldiagnose die de pagina nog niet had; latest, geen tekstwijziging'),
 '10.5812/ijpr-123825': ('36060901', None, 'afgewezen', RJ),
 '10.3389/fonc.2022.884928': ('35444954', None, 'afgewezen', 'geen kaart: percutane pedikelschroeffixatie tegen open fixatie bij wervelmetastasen (chirurgisch; vergelijkende studies, geen meta-analyse van RCT\'s zoals de screening noemde)'),
 '10.1097/cm9.0000000000002131': ('35830244', 'long-ablatie', 'gezien_archief', 'dubbel: staat al op de pagina (core, via PubMed-link)'),
 '10.3390/cancers14205102': ('36291885', 'hcc-tare', 'gezien_archief', 'meta-analyse 11 studies (1874): downstaging buiten de transplantatiecriteria tegen binnen de criteria, alle locoregionale behandelingen samen; geen vergelijking tussen technieken; segmentale TARE voor bridging en downstaging (JVIR 2026) staat op de pagina'),
 '10.1007/s00408-022-00573-8': ('36173482', None, 'afgewezen', 'buiten IR: diagnostische evaluatie van exsudatief pleuravocht, geen drainage-uitkomst'),
 '10.3389/fonc.2022.802683': ('35296006', None, 'afgewezen', 'geen kaart: gastrectomie plus RFA van levermetastasen bij maagcarcinoom (RCT-protocol, nog geen resultaten)'),
 '10.3389/fonc.2022.790332': ('35211400', None, 'afgewezen', 'geen oncologie: littoral cell angioma van de milt (benigne, gepoolde casuistiek)'),
 '10.3389/fonc.2022.656095': ('35814462', None, 'afgewezen', 'buiten IR: diffusiegewogen MRI voor detectie van colorectaal carcinoom'),
 '10.1080/08941939.2020.1805057': ('32865062', None, 'afgewezen', 'geen kaart: jodium-125-zaadimplantatie tegen lokale chemoperfusie bij gevorderd pancreascarcinoom'),
 '10.1016/j.ijsu.2022.106719': ('35764252', 'cca-biliair', 'afgewezen', 'commentaar, geen eigen data'),
 '10.1016/s0140-6736(22)00469-x': ('35483400', None, 'afgewezen', 'buiten IR: imiquimod tegen chirurgie bij vulvaire intra-epitheliale neoplasie'),
 '10.1001/jamasurg.2022.2230': ('35793110', None, 'afgewezen', 'geen kaart: IRE als focale therapie bij gelokaliseerd prostaatcarcinoom (niet-gerandomiseerd, 117)'),
 '10.1093/europace/euac049': ('35979596', None, 'afgewezen', 'geen oncologie: katheterablatie van hartritmestoornissen'),
 '10.1155/2022/7376844': ('35782072', None, 'afgewezen', 'geen kaart: bronchiale arteriele chemo-embolisatie plus jodium-125-zaden bij gevorderd NSCLC'),
 '10.1016/j.ijrobp.2021.08.019': ('34419564', None, 'afgewezen', 'buiten IR: beenmergsparende radiotherapie bij cervixcarcinoom'),
 '10.22034/iji.2022.92648.2163': ('35293348', None, 'afgewezen', RJ),
 '10.1186/s13063-022-06825-5': ('36273202', None, 'afgewezen', 'geen getallen: protocol analgesie bij tumorablatie (nalbufine tegen morfine), nog geen resultaten'),
 '10.1080/13645706.2021.1986724': ('34634985', 'tumorbloeding', 'gezien_archief', 'meta-analyse 7 studies (162 TAE met gefaseerde resectie, 266 spoedresectie): minder transfusie en lagere 30-daagse sterfte na TAE, geen verschil in DFS en OS; de grotere meta-analyses Front Oncol 2022 en Clin Transl Oncol 2024 staan op de pagina'),
 '10.3390/cancers14061428': ('35326587', None, 'afgewezen', 'buiten IR: kwaliteit van leven bij neuro-endocriene tumoren (systematische review, niet behandelingsspecifiek)'),
 '10.1186/s12885-022-09422-6': ('35366831', 'crc-ablatie', 'afgewezen', 'buiten IR: adjuvante chemotherapie na lokale behandeling van colorectale metastasen (protocol FIRE-9 PORT), geen vraag over de ablatie zelf'),
 '10.1097/md.0000000000032022': ('36482636', None, 'afgewezen', 'geen kaart: HIFU plus TACE bij niet-resectabel hepatoblastoom bij kinderen'),
 '10.1089/thy.2022.0234': ('35983596', None, 'afgewezen', RJ),
 '10.1016/j.jvir.2022.08.031': ('36084842', None, 'afgewezen', 'geen kaart: TARE bij levermetastasen van pancreascarcinoom (systematische review, 8 studies, 145 patienten)'),
 '10.1007/s00330-021-08149-5': ('34327579', None, 'afgewezen', 'geen oncologie: percutane drainage van longabces'),
 '10.1016/j.amjoto.2022.103570': ('35939987', None, 'afgewezen', 'buiten IR: ICG-fluorescentiegeleide chirurgie bij hoofd-halskanker'),
 '10.1371/journal.pone.0276453': ('36269742', None, 'afgewezen', 'buiten IR: intravesicale mitomycine C na TURBT'),
 '10.21037/hbsn-21-45': ('36523928', 'tumorbloeding', 'gezien_archief', 'propensity-gematchte studie, één centrum, 325 geruptureerde HCC: TAE alleen mediane OS 7 maanden, TAE plus tweefasige resectie (30 patienten) 28 maanden; selectie per behandeling; de meta-analyses Front Oncol 2022 en Clin Transl Oncol 2024 op de pagina tonen de TAE-eerst-strategie breder'),
 '10.21037/jtd-21-1826': ('35813762', 'long-ablatie', 'gezien_archief', 'systematische review (deel 4) van gecorrigeerde vergelijkingen SBRT en ablatie tegen resectie bij stadium I NSCLC: meer complicaties na ablatie dan na SBRT en slechtere lange termijn na ablatie dan na resectie; geen getallen in het abstract, dus niet op de pagina te zetten; signalering voor de kaartenronde (Semin Thorac Cardiovasc Surg 2025 op de pagina behandelt dezelfde keuze)'),
 '10.1002/acr2.11383': ('34842365', None, 'afgewezen', 'geen oncologie: embolisatie bij chronische musculoskeletale pijn'),
 '10.1007/s00423-021-02292-9': ('34406489', 'hcc-tace', 'gezien_archief', 'propensity-gematcht, 87 met adjuvante transarteriele chemotherapie tegen 870 zonder: geen verschil in DFS en OS, alleen voordeel in de subgroep met positieve snijranden; de studie naar adjuvante TACE in Hepatology 2025 op de pagina is sterker'),
 '10.31616/asj.2021.0297': ('35184517', None, 'afgewezen', 'geen oncologie: chirurgie bij osteoporotische wervelfracturen'),
 '10.1007/s11912-022-01290-4': ('35699836', 'bc-cryo', 'afgewezen', 'geen getallen: overzicht percutane behandeling van mammacarcinoom zonder eigen data'),
 '10.1016/j.wneu.2022.09.117': ('36195181', None, 'afgewezen', 'buiten IR: kleurstoffen bij spinale neuro-oncologische chirurgie'),
 '10.1055/s-0041-1741409': ('35092961', 'biopsie', 'afgewezen', 'zwak bewijs: systematische review zonder pooling (8 studies, onderschatting 1,3 tot 40%) bij radiair litteken van de borst; pathologische vraag, geen IR-uitkomst'),
 '10.4103/eus-d-21-00044': ('35313416', None, 'afgewezen', 'geen kaart: EUS-geleide RFA en ethanolablatie van neuro-endocriene pancreastumoren (endoscopisch)'),
 '10.1155/2022/3417005': ('35844439', None, 'afgewezen', 'buiten IR: plasma-RFA tegen CO2-laser bij glottiscarcinoom (endoscopische chirurgie)'),
 '10.3390/cancers14041085': ('35205834', None, 'afgewezen', 'buiten IR: robotgeleide stereotactische radiotherapie bij kinderen'),
 '10.21037/jtd-21-1825': ('35813753', 'long-ablatie', 'afgewezen', 'buiten IR: resectie bij gecompromitteerde patienten met stadium I NSCLC (deel 3 van de reeks; deel 4 over SBRT en ablatie apart beoordeeld)'),
 '10.1002/hed.27038': ('35319144', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van glomus caroticum-tumoren (propensity-gematcht, 28 per groep)'),
 '10.21037/jtd-21-1824': ('35813747', 'long-ablatie', 'afgewezen', 'buiten IR: resectieomvang bij gezonde patienten met stadium I NSCLC (deel 2 van de reeks)'),
 '10.1016/j.diii.2022.02.004': ('35246412', 'crc-ablatie', 'gezien_archief', 'systematische review 29 studies naar softwarematige margebepaling na ablatie, overwegend haalbaarheidsstudies met laag bewijsniveau; de gerandomiseerde vergelijking software tegen visueel (Lancet Gastroenterol Hepatol 2025) en de Delphi-consensus over margebepaling (Lancet Oncol 2026) staan op de pagina'),
}


def main():
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')
    d = json.load(open('content.json'))
    wijz = []

    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        bestaand |= {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) in bestaand or p['titel'].lower() in bestaand:
            continue
        for taal in ('nl', 'en'):
            rij = [p['titel'], p['venue_' + taal], p['url'], p[taal], p['sk'], None, p['score']]
            c[taal][p['lijst']].append(rij)
        wijz.append(f"pub {p['kaart']}/{p['lijst']}: {p['url']}")
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    if wijz:
        d['bijgewerkt'] = DATUM
        json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = overgeslagen = 0
    for doi, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        if doi in al_doi or (pmid and pmid in al_pmid):
            overgeslagen += 1
            continue
        rec = {'doi': doi}
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': titels[doi].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
