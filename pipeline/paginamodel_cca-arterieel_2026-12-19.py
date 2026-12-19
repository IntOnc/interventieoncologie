#!/usr/bin/env python3
"""Inhaalslag paginamodel: cca-arterieel (2026-12-19, werker 6). Herhaalbaar: zet velden op een vaste waarde.

Getallen komen letterlijk uit data/bronnen/abstracts.json of data/archief/screening/JJJJ.json
(Schartz 2022, Sebastian 2019, Li 2015); richtlijnteksten nagelezen bij de bron (Richtlijnendatabase-module,
ESMO 2023 via de UCL-kopie). NCCN niet te openen: geen gl_kort.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'cca-arterieel'
IRP = '<span class="irplus">'
S = '</span>'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d, nl_eind=True):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        if nl_eind:
            f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


U = dict(
    adamus='https://doi.org/10.1016/j.jhepr.2024.101279',
    song='https://doi.org/10.1186/s12957-025-03679-4',
    park='https://doi.org/10.1016/j.crad.2010.11.002',
    zhang='https://doi.org/10.1007/s00330-025-11557-6',
    sebastian='https://doi.org/10.1016/j.ctro.2019.07.007',
    li='https://doi.org/10.1634/theoncologist.2014-0470',
    liu='https://doi.org/10.2147/jhc.s518418',
    ke='https://doi.org/10.1371/journal.pone.0229292',
    he='https://doi.org/10.1007/s00432-022-04485-1',
    mosconi='https://doi.org/10.1007/s00270-021-02800-w',
    edeline='https://pubmed.ncbi.nlm.nih.gov/31670746/',
    pallas='https://doi.org/10.1111/liv.70585',
    frontiers='https://www.frontiersin.org/journals/gastroenterology/articles/10.3389/fgstr.2023.1270264/full',
    hyder='https://doi.org/10.1245/s10434-013-3127-y',
)
NLGL = 'https://richtlijnendatabase.nl/richtlijn/galweg-_en_galblaascarcinoom_2024/behandeling_bij_rl_galweg-_en_galblaascarcinoom/overige_behandeling_-_galweg-_en_galblaascarcinoom/locoregionale_behandeling_met_tace_of_sirt_voor_icca.html'
ESMO = 'https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers'

c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

# ---------- eerste auteur aanvullen (gelezen in data/archief/screening, PubMed-auteurs) ----------
AUT = {sl(U['he']): 'He et al.', sl(U['park']): 'Park et al.', sl(U['song']): 'Song et al.'}
for t in (nl, en):
    for lst in ('core', 'latest'):
        for r in t[lst]:
            a = AUT.get(sl(r[2]))
            if a and len(r) >= 6 and not r[5]:
                r[5] = a

# ---------- kop ----------
nl['lay'] = 2
en['lay'] = 2
nl['naam_kort'] = 'Trans-arteriële behandeling'
en['naam_kort'] = 'Transarterial treatment'
nl['date'] = 'Herzien: 19 dec 2026 · v1.1'
en['date'] = 'Reviewed: 19 Dec 2026 · v1.1'
nl['grade'] = ('Bewijs: fase 2-studies, meta-analyses van eenarmige series en niet-gerandomiseerde gecorrigeerde '
               'vergelijkingen; voor TARE geen gepubliceerde gerandomiseerde trial, en voor adjuvante TACE alleen tegenstrijdige cohorten')
en['grade'] = ('Evidence: phase 2 studies, meta-analyses of single-arm series and non-randomised adjusted '
               'comparisons; no published randomised trial of TARE, and only conflicting cohorts for adjuvant TACE')

nl['bl'] = (
    'Trans-arteriële behandeling (TARE of TACE) kan bij niet-resectabel, leverdominant intrahepatisch cholangiocarcinoom (iCCA), '
    'samen met chemotherapie, respons en downstaging naar resectie geven, maar is geen standaardbehandeling.\n\n'
    'In de fase 2-studie MISPHEC gaf radio-embolisatie met eerstelijns cisplatine-gemcitabine een respons van 39% en kon 22% '
    'geopereerd worden (Edeline et al., JAMA Oncol 2020). In het gecorrigeerde Franse cohort Real-SIRTCCA ging toevoeging van SIRT samen '
    'met langere progressievrije en totale overleving (Adamus et al., JHEP Rep 2025). Meta-analyses van eenarmige series geven een '
    'mediane overleving van 12,7 tot 14,2 maanden, zonder duidelijk verschil tussen TARE en TACE (Schartz et al., JVIR 2022; '
    'Mosconi et al., CVIR 2021). De Nederlandse richtlijn ziet een plaats bij een grote tumor nabij de leverhilus, bij voorkeur in studieverband.')
en['bl'] = (
    'Transarterial treatment (TARE or TACE) can, together with chemotherapy, give response and downstaging to resection '
    'in unresectable, liver-dominant intrahepatic cholangiocarcinoma (iCCA), but it is not a standard treatment.\n\n'
    'In the phase 2 MISPHEC study, radioembolization with first-line cisplatin-gemcitabine gave a response of 39% and 22% could '
    'undergo surgery (Edeline et al., JAMA Oncol 2020). In the adjusted French cohort Real-SIRTCCA, adding SIRT was associated '
    'with longer progression-free and overall survival (Adamus et al., JHEP Rep 2025). Meta-analyses of single-arm series show a '
    'median survival of 12.7 to 14.2 months, without a clear difference between TARE and TACE (Schartz et al., JVIR 2022; '
    'Mosconi et al., CVIR 2021). The Dutch guideline sees a role for a large tumour near the liver hilum, preferably within a study.')

# ---------- Kracht van IR ----------
nl['sterk'] = {
    'punten': [
        '<b>Minder bijwerkingen met TARE dan met TACE</b>: klinische bijwerkingen bij 43,0% na TARE tegen 58,5% na TACE, '
        'bij een vergelijkbare mediane overleving; een indirecte vergelijking van 31 studies (Mosconi et al., CVIR 2021).',
        '<b>Geen extra bijwerkingen bovenop systemische therapie</b>: DEB-TACE toegevoegd aan chemotherapie met immuuntherapie gaf in '
        '71 gematchte paren evenveel bijwerkingen als systemische therapie alleen (Song et al., World J Surg Oncol 2025).',
        '<b class="kant">Kanttekening</b>: samen met chemotherapie wel veel toxiciteit: graad 3 of 4 bij 29 van 41 patiënten (71%) '
        'in MISPHEC (Edeline et al., JAMA Oncol 2020). Na SIRT kregen 8 van 24 patiënten geen chemotherapie meer (Chan et al., Liver Cancer 2022).',
    ],
    'bronnen': [
        {'t': 'Mosconi et al., CVIR 2021 (meta-analyse TACE en TARE)', 'u': U['mosconi']},
        {'t': 'Song et al., World J Surg Oncol 2025 (gematcht cohort)', 'u': U['song']},
        {'t': 'MISPHEC (Edeline et al., JAMA Oncol 2020)', 'u': U['edeline']},
        {'t': 'Chan et al., Liver Cancer 2022', 'u': 'https://doi.org/10.1159/000525489'},
    ],
    'kort': [
        ['Minder bijwerkingen dan TACE', 'klinische bijwerkingen 43,0% tegen 58,5% (indirecte meta-analyse)'],
    ],
}
en['sterk'] = {
    'punten': [
        '<b>Fewer adverse events with TARE than with TACE</b>: clinical adverse events in 43.0% after TARE versus 58.5% after TACE, '
        'with similar median survival; an indirect comparison of 31 studies (Mosconi et al., CVIR 2021).',
        '<b>No extra adverse events on top of systemic therapy</b>: DEB-TACE added to chemotherapy with immunotherapy gave as many '
        'adverse events as systemic therapy alone in 71 matched pairs (Song et al., World J Surg Oncol 2025).',
        '<b class="kant">Caveat</b>: combined with chemotherapy, toxicity is substantial: grade 3 or 4 in 29 of 41 patients (71%) '
        'in MISPHEC (Edeline et al., JAMA Oncol 2020). After SIRT, 8 of 24 patients did not go on to receive chemotherapy (Chan et al., Liver Cancer 2022).',
    ],
    'bronnen': [
        {'t': 'Mosconi et al., CVIR 2021 (meta-analysis TACE and TARE)', 'u': U['mosconi']},
        {'t': 'Song et al., World J Surg Oncol 2025 (matched cohort)', 'u': U['song']},
        {'t': 'MISPHEC (Edeline et al., JAMA Oncol 2020)', 'u': U['edeline']},
        {'t': 'Chan et al., Liver Cancer 2022', 'u': 'https://doi.org/10.1159/000525489'},
    ],
    'kort': [
        ['Fewer adverse events than TACE', 'clinical adverse events 43.0% versus 58.5% (indirect meta-analysis)'],
    ],
}

# ---------- richtlijnen ----------
nl['nl_regel'] = ('<b>In Nederland</b> De <a href="' + NLGL + '" target="_blank" rel="noopener">richtlijn Galweg- en galblaascarcinoom (2024)</a> '
                  'adviseert geen standaard locoregionale therapie bij lokaal uitgebreid iCCA, maar TACE of SIRT te overwegen bij een grote tumor '
                  'nabij de leverhilus met dreigende galwegobstructie, bij voorkeur in studieverband.')
en['nl_regel'] = ('<b>In the Netherlands</b> The <a href="' + NLGL + '" target="_blank" rel="noopener">Dutch guideline on biliary tract and gallbladder cancer (2024)</a> '
                  'advises against standard locoregional therapy in locally advanced iCCA, but to consider TACE or SIRT for a large tumour '
                  'near the liver hilum with threatening biliary obstruction, preferably within a study.')
nl['gl_kort'] = {
    ESMO: 'Intra-arteriële therapie (HAI, TACE of SIRT) samen met chemotherapie kan worden overwogen bij leverbeperkt iCCA om respons en '
          'ziektecontrole te verbeteren [III, C]; de onderbouwing bestaat vooral uit retrospectieve eencentrumcohorten. SBRT kan bij een '
          'contra-indicatie voor chirurgie [III, C]. Adjuvante TACE noemt de richtlijn niet.',
    NLGL: 'Verricht geen standaard locoregionale therapie bij lokaal uitgebreid iCCA. Overweeg TACE of SIRT bij een grote tumor nabij de '
          'leverhilus met dreigende galwegobstructie, bij voorkeur in studieverband. De bewijskracht voor overleving is zeer laag; voor SIRT '
          'vond de richtlijn geen gepubliceerde gerandomiseerde studie. Over vergoeding zegt de module niets.',
}
en['gl_kort'] = {
    ESMO: 'Intra-arterial therapy (HAI, TACE or SIRT) combined with chemotherapy can be considered in liver-limited iCCA to improve response '
          'and disease control [III, C]; the evidence consists mainly of retrospective single-centre cohorts. SBRT can be used when surgery '
          'is contraindicated [III, C]. The guideline does not mention adjuvant TACE.',
    NLGL: 'Do not use standard locoregional therapy in locally advanced iCCA. Consider TACE or SIRT for a large tumour near the liver hilum '
          'with threatening biliary obstruction, preferably within a study. The certainty of evidence for survival is very low; for SIRT '
          'the guideline found no published randomised study. The module says nothing about reimbursement.',
}
for t, taal in ((nl, 'nl'), (en, 'en')):
    for g in t['guides']:
        if g[2] == NLGL:
            g[1] = 'Richtlijnendatabase (NL) · 2024'
            g[4] = 202410
            g[3] = ('<b>Bron:</b> de Nederlandse richtlijn Galweg- en galblaascarcinoom (2024), module locoregionale behandeling met TACE of SIRT voor iCCA. '
                    '<b>Standpunt:</b> geen standaard locoregionale therapie bij lokaal uitgebreid iCCA; overweeg TACE of SIRT bij een grote tumor nabij de '
                    'leverhilus met dreigende galwegobstructie, bij voorkeur in studieverband. Bewijskracht voor overleving zeer laag. '
                    '<b>Betekenis:</b> nationale referentie, terughoudend.') if taal == 'nl' else (
                    '<b>Source:</b> the Dutch guideline on biliary tract and gallbladder cancer (2024), module on locoregional treatment with TACE or SIRT for iCCA. '
                    '<b>Position:</b> no standard locoregional therapy in locally advanced iCCA; consider TACE or SIRT for a large tumour near the liver hilum '
                    'with threatening biliary obstruction, preferably within a study. Certainty of evidence for survival very low. '
                    '<b>Significance:</b> national reference, cautious.')
        if g[2] == ESMO:
            g[3] = ('<b>Bron:</b> de ESMO-richtlijn voor galwegcarcinoom (Annals of Oncology 2023). <b>Standpunt:</b> intra-arteriële therapie (HAI, TACE of SIRT) '
                    'samen met chemotherapie kan worden overwogen bij leverbeperkt iCCA [III, C]. <b>Betekenis:</b> optie vanuit de medische oncologie, '
                    'op zwak bewijs.') if taal == 'nl' else (
                    '<b>Source:</b> the ESMO guideline for biliary tract cancer (Annals of Oncology 2023). <b>Position:</b> intra-arterial therapy (HAI, TACE or SIRT) '
                    'combined with chemotherapy can be considered in liver-limited iCCA [III, C]. <b>Significance:</b> an option from medical oncology, '
                    'on weak evidence.')

c['pos'][KID]['nl']['g'] = ('Optie, geen standaard. De Nederlandse richtlijn (2024) adviseert TACE of SIRT alleen te overwegen bij een grote tumor nabij '
                            'de leverhilus, bij voorkeur in studieverband; ESMO noemt intra-arteriële therapie samen met chemotherapie als optie [III, C].')
c['pos'][KID]['en']['g'] = ('Option, not standard. The Dutch guideline (2024) advises considering TACE or SIRT only for a large tumour near the liver '
                            'hilum, preferably within a study; ESMO lists intra-arterial therapy combined with chemotherapy as an option [III, C].')
c['pos'][KID]['nl']['l'] = ''
c['pos'][KID]['en']['l'] = ''

# ---------- geschikt / minder geschikt ----------
nl['crit'] = [
    'Niet-resectabel, <b>leverbeperkt of leverdominant</b> iCCA, meestal te groot of multifocaal voor ablatie (ESMO-richtlijn 2023).',
    'Bij voorkeur samen met eerstelijns chemotherapie, met downstaging naar resectie als mogelijk doel (Edeline et al., JAMA Oncol 2020).',
    'Volgens de Nederlandse richtlijn vooral bij een grote tumor nabij de leverhilus met dreigende galwegobstructie (richtlijn Galweg- en galblaascarcinoom 2024).',
]
en['crit'] = [
    'Unresectable, <b>liver-limited or liver-dominant</b> iCCA, usually too large or multifocal for ablation (ESMO guideline 2023).',
    'Preferably together with first-line chemotherapy, with downstaging to resection as a possible goal (Edeline et al., JAMA Oncol 2020).',
    'According to the Dutch guideline mainly for a large tumour near the liver hilum with threatening biliary obstruction (Dutch biliary tract cancer guideline 2024).',
]
nl['lim'] = [
    'Voor TARE geen gepubliceerde gerandomiseerde trial; de Nederlandse richtlijn beoordeelt de bewijskracht voor overleving als zeer laag (richtlijn 2024).',
    'Extrahepatische ziekte en ascites voorspelden een kortere progressievrije overleving na TARE (CIRT; Cardiovasc Intervent Radiol 2023).',
    'Na eerdere behandeling minder winst: gemiddelde overleving 12,2 tegen 19,7 maanden bij behandelnaïeve patiënten (Cocozza et al., CVIR 2024).',
]
en['lim'] = [
    'No published randomised trial of TARE; the Dutch guideline rates the certainty of evidence for survival as very low (guideline 2024).',
    'Extrahepatic disease and ascites predicted shorter progression-free survival after TARE (CIRT; Cardiovasc Intervent Radiol 2023).',
    'Less benefit after prior treatment: mean survival 12.2 versus 19.7 months in treatment-naive patients (Cocozza et al., CVIR 2024).',
]

# ---------- resultaten (plat, voor MDO-blad en zoeken; vergelijkingen staan in vgl_sam) ----------
nl['results'] = [
    '<b>Met eerstelijns chemotherapie</b>: in MISPHEC respons <b>39%</b>, <b>22%</b> gedownstaged naar resectie en mediane overleving <b>22 maanden</b> (Edeline et al., JAMA Oncol 2020); eerstelijns TARE met systemische therapie 32,5 maanden tegen 16,2 maanden voor TARE alleen, niet gerandomiseerd (CIRT; Cardiovasc Intervent Radiol 2023).',
    '<b>TARE als leverbehandeling</b>: mediane overleving <b>12,7 maanden</b> (95%-BI 10,6 tot 14,8), ziektecontrole 82,3% en downstaging naar resectie bij 11% in een meta-analyse van 21 studies (921 patienten) (Schartz et al., JVIR 2022).',
    '<b>Behandelnaïef of niet</b>: gemiddelde overleving 19,7 tegen 12,2 maanden na eerdere behandeling, in een meta-regressie van 27 studies (1365 patienten) (Cocozza et al., CVIR 2024).',
    '<b>TACE en TARE</b>: mediane overleving 14,2 en 13,5 maanden in een indirecte meta-analyse van 31 studies (Mosconi et al., CVIR 2021); binnen TACE respons 51,2% na DEB-TACE tegen 29,4% na cTACE, zonder aangetoond overlevingsverschil (He et al., J Cancer Res Clin Oncol 2023).',
    '<b>Veiligheid</b>: ernstige bijwerkingen na TARE bij 5,9% (Cocozza et al., CVIR 2024); samen met chemotherapie graad 3 of 4 bij 71% (Edeline et al., JAMA Oncol 2020).',
]
en['results'] = [
    '<b>With first-line chemotherapy</b>: in MISPHEC response <b>39%</b>, <b>22%</b> downstaged to resection and median survival <b>22 months</b> (Edeline et al., JAMA Oncol 2020); first-line TARE with systemic therapy 32.5 months versus 16.2 months for TARE alone, not randomised (CIRT; Cardiovasc Intervent Radiol 2023).',
    '<b>TARE as liver treatment</b>: median survival <b>12.7 months</b> (95% CI 10.6 to 14.8), disease control 82.3% and downstaging to resection in 11% in a meta-analysis of 21 studies (921 patients) (Schartz et al., JVIR 2022).',
    '<b>Treatment-naive or not</b>: mean survival 19.7 versus 12.2 months after prior treatment, in a meta-regression of 27 studies (1365 patients) (Cocozza et al., CVIR 2024).',
    '<b>TACE and TARE</b>: median survival 14.2 and 13.5 months in an indirect meta-analysis of 31 studies (Mosconi et al., CVIR 2021); within TACE response 51.2% after DEB-TACE versus 29.4% after cTACE, without a demonstrated survival difference (He et al., J Cancer Res Clin Oncol 2023).',
    '<b>Safety</b>: severe adverse events after TARE in 5.9% (Cocozza et al., CVIR 2024); combined with chemotherapy grade 3 or 4 in 71% (Edeline et al., JAMA Oncol 2020).',
]

# ---------- alternatieven ----------
nl['alts'] = [
    ['Systemische therapie', 'Gemcitabine-cisplatine met durvalumab (TOPAZ-1) als eerstelijns standaard bij gevorderd iCCA; trans-arteriële behandeling komt er meestal bij, niet in plaats van.'],
    ['Thermale ablatie', 'Bij klein (≤3 cm), niet-resectabel iCCA (ESMO-richtlijn 2023); zie de aparte pagina.'],
    ['Chirurgische resectie', 'De enige potentieel curatieve standaard; ook na downstaging opnieuw beoordelen.'],
    ['Stereotactische radiotherapie (SBRT)', 'Bij leverbeperkte ziekte en een contra-indicatie voor chirurgie (ESMO-richtlijn 2023); zie de vergelijking met TARE onder Resultaten.'],
    ['HAI-pompchemotherapie', 'Leverdirecte chemotherapie via een arteriële pomp in expertisecentra, bij leverbeperkte ziekte onderzocht in fase 2-studies (Cercek et al., JAMA Oncol 2020; Rousian et al., J Hepatol 2026).'],
]
en['alts'] = [
    ['Systemic therapy', 'Gemcitabine-cisplatin with durvalumab (TOPAZ-1) as first-line standard for advanced iCCA; transarterial treatment is usually added, not a replacement.'],
    ['Thermal ablation', 'For small (≤3 cm), unresectable iCCA (ESMO guideline 2023); see the separate page.'],
    ['Surgical resection', 'The only potentially curative standard; reassess after downstaging.'],
    ['Stereotactic radiotherapy (SBRT)', 'For liver-limited disease with a contraindication to surgery (ESMO guideline 2023); see the comparison with TARE under Results.'],
    ['HAI pump chemotherapy', 'Liver-directed chemotherapy via an arterial pump in expert centres, studied in phase 2 trials in liver-limited disease (Cercek et al., JAMA Oncol 2020; Rousian et al., J Hepatol 2026).'],
]

# ---------- vergelijkingen ----------
VS_NL = {
    'tare+systemisch|systemisch': {
        'k': 'In een gecorrigeerd Frans cohort langere progressievrije en totale overleving en vaker resectie (18,7% tegen 8,8%) met SIRT bovenop eerstelijns chemotherapie; niet gerandomiseerd.',
        'o': '22,5 tegen 15,1 maanden (HR 0,76; 95%-BI 0,57 tot 1,01); na IPTW HR 0,70 (p=0,0004) (Adamus et al., JHEP Rep 2025).',
        'p': IRP + '10,8 tegen 5,5 maanden' + S + ' (HR 0,54; p<0,0001) (Adamus et al., JHEP Rep 2025).',
        'n': 'Dit berust op één studie: retrospectief, 277 patiënten; in de chemotherapiegroep werden patiënten met meer dan 50% leverbetrokkenheid of extrahepatische metastasen uitgesloten. De auteurs vragen om gerandomiseerde bevestiging.',
    },
    'tace+systemisch|systemisch': {
        'k': 'In een gematcht cohort langere overleving met DEB-TACE bovenop chemotherapie met immuuntherapie, zonder meer bijwerkingen.',
        'o': IRP + '17 tegen 11 maanden' + S + '; respons 76,06% tegen 52,11% (Song et al., World J Surg Oncol 2025).',
        'p': '10 tegen 8 maanden (Song et al., World J Surg Oncol 2025).',
        'b': 'Bijwerkingen gelijk, zonder significant verschil (Song et al., World J Surg Oncol 2025).',
        'n': 'Dit berust op één studie: retrospectief, 71 gematchte paren uit drie centra; het abstract geeft geen hazard ratio of betrouwbaarheidsinterval.',
    },
    'tace|conservatief': {
        'k': 'In een oud, niet gerandomiseerd cohort langere overleving met TACE dan met ondersteunende zorg.',
        'o': 'Mediaan 12,2 tegen 3,3 maanden (p<0,001) (Park et al., Clin Radiol 2011).',
        'b': 'Graad 3 of hoger hematologische toxiciteit 13% en niet-hematologische 24%; geen sterfte binnen 30 dagen (Park et al., Clin Radiol 2011).',
        'n': 'Dit berust op één studie: 155 patiënten (1996 tot 2009), zonder correctie voor selectie; volgens de auteurs waren de groepen bij aanvang vergelijkbaar.',
    },
    'tace|hai': {
        'k': 'Kortere overleving na conventionele TACE dan na HAIC; DEB-TACE en HAIC verschilden niet.',
        'o': 'cTACE tegen HAIC 5,1 tegen 10,3 maanden (p=0,0042); DEB-TACE tegen HAIC 12,5 tegen 10,3 maanden (p=0,61) (Zhang et al., Eur Radiol 2025).',
        'b': 'Vóór matching meer bijwerkingen na cTACE en DEB-TACE dan na HAIC; na matching geen verschil (Zhang et al., Eur Radiol 2025).',
        'n': 'Dit berust op één studie: retrospectief met propensity score matching, 181 patiënten in drie ziekenhuizen, met een kleine HAIC-groep (24).',
    },
    'tare|radiotherapie': {
        'k': 'In een gewogen registeranalyse ging SBRT samen met langere overleving dan TARE; na weging alleen nominaal.',
        'o': 'HR 0,40 (95%-BI 0,22 tot 0,74) in het voordeel van SBRT; na IPTW HR 0,58 (95%-BI 0,37 tot 0,91; p=0,019), niet significant bij de Bonferroni-drempel van 0,017 (Sebastian et al., Clin Transl Radiat Oncol 2019).',
        'n': 'Dit berust op één studie: Amerikaanse NCDB, 170 patiënten (37 SBRT, 72 TARE), niet gerandomiseerd; selectie kan het verschil verklaren en de auteurs vragen om prospectieve toetsing.',
    },
    'tace+chirurgie|chirurgie': {
        'k': 'Tegenstrijdig: een meta-analyse wijst op langere overleving met adjuvante TACE, twee gecorrigeerde cohorten vonden geen overlevingswinst en één een hoger recidiefrisico.',
        'o': 'Meta-analyse: HR 0,56 (95%-BI 0,31 tot 0,82; 309 patiënten met TACE) (Ke et al., PLoS One 2020). Na matching 5-jaarsoverleving 38,4% tegen 36,0% (Li et al., Oncologist 2015); bij HBV-geassocieerd iCCA geen verschil (p=0,629) (Liu et al., J Hepatocell Carcinoma 2025).',
        'p': 'Na weging hoger recidiefrisico met TACE (HR 1,53; 95%-BI 1,02 tot 2,28) (Liu et al., J Hepatocell Carcinoma 2025); na matching 5-jaarsrecidief 72,9% tegen 74,2% (Li et al., Oncologist 2015).',
        'n': 'Alleen observationele studies; de TACE-subgroep van de meta-analyse is klein en de opzet van de onderliggende studies staat niet in het abstract.',
    },
}
VS_EN = {
    'tare+systemisch|systemisch': {
        'k': 'In an adjusted French cohort, longer progression-free and overall survival and more resections (18.7% versus 8.8%) with SIRT added to first-line chemotherapy; not randomised.',
        'o': '22.5 versus 15.1 months (HR 0.76; 95% CI 0.57 to 1.01); after IPTW HR 0.70 (p=0.0004) (Adamus et al., JHEP Rep 2025).',
        'p': IRP + '10.8 versus 5.5 months' + S + ' (HR 0.54; p<0.0001) (Adamus et al., JHEP Rep 2025).',
        'n': 'This rests on one study: retrospective, 277 patients; in the chemotherapy group, patients with more than 50% liver involvement or extrahepatic metastases were excluded. The authors call for randomised confirmation.',
    },
    'tace+systemisch|systemisch': {
        'k': 'In a matched cohort, longer survival with DEB-TACE added to chemotherapy with immunotherapy, without more adverse events.',
        'o': IRP + '17 versus 11 months' + S + '; response 76.06% versus 52.11% (Song et al., World J Surg Oncol 2025).',
        'p': '10 versus 8 months (Song et al., World J Surg Oncol 2025).',
        'b': 'Adverse events similar, without a significant difference (Song et al., World J Surg Oncol 2025).',
        'n': 'This rests on one study: retrospective, 71 matched pairs from three centres; the abstract gives no hazard ratio or confidence interval.',
    },
    'tace|conservatief': {
        'k': 'In an old, non-randomised cohort, longer survival with TACE than with supportive care.',
        'o': 'Median 12.2 versus 3.3 months (p<0.001) (Park et al., Clin Radiol 2011).',
        'b': 'Grade 3 or higher haematological toxicity 13% and non-haematological 24%; no deaths within 30 days (Park et al., Clin Radiol 2011).',
        'n': 'This rests on one study: 155 patients (1996 to 2009), without adjustment for selection; according to the authors the groups were comparable at baseline.',
    },
    'tace|hai': {
        'k': 'Shorter survival after conventional TACE than after HAIC; DEB-TACE and HAIC did not differ.',
        'o': 'cTACE versus HAIC 5.1 versus 10.3 months (p=0.0042); DEB-TACE versus HAIC 12.5 versus 10.3 months (p=0.61) (Zhang et al., Eur Radiol 2025).',
        'b': 'Before matching more adverse events after cTACE and DEB-TACE than after HAIC; after matching no difference (Zhang et al., Eur Radiol 2025).',
        'n': 'This rests on one study: retrospective with propensity score matching, 181 patients in three hospitals, with a small HAIC group (24).',
    },
    'tare|radiotherapie': {
        'k': 'In a weighted registry analysis SBRT was associated with longer survival than TARE; after weighting only nominally.',
        'o': 'HR 0.40 (95% CI 0.22 to 0.74) in favour of SBRT; after IPTW HR 0.58 (95% CI 0.37 to 0.91; p=0.019), not significant at the Bonferroni threshold of 0.017 (Sebastian et al., Clin Transl Radiat Oncol 2019).',
        'n': 'This rests on one study: US NCDB, 170 patients (37 SBRT, 72 TARE), not randomised; selection may explain the difference and the authors call for prospective testing.',
    },
    'tace+chirurgie|chirurgie': {
        'k': 'Conflicting: a meta-analysis points to longer survival with adjuvant TACE, two adjusted cohorts found no survival benefit and one a higher recurrence risk.',
        'o': 'Meta-analysis: HR 0.56 (95% CI 0.31 to 0.82; 309 patients with TACE) (Ke et al., PLoS One 2020). After matching 5-year survival 38.4% versus 36.0% (Li et al., Oncologist 2015); in HBV associated iCCA no difference (p=0.629) (Liu et al., J Hepatocell Carcinoma 2025).',
        'p': 'After weighting higher recurrence risk with TACE (HR 1.53; 95% CI 1.02 to 2.28) (Liu et al., J Hepatocell Carcinoma 2025); after matching 5-year recurrence 72.9% versus 74.2% (Li et al., Oncologist 2015).',
        'n': 'Observational studies only; the TACE subgroup of the meta-analysis is small and the design of the underlying studies is not in the abstract.',
    },
}

nl['res_groepen'] = [
    {'id': 'chemo', 'titel': 'Niet-resectabel, samen met eerstelijns chemotherapie', 'regels': [
        {'m': 'Respons na 3 maanden, TARE met cisplatine-gemcitabine', 'g': '39%', 'b': 'Mediane overleving 22 maanden; 9 van 41 patiënten (22%) alsnog geopereerd; fase 2 (MISPHEC; Edeline et al., JAMA Oncol 2020)'},
        {'m': 'Mediane overleving, eerstelijns TARE met systemische therapie', 'g': '32,5 maanden', 'b': 'Eerstelijns TARE alleen 16,2 maanden; prospectief observationeel, 174 patiënten, niet gerandomiseerd (CIRT; Cardiovasc Intervent Radiol 2023)'},
        {'m': 'Mediane overleving, SIRT gevolgd door chemotherapie', 'g': '13,6 maanden', 'b': 'Intention-to-treat; 8 van 24 patiënten kregen geen chemotherapie; fase 2 (Chan et al., Liver Cancer 2022)'},
     ], 'vgl_sam': {x: VS_NL[x] for x in ('tare+systemisch|systemisch', 'tace+systemisch|systemisch')}},
    {'id': 'lokaal', 'titel': 'Niet-resectabel, TARE of TACE als leverbehandeling', 'regels': [
        {'m': 'Mediane overleving na TARE', 'g': '12,7 maanden', 'b': '95%-BI 10,6 tot 14,8; ziektecontrole 82,3%, downstaging naar resectie 11%; meta-analyse, 21 studies, 921 patiënten (Schartz et al., JVIR 2022)'},
        {'m': 'Gemiddelde overleving na TARE, behandelnaïef', 'g': '19,7 maanden', 'b': 'Na eerdere behandeling 12,2 maanden; meta-regressie, 27 studies, 1365 patiënten (Cocozza et al., CVIR 2024)'},
        {'m': 'Mediane overleving na TACE en na TARE', 'g': '14,2 en 13,5 maanden', 'b': 'Indirecte vergelijking, 31 studies, 1695 patiënten (Mosconi et al., CVIR 2021)'},
        {'m': 'Respons na DEB-TACE en na cTACE', 'g': '51,2% en 29,4%', 'b': 'Geen aangetoond overlevingsverschil; gepoolde analyse, 23 cohorten, 1091 patiënten (He et al., J Cancer Res Clin Oncol 2023)'},
     ], 'vgl_sam': {x: VS_NL[x] for x in ('tare|radiotherapie', 'tace|conservatief', 'tace|hai')}},
    {'id': 'adj', 'titel': 'Na resectie: adjuvante TACE', 'vgl_sam': {'tace+chirurgie|chirurgie': VS_NL['tace+chirurgie|chirurgie']}},
    {'id': 'alg', 'titel': 'Veiligheid en techniek', 'regels': [
        {'m': 'Ernstige bijwerkingen na TARE', 'g': '5,9%', 'b': 'Bijwerkingen in totaal 45,7%; meta-analyse, 27 studies (Cocozza et al., CVIR 2024)'},
        {'m': 'Graad 3 of 4 toxiciteit, TARE met cisplatine-gemcitabine', 'g': '71%', 'b': '29 van 41 patiënten (MISPHEC; Edeline et al., JAMA Oncol 2020)'},
        {'m': 'Periprocedurele morbiditeit na intra-arteriële therapie', 'g': '29,8%', 'b': 'Graad 3 of 4 bij 16 patiënten; geen overlevingsverschil tussen cTACE, DEB-TACE, TAE en Y-90 (p=0,46); 198 patiënten, vijf centra (Hyder et al., Ann Surg Oncol 2013)'},
        {'m': 'Dosimetrie volgens het partitiemodel', 'g': 'HR 0,59', 'b': 'Onafhankelijke voorspeller van langere overleving (95%-BI 0,37 tot 0,94); 174 patiënten (CIRT; Cardiovasc Intervent Radiol 2023)'},
     ]},
]
en['res_groepen'] = [
    {'id': 'chemo', 'titel': 'Unresectable, together with first-line chemotherapy', 'regels': [
        {'m': 'Response at 3 months, TARE with cisplatin-gemcitabine', 'g': '39%', 'b': 'Median survival 22 months; 9 of 41 patients (22%) proceeded to surgery; phase 2 (MISPHEC; Edeline et al., JAMA Oncol 2020)'},
        {'m': 'Median survival, first-line TARE with systemic therapy', 'g': '32.5 months', 'b': 'First-line TARE alone 16.2 months; prospective observational, 174 patients, not randomised (CIRT; Cardiovasc Intervent Radiol 2023)'},
        {'m': 'Median survival, SIRT followed by chemotherapy', 'g': '13.6 months', 'b': 'Intention to treat; 8 of 24 patients did not receive chemotherapy; phase 2 (Chan et al., Liver Cancer 2022)'},
     ], 'vgl_sam': {x: VS_EN[x] for x in ('tare+systemisch|systemisch', 'tace+systemisch|systemisch')}},
    {'id': 'lokaal', 'titel': 'Unresectable, TARE or TACE as liver treatment', 'regels': [
        {'m': 'Median survival after TARE', 'g': '12.7 months', 'b': '95% CI 10.6 to 14.8; disease control 82.3%, downstaging to resection 11%; meta-analysis, 21 studies, 921 patients (Schartz et al., JVIR 2022)'},
        {'m': 'Mean survival after TARE, treatment-naive', 'g': '19.7 months', 'b': 'After prior treatment 12.2 months; meta-regression, 27 studies, 1365 patients (Cocozza et al., CVIR 2024)'},
        {'m': 'Median survival after TACE and after TARE', 'g': '14.2 and 13.5 months', 'b': 'Indirect comparison, 31 studies, 1695 patients (Mosconi et al., CVIR 2021)'},
        {'m': 'Response after DEB-TACE and after cTACE', 'g': '51.2% and 29.4%', 'b': 'No demonstrated survival difference; pooled analysis, 23 cohorts, 1091 patients (He et al., J Cancer Res Clin Oncol 2023)'},
     ], 'vgl_sam': {x: VS_EN[x] for x in ('tare|radiotherapie', 'tace|conservatief', 'tace|hai')}},
    {'id': 'adj', 'titel': 'After resection: adjuvant TACE', 'vgl_sam': {'tace+chirurgie|chirurgie': VS_EN['tace+chirurgie|chirurgie']}},
    {'id': 'alg', 'titel': 'Safety and technique', 'regels': [
        {'m': 'Severe adverse events after TARE', 'g': '5.9%', 'b': 'Adverse events overall 45.7%; meta-analysis, 27 studies (Cocozza et al., CVIR 2024)'},
        {'m': 'Grade 3 or 4 toxicity, TARE with cisplatin-gemcitabine', 'g': '71%', 'b': '29 of 41 patients (MISPHEC; Edeline et al., JAMA Oncol 2020)'},
        {'m': 'Periprocedural morbidity after intra-arterial therapy', 'g': '29.8%', 'b': 'Grade 3 or 4 in 16 patients; no survival difference between cTACE, DEB-TACE, TAE and Y-90 (p=0.46); 198 patients, five centres (Hyder et al., Ann Surg Oncol 2013)'},
        {'m': 'Partition model dosimetry', 'g': 'HR 0.59', 'b': 'Independent predictor of longer survival (95% CI 0.37 to 0.94); 174 patients (CIRT; Cardiovasc Intervent Radiol 2023)'},
     ]},
]
POP = {sl(U['adamus']): 'chemo', sl(U['song']): 'chemo', sl(U['park']): 'lokaal', sl(U['zhang']): 'lokaal',
       sl(U['sebastian']): 'lokaal', sl(U['li']): 'adj', sl(U['liu']): 'adj', sl(U['ke']): 'adj'}
nl['vgl_pop'] = dict(POP)
en['vgl_pop'] = dict(POP)

nl['vgl_sam'] = {
    'tare+systemisch|systemisch': 'Dit berust op één studie: in een gecorrigeerd Frans cohort (277 patiënten) gaf SIRT bovenop eerstelijns chemotherapie langere progressievrije overleving (10,8 tegen 5,5 maanden; HR 0,54), na IPTW ook langere totale overleving (HR 0,70) en vaker resectie (Adamus et al., JHEP Rep 2025). Niet gerandomiseerd.',
    'tace+systemisch|systemisch': 'Dit berust op één studie: in 71 gematchte paren gaf DEB-TACE bovenop chemotherapie met immuuntherapie een overleving van 17 tegen 11 maanden, zonder meer bijwerkingen (Song et al., World J Surg Oncol 2025). Retrospectief, zonder hazard ratio in het abstract.',
    'tace|conservatief': 'Dit berust op één studie: TACE gaf een mediane overleving van 12,2 tegen 3,3 maanden met ondersteunende zorg (Park et al., Clin Radiol 2011). Niet gerandomiseerd en zonder correctie voor selectie.',
    'tace|hai': 'Dit berust op één studie: kortere overleving na cTACE dan na HAIC (5,1 tegen 10,3 maanden; p=0,0042), geen verschil tussen DEB-TACE en HAIC (12,5 tegen 10,3 maanden; p=0,61) (Zhang et al., Eur Radiol 2025). Retrospectief, gematcht.',
    'tare|radiotherapie': 'Dit berust op één studie: in een gewogen NCDB-analyse (170 patiënten) ging SBRT samen met langere overleving dan TARE (na IPTW HR 0,58; p=0,019), niet significant bij de Bonferroni-drempel (Sebastian et al., Clin Transl Radiat Oncol 2019). Selectie kan het verschil verklaren.',
    'tace+chirurgie|chirurgie': 'Tegenstrijdig: een meta-analyse vond voor adjuvante TACE een HR voor overleving van 0,56 (Ke et al., PLoS One 2020), maar na matching was de 5-jaarsoverleving gelijk (38,4% tegen 36,0%; Li et al., Oncologist 2015) en bij HBV-geassocieerd iCCA steeg het recidiefrisico (HR 1,53; Liu et al., J Hepatocell Carcinoma 2025).',
}
en['vgl_sam'] = {
    'tare+systemisch|systemisch': 'This rests on one study: in an adjusted French cohort (277 patients) SIRT added to first-line chemotherapy gave longer progression-free survival (10.8 versus 5.5 months; HR 0.54), after IPTW also longer overall survival (HR 0.70) and more resections (Adamus et al., JHEP Rep 2025). Not randomised.',
    'tace+systemisch|systemisch': 'This rests on one study: in 71 matched pairs DEB-TACE added to chemotherapy with immunotherapy gave survival of 17 versus 11 months, without more adverse events (Song et al., World J Surg Oncol 2025). Retrospective, without a hazard ratio in the abstract.',
    'tace|conservatief': 'This rests on one study: TACE gave median survival of 12.2 versus 3.3 months with supportive care (Park et al., Clin Radiol 2011). Not randomised and without adjustment for selection.',
    'tace|hai': 'This rests on one study: shorter survival after cTACE than after HAIC (5.1 versus 10.3 months; p=0.0042), no difference between DEB-TACE and HAIC (12.5 versus 10.3 months; p=0.61) (Zhang et al., Eur Radiol 2025). Retrospective, matched.',
    'tare|radiotherapie': 'This rests on one study: in a weighted NCDB analysis (170 patients) SBRT was associated with longer survival than TARE (after IPTW HR 0.58; p=0.019), not significant at the Bonferroni threshold (Sebastian et al., Clin Transl Radiat Oncol 2019). Selection may explain the difference.',
    'tace+chirurgie|chirurgie': 'Conflicting: a meta-analysis found an HR for survival of 0.56 for adjuvant TACE (Ke et al., PLoS One 2020), but after matching 5-year survival was similar (38.4% versus 36.0%; Li et al., Oncologist 2015) and in HBV associated iCCA recurrence risk rose (HR 1.53; Liu et al., J Hepatocell Carcinoma 2025).',
}

nl['vgl_res'] = {
    sl(U['adamus']): IRP + 'Progressievrije overleving 10,8 tegen 5,5 maanden' + S + ' (HR 0,54); totale overleving 22,5 tegen 15,1 maanden (HR 0,76; na IPTW HR 0,70); resectie 18,7% tegen 8,8%.',
    sl(U['song']): IRP + 'Overleving 17 tegen 11 maanden' + S + ', progressievrije overleving 10 tegen 8 maanden; respons 76,06% tegen 52,11%; bijwerkingen gelijk.',
    sl(U['park']): 'Mediane overleving 12,2 tegen 3,3 maanden (p<0,001); niet gecorrigeerd, selectie kan het verschil verklaren.',
    sl(U['zhang']): 'cTACE korter dan HAIC: 5,1 tegen 10,3 maanden (p=0,0042), respons 4,1% tegen 29,2%; DEB-TACE tegen HAIC 12,5 tegen 10,3 maanden (p=0,61).',
    sl(U['sebastian']): 'SBRT tegen TARE HR 0,40; na IPTW HR 0,58 (p=0,019), alleen nominaal; tegenover chemoradiatie was SBRT wel significant beter (HR 0,22).',
    sl(U['li']): 'Na matching (122 paren) 5-jaarsoverleving 38,4% tegen 36,0% en recidief 72,9% tegen 74,2%; alleen bij een nomogramscore van 77 of hoger 21,3% tegen 6,2%, een hypothese.',
    sl(U['liu']): 'Geen langere overleving (p=0,629); na weging hoger recidiefrisico met TACE (HR 1,53; 95%-BI 1,02 tot 2,28), vooral in stadium III en IV.',
    sl(U['ke']): 'TACE-subgroep (309 patiënten): HR voor overleving 0,56 (95%-BI 0,31 tot 0,82); opzet van de onderliggende studies niet in het abstract.',
}
en['vgl_res'] = {
    sl(U['adamus']): IRP + 'Progression-free survival 10.8 versus 5.5 months' + S + ' (HR 0.54); overall survival 22.5 versus 15.1 months (HR 0.76; after IPTW HR 0.70); resection 18.7% versus 8.8%.',
    sl(U['song']): IRP + 'Survival 17 versus 11 months' + S + ', progression-free survival 10 versus 8 months; response 76.06% versus 52.11%; adverse events similar.',
    sl(U['park']): 'Median survival 12.2 versus 3.3 months (p<0.001); unadjusted, selection may explain the difference.',
    sl(U['zhang']): 'cTACE shorter than HAIC: 5.1 versus 10.3 months (p=0.0042), response 4.1% versus 29.2%; DEB-TACE versus HAIC 12.5 versus 10.3 months (p=0.61).',
    sl(U['sebastian']): 'SBRT versus TARE HR 0.40; after IPTW HR 0.58 (p=0.019), only nominal; versus chemoradiation SBRT was significantly better (HR 0.22).',
    sl(U['li']): 'After matching (122 pairs) 5-year survival 38.4% versus 36.0% and recurrence 72.9% versus 74.2%; only with a nomogram score of 77 or higher 21.3% versus 6.2%, a hypothesis.',
    sl(U['liu']): 'No longer survival (p=0.629); after weighting higher recurrence risk with TACE (HR 1.53; 95% CI 1.02 to 2.28), mainly in stage III and IV.',
    sl(U['ke']): 'TACE subgroup (309 patients): HR for survival 0.56 (95% CI 0.31 to 0.82); design of the underlying studies not in the abstract.',
}
nl['res_noot'] = ('Vrijwel alle vergelijkingen zijn niet gerandomiseerd; overleving na een leverbehandeling weerspiegelt hier vooral de selectie. '
                  'De meta-analyses poolen eenarmige series met oudere en nieuwere techniek door elkaar (Schartz et al., JVIR 2022; Mosconi et al., CVIR 2021).')
en['res_noot'] = ('Almost all comparisons are non-randomised; survival after a liver treatment here mainly reflects selection. '
                  'The meta-analyses pool single-arm series with older and newer technique together (Schartz et al., JVIR 2022; Mosconi et al., CVIR 2021).')

with open(P('content.json'), 'w', encoding='utf-8') as f:
    json.dump(c, f, ensure_ascii=False, indent=1)
    f.write('\n')

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, reden in [
    (U['li'], ['tace+chirurgie', 'chirurgie'], 'adjuvante TACE na resectie tegenover resectie alleen'),
    (U['liu'], ['tace+chirurgie', 'chirurgie'], 'adjuvante TACE na R0-resectie tegenover resectie alleen'),
    (U['ke'], ['tace+chirurgie', 'chirurgie'], 'meta-analyse adjuvante therapie na resectie; subgroep adjuvante TACE tegenover geen adjuvante therapie'),
    (U['song'], ['tace+systemisch', 'systemisch'], 'DEB-TACE plus chemotherapie en immuuntherapie tegenover chemotherapie en immuuntherapie alleen'),
    (U['zhang'], ['tace', 'hai'], 'cTACE en DEB-TACE tegenover HAIC'),
    (U['park'], ['tace', 'conservatief'], 'TACE tegenover ondersteunende zorg'),
    (U['he'], [], 'cTACE tegenover DEB-TACE uit afzonderlijke cohorten, zelfde behandeling'),
    (U['mosconi'], [], 'indirecte pooling van eenarmige TACE- en TARE-series, geen studie die de vergelijking zelf maakt'),
    (U['hyder'], [], 'modaliteiten binnen een ongecorrigeerd cohort beschreven, geen gerichte vergelijking'),
]:
    vc['pubs'][sl(u)] = {"vs": vs, "reden": reden, "door": "paginamodel cca-arterieel " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- populatie ----------
pc = laad('pipeline/populatie-correcties.json')
pc.setdefault('pubs', {})
for u in (U['pallas'], U['frontiers']):
    pc['pubs'][sl(u)] = {"geen": True, "door": "ronde " + DATUM}
sla('pipeline/populatie-correcties.json', pc)

# ---------- belasting ----------
b = laad('pipeline/belasting.json')
b['kaarten'].setdefault(KID, {})['herhaalbaar'] = {
    "waarde": "ja", "toelichting": "\"Median number of IAT sessions was 2 (range 1-8)\"", "bron": U['hyder']}
sla('pipeline/belasting.json', b, nl_eind=False)

# ---------- paginamodel, nagelopen ----------
pm = laad('pipeline/paginamodel.json')
for p in pm['paginas']:
    if p['id'] == KID:
        p['status'] = 'af'
        p['datum'] = DATUM
        p['opzet2'] = True
        p['voordelen'] = True
        p['notities'] = (
            "Richtlijnen: Nederlandse module (Richtlijnendatabase 2024) en ESMO 2023 (UCL-kopie van Ann Oncol) nagelezen, gl_kort geschreven en standpunt bijgewerkt. "
            "NCCN Biliary Tract Cancers niet te openen (inlog): geen gl_kort, bestaand standpunt ongewijzigd. "
            "Voordelencheck: onderbouwd zijn minder bijwerkingen met TARE dan TACE (Mosconi, indirect) en geen extra bijwerkingen van DEB-TACE bovenop chemo-immuuntherapie (Song); kanttekening graad 3-4 toxiciteit 71% met chemotherapie (MISPHEC) en 8 van 24 zonder chemotherapie na SIRT (Chan). "
            "Niet te onderbouwen met vergelijkende getallen op de pagina: opnameduur, verdoving, herstel, tijd tot systemische therapie, dagbehandeling, kosten. Herhaalbaarheid alleen als eigenschap (belasting.json, Hyder). "
            "Ontbrekende sleutelstudies (niet opgenomen, nieuwe publicaties): DELTIC, kleine RCT TACE plus gemcitabine-cisplatine (genoemd in de NL-richtlijn); SIRCCA (gerandomiseerd, vroegtijdig gestopt, ongepubliceerd volgens de NL-richtlijn); "
            "Ghodadra et al., JVIR 2019 (doi 10.1016/j.jvir.2018.07.033, SEER-Medicare kosteneffectiviteit TARE plus chemotherapie, in archief 2019) voor Kracht van IR; Wu et al., JVIR 2023 (doi 10.1016/j.jvir.2023.01.014, NCDB propensity-gematcht TARE). "
            "Lim 'geen gerandomiseerde vergelijking met systemische therapie' aangepast: de NL-richtlijn noemt DELTIC, dus alleen voor TARE. "
            "Vergelijkingen gecorrigeerd in vergelijkingen-correcties.json (adjuvante TACE, Song, Zhang, Park; He, Mosconi en Hyder geen vergelijking).")
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar')
