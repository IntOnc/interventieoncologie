#!/usr/bin/env python3
"""Inhaalslag paginamodel: desmoid-cryo (2026-12-20, werker 3). Alle stappen plus nieuwe opzet (lay 2).
Herhaalbaar: zet velden op een vaste waarde. Gebruik: python3 paginamodel_desmoid-cryo.py <repo-map>.
Getallen komen letterlijk uit de abstracts in data/bronnen/abstracts.json en data/archief/screening/2020.json
(CRYODESMO-O1). Richtlijnen: ESMO-EURACAN-GENTURIS 2021 nagelezen in de volledige tekst (repositorykopie
iris.unito.it), consensus 2020 in de volledige tekst (repositorykopie air.unimi.it), JAMA Oncology 2024 alleen het
abstract (MSK-repository); NCCN niet te openen (inlog)."""
import json, os, sys

ROOT = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else os.getcwd()
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-20'
KID = 'desmoid-cryo'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

G2020 = 'https://www.ejcancer.com/article/S0959-8049(19)30832-9/fulltext'
GESMO = 'https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-sarcoma-and-gist'
GJAMA = 'https://doi.org/10.1001/jamaoncol.2024.1805'
GNCCN = 'https://www.nccn.org/guidelines/category_1'
MANDEL = 'pubmed.ncbi.nlm.nih.gov/34269943'
HUANG = 'pubmed.ncbi.nlm.nih.gov/37869315'

# ---------- literatuur: tijdschriftnaam voluit ----------
for t in (nl, en):
    for r in t['latest']:
        if '10.1007/s00270-024-03845-3' in r[2]:
            r[1] = 'CardioVascular and Interventional Radiology · 2024'

# ---------- literatuur: Mandel gebruikte propensity score matching (abstract PMID 34269943) ----------
for t, oud, nieuw in ((nl, 'retrospectieve vergelijkende studie van 55', 'retrospectieve vergelijkende studie met propensity score matching van 55'),
                      (en, 'retrospective comparative study of 55', 'retrospective comparative study with propensity score matching of 55')):
    for r in t['core']:
        if '34269943' in r[2] and 'propensity' not in r[3]:
            r[3] = r[3].replace(oud, nieuw)

# ---------- richtlijnen: standpunt bijwerken waar het niet klopte of te algemeen was ----------
for g in nl['guides']:
    if g[2] == G2020:
        g[3] = ('<b>Bron:</b> mondiale consensusrichtlijn van de Desmoid Tumor Working Group. <b>Standpunt:</b> actief '
                'afwachten is de eerste stap na de diagnose; actieve behandeling pas bij aanhoudende progressie, of eerder '
                'bij ligging bij kritieke structuren. De keuze hangt af van de ligging (buikwand: chirurgie; intra-abdominaal: '
                'eerst systemische therapie; ledematen en romp: bij voorkeur medicatie, radiotherapie als alternatief). '
                'Cryoablatie krijgt geen eigen aanbeveling. <b>Betekenis:</b> basis van het stapsgewijze beleid; de update '
                'van 2023 bespreekt lokale ablatie wel.')
    if g[2] == GESMO:
        g[3] = ('<b>Bron:</b> ESMO-EURACAN-GENTURIS-richtlijn voor weke-delen- en viscerale sarcomen, met een sectie over '
                'desmoïdfibromatose. <b>Standpunt:</b> actief afwachten is de eerste strategie bij elke nieuw '
                'gediagnosticeerde primaire desmoïd [III, A]; bij progressie een multidisciplinaire, individuele keuze, '
                'waaronder lokale therapie zoals percutane cryoablatie bij extra-abdominale ligging [IV, C]. '
                '<b>Betekenis:</b> noemt cryoablatie bij naam als lokale optie bij progressie.')
for g in en['guides']:
    if g[2] == G2020:
        g[3] = ('<b>Source:</b> global consensus guideline of the Desmoid Tumor Working Group. <b>Position:</b> active '
                'surveillance is the first step after diagnosis; active treatment only on persistent progression, or earlier '
                'when the tumour lies near critical structures. The choice depends on location (abdominal wall: surgery; '
                'intra-abdominal: systemic therapy first; extremities and trunk: preferably medical therapy, radiotherapy as '
                'an alternative). Cryoablation receives no recommendation of its own. <b>Significance:</b> basis of the '
                'stepwise strategy; the 2023 update does address local ablation.')
    if g[2] == GESMO:
        g[3] = ('<b>Source:</b> ESMO-EURACAN-GENTURIS guideline for soft tissue and visceral sarcomas, with a section on '
                'desmoid fibromatosis. <b>Position:</b> active surveillance is the first-line strategy for every newly '
                'diagnosed primary desmoid [III, A]; on progression an individualised multidisciplinary choice, including '
                'local therapy such as percutaneous cryoablation for extra-abdominal tumours [IV, C]. <b>Significance:</b> '
                'names cryoablation as a local option on progression.')

