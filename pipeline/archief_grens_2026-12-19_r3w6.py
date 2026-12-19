#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6 (run 3): 60 grensgevallen uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst (2020), na aftrek van gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is; items die al in gezien.json staan (doi of pmid)
# worden overgeslagen. Kaartteksten worden alleen gewijzigd als de oude tekst nog letterlijk zo staat.
# Alle getallen komen letterlijk uit het abstract in data/archief/grens.json.
# Let op: sinds deze ronde bestaat de pagina prostaat-ablatie; focale ablatie van prostaatcarcinoom
# is dus niet langer "geen kaart".
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart='prostaat-ablatie', lijst='latest',
         titel='Comparing the Oncological Outcomes of Cryoablation vs. Radical Prostatectomy in Low-Intermediate Risk Localized Prostate Cancer',
         venue_nl='Frontiers in Oncology · 2020', venue_en='Frontiers in Oncology · 2020',
         url='https://doi.org/10.3389/fonc.2020.01489', sk=202001,
         score={'d': 'retro', 'n': 7768, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> SEER-populatiecohort (2004 tot 2015) van cryoablatie tegen radicale prostatectomie bij laag- en intermediair-risico gelokaliseerd prostaatcarcinoom, met 1:3 propensity score matching (1942 cryoablatie, 5826 prostatectomie) en als controle een gewogen analyse (SMRW); mediane follow-up 85 en 72 maanden. <b>Resultaten:</b> na cryoablatie een lagere kankerspecifieke overleving (HR 2,07; p=0,007) en totale overleving (HR 2,09; p<0,001), bevestigd in het gewogen model (HR 2,66 en 2,29; beide p<0,001). 10-jaars kankerspecifieke overleving 98,1% tegen 99,2% en totale overleving 61,3% tegen 79,9%. <b>Kanttekening:</b> registerdata zonder PSA-, biopsie- of functie-uitkomsten, en het abstract onderscheidt focale cryoablatie niet van behandeling van de hele klier. Het grote verschil in totale overleving kan wijzen op selectie van oudere of minder fitte patienten voor cryoablatie; ook het kleine absolute verschil in kankerspecifieke overleving valt wel uit in het nadeel van cryoablatie.',
         en='<b>Design:</b> SEER population cohort (2004 to 2015) of cryoablation versus radical prostatectomy in low- and intermediate-risk localised prostate cancer, with 1:3 propensity score matching (1,942 cryoablation, 5,826 prostatectomy) and a weighted analysis (SMRW) as a check; median follow-up 85 and 72 months. <b>Results:</b> lower cancer-specific survival (HR 2.07; p=0.007) and overall survival (HR 2.09; p<0.001) after cryoablation, confirmed in the weighted model (HR 2.66 and 2.29; both p<0.001). 10-year cancer-specific survival 98.1% versus 99.2% and overall survival 61.3% versus 79.9%. <b>Caveat:</b> registry data without PSA, biopsy or functional outcomes, and the abstract does not separate focal cryoablation from whole-gland treatment. The large difference in overall survival may reflect selection of older or less fit patients for cryoablation; the small absolute difference in cancer-specific survival nevertheless also favours prostatectomy.',
         pop={'geen': True, 'bewijs': ['PCa patients who received CA or RP between 2004 and 2015 were identified from the Surveillance, Epidemiology, and End Results database.'], 'door': DOOR}),
    dict(kaart='hcc-tace', lijst='latest',
         titel='Liver transplantation in hepatocellular carcinoma after tumour downstaging (XXL): a randomised, controlled, phase 2b/3 trial',
         venue_nl='The Lancet Oncology · 2020', venue_en='The Lancet Oncology · 2020',
         url='https://doi.org/10.1016/s1470-2045(20)30224-2', sk=202001,
         score={'d': 'rct', 'n': 45, 'mc': 1, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> open-label multicentrische gerandomiseerde fase 2b/3-trial (XXL; negen Italiaanse transplantatiecentra, inclusie 2011 tot 2015) bij patienten van 18 tot 65 jaar met HCC buiten de Milaancriteria, zonder macrovasculaire invasie of extrahepatische ziekte. Downstaging met locoregionale, chirurgische of systemische behandeling volgens het MDO; wie na 3 maanden observatie een partiële of complete respons volgens mRECIST hield, werd 1:1 gerandomiseerd tussen levertransplantatie en voortgezette locoregionale en systemische behandeling bij progressie. <b>Resultaten:</b> van 74 ingesloten patienten vielen er 29 voor randomisatie af; 45 werden gerandomiseerd (23 transplantatie, 22 controle), mediane follow-up 71 maanden. 5-jaars tumorgebeurtenisvrije overleving 76,8% tegen 18,3% (HR 0,20; 95% BI 0,07 tot 0,57; p=0,003) en totale overleving 77,5% tegen 31,2% (HR 0,32; 95% BI 0,11 tot 0,92; p=0,035). Behandelingsgerelateerde sterfte 8% tegen 9%. <b>Betekenis:</b> na geslaagde en blijvende downstaging gaf transplantatie een duidelijk betere overleving dan doorgaan met locoregionale behandeling. De trial is klein en werd vroegtijdig gesloten door een gewijzigd allocatiebeleid, en het abstract vermeldt niet welk deel met TACE werd gedownstaged.',
         en='<b>Design:</b> open-label multicentre randomised phase 2b/3 trial (XXL; nine Italian transplant centres, enrolment 2011 to 2015) in patients aged 18 to 65 years with HCC beyond the Milan criteria, without macrovascular invasion or extrahepatic spread. Downstaging with locoregional, surgical or systemic therapy by multidisciplinary decision; patients with a sustained partial or complete response by mRECIST after a 3-month observation period were randomised 1:1 to liver transplantation or continued locoregional and systemic treatment at progression. <b>Results:</b> of 74 enrolled patients, 29 dropped out before randomisation; 45 were randomised (23 transplantation, 22 control), median follow-up 71 months. 5-year tumour event-free survival 76.8% versus 18.3% (HR 0.20; 95% CI 0.07 to 0.57; p=0.003) and overall survival 77.5% versus 31.2% (HR 0.32; 95% CI 0.11 to 0.92; p=0.035). Treatment-related deaths 8% versus 9%. <b>Meaning:</b> after successful and sustained downstaging, transplantation gave clearly better survival than continuing locoregional treatment. The trial is small and closed early because of a change in organ allocation policy, and the abstract does not report what share was downstaged with TACE.',
         pop={'geen': True, 'bewijs': ['Patients aged 18-65 years with hepatocellular carcinoma beyond the Milan criteria, absence of macrovascular invasion or extrahepatic spread'], 'door': DOOR}),
]

