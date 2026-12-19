#!/usr/bin/env python3
# Archiefronde 2026-12-19 23:01 (r7), werker 3: kaart hcc-tare (open niveau-A-items 2016, 2015 en 2014).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (geen volledige teksten beschikbaar voor deze items in data/archief/volledig).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'hcc-tare'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(titel='Randomized comparison of selective internal radiotherapy (SIRT) versus drug-eluting bead transarterial chemoembolization (DEB-TACE) for the treatment of hepatocellular carcinoma',
         tijdschrift='CardioVascular and Interventional Radiology', jaar=2015, doi='10.1007/s00270-014-1012-0', sk=201501,
         auteur='Pitton et al.', score={'d': 'rct', 'n': 24, 'cmp': 1, 't': 'B'},
         vs=['tace', 'tare'], vsreden='gerandomiseerd: SIRT tegenover DEB-TACE', groep='intermediair',
         nl='<b>Opzet:</b> gerandomiseerde pilotstudie (april 2010 tot juli 2012, 1:1) van SIRT tegen DEB-TACE bij histologisch bewezen irresectabel HCC zonder lymfeklier- of afstandsmetastasen (N0, M0); SIRT mocht één keer herhaald worden bij recidief, DEB-TACE elke 6 weken tot er op MRI geen vitale tumor meer was; follow-up met MRI elke 3 maanden. <b>Resultaten:</b> 24 patiënten (SIRT 12, allen BCLC B; DEB-TACE 12, waarvan 11 BCLC B): mediane progressievrije overleving 180 tegen 216 dagen (p=0,6193), tijd tot progressie 371 tegen 336 dagen (p=0,5764) en totale overleving 592 tegen 788 dagen (p=0,9271). In elke groep overleden 7 patiënten; de doodsoorzaak was leverfalen bij 4 na SIRT en tumorprogressie bij 4 na DEB-TACE. <b>Kanttekening:</b> zeer klein en niet gepowerd voor overleving; volgens de auteurs werd de lagere tumorprogressie na SIRT tenietgedaan door meer leverfalen.',
         en='<b>Design:</b> randomised pilot study (April 2010 to July 2012, 1:1) of SIRT versus DEB-TACE in histologically proven unresectable HCC without nodal or distant metastasis (N0, M0); SIRT could be repeated once for recurrence, DEB-TACE every 6 weeks until no viable tumour was seen on MRI; follow-up with MRI every 3 months. <b>Results:</b> 24 patients (SIRT 12, all BCLC B; DEB-TACE 12, of whom 11 BCLC B): median progression-free survival 180 versus 216 days (p=0.6193), time to progression 371 versus 336 days (p=0.5764) and overall survival 592 versus 788 days (p=0.9271). Seven patients died in each group; the cause of death was liver failure in 4 after SIRT and tumour progression in 4 after DEB-TACE. <b>Caveat:</b> very small and not powered for survival; according to the authors the lower rate of tumour progression after SIRT was nullified by more liver failure.',
         vgl_nl='Geen verschil in progressievrije overleving (180 tegen 216 dagen), tijd tot progressie (371 tegen 336 dagen) of overleving (592 tegen 788 dagen; p=0,9271); leverfalen als doodsoorzaak bij 4 van 12 patiënten na SIRT.',
         vgl_en='No difference in progression-free survival (180 versus 216 days), time to progression (371 versus 336 days) or survival (592 versus 788 days; p=0.9271); liver failure as cause of death in 4 of 12 patients after SIRT.',
         pop={'geen': True, 'bewijs': ['24 patients with histologically proven unresectable N0, M0 HCCs were randomized 1:1 to receive SIRT or DEB-TACE'], 'door': DOOR}),
    dict(titel='Pilot randomized trial of selective internal radiation therapy vs. chemoembolization in unresectable hepatocellular carcinoma',
         tijdschrift='Liver International', jaar=2015, doi='10.1111/liv.12750', sk=201501,
         auteur='Kolligs et al.', score={'d': 'rct', 'n': 28, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['tace', 'tare'], vsreden='gerandomiseerd: SIRT tegenover TACE (SIRTACE)', groep='intermediair',
         nl='<b>Opzet:</b> open-label, multicentrische gerandomiseerde pilotstudie (SIRTACE) van eerstelijns SIRT in één sessie (yttrium-90-resinemicrosferen) tegen TACE (elke 6 weken tot er op MRI geen aankleuring meer was of progressie optrad) bij irresectabel HCC, Child-Pugh tot B7, ECOG tot 2 en hooguit 5 leverlaesies (samen hooguit 20 cm) zonder extrahepatische ziekte; primair veiligheid en kwaliteit van leven (FACT-Hepatobiliary). <b>Resultaten:</b> 28 patiënten (BCLC A 32,1%, B 46,4%, C 21,4%): TACE gemiddeld 3,4 keer (mediaan 2; 15 patiënten) tegen één SIRT (13 patiënten). Na 12 weken geen significant verschil in kwaliteit van leven, hoewel de SIRT-groep bij aanvang slechter fysiek functioneerde. Beste objectieve respons (RECIST 1.0) 13,3% na TACE tegen 30,8% na SIRT, ziektecontrole 73,3% tegen 76,9%; in elke groep werden 2 patiënten gedownstaged naar transplantatie of RFA. <b>Kanttekening:</b> pilotstudie van 28 patiënten, niet gepowerd voor werkzaamheid, met een gemengde BCLC-populatie; overleving staat niet in het abstract.',
         en='<b>Design:</b> open-label, multicentre randomised pilot study (SIRTACE) of first-line single-session SIRT (yttrium-90 resin microspheres) versus TACE (every 6 weeks until no tumour enhancement on MRI or progression) in unresectable HCC, Child-Pugh up to B7, ECOG up to 2 and no more than 5 liver lesions (no more than 20 cm in total) without extrahepatic spread; primary endpoints safety and quality of life (FACT-Hepatobiliary). <b>Results:</b> 28 patients (BCLC A 32.1%, B 46.4%, C 21.4%): a mean of 3.4 TACE sessions (median 2; 15 patients) versus a single SIRT (13 patients). At week 12 no significant difference in quality of life, although the SIRT group had worse physical functioning at baseline. Best objective response (RECIST 1.0) 13.3% after TACE versus 30.8% after SIRT, disease control 73.3% versus 76.9%; in each group 2 patients were downstaged to transplantation or RFA. <b>Caveat:</b> pilot study of 28 patients, not powered for efficacy, with a mixed BCLC population; survival is not reported in the abstract.',
         vgl_nl='Kwaliteit van leven na 12 weken niet verschillend, met <span class="irplus">één SIRT-sessie tegen gemiddeld 3,4 TACE-sessies</span>; objectieve respons 30,8% tegen 13,3%, ziektecontrole 76,9% tegen 73,3%; geen overlevingsgegevens.',
         vgl_en='Quality of life at week 12 not different, with <span class="irplus">one SIRT session versus a mean of 3.4 TACE sessions</span>; objective response 30.8% versus 13.3%, disease control 76.9% versus 73.3%; no survival data.',
         pop={'nmax': 5, 'bewijs': ['Patients with unresectable HCC, Child-Pugh ≤B7, ECOG performance status ≤2 and ≤5 liver lesions (≤20 cm total maximum diameter) without extrahepatic spread'], 'door': DOOR}),
]