nl['gl_kort'] = {
    GESMO: 'Actief afwachten is de eerste strategie bij elke nieuwe primaire desmoïd [III, A]. Bij progressie een '
           'multidisciplinaire keuze: lokale therapie zoals percutane cryoablatie bij extra-abdominale ligging [IV, C], '
           'chirurgie in een gunstige ligging zoals de buikwand [IV, C] en radiotherapie na meerdere mislukte '
           'behandellijnen [III, C]; verwijzing naar een sarcoomcentrum [III, A].',
    GJAMA: 'De update van de mondiale consensus (2023) bespreekt de plaats van lokale therapie, met nieuwe gegevens over '
           'ablatie zoals cryotherapie, naast chirurgie en radiotherapie, en van nirogacestat. Behandeling alleen in '
           'aangewezen verwijscentra met een multidisciplinair tumorboard; de keuze weegt klachten, risico\'s, ligging, '
           'morbiditeit, opties en de voorkeur van de patiënt.',
    G2020: 'Actief afwachten is de eerste stap; actief behandelen pas bij aanhoudende progressie, of eerder bij ligging '
           'bij kritieke structuren. Chirurgie eerst bij progressie in de buikwand, systemische therapie eerst bij '
           'intra-abdominale ligging; cryoablatie krijgt geen eigen aanbeveling.',
    GNCCN: 'Neemt cryoablatie, samen met embolisatie, op in het behandelalgoritme voor progressieve, morbide of '
           'symptomatische extra-abdominale desmoïd, volgens het overzicht van Landinez et al. (Curr Oncol Rep 2026); '
           'de richtlijn zelf is alleen na inloggen in te zien.',
}
en['gl_kort'] = {
    GESMO: 'Active surveillance is the first-line strategy for every new primary desmoid [III, A]. On progression a '
           'multidisciplinary choice: local therapy such as percutaneous cryoablation for extra-abdominal tumours [IV, C], '
           'surgery in a favourable location such as the abdominal wall [IV, C] and radiotherapy after multiple failed '
           'lines [III, C]; referral to a sarcoma centre [III, A].',
    GJAMA: 'The update of the global consensus (2023) addresses the place of local therapy, with new data on ablation '
           'such as cryotherapy, alongside surgery and radiotherapy, and of nirogacestat. Treatment only in designated '
           'referral centres with a multidisciplinary tumour board; the choice weighs symptoms, risks, location, '
           'morbidity, options and patient preference.',
    G2020: 'Active surveillance is the first step; active treatment only on persistent progression, or earlier when the '
           'tumour lies near critical structures. Surgery first on progression in the abdominal wall, systemic therapy '
           'first for intra-abdominal tumours; cryoablation receives no recommendation of its own.',
    GNCCN: 'Incorporates cryoablation, together with embolisation, into the treatment algorithm for progressive, morbid '
           'or symptomatic extra-abdominal desmoid, according to the review by Landinez et al. (Curr Oncol Rep 2026); '
           'the guideline itself is only available after login.',
}

# ---------- kop ----------
nl['lay'] = en['lay'] = 2
nl['naam_kort'] = 'Cryoablatie'
en['naam_kort'] = 'Cryoablation'
nl['grade'] = ('Bewijs: één prospectieve eenarmige fase II-studie (50 patiënten), retrospectieve series, systematische '
               'reviews daarvan en één kleine gecorrigeerde vergelijking met chirurgie; geen gerandomiseerde studies.')
en['grade'] = ('Evidence: one prospective single-arm phase II study (50 patients), retrospective series, systematic '
               'reviews of these and one small adjusted comparison with surgery; no randomised studies.')
nl['date'] = 'Herzien: 20 dec 2026 · v1.1'
en['date'] = 'Revised: 20 Dec 2026 · v1.1'

# ---------- kernboodschap ----------
nl['bl'] = (
    'Percutane cryoablatie geeft bij een progressieve of klachten gevende extra-abdominale desmoïdtumor bij de meeste '
    'patiënten ziektecontrole en minder pijn.\n\n'
    'In de prospectieve CRYODESMO-O1-studie was 86% van 50 patiënten met progressie na medicatie '
    'na 12 maanden niet progressief (Kurtz et al., Eur J Cancer 2021). Een meta-analyse vond 84,5% progressievrij na 1 '
    'jaar (Vora et al., PLOS One 2021). Tegenover chirurgie was het lokaal recidiefvrij na 2 jaar 59% tegen 71%, zonder '
    'significant verschil in één kleine studie (Mandel et al., Ann Surg Oncol 2022). Actief afwachten blijft de eerste '
    'stap; gerandomiseerde vergelijkingen ontbreken.')
en['bl'] = (
    'Percutaneous cryoablation achieves disease control and less pain in most patients with a progressive or '
    'symptomatic extra-abdominal desmoid tumour.\n\n'
    'In the prospective CRYODESMO-O1 study, 86% of 50 patients progressing after medical therapy were non-progressive '
    'at 12 months (Kurtz et al., Eur J Cancer 2021). A meta-analysis found 84.5% progression-free at 1 year (Vora et '
    'al., PLOS One 2021). Against surgery, local recurrence-free survival at 2 years was 59% versus 71%, without a '
    'significant difference in one small study (Mandel et al., Ann Surg Oncol 2022). Active surveillance remains the '
    'first step; randomised comparisons are lacking.')

