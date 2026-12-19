#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-ablatie (werker 2, run r2): 40 open niveau-A-items
# (1 uit 2025, 39 uit 2024, hoogste score eerst), na aftrek van pipeline/gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2024.json
# (voor deze items waren geen volledige teksten in data/archief/volledig beschikbaar).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='core',
         titel='Radiofrequency Ablation Versus Stereotactic Body Radiotherapy for Recurrent Small Hepatocellular Carcinoma: A Randomized, Open-Label, Controlled Trial',
         tijdschrift='Journal of Clinical Oncology', jaar=2024, doi='10.1200/JCO-24-01532', sk=202412, auteur='Xi et al.',
         score={'d': 'rct', 'n': 166, 'cmp': 1, 't': 'A'},
         vs=['rfa', 'radiotherapie'], vsreden='RFA tegen SBRT bij klein recidief HCC, gerandomiseerd',
         nl='<b>Opzet:</b> open, gerandomiseerde trial (augustus 2019 tot april 2022) bij 166 patiënten met een klein recidief HCC (één laesie van 5 cm of kleiner): SBRT (83) tegen RFA (83); primair eindpunt lokale progressievrije overleving. <b>Resultaten:</b> na een mediane follow-up van 42,8 en 42,9 maanden betere lokale progressievrije overleving na SBRT (HR 0,45; 95% BI 0,24 tot 0,87; p=0,014), met 2-jaars lokale progressievrije overleving 92,7% na SBRT tegen 75,8% na RFA. Geen verschil in progressievrije overleving (mediaan 37,6 tegen 27,6 maanden; HR 0,76; p=0,190), 2-jaarsoverleving (97,6% tegen 93,9%; HR 0,91; p=0,830) of acute en late bijwerkingen. <b>Betekenis:</b> een belangrijke ongunstige uitkomst voor RFA bij een recidief: SBRT gaf betere lokale controle, volgens de auteurs vooral bij tumoren van 2 cm of kleiner, zonder verschil in overleving. Wel alleen RFA als ablatietechniek (geen microwave), een lokaal primair eindpunt en met 19 sterfgevallen te weinig gebeurtenissen om een overlevingsverschil uit te sluiten.',
         en='<b>Design:</b> open-label randomised trial (August 2019 to April 2022) of 166 patients with a small recurrent HCC (single lesion of 5 cm or smaller): SBRT (83) versus RFA (83); primary end point local progression-free survival. <b>Results:</b> after a median follow-up of 42.8 and 42.9 months, better local progression-free survival after SBRT (HR 0.45; 95% CI 0.24 to 0.87; p=0.014), with 2-year local progression-free survival of 92.7% after SBRT versus 75.8% after RFA. No difference in progression-free survival (median 37.6 versus 27.6 months; HR 0.76; p=0.190), 2-year overall survival (97.6% versus 93.9%; HR 0.91; p=0.830) or acute and late adverse events. <b>Meaning:</b> an important unfavourable result for RFA in recurrence: SBRT gave better local control, according to the authors especially in tumours of 2 cm or smaller, without a difference in survival. However, RFA was the only ablation technique (no microwave), the primary end point is local, and with 19 deaths there are too few events to exclude a survival difference.',
         pop={'gmax': 5.0, 'nmax': 1, 'bewijs': ['patients with recurrent small HCC (single lesion ≤5 cm) were randomly assigned to receive either SBRT or RFA'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Laparoscopic liver resection versus radiofrequency ablation for small hepatocellular carcinoma: randomized clinical trial',
         tijdschrift='British Journal of Surgery', jaar=2024, doi='10.1093/bjs/znae099', sk=202404, auteur='Song et al.',
         score={'d': 'rct', 'n': 150, 'mc': 0, 'cmp': 1, 't': 'B'},
         vs=['rfa', 'chirurgie'], vsreden='laparoscopische resectie tegen RFA, gerandomiseerd',
         nl='<b>Opzet:</b> gerandomiseerde trial in één tertiair verwijscentrum in China bij 150 patiënten met klein HCC (één tumor tot 5 cm of hoogstens drie tumoren van 3 cm of kleiner): laparoscopische resectie (75) tegen RFA (75), zonder blindering; primair eindpunt totale overleving. <b>Resultaten:</b> geen verschil in totale overleving (HR 1,26; 95% BI 0,69 tot 2,30; p=0,451) of recidiefvrije overleving (HR 1,34; 95% BI 0,86 tot 2,08; p=0,189); 5-jaarsoverleving 74,7% na laparoscopische resectie tegen 67,9% na RFA, 5-jaars recidiefvrije overleving 51,6% tegen 41,0%. <b>Betekenis:</b> gerandomiseerd tegenwicht bij de gewogen registerstudies die een voordeel van laparoscopische resectie vinden. Wel eencentrisch en met 75 patiënten per arm te klein om een klinisch relevant verschil in 5-jaarsoverleving uit te sluiten; complicaties en opnameduur staan niet in het abstract.',
         en='<b>Design:</b> randomised trial in a single tertiary referral centre in China of 150 patients with small HCC (a single tumour up to 5 cm or at most three tumours of 3 cm or smaller): laparoscopic resection (75) versus RFA (75), without blinding; primary end point overall survival. <b>Results:</b> no difference in overall survival (HR 1.26; 95% CI 0.69 to 2.30; p=0.451) or recurrence-free survival (HR 1.34; 95% CI 0.86 to 2.08; p=0.189); 5-year overall survival 74.7% after laparoscopic resection versus 67.9% after RFA, 5-year recurrence-free survival 51.6% versus 41.0%. <b>Meaning:</b> randomised counterweight to the weighted registry studies that find an advantage for laparoscopic resection. However, single-centre and with 75 patients per arm too small to exclude a clinically relevant difference in 5-year survival; complications and hospital stay are not reported in the abstract.',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['Patients with small hepatocellular carcinoma who had a single nodule no larger than 5 cm, or up to three nodules of 3 cm or smaller, were eligible.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Partial hepatectomy versus interventional treatment in patients with hepatitis B virus-related hepatocellular carcinoma and clinically significant portal hypertension: a randomized comparative clinical trial',
         tijdschrift='Cancer Communications', jaar=2024, doi='10.1002/cac2.12614', sk=202409, auteur='Yuan et al.',
         score={'d': 'rct', 'n': 160, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='partiële hepatectomie tegen ablatie met of zonder TACE bij portale hypertensie, gerandomiseerd',
         nl='<b>Opzet:</b> open, gerandomiseerde trial (december 2012 tot juni 2018) bij 160 patiënten met HBV-gerelateerd HCC binnen de Milaan-criteria en klinisch significante portale hypertensie: partiële hepatectomie (80) tegen ablatie met of zonder voorafgaande TACE (80); primair eindpunt totale overleving. <b>Resultaten:</b> 5-jaarsoverleving 69,5% na hepatectomie tegen 64,9% na ablatie (p=0,325) en 5-jaars recidiefvrije overleving 46,2% tegen 45,0% (p=0,783); complicaties bij 67,5% na hepatectomie tegen 20% na ablatie. <b>Betekenis:</b> bij portale hypertensie gaf ablatie een overleving die niet significant verschilde van resectie, met veel minder complicaties. Wel alleen HBV, een deel van de ablatiegroep kreeg ook TACE, de p-waarde voor de complicaties is in het abstract afgekapt, en de auteurs lezen de uitkomst vooral als argument om portale hypertensie niet langer als contra-indicatie voor resectie te zien.',
         en='<b>Design:</b> open-label randomised trial (December 2012 to June 2018) of 160 patients with HBV-related HCC within the Milan criteria and clinically significant portal hypertension: partial hepatectomy (80) versus ablation with or without preceding TACE (80); primary end point overall survival. <b>Results:</b> 5-year overall survival 69.5% after hepatectomy versus 64.9% after ablation (p=0.325) and 5-year recurrence-free survival 46.2% versus 45.0% (p=0.783); complications in 67.5% after hepatectomy versus 20% after ablation. <b>Meaning:</b> in portal hypertension, ablation gave survival not significantly different from resection, with far fewer complications. However, HBV only, part of the ablation group also received TACE, the p value for complications is truncated in the abstract, and the authors read the result mainly as an argument to stop regarding portal hypertension as a contraindication to resection.',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['patients with clinically PHT and hepatitis B virus (HBV)-related HCC with tumors which were within the Milan criteria'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Oncological outcomes of tumor ablation compared to surgical resection in early-stage hepatocellular carcinomas: a systematic review with meta-analysis',
         tijdschrift='HPB', jaar=2024, doi='10.1016/j.hpb.2024.08.008', sk=202409, auteur='Charbonneau et al.',
         score={'d': 'meta_rct', 'n': 1736, 'cmp': 1, 't': 'B'},
         vs=['ablatie', 'chirurgie'], vsreden='meta-analyse van gerandomiseerde trials ablatie tegen resectie',
         nl='<b>Opzet:</b> systematische review en meta-analyse van 11 gerandomiseerde trials (1736 patiënten) met ablatie tegen resectie bij vroeg HCC, met een vooraf vastgelegde non-inferioriteitsmarge van 5% (RR 0,93) voor totale overleving. <b>Resultaten:</b> non-inferioriteit van ablatie voor totale overleving niet aangetoond (RR 0,92; 95% BI 0,85 tot 1,00; I² 33%); lagere recidiefvrije overleving (RR 0,80; 95% BI 0,69 tot 0,93) en meer intrahepatisch recidief (RR 1,28; 95% BI 1,10 tot 1,48) na ablatie, maar minder morbiditeit (RR 0,43; 95% BI 0,30 tot 0,62) en minder majeure complicaties (RR 0,22; 95% BI 0,07 tot 0,71). <b>Betekenis:</b> het gerandomiseerde bewijs toont niet aan dat ablatie oncologisch gelijkwaardig is aan resectie, wel dat ze veiliger is. De auteurs beoordelen de zekerheid van het bewijs als laag tot matig, ook voor de totale overleving; de vijfjaarsresultaten van SURF (2025) verschenen later.',
         en='<b>Design:</b> systematic review and meta-analysis of 11 randomised trials (1736 patients) of ablation versus resection for early HCC, with a prespecified non-inferiority margin of 5% (RR 0.93) for overall survival. <b>Results:</b> non-inferiority of ablation for overall survival not shown (RR 0.92; 95% CI 0.85 to 1.00; I² 33%); lower recurrence-free survival (RR 0.80; 95% CI 0.69 to 0.93) and more intrahepatic recurrence (RR 1.28; 95% CI 1.10 to 1.48) after ablation, but less morbidity (RR 0.43; 95% CI 0.30 to 0.62) and fewer major complications (RR 0.22; 95% CI 0.07 to 0.71). <b>Meaning:</b> the randomised evidence does not show that ablation is oncologically equivalent to resection, but it does show that it is safer. The authors rate the certainty of evidence as low to moderate, including for overall survival; the five-year SURF results (2025) appeared later.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Locoregional Therapies for Hepatocellular Carcinoma: A Systematic Review and Meta-Analysis',
         tijdschrift='JAMA Network Open', jaar=2024, doi='10.1001/jamanetworkopen.2024.47995', sk=202411, auteur='Patel et al.',
         score={'d': 'meta_rct', 'n': 11576, 'cmp': 1, 't': 'C'},
         vs=['rfa', 'chirurgie'], vsreden='paarsgewijze meta-analyse van gerandomiseerde trials; voor deze kaart resectie tegen RFA',
         nl='<b>Opzet:</b> systematische review met paarsgewijze meta-analyses van 40 gerandomiseerde trials (2010 tot 2023, 11.576 patiënten) over alle locoregionale behandelingen van niet-gemetastaseerd HCC; primair eindpunt progressievrije overleving, mediane follow-up 30,0 maanden. <b>Resultaten:</b> resectie gaf een betere progressievrije overleving (HR 0,74; 95% BI 0,63 tot 0,87; p<0,001) en totale overleving (HR 0,71; 95% BI 0,54 tot 0,95; p=0,02) dan RFA. <b>Betekenis:</b> een ongunstige uitkomst voor RFA tegenover resectie op gerandomiseerde gegevens. Het abstract noemt niet hoeveel trials en patiënten deze vergelijking droegen, noch tumorgrootte, leverfunctie of complicaties; de vijfjaarsresultaten van SURF (2025) vallen buiten de zoekperiode.',
         en='<b>Design:</b> systematic review with pairwise meta-analyses of 40 randomised trials (2010 to 2023, 11,576 patients) of all locoregional treatments for non-metastatic HCC; primary end point progression-free survival, median follow-up 30.0 months. <b>Results:</b> resection gave better progression-free survival (HR 0.74; 95% CI 0.63 to 0.87; p<0.001) and overall survival (HR 0.71; 95% CI 0.54 to 0.95; p=0.02) than RFA. <b>Meaning:</b> an unfavourable result for RFA against resection on randomised data. The abstract does not state how many trials and patients informed this comparison, nor tumour size, liver function or complications; the five-year SURF results (2025) fall outside the search period.',
         pop={'geen': True, 'door': DOOR}),
]

# Tekstwijzigingen: (taal, pad, oud, nieuw). pad: ('results', anker) of ('alts', naam).
WIJZ = [
    # 1. results: regel met overige gerandomiseerde vergelijkingen met resectie (Chen 2006) aanvullen
    ('nl', ('results', 'Vergelijkbare uitkomsten met percutane ablatie versus partiële hepatectomie bij kleine HCC (Chen et al., Ann Surg 2006).'),
     'Vergelijkbare uitkomsten met percutane ablatie versus partiële hepatectomie bij kleine HCC (Chen et al., Ann Surg 2006).',
     'Overige gerandomiseerde vergelijkingen met resectie: vergelijkbare uitkomsten met percutane ablatie bij een solitair HCC tot 5 cm (Chen et al., Ann Surg 2006). Tegen laparoscopische resectie (150 patiënten) 5-jaarsoverleving 67,9% na RFA tegen 74,7%, zonder significant verschil (p=0,451) (Song et al., Br J Surg 2024). Bij klinisch significante portale hypertensie (160 patiënten) 5-jaarsoverleving <b>64,9% na ablatie tegen 69,5%</b> na resectie (p=0,325), met complicaties bij 20% tegen 67,5% (Yuan et al., Cancer Commun 2024). In meta-analyses van alleen gerandomiseerde trials was ablatie niet non-inferieur voor totale overleving (11 trials, 1736 patiënten; RR 0,92; 95% BI 0,85 tot 1,00) en was de recidiefvrije overleving lager, met wel minder majeure complicaties (RR 0,22) (Charbonneau et al., HPB 2024); over trials van 2010 tot 2023 gaf resectie een betere totale overleving dan RFA (HR <b>0,71</b>; 95% BI 0,54 tot 0,95) (Patel et al., JAMA Netw Open 2024).'),
    ('en', ('results', 'Comparable outcomes for percutaneous ablation versus partial hepatectomy in small HCC (Chen et al., Ann Surg 2006).'),
     'Comparable outcomes for percutaneous ablation versus partial hepatectomy in small HCC (Chen et al., Ann Surg 2006).',
     'Other randomised comparisons with resection: comparable outcomes for percutaneous ablation of a solitary HCC up to 5 cm (Chen et al., Ann Surg 2006). Against laparoscopic resection (150 patients) 5-year overall survival 67.9% after RFA versus 74.7%, without a significant difference (p=0.451) (Song et al., Br J Surg 2024). In clinically significant portal hypertension (160 patients) 5-year overall survival <b>64.9% after ablation versus 69.5%</b> after resection (p=0.325), with complications in 20% versus 67.5% (Yuan et al., Cancer Commun 2024). In meta-analyses of randomised trials only, ablation was not non-inferior for overall survival (11 trials, 1736 patients; RR 0.92; 95% CI 0.85 to 1.00) and recurrence-free survival was lower, though with fewer major complications (RR 0.22) (Charbonneau et al., HPB 2024); across trials from 2010 to 2023 resection gave better overall survival than RFA (HR <b>0.71</b>; 95% CI 0.54 to 0.95) (Patel et al., JAMA Netw Open 2024).'),
    # 2. results: SBRT-regel aanvullen met de RCT bij recidief
    ('nl', ('results', '(Jung et al., J Clin Oncol 2026).'),
     'RFA was bij een deel van de patienten technisch niet uitvoerbaar (Jung et al., J Clin Oncol 2026).',
     'RFA was bij een deel van de patienten technisch niet uitvoerbaar (Jung et al., J Clin Oncol 2026). Bij een klein recidief (één tumor tot 5 cm; gerandomiseerde trial, 166 patiënten) gaf SBRT een betere lokale progressievrije overleving dan RFA (2 jaar <b>92,7% tegen 75,8%</b>; HR 0,45; p=0,014), zonder verschil in totale overleving (HR 0,91; p=0,830) (Xi et al., J Clin Oncol 2024).'),
    ('en', ('results', '(Jung et al., J Clin Oncol 2026).'),
     'RFA was technically infeasible in part of the patients (Jung et al., J Clin Oncol 2026).',
     'RFA was technically infeasible in part of the patients (Jung et al., J Clin Oncol 2026). For a small recurrence (single tumour up to 5 cm; randomised trial, 166 patients) SBRT gave better local progression-free survival than RFA (2 years <b>92.7% versus 75.8%</b>; HR 0.45; p=0.014), without a difference in overall survival (HR 0.91; p=0.830) (Xi et al., J Clin Oncol 2024).'),
    # 3. alts: chirurgische resectie
    ('nl', ('alts', 'Chirurgische resectie'),
     'bij kleine HCC vergelijkbare uitkomsten met ablatie, maar invasiever.',
     'bij HCC tot 3 cm in de SURF-trial vergelijkbare overleving als na ablatie; in meta-analyses van gerandomiseerde trials minder recidief na resectie, maar invasiever en met meer complicaties.'),
    ('en', ('alts', 'Surgical resection'),
     'comparable outcomes to ablation for small HCC, but more invasive.',
     'survival comparable to ablation for HCC up to 3 cm in the SURF trial; less recurrence after resection in meta-analyses of randomised trials, but more invasive and with more complications.'),
    # 4. alts: SBRT
    ('nl', ('alts', 'Stereotactische radiotherapie (SBRT)'),
     'Gerandomiseerd vergelijkbare lokale controle als RFA bij HCC tot 3 cm (STEREO);',
     'Gerandomiseerd vergelijkbare lokale controle als RFA bij HCC tot 3 cm (STEREO) en betere lokale controle dan RFA bij een klein recidief tot 5 cm (gerandomiseerde trial, Xi et al. 2024);'),
    ('en', ('alts', 'Stereotactic body radiotherapy (SBRT)'),
     'Comparable local control to RFA for HCC up to 3 cm in a randomised trial (STEREO);',
     'Comparable local control to RFA for HCC up to 3 cm in a randomised trial (STEREO) and better local control than RFA for a small recurrence up to 5 cm (randomised trial, Xi et al. 2024);'),
]

BESLUITEN = {
 '10.1016/j.jvir.2024.12.490': ('afgewezen', 'geen getallen: congresabstract (JVIR-supplement) zonder abstracttekst in de bestanden'),
 '10.7759/cureus.67938': ('gezien_archief', 'meta-analyse 6 RCT (826) MWA tegen RFA zonder significante verschillen; Ortiz (Cureus 2026, 38 studies) en Vietti Violi/JHEP Rep 2024 op de pagina sterker'),
 '10.2478/rjim-2024-0022': ('gezien_archief', 'meta-analyse 9 studies (755) MWA tegen RFA zonder verschil; overlapt met Ortiz (Cureus 2026) op de pagina'),
 '10.1016/j.jhepr.2024.101269': ('gezien_archief', 'dubbel: Japanse RCT MWA tegen single-needle RFA (236) staat al op de pagina onder jhep-reports.eu-link'),
 '10.1093/bjsopen/zrad158': ('gezien_archief', 'meta-analyse 14 studies oligonodulair BCLC A: geen OS-verschil resectie tegen RFA, wel DFS beter na resectie; overwegend cohorten; J Liver Cancer 2026 op de pagina dekt multinodulair BCLC A'),
 '10.1186/s12957-023-03292-3': ('gezien_archief', 'meta-analyse 19 observationele studies laparoscopische resectie tegen RFA; Masuda, Giuliante, Hobeika en nu de RCT van Song (Br J Surg 2024) dekken dit beter'),
 '10.1186/s12893-024-02376-5': ('gezien_archief', 'meta-analyse 8 observationele studies laparoscopische resectie tegen percutane RFA: OS gelijk, RFS beter na resectie, minder complicaties na RFA; zelfde beeld als gewogen studies en RCT op de pagina'),
 '10.1016/j.jss.2024.09.046': ('gezien_archief', 'netwerkmeta 25 studies (RCT en cohorten gemengd): DFS beter na resectie; Yang en Dai op de pagina en de RCT-meta-analyses van Charbonneau en Patel sterker'),
 '10.1016/j.ejso.2024.108427': ('gezien_archief', 'meta-analyse 15 cohorten salvagetransplantatie tegen herresectie of ablatie bij recidief; vraag is transplantatie, ablatie niet apart geanalyseerd'),
 '10.62713/aic.3155': ('gezien_archief', 'meta-analyse 11 studies RFA tegen resectie, opzet niet gescheiden; RCT-meta-analyses (Charbonneau HPB 2024, Patel JAMA Netw Open 2024) sterker'),
 '10.1007/s10238-023-01285-w': ('gezien_archief', 'meta-analyse 5 PSM-studies (933) bij cirrose: 5-jaars OS beter na resectie, minder complicaties na ablatie; klein en overlappend met Yang/Dai op de pagina'),
 '10.1186/s12957-024-03473-8': ('gezien_archief', 'meta-analyse 14 observationele studies laparoscopische resectie tegen RFA; zie 10.1186/s12893-024-02376-5, zelfde beeld'),
 '10.3389/fonc.2024.1370390': ('gezien_archief', 'meta-analyse 21 cohorten herresectie tegen thermale ablatie bij recidief (OS HR 0,85 voor herresectie); niet gerandomiseerd; de RCT bij laat recidief (Zhang, Radiology 2025) op de pagina is sterker bewijs'),
 '10.4240/wjgs.v16.i9.2986': ('afgewezen', 'zwak bewijs: meta-analyse 10 studies echogeleide RFA tegen chirurgie zonder effectmaten in het abstract'),
 '10.3389/fonc.2024.1473780': ('afgewezen', 'buiten kaart: levermetastasen, geen HCC'),
 '10.1016/j.ejrad.2024.111619': ('afgewezen', 'zwak bewijs: retrospectief eencentrum TACE plus ablatie (632, BCLC 0 tot B) zonder arm met ablatie alleen; screening rct onjuist; mogelijk zelfde cohort als 10.2147/jhc.s465962'),
 '10.1016/j.hpb.2024.08.008': ('opgenomen', 'meta-analyse 11 RCT (1736) ablatie tegen resectie: non-inferioriteit voor OS niet aangetoond (RR 0,92; 95% BI 0,85 tot 1,00), RFS lager, majeure complicaties RR 0,22; belangrijke nuancering van "vergelijkbare uitkomsten"; latest, resultaatregel en alts'),
 '10.1200/jco-24-01532': ('opgenomen', 'RCT (166) SBRT tegen RFA bij klein recidief tot 5 cm: LPFS beter na SBRT (HR 0,45; 2 jaar 92,7% tegen 75,8%), OS gelijk; belangrijke ongunstige uitkomst voor RFA; core, resultaatregel SBRT en alts'),
 '10.3389/fonc.2024.1442499': ('gezien_archief', 'meta-analyse 19 cohorten laparoscopische resectie tegen RFA binnen Milaan: OS gelijk, meer recidief na RFA; zie 10.1186/s12893-024-02376-5'),
 '10.1097/js9.0000000000001943': ('gezien_archief', 'meta-analyse 9 RCT (1516) resectie tegen RFA: OS niet significant verschillend, DFS beter na resectie; overlapt met Charbonneau (11 RCT, HPB 2024), die met non-inferioriteitsmarge en GRADE strenger is; samen bevestigen ze lager RFS na RFA'),
 '10.4251/wjgo.v16.i8.3672': ('afgewezen', 'buiten kaart: HAIC bij gevorderd HCC (netwerkmeta)'),
 '10.1007/s00261-024-04655-4': ('gezien_archief', 'retrospectief eencentrum 34 tegen 34 thermale ablatie met en zonder TIPS: geen verschil; klein, CVIR 2026 (stereotactische MWA bij TIPS) staat al op de pagina; screening rct onjuist'),
 '10.1093/bjs/znae099': ('opgenomen', 'eencentrische RCT (150) laparoscopische resectie tegen RFA: OS en RFS niet verschillend (p=0,451 en 0,189); gerandomiseerd tegenwicht bij Giuliante en Hobeika; latest en resultaatregel'),
 '10.1016/j.surg.2024.10.008': ('gezien_archief', 'netwerkmeta 80 studies (28.211) solitair ≤3 cm met gecorrigeerde schattingen: ablatie OS HR 1,32 tegen resectie; overwegend retrospectief, zelfde boodschap als Yang (Int J Surg 2025) op de pagina'),
 '10.1002/cac2.12614': ('opgenomen', 'RCT (160) hepatectomie tegen ablatie met of zonder TACE bij HBV-HCC binnen Milaan met klinisch significante portale hypertensie: 5-jaars OS 69,5% tegen 64,9% (p=0,325), complicaties 67,5% tegen 20%; latest en resultaatregel'),
 '10.31744/einstein_journal/2024gs0683': ('afgewezen', 'zwak bewijs: RCT met 50 patiënten RFA tegen PEI, kosten en respons na 60 dagen; RFA boven PEI is al lang vastgesteld'),
 '10.1007/s12029-024-01035-5': ('gezien_archief', 'kleine RCT (84) direct werkende antivirale middelen direct of na 1 jaar na complete ablatie: 1-jaars RFS 72,2% tegen 38%; hepatologische vraag, raakt de ablatietekst niet'),
 '10.1002/jso.27599': ('gezien_archief', 'NCDB multifocaal T2 (1225): 10-jaars OS beter na resectie (HR 0,80), 30-dagenmortaliteit 5,4% tegen 0,0%; register zonder leverfunctie, zelfde registersignaal als Lin (EJSO 2026); mogelijk zelfde bron als 10.1016/j.gassur.2024.04.021'),
 '10.14701/ahbps.24-103': ('gezien_archief', 'netwerkmeta 30 studies (2 RCT) solitair ≤3 cm: resectie gerangschikt boven RFA; zie 10.1016/j.surg.2024.10.008 en Yang op de pagina'),
 '10.1515/biol-2022-0991': ('afgewezen', 'zwak bewijs: gepoolde eenarmige series IRE en RFA bij levertumoren zonder directe vergelijking'),
 '10.1371/journal.pone.0305965': ('gezien_archief', 'meta-analyse 6 RCT (520) echogeleide RFA plus TACE: respons en overleving beter; surrogaateindpunten, Peng (JCO 2013) op de pagina'),
 '10.21037/apm-23-486': ('afgewezen', 'narratieve review zonder eigen getallen (resectie, ablatie, radiotherapie); referenties niet nagelopen in deze ronde'),
 '10.3233/thc-230868': ('afgewezen', 'zwak bewijs: meta-analyse 304 patiënten HIFU tegen RF, HIFU niet gangbaar bij HCC-ablatie'),
 '10.3390/cancers16203549': ('afgewezen', 'buiten kaart: transcriptomische signatuur en TACE, geen ablatie-uitkomst'),
 '10.1007/s12072-024-10645-x': ('gezien_archief', 'meta-analyse 8 PSM-studies (1273) laparoscopische resectie tegen RFA: 3-jaars OS beter na resectie, minder complicaties en kortere opname na RFA; beter gedekt door Song (RCT) en de gewogen studies op de pagina'),
 '10.1016/j.hpb.2024.06.009': ('gezien_archief', 'meta-analyse RFA tegen resectie naar grootte (aantal studies niet in abstract): OS beter na resectie <3 cm en >5 cm, niet bij 3 tot 5 cm; inconsistent patroon wijst op selectie, raakt de kaarttekst niet'),
 '10.3390/curroncol31010021': ('gezien_archief', 'meta-analyse bij ouderen ≥65 jaar: OS beter na chirurgie (HR 1,44), minder bijwerkingen na RFA; observationeel, aantal studies niet in abstract'),
 '10.1016/j.asjsur.2024.10.233': ('gezien_archief', 'meta-analyse 5 studies (470) cryoablatie tegen MWA: geen verschil in complete ablatie of recidief; klein, de RCT cryo tegen RFA (Wang, Hepatology 2015) op de pagina is sterker'),
 '10.1001/jamanetworkopen.2024.47995': ('opgenomen', 'meta-analyse 40 RCT (11.576) locoregionale therapie: resectie tegen RFA PFS HR 0,74 en OS HR 0,71; ongunstig voor RFA op gerandomiseerde gegevens; latest en resultaatregel'),
 '10.1186/s40644-023-00650-y': ('gezien_archief', 'prospectief (248) CEUS-CT/MRI-fusie bij op echo onzichtbare tumoren ≤3 cm: technisch succes 99,6%, 2-jaars LTP 10,9%; techniekstudie, verandert het bewijsbeeld niet'),
}


def main():
    sel = {}
    for y in (2024, 2025):
        for it in json.load(open(f'data/archief/screening/{y}.json'))['items']:
            if (it.get('doi') or '').lower() in BESLUITEN:
                sel.setdefault(it['doi'].lower(), it)
    ontbreekt = [k for k in BESLUITEN if k not in sel]
    if ontbreekt:
        sys.exit(f'NIET GEVONDEN IN SCREENING: {ontbreekt}')

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])

    for taal, (veld, sleutel), oud, nieuw in WIJZ:
        if veld == 'results':
            lst = c[taal]['results']
            for i, x in enumerate(lst):
                if nieuw in x:
                    break
                if sleutel in x and oud in x:
                    lst[i] = x.replace(oud, nieuw, 1)
                    wijz.append(f'results/{taal}: {sleutel[:40]}')
                    break
            else:
                sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {sleutel}')
        else:
            for a in c[taal]['alts']:
                if a[0] == sleutel:
                    if nieuw in a[1]:
                        break
                    if oud not in a[1]:
                        sys.exit(f'TEKST NIET GEVONDEN: alts/{taal}/{sleutel}')
                    a[1] = a[1].replace(oud, nieuw, 1)
                    wijz.append(f'alts/{taal}: {sleutel}')
                    break
            else:
                sys.exit(f'ALT NIET GEVONDEN: {taal}/{sleutel}')

    # tijdschriftafkortingen
    for lang, kort in (('British Journal of Surgery', 'Br J Surg'), ('Cancer Communications', 'Cancer Commun'),
                       ('JAMA Network Open', 'JAMA Netw Open')):
        if lang not in d['afkortingen']:
            d['afkortingen'][lang] = kort
            wijz.append('afkorting ' + lang)

    for t in json.dumps(c, ensure_ascii=False), :
        if '\u2013' in t or '\u2014' in t:
            sys.exit('EM- OF EN-DASH IN KAART')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        it = sel[doi]
        e = {'doi': doi, 'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': KAART,
             'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if it.get('pmid'):
            e['pmid'] = str(it['pmid'])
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
