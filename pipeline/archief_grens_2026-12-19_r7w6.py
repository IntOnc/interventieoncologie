#!/usr/bin/env python3
# Archiefronde 2026-12-19 23:01 (r7), werker 6: 60 grensgevallen uit data/archief/grens.json,
# groep "sterke opzet maar geen kaart op regels": de 9 open items uit 2013 en de eerste 51 open items uit 2012
# (bestandsvolgorde), na aftrek van pipeline/gezien.json.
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


EBUS_URL = 'https://doi.org/10.1111/j.1445-5994.2011.02707.x'
PUBS = [
    dict(kaart='biopsie', lijst='latest',
         titel='Prospective randomised trial of endobronchial ultrasound-guide sheath versus computed tomography-guided percutaneous core biopsies for peripheral lung lesions',
         venue_nl='Internal Medicine Journal · 2012', venue_en='Internal Medicine Journal · 2012',
         url=EBUS_URL, sk=201201,
         score={'d': 'rct', 'n': 64, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde trial bij perifere longlaesies groter dan 1 cm: endobronchiale echo met geleidehuls (EBUS-GS) tegenover CT-geleide percutane core-biopsie; 64 deelnemers, 57 voltooiden de studie (gemiddelde laesiegrootte 29 mm). <b>Resultaten:</b> diagnostische sensitiviteit 78% na CT-geleide biopsie tegen 67% na EBUS-GS (niet significant); voor maligniteit 23 van 26 (88%) tegen 17 van 23 (74%), niet significant. Bij laesies kleiner dan 2 cm was CT-geleide biopsie vaker diagnostisch (80% tegen 50%; p=0,05). Pneumothorax 10 tegen 3 keer (p=0,02), thoraxdrain 3 tegen 2 keer, onverwachte opname 9 tegen 3 keer; drie patiënten hadden matige tot ernstige pijn na CT-geleide biopsie. <b>Kanttekening:</b> kleine trial; patiënten met ernstig COPD en laesies tegen de viscerale pleura of de hilus waren uitgesloten, dus de uitkomsten gelden niet voor die groepen.',
         en='<b>Design:</b> randomised trial in peripheral lung lesions larger than 1 cm: endobronchial ultrasound with guide sheath (EBUS-GS) versus CT-guided percutaneous core biopsy; 64 participants, 57 completed the study (mean lesion size 29 mm). <b>Results:</b> diagnostic sensitivity 78% after CT-guided biopsy versus 67% after EBUS-GS (not significant); for malignancy 23 of 26 (88%) versus 17 of 23 (74%), not significant. In lesions smaller than 2 cm CT-guided biopsy was more often diagnostic (80% versus 50%; p=0.05). Pneumothorax 10 versus 3 times (p=0.02), chest drain 3 versus 2 times, unexpected admission 9 versus 3 times; three patients had moderate to severe pain after CT-guided biopsy. <b>Caveat:</b> small trial; patients with severe COPD and lesions touching the visceral pleura or hilum were excluded, so the results do not apply to those groups.',
         pop={'gmin': 1.0, 'gmed': 2.9, 'bewijs': ['Lesions >1 cm diameter on CT were randomised to either EBUS-GS or CT-guided biopsy.', 'Of 64 participants (mean lesion size 29 ± 16 mm), 57 completed the study.'], 'door': DOOR}),
]

AFKORTINGEN = {'Internal Medicine Journal': 'Intern Med J'}

VGL_CORR = {norm(EBUS_URL): {'vs': ['biopsie', 'endoscopisch'], 'reden': 'CT-geleide percutane core-biopsie tegenover EBUS met geleidehuls bij perifere longlaesies (RCT)', 'door': DOOR}}
VGL_RES = {norm(EBUS_URL): (
    'Diagnostische sensitiviteit 78% na CT-geleide biopsie tegen 67% na EBUS-GS (niet significant); <span class="irplus">bij laesies kleiner dan 2 cm 80% tegen 50%</span> (p=0,05); pneumothorax 10 tegen 3 (p=0,02).',
    'Diagnostic sensitivity 78% after CT-guided biopsy versus 67% after EBUS-GS (not significant); <span class="irplus">in lesions smaller than 2 cm 80% versus 50%</span> (p=0.05); pneumothorax 10 versus 3 (p=0.02).')}
VGL_POP = {norm(EBUS_URL): 'long'}

# Bestaande vergelijking 'biopsie|endoscopisch' (bovenste niveau) bijwerken: tweede studie erbij.
_SAM_NL_OUD = 'Een meta-analyse bij pancreaslaesies vond percutaan een hogere gepoolde sensitiviteit dan via EUS (89,6% tegen 80,6%) bij gelijke specificiteit; percutaan werden vaker grotere tumoren gebiopteerd (Paramythiotis et al., J Clin Med 2024). Dit berust op één studie.'
_SAM_NL_NIEUW = 'Een meta-analyse bij pancreaslaesies vond percutaan een hogere gepoolde sensitiviteit dan via EUS (89,6% tegen 80,6%) bij gelijke specificiteit; percutaan werden vaker grotere tumoren gebiopteerd (Paramythiotis et al., J Clin Med 2024). Bij perifere longlaesies was CT-geleide biopsie in een kleine RCT vaker diagnostisch dan EBUS met geleidehuls bij laesies kleiner dan 2 cm (80% tegen 50%), met meer pneumothorax (Intern Med J 2012).'
_SAM_EN_OUD = 'A meta-analysis of pancreatic lesions found higher pooled sensitivity percutaneously than via EUS (89.6% versus 80.6%) with similar specificity; larger tumours were more often biopsied percutaneously (Paramythiotis et al., J Clin Med 2024). This rests on a single study.'
_SAM_EN_NIEUW = 'A meta-analysis of pancreatic lesions found higher pooled sensitivity percutaneously than via EUS (89.6% versus 80.6%) with similar specificity; larger tumours were more often biopsied percutaneously (Paramythiotis et al., J Clin Med 2024). In peripheral lung lesions a small RCT found CT-guided biopsy more often diagnostic than EBUS with guide sheath in lesions smaller than 2 cm (80% versus 50%), with more pneumothorax (Intern Med J 2012).'

# Groep 'long': vergelijking met endoscopische bemonstering toevoegen (anders toont lay 2 de RCT niet).
LONG_ENDO = {
    'nl': {'k': 'Bij perifere longlaesies <span class="irplus">vaker diagnostisch bij laesies kleiner dan 2 cm</span> dan EBUS met geleidehuls (80% tegen 50%; p=0,05), maar met meer pneumothorax (10 tegen 3; p=0,02).',
           'n': 'Eén kleine gerandomiseerde trial (64 deelnemers, 57 geëvalueerd); ernstig COPD en laesies tegen pleura of hilus uitgesloten (Intern Med J 2012). Dit berust op één studie.'},
    'en': {'k': 'In peripheral lung lesions <span class="irplus">more often diagnostic in lesions smaller than 2 cm</span> than EBUS with guide sheath (80% versus 50%; p=0.05), but with more pneumothorax (10 versus 3; p=0.02).',
           'n': 'One small randomised trial (64 participants, 57 evaluated); severe COPD and lesions touching pleura or hilum excluded (Intern Med J 2012). This rests on a single study.'},
}

RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'
SK = 'buiten IR: chirurgie, beeldvorming of beleid bij schildkliercarcinoom'
WACHT = 'geen abstract in grens.json of screening; opnieuw beoordelen zodra het abstract er is'
# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 # 2013
 '10.1016/j.jvsv.2013.01.001': ('26992585', None, 'afgewezen', 'geen oncologie: RFA van veneuze malformaties in hoofd en hals (10 patienten)'),
 '10.1016/s1470-2045(12)70510-7': ('23276369', None, 'afgewezen', RT + ' (narratief overzicht SBRT bij oligometastasen; screening noemde het een RCT)'),
 '10.1111/liv.12144': ('23530918', 'hcc-tace', 'gezien_archief', 'observationeel: TAE als overbrugging voor levertransplantatie bij 67 van 150 patienten; geen neo-adjuvante behandeling onafhankelijk geassocieerd met recidief (OR 5,395), niet gecorrigeerd voor selectie; de overbruggingsstudies op de pagina (Br J Surg 2021, XXL Lancet Oncol 2020) laten dit beter zien'),
 '10.1089/thy.2012.0050': ('23136908', None, 'afgewezen', RJ + ' (speeksel- en traanklierschade na rhTSH)'),
 '10.1111/bju.12000': ('23368740', None, 'afgewezen', RT + ' (Cyberknife bij prostaatcarcinoom, overzicht; screening noemde het een RCT)'),
 '10.1210/jc.2013-1197': ('23493434', None, 'afgewezen', RJ + ' (lage dosis, langetermijnuitkomst)'),
 '10.1016/s0210-5705(13)70059-1': ('24160958', None, 'afgewezen', 'buiten IR: congresoverzicht pancreastumoren (vooral EUS-diagnostiek)'),
 '10.3389/fonc.2013.00289': ('24324932', None, 'afgewezen', RT + ' (tomotherapie bij kleincellig longcarcinoom, 9 patienten)'),
 '10.1016/j.rpor.2013.09.009': ('24416584', None, 'afgewezen', RT + ' (overzicht SBRT bij primaire tumoren)'),
 # 2012
 '10.1056/nejmoa1108586': ('22551127', None, 'afgewezen', RJ + ' (ESTIMABL, RCT)'),
 '10.1056/nejmoa1109589': ('22551128', None, 'afgewezen', RJ + ' (HiLo, RCT)'),
 '10.1016/j.ejso.2012.01.006': ('22281155', None, 'afgewezen', 'geen kaart: adjuvante therapie na curatieve behandeling van HCC (systematische review van 28 RCTs, vooral interferon en andere systemische middelen; voor transarteriele chemotherapie geen effectmaat in het abstract)'),
 '10.1159/000336941': ('22507901', 'net-embolisatie', 'gezien_archief', 'dubbel: staat al in core van net-embolisatie (karger.com/nen/article/96/4/294/227190), met vgl_res'),
 '10.1097/mnm.0b013e32834e306a': ('22124360', None, 'afgewezen', RJ + ' (lage tegen hoge dosis, RCT)'),
 '10.1097/jto.0b013e31824165d7': ('22258475', None, 'afgewezen', RT + ' (SBRT bij vroeg NSCLC en longfunctie, geen vergelijking met ablatie)'),
 '10.1210/jc.2012-1533': ('22639291', None, 'afgewezen', RJ + ' (thyreoglobuline voor ablatie, meta-analyse)'),
 '10.1089/thy.2011.0372': ('22953991', None, 'afgewezen', RJ + ' (lithium als adjuvans)'),
 '10.1111/j.1445-5994.2011.02707.x': ('22212110', 'biopsie', 'opgenomen', 'RCT CT-geleide core-biopsie tegen EBUS met geleidehuls bij perifere longlaesies (64 deelnemers): CT vaker diagnostisch bij laesies kleiner dan 2 cm (80% tegen 50%), meer pneumothorax (10 tegen 3); eerste gerandomiseerde vergelijking met endoscopische bemonstering op de pagina'),
 '10.1097/mnm.0b013e32834ec5d6': ('22205241', None, 'afgewezen', RJ + ' (800 tegen 3700 MBq)'),
 '10.4318/tjg.2012.0590': ('23794309', 'biopsie', 'gezien_archief', 'gepaarde vergelijking perifere tegen centrale biopsie binnen dezelfde levertumor (88 patienten, een centrum; sensitiviteit perifeer 97,7%); technisch detail, de grote leverbiopsieseries en de CEUS-RCT op de pagina dragen het beeld'),
 '10.7314/apjcp.2012.13.6.2669': ('22938439', None, 'afgewezen', 'geen kaart: transarteriele infusiechemotherapie tegen systemische chemotherapie bij gevorderd pancreascarcinoom (48 patienten, respons niet significant verschillend)'),
 '10.1097/imi.0b013e318265b127': ('22885459', 'long-ablatie', 'afgewezen', 'zwak bewijs: elektromagnetische navigatie bij CT-geleide thermische ablatie van de long, 17 gerandomiseerde patienten met ongelijke tumorgrootte; alleen procedure-eindpunten'),
 '10.1111/j.1464-410x.2012.11550.x': ('23107102', 'rcc-ablatie', 'gezien_archief', 'systematische review SABR bij primair niercelcarcinoom (126 patienten, overwegend retrospectief); de recentere SABR-studies op de pagina (Lancet Oncol 2026, TROG 15.03) laten dit beter zien'),
 '10.3174/ajnr.a3043': ('22499846', None, 'afgewezen', 'geen oncologie: directe punctie-embolisatie met Onyx van juveniel angiofibroom (benigne, 9 patienten)'),
 '10.3109/02656736.2012.695428': (None, None, 'afgewezen', 'geen kaart: regionale hyperthermie met gemcitabine bij pancreascarcinoom (fase II, 18 patienten)'),
 '10.1097/rlu.0b013e3182335fdc': ('22228337', None, 'afgewezen', SK + ' (endoscopische tegen open thyreoidectomie)'),
 '10.1002/hep.24812': ('22109811', 'hcc-tace', 'gezien_archief', 'progressiepatroon na transarteriele behandeling van HCC (285 patienten): extrahepatische metastasen bij 50 van 209 tot overlijden; prognostisch, geen behandelvergelijking'),
 '10.1186/1748-717x-7-152': ('22963661', None, 'afgewezen', RT + ' (SABR bij stadium I NSCLC, eenarmig)'),
 '10.1111/j.1464-410x.2012.11068.x': ('22471401', None, 'afgewezen', 'buiten IR: ureteroscopische en percutane nefroscopische resectie van urotheelcarcinoom van de hogere urinewegen (urologisch)'),
 '10.3109/02656736.2012.713541': ('22946544', 'ire-pancreas', 'afgewezen', 'geen klinische uitkomst: dosimetrie van HIFU bij pancreascarcinoom (136 patienten), alleen correlatie met grijswaardeverandering'),
 '10.1038/bjc.2012.69': ('22382689', None, 'afgewezen', 'geen kaart: herhaalde chemo-embolisatie gevolgd door LITT bij colorectale levermetastasen (224 patienten, drie chemotherapieregimes, niet gerandomiseerd; screening noemde het een RCT)'),
 '10.1159/000340064': ('22846971', None, 'afgewezen', RT + ' (hypogefractioneerde radiotherapie bij NSCLC, eenarmig)'),
 '10.1186/1471-2407-12-530': ('23164174', None, 'afgewezen', RT + ' (studieprotocol radiochirurgie bij wervelmetastasen, geen resultaten)'),
 '10.1055/s-0032-1316351': ('22791600', None, 'afgewezen', SK + ' (FDG-PET voor heroperatie)'),
 '10.1016/j.jvir.2012.04.027': ('22720894', 'leverperfusie', 'afgewezen', 'zwak bewijs: DEB-TACE met irinotecan bij levermetastasen van uveamelanoom, 5 patienten'),
 '10.1089/thy.2012.0026': ('23050784', None, 'afgewezen', SK + ' (diagnostische jodiumscan na ablatie)'),
 '10.1016/j.ijrobp.2011.02.040': ('21596489', None, 'afgewezen', RT + ' (stereotactische radiotherapie bij metastasen van niercelcarcinoom)'),
 '10.1007/s00534-011-0473-7': ('22076669', None, 'afgewezen', 'buiten IR: chirurgische techniek (distale pancreatectomie met truncus-coeliacusresectie); preoperatieve embolisatie alleen als onderdeel'),
 '10.1097/rlu.0b013e31825b2057': ('22899202', None, 'afgewezen', SK + ' (FDG-PET/CT bij verhoogd thyreoglobuline)'),
 '10.1016/s1470-2045(12)70334-0': ('22920685', 'crc-tare', 'gezien_archief', 'HEPAR fase 1, dosisescalatie holmium-166-radio-embolisatie (15 patienten), alleen veiligheid en maximaal verdraagbare dosis; de klinische holmiumstudies (HEPAR Primary, J Nucl Med 2022) staan op hcc-tare; een andere werker zit nu op crc-tare'),
 '10.1007/s12149-012-0637-9': ('22829399', None, 'afgewezen', RJ + ' (verschillende activiteiten)'),
 '10.1016/j.jvir.2012.06.031': ('22922040', None, 'afgewezen', 'geen kaart: HAI met fluorouracil plus systemisch irinotecan bij colorectale levermetastasen (JCOG 0208, fase I/II, 25 patienten)'),
 '10.1089/thy.2012.0190': ('23050786', None, 'afgewezen', RJ + ' (afzien van ablatie bij laag thyreoglobuline)'),
 '10.3109/02656736.2012.740764': (None, None, 'afgewezen', 'geen kaart: regionale hyperthermie met gemcitabine en cisplatine bij pancreascarcinoom (retrospectief, 23 patienten)'),
 '10.1016/j.clcc.2011.03.029': ('21729678', None, 'afgewezen', 'geen kaart: adjuvante HAI met FUDR na metastasectomie van colorectale levermetastasen (NCCTG fase II)'),
 '10.1210/jc.2011-2512': ('22344193', None, 'afgewezen', RJ + ' (overleving bij laag risico)'),
 '10.1111/j.1464-410x.2011.10786.x': ('22177263', None, 'afgewezen', 'geen oncologie IR: suprapubische katheter na robotprostatectomie (urologisch)'),
 'pmid:23328235': ('23328235', None, 'afgewezen', 'geen kaart: CT-geleide RFA van retroperitoneale kliermetastasen van HCC (32 patienten, niet gerandomiseerd, Chinees abstract)'),
 '10.1016/j.ijrobp.2012.01.055': ('22543213', None, 'afgewezen', RT + ' (partiele borstbestraling, dosimetrie)'),
 '10.1117/1.jbo.17.8.081418': ('23224179', None, 'afgewezen', 'buiten IR: Raman-spectroscopie tijdens gastroscopie'),
 '10.1002/pros.22478': ('22213075', None, 'afgewezen', 'buiten IR: genomische markers in prostaatbiopten bij radiotherapie'),
 '10.1186/1748-717x-7-34': ('22423615', None, 'afgewezen', RT + ' (tomotherapie bij oligometastatisch colorectaal carcinoom)'),
 '10.1016/j.brachy.2012.02.006': ('22571828', None, 'afgewezen', 'geen kaart: CT-geleide interstitiele HDR-brachytherapie bij levermaligniteiten (31 patienten)'),
 '10.1016/j.ejso.2012.07.112': ('22863304', None, 'afgewezen', 'buiten IR: leverresectie bij HCC in niet-cirrotische lever'),
 '10.1016/j.ijrobp.2011.04.025': ('21664070', None, 'afgewezen', RT + ' (IGRT-registratie, planstudie)'),
 '10.1016/j.ijrobp.2011.10.073': ('22417803', None, 'afgewezen', RT + ' (IGRT bij hoofd-halsbestraling)'),
 '10.3760/cma.j.issn.1007-3418.2012.02.009': ('22464782', None, 'afgewezen', 'geen oncologie: partiele miltembolisatie of splenectomie voor antivirale therapie bij hepatitis C'),
 '10.1097/mnm.0b013e328358d9f8': ('22996055', 'thyroid-ablatie', 'wacht_op_index', WACHT + ' (gaat over radiojodium, vrijwel zeker buiten IR)'),
 '10.1007/s00270-011-0330-8': ('22203060', 'bot-consolidatie', 'gezien_archief', 'prospectieve eerste serie percutane osteosynthese met cementoplastiek bij dreigende fractuur van het proximale femur (12 patienten, technisch succes 100%, geen fractuur); de grotere serie gecementeerde schroeven bij de femurhals (Dassa et al., Radiology 2020, 61 patienten) laat dit beter zien'),
 'pmid:23095564': ('23095564', None, 'afgewezen', SK + ' (thyreoidectomie zonder centrale halsklierdissectie)'),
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

    b = d['cards']['biopsie']
    for i, taal in enumerate(('nl', 'en')):
        c = b[taal]
        for u, teksten in VGL_RES.items():
            if c['vgl_res'].get(u) != teksten[i]:
                c['vgl_res'][u] = teksten[i]; wijz.append(f'vgl_res biopsie/{taal}')
        for u, g in VGL_POP.items():
            if c['vgl_pop'].get(u) != g:
                c['vgl_pop'][u] = g; wijz.append(f'vgl_pop biopsie/{taal}')
        oud, nieuw = (_SAM_NL_OUD, _SAM_NL_NIEUW) if taal == 'nl' else (_SAM_EN_OUD, _SAM_EN_NIEUW)
        huidig = c['vgl_sam'].get('biopsie|endoscopisch')
        if huidig != nieuw:
            if huidig != oud:
                sys.exit(f'TEKST GEWIJZIGD door ander, opnieuw beslissen: biopsie/{taal}/vgl_sam: {huidig}')
            c['vgl_sam']['biopsie|endoscopisch'] = nieuw; wijz.append(f'tekst biopsie/{taal}/vgl_sam[biopsie|endoscopisch]')
        lg = [g for g in c['res_groepen'] if g['id'] == 'long'][0]
        vs = lg.setdefault('vgl_sam', {})
        if vs.get('biopsie|endoscopisch') != LONG_ENDO[taal]:
            if 'biopsie|endoscopisch' in vs:
                sys.exit(f'TEKST GEWIJZIGD door ander, opnieuw beslissen: biopsie/{taal}/res_groepen[long].vgl_sam: {vs["biopsie|endoscopisch"]}')
            vs['biopsie|endoscopisch'] = LONG_ENDO[taal]; wijz.append(f'tekst biopsie/{taal}/res_groepen[long].vgl_sam[biopsie|endoscopisch]')

    # res_noot: de RCT's vergelijken nu ook percutane met endoscopische bemonstering (zinsdeel aangepast).
    for taal, oud, nieuw in (('nl', "de RCT's vergelijken alleen vormen van geleiding of naaldtype, niet naald- met chirurgische biopsie.",
                              "de RCT's vergelijken vormen van geleiding, naaldtype of percutane tegen endoscopische bemonstering (Intern Med J 2012), niet naald- met chirurgische biopsie."),
                             ('en', 'the RCTs only compare forms of guidance or needle type, not needle with surgical biopsy.',
                              'the RCTs compare forms of guidance, needle type or percutaneous versus endoscopic sampling (Intern Med J 2012), not needle with surgical biopsy.')):
        c = b[taal]
        if nieuw in c['res_noot']:
            continue
        if oud not in c['res_noot']:
            sys.exit(f'TEKST GEWIJZIGD door ander, opnieuw beslissen: biopsie/{taal}/res_noot: {c["res_noot"]}')
        c['res_noot'] = c['res_noot'].replace(oud, nieuw); wijz.append(f'tekst biopsie/{taal}/res_noot')

    if wijz:
        d['bijgewerkt'] = DATUM
        schrijf(d, 'content.json')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for u, v in VGL_CORR.items():
        vc['pubs'].setdefault(u, v)
    schrijf(vc, 'pipeline/vergelijkingen-correcties.json')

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