# ---------- voordelen van IR ----------
SB = [
    {'t': 'Arseneault-Monette et al., J Vasc Interv Radiol 2026', 'u': 'https://doi.org/10.1016/j.jvir.2026.109083'},
    {'t': 'Kurtz et al., Eur J Cancer 2021', 'u': 'https://www.ejcancer.com/article/S0959-8049(20)31321-6/abstract'},
    {'t': 'Cazzato et al., Cardiovasc Intervent Radiol 2022', 'u': 'https://doi.org/10.1007/s00270-022-03091-5'},
    {'t': 'Vora et al., PLOS One 2021', 'u': 'https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0261657'},
]
nl['sterk'] = {
    'punten': [
        '<b>Herhaalbaar</b>: bij progressie kan opnieuw worden bevroren; herhaalde cryoablatie bij 26,3% van de '
        'patiënten, een andere aanvullende behandeling bij 13,2% (Arseneault-Monette et al., J Vasc Interv Radiol 2026).',
        '<b>Behandelbaar na falen van medicatie</b>: in CRYODESMO-O1 waren de patiënten progressief na mediaan 2 eerdere '
        'behandelingen of hadden zij pijn of functieverlies; pijn en functie verbeterden significant (Kurtz et al., '
        'Eur J Cancer 2021).',
        '<b class="kant">Kanttekening</b>: majeure complicaties gepoold 4,2% (Vora et al., PLOS One 2021), maar per '
        'patiënt 13,3 tot 30% (Cazzato et al., Cardiovasc Intervent Radiol 2022). Studies die opname, verdoving of '
        'kosten vergelijken met chirurgie ontbreken op deze pagina.',
    ],
    'bronnen': SB,
    'kort': [
        ['Herhaalbaar', 'opnieuw bevriezen bij 26,3%, een andere behandeling bij 13,2%'],
        ['Na falen van medicatie', 'pijn en functie significant beter na mediaan 2 eerdere behandelingen'],
    ],
}
en['sterk'] = {
    'punten': [
        '<b>Repeatable</b>: on progression the tumour can be frozen again; repeat cryoablation in 26.3% of patients, '
        'another additional treatment in 13.2% (Arseneault-Monette et al., J Vasc Interv Radiol 2026).',
        '<b>Treatable after failure of medication</b>: in CRYODESMO-O1 patients were progressing after a median of 2 '
        'prior treatments or had pain or functional loss; pain and function improved significantly (Kurtz et al., '
        'Eur J Cancer 2021).',
        '<b class="kant">Caveat</b>: pooled major complications 4.2% (Vora et al., PLOS One 2021), but per patient 13.3 '
        'to 30% (Cazzato et al., Cardiovasc Intervent Radiol 2022). Studies comparing hospital stay, anaesthesia or '
        'costs with surgery are lacking on this page.',
    ],
    'bronnen': SB,
    'kort': [
        ['Repeatable', 'repeat freezing in 26.3%, another treatment in 13.2%'],
        ['After failure of medication', 'pain and function significantly better after a median of 2 prior treatments'],
    ],
}

# ---------- geschikt en minder geschikt ----------
nl['crit'] = [
    'Extra-abdominale desmoïdtumor die <b>progressief</b> is na medicamenteuze therapie of pijn of functieverlies geeft '
    '(Kurtz et al., Eur J Cancer 2021).',
    'Tumor bereikbaar voor vrijwel volledige bevriezing: CRYODESMO-O1 eiste minstens 90% destructie (Kurtz et al., '
    'Eur J Cancer 2021).',
    'Gunstig: ligging in de buikwand (Bouhamama et al., J Vasc Interv Radiol 2023) en hooguit één van de risicofactoren '
    'groter dan 5 cm, 25 jaar of jonger, lokaal recidief (Mandel et al., Ann Surg Oncol 2022).',
]
en['crit'] = [
    'Extra-abdominal desmoid tumour that is <b>progressive</b> after medical therapy or causes pain or functional loss '
    '(Kurtz et al., Eur J Cancer 2021).',
    'Tumour accessible to near-complete freezing: CRYODESMO-O1 required at least 90% destruction (Kurtz et al., Eur J '
    'Cancer 2021).',
    'Favourable: location in the abdominal wall (Bouhamama et al., J Vasc Interv Radiol 2023) and at most one of the '
    'risk factors larger than 5 cm, age 25 or younger, local recurrence (Mandel et al., Ann Surg Oncol 2022).',
]
nl['lim'] = [
    'Asymptomatische of niet-progressieve tumor: eerst actief afwachten; behandelen pas bij aanhoudende progressie of '
    'klachten (ESMO-richtlijn; consensus van de Desmoid Tumor Working Group).',
    'Twee of meer risicofactoren (groter dan 5 cm, 25 jaar of jonger, lokaal recidief): alle patiënten kregen een '
    'lokaal recidief na de eerste cryoablatie (Mandel et al., Ann Surg Oncol 2022); hals en romp deden het slechter dan '
    'de buikwand (HR 7,307; Bouhamama et al., J Vasc Interv Radiol 2023).',
    'Zeer grote tumoren of ligging tegen zenuwen: meer majeure complicaties, per patiënt 13,3 tot 30% (Cazzato et al., '
    'Cardiovasc Intervent Radiol 2022), waaronder zenuwletsel bij 2 van 23 patiënten (Redifer et al., J Surg Oncol 2019).',
]
en['lim'] = [
    'Asymptomatic or non-progressive tumour: active surveillance first; treat only on persistent progression or '
    'symptoms (ESMO guideline; Desmoid Tumor Working Group consensus).',
    'Two or more risk factors (larger than 5 cm, age 25 or younger, local recurrence): all patients had a local '
    'recurrence after the first cryoablation (Mandel et al., Ann Surg Oncol 2022); neck and trunk did worse than the '
    'abdominal wall (HR 7.307; Bouhamama et al., J Vasc Interv Radiol 2023).',
    'Very large tumours or location against nerves: more major complications, 13.3 to 30% per patient (Cazzato et al., '
    'Cardiovasc Intervent Radiol 2022), including nerve injury in 2 of 23 patients (Redifer et al., J Surg Oncol 2019).',
]

