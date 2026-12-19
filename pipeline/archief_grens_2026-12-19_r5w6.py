#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6 (run 5): 60 grensgevallen uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst (de eerste 60 open items van 2017),
# na aftrek van pipeline/gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is; items die al in gezien.json staan (doi of pmid)
# worden overgeslagen. Kaartteksten worden alleen gewijzigd als de oude tekst nog letterlijk zo staat.
# Alle getallen komen letterlijk uit het abstract in data/archief/grens.json.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart='biopsie', lijst='latest',
         titel='Computer assisted electromagnetic navigation improves accuracy in computed tomography guided interventions: A prospective randomized clinical trial',
         venue_nl='PLOS ONE · 2017', venue_en='PLOS ONE · 2017',
         url='https://doi.org/10.1371/journal.pone.0173751', sk=201701,
         score={'d': 'rct', 'n': 120, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve gerandomiseerde trial bij 120 patiënten met een percutane CT-geleide ingreep (drainage, biopsie, tumorablatie, infiltratie of sympathicolyse), uitgevoerd door 19 radiologen: conventioneel CT-geleid (60) tegen geassisteerd met een prototype van een elektromagnetisch navigatiesysteem dat de naaldbaan in realtime op de CT-beelden toont (60). Primair eindpunt: de afstand tussen de geplande en de bereikte naaldbaan bij de eerste plaatsing. <b>Resultaten:</b> mediane afwijking 4,1 mm (IQR 2,7 tot 9,1) met navigatie tegen 8,9 mm (IQR 4,9 tot 15,1) zonder (p<0,001), en minder controle-CT\'s tot het doel was bereikt, mediaan 2 tegen 3 (p=0,01). <b>Kanttekening:</b> technisch surrogaateindpunt bij gemengde ingrepen, niet alleen biopsieën; het abstract noemt geen diagnostische opbrengst, complicaties, stralingsdosis of proceduretijd.',
         en='<b>Design:</b> prospective randomised trial in 120 patients undergoing a percutaneous CT-guided procedure (drainage, biopsy, tumour ablation, infiltration or sympathicolysis), performed by 19 radiologists: conventional CT guidance (60) versus assistance from a prototype electromagnetic navigation system that displays the needle path in real time on the CT images (60). Primary endpoint: distance between the planned and the achieved needle trajectory at initial placement. <b>Results:</b> median error 4.1 mm (IQR 2.7 to 9.1) with navigation versus 8.9 mm (IQR 4.9 to 15.1) without (p<0.001), and fewer control CT acquisitions to reach the target, median 2 versus 3 (p=0.01). <b>Caveat:</b> a technical surrogate endpoint in mixed procedures, not only biopsies; the abstract reports no diagnostic yield, complications, radiation dose or procedure time.',
         pop={'geen': True, 'bewijs': ['120 patients requiring a percutaneous CT intervention (drainage, biopsy, tumor ablation, infiltration, sympathicolysis) were included in this prospective randomized trial.'], 'door': DOOR}),
    dict(kaart='adrenal-ablatie', lijst='latest',
         titel='Radioablation of adrenal gland malignomas with interstitial high-dose-rate brachytherapy : Efficacy and outcome',
         venue_nl='Strahlentherapie und Onkologie · 2017', venue_en='Strahlentherapie und Onkologie · 2017',
         url='https://doi.org/10.1007/s00066-017-1120-2', sk=201701,
         score={'d': 'serie', 'n': 37, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> serie van 37 patiënten (2007 tot 2014) met bijniermetastasen van verschillende primaire tumoren, behandeld met CT-geleide interstitiële hoge-dosis-brachytherapie (HDR-brachytherapie, mediane biologisch equivalente dosis 37,4 Gy); primair eindpunt lokale tumorcontrole. <b>Resultaten:</b> lokale controle 88% na 12 maanden en 74% na 24 maanden; één complicatie van graad 3 (CTCAE). Mediane totale overleving na de behandeling 11,4 maanden en tijd tot progressie 3,5 maanden. Synchrone ziekte, tumordiameter en het totale aantal laesies hingen samen met overleving of tijd tot onbehandelbare progressie. <b>Kanttekening:</b> kleine niet-vergelijkende serie zonder tumorgrootte in het abstract; een percutane bestralingsoptie naast thermale ablatie en SBRT, maar daarmee niet vergeleken.',
         en='<b>Design:</b> series of 37 patients (2007 to 2014) with adrenal metastases from various primary tumours, treated with CT-guided interstitial high-dose-rate brachytherapy (HDR brachytherapy, median biologically equivalent dose 37.4 Gy); primary endpoint local tumour control. <b>Results:</b> local control 88% at 12 months and 74% at 24 months; one grade 3 adverse event (CTCAE). Median overall survival after treatment 11.4 months and time to progression 3.5 months. Synchronous disease, tumour diameter and the total number of lesions were associated with survival or time to untreatable progression. <b>Caveat:</b> small non-comparative series without tumour size in the abstract; a percutaneous radiation option alongside thermal ablation and SBRT, but not compared with them.',
         pop={'geen': True, 'bewijs': ['37 patients (7 female, 30 male; mean age 66.8 years, range 41.5-82.5 years) with AGM from different primary tumors were treated with CT-guided HDR interstitial brachytherapy (iBT).'], 'door': DOOR}),
]

