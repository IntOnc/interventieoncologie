#!/usr/bin/env python3
# Archiefronde 2026-12-20, werker 6: 60 grensgevallen uit data/archief/grens.json met publicatiejaar 1996 tot en met 1998,
# na aftrek van pipeline/gezien.json, in de volgorde: "sterke opzet maar geen kaart op regels" (nieuwste jaar eerst).
# Alle 60 vielen in die eerste groep (82 open in deze jaren).
# Twee opnames op hcc-tace (oude, negatieve RCT's rond resectie) en een tekstwijziging (bewijsnoot preoperatieve TACE).
# Getallen komen letterlijk uit de abstracts in data/archief/grens.json. Eerste auteur stond niet op het record en
# Crossref/PubMed waren niet bereikbaar, dus zesde element None (de Action vult auteurs later aan).
# Sorteersleutel: publicatiemaand staat niet in de bestanden, dus JJJJ01.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
import json, re, sys

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM
KAART = 'hcc-tace'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='chir',
         titel='A prospective randomized trial of the preventive effect of pre-operative transcatheter arterial embolization against recurrence of hepatocellular carcinoma',
         tijdschrift='Japanese Journal of Cancer Research', afk='Jpn J Cancer Res', jaar=1996, doi='10.1111/j.1349-7006.1996.tb03160.x', sk=199601,
         score={'d': 'rct', 'n': 97, 'mc': 0, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='preoperatieve TAE gevolgd door hepatectomie tegenover hepatectomie alleen',
         nl='<b>Opzet:</b> gerandomiseerde trial bij solitair HCC van 2 tot 5 cm: hepatectomie met preoperatieve transarteriële embolisatie (n=50) tegen hepatectomie zonder (n=47); 18 van 115 geregistreerde patiënten (15,7%) na randomisatie uitgesloten; observatieduur na de operatie 4,0 tot 6,6 jaar. <b>Resultaten:</b> necrose in het resectiepreparaat 74,8% na TAE tegen 6,8% zonder (p<0,01), maar de kankervrije overleving na hepatectomie verschilde weinig (39,1% tegen 31,1%). <b>Betekenis:</b> preoperatieve embolisatie maakte de zichtbare tumor grotendeels necrotisch zonder minder recidief; de auteurs wijten dat aan micrometastasen en tumortrombus buiten bereik van de embolisatie. Oude techniek, eencentrum en uitval na randomisatie; in lijn met de latere meta-analyse en fase 2-trial op deze pagina.',
         en='<b>Design:</b> randomised trial in solitary HCC of 2 to 5 cm: hepatectomy with preoperative transarterial embolisation (n=50) versus hepatectomy without (n=47); 18 of 115 registered patients (15.7%) excluded after randomisation; observation after surgery 4.0 to 6.6 years. <b>Results:</b> necrosis in the resection specimen 74.8% after TAE versus 6.8% without (p<0.01), but cancer-free survival after hepatectomy differed little (39.1% versus 31.1%). <b>Meaning:</b> preoperative embolisation made the visible tumour largely necrotic without less recurrence; the authors attribute this to micrometastases and tumour thrombus beyond the reach of embolisation. Old technique, single centre and dropout after randomisation; in line with the later meta-analysis and phase 2 trial on this page.',
         vgl_nl='Solitair HCC van 2 tot 5 cm: necrose 74,8% na preoperatieve TAE tegen 6,8%, maar kankervrije overleving 39,1% tegen 31,1%, weinig verschil.',
         vgl_en='Solitary HCC of 2 to 5 cm: necrosis 74.8% after preoperative TAE versus 6.8%, but cancer-free survival 39.1% versus 31.1%, little difference.',
         pop={'gmin': 2.0, 'gmax': 5.0, 'nmax': 1, 'bewijs': ['Of a total of 115 registered patients having solitary hepatocellular carcinoma (HCC) 2 to 5 cm in diameter'], 'door': DOOR}),
    dict(lijst='latest', groep='chir',
         titel='Postoperative adjuvant chemotherapy after curative resection of hepatocellular carcinoma: a randomized controlled trial',
         tijdschrift='Archives of Surgery', afk='Arch Surg', jaar=1998, doi='10.1001/archsurg.133.2.183', sk=199801,
         score={'d': 'rct', 'n': 66, 'mc': 0, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='adjuvante transarteriële lipiodol-cisplatine plus intraveneuze epirubicine na resectie tegenover geen adjuvante behandeling',
         nl='<b>Opzet:</b> gerandomiseerde trial in een verwijscentrum bij 66 patiënten zonder resttumor na curatieve resectie van HCC: intraveneuze epirubicine plus drie kuren transarteriële chemotherapie met een emulsie van gejodeerde olie en cisplatine (n=30) tegen geen adjuvante behandeling (n=36); mediane follow-up 28,3 maanden. <b>Resultaten:</b> recidief bij 23 van 30 tegen 17 van 36 patiënten (p=0,01), vaker extrahepatische metastasen (11 tegen 5; p=0,03); ziektevrije overleving na 1, 2 en 3 jaar 50%, 36% en 18% tegen 69%, 53% en 48% (p=0,04); complicaties van de chemotherapie bij 6 patiënten (20%), geen sterfte. <b>Betekenis:</b> een ongunstige uitkomst: dit adjuvante schema ging samen met meer recidief. Klein en eencentrum; de arteriële component was lipiodol met cisplatine zonder deeltjes en werd gecombineerd met systemische epirubicine, dus het effect is niet aan TACE alleen toe te schrijven.',
         en='<b>Design:</b> randomised trial at a referral centre in 66 patients without residual tumour after curative resection of HCC: intravenous epirubicin plus three courses of transarterial chemotherapy with an emulsion of iodised oil and cisplatin (n=30) versus no adjuvant treatment (n=36); median follow-up 28.3 months. <b>Results:</b> recurrence in 23 of 30 versus 17 of 36 patients (p=0.01), more extrahepatic metastases (11 versus 5; p=0.03); disease-free survival at 1, 2 and 3 years 50%, 36% and 18% versus 69%, 53% and 48% (p=0.04); chemotherapy-related complications in 6 patients (20%), no mortality. <b>Meaning:</b> an unfavourable outcome: this adjuvant regimen was associated with more recurrence. Small and single centre; the arterial component was lipiodol with cisplatin without particles, combined with systemic epirubicin, so the effect cannot be attributed to TACE alone.',
         vgl_nl='Adjuvant lipiodol-cisplatine intra-arterieel plus epirubicine intraveneus: vaker recidief (23 van 30 tegen 17 van 36; p=0,01) en 3-jaars ziektevrije overleving 18% tegen 48% (p=0,04).',
         vgl_en='Adjuvant intra-arterial lipiodol-cisplatin plus intravenous epirubicin: more recurrence (23 of 30 versus 17 of 36; p=0.01) and 3-year disease-free survival 18% versus 48% (p=0.04).',
         pop={'geen': True, 'bewijs': ['Sixty-six patients who survived the operation and had no demonstrable evidence of residual disease on ultrasonographic examination and hepatic angiographic testing at 1 month after surgery agreed to participate in the study.'], 'door': DOOR}),
]