# ---------- alternatieven ----------
nl['alts'] = [
    ['Actief afwachten', 'Eerste stap bij elke nieuw gediagnosticeerde desmoïd (ESMO [III, A]); veel tumoren stabiliseren, '
                         'dus behandelen pas bij aanhoudende progressie of klachten.'],
    ['Systemische therapie', 'Onder meer de gammasecretaseremmer nirogacestat, tyrosinekinaseremmers of chemotherapie; de '
                             'eerste keuze bij intra-abdominale ligging en bij uitgebreide of niet te bevriezen ziekte.'],
    ['Chirurgische resectie', 'Bij progressie in een gunstige ligging, vooral de buikwand (ESMO [IV, C]); elders '
                              'terughoudend vanwege de morbiditeit.'],
    ['Radiotherapie', 'Vooral na meerdere mislukte behandellijnen (ESMO [III, C]).'],
]
en['alts'] = [
    ['Active surveillance', 'First step for every newly diagnosed desmoid (ESMO [III, A]); many tumours stabilise, so '
                            'treat only on persistent progression or symptoms.'],
    ['Systemic therapy', 'Including the gamma-secretase inhibitor nirogacestat, tyrosine kinase inhibitors or '
                         'chemotherapy; the first choice for intra-abdominal tumours and for extensive disease or disease '
                         'that cannot be frozen.'],
    ['Surgical resection', 'On progression in a favourable location, mainly the abdominal wall (ESMO [IV, C]); used '
                           'cautiously elsewhere because of morbidity.'],
    ['Radiotherapy', 'Mainly after multiple failed lines of treatment (ESMO [III, C]).'],
]

