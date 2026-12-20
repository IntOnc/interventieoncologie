#!/usr/bin/env python3
# Archiefronde 2026-12-20, kaart hcc-ablatie (werker 2, tweede portie): 40 open niveau-A-items (3 uit 2016, 37 uit
# 2015, hoogste score eerst), na aftrek van pipeline/gezien.json. Herhaalbaar: elke stap controleert of hij al gedaan is.
# Getallen letterlijk uit de abstracts in data/archief/screening/2015.json (geen volledige tekst in
# data/archief/volledig voor deze items). Eerste auteur uit 'auteurs' van de screening. Publicatiemaand niet te
# bevestigen: sorteersleutel 201501.
# Opgenomen (6, latest): Lee (Gastroenterology 2015, fase 3 CIK-cellen adjuvant), Di Costanzo (J Gastroenterol
# Hepatol 2015, RCT laser tegen RFA), Kim (Br J Surg 2015, RFA tegen resectie solitair tot 3 cm, gematcht, 10 jaar),
# Kang (Radiology 2015, RFA tegen niet-anatomische resectie, gematcht), Zhang (Med Oncol 2015, 837 patiënten,
# 10 jaar) en Chinnaratha (Eur J Gastroenterol Hepatol 2015, lokale progressie in de Australische praktijk).
# Tekstwijzigingen (4, beide talen): vgl_res voor Kim, Kang en Lee; res_groepen klein, ablatie+systemisch|ablatie, n
# aangevuld met de CIK-trial. Populatie: de zes opgenomen publicaties (geen auto-items meer op hcc-ablatie).
import json, re, sys

DATUM = '2026-12-20'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM

