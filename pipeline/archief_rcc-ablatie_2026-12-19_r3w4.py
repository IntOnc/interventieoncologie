#!/usr/bin/env python3
# Archiefronde 2026-12-19, run 3, werker 4: kaart rcc-ablatie (open niveau-A-items 2023, 2022 en 2021).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (volledige tekst was voor deze items niet in de repo).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'rcc-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


ANKER_LATEST = 'doi.org/10.1016/j.eururo.2023.07.012'   # NEST; nieuwe rijen komen direct daarna

# ---------------------------------------------------------------- publicaties (latest, na het anker)
PUBS = [
    dict(doi='10.1016/j.urolonc.2022.04.002', sk=202201, auteur='Yanagisawa et al.',
         titel='Differential efficacy of ablation therapy versus partial nephrectomy between clinical T1a and T1b renal tumors: A systematic review and meta-analysis',
         tijdschrift='Urologic Oncology: Seminars and Original Investigations', jaar=2022,
         score={'d': 'meta', 'n': 13996, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 27 vergelijkende studies (13.996 patiënten) naar ablatie (RFA, cryoablatie of microwave) tegen partiële nefrectomie, apart voor cT1a en cT1b. <b>Resultaten:</b> geen verschil in procentuele eGFR-daling en geen verschil in (ernstige) complicaties. Partiële nefrectomie gaf minder lokaal recidief bij cT1a (RR 0,43; 95% BI 0,28 tot 0,66) en bij cT1b (RR 0,41; 95% BI 0,23 tot 0,75). Beperkt tot percutane ablatie was er bij cT1a geen significant verschil (RR 0,61; 95% BI 0,32 tot 1,15), bij cT1b wel (RR 0,45; 95% BI 0,23 tot 0,88). Geen verschil in metastasering of kankersterfte. <b>Betekenis:</b> wijst erop dat het nadeel in lokaal recidief vooral cT1b en niet-percutane ablatie betreft; de gepoolde studies zijn retrospectief en ongematcht, dus selectie speelt mee, en de heterogeniteit staat niet in het abstract. Opvallend is dat er gepoold geen voordeel in complicaties of nierfunctie was.',
         en='<b>Design:</b> systematic review and meta-analysis of 27 comparative studies (13,996 patients) of ablation (RFA, cryoablation or microwave) versus partial nephrectomy, separately for cT1a and cT1b. <b>Results:</b> no difference in percentage eGFR decline and no difference in (severe) complications. Partial nephrectomy gave less local recurrence in cT1a (RR 0.43; 95% CI 0.28 to 0.66) and in cT1b (RR 0.41; 95% CI 0.23 to 0.75). Restricted to percutaneous ablation there was no significant difference in cT1a (RR 0.61; 95% CI 0.32 to 1.15), but there was in cT1b (RR 0.45; 95% CI 0.23 to 0.88). No difference in metastasis or cancer mortality. <b>Meaning:</b> suggests that the local recurrence disadvantage mainly concerns cT1b and non-percutaneous ablation; the pooled studies are retrospective and unmatched, so selection plays a role, and heterogeneity is not reported in the abstract. Notably, pooling showed no advantage in complications or renal function.',
         vgl_nl='27 studies (13.996 patiënten): minder lokaal recidief na partiële nefrectomie bij cT1a (RR 0,43) en cT1b (RR 0,41); <span class="irplus">bij percutane ablatie geen significant verschil bij cT1a (RR 0,61; 95% BI 0,32 tot 1,15)</span>, wel bij cT1b (RR 0,45); geen verschil in complicaties, nierfunctie, metastasering of kankersterfte.',
         vgl_en='27 studies (13,996 patients): less local recurrence after partial nephrectomy in cT1a (RR 0.43) and cT1b (RR 0.41); <span class="irplus">for percutaneous ablation no significant difference in cT1a (RR 0.61; 95% CI 0.32 to 1.15)</span>, but a difference in cT1b (RR 0.45); no difference in complications, renal function, metastasis or cancer mortality.',
         pop={'gmax': 7.0, 'bewijs': ['Studies were deemed eligible if they compared clinical outcomes in patients who underwent PN with those who underwent AT for cT1a and/or cT1b renal tumors.'], 'door': DOOR}),
    dict(doi='10.1097/ju.0000000000002798', sk=202201, auteur='Millan et al.',
         titel='A Comparison of Percutaneous Ablation Therapy to Partial Nephrectomy for cT1a Renal Cancers: Results from the Canadian Kidney Cancer Information System',
         tijdschrift='The Journal of Urology', jaar=2022,
         score={'d': 'retro', 'n': 2276, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> Canadees nationaal register (CKCis, 2011 tot 2021): 275 patiënten met percutane ablatie en 2001 met partiële nefrectomie voor een cT1aN0M0-niertumor, vergeleken met inverse probability of treatment weighting op de propensity score. <b>Resultaten:</b> mediane follow-up 2,0 jaar. 5-jaars recidiefvrije overleving 86,0% na ablatie versus 95,1% na partiële nefrectomie (p=0,003); 5-jaars totale overleving 94,2% versus 95,1% (p=0,9). Partiële nefrectomie voorspelde minder recidief (HR 0,36; p=0,003), niet de overleving (HR 0,96; p=0,9). <b>Betekenis:</b> ook bij cT1a en na correctie voor verschillen gaf percutane ablatie meer recidief, zonder verschil in overleving; de follow-up is kort, en ablatietechniek, de rol van een tweede ablatie, complicaties en nierfunctie staan niet in het abstract.',
         en='<b>Design:</b> Canadian national registry (CKCis, 2011 to 2021): 275 patients with percutaneous ablation and 2001 with partial nephrectomy for a cT1aN0M0 renal tumour, compared using inverse probability of treatment weighting on the propensity score. <b>Results:</b> median follow-up 2.0 years. 5-year recurrence-free survival 86.0% after ablation versus 95.1% after partial nephrectomy (p=0.003); 5-year overall survival 94.2% versus 95.1% (p=0.9). Partial nephrectomy predicted less recurrence (HR 0.36; p=0.003), not survival (HR 0.96; p=0.9). <b>Meaning:</b> also in cT1a and after adjustment, percutaneous ablation gave more recurrence, without a difference in survival; follow-up is short, and ablation technique, the role of a second ablation, complications and renal function are not given in the abstract.',
         vgl_nl='cT1a, nationaal register met weging (275 tegen 2001): 5-jaars recidiefvrije overleving 86,0% versus 95,1% (p=0,003); <span class="irplus">totale overleving gelijk (94,2% versus 95,1%, p=0,9)</span>; mediane follow-up 2,0 jaar.',
         vgl_en='cT1a, national registry with weighting (275 versus 2001): 5-year recurrence-free survival 86.0% versus 95.1% (p=0.003); <span class="irplus">equal overall survival (94.2% versus 95.1%, p=0.9)</span>; median follow-up 2.0 years.',
         pop={'gmax': 4.0, 'bewijs': ['Patients post-PN or -AT for cT1aN0M0 renal cancer from 2011 to 2021 were identified from the national Canadian Kidney Cancer information system.'], 'door': DOOR}),
    dict(doi='10.1245/s10434-023-14646-2', sk=202301, auteur='Attawettayanon et al.',
         titel='Thermal Ablation Versus Partial Nephrectomy for cT1 Renal Mass in a Solitary Kidney: A Matched Cohort Comparative Analysis',
         tijdschrift='Annals of Surgical Oncology', jaar=2023,
         score={'d': 'retro', 'n': 504, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve studie (1975 tot 2022) van 504 patiënten met een cT1-niertumor in een solitaire nier (409 partiële nefrectomie, 95 thermale ablatie), propensity-gematcht op leeftijd, nierfunctie, tumordiameter, R.E.N.A.L.-score en comorbiditeit tot 66 tegen 66. <b>Resultaten:</b> mediane follow-up 53 maanden. Acute nierschade bij 11% na ablatie tegen 61% na partiële nefrectomie (p<0,01); na herstel 89% versus 83% van de nierfunctie behouden (p=0,02); 5-jaars dialysevrije overleving 96% in beide groepen. 5-jaars lokaal recidiefvrije overleving 74% versus 95% en recidiefvrije overleving 62% versus 86% (beide p<0,01); kankerspecifieke overleving 96% versus 98% (p=0,7). Lokaal recidief bij 9 van 36 (25%) laparoscopische en 5 van 30 (17%) percutane ablaties. <b>Betekenis:</b> bij een solitaire nier spaart ablatie de nierfunctie beter, maar met duidelijk meer lokaal recidief en niet elk recidief was te redden; ruim de helft van de ablaties was laparoscopisch en de studie beslaat bijna vijf decennia, zodat de recidiefcijfers ongunstiger kunnen zijn dan bij hedendaagse percutane ablatie.',
         en='<b>Design:</b> retrospective study (1975 to 2022) of 504 patients with a cT1 renal mass in a solitary kidney (409 partial nephrectomy, 95 thermal ablation), propensity-matched on age, renal function, tumour diameter, R.E.N.A.L. score and comorbidity to 66 versus 66. <b>Results:</b> median follow-up 53 months. Acute kidney injury in 11% after ablation versus 61% after partial nephrectomy (p<0.01); after recovery 89% versus 83% of renal function preserved (p=0.02); 5-year dialysis-free survival 96% in both groups. 5-year local recurrence-free survival 74% versus 95% and recurrence-free survival 62% versus 86% (both p<0.01); cancer-specific survival 96% versus 98% (p=0.7). Local recurrence in 9 of 36 (25%) laparoscopic and 5 of 30 (17%) percutaneous ablations. <b>Meaning:</b> in a solitary kidney ablation preserves renal function better, but with clearly more local recurrence, and not every recurrence could be salvaged; more than half of the ablations were laparoscopic and the study spans almost five decades, so recurrence rates may be less favourable than with contemporary percutaneous ablation.',
         vgl_nl='Solitaire nier, gematcht 66 tegen 66: <span class="irplus">acute nierschade 11% versus 61%</span> en behouden nierfunctie 89% versus 83% (p=0,02); 5-jaars lokaal recidiefvrije overleving 74% versus 95% (p<0,01) en kankerspecifieke overleving 96% versus 98% (p=0,7); 36 van de 66 ablaties waren laparoscopisch.',
         vgl_en='Solitary kidney, matched 66 versus 66: <span class="irplus">acute kidney injury 11% versus 61%</span> and preserved renal function 89% versus 83% (p=0.02); 5-year local recurrence-free survival 74% versus 95% (p<0.01) and cancer-specific survival 96% versus 98% (p=0.7); 36 of the 66 ablations were laparoscopic.',
         pop={'gmax': 7.0, 'gmed': 2.4, 'bewijs': ['A retrospective study of 504 patients (1975-2022) with cT1 RMSK managed with PN (n = 409)/TA (n = 95)', 'with median tumor diameter of 2.4 cm'], 'door': DOOR}),
    dict(doi='10.23736/s2724-6051.23.05274-6', sk=202301, auteur='Klein et al.',
         titel='Percutaneous tumor ablation versus image guided robotic-assisted partial nephrectomy for cT1b renal cell carcinoma: a comparative matched-pair analysis (UroCCR 80)',
         tijdschrift='Minerva Urology and Nephrology', jaar=2023,
         score={'d': 'retro', 'n': 144, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gematchte paaranalyse (op tumorgrootte, histologie en R.E.N.A.L.-score) uit de prospectieve Franse UroCCR-database: percutane thermale ablatie tegen 3D-beeldgestuurde robotgeassisteerde partiële nefrectomie bij cT1b-niercelcarcinoom (4,1 tot 7 cm); van 198 patiënten werden er 72 tegen 72 gematcht. <b>Resultaten:</b> lokaal recidief significant hoger na ablatie (15,2% versus 4,2% na de operatie, p=0,04). Geen significant verschil in metastasering, majeure complicaties, eGFR-daling of opnameduur. <b>Betekenis:</b> bij cT1b gaf ablatie tegenover moderne beeldgestuurde robotchirurgie meer lokaal recidief, zonder het gebruikelijke voordeel in complicaties of opname; follow-up, ablatietechniek en de rol van een tweede ablatie staan niet in het abstract.',
         en='<b>Design:</b> matched-pair analysis (on tumour size, histology and R.E.N.A.L. score) from the prospective French UroCCR database: percutaneous thermal ablation versus 3D image-guided robot-assisted partial nephrectomy for cT1b renal cell carcinoma (4.1 to 7 cm); of 198 patients, 72 versus 72 were matched. <b>Results:</b> local recurrence significantly higher after ablation (15.2% versus 4.2% after surgery, p=0.04). No significant difference in metastatic progression, major complications, eGFR decline or length of stay. <b>Meaning:</b> in cT1b, ablation against modern image-guided robotic surgery gave more local recurrence, without the usual advantage in complications or stay; follow-up, ablation technique and the role of a second ablation are not given in the abstract.',
         vgl_nl='cT1b, 72 tegen 72 gematcht tegen beeldgestuurde robotchirurgie: lokaal recidief 15,2% versus 4,2% (p=0,04); geen significant verschil in metastasering, majeure complicaties, eGFR-daling of opnameduur.',
         vgl_en='cT1b, 72 versus 72 matched against image-guided robotic surgery: local recurrence 15.2% versus 4.2% (p=0.04); no significant difference in metastatic progression, major complications, eGFR decline or length of stay.',
         pop={'gmin': 4.1, 'gmax': 7.0, 'bewijs': ['for the treatment of cT1b renal cell carcinomas (4.1-7 cm)'], 'door': DOOR}),
    dict(doi='10.1097/ju.0000000000002984', sk=202201, auteur='Sorce et al.',
         titel='Cancer-specific Mortality After Cryoablation vs Heat-based Thermal Ablation in T1a Renal Cell Carcinoma',
         tijdschrift='The Journal of Urology', jaar=2022,
         score={'d': 'retro', 'n': 5936, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> SEER-database (2004 tot 2018): cT1a-niercelcarcinoom behandeld met cryoablatie of hitte-ablatie, tot 2:1 propensity-gematcht, met een competing-risks-analyse van kankerspecifieke sterfte, apart voor 3,1 tot 4 cm (1468 patiënten) en ≤3 cm (4468). <b>Resultaten:</b> bij 3,1 tot 4 cm (757 cryoablaties tegen 388 hitte-ablaties na matching) was de kankerspecifieke sterfte hoger na hitte-ablatie (HR 2,02; p<0,001); bij ≤3 cm (2217 tegen 1114) was er geen verschil (HR 1,13; p=0,5). <b>Betekenis:</b> wijst erop dat boven 3 cm cryoablatie de voorkeur heeft boven hitte-ablatie, in lijn met de richtlijngrens; registergegevens zonder recidiefgegevens, ablatiemarge of onderscheid tussen RFA en microwave, met kans op restconfounding.',
         en='<b>Design:</b> SEER database (2004 to 2018): cT1a renal cell carcinoma treated with cryoablation or heat-based ablation, up to 2:1 propensity-matched, with a competing-risks analysis of cancer-specific mortality, separately for 3.1 to 4 cm (1468 patients) and ≤3 cm (4468). <b>Results:</b> at 3.1 to 4 cm (757 cryoablations versus 388 heat-based ablations after matching) cancer-specific mortality was higher after heat-based ablation (HR 2.02; p<0.001); at ≤3 cm (2217 versus 1114) there was no difference (HR 1.13; p=0.5). <b>Meaning:</b> suggests that above 3 cm cryoablation is preferable to heat-based ablation, in line with the guideline threshold; registry data without recurrence data, ablation margin or distinction between RFA and microwave, with risk of residual confounding.',
         vgl_nl=None, vgl_en=None,
         pop={'gmax': 4.0, 'bewijs': ['we identified patients with clinical T1a stage renal cell carcinoma treated with cryoablation or heat-based thermal ablation'], 'door': DOOR}),
    dict(doi='10.1016/j.euros.2022.09.013', sk=202201, auteur='Junker et al.',
         titel='Impact of Partial Nephrectomy and Percutaneous Cryoablation on Short-term Health-related Quality of Life-A Prospective Comparative Cohort Study',
         tijdschrift='European Urology Open Science', jaar=2022,
         score={'d': 'prosp', 'n': 165, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> prospectief vergelijkend cohort in twee Deense universitaire ziekenhuizen (2019 tot 2021): 165 patiënten met cT1-niercelcarcinoom (79 partiële nefrectomie, 86 percutane cryoablatie); kwaliteit van leven met de EORTC-vragenlijst voor de behandeling en 14 en 90 dagen erna. <b>Resultaten:</b> respons 96 tot 98%. De cryoablatiepatiënten waren ouder (mediaan 69,1 tegen 62,1 jaar) en hadden bij aanvang een slechtere fysieke functie (p<0,001) en rolfunctie (p=0,009). Na 14 dagen waren de veranderingen op meerdere schalen gunstiger na cryoablatie; na 90 dagen was er op geen enkele schaal nog verschil. <b>Betekenis:</b> wijst op sneller herstel na cryoablatie, met na drie maanden een gelijke kwaliteit van leven; klein, niet gerandomiseerd en met confounding by indication. Vermoedelijk hetzelfde Deense cohort als de studies naar complicaties (JVIR 2022) en kosten (CVIR 2025) op deze pagina.',
         en='<b>Design:</b> prospective comparative cohort at two Danish university hospitals (2019 to 2021): 165 patients with cT1 renal cell carcinoma (79 partial nephrectomy, 86 percutaneous cryoablation); quality of life with the EORTC questionnaire before treatment and 14 and 90 days afterwards. <b>Results:</b> completion 96 to 98%. Cryoablation patients were older (median 69.1 versus 62.1 years) and had worse physical (p<0.001) and role functioning (p=0.009) at baseline. At 14 days the changes on several scales favoured cryoablation; at 90 days no scale differed. <b>Meaning:</b> suggests faster recovery after cryoablation, with equal quality of life after three months; small, non-randomised and with confounding by indication. Probably the same Danish cohort as the studies on complications (JVIR 2022) and costs (CVIR 2025) on this page.',
         vgl_nl='Kwaliteit van leven (79 partiële nefrectomie, 86 cryoablatie): <span class="irplus">na 14 dagen meerdere schalen gunstiger na cryoablatie</span>; na 90 dagen geen verschil; de cryoablatiepatiënten waren ouder (69,1 tegen 62,1 jaar).',
         vgl_en='Quality of life (79 partial nephrectomy, 86 cryoablation): <span class="irplus">at 14 days several scales favoured cryoablation</span>; no difference at 90 days; cryoablation patients were older (69.1 versus 62.1 years).',
         pop={'gmax': 7.0, 'bewijs': ['Patients who underwent PN or PCA between 2019 and 2021 for RCC stage cT1 at two university hospitals in Denmark were assessed.'], 'door': DOOR}),
]

AFKORTINGEN = {
    'Urologic Oncology: Seminars and Original Investigations': 'Urol Oncol',
    'Minerva Urology and Nephrology': 'Minerva Urol Nephrol',
    'European Urology Open Science': 'Eur Urol Open Sci',
}

# ---------------------------------------------------------------- tekstwijzigingen
# 1. vgl_sam ablatie|chirurgie: Millan (cT1a register), Yanagisawa (percutaan cT1a/cT1b), Klein (cT1b), Attawettayanon (solitaire nier)
VGL_SAM = {
    'nl': [
        ('(Andrews et al., Eur Urol 2019). Een meta-analyse van alleen percutane cryoablatie',
         '(Andrews et al., Eur Urol 2019). In het Canadese nationale register (gewogen, 275 percutane ablaties tegen 2001 partiële nefrectomieën) was de 5-jaars recidiefvrije overleving bij cT1a wel lager na ablatie (86,0% versus 95,1%, p=0,003), bij gelijke totale overleving (94,2% versus 95,1%) en een mediane follow-up van 2,0 jaar (Millan et al., J Urol 2022). Een meta-analyse van 27 studies (13.996 patiënten) vond bij percutane ablatie geen significant verschil in lokaal recidief bij cT1a (RR 0,61; 95% BI 0,32 tot 1,15), wel minder lokaal recidief na partiële nefrectomie bij cT1b (RR 0,45), en geen verschil in complicaties of nierfunctie (Yanagisawa et al., Urol Oncol 2022). Een meta-analyse van alleen percutane cryoablatie'),
        ('zonder recidiefgegevens (Tanas et al., CVIR 2026).',
         'zonder recidiefgegevens (Tanas et al., CVIR 2026). In een gematchte vergelijking uit het Franse UroCCR-register (72 tegen 72) was het lokaal recidief bij cT1b hoger na ablatie dan na beeldgestuurde robotgeassisteerde partiële nefrectomie (15,2% versus 4,2%, p=0,04), zonder significant verschil in complicaties, nierfunctie of opnameduur (Klein et al., Minerva Urol Nephrol 2023). Bij een solitaire nier (gematcht, 66 tegen 66) gaf ablatie minder acute nierschade (11% versus 61%), maar een lagere 5-jaars lokaal recidiefvrije overleving (74% versus 95%, p<0,01) bij gelijke kankerspecifieke overleving (96% versus 98%); 36 van de 66 ablaties waren laparoscopisch (Attawettayanon et al., Ann Surg Oncol 2023).'),
    ],
    'en': [
        ('(Andrews et al., Eur Urol 2019). A meta-analysis restricted to percutaneous cryoablation',
         '(Andrews et al., Eur Urol 2019). In the Canadian national registry (weighted, 275 percutaneous ablations versus 2001 partial nephrectomies), 5-year recurrence-free survival in cT1a was lower after ablation (86.0% versus 95.1%, p=0.003), with equal overall survival (94.2% versus 95.1%) and a median follow-up of 2.0 years (Millan et al., J Urol 2022). A meta-analysis of 27 studies (13,996 patients) found no significant difference in local recurrence for percutaneous ablation in cT1a (RR 0.61; 95% CI 0.32 to 1.15), but less local recurrence after partial nephrectomy in cT1b (RR 0.45), and no difference in complications or renal function (Yanagisawa et al., Urol Oncol 2022). A meta-analysis restricted to percutaneous cryoablation'),
        ('without recurrence data (Tanas et al., CVIR 2026).',
         'without recurrence data (Tanas et al., CVIR 2026). In a matched comparison from the French UroCCR registry (72 versus 72), local recurrence in cT1b was higher after ablation than after image-guided robot-assisted partial nephrectomy (15.2% versus 4.2%, p=0.04), without a significant difference in complications, renal function or length of stay (Klein et al., Minerva Urol Nephrol 2023). In a solitary kidney (matched, 66 versus 66) ablation gave less acute kidney injury (11% versus 61%), but lower 5-year local recurrence-free survival (74% versus 95%, p<0.01) with equal cancer-specific survival (96% versus 98%); 36 of the 66 ablations were laparoscopic (Attawettayanon et al., Ann Surg Oncol 2023).'),
    ],
}

# 2-4. sterk: punt 2 (herstel, kwaliteit van leven), punt 3 (acute nierschade solitaire nier), punt 4 (kanttekening complicaties)
STERK = {
    'nl': [
        ('<b>Kortere opname', 'alle 66 patiënten dezelfde dag naar huis (Fisher et al., JVIR 2025).',
         'alle 66 patiënten dezelfde dag naar huis (Fisher et al., JVIR 2025). Ook de kwaliteit van leven herstelde in het Deense cohort sneller: na 14 dagen scoorden meerdere schalen gunstiger na cryoablatie, na 90 dagen was er geen verschil meer (Junker et al., Eur Urol Open Sci 2022).'),
        ('<b>Nierfunctiebehoud', '(OR 0,33; Wen et al., Front Oncol 2023).',
         '(OR 0,33; Wen et al., Front Oncol 2023). Bij een solitaire nier kreeg 11% acute nierschade na ablatie, tegen 61% na partiële nefrectomie (gematcht, 66 tegen 66; Attawettayanon et al., Ann Surg Oncol 2023).'),
        ('<b class="kant">Kanttekening', 'RFA en cryoablatie (Vargas et al., 2025).',
         'RFA en cryoablatie (Vargas et al., 2025). Een meta-analyse van 27 vergelijkende studies vond geen verschil in (ernstige) complicaties of eGFR-daling ten opzichte van partiële nefrectomie (Yanagisawa et al., Urol Oncol 2022), en bij cT1b was er tegenover beeldgestuurde robotchirurgie geen significant verschil in majeure complicaties of opnameduur (Klein et al., Minerva Urol Nephrol 2023).'),
    ],
    'en': [
        ('<b>Shorter stay', 'all 66 patients went home the same day (Fisher et al., JVIR 2025).',
         'all 66 patients went home the same day (Fisher et al., JVIR 2025). Quality of life also recovered faster in the Danish cohort: at 14 days several scales favoured cryoablation, at 90 days there was no longer a difference (Junker et al., Eur Urol Open Sci 2022).'),
        ('<b>Kidney function', '(OR 0.33; Wen et al., Front Oncol 2023).',
         '(OR 0.33; Wen et al., Front Oncol 2023). In a solitary kidney, 11% had acute kidney injury after ablation, versus 61% after partial nephrectomy (matched, 66 versus 66; Attawettayanon et al., Ann Surg Oncol 2023).'),
        ('<b class="kant">Caveat', 'than RFA and cryoablation in inoperable patients (Vargas et al., 2025).',
         'than RFA and cryoablation in inoperable patients (Vargas et al., 2025). A meta-analysis of 27 comparative studies found no difference in (severe) complications or eGFR decline compared with partial nephrectomy (Yanagisawa et al., Urol Oncol 2022), and in cT1b there was no significant difference in major complications or length of stay against image-guided robotic surgery (Klein et al., Minerva Urol Nephrol 2023).'),
    ],
}
STERK_BRONNEN = {
    'nl': [
        {'t': 'Junker et al., Eur Urol Open Sci 2022 (kwaliteit van leven, Denemarken)', 'u': 'https://doi.org/10.1016/j.euros.2022.09.013'},
        {'t': 'Attawettayanon et al., Ann Surg Oncol 2023 (acute nierschade, solitaire nier)', 'u': 'https://doi.org/10.1245/s10434-023-14646-2'},
        {'t': 'Yanagisawa et al., Urol Oncol 2022 (complicaties en nierfunctie, 27 studies)', 'u': 'https://doi.org/10.1016/j.urolonc.2022.04.002'},
        {'t': 'Klein et al., Minerva Urol Nephrol 2023 (cT1b, complicaties en opname)', 'u': 'https://doi.org/10.23736/s2724-6051.23.05274-6'},
    ],
    'en': [
        {'t': 'Junker et al., Eur Urol Open Sci 2022 (quality of life, Denmark)', 'u': 'https://doi.org/10.1016/j.euros.2022.09.013'},
        {'t': 'Attawettayanon et al., Ann Surg Oncol 2023 (acute kidney injury, solitary kidney)', 'u': 'https://doi.org/10.1245/s10434-023-14646-2'},
        {'t': 'Yanagisawa et al., Urol Oncol 2022 (complications and renal function, 27 studies)', 'u': 'https://doi.org/10.1016/j.urolonc.2022.04.002'},
        {'t': 'Klein et al., Minerva Urol Nephrol 2023 (cT1b, complications and stay)', 'u': 'https://doi.org/10.23736/s2724-6051.23.05274-6'},
    ],
}

# 5. lim[0]: grens boven 3 cm, onderbouwd met Sorce et al.
LIM = {
    'nl': ('ablatie wordt daar niet routinematig aanbevolen.',
           'ablatie wordt daar niet routinematig aanbevolen. Bij 3,1 tot 4 cm wijzen registergegevens op een hogere kankerspecifieke sterfte na hitte-ablatie dan na cryoablatie (Sorce et al., J Urol 2022).'),
    'en': ('ablation is not routinely recommended there.',
           'ablation is not routinely recommended there. At 3.1 to 4 cm, registry data suggest higher cancer-specific mortality after heat-based ablation than after cryoablation (Sorce et al., J Urol 2022).'),
}

# ---------------------------------------------------------------- gezien.json: (doi, besluit, reden)
BESLUITEN = [
    # 2023
    ('10.1016/j.ejrad.2023.110943', 'gezien_archief', 'meta-analyse MWA tegen RFA/cryoablatie (10 retrospectieve studies, 2258 ablaties): minder lokaal recidief met MWA (OR 0,31), bij T1a geen verschil; modaliteitsvergelijking staat beter in Huang et al. (Lancet Oncol 2025) en de netwerk-meta-analyse (JVIR 2025)'),
    ('10.1016/j.urology.2023.06.001', 'gezien_archief', 'meta-analyse MWA tegen cryoablatie, overwegend single-arm-pooling (indirecte vergelijking): 1-jaars lokaal recidief lager met MWA (OR 0,33), verder geen verschil; Huang et al. (Lancet Oncol 2025) laat de modaliteiten beter zien'),
    ('10.1245/s10434-023-14646-2', 'opgenomen', 'PSM (66 tegen 66) thermale ablatie tegen PN bij solitaire nier: AKI 11% versus 61%, maar 5-jaars LRFS 74% versus 95% (p<0,01), CSS gelijk; belangrijke ongunstige uitkomst bij een kernindicatie; 36 van 66 ablaties laparoscopisch, periode 1975 tot 2022'),
    ('10.1016/j.jvir.2022.12.400', 'afgewezen', 'dubbel: congresabstract (SIR 2023, Abstract No. 542) zonder tekst, vermoedelijk de voorloper van de meta-analyse MWA tegen cryoablatie (Urology 2023, 10.1016/j.urology.2023.06.001)'),
    ('10.23736/s2724-6051.23.05274-6', 'opgenomen', 'gematchte paaranalyse UroCCR 80 (72 tegen 72) ablatie tegen 3D-beeldgestuurde RAPN bij cT1b: lokaal recidief hoger na ablatie (p=0,04), geen verschil in complicaties, eGFR of opname. Let op: het abstract noemt "4.2% vs. 15.2%" in omgekeerde volgorde, maar zegt expliciet dat het recidief hoger was na ablatie, dus 15,2% na ablatie'),
    ('10.1186/s40644-023-00546-x', 'gezien_archief', 'retrospectief, 30 patiënten: volumetrische MRI-marge bij MRI-geleide cryoablatie; te klein, marge staat beter onderbouwd in Borgbjerg et al. (JVIR 2026, 575 tumoren)'),
    ('10.1177/15330338231183585', 'afgewezen', 'zwak bewijs: retrospectieve MWA-serie (237) waarvan de vergelijking met active surveillance uit gepubliceerde series komt (historische controle uit andere studies), geen geldige vergelijking'),
    ('10.1016/j.urolonc.2022.11.025', 'gezien_archief', 'IPW, cryoablatie (29) tegen PN (90) bij cT1b: slechtere LRFS (RMST-verschil -22,7 maanden, p=0,046), verder gelijk; kleine ablatie-arm (n<30); cT1b staat beter onderbouwd in Andrews et al. (2019), Yanagisawa et al. (2022) en Klein et al. (2023), opgenomen'),
    ('10.1016/j.acuroe.2023.10.006', 'gezien_archief', 'prospectief, 90 patiënten: R.E.N.A.L. en PADUA voorspellen complicaties na cryoablatie matig (AUC 0,58 en 0,63); geen kaartpunt'),
    ('10.3389/fruro.2023.1324696', 'gezien_archief', 'beschrijvend cohort immuungesupprimeerden (74, waarvan 33 ablatie) zonder correctie; niche, te klein voor een vergelijking'),
    ('10.1016/j.purol.2023.09.021', 'gezien_archief', 'PSM MWA (41) tegen PN (82), één centrum, mediane follow-up 23 maanden: recidief 17,1% versus 4,9% (p=0,003), minder complicaties; ongunstige richting is op de pagina vertegenwoordigd via Millan et al. (J Urol 2022) en Attawettayanon et al. (2023), opgenomen; klein en kort'),
    # 2022
    ('10.1016/j.urolonc.2022.04.002', 'opgenomen', 'meta-analyse 27 studies (13.996): PN minder lokaal recidief bij cT1a en cT1b, maar bij percutane ablatie geen verschil bij cT1a (RR 0,61), wel bij cT1b (RR 0,45); geen verschil in complicaties of nierfunctie'),
    ('10.3389/fsurg.2022.1012897', 'gezien_archief', 'meta-analyse RFA tegen PN met follow-up van minstens 5 jaar (7 studies, 1635): geen verschil in recidief of CSS, slechtere OS (HR 1,76); patroon staat al via Chan et al. (Int J Surg 2022) en Yanagisawa et al. (2022, opgenomen)'),
    ('10.3389/fonc.2022.802437', 'gezien_archief', 'meta-analyse RFA tegen cryoablatie (10 studies, 2367): meer lokaal recidief na RFA (OR 2,25), verder geen verschil; modaliteitsvergelijking staat beter in Huang et al. (Lancet Oncol 2025); richting past bij Sorce et al. (2022, opgenomen)'),
    ('10.23736/s2724-6051.22.04881-9', 'gezien_archief', 'IPD-meta-analyse niercelcarcinoom in transplantatienier (29 studies, 357): geen verschil ablatie tegen PN bij T1a, bewijs zeer laag tot matig; niche'),
    ('10.1016/j.jacr.2022.05.017', 'afgewezen', 'buiten IR: pilot-RCT (30) van een keuzehulp, geen uitkomsten van ablatie'),
    ('10.3389/fonc.2022.732714', 'gezien_archief', 'meta-analyse MIPN tegen focale therapie (26 studies, 4420), mengt ablatie, IRE en SBRT; abstract afgekapt; overlapt met Li et al. (J Robot Surg 2024) op de pagina'),
    ('10.1186/s13643-021-01868-2', 'gezien_archief', 'systematische review kwaliteit van leven na niersparende behandeling, narratieve synthese met slechts 2 ablatiestudies; Junker et al. (Eur Urol Open Sci 2022, opgenomen) vergelijkt direct'),
    ('10.1155/2022/8446294', 'afgewezen', 'zwak bewijs: CT- tegen MRI-controle na MWA (96), randomisatie tussen beeldvormingsmethoden, geen behandelvergelijking, onduidelijke methode en 1 jaar follow-up'),
    ('10.3390/jcm11143944', 'afgewezen', 'buiten IR: review kwaliteit van leven bij active surveillance, ablatie niet apart'),
    ('10.1016/j.euros.2022.09.013', 'opgenomen', 'prospectief vergelijkend Deens cohort (79 PN, 86 cryoablatie): kwaliteit van leven na 14 dagen beter na cryoablatie, na 90 dagen gelijk; enige directe PROM-vergelijking op de pagina; vermoedelijk zelfde cohort als Junker et al. (JVIR 2022, CVIR 2025), ander eindpunt'),
    ('10.1007/s00380-022-02023-0', 'afgewezen', 'geen oncologie: katheterablatie bij atriumfibrilleren'),
    ('10.3390/diagnostics12102292', 'gezien_archief', 'PSM RFA tegen PN bij chronische nierschade, één centrum: geen verschil in eGFR-verandering, betere 5-jaars RFS na PN; abstract zonder getallen voor de uitkomsten'),
    ('10.1177/03915603221077590', 'gezien_archief', 'systematische review IRE bij niertumoren (83 patiënten, vooral series n<10, follow-up meestal <12 maanden); REWIRED (CVIR Oncology 2026) op de pagina is groter'),
    ('10.22037/uj.v19i.7056', 'afgewezen', 'zwak bewijs: review van lokalisatietechnieken voor endofytische tumoren, vooral chirurgisch, uiteenlopende ablatiegegevens zonder bruikbare vergelijking'),
    ('10.1089/end.2022.0478', 'gezien_archief', 'multicentrisch, RAPN (60) tegen percutane ablatie (92) bij volledig endofytische tumoren zonder correctie (ablatiepatiënten ouder, hogere ASA): minder complicaties en kleinere eGFR-daling na 1 jaar (-3,1 versus -15,5), geen verschil in recidief; mag niet als gecorrigeerde vergelijking op de pagina; signalering: nuanceert lim over endofytische tumoren'),
    ('10.1016/j.suronc.2022.101819', 'afgewezen', 'verkeerde populatie: lever- en pancreasmetastasectomie bij gemetastaseerd niercelcarcinoom, geen ablatie-uitkomsten'),
    ('10.1177/03915603221140964', 'afgewezen', 'zwak bewijs: narratieve review over risicofactoren voor lokaal recidief na chirurgie'),
    ('10.1097/ju.0000000000002798', 'opgenomen', 'IPTW in het Canadese nationale register (275 ablatie, 2001 PN) bij cT1a: 5-jaars RFS 86,0% versus 95,1% (p=0,003), OS gelijk; belangrijke ongunstige uitkomst bij cT1a die Andrews et al. nuanceert. Antwoord van de auteurs (10.1097/ju.0000000000003169) is een reply zonder data'),
    ('10.1007/s00330-022-09110-w', 'gezien_archief', 'PS-analyse RFA tegen MWA bij T1a (164 patiënten, twee centra): geen verschil in LTP-vrij interval (HR 0,99); modaliteitsvergelijking staat beter in Huang et al. (Lancet Oncol 2025); mogelijk overlap met CVIR 2020 (10.1007/s00270-020-02423-7)'),
    ('10.1097/ju.0000000000002984', 'opgenomen', 'SEER, PSM cryoablatie tegen hitte-ablatie bij cT1a: bij 3,1 tot 4 cm kankerspecifieke sterfte HR 2,02 voor hitte-ablatie, bij ≤3 cm geen verschil (HR 1,13); onderbouwt de grens in lim; registerdata zonder recidief'),
    # 2021
    ('10.1080/21681805.2021.1900386', 'gezien_archief', 'retrospectief, één centrum, RFA bij 118 patiënten, mediane follow-up 5 jaar: 10-jaars cumulatieve radiologische recidief 16%, majeure complicaties 1,7%; lange follow-up maar klein; langetermijndata staan beter in de prospectieve 10-jaarsstudie (Radiology 2020) en de 10-jaarsserie in CVIR Oncology 2025'),
    ('10.1111/bju.15496', 'afgewezen', 'buiten IR: enquête onder clinici over oncocytoom, geen uitkomsten'),
    ('10.1080/02656736.2021.1970826', 'gezien_archief', 'meta-analyse 9 retrospectieve studies T1b (288): lokaal recidief 0,08, primaire technische effectiviteit 86%; single-arm, T1b staat via CVIR 2026, Wu et al. (2023) en de vergelijkende studies op de pagina'),
    ('10.1038/s41467-021-26415-4', 'afgewezen', 'verkeerde populatie: gemetastaseerd niercelcarcinoom, tremelimumab met of zonder cryoablatie (29), immunologische pilot'),
    ('10.1111/iju.14758', 'gezien_archief', 'PSM ablatie (137) tegen MIPN (405) bij cT1a: 5-jaars DFS 80,4% versus 92,8% (p=0,02), minder complicaties (OR 0,41), OS gelijk; zelfde richting als Millan et al. (J Urol 2022, opgenomen), die groter is'),
    ('10.3389/fonc.2021.762547', 'afgewezen', 'verkeerde populatie en zwak bewijs: cryoablatie van de primaire tumor plus sunitinib bij gemetastaseerd niercelcarcinoom; overlevingsverschil weerspiegelt selectie'),
    ('10.1007/s00330-020-07613-y', 'gezien_archief', 'twee centra, PSM: jodiumhoudend contrast direct na ablatie van cT1a heeft geen effect op eGFR; technisch detail, geen kaartpunt'),
    ('10.1007/s12032-021-01542-6', 'gezien_archief', 'sABLATE-score (113 patiënten), complicatie- en uitkomstvoorspelling; klein, geen kaartpunt'),
    ('10.1016/j.euf.2021.02.007', 'gezien_archief', 'IPTW (42 ablatie, 39 chirurgie) bij lokaal recidief na partiële nefrectomie (REPART, UroCCR 71): minder complicaties (OR 0,22) en kleinere eGFR-daling, geen verschil in recidief; klein, korte follow-up (23 maanden) en een indicatie die de pagina nog niet behandelt; kandidaat als de pagina salvage na PN opneemt'),
]

# bestaande publicaties op rcc-ablatie zonder populatie, nagekeken in data/bronnen/abstracts.json
POP_BESTAAND = {
    'doi.org/10.1007/s00270-026-04381-y': {'gmin': 4.1, 'gmax': 7.0, 'gmed': 4.5, 'bewijs': ['All patients with renal tumors from 4.1 cm to 7 cm in our renal ablation registry who underwent CA between January 2008, and June 2024 were included in our study.', 'The median tumor diameter was 4.5 cm.']},
    'doi.org/10.1016/j.ijrobp.2025.05.089': {'geen': True},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(2019, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, ((it.get('titel') or '').rstrip('.'), it.get('pmid')))
    gm = json.load(open('data/archief/gemist.json'))
    for it in (gm['items'] if isinstance(gm, dict) else gm):
        dd = (it.get('doi') or '').lower()
        if dd in want:
            t.setdefault(dd, ((it.get('titel') or '').rstrip('.'), it.get('pmid')))
    return t


def vervang_eenmaal(tekst, oud, nieuw, wat):
    if nieuw in tekst:
        return tekst, False
    if tekst.count(oud) != 1:
        sys.exit(f'ANKER NIET EENDUIDIG: {wat}: {oud[:70]}')
    return tekst.replace(oud, nieuw), True


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # publicaties
    for p in reversed(PUBS):   # omgekeerd invoegen na het anker, zodat de volgorde van PUBS blijft
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        key = norm(url)
        if key not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                lst = c[taal]['latest']
                rij = [p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']]
                idx = [i for i, r in enumerate(lst) if norm(r[2]) == ANKER_LATEST]
                if not idx:
                    sys.exit(f'ANKER NIET GEVONDEN: latest/{taal}: {ANKER_LATEST}')
                lst.insert(idx[0] + 1, rij)
            wijz.append(f"pub {p['doi']}")
        if p['vgl_nl']:
            for taal in ('nl', 'en'):
                vr = c[taal].setdefault('vgl_res', {})
                if key not in vr:
                    vr[key] = p['vgl_' + taal]

    # afkortingen
    ak = d.setdefault('afkortingen', {})
    for k, v in AFKORTINGEN.items():
        ak.setdefault(k, v)

    # 1. vgl_sam
    for taal in ('nl', 'en'):
        s = c[taal]['vgl_sam']['ablatie|chirurgie']
        gewijzigd = False
        for oud, nieuw in VGL_SAM[taal]:
            s, g = vervang_eenmaal(s, oud, nieuw, f'vgl_sam/{taal}')
            gewijzigd = gewijzigd or g
        c[taal]['vgl_sam']['ablatie|chirurgie'] = s
        if gewijzigd:
            wijz.append(f'vgl_sam ablatie|chirurgie/{taal}')

    # 2-4. sterk
    for taal in ('nl', 'en'):
        pnt = c[taal]['sterk']['punten']
        for begin, oud, nieuw in STERK[taal]:
            idx = [i for i, x in enumerate(pnt) if x.startswith(begin)]
            if len(idx) != 1:
                sys.exit(f'ANKER NIET GEVONDEN: sterk/{taal}: {begin}')
            s, g = vervang_eenmaal(pnt[idx[0]], oud, nieuw, f'sterk/{taal}/{begin}')
            pnt[idx[0]] = s
            if g:
                wijz.append(f'sterk/{taal} punt {idx[0] + 1}')
        br = c[taal]['sterk'].setdefault('bronnen', [])
        for b in STERK_BRONNEN[taal]:
            if not any(x.get('u') == b['u'] for x in br):
                br.append(b)

    # 5. lim[0]
    for taal in ('nl', 'en'):
        oud, nieuw = LIM[taal]
        s, g = vervang_eenmaal(c[taal]['lim'][0], oud, nieuw, f'lim/{taal}')
        c[taal]['lim'][0] = s
        if g:
            wijz.append(f'lim[0]/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, besluit, reden in BESLUITEN:
        if doi.lower() in al:
            continue
        titel, pmid = titels.get(doi.lower(), ('', None))
        rec = {'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': KAART,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            rec['pmid'] = str(pmid)
        g.append(rec)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)
    ontbreekt = [b[0] for b in BESLUITEN if b[0].lower() not in titels]
    if ontbreekt:
        print('zonder titel:', ontbreekt)


if __name__ == '__main__':
    main()
