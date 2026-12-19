#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6: grensgevallen (60 items uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/grens.json / screening/JJJJ.json.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart='long-ablatie', lijst='latest',
         titel='Sublobar Resection, Stereotactic Body Radiation Therapy, and Percutaneous Ablation Provide Comparable Outcomes for Lung Metastasis-Directed Therapy',
         venue_nl='Chest · 2024', venue_en='Chest · 2024', url='https://doi.org/10.1016/j.chest.2023.12.013', sk=202401,
         score={'d': 'retro', 'n': 511, 'mc': 0, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve studie in één kankercentrum (2015 tot 2020) bij 511 patienten met longmetastasen en 644 lokale behandelingen: 243 sublobaire resecties, 274 SBRT-behandelingen en 127 percutane ablaties; multivariabele modellen met propensity-weging, mediane follow-up 22 maanden. <b>Resultaten:</b> 47 lokale progressies bij 45 patienten en 159 overlijdens. Geen verschil in overleving tussen de drie behandelingen; ten opzichte van sublobaire resectie geen verschil in risico op lokale progressie na percutane ablatie, wel een lager risico na SBRT (HR 0,26; p=0,023). Elke cm laesiegrootte ging samen met slechtere overleving (HR 1,24; p=0,003) en meer lokale progressie (HR 1,50; p<0,001). Ernstige toxiciteit 2,1 tot 2,6%, zonder verschil tussen de groepen. <b>Betekenis:</b> wijst op vergelijkbare overleving na ablatie, resectie en SBRT bij longmetastasen; niet gerandomiseerd, dus restconfounding door de behandelkeuze blijft mogelijk, en de follow-up is kort voor lokale controle. De 2-jaarscijfers per groep zijn in het abstract niet eenduidig weergegeven en daarom niet overgenomen.',
         en='<b>Design:</b> retrospective single cancer centre study (2015 to 2020) of 511 patients with lung metastases and 644 local treatment courses: 243 sublobar resections, 274 SBRT courses and 127 percutaneous ablations; multivariable models with propensity weighting, median follow-up 22 months. <b>Results:</b> 47 local progression events in 45 patients and 159 deaths. No difference in overall survival between the three treatments; relative to sublobar resection no difference in risk of local progression after percutaneous ablation, but a lower risk after SBRT (HR 0.26; p=0.023). Each cm of lesion size was associated with worse overall survival (HR 1.24; p=0.003) and more local progression (HR 1.50; p<0.001). Severe toxicity 2.1 to 2.6%, not different between groups. <b>Meaning:</b> suggests comparable survival after ablation, resection and SBRT for lung metastases; not randomised, so residual confounding by treatment choice remains possible, and follow-up is short for local control. The 2-year figures per group are not reported unambiguously in the abstract and are therefore not reproduced.',
         pop={'geen': True, 'bewijs': ['Medical records of patients undergoing lung MDT at a single cancer center between January 2015 and December 2020 were reviewed.'], 'door': DOOR}),
    dict(kaart='tumorbloeding', lijst='latest',
         titel='Transarterial embolization followed by staged hepatectomy versus emergency hepatectomy for ruptured HCC: a meta-analysis',
         venue_nl='Clinical and Translational Oncology · 2024', venue_en='Clinical and Translational Oncology · 2024',
         url='https://doi.org/10.1007/s12094-023-03232-3', sk=202401,
         score={'d': 'meta', 'n': 871, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> meta-analyse van 18 vergelijkende studies (2000 tot 2020) met 871 patienten met spontaan geruptureerd HCC: spoedembolisatie (TAE) gevolgd door gefaseerde hepatectomie (423) tegen spoedhepatectomie (448). <b>Resultaten:</b> geen verschil in geslaagde hemostase (p=0,42), postoperatieve opnameduur (p=0,12) en complicaties (p=0,08). TAE gevolgd door gefaseerde resectie gaf een kortere operatieduur (p<0,00001), minder bloedverlies (p=0,007), minder transfusie (p=0,003), lagere ziekenhuismortaliteit (p<0,00001) en een hogere 1- en 3-jaarsoverleving (p<0,0001 en p=0,003). <b>Betekenis:</b> wijst op TAE als eerste stap bij resectabel geruptureerd HCC; de gepoolde studies zijn niet gerandomiseerd, selectie tussen de groepen is niet uit te sluiten, en het abstract geeft alleen p-waarden zonder effectgroottes.',
         en='<b>Design:</b> meta-analysis of 18 comparative studies (2000 to 2020) with 871 patients with spontaneously ruptured HCC: emergency transarterial embolisation (TAE) followed by staged hepatectomy (423) versus emergency hepatectomy (448). <b>Results:</b> no difference in successful haemostasis (p=0.42), postoperative hospital stay (p=0.12) or complications (p=0.08). TAE followed by staged resection gave shorter operating time (p<0.00001), less blood loss (p=0.007), fewer transfusions (p=0.003), lower in-hospital mortality (p<0.00001) and higher 1- and 3-year survival (p<0.0001 and p=0.003). <b>Meaning:</b> suggests TAE as the first step in resectable ruptured HCC; the pooled studies are not randomised, selection between groups cannot be excluded, and the abstract gives only p-values without effect sizes.',
         pop={'geen': True, 'bewijs': ['Eighteen studies with 871 patients were finally included in this meta-analysis, 448 in EH group and 423 in TAE + SH group.'], 'door': DOOR}),
    dict(kaart='hcc-ablatie', lijst='ongoing',
         titel='A randomised controlled trial of Standard Of Care versus RadioAblaTion in Early Stage HepatoCellular Carcinoma (SOCRATES HCC)',
         venue_nl='ANZCTR · ACTRN12621001444875 · fase 2', venue_en='ANZCTR · ACTRN12621001444875 · phase 2',
         url='https://doi.org/10.1186/s12885-024-12504-2', sk=202401, score=None,
         nl='<b>Opzet:</b> gerandomiseerde multicentrische fase II-studie (TROG 21.07) bij een solitair HCC tot 8 cm dat niet in aanmerking komt voor resectie of transplantatie. Cohort 1: 118 patienten met tumoren ≤3 cm die geschikt zijn voor thermale ablatie, 1:1 thermale ablatie tegen stereotactische radiotherapie (SABR). Cohort 2: 100 patienten met tumoren groter dan 3 tot 8 cm, of ≤3 cm en niet geschikt voor ablatie, 1:1 SABR tegen de beste andere standaardbehandeling, waaronder transarteriële therapie. Primair eindpunt vrijheid van lokale progressie na 2 jaar; daarnaast progressievrije en totale overleving, bijwerkingen, door de patient gerapporteerde uitkomsten en kosteneffectiviteit. <b>Doel:</b> de eerste gerandomiseerde vergelijking van SABR met thermale ablatie bij HCC ≤3 cm; de studie toetst of SABR superieur is. <b>Status:</b> protocol gepubliceerd in BMC Cancer 2024, geregistreerd op 21 oktober 2021; nog geen resultaten in de bronbestanden van de site.',
         en='<b>Design:</b> randomised multicentre phase II trial (TROG 21.07) in a solitary HCC up to 8 cm not eligible for resection or transplantation. Cohort 1: 118 patients with tumours ≤3 cm eligible for thermal ablation, 1:1 thermal ablation versus stereotactic ablative body radiotherapy (SABR). Cohort 2: 100 patients with tumours larger than 3 up to 8 cm, or ≤3 cm and ineligible for ablation, 1:1 SABR versus best other standard of care including transarterial therapies. Primary endpoint freedom from local progression at 2 years; secondary progression-free and overall survival, adverse events, patient-reported outcomes and cost effectiveness. <b>Aim:</b> the first randomised comparison of SABR with thermal ablation in HCC ≤3 cm; the trial tests whether SABR is superior. <b>Status:</b> protocol published in BMC Cancer 2024, registered on 21 October 2021; no results yet in the site source files.',
         pop={'gmax': 8.0, 'nmax': 1, 'bewijs': ['patients with a solitary HCC ≤ 8 cm, ineligible for surgical resection or transplantation'], 'door': DOOR}),
]