# ---------- resultaten: platte themaregels ----------
nl['results'] = [
    '<b>Ziektecontrole</b>: na 12 maanden 86% niet progressief (95% BI 73 tot 94) bij 50 patiënten na medicamenteuze '
    'therapie, mediane tumordiameter 89 mm (Kurtz et al., Eur J Cancer 2021); gepoold progressievrij 84,5% na 1 en '
    '78,0% na 3 jaar (9 studies, Vora et al., PLOS One 2021); 89%, 74% en 68% na 12, 24 en 36 maanden bij 84 patiënten '
    '(Bouhamama et al., J Vasc Interv Radiol 2023).',
    '<b>Pijn en functie</b>: pijnscore 3 punten of meer gedaald bij 87,5% van de patiënten met een uitgangs-VAS van 3 '
    'of hoger (2 studies gepoold; Vora et al., PLOS One 2021); pijnvermindering bij 96,7% bij refractaire ziekte '
    '(Auloge et al., Int J Clin Oncol 2021); volledige pijnverlichting bij 40 tot 66,7% (Cazzato et al., Cardiovasc '
    'Intervent Radiol 2022).',
    '<b>Kinderen en jongvolwassenen</b>: pijnverlichting bij 18 van 18 en mRECIST complete respons bij 19%, lichte '
    'complicaties na 12% van de behandelingen, bij een mediane follow-up van 9 maanden (Shaikh et al., CardioVascular '
    'and Interventional Radiology 2024).',
    '<b>Veiligheid</b>: majeure complicaties gepoold 4,2% (Vora et al., PLOS One 2021); per patiënt graad 3 tot 4 bij '
    '22%, geen graad 5 (Kurtz et al., Eur J Cancer 2021) en majeur bij 13,3 tot 30% van de patiënten tegen 2,4 tot 6,7% '
    'van de sessies (Cazzato et al., Cardiovasc Intervent Radiol 2022).',
    '<b>Wat de uitkomst bepaalt</b>: geen lokaal recidief na de eerste cryoablatie bij hooguit één risicofactor '
    '(groter dan 5 cm, 25 jaar of jonger, lokaal recidief), wel bij allen met twee of meer (Mandel et al., Ann Surg '
    'Oncol 2022); buikwand gunstig, hals en romp HR 7,307 (Bouhamama et al., J Vasc Interv Radiol 2023).',
]
en['results'] = [
    '<b>Disease control</b>: at 12 months 86% non-progressive (95% CI 73 to 94) in 50 patients after medical therapy, '
    'median tumour diameter 89 mm (Kurtz et al., Eur J Cancer 2021); pooled progression-free 84.5% at 1 and 78.0% at '
    '3 years (9 studies, Vora et al., PLOS One 2021); 89%, 74% and 68% at 12, 24 and 36 months in 84 patients '
    '(Bouhamama et al., J Vasc Interv Radiol 2023).',
    '<b>Pain and function</b>: pain score decreased by 3 points or more in 87.5% of patients with baseline VAS of 3 or '
    'higher (2 studies pooled; Vora et al., PLOS One 2021); pain reduction in 96.7% with refractory disease (Auloge et '
    'al., Int J Clin Oncol 2021); complete pain relief in 40 to 66.7% (Cazzato et al., Cardiovasc Intervent Radiol 2022).',
    '<b>Children and young adults</b>: pain relief in 18 of 18 and mRECIST complete response in 19%, minor '
    'complications after 12% of treatments, at a median follow-up of 9 months (Shaikh et al., CardioVascular and '
    'Interventional Radiology 2024).',
    '<b>Safety</b>: pooled major complications 4.2% (Vora et al., PLOS One 2021); per patient grade 3 to 4 in 22%, no '
    'grade 5 (Kurtz et al., Eur J Cancer 2021) and major in 13.3 to 30% of patients versus 2.4 to 6.7% of sessions '
    '(Cazzato et al., Cardiovasc Intervent Radiol 2022).',
    '<b>What determines the outcome</b>: no local recurrence after the first cryoablation with at most one risk factor '
    '(larger than 5 cm, age 25 or younger, local recurrence), but recurrence in all with two or more (Mandel et al., '
    'Ann Surg Oncol 2022); abdominal wall favourable, neck and trunk HR 7.307 (Bouhamama et al., J Vasc Interv Radiol 2023).',
]

# ---------- vergelijkingen ----------
nl['vgl_sam'] = {
    'ablatie|chirurgie': 'In de enige vergelijking (22 cryoablatie- tegen 33 chirurgische patiënten, propensity score '
                         'matching) was het lokaal recidiefvrij na 2 jaar 59% tegen 71%, mediaan 26,6 maanden tegen niet '
                         'bereikt; het verschil was niet significant (Mandel et al., Ann Surg Oncol 2022). Dit berust op '
                         'één studie, te klein om gelijkwaardigheid aan te tonen.',
    'cryo|hifu': 'In een meta-analyse van niet-vergelijkende series was de lokale controle na cryoablatie 80% tegen 99% '
                 'na HIFU (p=0,01), bij geen significant verschil in symptoomverlichting (87% tegen 100%) of majeure '
                 'complicaties (4% tegen 2%) (Huang et al., Quant Imaging Med Surg 2023). Dit berust op één studie.',
}
en['vgl_sam'] = {
    'ablatie|chirurgie': 'In the only comparison (22 cryoablation versus 33 surgical patients, propensity score '
                         'matching), local recurrence-free survival at 2 years was 59% versus 71%, median 26.6 months '
                         'versus not reached; the difference was not significant (Mandel et al., Ann Surg Oncol 2022). '
                         'This rests on one study, too small to show equivalence.',
    'cryo|hifu': 'In a meta-analysis of non-comparative series, local control was 80% after cryoablation versus 99% after '
                 'HIFU (p=0.01), with no significant difference in symptom relief (87% versus 100%) or major '
                 'complications (4% versus 2%) (Huang et al., Quant Imaging Med Surg 2023). This rests on one study.',
}
nl['vgl_res'] = {
    MANDEL: 'Lokaal recidiefvrij na 2 jaar 59% na cryoablatie tegen 71% na chirurgie, mediaan 26,6 maanden tegen niet '
            'bereikt; na matching geen significant verschil.',
    HUANG: 'Lokale controle 80% na cryoablatie tegen 99% na HIFU (p=0,01); symptoomverlichting 87% tegen 100% en '
           'majeure complicaties 4% tegen 2%, niet significant.',
}
en['vgl_res'] = {
    MANDEL: 'Local recurrence-free survival at 2 years 59% after cryoablation versus 71% after surgery, median 26.6 '
            'months versus not reached; no significant difference after matching.',
    HUANG: 'Local control 80% after cryoablation versus 99% after HIFU (p=0.01); symptom relief 87% versus 100% and '
           'major complications 4% versus 2%, not significant.',
}

