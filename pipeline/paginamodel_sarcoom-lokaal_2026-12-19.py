#!/usr/bin/env python3
"""Inhaalslag paginamodel: sarcoom-lokaal (2026-12-19, werker 6). Alle stappen plus nieuwe opzet (lay 2).
Herhaalbaar: zet velden op een vaste waarde. Getallen komen letterlijk uit de abstracts in
data/bronnen/abstracts.json en data/archief/screening/JJJJ.json; Singh et al. (J Radiosurg SBRT 2025) is
nagelezen op de PMC-pagina, de ESMO-richtlijn 2021 in de volledige tekst (repository-kopie)."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'sarcoom-lokaal'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

ESMO = 'https://doi.org/10.1016/j.annonc.2021.07.006'
BOURG = 'doi.org/10.2214/ajr.21.26551'

# ---------- literatuur: ontbrekende eerste auteur (PubMed-record in data/archief/screening/2026.json) ----------
for t in (nl, en):
    for r in t['latest']:
        if '10.1007/s11912-026-01865-5' in r[2] and len(r) > 5 and not r[5]:
            r[5] = 'Foppele et al.'

# ---------- kop ----------
nl['lay'] = en['lay'] = 2
nl['naam_kort'] = 'Ablatie'
en['naam_kort'] = 'Ablation'
nl['grade'] = ('Bewijs: retrospectieve series, één kleine vergelijking van microwave en cryoablatie en een '
               'gecorrigeerd cohort naar lokale behandeling in het algemeen; geen gerandomiseerde vergelijking met '
               'metastasectomie of stereotactische radiotherapie')
en['grade'] = ('Evidence: retrospective series, one small comparison of microwave and cryoablation and an adjusted '
               'cohort on local treatment in general; no randomised comparison with metastasectomy or stereotactic '
               'radiotherapy')
nl['date'] = 'Herzien: 19 dec 2026 · v1.1'
en['date'] = 'Revised: 19 Dec 2026 · v1.1'

# ---------- kernboodschap ----------
nl['bl'] = (
    'Percutane ablatie geeft bij een beperkt aantal kleine sarcoommetastasen of recidieven, vooral in long en lever, '
    'een lokale controle rond 80 tot 95%.\n\n'
    'Dat berust op retrospectieve series: na RFA bleef 95% van de longmetastasen onder controle (Koelblinger et al., '
    'Cardiovasc Intervent Radiol 2014). Na 2 jaar was de lokale progressievrije overleving 80% na cryoablatie van '
    'recidief of metastasen (Pal et al., AJR 2024) en 80% na leverablatie (Awad et al., Cancer 2024). Boven 1 tot 2 cm '
    'daalt de lokale controle duidelijk. Metastasectomie blijft de standaard bij resectabele longmetastasen; '
    'gerandomiseerde vergelijkingen met chirurgie of stereotactische radiotherapie ontbreken, en de keuze hoort in het '
    'sarcoom-MDO.')
en['bl'] = (
    'Percutaneous ablation achieves local control of about 80 to 95% in a limited number of small sarcoma metastases '
    'or recurrences, mainly in lung and liver.\n\n'
    'This rests on retrospective series: after RFA 95% of lung metastases remained controlled (Koelblinger et al., '
    'Cardiovasc Intervent Radiol 2014). At 2 years local progression-free survival was 80% after cryoablation of '
    'recurrence or metastases (Pal et al., AJR 2024) and 80% after liver ablation (Awad et al., Cancer 2024). Above 1 '
    'to 2 cm local control falls clearly. Metastasectomy remains the standard for resectable lung metastases; '
    'randomised comparisons with surgery or stereotactic radiotherapy are lacking, and the choice belongs in the '
    'sarcoma MDT.')

# ---------- voordelen van IR ----------
nl['sterk'] = {
    'punten': [
        '<b>Lokale verdoving, ook als opereren niet kan</b>: alle 53 sessies cryoablatie bij niet-operabele '
        'patiënten met longmetastasen gebeurden onder lokale verdoving, zonder bijwerking van graad 3 of hoger; '
        'herbehandeling verhoogde de effectiviteit na 1 jaar van 88,8% naar 95,6% (Aoki et al., BMC Cancer 2026).',
        '<b>Weinig complicaties en tijd zonder chemotherapie</b>: complicaties na 2% van de cryoablaties (Pal et al., '
        'AJR 2024) en 3,6% na leverablatie, waarna 71,2% na 12 maanden nog zonder chemotherapie was (Awad et al., '
        'Cancer 2024).',
        '<b class="kant">Kanttekening</b>: na 23% van de sessies longablatie was een thoraxdrain nodig (Bourgouin et al., '
        'AJR 2021). Studies die opname, belasting of kosten vergelijken met chirurgie of stereotactische radiotherapie '
        'ontbreken.',
    ],
    'bronnen': [
        {'t': 'Aoki et al., BMC Cancer 2026', 'u': 'https://doi.org/10.1186/s12885-026-16380-w'},
        {'t': 'Pal et al., AJR 2024', 'u': 'https://doi.org/10.2214/ajr.24.31490'},
        {'t': 'Awad et al., Cancer 2024', 'u': 'https://doi.org/10.1002/cncr.35330'},
        {'t': 'Bourgouin et al., AJR 2021', 'u': 'https://doi.org/10.2214/ajr.21.26551'},
    ],
    'kort': [
        ['Lokale verdoving', '53 van 53 longsessies, geen bijwerking van graad 3 of hoger'],
        ['Weinig complicaties', '2% na cryoablatie, 3,6% na leverablatie'],
        ['Tijd zonder chemotherapie', '71,2% na 12 maanden nog zonder chemotherapie'],
    ],
}
en['sterk'] = {
    'punten': [
        '<b>Local anaesthesia, also when surgery is not possible</b>: all 53 cryoablation sessions in inoperable '
        'patients with lung metastases were done under local anaesthesia, without a grade 3 or higher adverse event; '
        'retreatment raised 1-year efficacy from 88.8% to 95.6% (Aoki et al., BMC Cancer 2026).',
        '<b>Few complications and time off chemotherapy</b>: complications after 2% of cryoablations (Pal et al., '
        'AJR 2024) and 3.6% after liver ablation, after which 71.2% were still free of chemotherapy at 12 months '
        '(Awad et al., Cancer 2024).',
        '<b class="kant">Caveat</b>: after 23% of lung ablation sessions a chest tube was needed (Bourgouin et al., '
        'AJR 2021). Studies comparing hospital stay, burden or costs with surgery or stereotactic radiotherapy are '
        'lacking.',
    ],
    'bronnen': nl['sterk']['bronnen'],
    'kort': [
        ['Local anaesthesia', '53 of 53 lung sessions, no grade 3 or higher adverse event'],
        ['Few complications', '2% after cryoablation, 3.6% after liver ablation'],
        ['Time off chemotherapy', '71.2% still free of chemotherapy at 12 months'],
    ],
}

# ---------- geschikt en minder geschikt ----------
nl['crit'] = [
    'Beperkte ziekte (1 tot 5 laesies) of lokaal recidief waarbij <b>alle zichtbare ziekte</b> lokaal behandeld kan '
    'worden (Falk et al., Clin Oncol 2015); volledig behandelde patiënten deden het beter (Nakamura et al., Int J Clin Oncol 2026).',
    'Kleine laesies: de beste lokale controle in de long tot <b>1 cm</b> (Bourgouin et al., AJR 2021), bij cryoablatie '
    'tot 2 cm (Aoki et al., BMC Cancer 2026).',
    'Opereren kan niet of is ongewenst, ook bij recidief na eerdere chirurgie of radiotherapie (Pal et al., AJR 2024); '
    'een behandelvrij interval van minstens 12 maanden is gunstig (Burkhard-Meier et al., Eur J Surg Oncol 2024).',
]
en['crit'] = [
    'Limited disease (1 to 5 lesions) or local recurrence where <b>all visible disease</b> can be treated locally '
    '(Falk et al., Clin Oncol 2015); completely treated patients did better (Nakamura et al., Int J Clin Oncol 2026).',
    'Small lesions: the best local control in the lung up to <b>1 cm</b> (Bourgouin et al., AJR 2021), with '
    'cryoablation up to 2 cm (Aoki et al., BMC Cancer 2026).',
    'Surgery is not possible or not wanted, also for recurrence after earlier surgery or radiotherapy (Pal et al., AJR '
    '2024); a treatment-free interval of at least 12 months is favourable (Burkhard-Meier et al., Eur J Surg Oncol 2024).',
]
nl['lim'] = [
    'Laesies groter dan 1 tot 2 cm: duidelijk meer lokale progressie (Bourgouin et al., AJR 2021; Aoki et al., BMC '
    'Cancer 2026).',
    'Niet bewezen is dat lokale behandeling het leven verlengt: de overleving in de series weerspiegelt selectie, ook '
    'na correctie met propensity scores (Falk et al., Clin Oncol 2015). Na volledige RFA kregen 23 van 27 patiënten '
    'nieuwe longmetastasen of lokaal recidief (Nakamura et al., Int J Clin Oncol 2026).',
    'Synchrone of uitgebreide metastasering: volgens de ESMO-richtlijn is chemotherapie dan de standaard.',
]
en['lim'] = [
    'Lesions larger than 1 to 2 cm: clearly more local progression (Bourgouin et al., AJR 2021; Aoki et al., BMC '
    'Cancer 2026).',
    'It is not proven that local treatment prolongs life: survival in the series reflects selection, also after '
    'propensity score adjustment (Falk et al., Clin Oncol 2015). After complete RFA 23 of 27 patients developed new '
    'lung metastases or local relapse (Nakamura et al., Int J Clin Oncol 2026).',
    'Synchronous or extensive metastatic disease: according to the ESMO guideline chemotherapy is then the standard.',
]

# ---------- alternatieven ----------
nl['alts'] = [
    ['Metastasectomie',
     'Standaard bij metachrone, resectabele longmetastasen als alle laesies verwijderd kunnen worden (ESMO [IV, B]); '
     '5-jaarsoverleving 20 tot 58% in geselecteerde series (Stamenovic et al., J Thorac Dis 2021).'],
    ['Stereotactische radiotherapie (SBRT)',
     'Niet-invasief, ook bij centraal gelegen laesies; in een meta-analyse lokale controle 91% na 2 jaar en toxiciteit '
     'graad 3 tot 5 bij 0,1% (Singh et al., J Radiosurg SBRT 2025). Een systematische review vond na SBRT en '
     'metastasectomie een niet significant verschillende 5-jaarsoverleving, 31,6% tegen 37,8% (Kretzschmar et al., '
     'Clin Transl Radiat Oncol 2025).'],
    ['Systemische therapie',
     'Standaard bij synchrone of uitgebreide metastasering (ESMO [I, A] bij niet-resectabele ziekte); lokale '
     'behandeling kan aanvullend zijn bij oligoprogressie.'],
    ['Actief afwachten',
     'Bij indolente histologie of trage groei kan een periode van observatie de biologie laten zien voordat lokaal '
     'wordt behandeld.'],
]
en['alts'] = [
    ['Metastasectomy',
     'Standard for metachronous, resectable lung metastases if all lesions can be removed (ESMO [IV, B]); 5-year '
     'survival 20 to 58% in selected series (Stamenovic et al., J Thorac Dis 2021).'],
    ['Stereotactic body radiotherapy (SBRT)',
     'Non-invasive, also for centrally located lesions; in a meta-analysis local control 91% at 2 years and grade 3 to '
     '5 toxicity in 0.1% (Singh et al., J Radiosurg SBRT 2025). A systematic review found a not significantly '
     'different 5-year survival after SBRT and metastasectomy, 31.6% versus 37.8% (Kretzschmar et al., Clin Transl '
     'Radiat Oncol 2025).'],
    en['alts'][2] if en['alts'][2][0].startswith('Systemic') else ['Systemic therapy', en['alts'][2][1]],
    en['alts'][3],
]

# ---------- resultaten (platte lijst, hooguit zes) ----------
nl['results'] = [
    'Longmetastasen, RFA (22 patiënten, 55 laesies): lokale controle <b>95%</b>, overleving 94% na 2 jaar en 85% na 3 jaar (Koelblinger et al., Cardiovasc Intervent Radiol 2014).',
    'Longmetastasen, microwave tegenover cryo (27 patiënten, 65 tumoren): 2-jaars lokale controle tot 1 cm <b>95% en 98%</b>, groter dan 1 cm 62% en 79%; thoraxdrain in 23% van de sessies (Bourgouin et al., AJR 2021).',
    'Levermetastasen (55 patiënten, 84 laesies, mediaan 1,8 cm): lokale progressievrije overleving <b>83% na 1 jaar en 80% na 2 jaar</b>, complicaties 3,6% (Awad et al., Cancer 2024).',
    'Recidief of metastasen, cryoablatie (141 patiënten, 250 laesies): lokale progressievrije overleving <b>86% na 1 jaar en 80% na 2 jaar</b>, complicaties 2% (Pal et al., AJR 2024).',
    'Longmetastasen, RFA met lange follow-up (52 patiënten, 266 tumoren): lokale progressie 11%; 5-jaarsoverleving <b>51,4% na volledige behandeling tegen 10,7%</b> bij onvolledige behandeling (Nakamura et al., Int J Clin Oncol 2026).',
    'Ter vergelijking, stereotactische radiotherapie bij longmetastasen (meta-analyse, 533 patiënten): lokale controle <b>91% na 2 jaar</b>, toxiciteit graad 3 tot 5 0,1% (Singh et al., J Radiosurg SBRT 2025); metastasectomie tegenover SBRT (58 studies): 3-jaars lokale controle 89,6% tegen 87,8% (Kretzschmar et al., Clin Transl Radiat Oncol 2025).',
]
en['results'] = [
    'Lung metastases, RFA (22 patients, 55 lesions): local control <b>95%</b>, survival 94% at 2 years and 85% at 3 years (Koelblinger et al., Cardiovasc Intervent Radiol 2014).',
    'Lung metastases, microwave versus cryo (27 patients, 65 tumours): 2-year local control up to 1 cm <b>95% and 98%</b>, larger than 1 cm 62% and 79%; chest tube in 23% of sessions (Bourgouin et al., AJR 2021).',
    'Liver metastases (55 patients, 84 lesions, median 1.8 cm): local progression-free survival <b>83% at 1 year and 80% at 2 years</b>, complications 3.6% (Awad et al., Cancer 2024).',
    'Recurrence or metastases, cryoablation (141 patients, 250 lesions): local progression-free survival <b>86% at 1 year and 80% at 2 years</b>, complications 2% (Pal et al., AJR 2024).',
    'Lung metastases, RFA with long follow-up (52 patients, 266 tumours): local progression 11%; 5-year survival <b>51.4% after complete treatment versus 10.7%</b> after incomplete treatment (Nakamura et al., Int J Clin Oncol 2026).',
    'For comparison, stereotactic radiotherapy for lung metastases (meta-analysis, 533 patients): local control <b>91% at 2 years</b>, grade 3 to 5 toxicity 0.1% (Singh et al., J Radiosurg SBRT 2025); metastasectomy versus SBRT (58 studies): 3-year local control 89.6% versus 87.8% (Kretzschmar et al., Clin Transl Radiat Oncol 2025).',
]

# ---------- vergelijking: microwave tegen cryoablatie (enige studie die zelf vergelijkt) ----------
nl['vgl_sam'] = {
    'cryo|mwa': ('In de enige vergelijking (27 patiënten, 65 longmetastasen, retrospectief) was de lokale controle na '
                 '2 jaar tot 1 cm 95% na microwave tegen 98% na cryoablatie, en groter dan 1 cm 62% tegen 79%; de '
                 'modaliteit hing niet samen met lokale progressie (p=0,86) (Bourgouin et al., AJR 2021). Dit berust op '
                 'één studie.')}
en['vgl_sam'] = {
    'cryo|mwa': ('In the only comparison (27 patients, 65 lung metastases, retrospective) 2-year local control up to '
                 '1 cm was 95% after microwave versus 98% after cryoablation, and larger than 1 cm 62% versus 79%; the '
                 'modality was not associated with local progression (p=0.86) (Bourgouin et al., AJR 2021). This rests '
                 'on one study.')}
nl['vgl_res'] = {BOURG: 'Lokale controle na 2 jaar tot 1 cm 95% na microwave tegen 98% na cryoablatie, groter dan 1 cm '
                        '62% tegen 79%; modaliteit niet geassocieerd met progressie (p=0,86).'}
en['vgl_res'] = {BOURG: '2-year local control up to 1 cm 95% after microwave versus 98% after cryoablation, larger than '
                        '1 cm 62% versus 79%; modality not associated with progression (p=0.86).'}
nl['vgl_pop'] = {BOURG: 'long'}
en['vgl_pop'] = {BOURG: 'long'}

# ---------- resultaten per indicatie ----------
nl['res_groepen'] = [
    {'id': 'long', 'titel': 'Longmetastasen', 'regels': [
        {'m': 'Lokale controle na 2 jaar, metastasen tot 1 cm', 'g': '95 tot 98%',
         'b': 'Groter dan 1 cm 62 tot 79%; microwave en cryoablatie (Bourgouin et al., AJR 2021)'},
        {'m': 'Lokale controle na RFA', 'g': '95%',
         'b': '52 van 55 metastasen, mediaan 0,7 cm (Koelblinger et al., Cardiovasc Intervent Radiol 2014)'},
        {'m': 'Cryoablatie onder lokale verdoving: effectiviteit na 5 jaar', 'g': '79,1%',
         'b': 'Beter tot 2 cm (p=0,024); 28 niet-operabele patiënten (Aoki et al., BMC Cancer 2026)'},
        {'m': '5-jaarsoverleving na volledige RFA', 'g': '51,4%',
         'b': 'Tegen 10,7% bij onvolledige behandeling; lokale progressie bij 11% van de tumoren (Nakamura et al., Int J Clin Oncol 2026)'},
    ], 'vgl_sam': {'cryo|mwa': {
        'k': 'Geen significant verschil in lokale progressie tussen microwave en cryoablatie; boven 1 cm lag de lokale controle na cryoablatie hoger. Eén kleine, niet-gecorrigeerde studie.',
        'l': 'Na 2 jaar tot 1 cm 95% na microwave tegen 98% na cryoablatie, groter dan 1 cm 62% tegen 79%; modaliteit niet geassocieerd met progressie (p=0,86) (Bourgouin et al., AJR 2021).',
        'b': 'Complicaties tot graad 3 in 44% van de sessies en een thoraxdrain in 23%, voor beide technieken samen; geen graad 4 of 5 (Bourgouin et al., AJR 2021).',
        'n': 'Dit berust op één retrospectieve studie (27 patiënten); de technieken zijn niet gerandomiseerd toegewezen.'}}},
    {'id': 'lever', 'titel': 'Lever, weke delen en recidief', 'regels': [
        {'m': 'Levermetastasen: lokale progressievrije overleving na 2 jaar', 'g': '80%',
         'b': 'Na 1 jaar 83%; 55 patiënten, mediaan 1,8 cm; leiomyosarcoom en GIST 89% tegen 82% (p=0,35) (Awad et al., Cancer 2024)'},
        {'m': 'Cryoablatie van recidief of metastasen: lokale progressievrije overleving na 2 jaar', 'g': '80%',
         'b': 'Na 1 jaar 86%; 141 patiënten, 250 laesies (Pal et al., AJR 2024)'},
    ], 'vgl_sam': {}},
    {'id': 'overleving', 'titel': 'Overleving en systemische therapie', 'regels': [
        {'m': 'Mediane overleving met lokale behandeling', 'g': '45,3 maanden',
         'b': 'Tegen 12,6 maanden zonder (HR 0,47), met propensity scores; vooral chirurgie, ablatie niet apart; 281 patiënten (Falk et al., Clin Oncol 2015)'},
        {'m': 'Lokale therapie anders dan chirurgie of radiotherapie: overleving', 'g': 'HR 3,87',
         'b': 'Kortere overleving na de eerste lokale behandeling (p=0,025); 246 patiënten, niet gerandomiseerd (Burkhard-Meier et al., Eur J Surg Oncol 2024)'},
        {'m': 'Ablatie na stabiele ziekte op chemotherapie: mediane progressievrije overleving', 'g': '19,74 maanden',
         'b': 'Fase II, vroegtijdig gestopt na 8 patiënten (Hirbe et al., Oncologist 2018)'},
        {'m': 'Cryoablatie bij ipilimumab en nivolumab: objectieve respons', 'g': '4%',
         'b': '11% volgens irRECIST; 27 evalueerbare patiënten, geen hogere respons (Bui et al., Clin Cancer Res 2023)'},
    ], 'vgl_sam': {}},
    {'id': 'alg', 'titel': 'Veiligheid en techniek', 'regels': [
        {'m': 'Complicaties na cryoablatie', 'g': '2%',
         'b': '4 van 217 procedures, 3 majeur (Pal et al., AJR 2024); na leverablatie 3,6% (Awad et al., Cancer 2024)'},
        {'m': 'Thoraxdrain na longablatie', 'g': '23%',
         'b': 'Complicaties tot graad 3 in 44% van de sessies, geen graad 4 of 5 (Bourgouin et al., AJR 2021)'},
        {'m': 'Bijwerkingen van graad 3 of hoger, cryoablatie onder lokale verdoving', 'g': '0 van 53',
         'b': 'Graad 1 of 2 in 58,5% van de sessies (Aoki et al., BMC Cancer 2026)'},
        {'m': 'Lokale progressie bij onvoldoende ijsbaldekking', 'g': 'HR 7,34',
         'b': 'Doel: ijsbal met een marge van minstens 5 mm; voldoende bij 82% van de laesies (Pal et al., AJR 2024)'},
    ], 'vgl_sam': {}},
]
en['res_groepen'] = [
    {'id': 'long', 'titel': 'Lung metastases', 'regels': [
        {'m': 'Local control at 2 years, metastases up to 1 cm', 'g': '95 to 98%',
         'b': 'Larger than 1 cm 62 to 79%; microwave and cryoablation (Bourgouin et al., AJR 2021)'},
        {'m': 'Local control after RFA', 'g': '95%',
         'b': '52 of 55 metastases, median 0.7 cm (Koelblinger et al., Cardiovasc Intervent Radiol 2014)'},
        {'m': 'Cryoablation under local anaesthesia: efficacy at 5 years', 'g': '79.1%',
         'b': 'Better up to 2 cm (p=0.024); 28 inoperable patients (Aoki et al., BMC Cancer 2026)'},
        {'m': '5-year survival after complete RFA', 'g': '51.4%',
         'b': 'Versus 10.7% after incomplete treatment; local progression in 11% of tumours (Nakamura et al., Int J Clin Oncol 2026)'},
    ], 'vgl_sam': {'cryo|mwa': {
        'k': 'No significant difference in local progression between microwave and cryoablation; above 1 cm local control was higher after cryoablation. One small, unadjusted study.',
        'l': 'At 2 years up to 1 cm 95% after microwave versus 98% after cryoablation, larger than 1 cm 62% versus 79%; modality not associated with progression (p=0.86) (Bourgouin et al., AJR 2021).',
        'b': 'Complications up to grade 3 in 44% of sessions and a chest tube in 23%, for both techniques together; no grade 4 or 5 (Bourgouin et al., AJR 2021).',
        'n': 'This rests on one retrospective study (27 patients); the techniques were not randomly assigned.'}}},
    {'id': 'lever', 'titel': 'Liver, soft tissue and recurrence', 'regels': [
        {'m': 'Liver metastases: local progression-free survival at 2 years', 'g': '80%',
         'b': 'At 1 year 83%; 55 patients, median 1.8 cm; leiomyosarcoma and GIST 89% versus 82% (p=0.35) (Awad et al., Cancer 2024)'},
        {'m': 'Cryoablation of recurrence or metastases: local progression-free survival at 2 years', 'g': '80%',
         'b': 'At 1 year 86%; 141 patients, 250 lesions (Pal et al., AJR 2024)'},
    ], 'vgl_sam': {}},
    {'id': 'overleving', 'titel': 'Survival and systemic therapy', 'regels': [
        {'m': 'Median survival with local treatment', 'g': '45.3 months',
         'b': 'Versus 12.6 months without (HR 0.47), with propensity scores; mainly surgery, ablation not separate; 281 patients (Falk et al., Clin Oncol 2015)'},
        {'m': 'Local therapy other than surgery or radiotherapy: survival', 'g': 'HR 3.87',
         'b': 'Shorter survival after the first local treatment (p=0.025); 246 patients, not randomised (Burkhard-Meier et al., Eur J Surg Oncol 2024)'},
        {'m': 'Ablation after stable disease on chemotherapy: median progression-free survival', 'g': '19.74 months',
         'b': 'Phase II, stopped early after 8 patients (Hirbe et al., Oncologist 2018)'},
        {'m': 'Cryoablation with ipilimumab and nivolumab: objective response', 'g': '4%',
         'b': '11% by irRECIST; 27 evaluable patients, no higher response (Bui et al., Clin Cancer Res 2023)'},
    ], 'vgl_sam': {}},
    {'id': 'alg', 'titel': 'Safety and technique', 'regels': [
        {'m': 'Complications after cryoablation', 'g': '2%',
         'b': '4 of 217 procedures, 3 major (Pal et al., AJR 2024); after liver ablation 3.6% (Awad et al., Cancer 2024)'},
        {'m': 'Chest tube after lung ablation', 'g': '23%',
         'b': 'Complications up to grade 3 in 44% of sessions, no grade 4 or 5 (Bourgouin et al., AJR 2021)'},
        {'m': 'Grade 3 or higher adverse events, cryoablation under local anaesthesia', 'g': '0 of 53',
         'b': 'Grade 1 or 2 in 58.5% of sessions (Aoki et al., BMC Cancer 2026)'},
        {'m': 'Local progression with inadequate ice-ball coverage', 'g': 'HR 7.34',
         'b': 'Target: ice ball with a margin of at least 5 mm; adequate in 82% of lesions (Pal et al., AJR 2024)'},
    ], 'vgl_sam': {}},
]
nl['res_noot'] = ('Het bewijs bestaat uit retrospectieve series met gemengde histologie, vaak uit één centrum; de '
                  'overleving weerspiegelt vooral selectie. Gerandomiseerde vergelijkingen met metastasectomie of '
                  'stereotactische radiotherapie ontbreken.')
en['res_noot'] = ('The evidence consists of retrospective series with mixed histology, often from a single centre; '
                  'survival mainly reflects selection. Randomised comparisons with metastasectomy or stereotactic '
                  'radiotherapy are lacking.')

# ---------- richtlijn ----------
nl['gl_kort'] = {ESMO: (
    'Bij metachrone, resectabele longmetastasen zonder ziekte buiten de long is chirurgie de standaard als alle '
    'laesies verwijderd kunnen worden [IV, B]; andere geschikte lokale technieken kunnen worden overwogen, bij '
    'geïsoleerde longmetastasen ook stereotactische radiotherapie. Bij synchrone longmetastasen is chemotherapie de '
    'standaard [III, B], en ook bij niet-resectabele ziekte in en buiten de long [I, A]; percutane ablatie wordt niet '
    'bij naam genoemd.')}
en['gl_kort'] = {ESMO: (
    'For metachronous, resectable lung metastases without extrapulmonary disease surgery is standard if all lesions '
    'can be removed [IV, B]; other appropriate local techniques can be considered, and for isolated lung metastases '
    'also stereotactic radiotherapy. For synchronous lung metastases chemotherapy is standard [III, B], as it is for '
    'non-resectable pulmonary and extrapulmonary disease [I, A]; percutaneous ablation is not named.')}

# ---------- positie: korter, geen vergelijking tussen losse studies ----------
pos = c['pos'][KID]
pos['nl'] = {'g': 'Lokale optie naast metastasectomie en SBRT. ESMO noemt chirurgie de standaard bij resectabele '
                  'longmetastasen [IV, B] en laat andere lokale technieken toe; percutane ablatie wordt niet bij naam '
                  'genoemd.',
             'l': '',
             'v': 'Geen studie vergelijkt ablatie rechtstreeks met metastasectomie of SBRT.'}
pos['en'] = {'g': 'Local option alongside metastasectomy and SBRT. ESMO calls surgery standard for resectable lung '
                  'metastases [IV, B] and allows other local techniques; percutaneous ablation is not named.',
             'l': '',
             'v': 'No study compares ablation directly with metastasectomy or SBRT.'}

c['bijgewerkt'] = DATUM
with open(P('content.json'), 'w', encoding='utf-8') as f:
    json.dump(c, f, ensure_ascii=False, indent=1)
    f.write('\n')

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
vc['pubs']['doi.org/10.1016/j.clon.2014.09.010'] = {
    'vs': [], 'reden': 'lokale behandeling (vooral chirurgie, ook RFA en radiotherapie) tegen geen lokale behandeling; '
                       'geen aparte ablatie-arm, dus geen vergelijking ablatie tegen chirurgie; staat als resultaatregel',
    'door': 'paginamodel ' + DATUM}
vc['pubs']['doi.org/10.1016/j.ctro.2025.101097'] = {
    'vs': [], 'reden': 'vergelijkt SBRT met metastasectomie, zonder IR-arm; staat als context bij de alternatieven',
    'door': 'paginamodel ' + DATUM}
vc['pubs'][BOURG] = dict(vc['pubs'].get(BOURG) or {}, vs=['cryo', 'mwa'],
                         reden=(vc['pubs'].get(BOURG) or {}).get('reden', 'microwave tegen cryoablatie'),
                         door=(vc['pubs'].get(BOURG) or {}).get('door', 'paginamodel ' + DATUM))
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- paginamodel en nagelopen ----------
pm = laad('pipeline/paginamodel.json')
for r in pm['paginas']:
    if r['id'] == KID:
        r.update(status='af', datum=DATUM, voordelen=True, opzet2=True, notities=(
            'Werker 6, 2026-12-19: alle stappen plus lay 2. Richtlijn ESMO-EURACAN-GENTURIS 2021 nagelezen in de volledige '
            'tekst (repositorykopie; de uitgeverspagina was niet bereikbaar). Singh et al. (J Radiosurg SBRT 2025) '
            'nagelezen op PMC. Vergelijkingen: Falk et al. (lokale behandeling tegen geen) en Kretzschmar et al. (SBRT '
            'tegen metastasectomie) vastgelegd als geen IR-vergelijking; alleen microwave tegen cryoablatie (Bourgouin) '
            'blijft, met vgl_sam. Voordelencheck: onderbouwd zijn lokale verdoving en herhaalbaarheid (Aoki), '
            'complicaties (Pal, Awad) en tijd zonder chemotherapie (Awad); kanttekening thoraxdrain 23% (Bourgouin). '
            'Niet te onderbouwen met vergelijkende getallen: opnameduur, kosten, herstel, bloedverlies, tijd tot '
            'herstart systemische therapie, dagbehandeling en orgaanfunctie tegenover metastasectomie of SBRT; geen '
            'sarcoomspecifieke kostenstudie gevonden (archief en WebSearch). Ongunstig zichtbaar: Burkhard-Meier '
            '(overige lokale therapie HR 3,87), Bui (cryoablatie plus immunotherapie, respons 4%), thoraxdrain 23%. '
            'Geen nl_regel: geen Nederlandse richtlijn op de pagina; mogelijke aanvulling: richtlijn Wekedelentumoren '
            '(richtlijnendatabase) en nagaan of ESMO een nieuwere versie heeft. Mogelijke sleutelstudie voor een '
            'volgende ronde: CT-guided microwave ablation for large inoperable pulmonary metastases from sarcoma '
            '(BJR 2026, 10.1093/bjr/tqag088, in het archief).'))
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar')
