#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6 (derde portie): 60 grensgevallen uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst (2022), na aftrek van gezien.json.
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
    dict(kaart='crc-ire', lijst='latest',
         titel='Irreversible electroporation versus radiofrequency ablation for malignant hepatic tumor: A prospective single-center double-arm trial',
         venue_nl='Journal of Interventional Medicine · 2022', venue_en='Journal of Interventional Medicine · 2022',
         url='https://doi.org/10.1016/j.jimed.2022.03.010', sk=202201,
         score={'d': 'rct', 'n': 24, 'mc': 0, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve studie in één centrum waarin 24 patienten met primaire of secundaire levermaligniteiten willekeurig werden verdeeld over IRE en RFA; primair eindpunt de respons op 90 dagen volgens mRECIST. <b>Resultaten:</b> complete respons 70% na IRE versus 92,9% na RFA (p=0,48). Complicaties volgens Clavien-Dindo graad I, II, IV en V 16,7%, 25%, 8,3% en 8,3% na IRE versus 8,3%, 50%, 0% en 0% na RFA (p=0,887); een graad V-complicatie (overlijden) kwam dus alleen na IRE voor. Gemiddelde totale overleving 17,55 maanden (95% BI 15,13 tot 22,37) versus 18,75 maanden (95% BI 12,48 tot 22,61); 24-maandsoverleving niet verschillend (p=0,959). <b>Kanttekening:</b> zeer klein en niet opgezet om gelijkwaardigheid aan te tonen; gemengde tumortypen, en tumorgrootte, ligging ten opzichte van vaten en de randomisatiemethode staan niet in het abstract. Het primaire eindpunt is een surrogaat (mRECIST). Geen aantoonbaar verschil is hier geen bewijs van gelijkwaardigheid.',
         en='<b>Design:</b> prospective single-centre study in which 24 patients with primary or secondary liver malignancies were randomly allocated to IRE or RFA; primary endpoint response at 90 days by mRECIST. <b>Results:</b> complete response 70% after IRE versus 92.9% after RFA (p=0.48). Clavien-Dindo complications grade I, II, IV and V 16.7%, 25%, 8.3% and 8.3% after IRE versus 8.3%, 50%, 0% and 0% after RFA (p=0.887); a grade V complication (death) thus occurred only after IRE. Mean overall survival 17.55 months (95% CI 15.13 to 22.37) versus 18.75 months (95% CI 12.48 to 22.61); 24-month survival not different (p=0.959). <b>Caveat:</b> very small and not designed to show equivalence; mixed tumour types, and tumour size, relation to vessels and the randomisation method are not given in the abstract. The primary endpoint is a surrogate (mRECIST). No demonstrable difference is not evidence of equivalence.',
         pop={'geen': True, 'bewijs': ['Twenty-four patients with primary or secondary liver malignancies were included in this prospective, double-arm clinical trial.'], 'door': DOOR}),
]

AFKORTINGEN = {'Journal of Interventional Medicine': 'J Interv Med'}

# Tekstwijzigingen: (kaart, veld, index, oud_nl, nieuw_nl, oud_en, nieuw_en)
TEKST = [
    ('crc-ire', 'lim', 0,
     'Eenarmige fase 2-evidentie zonder gerandomiseerde vergelijking; er is geen trial die IRE tegen thermale ablatie, SBRT of systemische therapie afzet.',
     'Overwegend eenarmige fase 2-evidentie. Een kleine gerandomiseerde studie bij gemengde primaire en secundaire levertumoren vond geen aantoonbaar verschil tussen IRE en RFA, maar was te klein om dat uit te sluiten (J Interv Med 2022); er is geen trial die IRE bij colorectale levermetastasen tegen thermale ablatie, SBRT of systemische therapie afzet.',
     'Single-arm phase 2 evidence with no randomised comparison; no trial sets IRE against thermal ablation, SBRT or systemic therapy.',
     'Mostly single-arm phase 2 evidence. A small randomised study in mixed primary and secondary liver tumours found no demonstrable difference between IRE and RFA but was too small to rule one out (J Interv Med 2022); no trial sets IRE for colorectal liver metastases against thermal ablation, SBRT or systemic therapy.'),
]