AFKORTINGEN = {}

# Tekstwijzigingen in alts (lijst van [kop, tekst]): (kaart, veld, index, oud_nl, nieuw_nl, oud_en, nieuw_en)
_AD_NL = ['Stereotactische radiotherapie (SBRT)', 'Niet-invasief alternatief bij een geïsoleerde bijniermetastase, vooral bij een ongunstige ligging voor ablatie.']
_AD_EN = ['Stereotactic radiotherapy (SBRT)', 'Non-invasive alternative for an isolated adrenal metastasis, especially for an unfavourable location for ablation.']
TEKST = [
    ('adrenal-ablatie', 'alts', 1,
     _AD_NL,
     [_AD_NL[0], _AD_NL[1] + ' Een percutane bestralingsoptie is CT-geleide interstitiële HDR-brachytherapie (lokale controle 74% na 2 jaar in een serie van 37 patiënten, Strahlenther Onkol 2017).'],
     _AD_EN,
     [_AD_EN[0], _AD_EN[1] + ' A percutaneous radiation option is CT-guided interstitial HDR brachytherapy (local control 74% at 2 years in a series of 37 patients, Strahlenther Onkol 2017).']),
]

RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'
SK = 'buiten IR: chirurgie of beleid bij schildkliercarcinoom'
HT = 'geen kaart: hyperthermie (regionaal of intraoperatief) met chemo- of radiotherapie'
DEBIRI = 'geen kaart: TACE met irinotecan-microsferen (DEBIRI) bij colorectale levermetastasen'
PROSBX = 'buiten IR: urologische prostaatbiopsie'
# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 '10.1089/thy.2015.0658': ('28401794', None, 'afgewezen', RJ + ' (lage tegen hoge dosis I-131)'),
 '10.1016/j.suronc.2017.05.003': ('28807246', None, 'afgewezen', DEBIRI + ' (systematische review, 13 studies, 850 patienten; op crc-ablatie alleen als alternatief genoemd)'),
 'pmid:32188217': ('32188217', 'hcc-tace', 'afgewezen', 'zwak bewijs: meta-analyse van 49 overwegend methodologisch zwakke Chinese studies naar Aidi-injectie (kruidenpreparaat) bij TACE; surrogaat-eindpunten'),
 '10.1080/02656736.2017.1401126': (None, None, 'afgewezen', HT + ' bij pancreascarcinoom (systematische review, 14 studies van laag niveau)'),
 '10.18632/oncotarget.14030': ('28009979', 'crc-ire', 'gezien_archief', 'meta-analyse IRE bij levermaligniteiten (9 studies, 300 patienten) met alleen tumordiameter en leverlabwaarden als eindpunt; de systematische review IRE bij colorectale levermetastasen (Cancers 2023) en COLDFIRE-2 laten de klinische uitkomsten beter zien'),
 '10.2174/1389450118666170622091014': ('28641523', 'ect', 'afgewezen', 'preklinisch: systematische review van overwegend cel- en diermodellen naar radiosensibilisatie door elektrochemotherapie, geen klinische uitkomsten'),
 '10.1016/j.jvir.2017.08.001': ('28947365', None, 'afgewezen', 'geen kaart: preoperatieve chemo-embolisatie van niercelcarcinoom (gerandomiseerd, 12 patienten, necrose als eindpunt)'),
 '10.1089/thy.2017.0299': ('29020892', None, 'afgewezen', SK + ' (Italiaans observatorium, richtlijnnaleving)'),
 '10.1371/journal.pone.0173751': ('28296957', 'biopsie', 'opgenomen', 'RCT (120 patienten) elektromagnetische navigatie tegen conventionele CT-geleiding bij percutane ingrepen: kleinere naaldafwijking (4,1 tegen 8,9 mm) en minder controle-CT\'s; surrogaateindpunt, gemengde ingrepen; navigatie stond nog niet op de pagina'),
 '10.1016/j.ijsu.2016.09.083': ('27677707', None, 'afgewezen', SK + ' (totale thyreoidectomie tegen lobectomie)'),
 '10.1186/s12885-017-3320-7': ('28490356', 'haic-hcc', 'afgewezen', 'zwak bewijs: gerandomiseerde fase 2 met 19 patienten (miriplatine met of zonder cisplatinepoeder, alleen in Japan gebruikt), geen verschil in overleving; grote HAIC-RCT\'s staan al op de pagina'),
 '10.1016/j.radonc.2017.04.004': ('28434798', None, 'afgewezen', RT + ' (hypoxie-PET bij hoofd-halscarcinoom)'),
 '10.1080/02656736.2017.1401742': (None, None, 'afgewezen', 'buiten IR: adjuvante intraperitoneale chemotherapie bij colorectaal carcinoom (chirurgisch)'),
 '10.1530/erc-17-0107': ('28663228', None, 'afgewezen', 'buiten IR: androgeenbronnen bij prostaatcarcinoom (endocrinologie)'),
 '10.1097/md.0000000000007589': ('28723799', 'hcc-tace', 'afgewezen', 'zwak bewijs: kleine Chinese RCT (62 patienten) naar Huaier-granulaat (kruidenpreparaat) bij TACE met inconsistente rapportage (follow-up 12 tot 24 maanden met gemiddeld 28,7)'),
 '10.18632/oncotarget.13897': ('27974691', None, 'afgewezen', 'geen kaart: laserablatie van retroperitoneale kliermetastasen (4 patienten plus literatuuroverzicht)'),
 '10.1111/iju.13306': ('28222486', None, 'afgewezen', PROSBX + ' (MRI-TRUS-fusie, transperineaal)'),
 '10.1007/s00120-017-0396-2': ('28451746', 'rcc-ablatie', 'gezien_archief', 'Duits narratief overzicht niercelcarcinoom bij ouderen zonder eigen getallen; meta-analyses van ablatie bij gelokaliseerd niercelcarcinoom staan al op de pagina (Lancet Oncol 2025)'),
 '10.1007/s00423-016-1528-7': ('27774578', None, 'afgewezen', SK + ' (robot- tegen endoscopische thyreoidectomie)'),
 '10.1111/cen.13158': ('27434740', None, 'afgewezen', RJ + ' (scintigrafie na ablatie)'),
 '10.1016/j.jvir.2016.12.989': (None, None, 'afgewezen', 'geen getallen: congresabstract zonder abstracttekst (DEBIRI-M1 bij colorectale levermetastasen); ' + DEBIRI),
 '10.1007/s00270-017-1651-z': ('28508253', 'leverperfusie', 'gezien_archief', 'prospectieve multicentrische eenarmige studie DEBDOX bij levermetastasen van melanoom (20 patienten): respons 55%, mediane hepatische PFS 3 maanden en OS 5 maanden; klein, kort gevolgd; de RCT\'s naar leverperfusie en de vergelijkingen met radio-embolisatie laten het bewijs voor leverdirecte behandeling beter zien'),
 '10.1007/s00464-016-5146-9': ('27572060', None, 'afgewezen', SK + ' (robotische halsklierdissectie)'),
 '10.1007/s10549-017-4228-2': ('28401364', 'bc-lever', 'gezien_archief', 'systematische review lokale behandeling (vooral metastasectomie) bij gemetastaseerd mammacarcinoom, 41 observationele studies, geen meta-analyse en geen selectiecriteria gevonden; de meta-analyses van leverchirurgie, RFA en intra-arteriele therapie (Front Oncol 2021, CVIR 2021) staan al op de pagina'),
 '10.1097/sla.0000000000002127': ('28045715', None, 'afgewezen', 'buiten IR: fluorescentiegeleide chirurgie'),
 '10.1111/bju.13811': ('28188682', 'rcc-ablatie', 'gezien_archief', 'prospectieve SABR-studie bij inoperabel niercelcarcinoom (37 patienten, 2 jaar 100% vrij van lokale progressie, eGFR van 55 naar 44); FASTRACK II en de gepoolde 5-jaarsanalyse (Lancet Oncol 2026) staan al als vergelijkingscontext op de pagina'),
 '10.1097/cmr.0000000000000343': ('28230715', 'leverperfusie', 'afgewezen', 'zwak bewijs: retrospectieve serie (37 patienten) transarteriele chemotherapie en immunotherapie in sequentie bij uveamelanoom, zonder vergelijking'),
 '10.1038/modpathol.2017.82': ('28752846', 'biopsie', 'gezien_archief', 'weefselafname voor biomarkeronderzoek bij triple-negatief mammacarcinoom (60 patienten); geschiktheid van onderzoeksbiopten staat al beter op de pagina (npj Precision Oncology 2021, MOSCATO-01)'),
 '10.1259/bjr.20170143': ('28749172', None, 'afgewezen', RT + ' (3D-conformeel tegen VMAT bij vroeg NSCLC)'),
 '10.1097/bsd.0000000000000400': ('27352374', None, 'afgewezen', 'buiten IR: minimaal invasieve tegen open wervelchirurgie bij metastasen'),
 '10.1186/s12890-017-0403-9': ('28399830', None, 'afgewezen', 'geen kaart: elektromagnetische navigatiebronchoscopie (endoscopisch, NAVIGATE, 1000 patienten, interimanalyse na 1 maand)'),
 '10.1007/s00066-016-1074-9': ('27872946', None, 'afgewezen', RT + ' (partiele borstbestraling)'),
 '10.1159/000456078': ('28190012', None, 'afgewezen', PROSBX + ' (fusiebiopsie tegen transrectale biopsie)'),
 '10.1007/s00066-017-1120-2': ('28341865', 'adrenal-ablatie', 'opgenomen', 'CT-geleide interstitiele HDR-brachytherapie van bijniermetastasen (37 patienten): lokale controle 88% na 12 en 74% na 24 maanden, een graad 3-complicatie; percutane bestralingsoptie die nog niet op de pagina stond'),
 '10.1245/s10434-017-5910-7': ('28600731', None, 'afgewezen', RJ + ' (restablatie bij microcarcinoom)'),
 '10.1186/s13104-017-2738-y': ('28810925', None, 'afgewezen', 'geen kaart: geisoleerde bekkenperfusie met melfalan bij melanoom (farmacokinetiek, 10 patienten)'),
 '10.3748/wjg.v23.i26.4767': ('28765698', None, 'afgewezen', 'geen kaart: elektrochemotherapie bij lokaal gevorderd pancreascarcinoom (fase I/II, beeldvormende respons bij 18 patienten, geen klinische uitkomst)'),
 '10.5152/dir.2017.16608': ('28830850', 'prostaat-ablatie', 'afgewezen', 'geen klinische uitkomst: beeldvorming van de ablatiezone na focale IRE (volumecorrelaties); klinische IRE-uitkomsten staan al op de pagina (Radiology 2019, systematische review 2025)'),
 '10.1002/lsm.22685': ('28598516', None, 'afgewezen', 'geen kaart: laserablatie met intratumoraal cisplatine bij recidief hoofd-halscarcinoom (9 patienten, nierfunctie)'),
 '10.1007/s12020-016-1086-3': ('27709475', None, 'afgewezen', RJ + ' (SPECT/CT na radiojodium)'),
 '10.1097/mnm.0000000000000730': ('28834790', None, 'afgewezen', RJ + ' (1110 tegen 5550 MBq)'),
 '10.1002/jso.24580': ('28230241', None, 'afgewezen', 'geen kaart: intralesionaal PV-10 met radiotherapie bij in-transitmetastasen van melanoom (fase 2, 15 patienten)'),
 '10.12659/msm.902901': ('28192388', 'cca-arterieel', 'afgewezen', 'zwak bewijs: DSM-TACE bij intrahepatisch cholangiocarcinoom bij 7 patienten (25 procedures)'),
 '10.1016/j.juro.2016.09.091': ('27697580', 'prostaat-ablatie', 'gezien_archief', 'prospectieve ontwikkelingsstudie focale IRE (NEAT, 19 behandeld): 16 van 16 continent, erectie 12 van 16 naar 11 van 16, geen ernstige complicaties; grotere IRE-series (Radiology 2019, gematchte studie van 100 patienten) en de systematische review 2025 staan al op de pagina'),
 '10.1016/j.jtho.2017.02.018': ('28259750', None, 'afgewezen', RT + ' (salvage-SABR bij geisoleerd longrecidief, geen vergelijking met ablatie)'),
 '10.1016/j.jmir.2017.03.002': ('31047470', None, 'afgewezen', RT + ' (beeldgeleiding bij bestraling van pancreascarcinoom)'),
 '10.1080/02656736.2017.1369174': (None, None, 'afgewezen', HT + ' bij recidief wekedelensarcoom (42 patienten)'),
 '10.1016/j.juro.2016.06.100': ('27545572', 'prostaat-ablatie', 'afgewezen', 'zwak bewijs: ablate-and-resect pilot van MRI-gestuurde transurethrale ultrageluidablatie bij 5 mannen'),
 '10.1109/tbme.2016.2627941': ('28113287', None, 'afgewezen', HT + ' (technische SAR-optimalisatie bij hoofd-hals, geen patientenuitkomsten)'),
 '10.1007/s00261-017-1083-x': ('28217826', 'biopsie', 'afgewezen', 'diermodel: vergelijking van twee navigatiesystemen bij 5 beagles'),
 '10.1016/j.clcc.2016.12.001': ('28254356', None, 'afgewezen', 'buiten IR: chirurgische strategieen bij obstructief linkszijdig coloncarcinoom (IR-subgroep klein, geen aparte uitkomsten)'),
 '10.1016/j.ajg.2017.05.007': ('28579341', None, 'afgewezen', 'geen kaart: percutane plaatsing van fiducials in de lever voor stereotactische radiotherapie (50 patienten)'),
 '10.1016/j.amjsurg.2017.07.007': ('28754534', 'leverperfusie', 'gezien_archief', 'kwaliteit van leven in dezelfde DEBDOX-trial bij levermetastasen van oogmelanoom (NCT01010984, 20 patienten); zie de hoofdpublicatie (CVIR 2017), die eveneens als gezien_archief is beoordeeld'),
 '10.1093/jrr/rrx040': ('28992047', None, 'afgewezen', RT + ' (CBCT-registratie bij SBRT van NSCLC)'),
 '10.1007/s00270-017-1582-8': ('28130568', None, 'afgewezen', 'geen oncologie: prostaatarterie-embolisatie bij benigne prostaathyperplasie'),
 '10.1055/s-0037-1601852': ('28579681', 'bc-lever', 'gezien_archief', 'narratief overzicht intra-arteriele therapie bij minder frequente levermetastasen (Semin Intervent Radiol 2017) zonder eigen getallen; de meta-analyse intra-arteriele therapie bij mammacarcinoom (CVIR 2021) staat al op de pagina'),
 '10.1080/02656736.2017.1283066': (None, None, 'afgewezen', 'buiten IR: HIPEC bij ovariumcarcinoom (overzicht van trials)'),
 '10.1245/s10434-016-5552-1': ('27624581', None, 'afgewezen', SK + ' (CT-gedetecteerde centrale kliermetastasen)'),
 '10.1016/j.jss.2016.08.052': ('27979483', None, 'afgewezen', SK + ' (minimaal invasief folliculair carcinoom)'),
 '10.1016/j.urolonc.2016.05.010': ('28342659', None, 'afgewezen', 'buiten IR: robotische trombectomie van de vena cava bij niercelcarcinoom'),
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