AFKORTINGEN = {}

# ---------------------------------------------------------------- tekstwijzigingen
# (pad, taal, oud fragment, nieuw fragment)
# pad = ('groep_vgl', groep-id, paar, sleutel) | ('res_noot',)
VERVANG = [
    # 1. intermediair, TACE tegen TARE, noot over de bewijskracht: twee pilot-RCT's erbij
    (('groep_vgl', 'intermediair', 'tace|tare', 'n'), 'nl',
     'Twee kleine gerandomiseerde fase 2-trials (72 en 45 patiënten); TRACE werd gestopt bij de interimanalyse.',
     'Twee kleine gerandomiseerde fase 2-trials (72 en 45 patiënten); TRACE werd gestopt bij de interimanalyse. Twee nog kleinere pilot-RCT\'s vonden geen verschil in overleving tegenover DEB-TACE (24 patiënten; Pitton et al., CVIR 2015) en in kwaliteit van leven tegenover TACE (28 patiënten; Kolligs et al., Liver Int 2015).'),
    (('groep_vgl', 'intermediair', 'tace|tare', 'n'), 'en',
     'Two small randomised phase 2 trials (72 and 45 patients); TRACE was stopped at the interim analysis.',
     'Two small randomised phase 2 trials (72 and 45 patients); TRACE was stopped at the interim analysis. Two even smaller pilot RCTs found no difference in survival against DEB-TACE (24 patients; Pitton et al., CVIR 2015) or in quality of life against TACE (28 patients; Kolligs et al., Liver Int 2015).'),
    # 2. intermediair, TACE tegen TARE, belasting: leverfalen in de pilot-RCT van Pitton
    (('groep_vgl', 'intermediair', 'tace|tare', 'b'), 'nl',
     'Ernstige bijwerkingen 39% tegen 53% (p=0,47; Dhondt et al., Radiology 2022);',
     'Ernstige bijwerkingen 39% tegen 53% (p=0,47; Dhondt et al., Radiology 2022); in een pilot-RCT was leverfalen de doodsoorzaak bij 4 van 12 patiënten na SIRT, tumorprogressie bij 4 van 12 na DEB-TACE (Pitton et al., CVIR 2015);'),
    (('groep_vgl', 'intermediair', 'tace|tare', 'b'), 'en',
     'Serious adverse events 39% versus 53% (p=0.47; Dhondt et al., Radiology 2022);',
     'Serious adverse events 39% versus 53% (p=0.47; Dhondt et al., Radiology 2022); in a pilot RCT liver failure was the cause of death in 4 of 12 patients after SIRT, tumour progression in 4 of 12 after DEB-TACE (Pitton et al., CVIR 2015);'),
    # 3. res_noot: aantallen van alle RCT's tegenover TACE
    (('res_noot',), 'nl',
     'De gerandomiseerde trials tegenover TACE zijn klein (72 en 45 patiënten)',
     'De gerandomiseerde trials tegenover TACE zijn klein (72, 45, 28 en 24 patiënten)'),
    (('res_noot',), 'en',
     'The randomised trials against TACE are small (72 and 45 patients)',
     'The randomised trials against TACE are small (72, 45, 28 and 24 patients)'),
]