AFKORTINGEN = {'Clinical and Translational Oncology': 'Clin Transl Oncol'}

# nieuwe resultaatregel (kaart, nl, en), achteraan in results
NIEUWE_REGELS = [
    ('long-ablatie',
     'Longmetastasen, drie lokale behandelingen naast elkaar (retrospectief, één centrum, 511 patiënten, propensity-gewogen, mediane follow-up 22 maanden): geen verschil in overleving tussen percutane ablatie, sublobaire resectie en SBRT; ablatie gaf geen hoger risico op lokale progressie dan resectie, SBRT wel een lager risico (HR 0,26; p=0,023); ernstige toxiciteit 2,1 tot 2,6% in alle groepen (Chest 2024).',
     'Lung metastases, three local treatments side by side (retrospective, single centre, 511 patients, propensity weighted, median follow-up 22 months): no difference in overall survival between percutaneous ablation, sublobar resection and SBRT; ablation carried no higher risk of local progression than resection, whereas SBRT carried a lower risk (HR 0.26; p=0.023); severe toxicity 2.1 to 2.6% in all groups (Chest 2024).'),
]

RJ = 'buiten IR: radiojodium'
# doi -> (pmid, kaart, besluit, reden); titels komen uit data/archief/grens.json
BESLUITEN = {
 '10.3390/biomedicines13020255': ('40002668', 'thyroid-ablatie', 'afgewezen', 'zwak bewijs: retrospectief, 8 patienten met structureel recidief van gedifferentieerd schildkliercarcinoom, korte follow-up (gemiddeld 13,25 maanden)'),
 '10.3389/fonc.2025.1591752': ('40969256', None, 'afgewezen', 'geen kaart: bronchiale arteriele chemo-embolisatie bij inoperabel NSCLC (retrospectief vergelijkend, 112 tegen 120 met chemotherapie; screening noemde RCT)'),
 '10.1111/cen.15152': ('39440519', None, 'afgewezen', RJ),
 '10.1097/med.0000000000000932': ('41070816', None, 'afgewezen', RJ),
 '10.21037/jtd-2025-1849': ('41522099', None, 'afgewezen', 'geen kaart: bronchoscopische ablatie bij NSCLC (narratief overzicht)'),
 '10.1097/as9.0000000000000620': ('41451195', None, 'afgewezen', 'geen kaart: resectie of ablatie bij levermetastasen van uveamelanoom (retrospectief, 58 patienten, groepen gekozen op uitgebreidheid); geen percutane leverperfusie'),
 '10.3390/cancers17243959': ('41463207', None, 'afgewezen', 'geen getallen: enquete onder oncologen over pulmonale metastasectomie na PuLMiCC, geen IR-uitkomst'),
 '10.1007/s12020-025-04183-1': ('39893603', None, 'afgewezen', RJ),
 '10.1080/20450923.2025.2516994': ('40528356', 'haic-hcc', 'gezien_archief', 'fase 2 enkelarmig, 39 patienten, HAIC met oxaliplatine plus raltitrexed (respons 48,7%, mediane OS 11,2 maanden); de gerandomiseerde trials op de pagina (HAIC tegen TACE en tegen sorafenib, J Clin Oncol 2022) tonen het effect van HAIC sterker'),
 '10.1016/j.biomaterials.2024.123020': ('39693784', None, 'afgewezen', 'geen kaart: fluorescente probes voor beeldvorming van lymfekliermetastasen (overzicht, preklinisch)'),
 '10.1016/j.gie.2025.06.008': ('40680897', None, 'afgewezen', 'geen kaart: EUS-geleide RFA bij niet-resectabel pancreascarcinoom (endoscopisch)'),
 '10.2147/rru.s498872': ('39925459', None, 'afgewezen', 'geen kaart: focale therapie prostaatcarcinoom (transurethrale waterdampablatie)'),
 '10.1016/j.bbcan.2025.189285': ('39938664', None, 'afgewezen', 'geen kaart: ablatie in combinatie met immunotherapie (narratief overzicht, geen eigen data)'),
 '10.4251/wjgo.v17.i2.99612': ('39958544', 'haic-hcc', 'afgewezen', 'commentaar op een netwerkmeta-analyse, geen eigen data'),
 '10.3904/kjim.2024.293': ('39995262', None, 'afgewezen', 'geen kaart: endoscopische (EUS-geleide) ablatie van neuro-endocriene pancreastumoren'),
 '10.1016/j.clon.2025.103954': ('41197301', None, 'afgewezen', RJ),
 '10.3348/kjr.2024.0909': ('40307200', None, 'afgewezen', 'geen kaart: RFA van pleiomorf adenoom van de parotis (benigne)'),
 '10.7461/jcen.2025.e2024.12.005': ('40534231', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van hersen- en hoofd-halstumoren (review met eigen serie)'),
 '10.1097/mnm.0000000000002006': ('40583572', None, 'afgewezen', RJ),
 '10.1002/ueg2.12710': ('39540703', None, 'afgewezen', 'geen kaart: endoscopische echografie bij neuro-endocriene pancreastumoren (overzicht)'),
 '10.1097/mou.0000000000001329': ('40810304', None, 'afgewezen', 'buiten IR: hypertherme intravesicale chemotherapie bij blaascarcinoom'),
 '10.1111/bju.16496': ('39101639', None, 'afgewezen', 'geen kaart: IRE bij gelokaliseerd prostaatcarcinoom (immunologische eindpunten, 30 patienten)'),
 '10.1016/j.hpb.2024.12.023': ('39827007', None, 'afgewezen', 'buiten IR: leverfunctiebeeldvorming en genoomsequencing bij resectabele CRLM'),
 '10.4103/jrms.jrms_679_25': ('41623445', None, 'afgewezen', 'buiten IR: epidemiologie mobiele telefoons en borstkanker'),
 '10.1177/03008916251336055': ('40251799', None, 'afgewezen', 'buiten IR: salvage-radiotherapie bij lymfeklierrecidief gynaecologische tumoren'),
 '10.1080/14728214.2025.2504376': ('40353504', None, 'afgewezen', 'buiten IR: overzicht therapie gericht op tumorgeassocieerde macrofagen'),
 '10.23736/s2724-6051.25.06421-3': ('41128037', None, 'afgewezen', 'buiten IR: endoscopische thuliumlaser bij UTUC'),
 '10.7759/cureus.94455': ('41246593', None, 'afgewezen', 'buiten IR: transurethrale laserablatie bij blaascarcinoom'),
 '10.1007/s00345-025-05730-1': ('40481864', None, 'afgewezen', 'buiten IR: uitwendige radiotherapie prostaatcarcinoom'),
 '10.1111/iju.70160': ('40545780', None, 'afgewezen', 'geen kaart: echografische technieken voor behandeling van prostaatcarcinoom (overzicht)'),
 '10.3389/fruro.2025.1599763': ('41246549', None, 'afgewezen', 'geen kaart: focale therapie prostaatcarcinoom en androgeenblokkade (overzicht)'),
 '10.1007/s10555-024-10236-0': ('39875680', None, 'afgewezen', 'buiten IR: systemische therapie met radiotherapie bij botmetastasen'),
 '10.21037/apm-25-29': ('40931619', None, 'afgewezen', 'buiten IR: naadlekkage na oesofagusresectie (overzicht)'),
 '10.1053/j.gastro.2024.10.038': ('39708000', None, 'afgewezen', 'geen oncologie: vena porta-trombose bij cirrose (AGA-update)'),
 '10.3174/ajnr.a8624': ('39694613', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van meningeoom van de voorste schedelbasis (technische serie)'),
 '10.1177/10732748251390031': ('41105967', None, 'afgewezen', 'geen kaart: bland embolisatie van hepatisch epithelioid hemangio-endothelioom (case series, 3 patienten)'),
 '10.3390/diseases13100340': ('41149074', None, 'afgewezen', 'geen kaart: endoscopische calcium-elektroporatie bij maagcarcinoom (case series)'),
 '10.1007/s12094-023-03232-3': ('37328589', 'tumorbloeding', 'opgenomen', 'meta-analyse 18 vergelijkende studies (871): TAE gevolgd door gefaseerde resectie tegen spoedhepatectomie bij geruptureerd HCC, lagere ziekenhuismortaliteit en betere 1- en 3-jaarsoverleving, geen verschil in hemostase; alleen p-waarden in abstract; latest, geen tekstwijziging (kaart door andere werker bewerkt)'),
 '10.1111/cen.15134': ('39233456', None, 'afgewezen', RJ),
 '10.4103/iju.iju_370_23': ('38314081', None, 'afgewezen', 'geen kaart: IRE als focale therapie bij gelokaliseerd prostaatcarcinoom (systematische review)'),
 '10.1016/j.ejso.2023.107279': ('38000116', None, 'afgewezen', 'buiten IR: prognostische factoren na resectie van gecombineerd HCC-cholangiocarcinoom'),
 '10.4143/crt.2023.920': ('38097919', None, 'afgewezen', 'buiten IR: SBRT bij colorectale longoligometastasen, zonder vergelijking met ablatie'),
 '10.1097/rlu.0000000000005022': ('38271262', None, 'afgewezen', RJ),
 '10.1097/js9.0000000000001407': ('38537056', None, 'afgewezen', 'geen kaart: cryochirurgie bij lokaal gevorderd of gemetastaseerd pancreascarcinoom (meta-analyse 9 studies, 368, deels intraoperatief); de pancreaspagina gaat over IRE'),
 '10.1016/j.jmig.2024.06.007': ('38901689', None, 'afgewezen', 'geen oncologie: buikwandendometriose (benigne)'),
 '10.1016/j.jvs.2024.03.443': ('38580159', None, 'afgewezen', 'geen kaart: glomus caroticum-tumoren (systematische analyse, chirurgisch)'),
 '10.1038/s41391-023-00699-7': ('37507479', None, 'afgewezen', 'geen kaart: focale therapie prostaatcarcinoom (systematische review)'),
 '10.1186/s12885-024-12504-2': ('38973009', 'hcc-ablatie', 'opgenomen', 'protocol SOCRATES-HCC (TROG 21.07): eerste gerandomiseerde vergelijking thermale ablatie tegen SABR bij HCC tot 3 cm (118) en SABR tegen standaardzorg tot 8 cm (100); als lopende studie toegevoegd'),
 '10.3389/fimmu.2024.1421520': ('39156893', 'hcc-tace', 'gezien_archief', 'meta-analyse 16 overwegend observationele studies, TACE of HAIC plus immuun-doelgerichte therapie tegen alleen systemisch (OS HR 0,51); de fase III-trials (EMERALD-1, LEAP-012) en meta-analyses van RCT\'s (Liver Cancer 2026, ESMO GO 2026) op de pagina tonen dit sterker'),
 '10.1007/s00270-024-03865-z': ('39375236', 'hcc-tare', 'gezien_archief', 'meta-analyse 6 studies (1 RCT, 1209): transradiale tegen transfemorale toegang bij TARE, alleen kortere proceduretijd; procedurele vraag die het bewijsbeeld van de pagina niet verandert'),
 '10.1007/s00270-024-03687-z': (None, None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van glomus jugulare-tumoren (meta-analyse)'),
 '10.1016/j.jvir.2023.12.109': (None, 'long-ablatie', 'afgewezen', 'geen getallen: congresabstract (SIR 2024) zonder abstracttekst in de bestanden; ablatie tegen SBRT staat al op de pagina via de meta-analyse Chin Med J 2022'),
 '10.1016/s2468-1253(23)00316-3': ('37980921', None, 'afgewezen', 'geen kaart: lokale therapie bij oligometastatisch oesofagusplaveiselcelcarcinoom (ESO-Shanghai 13), geen IR-specifieke techniek'),
 '10.15586/jkcvhl.v11i2.328': ('38799379', None, 'afgewezen', 'geen kaart: preoperatieve superselectieve embolisatie voor laparoscopische partiele nefrectomie'),
 '10.1080/09553002.2024.2347357': ('38687687', None, 'afgewezen', 'geen kaart: percutane jodium-125-zaadimplantatie plus arteriele infusiechemotherapie bij gevorderd pancreascarcinoom'),
 '10.1016/j.wneu.2024.08.058': ('39147025', None, 'afgewezen', 'geen kaart: pre-embolisatie van glomus caroticum-paraganglioom met EVOH'),
 '10.1038/s41598-024-56642-w': ('38472493', None, 'afgewezen', 'geen kaart: DEB-TACE plus chemotherapie bij lokaal gevorderd mammacarcinoom (60 patienten, mRECIST)'),
 '10.1016/j.chest.2023.12.013': ('38103730', 'long-ablatie', 'opgenomen', 'propensity-gewogen vergelijking sublobaire resectie, SBRT en percutane ablatie bij longmetastasen (511): geen verschil in overleving, ablatie niet slechter dan resectie voor lokale progressie, SBRT lager (HR 0,26); 2-jaarscijfers per groep in abstract niet eenduidig, niet overgenomen; latest en results'),
 '10.2174/1573405620666230328083639': ('37018524', 'bot-consolidatie', 'afgewezen', 'zwak bewijs: 8 patienten zonder controlegroep ondanks "randomised" in de titel'),
 '10.1016/j.jocn.2024.01.017': ('38244529', None, 'afgewezen', 'geen kaart: pre-embolisatie met EVOH bij paragangliomen in het hoofd-halsgebied'),
}


def main():
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        if (it.get('doi') or '') in BESLUITEN:
            titels.setdefault(it['doi'], it['titel'])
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
            venue = p['venue_' + taal]
            if p['lijst'] == 'ongoing':
                rij = [p['titel'], venue, p['url'], p[taal], p['sk']]
            else:
                rij = [p['titel'], venue, p['url'], p[taal], p['sk'], None, p['score']]
            c[taal][p['lijst']].append(rij)
        wijz.append(f"pub {p['kaart']}/{p['lijst']}: {p['url']}")
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for kaart, nl, en in NIEUWE_REGELS:
        for taal, tekst in (('nl', nl), ('en', en)):
            lst = d['cards'][kaart][taal]['results']
            if tekst in lst:
                continue
            lst.append(tekst)
            wijz.append(f'{kaart} results/{taal} nieuw')

    if wijz:
        d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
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
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
