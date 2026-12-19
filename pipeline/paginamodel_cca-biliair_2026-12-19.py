#!/usr/bin/env python3
"""Inhaalslag paginamodel: cca-biliair (2026-12-19, werker 5). Herhaalbaar: zet velden op een vaste waarde.

Bronnen: abstracts in data/bronnen/abstracts.json en data/archief/screening/*.json; ESMO-richtlijn galwegcarcinoom
(Vogel et al., Ann Oncol, doi 10.1016/j.annonc.2022.10.506, UCL-kopie) en de Nederlandse module preoperatieve
galwegdrainage (richtlijnendatabase, 2024) nagelezen op 2026-12-19; Miller et al. (Endosc Int Open 2019) via PMC.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'cca-biliair'
DOOR = 'paginamodel 2026-12-19'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U_ESMO = 'https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers'
U_NCCN = 'https://www.nccn.org/guidelines/category_1'
U_NL = ('https://richtlijnendatabase.nl/richtlijn/galweg-_en_galblaascarcinoom_2024/behandeling_bij_rl_galweg-_en_'
        'galblaascarcinoom/overige_behandeling_-_galweg-_en_galblaascarcinoom/preoperatieve_galwegdrainage_bij_rl_'
        'galweg-_en_galblaascarcinoom.html')

# vergelijkende studies (sleutels)
YANG = 'pubmed.ncbi.nlm.nih.gov/29342492'
BALD = 'doi.org/10.3390/cancers16071372'
WMED = 'pubmed.ncbi.nlm.nih.gov/27082582'
COEL = 'doi.org/10.1016/s2468-1253(18)30234-6'
FU = 'doi.org/10.1007/s00261-019-02010-6'
RAMAI = 'doi.org/10.1055/a-2378-9533'
ALB = 'doi.org/10.1016/j.gie.2022.05.022'
BIAN = 'doi.org/10.3389/fonc.2023.1105728'
MOLL = 'doi.org/10.1016/j.clinsp.2022.100163'
BEYER = 'doi.org/10.3310/yymn9802'
GAO = 'doi.org/10.1016/j.gie.2020.12.016'
DHE = 'doi.org/10.1007/s00330-019-06374-7'
DHJ = 'doi.org/10.1016/j.jvir.2019.07.013'
KONG = 'link.springer.com/article/10.1007/s00464-021-08457-3'
SONG = 'doi.org/10.1007/s00464-022-09181-2'
HUCL = 'doi.org/10.1136/gutjnl-2023-329700'
SHEE = 'link.springer.com/article/10.1007/s00270-026-04461-z'
SCHM = 'doi.org/10.1055/a-2876-1567'
ZHOU = 'doi.org/10.1097/js9.0000000000003242'
CUI = 'doi.org/10.1186/s12876-024-03357-x'
HAJI = 'doi.org/10.1177/1553350620911291'
ANDR = 'doi.org/10.1016/j.ejrad.2021.109830'
KOM = 'doi.org/10.1016/j.surg.2016.08.008'
WLAP = 'doi.org/10.1089/lap.2021.0587'
MILL = 'doi.org/10.1055/a-0998-8129'
HAS = 'doi.org/10.1016/j.jvir.2016.11.038'

RFA = ['rfa+stent', 'stent']
ROUTE = ['drainage', 'endoscopisch']
VS = {
    YANG: (RFA, 'endoscopische RFA plus stent tegen stent alleen (RCT)'),
    BALD: (RFA, 'meta-analyse van RCTs: RFA plus stent tegen stent alleen'),
    WMED: (RFA, 'percutane intraductale RFA plus stent tegen stent alleen, gematcht'),
    RAMAI: (RFA, 'meta-analyse van RCTs: endoluminale RFA plus stent tegen stent alleen'),
    ALB: (RFA, 'RFA plus metalen stent tegen metalen stent alleen (RCT)'),
    BEYER: (RFA, 'HTA: endoscopische RFA plus stent tegen stent alleen'),
    GAO: (RFA, 'endoscopische RFA plus plastic stent tegen plastic stent alleen (RCT); automatisch als chirurgie herkend'),
    KONG: (RFA, 'percutane RFA plus stent tegen stent alleen, ongecorrigeerd'),
    SONG: (RFA, 'meta-analyse: RFA plus stent tegen stent alleen'),
    HUCL: (RFA, 'endoluminale RFA plus stent tegen stent alleen (RCT)'),
    ZHOU: (RFA, 'meta-analyse hilair CCA: RFA plus stent tegen stent alleen'),
    CUI: (RFA, 'percutane RFA plus metalen stent tegen stent alleen, propensity-gematcht'),
    ANDR: (RFA, 'endoluminale RFA plus metalen stent tegen stent alleen (RCT)'),
    COEL: (ROUTE, 'DRAINAGE: percutane tegen endoscopische drainage voor resectie (RCT)'),
    BIAN: (ROUTE, 'meta-analyse van RCTs: PTCD tegen ERCP; automatisch als combinatie herkend'),
    MOLL: (ROUTE, 'meta-analyse: PTBD tegen endoscopische drainage bij perihilair CCA'),
    SCHM: (ROUTE, 'PTBD tegen EUS-geleide drainage, propensity-gematcht'),
    HAJI: (ROUTE, 'meta-analyse: percutane tegen endoscopische drainage voor resectie; automatisch als chirurgie herkend'),
    KOM: (ROUTE, 'percutane tegen endoscopische drainage voor resectie, propensity-gematcht; automatisch als combinatie herkend'),
    WLAP: (ROUTE, 'meta-analyse: EUS-geleide drainage tegen PTCD na mislukte ERCP'),
    MILL: (ROUTE, 'meta-analyse van RCTs: EUS-geleide drainage tegen ERCP en tegen PTBD; paar met PTBD op deze pagina'),
    FU: ([], 'unilaterale tegen bilaterale percutane stent: techniekvariant, geen vergelijking tussen behandelingen'),
    DHE: ([], 'gecoverde tegen ongecoverde percutane stent: techniekvariant'),
    DHJ: ([], 'gecoverde tegen ongecoverde percutane stent: techniekvariant'),
    SHEE: ([], 'suprapapillaire tegen transpapillaire stentpositie: techniekvariant'),
    HAS: ([], 'percutane stent met jodium-125-zaadjes tegen stent alleen: stentvariant, als resultaatregel getoond'),
}
vc = laad('pipeline/vergelijkingen-correcties.json')
for kk, (vs, reden) in VS.items():
    vc['pubs'][kk] = {'vs': vs, 'reden': reden, 'door': DOOR}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- literatuur: auteurs en bewijsgegevens aanvullen (nagelezen in auteurs.json / abstract) ----------
for taal in (nl, en):
    for rij in taal['core'] + taal['latest']:
        s = sl(rij[2])
        if s == HAJI:
            rij[5] = 'Hajibandeh et al.'
        if s == MILL:
            rij[5] = 'Miller et al.'
        if s == KONG and rij[6] is None:
            rij[6] = {'d': 'retro', 'n': 277, 'cmp': 1, 't': 'C'}
        if s == WMED and rij[6] is None:
            rij[6] = {'d': 'retro', 'n': 36, 'cmp': 1}

# ---------- richtlijnen ----------
for taal, txt in ((nl, '<b>Bron:</b> de ESMO-richtlijn voor galwegcarcinoom (Vogel et al., Annals of Oncology). <b>Standpunt:</b> percutane transhepatische drainage wordt aanbevolen als endoscopische toegang niet mogelijk is; bij een levensverwachting boven 3 maanden heeft een metalen stent de voorkeur. Fotodynamische therapie en intraductale RFA gelden als experimenteel en horen bij perihilair cholangiocarcinoom alleen in studieverband. <b>Betekenis:</b> plaatst de percutane route na endoscopie en endobiliaire RFA in studieverband.'),
                  (en, '<b>Source:</b> the ESMO guideline for biliary tract cancer (Vogel et al., Annals of Oncology). <b>Position:</b> percutaneous transhepatic drainage is recommended when endoscopic access is not possible; with a life expectancy above 3 months a metal stent is preferred. Photodynamic therapy and intraductal RFA are considered investigational and, in perihilar cholangiocarcinoma, belong in clinical trials only. <b>Significance:</b> places the percutaneous route after endoscopy and endobiliary RFA within trials.')):
    for g in taal['guides']:
        if g[2] == U_ESMO:
            g[3] = txt

G_NL = {
    'nl': ['Richtlijn Galweg- en galblaascarcinoom (2024) - Preoperatieve galwegdrainage', 'Richtlijnendatabase (NL) · 2024', U_NL,
           '<b>Bron:</b> de Nederlandse richtlijn Galweg- en galblaascarcinoom (2024), module preoperatieve galwegdrainage. <b>Standpunt:</b> overweeg de endoscopische benadering als eerste keus, afhankelijk van beschikbaarheid en expertise; is die niet succesvol, dan is de percutane benadering te overwegen. <b>Betekenis:</b> nationale referentie voor de keuze van de drainageroute.', 202410],
    'en': ['Dutch guideline Biliary tract and gallbladder cancer (2024) - Preoperative biliary drainage', 'Richtlijnendatabase (NL) · 2024', U_NL,
           '<b>Source:</b> the Dutch guideline on biliary tract and gallbladder cancer (2024), module on preoperative biliary drainage. <b>Position:</b> consider the endoscopic approach as first choice, depending on availability and expertise; if it is not successful, the percutaneous approach can be considered. <b>Significance:</b> national reference for the choice of drainage route.', 202410],
}
for lang, taal in (('nl', nl), ('en', en)):
    taal['guides'] = [g for g in taal['guides'] if g[2] != U_NL]
    i = [g[2] for g in taal['guides']].index(U_NCCN) + 1
    taal['guides'].insert(i, G_NL[lang])

nl['gl_kort'] = {
    U_ESMO: 'Percutane transhepatische drainage wordt aanbevolen als endoscopische toegang niet mogelijk is [IV, A]; bij een levensverwachting boven 3 maanden heeft een metalen stent de voorkeur [IV, B]. Fotodynamische therapie en intraductale RFA zijn experimenteel en horen bij perihilair cholangiocarcinoom alleen in studieverband [II, D].',
    U_NL: 'Overweeg endoscopische drainage als eerste keus, afhankelijk van beschikbaarheid en expertise; is die niet succesvol, dan is percutane drainage te overwegen. Bij een (vermoedelijk) resectabele tumor eerst overleggen welke galwegen worden gedraineerd. De module gaat over drainage vóór resectie en noemt endobiliaire RFA niet.',
}
en['gl_kort'] = {
    U_ESMO: 'Percutaneous transhepatic drainage is recommended when endoscopic access is not possible [IV, A]; with a life expectancy above 3 months a metal stent is preferred [IV, B]. Photodynamic therapy and intraductal RFA are investigational and, in perihilar cholangiocarcinoma, belong in clinical trials only [II, D].',
    U_NL: 'Consider endoscopic drainage as first choice, depending on availability and expertise; if it is not successful, percutaneous drainage can be considered. For a (suspected) resectable tumour, agree beforehand which ducts to drain. The module covers drainage before resection and does not mention endobiliary RFA.',
}

c['pos'][KID]['nl']['g'] = 'ESMO beveelt percutane drainage aan als endoscopische toegang niet mogelijk is en noemt intraductale RFA experimenteel; de Nederlandse richtlijn kiest endoscopische drainage als eerste keus en percutane drainage als die niet lukt.'
c['pos'][KID]['en']['g'] = 'ESMO recommends percutaneous drainage when endoscopic access is not possible and calls intraductal RFA investigational; the Dutch guideline chooses endoscopic drainage first and percutaneous drainage when it fails.'
c['pos'][KID]['nl']['l'] = ''
c['pos'][KID]['en']['l'] = ''

# ---------- kop ----------
nl.update({
    'lay': 2,
    'naam_kort': 'Endobiliaire RFA',
    'grade': "Bewijs: RCT's en meta-analyses van RCT's voor endobiliaire RFA (tegenstrijdig) en voor de drainageroute (kleine trials); bij palliatieve hilaire drainage vooral niet-gerandomiseerde studies",
    'date': 'Herzien: 19 dec 2026 · v2.0',
    'bl': "Percutane galwegdrainage heft een maligne galwegobstructie bij cholangiocarcinoom op wanneer endoscopische drainage niet lukt of niet volstaat, vooral bij hoge (hilaire) obstructie.\n\n"
          "In een meta-analyse van zes RCT's slaagde percutane drainage technisch vaker dan ERCP (Bian et al., Front Oncol 2023). Vóór resectie van perihilair cholangiocarcinoom werd de gerandomiseerde DRAINAGE-trial echter gestopt wegens meer sterfte na percutane drainage (Coelen et al., Lancet Gastroenterol Hepatol 2018). "
          "Na mislukte ERCP gaf EUS-geleide drainage minder complicaties (J Laparoendosc Adv Surg Tech 2022). "
          "Endobiliaire RFA bovenop een stent verbeterde de overleving in de grootste meta-analyse van RCT's (Ramai et al., Endoscopy 2024), maar niet in de RCT van Hucl et al. (Gut 2023); ESMO noemt de techniek experimenteel.",
    'res_noot': "Het bewijs over de drainageroute komt uit kleine RCT's en overwegend niet-gerandomiseerde studies; de gerandomiseerde vergelijking bij hilaire obstructie (TESLA) loopt. Voor endobiliaire RFA spreken de RCT's elkaar tegen.",
    'nl_regel': f'<b>In Nederland</b> De <a href="{U_NL}" target="_blank" rel="noopener">richtlijn Galweg- en galblaascarcinoom (2024)</a> adviseert vóór resectie endoscopische drainage als eerste keus en percutane drainage als de endoscopische benadering niet lukt.',
})
en.update({
    'lay': 2,
    'naam_kort': 'Endobiliary RFA',
    'grade': 'Evidence: RCTs and meta-analyses of RCTs for endobiliary RFA (conflicting) and for the drainage route (small trials); for palliative hilar drainage mainly non-randomised studies',
    'date': 'Reviewed: 19 Dec 2026 · v2.0',
    'bl': 'Percutaneous biliary drainage relieves malignant biliary obstruction in cholangiocarcinoma when endoscopic drainage fails or is insufficient, especially in high (hilar) obstruction.\n\n'
          'In a meta-analysis of six RCTs, percutaneous drainage was technically successful more often than ERCP (Bian et al., Front Oncol 2023). Before resection of perihilar cholangiocarcinoma, however, the randomised DRAINAGE trial was stopped because of higher mortality after percutaneous drainage (Coelen et al., Lancet Gastroenterol Hepatol 2018). '
          'After failed ERCP, EUS-guided drainage gave fewer complications (J Laparoendosc Adv Surg Tech 2022). '
          'Endobiliary RFA on top of a stent improved survival in the largest meta-analysis of RCTs (Ramai et al., Endoscopy 2024), but not in the RCT by Hucl et al. (Gut 2023); ESMO calls the technique investigational.',
    'res_noot': 'Evidence on the drainage route comes from small RCTs and mostly non-randomised studies; the randomised comparison in hilar obstruction (TESLA) is ongoing. For endobiliary RFA the RCTs contradict each other.',
    'nl_regel': f'<b>In the Netherlands</b> The <a href="{U_NL}" target="_blank" rel="noopener">guideline on biliary tract and gallbladder cancer (2024)</a> advises endoscopic drainage as first choice before resection and percutaneous drainage when the endoscopic approach fails.',
})

# ---------- geschikt / minder geschikt ----------
nl['crit'] = [
    'Maligne galwegobstructie (geelzucht, cholangitis) bij cholangiocarcinoom, wanneer endoscopische drainage niet lukt of niet volstaat (ESMO; NL-richtlijn 2024).',
    'Hoge (hilaire) obstructie: bij palliatief perihilair cholangiocarcinoom vaker klinisch succes en minder cholangitis na percutane drainage (Moll et al., Clinics 2023).',
    'Levensverwachting boven 3 maanden: een metalen stent heeft de voorkeur (ESMO).',
]
en['crit'] = [
    'Malignant biliary obstruction (jaundice, cholangitis) in cholangiocarcinoma, when endoscopic drainage fails or is insufficient (ESMO; Dutch guideline 2024).',
    'High (hilar) obstruction: in palliative perihilar cholangiocarcinoma more clinical success and less cholangitis after percutaneous drainage (Moll et al., Clinics 2023).',
    'Life expectancy above 3 months: a metal stent is preferred (ESMO).',
]
nl['lim'] = [
    'Resectabel perihilair cholangiocarcinoom: endoscopische drainage eerst; in DRAINAGE meer sterfte na percutane drainage (41% versus 11%; Coelen et al., Lancet Gastroenterol Hepatol 2018).',
    'Distale obstructie na mislukte ERCP: EUS-geleide drainage gaf minder complicaties en reïnterventies (J Laparoendosc Adv Surg Tech 2022; Schmitz et al., Endoscopy 2026).',
    'Endobiliaire RFA buiten studieverband: ESMO noemt de techniek experimenteel, en in de RCT van Hucl et al. (Gut 2023) gaf ze geen overlevingswinst.',
]
en['lim'] = [
    'Resectable perihilar cholangiocarcinoma: endoscopic drainage first; in DRAINAGE higher mortality after percutaneous drainage (41% versus 11%; Coelen et al., Lancet Gastroenterol Hepatol 2018).',
    'Distal obstruction after failed ERCP: EUS-guided drainage gave fewer complications and reinterventions (J Laparoendosc Adv Surg Tech 2022; Schmitz et al., Endoscopy 2026).',
    'Endobiliary RFA outside trials: ESMO calls the technique investigational, and in the RCT by Hucl et al. (Gut 2023) it gave no survival benefit.',
]

# ---------- alternatieven ----------
nl['alts'] = [
    ['Endoscopische drainage (ERCP of EUS-geleid)', 'Eerste keus volgens de Nederlandse richtlijn, met plastic of metalen stents. Na mislukte ERCP is EUS-geleide drainage, vooral bij distale obstructie, een alternatief voor de percutane route.'],
    ['Fotodynamische therapie', 'Endoscopische lokale behandeling van de tumor in de galweg; volgens ESMO experimenteel en alleen in studieverband.'],
    ['Systemische therapie', 'Gemcitabine-cisplatine met durvalumab (TOPAZ-1) als basisbehandeling; drainage maakt dit mogelijk.'],
    ['Chirurgie of levertransplantatie', 'Curatieve opties bij geselecteerde, resectabele of protocollaire perihilaire tumoren.'],
]
en['alts'] = [
    ['Endoscopic drainage (ERCP or EUS-guided)', 'First choice according to the Dutch guideline, with plastic or metal stents. After failed ERCP, EUS-guided drainage, especially in distal obstruction, is an alternative to the percutaneous route.'],
    ['Photodynamic therapy', 'Endoscopic local treatment of the tumour in the bile duct; investigational according to ESMO and for trials only.'],
    ['Systemic therapy', 'Gemcitabine-cisplatin with durvalumab (TOPAZ-1) as base treatment; drainage makes this possible.'],
    ['Surgery or liver transplantation', 'Curative options in selected, resectable or protocol-based perihilar tumours.'],
]

# ---------- resultaten (platte lijst, geen vergelijkingen) ----------
nl['results'] = [
    '<b>Percutane drainage</b>: technisch succes <b>100%</b> en klinisch succes 81,6% bij 175 patiënten, met betere kwaliteit van leven na 1 maand; complicaties bij 50%, meestal lekkage langs de katheter (Sahoo et al., Abdom Radiol 2025).',
    '<b>Primaire percutane metalen stent zonder externe drain</b> bij hilaire obstructie: ernstige drainagecomplicaties binnen 90 dagen bij <b>17,9%</b>, geen cholangitis na de eerste drainage, en 62,7% startte systemische therapie (TESLA fase II; Franssen et al., JHEP Rep 2025).',
    '<b>Endobiliaire RFA</b> is herhaalbaar: in een percutane serie van 150 patiënten kreeg 42% twee of drie sessies; mediane stent-doorgankelijkheid 11,2 maanden (Kong et al., Surg Endosc 2021).',
    '<b>Stenttechniek</b>: gecoverde stents gaven in twee RCT\'s geen langere doorgankelijkheid of overleving dan ongecoverde (Eur Radiol 2019; J Vasc Interv Radiol 2019); unilateraal en bilateraal stenten gaven vergelijkbare overleving (Fu et al., Abdom Radiol 2019).',
    '<b>Diagnostiek</b>: percutane cholangioscopie had een negatief voorspellende waarde van <b>52,6%</b>; een normaal ogende galweg sluit maligniteit niet uit (Gonçalves et al., CVIR Oncology 2026).',
]
en['results'] = [
    '<b>Percutaneous drainage</b>: technical success <b>100%</b> and clinical success 81.6% in 175 patients, with better quality of life at 1 month; complications in 50%, mostly leakage along the catheter (Sahoo et al., Abdom Radiol 2025).',
    '<b>Primary percutaneous metal stent without external drain</b> in hilar obstruction: severe drainage-related complications within 90 days in <b>17.9%</b>, no cholangitis after the first drainage, and 62.7% started systemic therapy (TESLA phase II; Franssen et al., JHEP Rep 2025).',
    '<b>Endobiliary RFA</b> is repeatable: in a percutaneous series of 150 patients 42% had two or three sessions; median stent patency 11.2 months (Kong et al., Surg Endosc 2021).',
    '<b>Stent technique</b>: covered stents gave no longer patency or survival than uncovered stents in two RCTs (Eur Radiol 2019; J Vasc Interv Radiol 2019); unilateral and bilateral stenting gave similar survival (Fu et al., Abdom Radiol 2019).',
    '<b>Diagnosis</b>: percutaneous cholangioscopy had a negative predictive value of <b>52.6%</b>; a normal-looking bile duct does not exclude malignancy (Gonçalves et al., CVIR Oncology 2026).',
]

# ---------- kracht van IR ----------
nl['sterk'] = {
    'punten': [
        "<b>Lukt vaker dan ERCP, met minder pancreatitis</b>: in een meta-analyse van zes RCT's (407 patiënten) was de technische slaagkans van ERCP lager dan van percutane drainage (OR 0,31) en kwam pancreatitis vaker voor na ERCP (OR 5,29) (Bian et al., Front Oncol 2023).",
        '<b>Minder cholangitis bij palliatief perihilair cholangiocarcinoom</b>: na percutane drainage 19 procentpunten vaker klinisch succes en 8 procentpunten minder cholangitis dan na endoscopische drainage, in een meta-analyse van overwegend niet-gerandomiseerde studies (Moll et al., Clinics 2023).',
        '<b class="kant">Kanttekening</b>: na mislukte ERCP gaf EUS-geleide drainage minder complicaties dan percutane drainage (OR 0,33; J Laparoendosc Adv Surg Tech 2022) en minder reïnterventies binnen 30 dagen (0,03 tegen 0,31; Schmitz et al., Endoscopy 2026).',
    ],
    'bronnen': [
        {'t': 'Bian et al., Front Oncol 2023', 'u': 'https://doi.org/10.3389/fonc.2023.1105728'},
        {'t': 'Moll et al., Clinics 2023', 'u': 'https://doi.org/10.1016/j.clinsp.2022.100163'},
        {'t': 'Wang et al., J Laparoendosc Adv Surg Tech 2022', 'u': 'https://doi.org/10.1089/lap.2021.0587'},
        {'t': 'Schmitz et al., Endoscopy 2026', 'u': 'https://doi.org/10.1055/a-2876-1567'},
    ],
    'kort': [
        ['Vaker technisch geslaagd', 'ERCP slaagde minder vaak dan percutane drainage (OR 0,31)'],
        ['Minder pancreatitis', 'OR 5,29 voor pancreatitis na ERCP tegenover percutane drainage'],
        ['Minder cholangitis', '8 procentpunten minder dan endoscopisch bij palliatief perihilair CCA'],
    ],
}
en['sterk'] = {
    'punten': [
        '<b>Succeeds more often than ERCP, with less pancreatitis</b>: in a meta-analysis of six RCTs (407 patients) the technical success of ERCP was lower than that of percutaneous drainage (OR 0.31) and pancreatitis was more frequent after ERCP (OR 5.29) (Bian et al., Front Oncol 2023).',
        '<b>Less cholangitis in palliative perihilar cholangiocarcinoma</b>: after percutaneous drainage 19 percentage points more clinical success and 8 percentage points less cholangitis than after endoscopic drainage, in a meta-analysis of mostly non-randomised studies (Moll et al., Clinics 2023).',
        '<b class="kant">Caveat</b>: after failed ERCP, EUS-guided drainage gave fewer complications than percutaneous drainage (OR 0.33; J Laparoendosc Adv Surg Tech 2022) and fewer reinterventions within 30 days (0.03 versus 0.31; Schmitz et al., Endoscopy 2026).',
    ],
    'bronnen': nl['sterk']['bronnen'],
    'kort': [
        ['More often technically successful', 'ERCP succeeded less often than percutaneous drainage (OR 0.31)'],
        ['Less pancreatitis', 'OR 5.29 for pancreatitis after ERCP versus percutaneous drainage'],
        ['Less cholangitis', '8 percentage points less than endoscopic in palliative perihilar CCA'],
    ],
}

# ---------- vergelijkingen ----------
K_RFA = 'ablatie+stent|stent'
K_ROUTE = 'drainage|endoscopisch'
nl['vgl_sam'] = {
    K_ROUTE: "In een meta-analyse van zes RCT's slaagde percutane drainage technisch vaker dan ERCP, met minder pancreatitis (Bian et al., Front Oncol 2023). Vóór resectie van perihilair cholangiocarcinoom werd DRAINAGE gestopt wegens meer sterfte na percutane drainage (41% versus 11%; Coelen et al.). Na mislukte ERCP gaf EUS-geleide drainage minder complicaties en reïnterventies (Schmitz et al., Endoscopy 2026).",
    K_RFA: "De grootste meta-analyse van RCT's toonde een betere overleving op 6 maanden (RR 0,84) zonder langere doorgankelijkheid (Ramai et al., Endoscopy 2024). Met plastic stents verlengde RFA de overleving (14,3 versus 9,2 maanden; Gao et al.), maar twee RCT's met metalen stents vonden geen winst (Albers et al.; Hucl et al., Gut 2023).",
}
en['vgl_sam'] = {
    K_ROUTE: 'In a meta-analysis of six RCTs percutaneous drainage was technically successful more often than ERCP, with less pancreatitis (Bian et al., Front Oncol 2023). Before resection of perihilar cholangiocarcinoma DRAINAGE was stopped for higher mortality after percutaneous drainage (41% versus 11%; Coelen et al.). After failed ERCP, EUS-guided drainage gave fewer complications and reinterventions (Schmitz et al., Endoscopy 2026).',
    K_RFA: 'The largest meta-analysis of RCTs showed better survival at 6 months (RR 0.84) without longer patency (Ramai et al., Endoscopy 2024). With plastic stents RFA prolonged survival (14.3 versus 9.2 months; Gao et al.), but two RCTs with metal stents found no benefit (Albers et al.; Hucl et al., Gut 2023).',
}

nl['vgl_res'] = {
    COEL: 'Vroegtijdig gestopt: sterfte 41% na percutane tegen 11% na endoscopische drainage (p=0,03); ernstige complicaties gelijk (63% tegen 67%); <span class="irplus">extra drainage nodig bij 4% tegen 56%</span>.',
    BIAN: '<span class="irplus">Technisch succes vaker na percutane drainage</span> (OR voor ERCP 0,31) en minder pancreatitis (OR voor ERCP 5,29); klinische effectiviteit, cholangitis en bloeding gelijk.',
    MOLL: 'Palliatief: <span class="irplus">vaker klinisch succes en minder cholangitis na PTBD</span>. Resectabel: minder complicaties na PTBD, maar kortere opname na endoscopische drainage. Overwegend niet-gerandomiseerd.',
    SCHM: 'Distale obstructie na mislukte ERCP: technisch succes 91,2% na PTBD tegen 97,1% na EUS-geleide drainage, klinisch succes 55,9% tegen 73,5%, meer reïnterventies binnen 30 dagen; overleving gelijk.',
    WLAP: 'Na mislukte ERCP meer complicaties na PTCD (OR voor EUS-geleide drainage 0,33) en minder klinisch succes (OR 2,11 voor EUS); technisch succes gelijk.',
    MILL: 'Na mislukte ERCP minder stent- of katheterdisfunctie met EUS-geleide drainage dan met PTBD (RR 0,37); geen verschil in technisch of klinisch succes. Drie kleine RCT\'s.',
    HAJI: 'Vóór resectie, observationeel: <span class="irplus">minder complicaties en cholangitis na percutane drainage</span>, maar meer entmetastasen (OR 0,46 voor endoscopisch) en een slechtere 5-jaarsoverleving.',
    KOM: 'Vóór resectie, gematcht (71 paren): kortere overleving (p=0,018) en meer entmetastasen (p=0,005) na percutane drainage; recidief elders gelijk.',
    RAMAI: 'Negen RCT\'s: <span class="irplus">overleving op 6 maanden beter met RFA</span> (RR 0,84; p=0,01); doorgankelijkheid op 3 maanden gelijk (RR 1,01); cholecystitis 5,1% tegen 0,3%.',
    BALD: 'Vijf RCT\'s bij cholangiocarcinoom: <span class="irplus">langere doorgankelijkheid met RFA</span> (HR 0,64; p=0,01); overleving niet significant verschillend (HR 0,62; p=0,09).',
    GAO: 'Plastic stents, zonder systemische therapie: <span class="irplus">mediane overleving 14,3 tegen 9,2 maanden</span> (HR 0,488); doorgankelijkheid gelijk; acute cholecystitis 9 tegen 0.',
    HUCL: 'Gestopt wegens futiliteit: bij cholangiocarcinoom mediane overleving 10,5 tegen 10,6 maanden (p=0,58); doorgankelijkheid en kwaliteit van leven gelijk.',
    ALB: 'Metalen stents: doorgankelijkheid na 6 maanden 33,3% met RFA tegen 52,4% zonder (p=0,6); overleving gelijk (HR 0,72; p=0,389).',
    ANDR: 'Geen overlevingswinst (mediaan 5,2 tegen 6,8 maanden; p=0,495); langere doorgankelijkheid alleen in de subgroep cholangiocarcinoom (9,6 tegen 4,5 maanden; p=0,029).',
    YANG: 'Extrahepatisch cholangiocarcinoom zonder Bismuth III en IV: <span class="irplus">gemiddelde overleving 13,2 tegen 8,3 maanden</span> (p<0,001); doorgankelijkheid 6,8 tegen 3,4 maanden.',
    ZHOU: 'Hilair cholangiocarcinoom, RCT\'s en cohorten samen: <span class="irplus">betere overleving (HR 0,74) en doorgankelijkheid (HR 0,77)</span>, complicaties gelijk.',
    SONG: '19 studies, ook niet-gerandomiseerd: betere overleving met RFA (HR 0,55), met vergelijkbare complicaties.',
    BEYER: 'Vier gepoolde studies: HR voor sterfte 0,34; <span class="irplus">kosten per gewonnen QALY onder de Britse drempel</span>; van vóór de negatieve RCT\'s.',
    CUI: 'Percutaan, gematcht (54 paren): <span class="irplus">primaire doorgankelijkheid 8,5 tegen 5,1 maanden</span> en overleving 8,0 tegen 4,0 maanden; complicaties vergelijkbaar. Retrospectief.',
    WMED: 'Percutaan, 18 tegen 18 patiënten: doorgankelijkheid 5,8 tegen 4,5 maanden (p=0,03); overleving gelijk (6,1 tegen 5,8 maanden; p=0,45).',
    KONG: 'Percutaan, ongecorrigeerd (150 tegen 127): mediane doorgankelijkheid na ablatie 11,2 maanden; complicaties bij 75,3%, geen ernstige.',
}
en['vgl_res'] = {
    COEL: 'Stopped early: mortality 41% after percutaneous versus 11% after endoscopic drainage (p=0.03); severe complications similar (63% versus 67%); <span class="irplus">additional drainage needed in 4% versus 56%</span>.',
    BIAN: '<span class="irplus">Technical success more often after percutaneous drainage</span> (OR for ERCP 0.31) and less pancreatitis (OR for ERCP 5.29); clinical efficacy, cholangitis and bleeding similar.',
    MOLL: 'Palliative: <span class="irplus">more clinical success and less cholangitis after PTBD</span>. Resectable: fewer complications after PTBD, but shorter stay after endoscopic drainage. Mostly non-randomised.',
    SCHM: 'Distal obstruction after failed ERCP: technical success 91.2% after PTBD versus 97.1% after EUS-guided drainage, clinical success 55.9% versus 73.5%, more reinterventions within 30 days; survival similar.',
    WLAP: 'After failed ERCP more complications after PTCD (OR for EUS-guided drainage 0.33) and less clinical success (OR 2.11 for EUS); technical success similar.',
    MILL: 'After failed ERCP less stent or catheter dysfunction with EUS-guided drainage than with PTBD (RR 0.37); no difference in technical or clinical success. Three small RCTs.',
    HAJI: 'Before resection, observational: <span class="irplus">fewer complications and less cholangitis after percutaneous drainage</span>, but more seeding metastasis (OR 0.46 for endoscopic) and worse 5-year survival.',
    KOM: 'Before resection, matched (71 pairs): shorter survival (p=0.018) and more seeding metastasis (p=0.005) after percutaneous drainage; recurrence elsewhere similar.',
    RAMAI: 'Nine RCTs: <span class="irplus">better survival at 6 months with RFA</span> (RR 0.84; p=0.01); patency at 3 months similar (RR 1.01); cholecystitis 5.1% versus 0.3%.',
    BALD: 'Five RCTs in cholangiocarcinoma: <span class="irplus">longer patency with RFA</span> (HR 0.64; p=0.01); survival not significantly different (HR 0.62; p=0.09).',
    GAO: 'Plastic stents, without systemic therapy: <span class="irplus">median survival 14.3 versus 9.2 months</span> (HR 0.488); patency similar; acute cholecystitis 9 versus 0.',
    HUCL: 'Stopped for futility: in cholangiocarcinoma median survival 10.5 versus 10.6 months (p=0.58); patency and quality of life similar.',
    ALB: 'Metal stents: patency at 6 months 33.3% with RFA versus 52.4% without (p=0.6); survival similar (HR 0.72; p=0.389).',
    ANDR: 'No survival benefit (median 5.2 versus 6.8 months; p=0.495); longer patency only in the cholangiocarcinoma subgroup (9.6 versus 4.5 months; p=0.029).',
    YANG: 'Extrahepatic cholangiocarcinoma excluding Bismuth III and IV: <span class="irplus">mean survival 13.2 versus 8.3 months</span> (p<0.001); patency 6.8 versus 3.4 months.',
    ZHOU: 'Hilar cholangiocarcinoma, RCTs and cohorts combined: <span class="irplus">better survival (HR 0.74) and patency (HR 0.77)</span>, complications similar.',
    SONG: '19 studies, including non-randomised: better survival with RFA (HR 0.55), with comparable complications.',
    BEYER: 'Four pooled studies: HR for mortality 0.34; <span class="irplus">cost per QALY gained below the UK threshold</span>; predates the negative RCTs.',
    CUI: 'Percutaneous, matched (54 pairs): <span class="irplus">primary patency 8.5 versus 5.1 months</span> and survival 8.0 versus 4.0 months; complications comparable. Retrospective.',
    WMED: 'Percutaneous, 18 versus 18 patients: patency 5.8 versus 4.5 months (p=0.03); survival similar (6.1 versus 5.8 months; p=0.45).',
    KONG: 'Percutaneous, unadjusted (150 versus 127): median patency after ablation 11.2 months; complications in 75.3%, none severe.',
}

nl['res_groepen'] = [
    {'id': 'pall', 'titel': 'Palliatieve drainage', 'regels': [
        {'m': 'Klinisch succes van percutane drainage', 'g': '81,6%', 'b': 'Technisch succes 100%, 175 patiënten; complicaties 50%, meestal lekkage (Sahoo et al., Abdom Radiol 2025)'},
        {'m': 'Primaire metalen stent zonder drain: ernstige complicaties', 'g': '17,9%', 'b': 'Binnen 90 dagen, hilaire obstructie, geen cholangitis na de eerste drainage (TESLA fase II; Franssen et al., JHEP Rep 2025)'},
        {'m': 'Start van systemische therapie na drainage', 'g': '62,7%', 'b': '42 van 67 patiënten (Franssen et al., JHEP Rep 2025)'},
    ], 'vgl_sam': {K_ROUTE: {
        'k': 'Percutane drainage slaagt vaker dan ERCP, maar na mislukte ERCP scoort EUS-geleide drainage beter.',
        'o': 'Geen verschil in overleving tussen percutane en EUS-geleide drainage bij distale obstructie (Schmitz et al., Endoscopy 2026).',
        'h': 'Na mislukte ERCP meer stent- of katheterdisfunctie na PTBD (RR 0,37 voor EUS; Miller et al., Endosc Int Open 2019) en meer reïnterventies binnen 30 dagen: 0,31 tegen 0,03 (Schmitz et al., Endoscopy 2026).',
        'b': 'Tegen ERCP <span class="irplus">vaker technisch succes (OR 0,31 voor ERCP) en minder pancreatitis (OR 5,29 voor ERCP)</span> (Bian et al., Front Oncol 2023); bij palliatief perihilair CCA minder cholangitis (Moll et al., Clinics 2023). Tegen EUS-geleide drainage meer complicaties (OR 0,33 voor EUS; J Laparoendosc Adv Surg Tech 2022).',
        'n': 'Kleine RCT\'s en meta-analyses van overwegend niet-gerandomiseerde studies; distale en hilaire obstructie zijn vaak niet gescheiden. De RCT bij hilaire obstructie (TESLA) loopt.'}}},
    {'id': 'preop', 'titel': 'Drainage vóór resectie', 'regels': [
        {'m': 'Sterfte na percutane drainage', 'g': '41%', 'b': 'Tegen 11% na endoscopische drainage; trial gestopt (DRAINAGE; Coelen et al., Lancet Gastroenterol Hepatol 2018)'},
    ], 'vgl_sam': {K_ROUTE: {
        'k': 'In de enige RCT meer sterfte na percutane drainage; endoscopische drainage moest wel vaker worden aangevuld.',
        'o': 'Sterfte 41% tegen 11% (p=0,03; Coelen et al., Lancet Gastroenterol Hepatol 2018). Gematcht cohort: kortere overleving na resectie en meer entmetastasen na percutane drainage (p=0,018 en p=0,005; Komaya et al., Surgery 2017).',
        'h': '<span class="irplus">Extra drainage na endoscopische drainage bij 56%, tegen 4% na percutane drainage</span> (Coelen et al., Lancet Gastroenterol Hepatol 2018).',
        'b': 'Ernstige complicaties vóór de operatie gelijk: 63% tegen 67% (Coelen et al.). Observationeel na endoscopische drainage meer complicaties (OR 2,24) en cholangitis (OR 4,58), maar na percutane drainage meer entmetastasen (OR 0,46 voor endoscopisch) (Hajibandeh et al., Surg Innov 2020).',
        'n': 'Eén kleine RCT (54 patiënten). De meta-analyse bevat alleen observationele studies, met verder gevorderde tumoren in de percutane groep.'}}},
    {'id': 'rfa', 'titel': 'Endobiliaire RFA', 'regels': [
        {'m': 'Mediane stent-doorgankelijkheid na percutane RFA', 'g': '11,2 maanden', 'b': '150 patiënten, 42% twee of drie sessies; complicaties 75,3%, geen ernstige (Kong et al., Surg Endosc 2021)'},
        {'m': 'Cholecystitis na RFA', 'g': '5,1%', 'b': 'Tegen 0,3% zonder RFA; meta-analyse van negen RCT\'s (Ramai et al., Endoscopy 2024)'},
    ], 'vgl_sam': {K_RFA: {
        'k': 'Tegenstrijdig: betere overleving in meta-analyses van RCT\'s, geen winst in twee RCT\'s met metalen stents.',
        'o': 'Overleving op 6 maanden beter (RR 0,84; Ramai et al., Endoscopy 2024); mediaan 14,3 tegen 9,2 maanden met plastic stents (Gao et al., Gastrointest Endosc 2021). Geen verschil bij cholangiocarcinoom (10,5 tegen 10,6 maanden; Hucl et al., Gut 2023) en met metalen stents (HR 0,72; Albers et al., Gastrointest Endosc 2022).',
        'h': 'Stent-doorgankelijkheid op 3 maanden gelijk (RR 1,01; Ramai et al., Endoscopy 2024); in vijf RCT\'s bij cholangiocarcinoom langer (HR 0,64; Balducci et al., Cancers 2024). Percutaan en gematcht: 8,5 tegen 5,1 maanden (Cui et al., BMC Gastroenterol 2024).',
        'b': 'Cholecystitis vaker na RFA: 5,1% tegen 0,3% (Ramai et al., Endoscopy 2024). Britse analyse: <span class="irplus">kosten per gewonnen QALY ruim een kwart onder de NHS-drempel</span>, van vóór de negatieve RCT\'s (Beyer et al., Health Technol Assess 2023).',
        'n': 'Negen RCT\'s met verschillende stents, routes en tumoren; Gao et al. behandelden zonder systemische therapie. ESMO noemt de techniek experimenteel.'}}},
    {'id': 'alg', 'titel': 'Techniek en veiligheid', 'regels': [
        {'m': 'Gecoverde tegen ongecoverde percutane stent', 'g': 'geen verschil', 'b': 'Doorgankelijkheid en overleving, twee RCT\'s na mislukte endoscopie (Dhondt et al., Eur Radiol 2019; J Vasc Interv Radiol 2019)'},
        {'m': 'Unilateraal tegen bilateraal stenten: mediane overleving', 'g': '122 vs 125 dagen', 'b': 'RCT, 72 patiënten (Fu et al., Abdom Radiol 2019)'},
        {'m': 'Stent met jodium-125-zaadjes: mediane doorgankelijkheid', 'g': '179 vs 77 dagen', 'b': 'Kleine RCT, 55 patiënten, gemengde oorzaken (Hasimu et al., J Vasc Interv Radiol 2017)'},
        {'m': 'Percutane cholangioscopie: negatief voorspellende waarde', 'g': '52,6%', 'b': 'Complicaties 14,7% (Gonçalves et al., CVIR Oncology 2026)'},
    ], 'vgl_sam': {}},
]
en['res_groepen'] = [
    {'id': 'pall', 'titel': 'Palliative drainage', 'regels': [
        {'m': 'Clinical success of percutaneous drainage', 'g': '81.6%', 'b': 'Technical success 100%, 175 patients; complications 50%, mostly leakage (Sahoo et al., Abdom Radiol 2025)'},
        {'m': 'Primary metal stent without drain: severe complications', 'g': '17.9%', 'b': 'Within 90 days, hilar obstruction, no cholangitis after the first drainage (TESLA phase II; Franssen et al., JHEP Rep 2025)'},
        {'m': 'Start of systemic therapy after drainage', 'g': '62.7%', 'b': '42 of 67 patients (Franssen et al., JHEP Rep 2025)'},
    ], 'vgl_sam': {K_ROUTE: {
        'k': 'Percutaneous drainage succeeds more often than ERCP, but after failed ERCP EUS-guided drainage does better.',
        'o': 'No difference in survival between percutaneous and EUS-guided drainage in distal obstruction (Schmitz et al., Endoscopy 2026).',
        'h': 'After failed ERCP more stent or catheter dysfunction after PTBD (RR 0.37 for EUS; Miller et al., Endosc Int Open 2019) and more reinterventions within 30 days: 0.31 versus 0.03 (Schmitz et al., Endoscopy 2026).',
        'b': 'Against ERCP <span class="irplus">more technical success (OR 0.31 for ERCP) and less pancreatitis (OR 5.29 for ERCP)</span> (Bian et al., Front Oncol 2023); in palliative perihilar CCA less cholangitis (Moll et al., Clinics 2023). Against EUS-guided drainage more complications (OR 0.33 for EUS; J Laparoendosc Adv Surg Tech 2022).',
        'n': 'Small RCTs and meta-analyses of mostly non-randomised studies; distal and hilar obstruction are often not separated. The RCT in hilar obstruction (TESLA) is ongoing.'}}},
    {'id': 'preop', 'titel': 'Drainage before resection', 'regels': [
        {'m': 'Mortality after percutaneous drainage', 'g': '41%', 'b': 'Versus 11% after endoscopic drainage; trial stopped (DRAINAGE; Coelen et al., Lancet Gastroenterol Hepatol 2018)'},
    ], 'vgl_sam': {K_ROUTE: {
        'k': 'In the only RCT higher mortality after percutaneous drainage; endoscopic drainage more often needed additional drainage.',
        'o': 'Mortality 41% versus 11% (p=0.03; Coelen et al., Lancet Gastroenterol Hepatol 2018). Matched cohort: shorter survival after resection and more seeding metastasis after percutaneous drainage (p=0.018 and p=0.005; Komaya et al., Surgery 2017).',
        'h': '<span class="irplus">Additional drainage after endoscopic drainage in 56%, versus 4% after percutaneous drainage</span> (Coelen et al., Lancet Gastroenterol Hepatol 2018).',
        'b': 'Severe preoperative complications similar: 63% versus 67% (Coelen et al.). Observationally, more complications (OR 2.24) and cholangitis (OR 4.58) after endoscopic drainage, but more seeding metastasis after percutaneous drainage (OR 0.46 for endoscopic) (Hajibandeh et al., Surg Innov 2020).',
        'n': 'One small RCT (54 patients). The meta-analysis contains only observational studies, with more advanced tumours in the percutaneous group.'}}},
    {'id': 'rfa', 'titel': 'Endobiliary RFA', 'regels': [
        {'m': 'Median stent patency after percutaneous RFA', 'g': '11.2 months', 'b': '150 patients, 42% two or three sessions; complications 75.3%, none severe (Kong et al., Surg Endosc 2021)'},
        {'m': 'Cholecystitis after RFA', 'g': '5.1%', 'b': 'Versus 0.3% without RFA; meta-analysis of nine RCTs (Ramai et al., Endoscopy 2024)'},
    ], 'vgl_sam': {K_RFA: {
        'k': 'Conflicting: better survival in meta-analyses of RCTs, no benefit in two RCTs with metal stents.',
        'o': 'Survival at 6 months better (RR 0.84; Ramai et al., Endoscopy 2024); median 14.3 versus 9.2 months with plastic stents (Gao et al., Gastrointest Endosc 2021). No difference in cholangiocarcinoma (10.5 versus 10.6 months; Hucl et al., Gut 2023) and with metal stents (HR 0.72; Albers et al., Gastrointest Endosc 2022).',
        'h': 'Stent patency at 3 months similar (RR 1.01; Ramai et al., Endoscopy 2024); longer in five RCTs in cholangiocarcinoma (HR 0.64; Balducci et al., Cancers 2024). Percutaneous and matched: 8.5 versus 5.1 months (Cui et al., BMC Gastroenterol 2024).',
        'b': 'Cholecystitis more frequent after RFA: 5.1% versus 0.3% (Ramai et al., Endoscopy 2024). UK analysis: <span class="irplus">cost per QALY gained more than a quarter below the NHS threshold</span>, predating the negative RCTs (Beyer et al., Health Technol Assess 2023).',
        'n': 'Nine RCTs with different stents, routes and tumours; Gao et al. treated without systemic therapy. ESMO calls the technique investigational.'}}},
    {'id': 'alg', 'titel': 'Technique and safety', 'regels': [
        {'m': 'Covered versus uncovered percutaneous stent', 'g': 'no difference', 'b': 'Patency and survival, two RCTs after failed endoscopy (Dhondt et al., Eur Radiol 2019; J Vasc Interv Radiol 2019)'},
        {'m': 'Unilateral versus bilateral stenting: median survival', 'g': '122 vs 125 days', 'b': 'RCT, 72 patients (Fu et al., Abdom Radiol 2019)'},
        {'m': 'Stent with iodine-125 seeds: median patency', 'g': '179 vs 77 days', 'b': 'Small RCT, 55 patients, mixed causes (Hasimu et al., J Vasc Interv Radiol 2017)'},
        {'m': 'Percutaneous cholangioscopy: negative predictive value', 'g': '52.6%', 'b': 'Complications 14.7% (Gonçalves et al., CVIR Oncology 2026)'},
    ], 'vgl_sam': {}},
]
POP = {COEL: 'preop', HAJI: 'preop', KOM: 'preop',
       BIAN: 'pall', MOLL: 'pall', SCHM: 'pall', WLAP: 'pall', MILL: 'pall'}
for kk in (YANG, BALD, WMED, RAMAI, ALB, BEYER, GAO, KONG, SONG, HUCL, ZHOU, CUI, ANDR):
    POP[kk] = 'rfa'
nl['vgl_pop'] = dict(POP)
en['vgl_pop'] = dict(POP)

c['bijgewerkt'] = DATUM
with open(P('content.json'), 'w', encoding='utf-8') as f:
    json.dump(c, f, ensure_ascii=False, indent=1)
    f.write('\n')

# ---------- belasting ----------
b = laad('pipeline/belasting.json')
b['kaarten'].setdefault(KID, {x: {'waarde': None, 'toelichting': '', 'bron': None} for x in ('opname', 'verdoving', 'herstel', 'herhaalbaar')})
b['kaarten'][KID]['herhaalbaar'] = {'waarde': 'ja', 'toelichting': 'endobiliaire RFA herhaald: "49 (32.7%) for 2 times, and 14 (9.3%) for 3 times"',
                                     'bron': 'https://link.springer.com/article/10.1007/s00464-021-08457-3'}
sla('pipeline/belasting.json', b)

# ---------- paginamodel en nagelopen ----------
NOTITIES = ('Af op 2026-12-19 (werker 5), alle stappen plus lay 2. Richtlijnen: ESMO galwegcarcinoom (Vogel et al., Ann Oncol, '
            'doi 10.1016/j.annonc.2022.10.506) nagelezen via de UCL-kopie; standpunt gecorrigeerd: intraductale RFA en PDT zijn '
            'volgens ESMO experimenteel [II, D], percutaan bij onmogelijke endoscopische toegang [IV, A]. Nederlandse module '
            'preoperatieve galwegdrainage (richtlijn 2024) toegevoegd aan guides en nl_regel; een NL-module over palliatieve drainage '
            'niet gevonden. NCCN niet te openen (login): geen gl_kort. Vergelijkingen handmatig vastgelegd: drainage|endoscopisch en '
            'rfa+stent|stent ("stent" is geen modaliteit in vergelijkingen.py, label toont "stent"); stenttechniek (gecoverd, uni/bilateraal, '
            'positie, jodium-125) als techniek zonder vergelijkingsblok. naam_kort "Endobiliaire RFA" omdat de site naam_kort alleen in de '
            'titel van de combinatievergelijking gebruikt. Voordelencheck: technisch succes en pancreatitis (Bian) en cholangitis (Moll) '
            'onderbouwd; kanttekening EUS-geleide drainage. Niet te onderbouwen met bronnen op de pagina: opnameduur (Moll en Schmitz '
            'wijzen juist op kortere opname na endoscopische of EUS-geleide drainage, zonder bruikbaar getal), verdoving, herstel, '
            'kosten van PTBD tegen endoscopie, tijd tot systemische therapie tegen endoscopie. Ontbrekende sleutelstudies (in archief, niet '
            'opgenomen): RCT EUS-choledochoduodenostomie tegen PTBD na mislukte ERCP (Endoscopy 2025, 10.1055/a-2580-1316, ongunstig voor '
            'PTBD); landelijk cohort endoscopisch tegen percutaan (JAMA Oncol 2016, 10.1001/jamaoncol.2015.3670); meta-analyse van RCTs '
            'PTBD tegen EBD (Dig Endosc 2014, 10.1111/den.12320); meta-analyse palliatie hilaire obstructie (2016, 10.1155/2016/4726078); '
            'RCT galblaascarcinoom endoscopisch tegen percutaan (Clin Gastroenterol Hepatol 2008, 10.1016/j.cgh.2008.03.028); RCT percutane '
            'metalen stent tegen endoscopische plastic stent (Radiology 2002, 10.1148/radiol.2243011517); kostenstudies EUS tegen PTBD '
            '(Front Oncol 2022, 10.3389/fonc.2022.844083) en percutane stent tegen chirurgische bypass (2013, 10.5754/hge12324).')
pm = laad('pipeline/paginamodel.json')
for r in pm['paginas']:
    if r['id'] == KID:
        r.update({'status': 'af', 'datum': DATUM, 'notities': NOTITIES, 'voordelen': True, 'opzet2': True})
sla('pipeline/paginamodel.json', pm)
ng = laad('pipeline/nagelopen.json')
ng[KID] = DATUM
sla('pipeline/nagelopen.json', ng)
print('klaar')