VGL_NL = {
    'ablatie|chirurgie': {
        'k': 'Numeriek vaker een lokaal recidief na cryoablatie dan na chirurgie, maar zonder significant verschil. Eén '
             'kleine, gecorrigeerde vergelijking.',
        'l': 'Lokaal recidiefvrij na 2 jaar 59% na cryoablatie tegen 71% na chirurgie; mediaan 26,6 maanden tegen niet '
             'bereikt. Ziektecontrole na 2 jaar 85% voor alle patiënten samen (Mandel et al., Ann Surg Oncol 2022).',
        'n': 'Dit berust op één retrospectieve studie: 22 tegen 33 patiënten met propensity score matching, mediane '
             'follow-up 16,3 en 14,9 maanden; te klein om gelijkwaardigheid aan te tonen.'},
}
VGL_EN = {
    'ablatie|chirurgie': {
        'k': 'Numerically more local recurrence after cryoablation than after surgery, but no significant difference. '
             'One small, adjusted comparison.',
        'l': 'Local recurrence-free survival at 2 years 59% after cryoablation versus 71% after surgery; median 26.6 '
             'months versus not reached. Disease control at 2 years 85% for all patients together (Mandel et al., Ann '
             'Surg Oncol 2022).',
        'n': 'This rests on one retrospective study: 22 versus 33 patients with propensity score matching, median '
             'follow-up 16.3 and 14.9 months; too small to show equivalence.'},
}
VGLT_NL = {
    'cryo|hifu': {
        'k': 'Lagere lokale controle na cryoablatie dan na HIFU, bij vergelijkbare symptoomverlichting en complicaties. '
             'Indirecte vergelijking binnen één meta-analyse.',
        'l': 'Lokale controle 80% na cryoablatie tegen 99% na HIFU; het verschil tussen technieken was significant '
             '(p=0,01) (Huang et al., Quant Imaging Med Surg 2023).',
        'f': 'Symptoomverlichting 87% na cryoablatie tegen 100% na HIFU, niet significant (p=0,32).',
        'b': 'Majeure complicaties 4% na cryoablatie tegen 2% na HIFU, niet significant (p=0,61).',
        'n': 'Gepoolde subgroepen uit 13 cryoablatie- en 9 HIFU-series met verschillende patiënten; geen studie zette '
             'de technieken rechtstreeks tegenover elkaar. Dit berust op één studie.'},
}
VGLT_EN = {
    'cryo|hifu': {
        'k': 'Lower local control after cryoablation than after HIFU, with similar symptom relief and complications. '
             'Indirect comparison within one meta-analysis.',
        'l': 'Local control 80% after cryoablation versus 99% after HIFU; the difference between techniques was '
             'significant (p=0.01) (Huang et al., Quant Imaging Med Surg 2023).',
        'f': 'Symptom relief 87% after cryoablation versus 100% after HIFU, not significant (p=0.32).',
        'b': 'Major complications 4% after cryoablation versus 2% after HIFU, not significant (p=0.61).',
        'n': 'Pooled subgroups from 13 cryoablation and 9 HIFU series with different patients; no study compared the '
             'techniques head to head. This rests on one study.'},
}