AFKORTINGEN = {'Frontiers in Oncology': 'Front Oncol', 'The Lancet Oncology': 'Lancet Oncol'}

# Tekstwijzigingen: (kaart, veld, index, oud_nl, nieuw_nl, oud_en, nieuw_en)
_PA_NL = 'Tegen prostatectomie (meta-analyse, 11 observationele studies, 8399 patiënten, verschillende focale technieken): na 12 maanden betere continentie (<b>OR 3,45</b>) en erectiele functie (<b>OR 6,43</b>), maar vaker salvagebehandeling (HR 2,05; p=0,002), zonder verschil in totale overleving (Int Urol Nephrol 2026).'
_PA_EN = 'Versus prostatectomy (meta-analysis, 11 observational studies, 8,399 patients, various focal techniques): better continence (<b>OR 3.45</b>) and erectile function (<b>OR 6.43</b>) at 12 months, but more salvage treatment (HR 2.05; p=0.002), with no difference in overall survival (Int Urol Nephrol 2026).'
TEKST = [
    ('prostaat-ablatie', 'results', 0,
     _PA_NL,
     _PA_NL + ' Cryoablatie gaf in SEER (gematcht, 1942 tegen 5826 patiënten, focaal of hele klier niet vermeld) een lagere kankerspecifieke overleving dan prostatectomie (HR 2,07; 10-jaars 98,1% tegen 99,2%; Front Oncol 2020).',
     _PA_EN,
     _PA_EN + ' In SEER (matched, 1,942 versus 5,826 patients, focal or whole-gland not stated) cryoablation gave lower cancer-specific survival than prostatectomy (HR 2.07; 10-year 98.1% versus 99.2%; Front Oncol 2020).'),
]

RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'
EUS = 'geen kaart: EUS-geleide ablatie van pancreaslaesies (endoscopisch)'
DEBIRI = 'geen kaart: TACE met irinotecan-microsferen (DEBIRI) bij colorectale levermetastasen'
# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 '10.1634/theoncologist.2019-0693': ('32490570', 'crc-ablatie', 'gezien_archief', 'tussentijdse veiligheidsanalyse van ORCHESTRA (eerste 100 patienten); de eindresultaten (ORCHESTRA, JAMA 2026) staan al op de pagina'),
 '10.1080/0284186x.2020.1785003': ('32603613', None, 'afgewezen', RJ),
 '10.3803/enm.2020.681': ('32981299', None, 'afgewezen', RJ),
 '10.29271/jcpsp.2020.01.28': ('31931928', None, 'afgewezen', 'geen oncologie: osteosynthese van traumatische bekkenfracturen'),
 '10.1634/theoncologist.2019-0672': ('32162821', None, 'afgewezen', RT + ' (SBRT tegen chirurgie bij myelumcompressie, vroegtijdig gestopt na 10 patienten)'),
 '10.1016/j.avsg.2019.09.025': ('31634604', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van glomus caroticumtumoren (administratieve database)'),
 '10.3760/cma.j.cn112139-20200218-00094': ('33120445', 'pve', 'afgewezen', 'geen getallen: narratief overzicht over ALPPS (chirurgie)'),
 '10.3803/enm.2020.747': ('33202517', None, 'afgewezen', RJ),
 '10.1016/s1470-2045(20)30224-2': ('32615109', 'hcc-tace', 'opgenomen', 'XXL: RCT levertransplantatie tegen voortgezette locoregionale behandeling na geslaagde downstaging (45 gerandomiseerd), 5-jaars overleving 77,5% tegen 31,2%; onderbouwt de waarde van downstaging; latest, geen tekstwijziging (signalering voor alts)'),
 '10.1093/ndt/gfy240': ('30102333', None, 'afgewezen', 'geen oncologie: biomarkers bij chronische nierschade'),
 'pmid:32862592': ('32862592', None, 'afgewezen', 'geen kaart: arteriële infusie en TACE bij levermetastasen van maagcarcinoom (endostatine, J BUON)'),
 '10.1016/j.breast.2020.10.010': ('33161336', None, 'afgewezen', RT + ' (partiële borstbestraling)'),
 '10.7759/cureus.12332': ('33403191', None, 'afgewezen', RJ),
 '10.1111/tbj.14004': ('32772474', None, 'afgewezen', 'buiten IR: snijrandbeoordeling bij lumpectomie (MarginProbe)'),
 '10.3803/enm.2020.35.1.115': ('32207271', None, 'afgewezen', RJ),
 '10.1007/978-1-4939-9798-5_9': ('31435922', 'ire-pancreas', 'afgewezen', 'zwak bewijs: methodehoofdstuk over sonoporatie, fase 1 met 10 patienten tegen historische controles'),
 '10.1001/jamanetworkopen.2020.8522': ('32639566', None, 'afgewezen', 'buiten IR: chirurgische navigatie bij rectumcarcinoom'),
 '10.21873/invivo.11824': ('32111770', None, 'afgewezen', DEBIRI + ' (zelfgekozen arm, 30 patienten, voorlopig)'),
 '10.1089/end.2019.0750': ('32164441', None, 'afgewezen', 'buiten IR: instillatie van mitomycine na ureteroscopie'),
 'pmid:32538746': ('32538746', 'hcc-tace', 'afgewezen', 'zwak bewijs: lobaplatine tegen cisplatine bij TACE, aantallen en effectgroottes ontbreken in het abstract'),
 '10.1080/02656736.2020.1803424': (None, None, 'afgewezen', 'buiten IR: leverresectie met cytoreductieve chirurgie en HIPEC'),
 '10.7150/jca.39465': ('32047569', 'long-ablatie', 'gezien_archief', 'SEER-analyse ablatie tegen SBRT bij inoperabel stadium IA NSCLC (6395), geen verschil in overleving; dezelfde SEER-vergelijking staat al op de pagina (JNCCN 2019, SEER-Medicare Acad Radiol 2022, meta-analyse Lung Cancer 2023)'),
 '10.3390/cancers12092557': ('32911759', 'leverperfusie', 'gezien_archief', 'narratief-systematisch overzicht van 110 studies zonder pooling; de meta-analyse van overleving per behandeling (Melanoma Research 2019) staat al op de pagina'),
 '10.1080/00365521.2020.1797870': ('32730715', None, 'afgewezen', EUS),
 '10.1055/a-1221-5012': ('33015325', None, 'afgewezen', EUS),
 '10.4103/eus.eus_74_19': ('32295966', None, 'afgewezen', EUS),
 '10.1080/14737140.2020.1814748': ('32930618', 'net-embolisatie', 'gezien_archief', 'regressieanalyse van respons als surrogaat voor overleving na radio-embolisatie (32 observationele studies); de gepoolde effectiviteit staat al op de pagina (meta-analyse J Nucl Med 2014)'),
 '10.1186/s13014-020-1480-0': ('32019553', None, 'afgewezen', RT + ' (SBRT bijniermetastasen, 28 patienten, eenarmig)'),
 '10.1055/s-0039-1692655': ('31230345', None, 'afgewezen', 'geen kaart: beeldgeleide embolisatie en ablatie bij solide tumoren bij kinderen'),
 '10.3748/wjg.v26.i23.3213': ('32684736', None, 'afgewezen', EUS),
 '10.1016/j.ctarc.2020.100228': ('33130431', None, 'afgewezen', 'buiten IR: centrale halsklierdissectie bij schildkliercarcinoom'),
 '10.1007/s11255-020-02441-x': ('32219641', None, 'afgewezen', 'buiten IR: robot- tegen laparoscopische partiële nefrectomie bij angiomyolipoom'),
 'pmid:32741440': ('32741440', None, 'afgewezen', EUS),
 '10.1186/s12902-020-00555-y': ('32503586', None, 'afgewezen', 'case report: compartimentsyndroom na staken van schildklierhormoon'),
 '10.1007/s11604-020-01007-2': ('32564291', 'tumorbloeding', 'gezien_archief', 'propensity-gematcht cohort (102, gematcht 20 tegen 40) TAE gevolgd door gefaseerde resectie tegen spoedresectie bij geruptureerd HCC; valt binnen de meta-analyse van 18 vergelijkende studies (Clin Transl Oncol 2024) op de pagina'),
 '10.2967/jnumed.120.244384': ('32332146', None, 'afgewezen', RJ),
 '10.1183/13993003.00953-2019': ('32451346', None, 'afgewezen', 'geen kaart: richtlijn maligne pleuramesothelioom (beeldgeleide biopsie alleen als uitzondering genoemd)'),
 '10.1111/and.13789': ('32786087', 'prostaat-ablatie', 'gezien_archief', 'systematische review van IRE bij prostaatcarcinoom zonder pooling; de recentere en grotere review (29 studies, Transl Androl Urol 2025) staat al op de pagina'),
 '10.1007/s00432-020-03418-0': ('33108513', None, 'afgewezen', 'buiten IR: robotchirurgie tegen open chirurgie bij schildkliertumoren'),
 '10.1080/02656736.2020.1838627': ('33164634', 'hcc-ablatie', 'afgewezen', 'geen klinische uitkomst: grootte van de ablatiezone bij multibipolaire RFA in cirrotische tegen normale lever'),
 '10.1111/tbj.13754': ('31953972', None, 'afgewezen', 'geen kaart: HIFU-ablatie van borsttumoren (extracorporaal); de pagina bc-cryo gaat over cryoablatie'),
 '10.1001/jamanetworkopen.2020.0476': ('32134465', 'biopsie', 'gezien_archief', 'verkennende diagnostische studie (105) van confocale microscopie van beeldgeleide naaldbiopten in de interventiekamer, overeenstemming 95,2% met HE; geen invloed op opbrengst of complicaties gemeten'),
 '10.1097/md.0000000000021312': ('32791719', None, 'afgewezen', 'geen oncologie: gastro-intestinale bloeding na PCI'),
 '10.1097/cmr.0000000000000653': ('31895753', None, 'afgewezen', 'geen kaart: RFA van een levermetastase plus ipilimumab bij uveamelanoom (fase Ib/II, geen objectieve respons)'),
 '10.14338/ijpt-20-00013.1': ('33274252', None, 'afgewezen', RT + ' (protonentherapie)'),
 '10.23736/s1824-4785.18.03074-1': ('30221907', None, 'afgewezen', RJ),
 '10.1016/j.euo.2019.04.008': ('31103721', 'prostaat-ablatie', 'gezien_archief', 'prospectief cohort focale IRE (123, mediane follow-up 36 maanden, in-field recidief 2,7 tot 9,8%); valt binnen de systematische review van focale IRE (29 studies, Transl Androl Urol 2025) op de pagina'),
 '10.3389/fonc.2020.01489': ('32983986', 'prostaat-ablatie', 'opgenomen', 'SEER-cohort cryoablatie tegen prostatectomie (1942 tegen 5826 gematcht): lagere kankerspecifieke overleving na cryoablatie (HR 2,07); ongunstige vergelijkende uitkomst die op de pagina ontbrak; latest plus tekstwijziging results'),
 '10.1111/1759-7714.13522': ('32603550', None, 'afgewezen', 'geen kaart: bronchiale arteriële chemo-embolisatie bij longcarcinoom'),
 '10.3389/fendo.2020.00382': ('32612576', None, 'afgewezen', 'buiten IR: biomarker na radiojodiumablatie'),
 '10.5173/ceju.2020.0009': ('32782830', 'prostaat-ablatie', 'afgewezen', 'zwak bewijs: niet-gerandomiseerde vergelijking van ablatie van de hele klier (HIFU, cryo, brachytherapie) met active surveillance bij laag risico, 24 maanden'),
 '10.1016/j.ijrobp.2019.12.004': ('32001057', None, 'afgewezen', RT + ' (curatieve bestraling HCC, fase 2)'),
 '10.1093/cid/ciz860': ('31504352', 'hcc-tace', 'afgewezen', 'buiten IR: antivirale profylaxe bij HBV-gerelateerd HCC tijdens transarteriële therapie'),
 '10.1016/j.jvir.2020.08.011': ('33143997', 'crc-tare', 'afgewezen', 'geen klinische uitkomst: vrij yttrium-90 in bloed na radio-embolisatie (20 patienten)'),
 '10.5797/jnet.ra.2020-0112': ('37502137', None, 'afgewezen', 'geen getallen: overzicht embolisatie van parasellaire tumoren'),
 '10.1038/s41416-020-0917-4': ('32507854', None, 'afgewezen', DEBIRI + ' (FFCD-1201, eenarmige fase 2, primair eindpunt niet gehaald)'),
 '10.4251/wjgo.v12.i7.768': ('32864044', None, 'afgewezen', 'geen kaart: EUS-geleide plaatsing van fiducials (endoscopisch)'),
 '10.1016/j.dld.2020.05.051': ('32620520', None, 'afgewezen', DEBIRI + ' (CIREL, opzet en rationale)'),
 '10.1097/cad.0000000000000980': ('32932279', None, 'afgewezen', DEBIRI + ' (farmacokinetiek, 14 patienten)'),
 '10.1038/s41417-019-0104-z': ('31155611', 'crc-tare', 'afgewezen', 'zwak bewijs: fase Ib met 6 patienten, CAR-T via de leverarterie plus radio-embolisatie'),
}


def sleutel(it):
    if it.get('doi'):
        return it['doi'].lower()
    if it.get('pmid'):
        return 'pmid:' + str(it['pmid'])
    return None


def main():
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        k = sleutel(it)
        if k in BESLUITEN:
            titels.setdefault(k, it['titel'])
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

    for kaart, veld, i, oud_nl, nieuw_nl, oud_en, nieuw_en in TEKST:
        for taal, oud, nieuw in (('nl', oud_nl, nieuw_nl), ('en', oud_en, nieuw_en)):
            lijst = d['cards'][kaart][taal][veld]
            if lijst[i] == nieuw:
                continue
            if lijst[i] != oud:
                sys.exit(f'TEKST GEWIJZIGD door ander, opnieuw beslissen: {kaart}/{taal}/{veld}[{i}]: {lijst[i]}')
            lijst[i] = nieuw
            wijz.append(f'tekst {kaart}/{taal}/{veld}[{i}]')

    if wijz:
        d['bijgewerkt'] = DATUM
        json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = overgeslagen = 0
    for k, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        doi = None if k.startswith('pmid:') else k
        if (doi and doi in al_doi) or (pmid and pmid in al_pmid):
            overgeslagen += 1
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': titels[k].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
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
