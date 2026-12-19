#!/usr/bin/env python3
# Archiefronde 2026-12-19 22:01, werker 6: 60 grensgevallen uit data/archief/grens.json,
# groep "sterke opzet maar geen kaart op regels", jaar 2013 (de eerste 60 open items in bestandsvolgorde),
# na aftrek van pipeline/gezien.json.
# Herhaalbaar: items die al in gezien.json staan (doi of pmid) worden overgeslagen; publicaties die al op de
# kaart staan worden niet opnieuw toegevoegd; kaartteksten worden alleen gewijzigd als de oude tekst nog
# letterlijk zo staat. Alle getallen komen letterlijk uit het abstract in data/archief/grens.json.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart='net-embolisatie', lijst='latest',
         titel='Outcome after resection and radiofrequency ablation of liver metastases from small intestinal neuroendocrine tumours',
         venue_nl='British Journal of Surgery · 2013', venue_en='British Journal of Surgery · 2013',
         url='https://doi.org/10.1002/bjs.9262', sk=201301,
         score={'d': 'retro', 'n': 144, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> vergelijkend cohort bij levermetastasen van dunne-darm-NET: 103 patiënten met leverresectie en/of RFA tegenover 273 controles met niet-chirurgische behandeling; na propensity score matching (onder meer comorbiditeit, leeftijd, symptomen, carcinoïde hartziekte, uitgebreidheid van de metastasen en proliferatie-index) twee groepen van 72. <b>Resultaten:</b> geen verschil in totale overleving (beide 74% na 5 jaar; p=0,869) of ziektespecifieke overleving (74% tegen 78%; p=1,000). Wel lagere 5-HIAA-waarden in de urine (mediaan 77 tegen 120 µmol per 24 uur; p=0,005) en minder progressie in de lever na 5 jaar (2 van 18 tegen 8 van 18; p<0,001). <b>Kanttekening:</b> niet gerandomiseerd; resectie en RFA zijn samengenomen en het abstract zegt niet welke behandelingen de controlegroep kreeg. De auteurs concluderen dat de data resectie of RFA om de overleving te verlengen niet steunen.',
         en='<b>Design:</b> comparative cohort in liver metastases from small intestinal NET: 103 patients with liver resection and/or RFA versus 273 controls with non-surgical treatment; after propensity score matching (including comorbidity, age, symptoms, carcinoid heart disease, extent of metastases and proliferation index) two groups of 72. <b>Results:</b> no difference in overall survival (both 74% at 5 years; p=0.869) or disease-specific survival (74% versus 78%; p=1.000). Urinary 5-HIAA was lower (median 77 versus 120 µmol per 24 h; p=0.005) and intrahepatic progression after 5 years less frequent (2 of 18 versus 8 of 18; p<0.001). <b>Caveat:</b> not randomised; resection and RFA are pooled and the abstract does not state which treatments the control group received. The authors conclude that the data do not support resection or RFA to prolong survival.',
         pop={'geen': True, 'bewijs': ['Some 103 patients who had RFA and/or liver resection were compared with 273 controls.'], 'door': DOOR}),
    dict(kaart='neurolyse', lijst='latest',
         titel='Percutaneous cervical cordotomy for the management of pain from cancer: a prospective review of 45 cases',
         venue_nl='Journal of Palliative Medicine · 2013', venue_en='Journal of Palliative Medicine · 2013',
         url='https://doi.org/10.1089/jpm.2013.0027', sk=201301,
         score={'d': 'prosp', 'n': 45, 'mc': 0, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve serie van 45 patiënten met ernstige, refractaire eenzijdige kankerpijn, behandeld met percutane cervicale cordotomie in één tertiair verwijscentrum over drie jaar; pijnscore (NRS), morfine-equivalent en globale indruk van verandering voor en 2 en 28 dagen na de ingreep. <b>Resultaten:</b> de pijnscores daalden significant op dag 2 en dag 28; bij tweeëndertig van de 45 patiënten was de gemiddelde NRS op dag 2 nul. Geen ernstige complicaties zoals ademhalingsfalen. Overleving na de ingreep 7 dagen tot 33 maanden. <b>Kanttekening:</b> eenarmige serie uit één centrum met korte follow-up (28 dagen); het abstract geeft geen pijnscores in cijfers en geen gegevens over opiaatgebruik.',
         en='<b>Design:</b> prospective series of 45 patients with severe, refractory unilateral cancer pain treated with percutaneous cervical cordotomy at one tertiary referral centre over three years; pain score (NRS), oral morphine equivalent and global impression of change before and 2 and 28 days after the procedure. <b>Results:</b> pain scores fell significantly at day 2 and day 28; thirty-two of the 45 patients had an average NRS of zero on day 2. No serious adverse events such as respiratory failure. Survival after the procedure 7 days to 33 months. <b>Caveat:</b> single-arm, single-centre series with short follow-up (28 days); the abstract gives no numerical pain scores and no data on opioid use.',
         pop={'geen': True, 'bewijs': ['The study was a prospective review of 45 cases undergoing PCC at a tertiary referral center over a three-year period.'], 'door': DOOR}),
]