nl['res_groepen'] = [
    {'id': 'ctrl', 'titel': 'Ziektecontrole', 'regels': [
        {'m': 'Niet progressief na 12 maanden', 'g': '86%',
         'b': '95% BI 73 tot 94; prospectief, 50 patiënten na medicamenteuze therapie, mediaan 89 mm (Kurtz et al., Eur J Cancer 2021)'},
        {'m': 'Progressievrij na 1 en 3 jaar', 'g': '84,5% en 78,0%',
         'b': 'Meta-analyse van 9 studies, 214 patiënten (Vora et al., PLOS One 2021)'},
        {'m': 'Progressievrij na 12, 24 en 36 maanden', 'g': '89%, 74% en 68%',
         'b': 'Lokaal recidief bij 19 van 84 patiënten (Bouhamama et al., J Vasc Interv Radiol 2023)'},
        {'m': 'Klinisch succes', 'g': '81,1%',
         'b': 'Progressievrij na 2 jaar 67,4%; mediaan 6,9 cm, 38 patiënten (Arseneault-Monette et al., J Vasc Interv Radiol 2026)'},
    ], 'vgl_sam': VGL_NL},
    {'id': 'pijn', 'titel': 'Pijn en functie', 'regels': [
        {'m': 'Pijnscore 3 punten of meer gedaald', 'g': '87,5%',
         'b': 'Bij een uitgangs-VAS van 3 of hoger; 2 studies gepoold, breed betrouwbaarheidsinterval (Vora et al., PLOS One 2021)'},
        {'m': 'Pijnvermindering bij refractaire ziekte', 'g': '96,7%',
         'b': '30 patiënten na falen van medicatie; objectieve respons 80% (Auloge et al., Int J Clin Oncol 2021)'},
        {'m': 'Volledige pijnverlichting', 'g': '40 tot 66,7%',
         'b': 'Symptomatische patiënten; systematische review van 5 studies (Cazzato et al., Cardiovasc Intervent Radiol 2022)'},
        {'m': 'Kinderen en jongvolwassenen: pijnverlichting', 'g': '18 van 18',
         'b': 'Mediane follow-up 9 maanden (Shaikh et al., CardioVascular and Interventional Radiology 2024)'},
    ], 'vgl_sam': {}},
    {'id': 'alg', 'titel': 'Veiligheid en techniek', 'regels': [
        {'m': 'Toxiciteit graad 3 tot 4, per patiënt', 'g': '22%',
         'b': 'Geen graad 5; mediaan 89 mm (Kurtz et al., Eur J Cancer 2021)'},
        {'m': 'Majeure complicaties per patiënt', 'g': '13,3 tot 30%',
         'b': 'Tegen 2,4 tot 6,7% per sessie; gemiddeld tumorvolume 237 cm³ (Cazzato et al., Cardiovasc Intervent Radiol 2022)'},
        {'m': 'Majeure complicaties gepoold', 'g': '4,2%',
         'b': 'Lichte complicaties 10,2% (Vora et al., PLOS One 2021)'},
        {'m': 'Zenuwletsel (neuropraxie)', 'g': '2 van 23',
         'b': 'Technisch succes bij alle patiënten (Redifer et al., J Surg Oncol 2019)'},
    ], 'vgl_sam': VGLT_NL},
]
en['res_groepen'] = [
    {'id': 'ctrl', 'titel': 'Disease control', 'regels': [
        {'m': 'Non-progressive at 12 months', 'g': '86%',
         'b': '95% CI 73 to 94; prospective, 50 patients after medical therapy, median 89 mm (Kurtz et al., Eur J Cancer 2021)'},
        {'m': 'Progression-free at 1 and 3 years', 'g': '84.5% and 78.0%',
         'b': 'Meta-analysis of 9 studies, 214 patients (Vora et al., PLOS One 2021)'},
        {'m': 'Progression-free at 12, 24 and 36 months', 'g': '89%, 74% and 68%',
         'b': 'Local recurrence in 19 of 84 patients (Bouhamama et al., J Vasc Interv Radiol 2023)'},
        {'m': 'Clinical success', 'g': '81.1%',
         'b': 'Progression-free at 2 years 67.4%; median 6.9 cm, 38 patients (Arseneault-Monette et al., J Vasc Interv Radiol 2026)'},
    ], 'vgl_sam': VGL_EN},
    {'id': 'pijn', 'titel': 'Pain and function', 'regels': [
        {'m': 'Pain score decreased by 3 points or more', 'g': '87.5%',
         'b': 'With baseline VAS of 3 or higher; 2 studies pooled, wide confidence interval (Vora et al., PLOS One 2021)'},
        {'m': 'Pain reduction in refractory disease', 'g': '96.7%',
         'b': '30 patients after failure of medication; objective response 80% (Auloge et al., Int J Clin Oncol 2021)'},
        {'m': 'Complete pain relief', 'g': '40 to 66.7%',
         'b': 'Symptomatic patients; systematic review of 5 studies (Cazzato et al., Cardiovasc Intervent Radiol 2022)'},
        {'m': 'Children and young adults: pain relief', 'g': '18 of 18',
         'b': 'Median follow-up 9 months (Shaikh et al., CardioVascular and Interventional Radiology 2024)'},
    ], 'vgl_sam': {}},
    {'id': 'alg', 'titel': 'Safety and technique', 'regels': [
        {'m': 'Grade 3 to 4 toxicity, per patient', 'g': '22%',
         'b': 'No grade 5; median 89 mm (Kurtz et al., Eur J Cancer 2021)'},
        {'m': 'Major complications per patient', 'g': '13.3 to 30%',
         'b': 'Versus 2.4 to 6.7% per session; mean tumour volume 237 cm³ (Cazzato et al., Cardiovasc Intervent Radiol 2022)'},
        {'m': 'Pooled major complications', 'g': '4.2%',
         'b': 'Minor complications 10.2% (Vora et al., PLOS One 2021)'},
        {'m': 'Nerve injury (neuropraxia)', 'g': '2 of 23',
         'b': 'Technical success in all patients (Redifer et al., J Surg Oncol 2019)'},
    ], 'vgl_sam': VGLT_EN},
]
nl['vgl_pop'] = en['vgl_pop'] = {MANDEL: 'ctrl', HUANG: 'alg'}
nl['res_noot'] = ('Het bewijs bestaat uit één prospectieve eenarmige studie, retrospectieve series en reviews daarvan; '
                  'omdat desmoïdtumoren ook zonder behandeling kunnen stabiliseren, is ziektecontrole zonder '
                  'vergelijkingsarm moeilijk te duiden.')
en['res_noot'] = ('The evidence consists of one prospective single-arm study, retrospective series and reviews of these; '
                  'because desmoid tumours can also stabilise without treatment, disease control without a comparator '
                  'arm is hard to interpret.')