# (groep-id, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst)
VERVANG = [
    ('chir', 'tace+chirurgie|chirurgie', 'n', 'nl', 'preoperatief vooral cohorten.',
     "preoperatief twee kleinere RCT's zonder winst in ziektevrije overleving (Jpn J Cancer Res 1996; CSGO-HBP-005, Hepatol Res 2024), verder cohorten."),
    ('chir', 'tace+chirurgie|chirurgie', 'n', 'en', 'preoperative mainly cohorts.',
     'preoperative two smaller RCTs without benefit in disease-free survival (Jpn J Cancer Res 1996; CSGO-HBP-005, Hepatol Res 2024), otherwise cohorts.'),
]

RJ = 'geen kaart: radiojodium of nucleaire diagnostiek bij schildkliercarcinoom (buiten IR)'
WACHT = 'geen abstract in grens.json of screening; opnieuw beoordelen zodra het abstract er is'
# sleutel (doi, of pmid:NUMMER) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 # 1998
 '10.1056/nejm199810083391504': ('9761805', None, 'afgewezen', 'geen kaart: orchidectomie met of zonder flutamide bij gemetastaseerd prostaatcarcinoom (hormonale therapie, buiten IR)'),
 '10.1001/archsurg.133.2.183': ('9484732', 'hcc-tace', 'opgenomen', 'RCT (66) adjuvante transarteriële lipiodol-cisplatine plus intraveneuze epirubicine na resectie van HCC: meer recidief (23 van 30 tegen 17 van 36; p=0,01) en slechtere 3-jaars ziektevrije overleving (18% tegen 48%); belangrijke ongunstige uitkomst, combinatieschema'),
 '10.1002/(sici)1098-2388(199804/05)14:3<248::aid-ssu9>3.0.co;2-8': ('9548608', None, 'afgewezen', 'geen kaart: narratief overzicht van intra-arteriële stopflow-infusie (diverse tumoren); geen eigen getoetste vergelijking'),
 '10.1002/hep.510270112': ('9425919', 'hcc-ablatie', 'gezien_archief', 'RCT (60) azijnzuur- tegen ethanolinjectie bij HCC kleiner dan 3 cm: lokaal recidief 8% tegen 37% per tumor; chemische ablatie is verouderd en geen thermale ablatie; de netwerkmeta-analyse (Health Technol Assess 2023) op de pagina plaatst RFA boven ethanolinjectie'),
 'pmid:9666577': ('9666577', None, 'afgewezen', 'geen kaart: antibioticaprofylaxe bij hoofd-halschirurgie met lapreconstructie (buiten IR)'),
 'pmid:10920945': ('10920945', 'haic-hcc', 'afgewezen', 'zwak bewijs: Chinese vergelijking (82) arteriële infusie via implanteerbaar systeem tegen bolusinfusie, toewijzing en randomisatie onduidelijk, verouderde techniek; de recente HAIC-RCTs op de pagina wegen zwaarder'),
 'pmid:9684138': ('9684138', None, 'afgewezen', 'geen kaart: adjuvante arteriële infusie na resectie van colorectale levermetastasen (10 tegen 28, niet gerandomiseerd)'),
 'pmid:9509846': ('9509846', 'hcc-tace', 'afgewezen', 'buiten IR: verpleegkundig stressprogramma rond TAE (40), geen IR-uitkomst'),
 'pmid:9730384': ('9730384', 'hcc-ablatie', 'afgewezen', 'dubbel: zelfde RCT (60 patienten, azijnzuur tegen ethanolinjectie) als Hepatology 1998 (10.1002/hep.510270112)'),
 '10.1016/s0002-9149(98)00356-7': ('9723632', None, 'afgewezen', 'geen kaart: cardiale katheterablatie, doorlichtingstijd (geen oncologie)'),
 'pmid:9496477': ('9496477', None, 'afgewezen', 'geen kaart: (sub)segmentectomie bij HCC (chirurgische serie, buiten IR)'),
 '10.1016/s0954-6111(98)90296-7': ('9692110', 'biopsie', 'afgewezen', 'verkeerde interventie: blinde gesloten pleurabiopsie tegen pleuroscopie (49), niet beeldgeleid'),
 'pmid:9445196': ('9445196', None, 'afgewezen', RJ + ' (chirurgie, radiojodium en uitwendige radiotherapie)'),
 '10.1097/00005537-199809000-00003': ('9738741', None, 'afgewezen', 'geen kaart: interstitiele Nd:YAG-laserablatie bij recidief hoofd-halscarcinoom (fase 2, 40 patienten)'),
 'pmid:9829579': ('9829579', None, 'afgewezen', RJ + ' (scintigrafie)'),
 'pmid:9512693': ('9512693', 'hcc-tace', 'afgewezen', 'zwak bewijs: SMANCS-TAE tegen SMANCS-TAI, alleen AFP- en tumorreductie, kleine aantallen; geen gangbaar middel'),
 '10.1016/s0167-8140(98)00012-7': ('9681898', None, 'afgewezen', RJ + ' (dosering radiojodium)'),
 '10.1002/(sici)1097-0142(19980101)82:1<78::aid-cncr9>3.0.co;2-g': ('9428482', 'hcc-tace', 'afgewezen', 'zwak bewijs: eenarmige serie (83) TAE plus ethanolinjectie bij groot HCC, geen vergelijkingsarm; verouderde combinatie'),
 '10.1007/bf03038496': ('9524622', None, 'afgewezen', 'geen kaart: interstitiele HDR-brachytherapie bij pancreascarcinoom (radiotherapie, 19 patienten)'),
 '10.1002/jmri.1880080602': ('9848727', None, 'afgewezen', 'geen kaart: MR-spectroscopie van de borst (diagnostiek, buiten IR)'),
 'pmid:10909652': ('10909652', 'crc-ablatie', 'afgewezen', 'zwak bewijs: intraoperatieve cryochirurgie met resectie bij 7 patienten, geen uitkomstmaten'),
 'pmid:9474148': ('9474148', None, 'afgewezen', 'geen kaart: endovesicale microgolfhyperthermie met chemotherapie bij blaastumoren (buiten IR)'),
 'pmid:9506357': ('9506357', None, 'afgewezen', 'geen kaart: hormonale therapie bij lokaal gevorderd prostaatcarcinoom (buiten IR)'),
 '10.1159/000011863': ('9663415', 'hcc-tace', 'afgewezen', 'zwak bewijs: eenarmige serie (30) transarteriële SMANCS-lipiodol, respons na 1 maand; geen gangbaar middel'),
 '10.1097/00005537-199807000-00003': ('9665240', None, 'afgewezen', 'geen kaart: laserbehandeling van larynxpapillomen (benigne, buiten IR)'),
 'pmid:9676216': ('9676216', None, 'afgewezen', 'geen kaart: percutane poortkatheter in de leverarterie (Arai-techniek) bij levermetastasen, 4 patienten'),
 '10.1007/bf01630621': ('9894317', 'hcc-tace', 'afgewezen', 'zwak bewijs: anatomische CT-studie van de arteriele waterscheiding na lipiodol-chemo-embolisatie (18), geen klinische uitkomst'),
 'pmid:9679575': ('9679575', 'hcc-ablatie', 'afgewezen', 'narratief overzicht van HCC-behandeling in Oost en West, geen eigen data (screening rct onjuist)'),
 'pmid:9484276': ('9484276', None, 'afgewezen', 'geen kaart: richtlijn behandeling van DCIS (buiten IR)'),
 '10.1007/s004230050148': ('9860231', None, 'afgewezen', 'geen kaart: halsklierdissectie bij schildkliercarcinoom (chirurgie, buiten IR)'),
 '10.1177/000348949810700908': ('9749548', 'ect', 'afgewezen', 'zwak bewijs: fase 1/2 elektroporatie met intralesionale bleomycine bij hoofd-halskanker (10 patienten); EURECA (Eur J Cancer 2016) op de pagina'),
 '10.1148/radiology.208.1.9646816': ('9646816', 'pve', 'afgewezen', 'zwak bewijs: arteriele coilembolisatie van de rechterleverkwab voor hypertrofie bij hilair cholangiocarcinoom (13 patienten), volumetrie zonder vergelijkingsarm; geen poortaderembolisatie'),
 'pmid:9484272': ('9484272', None, 'afgewezen', 'geen kaart: richtlijn palpabele mammaknobbel (buiten IR)'),
 'pmid:9847688': ('9847688', 'hcc-tace', 'afgewezen', 'geen getallen: Zwitsers interdisciplinair behandelconcept HCC zonder resultaten in het abstract'),
 '10.1016/s0959-8049(98)00208-1': ('10070301', None, 'afgewezen', 'geen kaart: contralateraal mammacarcinoom (overzicht, buiten IR)'),
 'pmid:9730385': ('9730385', None, 'afgewezen', 'geen kaart: systemische chemotherapie bij HCC (narratief overzicht, buiten IR)'),
 '10.1002/(sici)1097-0215(19980911)77:6<843::aid-ijc8>3.0.co;2-u': ('9714052', None, 'afgewezen', 'geen kaart: p53 en risicofactoren voor melanoom (epidemiologie, geen oncologische behandeling)'),
 # 1997
 '10.1023/a:1008285123736': ('9093719', 'hcc-tace', 'gezien_archief', 'systematische review 37 RCTs (2803) niet-chirurgische HCC-behandeling tot 1995: embolisatie tegen geen behandeling OR 2-jaarsoverleving 2,3; historisch; Llovet et al. (Lancet 2002) en de recente meta-analyses op de pagina laten dit beter zien'),
 '10.1023/a:1005895813401': ('9266100', None, 'afgewezen', 'geen kaart: tamoxifen tegen ovariele ablatie bij mammacarcinoom (hormonale therapie, buiten IR)'),
 '10.1002/(sici)1097-0142(19970101)79:1<190::aid-cncr32>3.0.co;2-y': ('8988747', None, 'wacht_op_index', WACHT + ' (dosis radiojodium; vermoedelijk zelfde titel als Cancer 1996, 10.1002/(sici)1097-0142(19960615)77:12<2574::aid-cncr22>3.0.co;2-o; buiten IR)'),
 '10.1023/a:1005833811584': ('9266099', None, 'afgewezen', 'geen kaart: meta-analyse tamoxifen tegen ovariele ablatie bij mammacarcinoom (hormonale therapie, buiten IR)'),
 '10.1200/jco.1997.15.7.2589': ('9215829', 'leverperfusie', 'gezien_archief', 'fase 2 (31) arteriele fotemustine via chirurgisch geplaatste katheter bij levermetastasen van uveamelanoom: respons 40%, mediane OS 14 mnd; eenarmig en oud; de meta-analyse van overleving (Melanoma Res 2019) en de fase 3-trial van leverperfusie op de pagina wegen zwaarder'),
 'pmid:9151922': ('9151922', 'hcc-tace', 'afgewezen', 'zwak bewijs: SMANCS-TAE (20) tegen lipiodol-TAE, verschillen niet significant'),
 '10.1089/thy.1997.7.343': ('9226201', None, 'afgewezen', RJ + ' (thyreoglobuline zonder restablatie)'),
 'pmid:9151916': ('9151916', 'hcc-tace', 'afgewezen', 'zwak bewijs: doxorubicine tegen epirubicine bij TAE plus ethanolinjectie (56), niet gerandomiseerd, geen getallen in het abstract'),
 '10.1016/s0161-6420(97)30024-4': ('9373109', None, 'afgewezen', 'geen kaart: microgolf-thermoradiotherapie van uveamelanoom in het oog (oogheelkunde, buiten IR)'),
 '10.1111/j.1600-0420.1997.tb00112.x': ('9197561', None, 'afgewezen', 'geen kaart: rutheniumplaque bij uveamelanoom (oogheelkunde, buiten IR)'),
 '10.1007/bf02055430': ('9221850', None, 'afgewezen', 'geen kaart: chemo-embolisatie bij colorectale levermetastasen (fase 2, 40 patienten, mediane OS 10 mnd)'),
 '10.3109/00365529709025106': ('9200294', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: ethanolinjectie (35) tegen historische onbehandelde controles; chemische ablatie verouderd'),
 '10.1179/joc.1997.9.5.347': ('9373790', 'haic-hcc', 'afgewezen', 'zwak bewijs: arteriele chemotherapie via reservoir (12) tegen eenmalig (8), eindpunt opnameduur en kosten'),
 '10.1055/s-2007-997406': ('9213405', None, 'afgewezen', 'geen kaart: vrije lap (onderarm) bij hoofd-halsreconstructie (buiten IR)'),
 '10.1007/pl00012284': ('9204746', None, 'afgewezen', RJ + ' (selectieve behandeling, chirurgie en radiojodium)'),
 '10.1001/archotol.1997.01900080062007': ('9260548', None, 'afgewezen', 'geen kaart: vrije lap (bovenarm) bij hoofd-halsreconstructie (buiten IR)'),
 '10.1530/eje.0.1360240': ('9100545', 'thyroid-ablatie', 'afgewezen', 'narratief overzicht ethanolinjectie bij overwegend benigne schildklier- en bijschildklierziekten, geen eigen data (screening rct onjuist)'),
 # 1996
 '10.3109/02656739609023685': (None, None, 'afgewezen', 'geen kaart: uitwendige hyperthermie bij radiotherapie van melanoommetastasen (ESHO-RCT, buiten IR)'),
 '10.1002/(sici)1097-0142(19960615)77:12<2574::aid-cncr22>3.0.co;2-o': ('8640708', None, 'afgewezen', RJ + ' (dosis voor restablatie, RCT)'),
 '10.1111/j.1349-7006.1996.tb03160.x': ('8609071', 'hcc-tace', 'opgenomen', 'RCT (97) preoperatieve TAE voor hepatectomie bij solitair HCC van 2 tot 5 cm: meer necrose (74,8% tegen 6,8%) maar weinig verschil in kankervrije overleving (39,1% tegen 31,1%); negatieve RCT naast de meta-analyse en fase 2-trial op de pagina'),
 'pmid:8772642': ('8772642', None, 'afgewezen', RJ + ' (thyreoglobuline, echografie en scintigrafie)'),
 '10.1038/bjc.1996.327': ('8679446', None, 'afgewezen', 'geen kaart: snijvlakken na chirurgie bij hoofd-halscarcinoom (buiten IR)'),
 '10.1016/s0022-5347(01)65471-5': ('8863559', None, 'afgewezen', 'geen kaart: prognose peniscarcinoom na amputatie en lymfadenectomie (chirurgie, buiten IR)'),
}


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sleutel(it):
    if it.get('doi'):
        return it['doi'].lower()
    if it.get('pmid'):
        return 'pmid:' + str(it['pmid'])
    return None