RJ = 'buiten IR: radiojodium'
RT = 'buiten IR: radiotherapie'
EUS = 'geen kaart: EUS-geleide ablatie van pancreaslaesies (endoscopisch)'
PROST = 'geen kaart: focale therapie bij prostaatcarcinoom'
# doi -> (pmid, kaart, besluit, reden); titels komen uit data/archief/grens.json
BESLUITEN = {
 '10.1111/cen.14751': ('35484696', None, 'afgewezen', RJ),
 '10.1016/j.jimed.2022.03.010': ('35936662', 'crc-ire', 'opgenomen', 'kleine gerandomiseerde vergelijking IRE tegen RFA (24 patienten, gemengde primaire en secundaire levertumoren): complete respons 70% versus 92,9%, geen verschil in complicaties en overleving, één graad V na IRE; nuanceert de beperking dat er geen gerandomiseerde vergelijking is; latest plus tekstwijziging lim'),
 '10.3389/fonc.2022.952480': ('36033481', None, 'afgewezen', 'buiten IR: behandeling van cervixcarcinoom met verre kliermetastasen (SEER)'),
 '10.1016/j.jtho.2021.12.008': ('34973418', 'biopsie', 'gezien_archief', 'NAVIGATE: eenarmige prospectieve studie (1388) naar elektromagnetische navigatiebronchoscopie, diagnostische opbrengst 67,8%, pneumothorax 4,7%; geen vergelijking met percutane biopsie; endoscopische bemonstering staat als alternatief op de pagina met een directe vergelijking (EBUS-TBNA tegen CT-geleide biopsie)'),
 '10.1016/j.jvir.2022.03.024': ('35346858', None, 'afgewezen', 'geen kaart: IRE bij perihilair cholangiocarcinoom (prospectieve pilot, 12 patienten, majeure complicaties 50%)'),
 '10.1016/j.carrev.2022.02.015': ('35216925', None, 'afgewezen', 'buiten IR: coronaire stents bij patienten met kanker'),
 '10.1016/s1470-2045(22)00613-1': ('36306810', None, 'afgewezen', 'geen kaart: beeldgeleide vacuümbiopsie om borstchirurgie na neoadjuvante therapie weg te laten (fase 2)'),
 '10.4103/aja2021113': ('35102899', None, 'afgewezen', PROST + ' (focale laserablatie tegen actief volgen, SEER)'),
 '10.4103/eus-d-21-00049': ('35083978', None, 'afgewezen', EUS),
 '10.1186/s12885-022-09394-7': ('35317766', None, 'afgewezen', 'geen kaart: RFID-lokalisatie van niet-palpabele borstlaesies voor chirurgie'),
 '10.3390/cancers14205045': ('36291829', None, 'afgewezen', 'geen kaart: intra-arteriële doxorubicine-embolisatie bij desmoïdfibromatose (24 patienten, deels retrospectief); de pagina desmoid-cryo gaat over cryoablatie'),
 '10.1007/s00405-021-06948-6': ('34165625', None, 'afgewezen', RJ),
 '10.5114/aoms.2020.97803': ('36160333', None, 'afgewezen', RJ),
 '10.1007/s00259-021-05604-9': ('34725727', None, 'afgewezen', 'buiten IR: PSMA-PET/MRI bij prostaatcarcinoom'),
 '10.1016/j.clon.2021.11.012': ('34872822', None, 'afgewezen', RT),
 '10.1016/j.jss.2021.09.012': ('34673305', None, 'afgewezen', 'geen kaart: TACE als conversietherapie bij maagcarcinoom (fase 2, klein)'),
 '10.1007/s13246-022-01144-0': ('35723860', None, 'afgewezen', RT + ' (ademhalingsgating bij MR-geleide bestraling)'),
 '10.1007/s13139-022-00755-5': ('35846414', None, 'afgewezen', 'buiten IR: PET-beeldvorming na focale prostaattherapie'),
 '10.1016/j.clnesp.2021.11.026': ('35063220', None, 'afgewezen', RJ),
 '10.1016/j.acuroe.2022.03.004': ('35337767', None, 'afgewezen', 'geen kaart: superselectieve embolisatie voor partiële nefrectomie zonder afklemmen (chirurgische uitkomsten)'),
 '10.1007/s00270-022-03139-6': ('35459960', 'crc-tare', 'gezien_archief', 'retrospectief, propensity-gematcht (114), deeltjesdichtheid glas tegen hars bij lobaire radio-embolisatie, gemengde tumortypen; verkennende dosimetrie, dosis-respons staat op de pagina sterker (systematische review To 1000 Gy and back again, Tumor Absorbed Dose CVIR 2026)'),
 '10.1097/rlu.0000000000004301': ('35713891', None, 'afgewezen', 'buiten IR: schildwachtklierprocedure bij blaascarcinoom'),
 '10.1097/meg.0000000000002422': ('36170679', None, 'afgewezen', EUS),
 '10.1055/a-1922-4536': ('36262511', None, 'afgewezen', EUS),
 '10.1136/bmjspcare-2019-002084': ('33277318', None, 'afgewezen', 'geen kaart: percutane cervicale cordotomie bij kankerpijn'),
 '10.3389/fonc.2022.852327': ('35350565', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van intracraniële meningeomen'),
 '10.1080/02656736.2022.2112625': (None, None, 'afgewezen', 'buiten IR: cytoreductieve chirurgie en HIPEC'),
 '10.1016/j.pan.2022.05.004': ('35641368', 'ire-pancreas', 'afgewezen', 'buiten IR: lokale therapie bij recidief pancreascarcinoom, vrijwel alleen chirurgie en radiotherapie (1 RFA)'),
 '10.3389/fonc.2022.896995': ('35795051', None, 'afgewezen', 'buiten IR: beweegprogramma na mammacarcinoom (protocol)'),
 '10.3390/jcm11051307': ('35268398', None, 'afgewezen', 'buiten IR: endoscopische ablatie van urotheelcarcinoom van de hoge urinewegen'),
 '10.4103/aja202159': ('34596600', None, 'afgewezen', PROST + ' (tegen actief volgen, SEER)'),
 '10.4103/eus-d-21-00200': ('36255026', None, 'afgewezen', EUS),
 '10.1002/cncr.34201': ('35417563', None, 'afgewezen', RT + ' (hypogefractioneerde thoracale bestraling)'),
 '10.3389/fonc.2022.888462': ('35814383', None, 'afgewezen', RT + ' (MR-geleide SBRT pancreas)'),
 '10.1007/s11912-022-01338-5': ('36255606', 'cca-arterieel', 'afgewezen', 'geen getallen: narratief overzicht van locoregionale therapie bij iCCA'),
 '10.1016/j.bioelechem.2022.108220': ('35987061', 'sarcoom-lokaal', 'afgewezen', 'zwak bewijs: intraoperatieve elektrochemotherapie bij 7 diepe wekedelensarcomen, 2 maanden follow-up'),
 '10.4253/wjge.v14.i4.191': ('35634485', None, 'afgewezen', 'geen kaart: overzicht EUS-geleide interventies bij pancreascarcinoom (endoscopisch, geen eigen data)'),
 '10.3389/fonc.2022.889312': ('35965593', None, 'afgewezen', 'geen klinische uitkomst: cytokineverloop na DEB-TACE bij levermetastasen (28 patienten)'),
 '10.3390/cancers14215285': ('36358703', None, 'afgewezen', RT + ' (overzicht hoofd-halskanker bij ouderen)'),
 '10.1016/j.adro.2022.101045': ('36420193', None, 'afgewezen', RT + ' (preoperatieve MR-geleide SBRT pancreas)'),
 '10.1016/j.eprac.2021.08.008': ('34454077', None, 'afgewezen', 'buiten IR: systemische therapie bij pancreas-NET'),
 '10.4111/icu.20210472': ('35534217', None, 'afgewezen', PROST + ' (IRE, retrospectief)'),
 '10.5114/jcb.2022.123970': ('36819466', None, 'afgewezen', 'geen kaart: interstitiële HDR-brachytherapie (nierschade)'),
 '10.1159/000520938': ('34788758', None, 'afgewezen', RJ),
 '10.1016/j.lungcan.2022.01.003': ('35045358', None, 'afgewezen', 'geen kaart: beeldgeleide intrapleurale toediening van CAR-T-cellen'),
 '10.1016/j.adro.2021.100808': ('35071831', None, 'afgewezen', RT + ' (SBRT oligometastatisch prostaatcarcinoom)'),
 '10.1007/s00520-022-06990-y': ('35332373', 'bot-ablatie', 'afgewezen', 'zwak bewijs: MR-HIFU bij pijnlijke botmetastasen, 12 patienten, alleen beschrijvend; MR-geleide gefocuste echografie tegen thermale ablatie (Radiol Med 2024) staat op de pagina'),
 '10.3390/ijms23094773': ('35563165', None, 'afgewezen', 'buiten IR: preklinisch (extracellulaire vesikels)'),
 '10.17998/jlc.2022.03.28': ('37383404', 'hcc-tace', 'afgewezen', 'geen getallen: narratief overzicht locoregionale therapie plus immunotherapie bij HCC'),
 '10.1002/bco2.113': ('35475152', None, 'afgewezen', 'buiten IR: niersparende behandeling van urotheelcarcinoom van de hoge urinewegen'),
 '10.21037/jtd-21-1823': ('35813719', 'long-ablatie', 'afgewezen', 'geen getallen: deel 1 van de reeks over stadium I NSCLC, besliskader zonder eigen data (deel 4 apart beoordeeld)'),
 '10.3389/fonc.2022.868930': ('35837114', None, 'afgewezen', 'buiten IR: J-Plasma bij gynaecologische chirurgie'),
 '10.3171/2021.10.jns21416': ('35171812', None, 'afgewezen', 'geen kaart: MR-geleide gefocuste echografie bij centrale hersenlaesies'),
 '10.1186/s12885-022-09561-w': ('35524234', None, 'afgewezen', 'buiten IR: chirurgische navigatie bij rectumcarcinoom'),
 '10.3390/cancers14092073': ('35565207', None, 'afgewezen', RT + ' (PSMA-geleide bestraling van oligometastasen)'),
 '10.1016/j.adro.2022.100978': ('35647412', None, 'afgewezen', RT + ' (MR-geleide SBRT van oligometastasen)'),
 '10.3390/cells11182793': ('36139368', None, 'afgewezen', 'geen getallen: overzicht lokale therapie en immunotherapie bij prostaatcarcinoom'),
 '10.1186/s40644-022-00511-0': ('36536432', None, 'afgewezen', 'buiten IR: nucleaire beeldvorming bij schildkliercarcinoom'),
 '10.2967/jnumed.121.262447': ('34503962', 'hcc-tare', 'afgewezen', 'zwak bewijs: verkennende biomarkerstudie (43 patienten, primaire en secundaire tumoren) naar cytokines en toxiciteit na radio-embolisatie'),
 '10.21037/tcr-22-821': ('36237270', None, 'afgewezen', RT + ' (overzicht NSCLC bij ouderen)'),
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
