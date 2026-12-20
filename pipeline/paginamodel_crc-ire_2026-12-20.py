#!/usr/bin/env python3
"""Inhaalslag paginamodel: crc-ire (2026-12-20, werker 1). Alle stappen plus nieuwe opzet (lay 2).
Herhaalbaar: zet velden op een vaste waarde. Getallen komen letterlijk uit de abstracts in
data/bronnen/abstracts.json (COLDFIRE-2, COLDFIRE-I, Distelmaier 2017, Nieuwenhuizen 2022, Narayanan 2024,
van der Lei 2026) of staan al in de samenvatting op de pagina (Cancers 2023, J Interv Med 2022).
Richtlijnen (richtlijnendatabase, CIRSE 2020) waren niet te openen; gl_kort volgt het bestaande, concrete standpunt."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-20'
KID = 'crc-ire'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', (u or '').lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U = {
    'coldfire2': 'https://pubs.rsna.org/doi/full/10.1148/radiol.2021203089',
    'nieuwenhuizen': 'https://link.springer.com/article/10.1007/s11912-022-01248-6',
    'coldfire1': 'https://doi.org/10.1007/s00330-014-3259-x',
    'distelmaier': 'https://doi.org/10.1148/radiol.2017161561',
    'review': 'https://www.mdpi.com/2072-6694/15/9/2428',
    'narayanan': 'https://doi.org/10.1016/j.jvir.2024.08.021',
    'vdlei': 'https://doi.org/10.1007/s00270-026-04617-x',
    'jimed': 'https://doi.org/10.1016/j.jimed.2022.03.010',
}
NLR = ('https://richtlijnendatabase.nl/richtlijn/colorectaal_carcinoom_crc/gemetastaseerd_colorectaalcarcinoom_crc/'
       'locoregionale_behandeling_levermetastasen.html')
CIRSE = 'https://doi.org/10.1007/s00270-020-02471-z'


def rij(t, sleutel):
    for lst in ('core', 'latest'):
        for r in t[lst]:
            if sl(r[2]) == sl(U[sleutel]):
                return r
    raise KeyError(sleutel)


# ---------- literatuur: samenvattingen gelijkgetrokken met het abstract ----------
# Nieuwenhuizen: '27 studies' en '26 tot 39 maanden' staan niet in het abstract; 8 series thermale ablatie wel.
rij(nl, 'nieuwenhuizen')[3] = (
    '<b>Opzet:</b> systematische review en meta-analyse naar thermale ablatie, IRE en stereotactische radiotherapie '
    '(SABR) bij niet-resectabele colorectale levermetastasen van intermediaire grootte (3 tot 5 cm); vergelijkende '
    'studies of gerandomiseerde trials werden niet gevonden. <b>Resultaten:</b> lokale controle per patiënt 22 tot 90% '
    'over alle technieken: 22 tot 89% voor thermale ablatie (8 series), 44% voor IRE (1 serie) en 67 tot 90% voor SABR '
    '(1 serie), afhankelijk van de dosis; sterke heterogeniteit. <b>Conclusie:</b> de auteurs stellen dat de '
    'beschikbare evidentie geen enkele claim van superioriteit van één techniek onderbouwt.')
rij(en, 'nieuwenhuizen')[3] = (
    '<b>Design:</b> systematic review and meta-analysis of thermal ablation, IRE and stereotactic ablative body '
    'radiotherapy (SABR) for unresectable intermediate-size (3 to 5 cm) colorectal liver metastases; no comparative '
    'studies or randomised trials were found. <b>Results:</b> per-patient local control 22 to 90% across all techniques: '
    '22 to 89% for thermal ablation (8 series), 44% for IRE (1 series) and 67 to 90% for SABR (1 series), depending on '
    'dose; substantial heterogeneity. <b>Conclusion:</b> the authors state that the available evidence does not '
    'substantiate any claim of superiority of one technique over another.')
for t in (nl, en):
    rij(t, 'nieuwenhuizen')[6] = {"d": "meta", "t": "C"}
# Distelmaier: het abstract spreekt van milde tot matige cholestase, niet van galwegstricturen; naaldkanaal erbij.
rij(nl, 'distelmaier')[3] = (
    '<b>Opzet:</b> prospectieve monocenter studie bij 29 patiënten met 43 kwaadaardige levertumoren (35 metastasen) '
    'direct naast grote poort- of leveraders, ongeschikt voor RFA of microwave-ablatie, behandeld met CT-geleide IRE. '
    '<b>Resultaten:</b> volledige ablatie bij 40 van de 43 tumoren (93%), met een veiligheidsmarge van 5 tot 10 mm; '
    'alle aangrenzende vaten bleven doorbloed. Van 13 intrahepatische recidieven lagen er 2 in de ablatiezone en 11 '
    'langs het naaldkanaal (naaldkanaalmetastasen bij 26% van de behandelde tumoren). Milde tot matige cholestase bij 5 '
    'van de 21 patiënten (24%) met een tumor naast de poortader, 2 tot 6 weken na IRE; gemiddelde follow-up 24 maanden.')
rij(en, 'distelmaier')[3] = (
    '<b>Design:</b> prospective single-centre study in 29 patients with 43 malignant liver tumours (35 metastases) '
    'directly adjacent to major portal or hepatic veins, unsuitable for RFA or microwave ablation, treated with CT-guided '
    'IRE. <b>Results:</b> complete ablation in 40 of 43 tumours (93%), with a safety margin of 5 to 10 mm; all adjacent '
    'vessels remained perfused. Of 13 intrahepatic recurrences, 2 were in the ablation zone and 11 along the needle tract '
    '(needle tract seeding in 26% of treated tumours). Mild to moderate cholestasis in 5 of 21 patients (24%) with a '
    'tumour adjacent to the portal vein, 2 to 6 weeks after IRE; mean follow-up 24 months.')

# ---------- richtlijnen: niet te openen; gl_kort volgt het bestaande, concrete standpunt ----------
nl['gl_kort'] = {
    NLR: 'Overweeg radio-embolisatie (SIRT), stereotactische radiotherapie (SBRT) of IRE bij levermetastasen die niet '
         'in aanmerking komen voor resectie of thermale ablatie. IRE staat daarmee na resectie en thermale ablatie, '
         'niet ervoor.',
    CIRSE: 'Gaat over thermale ablatie van levertumoren. De ablatiemarge is een onafhankelijke voorspeller van lokale '
           'progressie; nabij grote vaten en galwegen is thermale ablatie beperkt, het probleem waarvoor IRE bedoeld is.',
}
en['gl_kort'] = {
    NLR: 'Consider radioembolisation (SIRT), stereotactic radiotherapy (SBRT) or IRE for liver metastases not amenable '
         'to resection or thermal ablation. IRE thus comes after resection and thermal ablation, not before them.',
    CIRSE: 'Concerns thermal ablation of liver tumours. The ablation margin is an independent predictor of local '
           'progression; near large vessels and bile ducts thermal ablation is limited, the problem IRE is meant to solve.',
}

# ---------- kop ----------
nl['lay'] = en['lay'] = 2
nl['naam_kort'] = en['naam_kort'] = 'IRE'
nl['grade'] = ('Bewijs: één eenarmige fase 2-trial (COLDFIRE-2) en retrospectieve series uit expertcentra; geen '
               'gerandomiseerde vergelijking bij colorectale levermetastasen, alleen een kleine RCT tegen RFA bij '
               'gemengde levertumoren')
en['grade'] = ('Evidence: one single-arm phase 2 trial (COLDFIRE-2) and retrospective series from expert centres; no '
               'randomised comparison in colorectal liver metastases, only a small RCT against RFA in mixed liver tumours')
nl['date'] = 'Herzien: 20 dec 2026 · v1.1'
en['date'] = 'Reviewed: 20 Dec 2026 · v1.1'

# ---------- kernboodschap ----------
nl['bl'] = (
    'IRE is een niet-thermale ablatie voor colorectale levermetastasen tot 5 cm die niet resectabel en niet veilig '
    'thermisch te ableren zijn, meestal door ligging bij grote vaten of galwegen.\n\n'
    'In de eenarmige fase 2-trial COLDFIRE-2 was na 1 jaar 68% van de patiënten vrij van lokale progressie, boven de '
    'vooraf gestelde drempel van 50% (Meijerink et al., Radiology 2021). Een retrospectieve studie in drie '
    'expertcentra wijst op duurzame lokale controle, het best tot 3 cm (van der Lei et al., Cardiovasc Intervent Radiol '
    '2026). Een gerandomiseerde vergelijking met thermale ablatie of SBRT ontbreekt; COLDFIRE-III vergelijkt IRE met '
    'SBRT.')
en['bl'] = (
    'IRE is a non-thermal ablation for colorectal liver metastases up to 5 cm that are neither resectable nor safely '
    'ablatable with heat, usually because they lie next to large vessels or bile ducts.\n\n'
    'In the single-arm phase 2 COLDFIRE-2 trial, 68% of patients were free of local progression at 1 year, above the '
    'prespecified 50% threshold (Meijerink et al., Radiology 2021). A retrospective study in three expert centres '
    'suggests durable local control, best up to 3 cm (van der Lei et al., Cardiovasc Intervent Radiol 2026). A '
    'randomised comparison with thermal ablation or SBRT is lacking; COLDFIRE-III compares IRE with SBRT.')

# ---------- positie ----------
pos = c['pos'][KID]
pos['nl']['g'] = ('Optie voor laesies buiten het bereik van resectie en thermale ablatie: de Nederlandse richtlijn (2025) '
                  'noemt IRE daar naast SIRT en SBRT.')
pos['en']['g'] = ('An option for lesions beyond the reach of resection and thermal ablation: the Dutch guideline (2025) '
                  'names IRE there alongside SIRT and SBRT.')
pos['nl']['l'] = ''
pos['en']['l'] = ''

# ---------- voordelen (voordelencheck: geen vergelijkend getal; eigenschappen met het IR-getal) ----------
BRONNEN = [
    {'t': 'Distelmaier et al., Radiology 2017', 'u': U['distelmaier']},
    {'t': 'van der Lei et al., Cardiovasc Intervent Radiol 2026', 'u': U['vdlei']},
    {'t': 'Narayanan et al., J Vasc Interv Radiol 2024', 'u': U['narayanan']},
    {'t': 'COLDFIRE-2 (Meijerink et al., Radiology 2021)', 'u': U['coldfire2']},
    {'t': 'J Interv Med 2022 (IRE tegen RFA)', 'u': U['jimed']},
]
nl['sterk'] = {
    'punten': [
        '<b>Vaten blijven gespaard</b>: bij 43 tumoren direct naast grote poort- of leveraders, ongeschikt voor RFA of '
        'microwave, bleven alle aangrenzende vaten doorbloed (Distelmaier et al., Radiology 2017).',
        '<b>Korte opname en herhaalbaar</b>: mediane opnameduur 1 dag (van der Lei et al., Cardiovasc Intervent Radiol '
        '2026) en 1 nacht (Narayanan et al., J Vasc Interv Radiol 2024). Een recidief kan opnieuw worden behandeld: 50 '
        'patiënten kregen 62 procedures (COLDFIRE-2).',
        '<b class="kant">Kanttekening</b>: complicaties bij 40% van de procedures en één overlijden (COLDFIRE-2); in een '
        'kleine RCT bij gemengde levertumoren kwamen graad IV- en V-complicaties alleen na IRE voor, elk 8,3% tegen 0% '
        'na RFA (J Interv Med 2022).',
    ],
    'bronnen': BRONNEN,
    'kort': [
        ['Vaatsparend', 'alle vaten doorbloed naast 43 perivasculaire tumoren'],
        ['Korte opname', 'mediaan 1 dag na percutane IRE'],
        ['Herhaalbaar', '62 procedures bij 50 patiënten in COLDFIRE-2'],
    ],
}
en['sterk'] = {
    'punten': [
        '<b>Vessels are spared</b>: in 43 tumours directly adjacent to major portal or hepatic veins, unsuitable for RFA '
        'or microwave, all adjacent vessels remained perfused (Distelmaier et al., Radiology 2017).',
        '<b>Short stay and repeatable</b>: median hospital stay 1 day (van der Lei et al., Cardiovasc Intervent Radiol '
        '2026) and 1 night (Narayanan et al., J Vasc Interv Radiol 2024). A recurrence can be treated again: 50 patients '
        'received 62 procedures (COLDFIRE-2).',
        '<b class="kant">Caveat</b>: complications in 40% of procedures and one death (COLDFIRE-2); in a small RCT in '
        'mixed liver tumours, grade IV and V complications occurred only after IRE, 8.3% each versus 0% after RFA '
        '(J Interv Med 2022).',
    ],
    'bronnen': [dict(b, t=b['t'].replace('IRE tegen RFA', 'IRE versus RFA')) for b in BRONNEN],
    'kort': [
        ['Vessel-sparing', 'all vessels perfused next to 43 perivascular tumours'],
        ['Short stay', 'median 1 day after percutaneous IRE'],
        ['Repeatable', '62 procedures in 50 patients in COLDFIRE-2'],
    ],
}

nl['nl_regel'] = ('<b>In Nederland</b> noemt de <a href="' + NLR + '" target="_blank" rel="noopener">richtlijn '
                  'Colorectaal carcinoom (2025)</a> IRE, naast SIRT en SBRT, als te overwegen optie voor levermetastasen '
                  'die niet in aanmerking komen voor resectie of thermale ablatie.')
en['nl_regel'] = ('<b>In the Netherlands</b> the <a href="' + NLR + '" target="_blank" rel="noopener">colorectal cancer '
                  'guideline (2025)</a> names IRE, alongside SIRT and SBRT, as an option to consider for liver metastases '
                  'not amenable to resection or thermal ablation.')

# ---------- geschikt en minder geschikt ----------
nl['crit'] = [
    'Colorectale levermetastase tot <b>5 cm</b>, niet resectabel en niet thermisch te ableren (COLDFIRE-2; Meijerink et '
    'al., Radiology 2021).',
    '<b>Perivasculair of peribiliair</b>: direct naast grote poort- of leveraders of galwegen, waar het heat-sink-effect '
    'een thermale ablatie onvolledig maakt (Distelmaier et al., Radiology 2017).',
    'Beste lokale controle bij tumoren <b>tot 3 cm</b> (van der Lei et al., Cardiovasc Intervent Radiol 2026).',
]
en['crit'] = [
    'Colorectal liver metastasis up to <b>5 cm</b>, neither resectable nor thermally ablatable (COLDFIRE-2; Meijerink '
    'et al., Radiology 2021).',
    '<b>Perivascular or peribiliary</b>: directly adjacent to major portal or hepatic veins or bile ducts, where the '
    'heat-sink effect makes thermal ablation incomplete (Distelmaier et al., Radiology 2017).',
    'Best local control in tumours <b>up to 3 cm</b> (van der Lei et al., Cardiovasc Intervent Radiol 2026).',
]
nl['lim'] = [
    'Groter dan 3 cm: vaker lokale progressie (HR 2,89; van der Lei et al., Cardiovasc Intervent Radiol 2026); bij 3 tot '
    '5 cm lokale controle 44% in de enige serie (Nieuwenhuizen et al., Curr Oncol Rep 2022).',
    'Naast de poortader cholestase bij 5 van 21 patiënten; groei langs het naaldkanaal bij 26% van de tumoren '
    '(Distelmaier et al., Radiology 2017).',
    'Algehele anesthesie met spierverslapping en ECG-synchronisatie; ritmestoornissen door de pulsen bij 5% (Cancers '
    '2023), in COLDFIRE-2 reden om één behandeling te staken.',
]
en['lim'] = [
    'Larger than 3 cm: more local progression (HR 2.89; van der Lei et al., Cardiovasc Intervent Radiol 2026); at 3 to '
    '5 cm local control 44% in the only series (Nieuwenhuizen et al., Curr Oncol Rep 2022).',
    'Next to the portal vein cholestasis in 5 of 21 patients; growth along the needle tract in 26% of tumours '
    '(Distelmaier et al., Radiology 2017).',
    'General anaesthesia with muscle relaxation and ECG synchronisation; pulse-induced arrhythmia in 5% (Cancers 2023), '
    'in COLDFIRE-2 the reason to stop one treatment.',
]

# ---------- alternatieven: wanneer in beeld, zonder uitkomsten van IRE ----------
nl['alts'] = [
    ['Thermale ablatie', 'Eerste keuze zodra een veilige thermale marge haalbaar is; de Nederlandse richtlijn plaatst IRE '
                         'daarna. Zie de pagina over thermale ablatie.'],
    ['Stereotactische radiotherapie (SBRT)', 'Niet-invasieve lokale optie bij ongunstige ligging; door de Nederlandse '
                                             'richtlijn naast IRE genoemd en de vergelijkingsarm in COLDFIRE-III.'],
    ['Radio-embolisatie (TARE)', 'Bij leverdominante ziekte die niet lokaal-curatief te behandelen is. Zie de pagina over '
                                 'radio-embolisatie.'],
    ['Resectie', 'Standaard bij resectabele ziekte; IRE is bedoeld voor niet-resectabele laesies.'],
    ['Systemische therapie', 'De basis van de behandeling; IRE is een lokale aanvulling.'],
]
en['alts'] = [
    ['Thermal ablation', 'First choice as soon as a safe thermal margin is achievable; the Dutch guideline places IRE '
                         'after it. See the page on thermal ablation.'],
    ['Stereotactic radiotherapy (SBRT)', 'Non-invasive local option for unfavourable locations; named alongside IRE by '
                                         'the Dutch guideline and the comparator arm in COLDFIRE-III.'],
    ['Radioembolisation (TARE)', 'For liver-dominant disease not amenable to local curative-intent treatment. See the '
                                 'page on radioembolisation.'],
    ['Resection', 'Standard in resectable disease; IRE is intended for unresectable lesions.'],
    ['Systemic therapy', 'The backbone of treatment; IRE is a local addition.'],
]

# ---------- resultaten (platte lijst, zes thema's) ----------
nl['results'] = [
    '<b>Lokale controle</b>: na 1 jaar <b>68%</b> van de patiënten vrij van lokale progressie (95% BI 59 tot 84; '
    'COLDFIRE-2; Meijerink et al., Radiology 2021); per tumor 68,2% na 1 en 52,6% na 3 jaar in drie expertcentra (van '
    'der Lei et al., Cardiovasc Intervent Radiol 2026).',
    '<b>Na herbehandeling</b>: lokale controle bij <b>74%</b> van de patiënten (37 van 50; Meijerink et al., Radiology '
    '2021); per tumor 94,8% na 3 jaar (van der Lei et al., Cardiovasc Intervent Radiol 2026).',
    '<b>Tumorgrootte</b>: tot 3 cm na 1 jaar <b>77,5%</b> vrij van lokale progressie, boven 3 cm 37,4% (HR 2,89; '
    'p<0,001; van der Lei et al., Cardiovasc Intervent Radiol 2026); bij 3 tot 5 cm lokale controle 44% in de enige serie '
    '(Nieuwenhuizen et al., Curr Oncol Rep 2022).',
    '<b>Overleving</b>: mediaan <b>2,7 jaar</b> vanaf de eerste IRE (Meijerink et al., Radiology 2021); 5-jaarsoverleving '
    '24,2% (van der Lei et al., Cardiovasc Intervent Radiol 2026). Dit weerspiegelt mede de selectie.',
    '<b>Complicaties</b>: bij <b>40%</b> van de 62 procedures, één overlijden (Meijerink et al., Radiology 2021); 23,0% '
    'zonder graad 5 (van der Lei et al., Cardiovasc Intervent Radiol 2026); gepoolde procedure-gerelateerde sterfte 1,1% '
    '(Cancers 2023).',
    '<b>Galwegen en naaldkanaal</b>: cholestase bij <b>5 van 21</b> patiënten met een tumor naast de poortader en groei '
    'langs het naaldkanaal bij 26% van de tumoren (Distelmaier et al., Radiology 2017).',
]
en['results'] = [
    '<b>Local control</b>: at 1 year <b>68%</b> of patients free of local progression (95% CI 59 to 84; COLDFIRE-2; '
    'Meijerink et al., Radiology 2021); per tumour 68.2% at 1 and 52.6% at 3 years in three expert centres (van der Lei '
    'et al., Cardiovasc Intervent Radiol 2026).',
    '<b>After repeat treatment</b>: local control in <b>74%</b> of patients (37 of 50; Meijerink et al., Radiology '
    '2021); per tumour 94.8% at 3 years (van der Lei et al., Cardiovasc Intervent Radiol 2026).',
    '<b>Tumour size</b>: up to 3 cm <b>77.5%</b> free of local progression at 1 year, above 3 cm 37.4% (HR 2.89; '
    'p<0.001; van der Lei et al., Cardiovasc Intervent Radiol 2026); at 3 to 5 cm local control 44% in the only series '
    '(Nieuwenhuizen et al., Curr Oncol Rep 2022).',
    '<b>Survival</b>: median <b>2.7 years</b> from the first IRE (Meijerink et al., Radiology 2021); 5-year survival '
    '24.2% (van der Lei et al., Cardiovasc Intervent Radiol 2026). This partly reflects selection.',
    '<b>Complications</b>: in <b>40%</b> of the 62 procedures, one death (Meijerink et al., Radiology 2021); 23.0% with no '
    'grade 5 (van der Lei et al., Cardiovasc Intervent Radiol 2026); pooled procedure-related mortality 1.1% (Cancers '
    '2023).',
    '<b>Bile ducts and needle tract</b>: cholestasis in <b>5 of 21</b> patients with a tumour next to the portal vein and '
    'growth along the needle tract in 26% of tumours (Distelmaier et al., Radiology 2017).',
]

# ---------- vergelijkingen ----------
nl['vgl_sam'] = {
    'ire|rfa': ('Dit berust op één studie. In een kleine gerandomiseerde studie bij 24 patiënten met primaire of '
                'secundaire levertumoren was de complete respons 70% na IRE tegen 92,9% na RFA (p=0,48), met graad IV- '
                'en V-complicaties alleen na IRE; de overleving verschilde niet (J Interv Med 2022). Bij colorectale '
                'levermetastasen ontbreekt een vergelijking.'),
}
en['vgl_sam'] = {
    'ire|rfa': ('This rests on one study. In a small randomised study of 24 patients with primary or secondary liver '
                'tumours, complete response was 70% after IRE versus 92.9% after RFA (p=0.48), with grade IV and V '
                'complications only after IRE; survival did not differ (J Interv Med 2022). In colorectal liver '
                'metastases a comparison is lacking.'),
}
nl['vgl_res'] = {
    sl(U['jimed']): 'Complete respons 70% na IRE tegen 92,9% na RFA (p=0,48); graad IV en V elk 8,3% na IRE tegen 0%; '
                    'overleving niet verschillend (p=0,959).',
}
en['vgl_res'] = {
    sl(U['jimed']): 'Complete response 70% after IRE versus 92.9% after RFA (p=0.48); grade IV and V 8.3% each after IRE '
                    'versus 0%; survival not different (p=0.959).',
}

GROEPEN = {
    'nl': [
        {'id': 'irres', 'titel': 'Niet resectabel en niet thermisch ableerbaar',
         'regels': [
             {'m': 'Vrij van lokale progressie na 1 jaar', 'g': '68%',
              'b': 'Per patiënt, 95% BI 59 tot 84; fase 2, 50 patiënten (COLDFIRE-2; Meijerink et al., Radiology 2021)'},
             {'m': 'Lokale controle na herbehandeling', 'g': '74%',
              'b': '37 van 50 patiënten (COLDFIRE-2; Meijerink et al., Radiology 2021)'},
             {'m': 'Vrij van lokale progressie na 3 jaar, per tumor', 'g': '52,6%',
              'b': 'Drie expertcentra, 162 patiënten, retrospectief (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Mediane overleving vanaf de eerste IRE', 'g': '2,7 jaar',
              'b': '95% BI 1,6 tot 3,8; weerspiegelt mede de selectie (Meijerink et al., Radiology 2021)'},
         ],
         'vgl_sam': {}},
        {'id': 'grootte', 'titel': 'Tumorgrootte',
         'regels': [
             {'m': 'Tot 3 cm: vrij van lokale progressie na 1 jaar', 'g': '77,5%',
              'b': '60,3% na 3 jaar (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Boven 3 cm: vrij van lokale progressie na 1 jaar', 'g': '37,4%',
              'b': 'HR 2,89; p<0,001 tegen tot 3 cm (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': '3 tot 5 cm: lokale controle', 'g': '44%',
              'b': 'De enige serie met IRE; thermale ablatie 22 tot 89%, niet vergelijkend (Nieuwenhuizen et al., Curr '
                   'Oncol Rep 2022)'},
         ],
         'vgl_sam': {}},
        {'id': 'alg', 'titel': 'Veiligheid en techniek',
         'regels': [
             {'m': 'Procedures met een complicatie', 'g': '40%',
              'b': '25 van 62; één overlijden door een geïnfecteerd biloom (COLDFIRE-2; Meijerink et al., Radiology 2021)'},
             {'m': 'Bijwerkingen in drie expertcentra', 'g': '23,0%',
              'b': '72,7% graad 1 tot 2, geen graad 5 (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Cholestase bij een tumor naast de poortader', 'g': '5 van 21',
              'b': 'Groei langs het naaldkanaal bij 26% van de tumoren (Distelmaier et al., Radiology 2017)'},
             {'m': 'Mediane opnameduur', 'g': '1 dag',
              'b': 'Van der Lei et al., Cardiovasc Intervent Radiol 2026'},
         ],
         'vgl_sam': {
             'ire|rfa': {
                 'k': 'Geen aantoonbaar verschil met RFA in een kleine RCT bij gemengde levertumoren, met graad IV- en '
                      'V-complicaties alleen na IRE.',
                 'l': 'Complete respons na 90 dagen (mRECIST) 70% na IRE tegen 92,9% na RFA (p=0,48) (J Interv Med 2022).',
                 'o': 'Gemiddelde overleving 17,55 tegen 18,75 maanden; 24-maandsoverleving niet verschillend (p=0,959) '
                      '(J Interv Med 2022).',
                 'b': 'Clavien-Dindo graad IV en V elk 8,3% na IRE tegen 0% na RFA (J Interv Med 2022).',
                 'n': 'Dit berust op één studie van 24 patiënten met primaire of secundaire levertumoren, niet opgezet om '
                      'gelijkwaardigheid aan te tonen.',
             },
         }},
    ],
    'en': [
        {'id': 'irres', 'titel': 'Unresectable and not thermally ablatable',
         'regels': [
             {'m': 'Free of local progression at 1 year', 'g': '68%',
              'b': 'Per patient, 95% CI 59 to 84; phase 2, 50 patients (COLDFIRE-2; Meijerink et al., Radiology 2021)'},
             {'m': 'Local control after repeat treatment', 'g': '74%',
              'b': '37 of 50 patients (COLDFIRE-2; Meijerink et al., Radiology 2021)'},
             {'m': 'Free of local progression at 3 years, per tumour', 'g': '52.6%',
              'b': 'Three expert centres, 162 patients, retrospective (van der Lei et al., Cardiovasc Intervent Radiol '
                   '2026)'},
             {'m': 'Median survival from the first IRE', 'g': '2.7 years',
              'b': '95% CI 1.6 to 3.8; partly reflects selection (Meijerink et al., Radiology 2021)'},
         ],
         'vgl_sam': {}},
        {'id': 'grootte', 'titel': 'Tumour size',
         'regels': [
             {'m': 'Up to 3 cm: free of local progression at 1 year', 'g': '77.5%',
              'b': '60.3% at 3 years (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Above 3 cm: free of local progression at 1 year', 'g': '37.4%',
              'b': 'HR 2.89; p<0.001 versus up to 3 cm (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': '3 to 5 cm: local control', 'g': '44%',
              'b': 'The only IRE series; thermal ablation 22 to 89%, not comparative (Nieuwenhuizen et al., Curr Oncol Rep '
                   '2022)'},
         ],
         'vgl_sam': {}},
        {'id': 'alg', 'titel': 'Safety and technique',
         'regels': [
             {'m': 'Procedures with a complication', 'g': '40%',
              'b': '25 of 62; one death from an infected biloma (COLDFIRE-2; Meijerink et al., Radiology 2021)'},
             {'m': 'Adverse events in three expert centres', 'g': '23.0%',
              'b': '72.7% grade 1 to 2, no grade 5 (van der Lei et al., Cardiovasc Intervent Radiol 2026)'},
             {'m': 'Cholestasis with a tumour next to the portal vein', 'g': '5 of 21',
              'b': 'Growth along the needle tract in 26% of tumours (Distelmaier et al., Radiology 2017)'},
             {'m': 'Median hospital stay', 'g': '1 day',
              'b': 'Van der Lei et al., Cardiovasc Intervent Radiol 2026'},
         ],
         'vgl_sam': {
             'ire|rfa': {
                 'k': 'No demonstrable difference from RFA in a small RCT in mixed liver tumours, with grade IV and V '
                      'complications only after IRE.',
                 'l': 'Complete response at 90 days (mRECIST) 70% after IRE versus 92.9% after RFA (p=0.48) (J Interv Med '
                      '2022).',
                 'o': 'Mean survival 17.55 versus 18.75 months; 24-month survival not different (p=0.959) (J Interv Med '
                      '2022).',
                 'b': 'Clavien-Dindo grade IV and V 8.3% each after IRE versus 0% after RFA (J Interv Med 2022).',
                 'n': 'This rests on one study of 24 patients with primary or secondary liver tumours, not designed to show '
                      'equivalence.',
             },
         }},
    ],
}
nl['res_groepen'] = GROEPEN['nl']
en['res_groepen'] = GROEPEN['en']
POP = {sl(U['jimed']): 'alg'}
nl['vgl_pop'] = dict(POP)
en['vgl_pop'] = dict(POP)
nl['res_noot'] = ('Het bewijs komt uit één eenarmige fase 2-trial en retrospectieve series van geselecteerde patiënten in '
                  'expertcentra; een gerandomiseerde vergelijking bij colorectale levermetastasen ontbreekt. De '
                  'gerandomiseerde COLDFIRE-III vergelijkt IRE met SBRT.')
en['res_noot'] = ('The evidence comes from one single-arm phase 2 trial and retrospective series of selected patients in '
                  'expert centres; a randomised comparison in colorectal liver metastases is lacking. The randomised '
                  'COLDFIRE-III compares IRE with SBRT.')

c['bijgewerkt'] = DATUM
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, reden in [
    (U['jimed'], ['ire', 'rfa'], 'gerandomiseerd, IRE tegenover RFA bij primaire en secundaire levertumoren'),
    (U['nieuwenhuizen'], [], 'indirecte pooling van afzonderlijke series per techniek; de review vond geen vergelijkende '
                             'studies'),
    (U['review'], [], 'systematische review van eenarmige IRE-series, geen vergelijkende arm'),
]:
    vc['pubs'][sl(u)] = {"vs": vs, "reden": reden, "door": "paginamodel " + KID + " " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- paginamodel en nagelopen ----------
NOTITIES = (
    'Werker 1, 2026-12-20: alle stappen plus lay 2. Richtlijnen niet te openen (WebFetch geweigerd, niet opnieuw '
    'geprobeerd): de module Locoregionale behandeling levermetastasen op richtlijnendatabase.nl en de CIRSE Standards of '
    'Practice 2020 (doi 10.1007/s00270-020-02471-z). gl_kort volgt het bestaande, concrete standpunt (gelijk aan de '
    'gl_kort op crc-tare en crc-ablatie); vergoeding van IRE niet nagelezen en daarom niet genoemd. Vergelijkingen: alleen '
    'ire|rfa (J Interv Med 2022, kleine RCT bij gemengde levertumoren, ongunstig: complete respons 70% tegen 92,9%, graad '
    'IV en V alleen na IRE), zichtbaar in Veiligheid en techniek. Nieuwenhuizen (Curr Oncol Rep 2022) en de review in '
    'Cancers 2023 vastgelegd als geen vergelijking. Samenvatting Nieuwenhuizen gelijkgetrokken met het abstract (27 '
    'studies en 26 tot 39 maanden stonden er niet in; n uit de bewijsgegevens gehaald; het aantal patiënten staat niet in het abstract, dus bouw-stubs meldt core[1] zonder n). Samenvatting Distelmaier: '
    'cholestase in plaats van galwegstricturen, naaldkanaalmetastasen (26%) toegevoegd. Voordelencheck: onderbouwd zijn '
    'vaatsparend (Distelmaier, alle vaten doorbloed), korte opname (mediaan 1 dag, van der Lei; 1 nacht, Narayanan) en '
    'herhaalbaarheid (62 procedures bij 50 patiënten, COLDFIRE-2), alleen met het IR-getal; kanttekening: 40% '
    'complicaties en graad IV/V alleen na IRE tegen RFA. Niet te onderbouwen: kosten (geen kostenstudie voor IRE bij '
    'levermetastasen in archief of WebSearch), opnameduur, complicaties en herstel tegenover thermale ablatie, SBRT of '
    'resectie met getallen van beide armen, verdoving (IRE vraagt algehele anesthesie, SBRT geen), tijd tot herstart '
    'systemische therapie, leverfunctie. Literatuur zonder abstract in de repo: Cancers 2023 (eerste auteur onbekend), '
    'PMC6312065 (volgens het archief doi 10.2147/cmar.s182091, Cancer Management and Research; tijdschriftveld nu '
    '"PMC (open access)"), J Interv Med 2022 (eerste auteur onbekend). Mogelijke sleutelstudies voor een volgende ronde '
    '(in het archief, niet opgenomen): landelijke multicentrische studie IRE bij HCC en CRLM (Eur J Surg Oncol 2023, '
    '10.1016/j.ejso.2023.107046), IRE als salvage na grote leverchirurgie (Cardiovasc Intervent Radiol 2021, '
    '10.1007/s00270-021-02981-4), metalen implantaten verminderen de werkzaamheid (Cardiovasc Intervent Radiol 2019, '
    '10.1007/s00270-019-02300-y), weefselweerstand als maat voor succes (Eur J Surg Oncol 2024, '
    '10.1016/j.ejso.2024.108508), LIVERMET-IRE-enquête (2025, 10.1159/000543634), NICE HTG304/IPG445 (IRE bij '
    'levermetastasen, gevonden via WebSearch, niet nagelezen).')
pm = laad('pipeline/paginamodel.json')
for r in pm['paginas']:
    if r['id'] == KID:
        r.update(status='af', datum=DATUM, voordelen=True, opzet2=True, notities=NOTITIES)
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar')