def main():
    assert len(BESLUITEN) == 60, len(BESLUITEN)
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        k = sleutel(it)
        if k in BESLUITEN and 1996 <= int(it['jaar']) <= 1998:
            titels.setdefault(k, it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json (1996-1998): {ontbreekt}')

    # content.json
    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []
    bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
    bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], None, sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], None, sc])
            wijz.append('pub ' + p['doi'])
        c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
        c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for t in ('nl', 'en'):
            c[t]['vgl_pop'].setdefault(norm(url), p['groep'])
        d['afkortingen'].setdefault(p['tijdschrift'], p['afk'])

    for gid, paar, veld, taal, oud, nieuw in VERVANG:
        groep = next(g for g in c[taal]['res_groepen'] if g['id'] == gid)
        vs = groep['vgl_sam'][paar]
        cur = vs.get(veld)
        if cur and nieuw in cur:
            continue
        if not cur or oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN (verse inhoud lezen): {gid}/{paar}/{veld}/{taal}: {oud[:60]}')
        vs[veld] = cur.replace(oud, nieuw, 1)
        wijz.append(f'res_groepen/{gid}/vgl_sam/{paar}/{veld}/{taal}')

    if wijz:
        d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = over = 0
    for k, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        doi = None if k.startswith('pmid:') else k
        if (doi and doi in al_doi) or (pmid and pmid in al_pmid):
            over += 1
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': titels[k].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    schrijf(pc, 'pipeline/populatie-correcties.json')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    schrijf(vc, 'pipeline/vergelijkingen-correcties.json')

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), dict(Counter(b[2] for b in BESLUITEN.values())), 'nieuw in gezien:', nieuw, 'al gezien:', over)


if __name__ == '__main__':
    main()