AFK = {'European Journal of Gastroenterology and Hepatology': 'Eur J Gastroenterol Hepatol'}


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Adjuvant immunotherapy with autologous cytokine-induced killer cells for hepatocellular carcinoma',
         tijdschrift='Gastroenterology', jaar=2015, doi='10.1053/j.gastro.2015.02.055', sk=201501,
         auteur='Lee et al.', score={'d': 'rct3', 'n': 230, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie+systemisch', 'ablatie'], vsreden='adjuvante autologe CIK-celtherapie na resectie, RFA of PEI (fase 3)', groep='klein',
         vgl_nl='Na resectie, RFA of PEI (230 patiënten, open-label): recidiefvrije overleving mediaan 44,0 tegen 30,0 maanden met CIK-cellen (HR 0,63).',
         vgl_en='After resection, RFA or PEI (230 patients, open label): median recurrence-free survival 44.0 versus 30.0 months with CIK cells (HR 0.63).',
         nl='<b>Opzet:</b> multicentrische, open-label fase 3-trial in Korea (NCT00699816) bij 230 patiënten na curatieve behandeling van HCC met resectie, RFA of PEI: autologe cytokine-geïnduceerde killercellen (16 injecties in 60 weken) of geen adjuvante behandeling; primair eindpunt recidiefvrije overleving. <b>Resultaten:</b> mediane recidiefvrije overleving 44,0 maanden met immunotherapie tegen 30,0 maanden zonder (HR 0,63; 95% BI 0,43 tot 0,94; eenzijdig p=0,010). Sterfte HR 0,21 (95% BI 0,06 tot 0,75), kankergerelateerde sterfte HR 0,19. Bijwerkingen 62% tegen 41% (p=0,002), ernstige bijwerkingen 7,8% tegen 3,5% (p=0,15). <b>Betekenis:</b> anders dan STORM en IMbrave050 een fase 3-trial met een langere recidiefvrije overleving na adjuvante behandeling. Open-label zonder placebo, eenzijdig getoetst, in één land en bij een gemengde populatie: het abstract splitst niet uit naar resectie of ablatie, en het sterfte-effect heeft een breed betrouwbaarheidsinterval.',
         en='<b>Design:</b> multicentre, open-label phase 3 trial in Korea (NCT00699816) of 230 patients after curative treatment of HCC by resection, RFA or PEI: autologous cytokine-induced killer cells (16 injections over 60 weeks) or no adjuvant treatment; primary endpoint recurrence-free survival. <b>Results:</b> median recurrence-free survival 44.0 months with immunotherapy versus 30.0 months without (HR 0.63; 95% CI 0.43 to 0.94; one-sided p=0.010). All-cause death HR 0.21 (95% CI 0.06 to 0.75), cancer-related death HR 0.19. Adverse events 62% versus 41% (p=0.002), serious adverse events 7.8% versus 3.5% (p=0.15). <b>Meaning:</b> unlike STORM and IMbrave050, a phase 3 trial with longer recurrence-free survival after adjuvant treatment. Open label without placebo, one-sided testing, one country and a mixed population: the abstract does not separate resection from ablation, and the effect on death has a wide confidence interval.',
         pop={'geen': True, 'bewijs': ['The study included 230 patients with HCC treated by surgical resection, radiofrequency ablation, or percutaneous ethanol injection at university-affiliated hospitals in Korea.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Radiofrequency ablation versus laser ablation for the treatment of small hepatocellular carcinoma in cirrhosis: a randomized trial',
         tijdschrift='Journal of Gastroenterology and Hepatology', jaar=2015, doi='10.1111/jgh.12791', sk=201501,
         auteur='Di Costanzo et al.', score={'d': 'rct', 'n': 140, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde non-inferioriteitstrial bij 140 patiënten met cirrose en HCC binnen de Milaan-criteria (157 haarden): RFA tegen laserablatie; primair eindpunt volledige tumorablatie, secundair tijd tot lokale progressie en overleving. <b>Resultaten:</b> volledige ablatie per patiënt 97,4% na RFA tegen 95,7% na laserablatie (verschil 1,4%; 95% BI -6,0% tot 9,0%), per haard 97,4% tegen 96,3%. Gemiddelde tijd tot lokale progressie 42,0 tegen 46,7 maanden (p=0,591); overleving na 3 jaar 89% na RFA tegen 80% na laserablatie. <b>Betekenis:</b> laserablatie was non-inferieur voor volledige ablatie, het primaire eindpunt. Voor overleving was de trial niet opgezet; het abstract geeft bij het verschil na 3 jaar geen p-waarde, en volledige ablatie kort na de behandeling zegt weinig over lokale controle op lange termijn.',
         en='<b>Design:</b> randomised non-inferiority trial of 140 patients with cirrhosis and HCC within the Milan criteria (157 nodules): RFA versus laser ablation; primary endpoint complete tumour ablation, secondary time to local progression and overall survival. <b>Results:</b> per-patient complete ablation 97.4% after RFA versus 95.7% after laser ablation (difference 1.4%; 95% CI -6.0% to 9.0%), per nodule 97.4% versus 96.3%. Mean time to local progression 42.0 versus 46.7 months (p=0.591); survival at 3 years 89% after RFA versus 80% after laser ablation. <b>Meaning:</b> laser ablation was non-inferior for complete ablation, the primary endpoint. The trial was not designed for survival; the abstract gives no p-value for the difference at 3 years, and complete ablation shortly after treatment says little about long-term local control.',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['we performed a non-inferiority randomized trial comparing RFA with LA in patients with cirrhosis and HCC within Milan criteria'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Radiofrequency ablation as an alternative to hepatic resection for single small hepatocellular carcinomas',
         tijdschrift='British Journal of Surgery', jaar=2015, doi='10.1002/bjs.9960', sk=201501,
         auteur='Kim et al.', score={'d': 'retro', 'n': 604, 'cmp': 1, 't': 'B'},
         vs=['rfa', 'chirurgie'], vsreden='RFA tegen resectie bij solitair HCC tot 3 cm zonder portale hypertensie, propensity-matching', groep='klein',
         vgl_nl='Eén HCC tot 3 cm zonder portale hypertensie (152 gematchte paren): <span class="irplus">HCC-specifieke overleving gelijk</span> (HR 1,03), recidiefvrije overleving korter na RFA (HR 1,75).',
         vgl_en='Single HCC up to 3 cm without portal hypertension (152 matched pairs): <span class="irplus">equal HCC-specific survival</span> (HR 1.03), shorter recurrence-free survival after RFA (HR 1.75).',
         nl='<b>Opzet:</b> retrospectieve vergelijking bij 604 patiënten met één HCC van maximaal 3 cm, een normale portale druk en een normaal bilirubine: resectie (273) tegen RFA (331), ook na propensity score matching (152 paren). <b>Resultaten:</b> HCC-specifieke overleving na 5 en 10 jaar 87,6% en 59,0% na resectie tegen 82,1% en 61,2% na RFA (p=0,214); recidiefvrije overleving 60,6% en 37,5% tegen 39,4% en 25,1% (p<0,001). Na matching voor RFA HCC-specifieke overleving HR 1,03 (p=0,899) en recidiefvrije overleving HR 1,75 (p<0,001). RFA gaf meer recidief op de behandelplek (aHR 1,66; p=0,026), niet elders in de lever (aHR 1,15; p=0,354). <b>Betekenis:</b> bij patiënten die ook voor resectie in aanmerking kwamen een gelijke HCC-specifieke overleving tot 10 jaar, maar meer recidief na RFA, en dat verschil zit op de behandelplek. Niet gerandomiseerd; het abstract noemt geen totale overleving, en HCC-specifieke overleving telt sterfte door leverziekte niet mee.',
         en='<b>Design:</b> retrospective comparison of 604 patients with a single HCC of at most 3 cm, normal portal pressure and normal bilirubin: resection (273) versus RFA (331), also after propensity score matching (152 pairs). <b>Results:</b> HCC-specific survival at 5 and 10 years 87.6% and 59.0% after resection versus 82.1% and 61.2% after RFA (p=0.214); recurrence-free survival 60.6% and 37.5% versus 39.4% and 25.1% (p<0.001). After matching, for RFA, HCC-specific survival HR 1.03 (p=0.899) and recurrence-free survival HR 1.75 (p<0.001). RFA carried more treatment-site recurrence (aHR 1.66; p=0.026), not elsewhere in the liver (aHR 1.15; p=0.354). <b>Meaning:</b> in patients who were also candidates for resection, equal HCC-specific survival up to 10 years, but more recurrence after RFA, and that difference lies at the treatment site. Not randomised; the abstract reports no overall survival, and HCC-specific survival does not count deaths from liver disease.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['patients with normal portal pressure and serum bilirubin level who initially underwent liver resection or RFA for a single HCC of maximum size 3 cm'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Small Hepatocellular Carcinoma: Radiofrequency Ablation versus Nonanatomic Resection--Propensity Score Analyses of Long-term Outcomes',
         tijdschrift='Radiology', jaar=2015, doi='10.1148/radiol.15141483', sk=201501,
         auteur='Kang et al.', score={'d': 'retro', 'n': 580, 'cmp': 1, 't': 'A'},
         vs=['rfa', 'chirurgie'], vsreden='percutane RFA tegen niet-anatomische resectie bij solitair HCC tot 3 cm, propensity-matching', groep='klein',
         vgl_nl='Eén HCC tot 3 cm, tegen niet-anatomische resectie, na matching: ziektevrije overleving na 5 jaar 48,9% tegen 54,4% (p=0,201); <span class="irplus">minder majeure complicaties, kortere opname</span>.',
         vgl_en='Single HCC up to 3 cm, versus nonanatomic resection, after matching: 5-year disease-free survival 48.9% versus 54.4% (p=0.201); <span class="irplus">fewer major complications, shorter stay</span>.',
         nl='<b>Opzet:</b> retrospectieve vergelijking bij 580 patiënten met één HCC tot 3 cm (BCLC 0 of A) als eerste behandeling: echogeleide percutane RFA (438) tegen niet-anatomische resectie (142), met propensity score matching (198 patiënten). <b>Resultaten:</b> vóór matching lokale tumorprogressie na 5 jaar 20,9% na RFA tegen 12,7% (p=0,093) en overleving 85,5% tegen 90,9% (p=0,194); intrahepatisch recidief op afstand 62,7% tegen 36,6% en ziektevrije overleving 31,7% tegen 61,1% (beide p<0,001), in het voordeel van resectie. Na matching geen significante verschillen: recidief op afstand 47,0% tegen 40,2% (p=0,240), ziektevrije overleving 48,9% tegen 54,4% (p=0,201). Minder majeure complicaties en een kortere opname na RFA (p<0,001). <b>Betekenis:</b> na correctie voor patiëntkenmerken geen verschil in langetermijnuitkomst met een beperkte resectie, bij minder belasting. Het grote verschil vóór matching laat zien hoeveel selectie meespeelt; de gematchte groep is klein (198 van 580) en de vergelijking is met niet-anatomische, niet met anatomische resectie.',
         en='<b>Design:</b> retrospective comparison of 580 patients with a single HCC up to 3 cm (BCLC 0 or A) as first-line treatment: ultrasound-guided percutaneous RFA (438) versus nonanatomic resection (142), with propensity score matching (198 patients). <b>Results:</b> before matching 5-year local tumour progression 20.9% after RFA versus 12.7% (p=0.093) and overall survival 85.5% versus 90.9% (p=0.194); intrahepatic distant recurrence 62.7% versus 36.6% and disease-free survival 31.7% versus 61.1% (both p<0.001), in favour of resection. After matching no significant differences: distant recurrence 47.0% versus 40.2% (p=0.240), disease-free survival 48.9% versus 54.4% (p=0.201). Fewer major complications and a shorter hospital stay after RFA (p<0.001). <b>Meaning:</b> after adjustment for patient characteristics no difference in long-term outcome versus a limited resection, with less burden. The large difference before matching shows how much selection matters; the matched group is small (198 of 580) and the comparison is with nonanatomic, not anatomic, resection.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['patients with a single Barcelona Clinic Liver Cancer (BCLC) stage 0 or A hepatocellular carcinoma', 'Data were reviewed from 580 patients with HCCs measuring 3 cm or smaller'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Long-term outcomes and prognostic analysis of radiofrequency ablation for small hepatocellular carcinoma: 10-year follow-up in Chinese patients',
         tijdschrift='Medical Oncology', jaar=2015, doi='10.1007/s12032-015-0532-z', sk=201501,
         auteur='Zhang et al.', score={'d': 'serie', 'n': 837, 't': 'C'},
         nl='<b>Opzet:</b> Chinese serie (2001 tot 2012) van 837 patiënten met 1020 HCC-haarden tot 3 cm, behandeld met RFA, met follow-up tot 10 jaar. <b>Resultaten:</b> volledige ablatie 98,8% (1008 van 1020). Overleving na 1, 3, 5 en 10 jaar 91%, 71%, 54% en 33%; recidiefvrije overleving 74%, 44%, 30% en 15%. Aantal tumoren, Child-Pugh-klasse en gamma-GT voorspelden de overleving. Geen procedure-gerelateerde sterfte, majeure complicaties 0,59% (5 van 837). <b>Betekenis:</b> een van de grootste series met 10 jaar follow-up, met weinig complicaties; een recidiefvrije overleving van 15% na 10 jaar laat zien dat recidief op lange termijn de regel is. Zonder vergelijkingsarm: de conclusie van de auteurs dat de overleving vergelijkbaar is met resectie volgt niet uit deze studie.',
         en='<b>Design:</b> Chinese series (2001 to 2012) of 837 patients with 1020 HCC nodules up to 3 cm treated with RFA, with follow-up up to 10 years. <b>Results:</b> complete ablation 98.8% (1008 of 1020). Survival at 1, 3, 5 and 10 years 91%, 71%, 54% and 33%; recurrence-free survival 74%, 44%, 30% and 15%. Tumour number, Child-Pugh class and gamma-GT predicted survival. No procedure-related deaths, major complications 0.59% (5 of 837). <b>Meaning:</b> one of the largest series with 10-year follow-up, with few complications; recurrence-free survival of 15% at 10 years shows that recurrence is the rule in the long term. No comparison arm: the authors\' conclusion that survival is comparable with resection does not follow from this study.',
         pop={'gmax': 3.0, 'bewijs': ['837 patients with HCC nodules ≤3 cm treated with RFA were enrolled in this study'], 'door': DOOR}),
    dict(lijst='latest',
         titel='High local recurrence of early-stage hepatocellular carcinoma after percutaneous thermal ablation in routine clinical practice',
         tijdschrift='European Journal of Gastroenterology and Hepatology', jaar=2015, doi='10.1097/meg.0000000000000270', sk=201501,
         auteur='Chinnaratha et al.', score={'d': 'retro', 'n': 126, 'mc': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie in drie Australische tertiaire centra (2006 tot 2012) bij 126 opeenvolgende patiënten met 145 HCC-haarden in een vroeg stadium, behandeld met RFA of microwave in de dagelijkse praktijk; primair eindpunt lokale tumorprogressie. <b>Resultaten:</b> lokale tumorprogressie bij 23,4% van de haarden (34 van 145), bij haarden van 2 cm of kleiner 15,9%; niet verschillend tussen RFA en microwave (22,8% tegen 25,8%; p=0,7). Slecht gedifferentieerd HCC (HR 4,8) en AFP boven 50 kIU/l (HR 8,2) voorspelden lokale progressie. Procedure-gerelateerde complicaties 4,8%, geen sterfte. <b>Betekenis:</b> een westerse praktijkserie met meer lokale progressie dan in de trials op deze pagina, ook onder 2 cm; met een gemiddelde follow-up van 13,5 maanden is de progressie op lange termijn eerder hoger. Klein, met brede intervallen rond de voorspellers.',
         en='<b>Design:</b> retrospective study at three Australian tertiary centres (2006 to 2012) of 126 consecutive patients with 145 early-stage HCC nodules treated with RFA or microwave in routine practice; primary endpoint local tumour progression. <b>Results:</b> local tumour progression in 23.4% of nodules (34 of 145), in nodules of 2 cm or smaller 15.9%; no difference between RFA and microwave (22.8% versus 25.8%; p=0.7). Poorly differentiated HCC (HR 4.8) and AFP above 50 kIU/l (HR 8.2) predicted local progression. Procedure-related adverse events 4.8%, no deaths. <b>Meaning:</b> a Western routine-practice series with more local progression than in the trials on this page, also below 2 cm; with a mean follow-up of 13.5 months, long-term progression is likely higher. Small, with wide intervals around the predictors.',
         pop={'geen': True, 'bewijs': ['consecutive patients with early-stage HCC treated with a curative intent across three tertiary Australian centres between 2006 and 2012 with either radiofrequency ablation or microwave ablation'], 'door': DOOR}),
]

TEKST = {}

N_NL_OUD = 'verbeterde de progressievrije overleving niet (HR 0,96; HEAT, fase 3; Tak et al., Clin Cancer Res 2017).'
N_EN_OUD = 'did not improve progression-free survival either (HR 0.96; HEAT, phase 3; Tak et al., Clin Cancer Res 2017).'
GROEP_TEKST = {
    'nl': [('klein', 'ablatie+systemisch|ablatie', 'n', N_NL_OUD,
            N_NL_OUD + ' Een Koreaanse open-label fase 3-trial met autologe CIK-cellen na resectie, RFA of PEI vond wel een langere recidiefvrije overleving (mediaan 44,0 tegen 30,0 maanden; HR 0,63; Lee et al., Gastroenterology 2015).')],
    'en': [('klein', 'ablatie+systemisch|ablatie', 'n', N_EN_OUD,
            N_EN_OUD + ' A Korean open-label phase 3 trial of autologous CIK cells after resection, RFA or PEI did find longer recurrence-free survival (median 44.0 versus 30.0 months; HR 0.63; Lee et al., Gastroenterology 2015).')],
}

BESLUITEN = {
 '10.1097/sla.0000000000001719': ('afgewezen', 'erratum zonder eigen data; het oorspronkelijke artikel (10.1097/sla.0000000000001178, resectie tegen RFA tot 2 cm) is eerder beoordeeld'),
 '10.1007/s00330-016-4604-z': ('gezien_archief', 'klinisch significante portale hypertensie bij RFA (280 patiënten, PSM): 5-jaars OS ongecorrigeerd 50,6% tegen 76,7%, na matching niet verschillend; ondersteunt crit (ablatie bij portale hypertensie), raakt de tekst niet'),
 'pmid:27354613': ('afgewezen', 'zwak bewijs: 88 patiënten met portale hypertensie, waarvan 20 RFA, IPTW, geen getallen in het abstract'),
 '10.1016/s1470-2045(15)00198-9': ('gezien_archief', 'staat al op de pagina (STORM, kernpublicatie, vergelijking adjuvant)'),
 '10.1002/hep.27548': ('gezien_archief', 'staat al op de pagina (Wang, cryoablatie tegen RFA, kernpublicatie)'),
 '10.1016/j.clinre.2015.07.008': ('gezien_archief', 'meta-analyse van 8 RCTs RFA plus TACE tegen RFA (OS HR 0,60); Peng (J Clin Oncol 2013), Kim (Clin Mol Hepatol 2023, netwerkmeta-analyse) en Li (Cancer Med 2021) op de pagina'),
 '10.1111/hepr.12568': ('gezien_archief', 'meta-analyse van 21 gemengde studies RFA, TACE en combinatie; dezelfde boodschap met sterkere bronnen (Peng, Kim, Li) op de pagina'),
 '10.1053/j.gastro.2015.02.055': ('opgenomen', 'fase 3-RCT (230 patiënten, Korea, open-label): adjuvante CIK-cellen na resectie, RFA of PEI, recidiefvrije overleving 44,0 tegen 30,0 maanden (HR 0,63); enige positieve adjuvante fase 3-trial, nuanceert de vergelijking ablatie+systemisch; latest, vgl_res en n bijgewerkt'),
 'pmid:25778320': ('gezien_archief', 'meta-analyse van 5 niet-gerandomiseerde studies RFA tegen herresectie bij recidief binnen Milaan; Xia (JAMA Oncol 2020, RCT), Yeow (World J Surg 2022) en Yang (Int J Hyperthermia 2021) op de pagina'),
 '10.3748/wjg.v21.i42.12197': ('gezien_archief', 'meta-analyse ouderen tegen jongeren per behandeling (23 studies), geen vergelijking tussen behandelingen; crit noemt de gematchte vergelijkingen bij ouderen (Kaibori, Kim)'),
 '10.1111/jgh.12791': ('opgenomen', 'RCT (140 patiënten) laserablatie tegen RFA binnen Milaan: volledige ablatie 97,4% tegen 95,7%, non-inferieur; techniekvergelijking die nog niet op de pagina stond; latest'),
 '10.1016/j.jss.2015.01.042': ('gezien_archief', 'meta-analyse van 7 studies RFA tegen resectie bij intrahepatisch recidief: OS gelijk, meer nieuw recidief na RFA; Xia (RCT), Zhang (Radiology 2025, RCT) en Yeow (2022) op de pagina'),
 '10.1186/s12957-015-0516-7': ('gezien_archief', 'meta-analyse van RCTs RFA tegen PEI: voordeel RFA alleen in Aziatische studies met selectiebias; PEI geen gangbare techniek, netwerkmeta-analyse (Wade, Health Technol Assess 2023) op de pagina'),
 '10.3109/00365521.2014.953572': ('gezien_archief', 'Australisch retrospectief cohort (146 patiënten, screening als RCT onjuist), alleen multivariabel gecorrigeerd: tot 3 cm geen verschil in overleving met resectie; SURF en grotere gecorrigeerde cohorten op de pagina'),
 '10.1097/meg.0000000000000270': ('opgenomen', 'westerse praktijkserie (126 patiënten, 3 centra): lokale tumorprogressie 23,4%, tot 2 cm 15,9%, RFA en microwave gelijk; belangrijke ongunstige uitkomst buiten trials; latest'),
 '10.1002/14651858.cd006745.pub3': ('afgewezen', 'verkeerde interventie: PEI of azijnzuurinjectie, geen thermale ablatie; drie kleine RCTs'),
 'pmid:25683938': ('afgewezen', 'zwak bewijs: sorafenib plus RFA, 62 patiënten; tegengesproken door STORM (fase 3, op de pagina)'),
 'pmid:26617907': ('afgewezen', 'geen getallen: abstract onvolledig, levertumor niet gespecificeerd'),
 '10.1111/liv.12713': ('afgewezen', 'narratieve review zonder eigen data (screening als RCT onjuist)'),
 '10.1097/sla.0000000000001384': ('afgewezen', 'buiten kaartvraag: locoregionale overbrugging vóór transplantatie, TACE en ablatie gemengd'),
 '10.1002/hep.27714': ('afgewezen', 'dubbel: correspondentie bij Wang (Hepatology 2015, op de pagina), geen abstract'),
 '10.1007/978-1-4939-2727-2_19': ('afgewezen', 'buiten IR: trialopzet oncolytisch virus zonder resultaten'),
 '10.1159/000375166': ('afgewezen', 'zwak bewijs: 15 patiënten, technisch eindpunt (grootte ablatiezone)'),
 '10.3109/02656736.2015.1099168': ('afgewezen', 'zwak bewijs: metronome chemotherapie na RFA, 50 patiënten, surrogaateindpunt'),
 '10.4238/2015.december.22.24': ('gezien_archief', 'meta-analyse van 6 studies TACE plus RFA tegen RFA; Peng, Kim en Li op de pagina'),
 '10.17219/acem/29760': ('afgewezen', 'buiten IR: adjuvant interferon na curatieve chirurgie'),
 '10.1007/s12032-015-0532-z': ('opgenomen', 'serie van 837 patiënten met HCC tot 3 cm na RFA en 10 jaar follow-up: OS na 10 jaar 33%, majeure complicaties 0,59%; langste grote serie, nog niet op de pagina; latest'),
 '10.12816/0017599': ('afgewezen', 'zwak bewijs: laparoscopisch geassisteerde RFA bij 49 patiënten zonder uitkomstmaten'),
 '10.3748/wjg.v21.i5.1554': ('gezien_archief', 'RFA op moeilijke plaatsen (382 tegen 88): LTP 12,7% tegen 7,1%, OS niet verschillend; Kim (J Vasc Interv Radiol 2025) en Han (Eur Radiol 2023) op de pagina'),
 '10.1016/j.jvir.2015.04.006': ('afgewezen', 'verkeerde interventie: overwegend embolisatie bij HCC met extrahepatische ziekte'),
 '10.1159/000438477': ('afgewezen', 'narratieve review over sorafenib'),
 'pmid:26897959': ('afgewezen', 'zwak bewijs: meta-analyse van 4 retrospectieve studies TACE plus RFA tegen resectie, geen getallen in het abstract'),
 '10.3748/wjg.v21.i13.3843': ('afgewezen', 'narratieve review over HAIC bij gevorderd HCC, buiten kaart'),
 '10.1097/md.0000000000001808': ('gezien_archief', 'nomogram voor recidief na RFA (836 patiënten): bij hoog risico 5-jaars OS 74% na resectie tegen 60% na RFA (PSM); prognostisch model, Taiwanese vergelijkingen (Chu, Liver Int 2019) en Kim (Br J Surg 2015, opgenomen) dekken de vraag'),
 '10.1002/bjs.9960': ('opgenomen', 'RFA tegen resectie bij solitair HCC tot 3 cm zonder portale hypertensie (604 patiënten, 152 gematchte paren, 10 jaar): HCC-specifieke overleving HR 1,03, recidiefvrije overleving HR 1,75; vgl_res; latest'),
 '10.1111/hpb.12446': ('gezien_archief', 'NCDB 2002 tot 2011, solitair tot 3 cm: 5-jaars OS na matching 54% na resectie tegen 37% na ablatie (HR 0,62 voor resectie); ongunstig, maar zelfde database als de grotere en recentere NCDB-analyse 2004 tot 2018 (J Surg Oncol 2023) en SEER-Medicare (Charalel, J Am Coll Radiol 2022) op de pagina, die hetzelfde laten zien'),
 '10.1148/radiol.15141483': ('opgenomen', 'percutane RFA tegen niet-anatomische resectie bij solitair HCC tot 3 cm (580 patiënten, PSM 198): na matching geen verschil, minder majeure complicaties en kortere opname; mogelijk deels hetzelfde Seoelse centrum als Lee (J Hepatol 2018, perivasculair), andere vraag; vgl_res; latest'),
 '10.1111/1751-2980.12223': ('afgewezen', 'epidemiologie van HCC in Maleisië, geen ablatie-uitkomsten'),
 '10.3748/wjg.v21.i38.10898': ('afgewezen', 'verkeerde interventie: prognostische marker na resectie'),
 '10.1007/s00268-015-2956-1': ('gezien_archief', 'systematische review ablatie bij recidief (19 studies): 5-jaars OS na RFA 40%; RCTs Xia en Zhang en meta-analyse Yeow op de pagina'),
}


def main():
    sel = {}
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        k = (it.get('doi') or '').lower() or 'pmid:' + str(it.get('pmid'))
        sel.setdefault(k, it)
    ontbreekt = [k for k in BESLUITEN if k not in sel]
    if ontbreekt:
        sys.exit(f'NIET IN OVERZICHT: {ontbreekt}')
    for p in PUBS:
        if sel[p['doi'].lower()]['titel'].rstrip('.') != p['titel']:
            sys.exit(f"TITEL WIJKT AF: {p['doi']}")

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    for k, v in AFK.items():
        d['afkortingen'].setdefault(k, v)

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        if 'vgl_nl' in p:
            for t in ('nl', 'en'):
                if norm(url) not in c[t]['vgl_res']:
                    c[t]['vgl_res'][norm(url)] = p['vgl_' + t]
                    wijz.append(f'vgl_res/{t}: {p["doi"]}')
                c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    for veld, per_taal in TEKST.items():
        for taal, paren in per_taal.items():
            lst = c[taal][veld]
            for oud, nieuw in paren:
                if any(nieuw in x for x in lst):
                    continue
                idx = [i for i, x in enumerate(lst) if oud in x]
                if len(idx) != 1:
                    sys.exit(f'TEKST NIET EENDUIDIG GEVONDEN ({veld}/{taal}): {oud[:60]} -> {len(idx)}')
                lst[idx[0]] = lst[idx[0]].replace(oud, nieuw)
                wijz.append(f'{veld}/{taal}: {oud[:40]}')

    for taal, items in GROEP_TEKST.items():
        groepen = {g['id']: g for g in c[taal]['res_groepen']}
        for gid, paar, sl, oud, nieuw in items:
            v = groepen[gid]['vgl_sam'][paar]
            if nieuw in v[sl]:
                continue
            if oud not in v[sl]:
                sys.exit(f'GROEPTEKST NIET GEVONDEN ({taal}/{gid}/{paar}/{sl}): {v[sl][:120]}')
            v[sl] = v[sl].replace(oud, nieuw)
            wijz.append(f'res_groepen/{taal}/{gid}/{paar}/{sl}')

    for veld in ('lim', 'latest', 'core'):
        if len(c['nl'][veld]) != len(c['en'][veld]):
            sys.exit(f'{veld} NL/EN ONGELIJK')
    for t in ('nl', 'en'):
        for p in PUBS:
            u = norm('https://doi.org/' + p['doi'])
            if u in c[t]['vgl_res'] and len(c[t]['vgl_res'][u].split()) > 30:
                sys.exit(f'VGL_RES TE LANG {t} {u}')
    alles = json.dumps([PUBS, TEKST, GROEP_TEKST, BESLUITEN], ensure_ascii=False)
    if '\u2013' in alles or '\u2014' in alles:
        sys.exit('EM- OF EN-DASH IN NIEUWE TEKST')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid') and not x.get('doi')}
    for k, (besluit, reden) in BESLUITEN.items():
        if k in al:
            continue
        it = sel[k]
        rec = {}
        if not k.startswith('pmid:'):
            rec['doi'] = it['doi']
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        rec.update({'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': KAART,
                    'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        if 'vs' in p:
            vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