AFKORTINGEN = {'Journal of Palliative Medicine': 'J Palliat Med'}

_NET_NL = ['Chirurgie / thermische ablatie', 'Bij beperkte, resectabele of ablatabele leverziekte; potentieel curatief of debulkend, ook in combinatie met embolisatie.']
_NET_EN = ['Surgery / thermal ablation', 'For limited, resectable or ablatable liver disease; potentially curative or debulking, also combined with embolization.']
_COR_NL = ['Cordotomie', 'Bij anderszins slecht controleerbare kankerpijn; door ESMO genoemd met niveau V, graad C.']
_COR_EN = ['Cordotomy', 'For otherwise poorly controlled cancer pain; named by ESMO at level V, grade C.']
TEKST = [
    ('net-embolisatie', 'alts', 2,
     _NET_NL,
     [_NET_NL[0], _NET_NL[1] + ' Bij levermetastasen van dunne-darm-NET gaven resectie en/of RFA in een propensity-gematchte vergelijking (72 tegen 72 patiënten) geen betere overleving dan niet-chirurgische behandeling (74% na 5 jaar in beide groepen), wel minder progressie in de lever (2 van 18 tegen 8 van 18) (Br J Surg 2013).'],
     _NET_EN,
     [_NET_EN[0], _NET_EN[1] + ' In liver metastases from small intestinal NET, resection and/or RFA did not improve survival over non-surgical treatment in a propensity-matched comparison (72 versus 72 patients; 74% at 5 years in both groups), but intrahepatic progression was less frequent (2 of 18 versus 8 of 18) (Br J Surg 2013).']),
    ('neurolyse', 'alts', 4,
     _COR_NL,
     [_COR_NL[0], _COR_NL[1] + ' Percutane cervicale cordotomie gaf bij eenzijdige refractaire kankerpijn in een prospectieve serie van 45 patiënten een significante pijndaling op dag 2 en dag 28, zonder ernstige complicaties (J Palliat Med 2013).'],
     _COR_EN,
     [_COR_EN[0], _COR_EN[1] + ' Percutaneous cervical cordotomy for unilateral refractory cancer pain gave a significant pain reduction at day 2 and day 28 in a prospective series of 45 patients, without serious adverse events (J Palliat Med 2013).']),
]

RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'
SK = 'buiten IR: chirurgie of beleid bij schildkliercarcinoom'
WACHT = 'geen abstract in grens.json of screening; opnieuw beoordelen zodra het abstract er is'
# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 '10.1007/s10620-012-2394-y': ('23007732', None, 'afgewezen', 'buiten IR: RF-geassisteerde levertransectie tijdens resectie van HCC (chirurgische techniek, RCT 75 patienten)'),
 'pmid:24126547': ('24126547', None, 'afgewezen', SK + ' (recidief bij microcarcinoom na chirurgie)'),
 '10.1007/s00540-012-1525-0': ('23192698', None, 'afgewezen', 'geen oncologie: facetgewrichtspijn (alcohol tegen herhaalde RF-neurotomie)'),
 '10.1159/000354803': ('24847453', None, 'afgewezen', RJ + ' (rhTSH en kwaliteit van leven)'),
 '10.1111/cen.12034': ('22957654', None, 'afgewezen', RJ + ' (radiojodium na thyreoidectomie bij microcarcinoom)'),
 '10.7314/apjcp.2013.14.12.7395': ('24460309', None, 'afgewezen', 'geen kaart: microwave-hyperthermie (extern) met chemoradiotherapie bij nasofarynxcarcinoom'),
 '10.1097/mnm.0b013e328362b1f2': ('23708871', None, 'afgewezen', RJ + ' (vitamine E en speekselklieren)'),
 '10.1089/thy.2012.0608': ('23402640', None, 'afgewezen', SK + ' (profylactische centrale halsklierdissectie)'),
 '10.1055/s-0033-1347264': ('23757117', None, 'afgewezen', RJ + ' (follow-up met thyreoglobuline na ablatie)'),
 '10.2478/raon-2013-0002': ('23450195', 'ect', 'uitgesteld', 'relevant voor ect, niet verwerkt omdat een andere werker nu op die pagina zit: meta-analyse 9 studies, 1466 tumoren, complete respons 33,3% bij tumoren vanaf 3 cm tegen 59,5% bij kleinere; past bij grenzen (lim/crit) van de pagina, naast de meta-analyse Eur J Surg Oncol 2013 die er al staat'),
 '10.1210/jc.2012-2991': ('23150695', 'thyroid-ablatie', 'gezien_archief', 'pilotstudie lasertherapie van halskliermetastasen bij 5 patienten (8 klieren), volumereductie 87,7% na 12 maanden; zwak (n=5); de meta-analyse RFA en ethanol bij lokaal recidief (Thyroid 2016) en de vergelijking met halsklierdissectie (Int J Hyperthermia 2026) laten dit beter zien'),
 '10.1016/j.eururo.2012.06.004': ('22743165', None, 'afgewezen', 'buiten IR: urologische MRI-gerichte prostaatbiopsie (systematische review)'),
 '10.1016/j.jvir.2013.01.489': ('23622035', None, 'afgewezen', 'geen oncologie: vena-cavafilter (RETRIEVE)'),
 '10.1186/1741-7015-11-191': ('23987922', None, 'afgewezen', 'buiten IR: overzicht van richtlijnen voor schildkliernodi en -carcinoom (diagnostiek en chirurgie)'),
 '10.1089/thy.2012.0106': ('23153322', None, 'afgewezen', RJ + ' (speekselklierfunctie)'),
 '10.1002/14651858.cd001318.pub3': ('24302546', None, 'afgewezen', 'buiten IR: chirurgische en ablatieve behandeling van CIN (gynaecologisch, premaligne)'),
 '10.1309/ajcpwsddhllw40wi': ('24124141', 'biopsie', 'afgewezen', 'buiten IR: overwegend palpatiegeleide cytologische punctie bij melanoom (meta-analyse 10 studies, 5518 gevallen); geen beeldgeleide histologische biopsie'),
 '10.1016/j.juro.2013.02.073': ('23485503', None, 'afgewezen', 'buiten IR: pathologie van periprostatische klieren na prostatectomie'),
 '10.1002/bjs.9262': ('24037573', 'net-embolisatie', 'opgenomen', 'propensity-gematchte vergelijking (72 tegen 72) leverresectie en/of RFA tegenover niet-chirurgische behandeling bij levermetastasen van dunne-darm-NET: geen overlevingswinst (beide 74% na 5 jaar), wel minder leverprogressie; ongunstig voor lokale behandeling, belangrijk als context bij het alternatief chirurgie/ablatie'),
 '10.1111/j.1468-3083.2012.04601.x': ('22691056', 'leverperfusie', 'wacht_op_index', WACHT + ' (HACE met cisplatine bij 3 patienten met levermetastasen van melanoom; vrijwel zeker te klein)'),
 '10.1016/j.ijrobp.2013.09.012': ('24267968', None, 'afgewezen', RT + ' (fase I IMRT bij pancreascarcinoom)'),
 '10.1016/j.nano.2013.03.011': ('23570873', None, 'afgewezen', 'buiten IR: laboratoriumtechniek (biomarkers in circulerende tumorcellen), geen klinische uitkomst'),
 '10.1007/s12020-013-9877-2': ('23334946', None, 'afgewezen', SK + ' (thyreoidectomie zonder centrale halsklierdissectie)'),
 '10.1089/humc.2012.240': ('23980876', None, 'afgewezen', 'geen kaart: gentransfer met elektroporatie (AMEP) bij melanoom, fase I bij 5 patienten'),
 '10.1016/j.clon.2012.12.005': ('23352916', None, 'afgewezen', RT + ' (SBRT bij longmetastasen, 32 patienten, geen vergelijking met ablatie)'),
 '10.1967/s002449910081': ('23687641', None, 'afgewezen', RJ + ' (ontslagmoment na I-131)'),
 '10.1016/j.jclinane.2013.03.010': ('23965203', 'crc-ire', 'wacht_op_index', WACHT + ' (anesthesie bij IRE van levertumoren)'),
 '10.1186/1471-2482-13-s2-s3': ('24267409', None, 'afgewezen', SK + ' (kliermetastasen en lokaal recidief)'),
 '10.1016/j.jvir.2012.09.010': ('23194749', None, 'afgewezen', 'geen kaart: chemo-embolisatie (cisplatinepoeder met DSM) bij colorectale levermetastasen na FOLFOX (fase I/II, 24 patienten)'),
 '10.1111/bju.12124': ('23714647', None, 'afgewezen', 'buiten IR: urologische TRUS-gerichte prostaatbiopsie voor planning van focale cryotherapie'),
 '10.1016/j.jvir.2013.05.044': ('23891047', 'biopsie', 'gezien_archief', 'prospectieve vergelijking elektromagnetische naaldnavigatie tegen vrije hand bij echogeleide leverbiopsie (60 biopten): kortere naaldplaatsing (45,8 tegen 143,2 s), diagnostisch succes 96,6% tegen 100%; de RCT naar elektromagnetische navigatie (PLOS ONE 2017) staat al op de pagina; niet toegevoegd omdat een andere werker nu op biopsie zit'),
 '10.1210/jc.2012-4137': ('23626005', None, 'afgewezen', RJ + ' (lage activiteit I-131 na rhTSH of onttrekking)'),
 'pmid:23739731': ('23739731', 'cca-biliair', 'afgewezen', 'geen oncologie: galblaasdrainage (endoscopisch tegen percutaan) bij acute cholecystitis, Japans abstract zonder getallen'),
 '10.1016/j.jvir.2013.07.005': ('24070507', 'ire-pancreas', 'afgewezen', 'zwak bewijs: microwave-ablatie van pancreaskopcarcinoom bij 10 patienten (5 percutaan, 5 laparotomisch), geen respons- of overlevingscijfers'),
 '10.1016/j.clbc.2013.08.005': ('24099648', None, 'afgewezen', RT + ' (borstboost, niet-invasieve brachytherapie)'),
 '10.2967/jnumed.113.119768': ('24136931', 'crc-tare', 'afgewezen', 'geen klinische uitkomst: dosimetrie op SPECT en MRI na holmium-166-radio-embolisatie (fase 1, 15 patienten); de klinische HEPAR-uitkomsten staan op de TARE-paginas'),
 '10.1002/cncr.27951': ('23423841', None, 'afgewezen', RT + ' (preoperatieve IMRT bij wekedelensarcoom)'),
 '10.1259/bjr.20130515': ('24167182', None, 'afgewezen', RT + ' (VMAT bij mammacarcinoom, planstudie)'),
 '10.1245/s10434-012-2711-x': ('23104708', None, 'afgewezen', SK + ' (prognose bij afstandsmetastasen)'),
 '10.1002/cncr.28203': ('23794086', None, 'afgewezen', 'buiten IR: fluorescentiegeleide resectie van colorectale levermetastasen'),
 '10.1089/jpm.2013.0027': ('23819730', 'neurolyse', 'opgenomen', 'prospectieve serie percutane cervicale cordotomie bij eenzijdige refractaire kankerpijn (45 patienten): significante pijndaling op dag 2 en 28, geen ernstige complicaties; cordotomie stond als alternatief zonder eigen bron op de pagina'),
 '10.1007/s10103-012-1121-4': ('22588685', None, 'afgewezen', 'buiten IR: transorale laserchirurgie bij glottiscarcinoom'),
 '10.1097/mnm.0b013e328362ad63': ('23708870', None, 'afgewezen', RJ + ' (stunning na diagnostische scan)'),
 '10.25011/cim.v36i5.20127': ('24088332', None, 'afgewezen', RJ + ' (fetuine-A na rhTSH)'),
 '10.1016/j.ygyno.2013.01.007': ('23333929', None, 'afgewezen', 'geen kaart: neoadjuvante intra-arteriele chemotherapie met embolisatie bij cervixadenocarcinoom (fase II, 22 patienten)'),
 '10.5114/jcb.2013.34338': ('23634150', None, 'afgewezen', RT + ' (brachytherapie bij cervixcarcinoom)'),
 '10.1016/s0140-6736(12)62205-3': ('23668555', None, 'afgewezen', SK + ' (overzicht laagrisico-papillair carcinoom)'),
 '10.5152/dir.2013.13201': (None, None, 'afgewezen', 'buiten IR: MRI-responsevaluatie bij neoadjuvante chemotherapie voor mammacarcinoom'),
 '10.1016/j.amjoto.2012.12.009': ('23357591', None, 'afgewezen', SK + ' (insulair carcinoom, pathologie)'),
 '10.1016/j.avsg.2013.02.014': ('23988547', None, 'afgewezen', 'geen oncologie: vena-cavafilter, trombose op de punctieplaats'),
 '10.1371/journal.pone.0056290': ('23505414', None, 'afgewezen', RT + ' (tomotherapie en aspiratierisico)'),
 '10.2147/ott.s44882': ('23836989', None, 'afgewezen', 'geen kaart: intra-arteriele chemo-infusie bij lokaal gevorderd mammacarcinoom (retrospectief, 28 patienten)'),
 '10.4253/wjge.v5.i4.141': ('23596535', None, 'afgewezen', 'buiten IR: endoscopische (EUS-geleide) tumorbehandelingen, narratief overzicht'),
 '10.3892/mco.2013.171': ('24649287', None, 'afgewezen', 'geen kaart: CT-geleide implantatie van jodium-125-zaadjes bij inoperabel NSCLC (24 patienten)'),
 '10.1007/s00464-013-2888-5': ('23475017', 'biopsie', 'gezien_archief', 'prospectieve serie echogeleide naaldbiopsie van de darmwand (63 patienten, diagnostisch bij 95,2%, geen complicaties); de grote series en meta-analyses van beeldgeleide biopsie op de pagina laten opbrengst en veiligheid beter zien; niet toegevoegd omdat een andere werker nu op biopsie zit'),
 '10.1093/jrr/rrs103': ('23179377', None, 'afgewezen', RT + ' (HDR-brachytherapie bij mondholtecarcinoom)'),
 '10.1016/j.eururo.2012.09.033': ('23021971', None, 'afgewezen', 'buiten IR: urologische systematische prostaatbiopsie (overzicht)'),
 '10.1097/rli.0b013e31829810f7': ('23748229', 'crc-tare', 'afgewezen', 'geen klinische uitkomst: CT-perfusie als voorspeller van respons op radio-embolisatie (38 patienten, 11 zonder follow-upbeeld); beeldvormingsbiomarker'),
 '10.1016/j.currproblcancer.2013.03.003': ('23719332', 'sarcoom-lokaal', 'afgewezen', 'narratief overzicht van multimodale behandeling bij gemetastaseerd sarcoom, vooral chemotherapie en metastasectomie, zonder eigen getallen'),
 '10.1210/jc.2013-2267': ('24037891', None, 'afgewezen', RJ + ' (gestimuleerd thyreoglobuline)'),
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
        schrijf(d, 'content.json')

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
    schrijf(g, 'pipeline/gezien.json')

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    schrijf(pc, 'pipeline/populatie-correcties.json')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
