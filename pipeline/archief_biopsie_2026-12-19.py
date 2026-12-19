#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart biopsie (werker 2). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'biopsie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest', titel='Preoperative percutaneous transthoracic needle biopsy and pleural recurrence after curative resection for stage I non-small cell lung cancer: a systematic review and meta-analysis',
         tijdschrift='Journal of Thoracic Disease', jaar=2026, doi='10.21037/jtd-2026-0697', sk=202606, auteur='Xu et al.',
         score={'d': 'meta', 'n': 3531, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van vergelijkende cohortstudies bij gereseceerd stadium I NSCLC, met preoperatieve percutane transthoracale naaldbiopsie (PTNB) tegen geen biopsie; 9 cohorten in de kwalitatieve synthese, 8 cohorten (3531 patienten; PTNB 1621, geen PTNB 1910) in de primaire analyse. <b>Resultaten:</b> PTNB ging samen met meer pleuraal recidief (gepoold RR 2,15; 95%-BI 1,17 tot 3,94; I² 55,7%), sterker bij subpleurale laesies (RR 5,05; 95%-BI 1,95 tot 13,10) dan bij niet-subpleurale laesies (RR 1,84; 95%-BI 0,36 tot 9,47). Ook recidief in het algemeen was vaker na PTNB (RR 1,79; 95%-BI 1,41 tot 2,27). De gepoolde gecorrigeerde HR voor pleuraal recidief uit twee cohorten was niet significant (HR 2,26; 95%-BI 0,59 tot 8,68; I² 78,2%). <b>Betekenis:</b> uitsluitend observationele studies en vooral ongecorrigeerde binaire uitkomsten; de auteurs noemen de tijd-tot-gebeurtenisschattingen beperkt en onnauwkeurig. Een signaal dat bij subpleurale tumoren een individuele afweging vraagt, geen bewezen oorzakelijk verband.',
         en='<b>Design:</b> systematic review and meta-analysis of comparative cohort studies in resected stage I NSCLC, comparing preoperative percutaneous transthoracic needle biopsy (PTNB) with no biopsy; 9 cohorts in the qualitative synthesis, 8 cohorts (3531 patients; PTNB 1621, no PTNB 1910) in the primary analysis. <b>Results:</b> PTNB was associated with more pleural recurrence (pooled RR 2.15; 95% CI 1.17 to 3.94; I² 55.7%), more strongly in subpleural lesions (RR 5.05; 95% CI 1.95 to 13.10) than in non-subpleural lesions (RR 1.84; 95% CI 0.36 to 9.47). Any recurrence was also more frequent after PTNB (RR 1.79; 95% CI 1.41 to 2.27). The pooled adjusted HR for pleural recurrence from two cohorts was not significant (HR 2.26; 95% CI 0.59 to 8.68; I² 78.2%). <b>Meaning:</b> observational studies only and mostly unadjusted binary outcomes; the authors call the time-to-event estimates limited and imprecise. A signal that calls for an individual decision in subpleural tumours, not a proven causal link.',
         pop={'bewijs': ['patients with stage I NSCLC who underwent preoperative PTNB versus those who did not'], 'door': DOOR}),
    dict(lijst='latest', titel='Recurrence Risk Following Percutaneous Transthoracic Needle Biopsy in Patients Undergoing Sublobar Resection for Stage I Lung Cancer',
         tijdschrift='Radiology', jaar=2025, doi='10.1148/radiol.250415', sk=202501, auteur='Ahn et al.',
         score={'d': 'retro', 'n': 2026, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> retrospectieve studie bij 2026 patienten met pathologisch stadium I NSCLC (tumor ≤3 cm) na sublobaire resectie (2010 tot 2021), van wie 783 (38,6%) een preoperatieve percutane transthoracale naaldbiopsie (PTNB) kregen; propensity-score-matching op 12 factoren (1144 patienten). <b>Resultaten:</b> na matching ging PTNB samen met meer recidief in het algemeen (HR 1,49; 95%-BI 1,03 tot 2,17; p=0,03) en meer locoregionaal recidief (HR 2,32; 95%-BI 1,25 tot 4,31; p=0,008), vooral in de restlong (HR 2,07; 95%-BI 1,08 tot 3,97; p=0,03). Er was geen verband met ipsilateraal pleuraal recidief (HR 1,13; p=0,79), afstandsrecidief (p=0,29) of overleving (HR 1,27; 95%-BI 0,89 tot 1,83; p=0,19). <b>Betekenis:</b> na sublobaire resectie is het signaal vooral locoregionaal en niet pleuraal; observationeel, dus selectie door laesiekenmerken die tot een biopsie leiden is niet uit te sluiten.',
         en='<b>Design:</b> retrospective study of 2026 patients with pathologic stage I NSCLC (tumour ≤3 cm) after sublobar resection (2010 to 2021), of whom 783 (38.6%) had a preoperative percutaneous transthoracic needle biopsy (PTNB); propensity score matching on 12 factors (1144 patients). <b>Results:</b> after matching, PTNB was associated with more overall recurrence (HR 1.49; 95% CI 1.03 to 2.17; p=0.03) and more local-regional recurrence (HR 2.32; 95% CI 1.25 to 4.31; p=0.008), mainly in the remnant lung (HR 2.07; 95% CI 1.08 to 3.97; p=0.03). There was no association with ipsilateral pleural recurrence (HR 1.13; p=0.79), distant recurrence (p=0.29) or overall survival (HR 1.27; 95% CI 0.89 to 1.83; p=0.19). <b>Meaning:</b> after sublobar resection the signal is mainly local-regional rather than pleural; observational, so selection by lesion features that prompt a biopsy cannot be excluded.',
         pop={'gmax': 3.0, 'bewijs': ['sublobar resection for confirmed pathologic stage I non-small cell lung cancer (tumor size ≤3 cm)'], 'door': DOOR}),
    dict(lijst='latest', titel='Percutaneous Biopsy and Recurrence Risk in Stage 1 Renal Cancer: A Propensity Score-Matched Cohort Study',
         tijdschrift='Annals of Surgical Oncology', jaar=2026, doi='10.1245/s10434-026-19195-y', sk=202602, auteur='Yoo et al.',
         score={'d': 'retro', 'n': 1158, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve cohortstudie bij cT1 niercelcarcinoom met definitieve chirurgie (2004 tot 2022): 386 opeenvolgende patienten met preoperatieve nierbiopsie tegen 772 propensity-score-gematchte controles zonder biopsie; 76,2% T1a, mediane follow-up 58 maanden (IQR 39 tot 77). <b>Resultaten:</b> geen verschil in recidiefvrije overleving (5 jaar 96,7% tegen 97,8%; p=0,35); in multivariabele analyse geen verband tussen biopsie en recidief (HR 0,71; 95%-BI 0,34 tot 1,46; p=0,35) en geen upstaging naar perirenale vetinvasie (OR 1,64; 95%-BI 0,78 tot 3,36; p=0,182). <b>Betekenis:</b> grote gematchte studie naar de oncologische veiligheid van nierbiopsie met lange follow-up; door het kleine aantal recidieven in beide groepen is een klein nadeel binnen het betrouwbaarheidsinterval niet uit te sluiten.',
         en='<b>Design:</b> retrospective cohort study of cT1 renal cell carcinoma treated with definitive surgery (2004 to 2022): 386 consecutive patients with preoperative renal mass biopsy versus 772 propensity score matched controls without biopsy; 76.2% T1a, median follow-up 58 months (IQR 39 to 77). <b>Results:</b> no difference in recurrence-free survival (5 years 96.7% versus 97.8%; p=0.35); on multivariable analysis no association between biopsy and recurrence (HR 0.71; 95% CI 0.34 to 1.46; p=0.35) and no upstaging to perinephric fat invasion (OR 1.64; 95% CI 0.78 to 3.36; p=0.182). <b>Meaning:</b> a large matched study of the oncological safety of renal mass biopsy with long follow-up; with few recurrences in either group, a small disadvantage within the confidence interval cannot be excluded.',
         pop={'bewijs': ['patients who underwent preoperative RMB and 772 propensity score-matched controls who proceeded directly to surgery for cT1 RCC'], 'door': DOOR}),
    dict(lijst='latest', titel='Performance of percutaneous core biopsy in predicting renal tumour pathology: a systematic review',
         tijdschrift='BJU International', jaar=2025, doi='10.1111/bju.70045', sk=202501, auteur='Stokes et al.',
         score={'d': 'meta', 'n': 1735, 't': 'B'},
         nl='<b>Opzet:</b> systematische review van 21 niet-gerandomiseerde cohorten (1735 patienten) met gelokaliseerde niertumoren, met de chirurgische histologie als referentie. <b>Resultaten:</b> gewogen gemiddelde sensitiviteit voor maligniteit 98% (95%-BI 96 tot 100%) en specificiteit 94% (95%-BI 84 tot 100%); fout-positief 6% en fout-negatief 2%; niet-diagnostisch 8% bij de eerste en 9% bij een tweede poging; concordantie van het subtype 92%, van de Fuhrman-graad 60% exact en 79% voor laag tegen hoog; AUC 0,97. <b>Betekenis:</b> hoge accuratesse voor maligniteit, minder betrouwbaar voor de graad; het risico op bias was in de meeste studies matig tot hoog.',
         en='<b>Design:</b> systematic review of 21 non-randomised cohorts (1735 patients) with localised renal masses, with surgical histology as reference standard. <b>Results:</b> weighted mean sensitivity for malignancy 98% (95% CI 96 to 100%) and specificity 94% (95% CI 84 to 100%); false-positive rate 6% and false-negative rate 2%; non-diagnostic 8% at the first and 9% at a second attempt; subtype concordance 92%, Fuhrman grade concordance 60% exact and 79% for low versus high grade; AUC 0.97. <b>Meaning:</b> high accuracy for malignancy, less reliable for grade; risk of bias was moderate to high in most studies.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='A Comparison of Commonly Utilized Diagnostic Biopsy Techniques for Pediatric Patients With Cancer: A Systematic Review by the APSA Cancer Committee',
         tijdschrift='Journal of Pediatric Surgery', jaar=2024, doi='10.1016/j.jpedsurg.2024.161893', sk=202401, auteur='Teke et al.',
         score={'d': 'meta', 'n': 2477, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review van de APSA Cancer Committee: 27 studies (2010 tot 2023) met 2477 patienten tot en met 21 jaar met verdenking op een solide maligniteit, van wie 2065 een beeldgeleide core-biopsie en 412 een open of laparoscopische of thoracoscopische chirurgische biopsie kregen; onder meer neuroblastoom (820), levertumoren (307), lymfoom (151) en wekedelensarcoom (96). <b>Resultaten:</b> complicaties 2,9% na core-biopsie tegen 21,4% na chirurgische biopsie (p<0,001), bloeding 2,3% tegen 22,1% (p<0,001); diagnostisch bij 90,8% tegen 98,8% (p<0,001). <b>Betekenis:</b> bij kinderen gaf core-biopsie ruim zeven keer minder complicaties tegen een lager diagnostisch percentage; vergelijking op basis van niet-gerandomiseerde studies, met kans op selectie van eenvoudiger laesies voor de naald.',
         en='<b>Design:</b> systematic review by the APSA Cancer Committee: 27 studies (2010 to 2023) with 2477 patients aged 21 or younger with suspected solid malignancy, of whom 2065 had image-guided core needle biopsy and 412 an open or laparoscopic or thoracoscopic surgical biopsy; including neuroblastoma (820), liver tumours (307), lymphoma (151) and soft tissue sarcoma (96). <b>Results:</b> complications 2.9% after core biopsy versus 21.4% after surgical biopsy (p<0.001), bleeding 2.3% versus 22.1% (p<0.001); diagnostic in 90.8% versus 98.8% (p<0.001). <b>Meaning:</b> in children core biopsy carried more than seven times fewer complications at the cost of a lower diagnostic rate; comparison based on non-randomised studies, with possible selection of easier lesions for the needle.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Incidence, timing, and risk factors of severe complications after percutaneous ultrasound-guided tumor biopsy: a proposal for safe aftercare based on 30 years´ experience',
         tijdschrift='BMC Medical Imaging', jaar=2026, doi='10.1186/s12880-026-02430-z', sk=202605, auteur='Weilert et al.',
         score={'d': 'retro', 'n': 7494, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse van een prospectief bijgehouden database van één centrum: 7494 patienten met een echogeleide core-biopsie van 522 thoracale en 6972 abdominale tumoren (1992 tot 2022), ernstige complicaties gescoord volgens Clavien-Dindo (graad 2 of hoger) en vergeleken met CIRSE. <b>Resultaten:</b> ernstige complicaties bij 29 patienten (0,39%), 90% door bloeding en 10% door pneumothorax; 28% acuut, 62% subacuut en 10% laat. Bloeding van 1% of meer kwam alleen voor na milt- (1,6%) en nierbiopsie (1,3%), elders 0 tot 0,4%; pneumothorax na transpleurale biopsie van intrapulmonale noduli 1,6%. Het bloedingsrisico hing samen met INR, het aantal naaldpassages, dubbele plaatjesremming en bij de lever een hypervasculaire tumor (p<0,05). Met de CIRSE-schaal steeg het percentage naar 0,48%; er was geen sterfte. <b>Betekenis:</b> de grootste enkelvoudige serie over echogeleide tumorbiopsie; de meeste ernstige complicaties traden op binnen 6 tot 24 uur, en de auteurs stellen een risicoaangepaste observatieduur voor die nog niet prospectief is gevalideerd.',
         en='<b>Design:</b> retrospective analysis of a prospectively maintained single-centre database: 7494 patients with ultrasound-guided core needle biopsy of 522 thoracic and 6972 abdominal tumours (1992 to 2022), serious adverse events scored by Clavien-Dindo (grade 2 or higher) and compared with CIRSE. <b>Results:</b> serious adverse events in 29 patients (0.39%), 90% bleeding-related and 10% pneumothorax-related; 28% acute, 62% subacute and 10% delayed. Bleeding of 1% or more occurred only after spleen (1.6%) and kidney biopsy (1.3%), elsewhere 0 to 0.4%; pneumothorax after transpleural biopsy of intrapulmonary nodules 1.6%. Bleeding risk was associated with INR, number of needle passes, dual antiplatelet therapy and, in the liver, a hypervascular tumour (p<0.05). The CIRSE scale raised the rate to 0.48%; there were no deaths. <b>Meaning:</b> the largest single series on ultrasound-guided tumour biopsy; most serious adverse events occurred within 6 to 24 hours, and the authors propose a risk-adjusted observation time that has not yet been prospectively validated.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'Journal of Pediatric Surgery': 'J Pediatr Surg', 'BMC Medical Imaging': 'BMC Med Imaging',
               'BJU International': 'BJU Int'}

# ---------------------------------------------------------------- tekstwijzigingen
# (veld, taal, oude tekst (deel), nieuwe tekst (deel)); vervangen per item in de lijst.
VERVANG = [
    # 1. results: recidief na PTNB
    ('results', 'nl',
     'Het bewijs over recidief na transthoracale naaldbiopsie bij vroeg longcarcinoom is tegenstrijdig. Een meta-analyse van 8 cohortstudies (2760 patienten) vond over het geheel geen hoger risico op recidief, wel op pleuraal recidief bij subpleurale laesies (Li et al., BMC Pulm Med 2020).',
     'Het bewijs over recidief na transthoracale naaldbiopsie bij vroeg longcarcinoom is observationeel en niet eenduidig, maar nieuwere studies wijzen op een hoger risico, vooral bij subpleurale tumoren. Een meta-analyse van 8 cohortstudies (2760 patienten) vond over het geheel geen hoger risico op recidief, wel op pleuraal recidief bij subpleurale laesies (Li et al., BMC Pulm Med 2020). Een nieuwere meta-analyse van 8 cohorten (3531 patienten) vond na biopsie meer pleuraal recidief (RR 2,15; 95%-BI 1,17 tot 3,94), vooral bij subpleurale laesies (RR 5,05), maar de gecorrigeerde schattingen waren onnauwkeurig (HR 2,26; 95%-BI 0,59 tot 8,68) (Xu et al., J Thorac Dis 2026).'),
    ('results', 'en',
     'Evidence on recurrence after transthoracic needle biopsy in early lung cancer is conflicting. A meta-analysis of 8 cohort studies (2760 patients) found no overall increase in recurrence, but a higher risk of pleural recurrence for subpleural lesions (Li et al., BMC Pulm Med 2020).',
     'Evidence on recurrence after transthoracic needle biopsy in early lung cancer is observational and not uniform, but newer studies point to a higher risk, especially in subpleural tumours. A meta-analysis of 8 cohort studies (2760 patients) found no overall increase in recurrence, but a higher risk of pleural recurrence for subpleural lesions (Li et al., BMC Pulm Med 2020). A newer meta-analysis of 8 cohorts (3531 patients) found more pleural recurrence after biopsy (RR 2.15; 95% CI 1.17 to 3.94), especially in subpleural lesions (RR 5.05), but the adjusted estimates were imprecise (HR 2.26; 95% CI 0.59 to 8.68) (Xu et al., J Thorac Dis 2026).'),
    ('results', 'nl',
     '(SHR 1,851; p<0,001) (Ann Surg Oncol 2026).',
     '(SHR 1,851; p<0,001) (Ann Surg Oncol 2026). Na sublobaire resectie (1144 gematchte patienten) was vooral locoregionaal recidief verhoogd (HR 2,32; p=0,008), zonder verschil in pleuraal recidief (p=0,79) of overleving (HR 1,27; p=0,19) (Ahn et al., Radiology 2025).'),
    ('results', 'en',
     '(SHR 1.851; p<0.001) (Ann Surg Oncol 2026).',
     '(SHR 1.851; p<0.001) (Ann Surg Oncol 2026). After sublobar resection (1144 matched patients) mainly local-regional recurrence was increased (HR 2.32; p=0.008), with no difference in pleural recurrence (p=0.79) or survival (HR 1.27; p=0.19) (Ahn et al., Radiology 2025).'),
    # 2. crit: zaaiing bij long niet langer zonder voorbehoud
    ('crit', 'nl',
     'bij niercelcarcinoom, long en pancreas is de kans zo klein dat de biopsie er niet om moet worden nagelaten.',
     'bij niercelcarcinoom en pancreas is de kans zo klein dat de biopsie er niet om moet worden nagelaten. Bij vroeg longcarcinoom dat voor resectie in aanmerking komt, vooral subpleuraal, is wel een individuele afweging nodig: daar is na biopsie in observationele studies vaker pleuraal of locoregionaal recidief gezien.'),
    ('crit', 'en',
     'in renal cell carcinoma, lung and pancreas the rate is so low that biopsy should not be withheld for it.',
     'in renal cell carcinoma and pancreas the rate is so low that biopsy should not be withheld for it. In early lung cancer that is a candidate for resection, especially subpleural, an individual decision is needed: observational studies have shown more pleural or local-regional recurrence after biopsy there.'),
    # 5. alts: chirurgische biopsie bij kinderen
    ('alts', 'nl',
     'Bij mesothelioom juist een vijfvoudig hoger zaaiingsrisico (22% tegen 4%).',
     'Bij mesothelioom juist een vijfvoudig hoger zaaiingsrisico (22% tegen 4%). Bij kinderen met solide tumoren vaker diagnostisch (98,8% tegen 90,8%), maar met ruim zeven keer zoveel complicaties (21,4% tegen 2,9%) (systematische review, 2477 patienten).'),
    ('alts', 'en',
     'In mesothelioma it carries a fivefold higher seeding risk (22% versus 4%).',
     'In mesothelioma it carries a fivefold higher seeding risk (22% versus 4%). In children with solid tumours more often diagnostic (98.8% versus 90.8%), but with more than seven times as many complications (21.4% versus 2.9%) (systematic review, 2477 patients).'),
]

# 3 en 4. nieuwe resultaatregels, ingevoegd na een ankerregel
NIEUWE_REGELS = [
    ('Complicaties, nier:', 'Complications, kidney',
     'Nier: core-biopsie had in een systematische review van 21 cohorten (1735 patienten) een sensitiviteit voor maligniteit van <b>98%</b> en een specificiteit van 94%, met 8% niet-diagnostisch bij de eerste poging en een exacte concordantie van de graad van slechts 60% (Stokes et al., BJU Int 2025). Preoperatieve biopsie bij cT1 niercelcarcinoom ging in een gematchte studie (386 tegen 772 patienten, mediane follow-up 58 maanden) niet samen met meer recidief: 5-jaars recidiefvrije overleving 96,7% tegen 97,8% (HR 0,71; p=0,35) (Yoo et al., Ann Surg Oncol 2026).',
     'Kidney: in a systematic review of 21 cohorts (1735 patients) core biopsy had a sensitivity for malignancy of <b>98%</b> and a specificity of 94%, with 8% non-diagnostic at the first attempt and exact grade concordance of only 60% (Stokes et al., BJU Int 2025). Preoperative biopsy in cT1 renal cell carcinoma was not associated with more recurrence in a matched study (386 versus 772 patients, median follow-up 58 months): 5-year recurrence-free survival 96.7% versus 97.8% (HR 0.71; p=0.35) (Yoo et al., Ann Surg Oncol 2026).'),
    ('Complicaties, lever:', 'Complications, liver',
     'Complicaties, echogeleide biopsie van thoracale en abdominale tumoren: in 7494 patienten uit één centrum waren ernstige complicaties <b>0,39%</b>, 90% door bloeding en zonder sterfte. De meeste traden op binnen 6 tot 24 uur, en bloeding van 1% of meer kwam alleen voor na milt- (1,6%) en nierbiopsie (1,3%) (Weilert et al., BMC Med Imaging 2026).',
     'Complications, ultrasound-guided biopsy of thoracic and abdominal tumours: in 7494 patients from one centre serious adverse events occurred in <b>0.39%</b>, 90% bleeding-related and without deaths. Most occurred within 6 to 24 hours, and bleeding of 1% or more occurred only after spleen (1.6%) and kidney biopsy (1.3%) (Weilert et al., BMC Med Imaging 2026).'),
]

# ---------------------------------------------------------------- gezien.json
OPEN_GELATEN = {'10.1016/j.jhepr.2025.101430', '10.1007/s00330-021-08359-x', '10.1016/j.jvir.2022.12.467', '10.1016/j.jvir.2021.11.001'}
BESLUITEN = {
 '10.3390/cancers18142363': ('gezien_archief', 'post-hoc analyse van prospectief cohort (Propheta Pro, 348; 123 echogeleide naaldaspiratie, vooral oppervlakkige metastasen): histologie 97%, CGP 91,1%; moleculaire adequaatheid bij NSCLC staat al op de kaart via de meta-analyse Eur J Radiol 2026'),
 '10.21037/jtd-2026-0697': ('opgenomen', 'meta-analyse 8 cohorten (3531): PTNB en pleuraal recidief RR 2,15, subpleuraal RR 5,05, gecorrigeerde HR onnauwkeurig; actualiseert Li et al. 2020; latest, results en crit bijgewerkt'),
 '10.1186/s12880-026-02430-z': ('opgenomen', 'grootste enkelvoudige serie echogeleide tumorbiopsie (7494, 1992 tot 2022): ernstige complicaties 0,39%, meeste binnen 6 tot 24 uur; screening noemde n=494 en prospectief, feitelijk retrospectieve analyse van prospectieve database; latest en nieuwe resultaatregel'),
 '10.1245/s10434-026-20464-z': ('afgewezen', 'buiten kaart: vacuumexcisie van kleine mammacarcinomen (therapeutisch), geen beeldgeleide diagnostische biopsie in de zin van de kaart'),
 '10.3390/medsci14020229': ('afgewezen', 'buiten kaart: radiologisch-pathologische discordantie na mammabiopsie, narratieve synthese zonder pooling'),
 '10.1097/js9.0000000000005106': ('gezien_archief', 'PSM 103 paren, PCNB tegen intraoperatieve biopsie: PCNB geen onafhankelijke risicofactor (p=0,16); klein, eenduidiger getoond door Xu et al. 2026 en Ann Surg Oncol 2026 op de kaart'),
 '10.3389/fmed.2026.1954945': ('afgewezen', 'buiten kaart: umbrella review over beleid bij intraductaal papilloom van de mamma, alle reviews kritisch laag (AMSTAR 2)'),
 '10.1245/s10434-026-19195-y': ('opgenomen', 'PSM 386 tegen 772, cT1 RCC, mediane follow-up 58 maanden: geen verschil in recidiefvrije overleving (HR 0,71; p=0,35); oncologische veiligheid nierbiopsie; latest en nieuwe resultaatregel nier'),
 '10.1007/s00261-026-05496-z': ('afgewezen', 'zwak bewijs: retrospectieve serie (99) zonder controlegroep, beeldvormende follow-up bij 52, korte follow-up; screening noemde meta-analyse, feitelijk serie'),
 '10.3389/fmed.2026.1950522': ('afgewezen', 'zwak bewijs: retrospectieve serie van 30 endovasculaire biopsieen, deels benigne; screening noemde prospectief'),
 '10.1002/2056-4538.70081': ('afgewezen', 'zwak bewijs: laboratoriumtechniek (cfRNA in supernatant) bij 43 patienten, geen IR-techniekvraag'),
 '10.1016/j.jpedsurg.2026.163326': ('afgewezen', 'zwak bewijs: PSM met 39 paren, tractafsluiting met weefsellijm bij kinderen, korte follow-up (mediaan 140 dagen)'),
 '10.4103/jcrt.jcrt_1888_24': ('gezien_archief', 'RCT (140) robotnavigatie tegen stapsgewijze CT-geleide punctie: alleen technische eindpunten (lokalisatie 84,1% tegen 43,7%), geen verschil in complicaties, diagnostische opbrengst niet gerapporteerd in abstract; verandert het bewijsbeeld van de kaart niet'),
 '10.3390/diagnostics15070836': ('afgewezen', 'zwak bewijs: retrospectieve vergelijking Gelfoam tegen geen Gelfoam bij nierbiopsie (250 tegen 250) zonder correctie voor selectie'),
 '10.1016/j.acra.2025.04.055': ('uitgesteld', 'tractafsluiting met gelatinespons bij longbiopsie (1126): de gelatinegroep was geselecteerd op hoog risico en het abstract geeft alleen ongecorrigeerde cijfers (pneumothorax 26,1% tegen 6,4%), de PSM-resultaten ontbreken; volledige tekst nodig'),
 '10.1111/bju.70045': ('opgenomen', 'systematische review 21 cohorten (1735): sensitiviteit 98%, specificiteit 94%, niet-diagnostisch 8%, graadconcordantie 60%; diagnostische accuratesse nierbiopsie ontbrak op de kaart; latest en nieuwe resultaatregel nier'),
 '10.1007/s00264-025-06656-4': ('afgewezen', 'buiten kaart: routinebiopsie bij kyfoplastiek voor vermoede osteoporotische fractuur (4,3% onverwachte maligniteit), eerder een onderwerp voor vertebroplastiek'),
 '10.21037/jtd-2025-850': ('gezien_archief', 'PSM 530 paren, PTNB en pleuraal recidief (sHR 3,74); dezelfde schatting is opgenomen in de meta-analyse van Xu et al., J Thorac Dis 2026, die op de kaart staat'),
 '10.1148/radiol.250415': ('opgenomen', 'PSM 1144 na sublobaire resectie: PTNB en locoregionaal recidief HR 2,32, geen verschil in pleuraal recidief of overleving; ongunstige uitkomst voor biopsie in een A-blad; latest en results bijgewerkt'),
 '10.1016/j.resinv.2025.101347': ('gezien_archief', 'retrospectieve serie (168) echogeleide thoracale core-biopsie door longartsen, 94,6% adequaat, een overlijden door pleurale zaaiing; longopbrengst en complicaties staan beter onderbouwd op de kaart (Radiology 2024, Eur Radiol 2017)'),
 '10.1016/j.ctarc.2025.100955': ('afgewezen', 'buiten kaart en zwak bewijs: tru-cut mammabiopsie bij palpabele tumoren, 115 patienten, enkel centrum'),
 '10.3348/kjr.2024.0818': ('gezien_archief', 'prospectieve haalbaarheidsstudie MRI-geleide biopsie centrale longlaesies met atelectase (107), accuratesse 97,2%; nichetechniek, verandert het bewijsbeeld niet'),
 '10.1016/j.jpedsurg.2024.161893': ('opgenomen', 'systematische review APSA (27 studies, 2477 kinderen): core-biopsie tegen chirurgische biopsie, complicaties 2,9% tegen 21,4%, diagnostisch 90,8% tegen 98,8%; vergelijkend en met een ongunstige uitkomst voor de naald; latest en alts bijgewerkt'),
 '10.14366/usg.23133': ('afgewezen', 'zwak bewijs: 36 prospectieve CEUS-biopsieen tegen historische controlegroep'),
 '10.1016/j.otoeng.2024.09.006': ('afgewezen', 'geen oncologie: biopsie bij benigne hoofd-halsafwijkingen'),
 '10.1148/radiol.221428': ('afgewezen', 'buiten kaart: MRI-pad en fusiebiopsie bij verdenking prostaatcarcinoom (urologisch diagnostisch pad)'),
 '10.1002/pbc.30789': ('gezien_archief', 'meta-analyse neuroblastoom (8 retrospectieve studies, 490): zelfde vraag en grotendeels zelfde literatuur als de bredere APSA-review (Teke et al., J Pediatr Surg 2024) die op de kaart staat'),
 '10.1007/s00330-023-09763-1': ('afgewezen', 'zwak bewijs: eerste ervaring MRI-geleide biopsie, 57 patienten zonder vergelijking'),
 '10.33314/jnhrc.v21i1.4598': ('gezien_archief', 'PSM 18G tegen 20G longbiopsie (126 per groep), geen verschil in accuratesse of complicaties; dat naalddikte weinig uitmaakt staat al op de kaart'),
 '10.1111/bju.15876': ('afgewezen', 'buiten kaart: prostaatcarcinoom na negatieve MRI en systematische biopsie (FUTURE), urologisch pad'),
 '10.1007/s00330-022-08556-2': ('gezien_archief', 'EuRECA-register (871): trend in biopsie voor cryoablatie van kleine niertumoren; geen uitkomstvergelijking, past eerder bij rcc-ablatie; nierbiopsie op de kaart via Stokes et al. 2025 en Yoo et al. 2026'),
 '10.1097/sla.0000000000004246': ('afgewezen', 'buiten kaart: vacuumbiopsie om pCR in de mamma na neoadjuvante therapie vast te stellen'),
 '10.21037/qims-22-119': ('gezien_archief', 'PSM CEUS tegen gewone echo bij subpleurale longbiopsie (345): surrogaat (cellulariteit), enkel centrum; voegt niets toe aan moleculaire adequaatheid op de kaart'),
 '10.1245/s10434-022-12697-5': ('afgewezen', 'zwak bewijs: pilot van 34 uterusbiopsieen bij verdenking sarcoom'),
 '10.1016/j.ctarc.2021.100470': ('gezien_archief', 'meta-analyse 5 studies (436) rebiopsie voor T790M, adequaatheid 86,92%; achterhaald door de bredere meta-analyse moleculaire adequaatheid NSCLC (Eur J Radiol 2026) op de kaart'),
 '10.3390/diagnostics11091641': ('gezien_archief', 'prospectieve serie echogeleide longbiopsie (762), accuratesse 93,04%; longopbrengst staat al op de kaart'),
}


def main():
    titels = {}
    for j in range(2021, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            if it.get('doi') in BESLUITEN:
                titels.setdefault(it['doi'], it['titel'])
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # publicaties
    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    # tekstvervangingen
    for veld, taal, oud, nieuw in VERVANG:
        lst = c[taal][veld]
        if any(nieuw in (x if isinstance(x, str) else x[1]) for x in lst):
            continue
        gedaan = False
        for i, x in enumerate(lst):
            if isinstance(x, str) and oud in x:
                lst[i] = x.replace(oud, nieuw, 1); gedaan = True; break
            if isinstance(x, list) and oud in x[1]:
                x[1] = x[1].replace(oud, nieuw, 1); gedaan = True; break
        if not gedaan:
            sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
        wijz.append(f'{veld}/{taal}')

    # nieuwe resultaatregels
    for anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal]['results']
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if anker in x]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'results/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi, ''), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    pc['pubs'].setdefault('pubs.rsna.org/doi/full/10.1148/radiol.232168',
                          {'gmed': 2.2, 'bewijs': ['The median lesion size was 22 mm (IQR, 15-34 mm)'], 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'open gelaten:', len(OPEN_GELATEN))


if __name__ == '__main__':
    main()