# ---------------------------------------------------------------- gezien.json
# (doi, pmid, besluit, reden)
BESLUITEN = [
    # 2016
    ('10.3978/j.issn.2078-6891.2015.108', '27034796', 'afgewezen',
     'zwak bewijs: prognostische biomarker (NLR, PLR), retrospectief en overwegend levermetastasen (37 primair, 79 metastasen met bloedwaarden); geen HCC-specifieke TARE-uitkomst'),
    ('10.1007/s00330-016-4548-3', '27562480', 'gezien_archief',
     'aangepaste indirecte meta-analyse (14 studies tegen cTACE): 1-jaarsoverleving gunstiger voor DEB-TACE dan voor TARE (79% tegen 54,8%; OR 0,57), niet na 2 en 3 jaar; ongunstig voor TARE maar indirect en uit observationele studies, achterhaald door de directe RCT TRACE (Dhondt et al., Radiology 2022) en de pilot-RCT van Pitton et al. (opgenomen) op de pagina'),
    ('10.4254/wjh.v8.i18.770', '27366304', 'gezien_archief',
     'meta-analyse 10 studies (2 RCT) TARE tegen TACE: geen OS-verschil (HR 0,91), langere PFS na 1 jaar; Gogna et al. (Cancers 2026, 25 studies) op de pagina is groter en recenter met dezelfde conclusie'),
    ('10.3348/kjr.2016.17.4.472', '27390539', 'gezien_archief',
     'narratieve review over glasmicrosferen (opzet ten onrechte als rct gescreend); de pagina heeft al twee recentere overzichtsartikelen'),
    ('10.1111/liv.13220', '27514012', 'gezien_archief',
     'dosimetriecohort Rennes (85 patiënten met glasmicrosferen): respons 9,1% bij tumordosis onder 205 Gy tegen 89,7% vanaf 205 Gy; zelfde groep en waarschijnlijk deels zelfde patiënten als Garin et al. (J Nucl Med 2015, 41 met PVT); de gerandomiseerde DOSISPHERE-01 van dezelfde groep op de pagina bewijst de dosisafhankelijkheid sterker'),
    ('10.1159/000367766', '27493892', 'gezien_archief',
     'Aziatische consensus (APPLE 2014) over radiotherapie en SIRT zonder eigen data (opzet ten onrechte als rct gescreend); BCLC, EASL, AASLD en de Nederlandse richtlijn staan bij de richtlijnen'),
    ('10.20524/aog.2016.0092', '28042235', 'gezien_archief',
     'narratieve review over HCC-behandeling in het algemeen (opzet ten onrechte als rct gescreend); geen eigen getallen'),
    ('10.20892/j.issn.2095-3941.2016.0059', '28154776', 'gezien_archief',
     'narratieve review over portatrombus (opzet ten onrechte als rct gescreend); Fortuny et al. (Hepatology 2025) op de pagina dekt macrovasculaire invasie'),
    ('10.4329/wjr.v8.i5.449', '27247711', 'gezien_archief',
     'narratieve review over TARE (opzet ten onrechte als rct gescreend); de pagina heeft al twee recentere overzichtsartikelen'),
    ('10.18632/oncotarget.11644', '27579537', 'gezien_archief',
     'meta-analyse 21 enkelarmige studies: gepoolde 1-jaarsoverleving 63% bij intermediair en 37% bij PVT; enkelarmig en voor de fase 3-trials; PROACTIF (989) en Fortuny et al. (73 studies) op de pagina laten dit recenter zien'),
    ('10.2967/jnumed.116.173104', '27307346', 'afgewezen',
     'geen klinische uitkomst: overeenkomst tussen MAA-SPECT/CT en Y90-PET/CT-dosimetrie bij 25 patiënten'),
    ('10.1016/j.ejro.2016.08.002', '27622200', 'afgewezen',
     'geen behandeluitkomst: beeldvorming (dual-energy CT) voor responsbeoordeling na TARE bij 40 patiënten'),
    ('10.3747/co.23.2827', '27803608', 'gezien_archief',
     'prospectieve pilot sorafenib plus Y90 (40 ingesloten, 29 voltooid): mediane OS 12,4 maanden, één overlijden aan leverfalen; enkelarmig, SORAMIC (RCT) op de pagina beantwoordt de combinatievraag'),
    ('10.1200/jop.2016.017814', '28029300', 'afgewezen',
     'geen TARE-specifieke uitkomst: hospicegebruik bij HCC in SEER-Medicare, chemo- en radio-embolisatie samengenomen'),
    ('10.1371/journal.pone.0154986', '27149067', 'gezien_archief',
     'Koreaans IPW-cohort PVT (32 TARE tegen 31 sorafenib): geen verschil in OS (p=0,97 na IPW), minder graad 3 tot 4 bijwerkingen na TARE; klein, en SARAH en SIRveNIB op de pagina tonen hetzelfde gerandomiseerd'),
    ('10.1016/j.jvir.2015.12.633', None, 'afgewezen',
     'geen getallen: congresabstract (SIR 2016) TARE tegen DEB-TACE zonder abstracttekst in de bestanden; een volledige publicatie komt als eigen item'),
    # 2015
    ('10.5582/bst.2015.01089', '26559021', 'gezien_archief',
     'meta-analyse 8 studies (1499) TARE tegen TACE: langere OS (HR 0,74) en kortere opname na TARE; overwegend observationeel, Gogna et al. (Cancers 2026, 25 studies, 8146) op de pagina is groter en recenter en vond geen OS-verschil'),
    ('10.1002/lt.24169', '25981135', 'gezien_archief',
     'gepoolde analyse downstaging (13 studies, 950): succes 0,48, geen verschil TACE tegen TARE (p=0,51), recidief na transplantatie 0,16; MERITS-LT en het gewogen register van Kim et al. op de pagina laten downstaging met TARE beter zien'),
    ('10.1007/s00259-015-3210-7', '26455499', 'gezien_archief',
     'retrospectief, twee centra, PSM 24 tegen 24 bij PVT: SIRT langere OS dan sorafenib (aHR 0,40); de hypothese werd in SARAH en SIRveNIB (op de pagina) niet bevestigd. Mogelijk_zelfde_cohort_als DOSISPHERE-01: zelfde groep, ander (gerandomiseerd) cohort'),
    ('10.1111/liv.12750', '25443863', 'opgenomen',
     'gerandomiseerde pilotstudie SIRTACE (28): geen verschil in kwaliteit van leven na één SIRT tegen gemiddeld 3,4 TACE-sessies; respons 30,8% tegen 13,3%; RCT die nog niet op de pagina stond; latest, vgl_res en zin in vgl_sam (intermediair)'),
    ('10.4254/wjh.v7.i5.738', '25914774', 'gezien_archief',
     'narratieve review over TARE bij HCC (opzet ten onrechte als rct gescreend); de pagina heeft al twee recentere overzichtsartikelen'),
    ('10.4254/wjh.v7.i16.2009', '26261690', 'afgewezen',
     'buiten kaart: narratieve review over TACE (opzet ten onrechte als meta_rct gescreend)'),
    ('10.1186/s13046-015-0188-8', '26231929', 'afgewezen',
     'fantoomstudie: katheterontwerp in een in-vitromodel van de leverarterie'),
    ('10.4254/wjh.v7.i11.1553', '26085914', 'gezien_archief',
     'narratieve review over behandeling van HCC met portatrombus; Fortuny et al. (Hepatology 2025) op de pagina dekt macrovasculaire invasie'),
    ('10.1007/s00117-014-2708-5', '25519898', 'gezien_archief',
     'Duitstalige narratieve review over SIRT (opzet ten onrechte als rct gescreend); geen eigen getallen'),
    ('10.2217/fon.15.12', '25952780', 'gezien_archief',
     'narratieve review over glasmicrosferen (opzet ten onrechte als rct gescreend); de pagina heeft al twee recentere overzichtsartikelen'),
    ('10.1007/s11894-015-0442-4', '25869473', 'gezien_archief',
     'narratieve review over HCC-behandeling in het algemeen (opzet ten onrechte als rct gescreend); geen eigen getallen'),
    ('10.6004/jnccn.2015.0135', '26358794', 'uitgesteld',
     'SEER-Medicare 2004 tot 2009 (1528 intra-arteriële embolisaties): na propensity-weging slechtere OS na Y90 dan na TACE (aHR 1,39; 95%-BI 1,02 tot 1,90); ongunstig voor TARE en daarom serieus te nemen, maar het aantal Y90-patiënten staat niet in het abstract (mediane OS 9 maanden, 95%-BI 1 tot 41, wijst op een kleine groep); volledige tekst nodig voor de noemer'),
    ('10.1007/s12149-015-1052-9', '26692012', 'afgewezen',
     'geen klinische uitkomst: restactiviteit in vial en slangen bij 77 patiënten (HCC en metastasen)'),
    ('10.2967/jnumed.114.145177', '25678490', 'gezien_archief',
     'dosimetriecohort Rennes bij PVT (41): mediane OS 18 maanden, 18,2 tegen 4,3 maanden bij tumordosis vanaf of onder 205 Gy; enkelarmig, zelfde groep en waarschijnlijk deels zelfde patiënten als Garin et al. (Liver Int 2016); DOSISPHERE-01 op de pagina is het gerandomiseerde vervolg'),
    ('10.1016/j.jvir.2014.12.295', None, 'afgewezen',
     'geen getallen: congresabstract (SIR 2015) systematische review glas- tegen resinemicrosferen zonder abstracttekst in de bestanden'),
    ('10.5114/pg.2015.52470', '26516379', 'afgewezen',
     'buiten kaart: systematische review over sorafenib bij portatrombus, zonder TARE-uitkomsten (alleen lopende RCT genoemd)'),
    ('10.3748/wjg.v21.i27.8271', '26217079', 'afgewezen',
     'buiten kaart: review over SIRT bij niet-HCC-levertumoren'),
    ('10.1016/j.jvir.2015.03.009', '25937296', 'afgewezen',
     'geen behandeluitkomst: MRI-contrastmiddel (Gd-EOB-DTPA tegen gadobutrol) voor responsbeoordeling na TARE bij 50 patiënten'),
    ('10.1002/cncr.29275', '25847227', 'gezien_archief',
     'prospectief, één centrum, infiltratief HCC met PVT (30 behandeld): mediane OS 13 maanden, hepatobiliaire toxiciteit graad 2 of hoger 13%; klein en enkelarmig, Fortuny et al. (Hepatology 2025) en PROACTIF op de pagina dekken macrovasculaire invasie. Mogelijk_zelfde_cohort_als 10.1016/j.jvir.2009.10.013: zelfde centrum, ander (retrospectief, 1996 tot 2006) cohort'),
    # 2014
    ('10.3748/wjg.v20.i45.17206', '25493037', 'afgewezen',
     'geen TARE-specifieke uitkomst: meta-analyse cTACE tegen microsfeerembolisatie waarin Y90 (377) en DEB-TACE (224) zijn samengenomen'),
    ('10.1016/s0210-5705(14)70076-7', '25087719', 'gezien_archief',
     'Spaanstalige narratieve review over intra-arteriële technieken (opzet ten onrechte als meta_rct gescreend); geen eigen data'),
    ('10.1007/s00270-014-1012-0', '25373796', 'opgenomen',
     'gerandomiseerde pilotstudie SIRT tegen DEB-TACE (24): geen verschil in PFS, TTP of OS, leverfalen als doodsoorzaak bij 4 van 12 na SIRT; ongunstig veiligheidssignaal uit een RCT die nog niet op de pagina stond; latest, vgl_res en zinnen in vgl_sam (intermediair) en res_noot. Mogelijk_zelfde_cohort_als 10.1186/s12885-015-1480-x is een retrospectieve cTACE-tegen-DEB-TACE-studie van hetzelfde centrum, geen TARE en geen zelfde cohort'),
    ('10.1111/liv.12622', '24930619', 'gezien_archief',
     'zelfde cohort: geplande veiligheidsanalyse van de eerste 40 patiënten van SORAMIC (graad 3 of hoger 43 tegen 47 bijwerkingen); de hoofdpublicatie (Ricke et al., J Hepatol 2019, 424) staat op de pagina'),
    ('10.1097/01.tp.0000441090.39840.b0', '24503764', 'afgewezen',
     'geen TARE-specifieke uitkomst: multimodale behandeling met transplantatie-intentie (715), Y90 een van zes behandelingen'),
]


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for c in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        dd = (c.get('doi') or '').lower()
        if dd in want:
            t.setdefault(dd, (c.get('titel') or '').rstrip('.'))
    return t


def doel(c, taal, pad):
    if pad[0] == 'groep_vgl':
        _, gid, paar, sl = pad
        g = [x for x in c[taal]['res_groepen'] if x['id'] == gid][0]
        return g['vgl_sam'][paar], sl
    if pad[0] == 'res_noot':
        return c[taal], 'res_noot'
    raise ValueError(pad)


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal]['latest'].append([p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        if p['vgl_nl']:
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        if p.get('groep'):
            for taal in ('nl', 'en'):
                c[taal].setdefault('vgl_pop', {}).setdefault(norm(url), p['groep'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for pad, taal, oud, nieuw in VERVANG:
        obj, k = doel(c, taal, pad)
        cur = obj[k]
        if nieuw in cur:
            continue
        if cur.count(oud) != 1:
            sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        obj[k] = cur.replace(oud, nieuw, 1)
        wijz.append(f'{"/".join(pad)}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, pmid, besluit, reden in BESLUITEN:
        if doi.lower() in al:
            continue
        e = {'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
             'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            e['pmid'] = pmid
        g.append(e)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