# ---------- positie ----------
c['pos'][KID] = {
    'nl': {'g': 'Lokale optie na actief afwachten. ESMO noemt percutane cryoablatie bij progressieve extra-abdominale '
                'desmoïd [IV, C]; de update van de mondiale consensus (JAMA Oncology 2024) bespreekt lokale ablatie naast '
                'chirurgie en radiotherapie.',
           'l': '',
           'v': 'Eén kleine gecorrigeerde studie vergelijkt cryoablatie met chirurgie (Mandel et al., Ann Surg Oncol '
                '2022); gerandomiseerde vergelijkingen ontbreken.'},
    'en': {'g': 'Local option after active surveillance. ESMO names percutaneous cryoablation for progressive '
                'extra-abdominal desmoid [IV, C]; the update of the global consensus (JAMA Oncology 2024) addresses local '
                'ablation alongside surgery and radiotherapy.',
           'l': '',
           'v': 'One small adjusted study compares cryoablation with surgery (Mandel et al., Ann Surg Oncol 2022); '
                'randomised comparisons are lacking.'},
}

for it in c['index']:
    if it.get('id') == KID:
        it['sub'] = {'nl': 'percutane cryoablatie · herzien dec 2026', 'en': 'percutaneous cryoablation · reviewed Dec 2026'}

sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
vc['pubs'][MANDEL] = {'vs': ['cryo', 'chirurgie'],
                      'reden': 'cryoablatie tegenover chirurgie, propensity score matching (22 tegen 33 patiënten); '
                               'eerdere vastlegging als cohort zonder vergelijkende arm was onjuist',
                      'door': 'paginamodel ' + DATUM}
vc['pubs'][HUANG] = {'vs': ['cryo', 'hifu'],
                     'reden': 'meta-analyse met subgroepvergelijking tussen ablatietechnieken (lokale controle p=0,01)',
                     'door': 'paginamodel ' + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- populatie-correcties (geen groottecriterium in het abstract) ----------
pc = laad('pipeline/populatie-correcties.json')
for u in ('link.springer.com/article/10.1007/s10147-021-01887-y', 'link.springer.com/article/10.1007/s00270-024-03845-3'):
    if u not in pc['pubs']:
        pc['pubs'][u] = {'geen': True, 'door': 'paginamodel ' + DATUM}
sla('pipeline/populatie-correcties.json', pc)

# ---------- paginamodel en nagelopen ----------
pm = laad('pipeline/paginamodel.json')
for r in pm['paginas']:
    if r['id'] == KID:
        r.update(status='af', datum=DATUM, voordelen=True, opzet2=True, notities=(
            'Werker 3, 2026-12-20: alle stappen plus lay 2. Richtlijnen: ESMO-EURACAN-GENTURIS 2021 nagelezen in de '
            'volledige tekst (repositorykopie iris.unito.it; noemt percutane cryoablatie [IV, C]); consensus 2020 '
            'nagelezen in de repositorykopie (air.unimi.it): noemt cryoablatie niet, het oude standpunt ("cryotherapie '
            'een optie") is gecorrigeerd; JAMA Oncology 2024 alleen het abstract (uitgeverspagina niet bereikbaar); NCCN '
            'niet te openen (inlog), gl_kort steunt op het overzicht van Landinez et al. 2026. Vergelijkingen: Mandel '
            '(Ann Surg Oncol 2022) stond onterecht als geen vergelijking; nu cryo tegen chirurgie (propensity matched) '
            'met vgl_sam; Huang (QIMS 2023) als cryo tegen HIFU (meta) met vgl_sam. Ongunstig zichtbaar: Mandel (lokaal '
            'recidiefvrij 59% tegen 71%), Huang (lokale controle 80% tegen 99% voor HIFU), complicaties per patiënt '
            '13,3 tot 30% (Cazzato) en graad 3 tot 4 bij 22% (Kurtz). Zenuwletsel als belangrijkste complicatie stond '
            'bij Vora maar staat niet in het abstract; nu onderbouwd met Redifer. Voordelencheck: onderbouwd zijn '
            'herhaalbaarheid (Arseneault-Monette) en behandelbaar na falen van medicatie met betere pijn en functie '
            '(Kurtz). Niet te onderbouwen met getallen op de pagina: opnameduur, verdoving, herstel, bloedverlies, '
            'dagbehandeling, kosten tegenover chirurgie of radiotherapie. Ontbrekende sleutelstudies voor een volgende '
            'ronde: kostenanalyse cryoablatie tegen chirurgie in Spanje (Insights Imaging 2024, PMC10772037: kosten per '
            'patiëntjaar lager na cryoablatie); Determinants of morbidity and local control after cryoablation of '
            'sporadic extra-abdominal desmoid tumors (EJSO 2026, 10.1016/j.ejso.2026.111456, ongunstig: lokaal '
            'progressievrij 59,6% na 1 en 38,5% na 5 jaar); Extra-abdominal desmoid fibromatosis: cryoablation versus '
            'traditional therapies (Clin Imaging 2022, 10.1016/j.clinimag.2022.05.001); JCO-congresabstract 2026 (53 '
            'patiënten, 10.1200/jco.2026.44.16_suppl.11582). Geen nl_regel: geen Nederlandse richtlijn op de pagina.'))
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar', KID)
