#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-ablatie (werker 2, run r5): 40 open niveau-A-items
# (de 22 uit 2022, daarna de 18 met de hoogste score uit 2021), na aftrek van pipeline/gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json; voor deze
# items stond geen volledige tekst in data/archief/volledig. Eerste auteur uit het veld 'auteurs'
# van de screening; de maand in de sorteersleutel volgt de PubMed-invoerperiode.
# Tekstwijzigingen (5, alle in results, beide talen):
#  1. regels Vietti Violi en Ortiz (microwave tegen RFA) samengevoegd tot één themaregel, met Yu 2021;
#  2. nieuwe themaregel "Combinatie met TACE" (Zaitoun 2021, Li 2021); door 1 blijft het aantal regels 17;
#  3. regel resectie tegen RFA (Dai) aangevuld met Charalel 2022 (Medicare, ongunstig voor ablatie);
#  4. regel recidief aangevuld met Yang 2021 (meta-analyse, betere OS na resectie);
#  5. ligginglijn: subcapsulair HCC, microwave (Zheng 2022) en IRE (Wang 2025) tegen RFA in één zin.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Percutaneous microwave ablation versus radiofrequency ablation of hepatocellular carcinoma: a meta-analysis of randomized controlled trials',
         tijdschrift='Abdominal Radiology', jaar=2021, doi='10.1007/s00261-021-03080-1', sk=202104, auteur='Yu et al.',
         score={'d': 'meta_rct', 'n': 844, 'cmp': 1, 't': 'C'},
         vs=['mwa', 'rfa'], vsreden='meta-analyse van gerandomiseerde trials microwave tegen RFA',
         nl='<b>Opzet:</b> meta-analyse van vijf gerandomiseerde trials naar percutane microwave-ablatie tegen RFA bij zeer vroeg en vroeg HCC (BCLC 0 en A): 413 patiënten na RFA en 431 na microwave. <b>Resultaten:</b> geen significant verschil in volledige ablatie (96,7% na RFA tegen 96,9% na microwave; p=0,882), 3-jaarsoverleving (77,5% tegen 78,4%; p=0,905), 3-jaars recidiefvrije overleving (76,8% tegen 77,1%; p=0,935) of complicaties; de gemiddelde ablatietijd was korter na microwave (14,1 tegen 26,9 minuten; p<0,001). <b>Betekenis:</b> toont in gerandomiseerde trials een gelijkwaardige effectiviteit en veiligheid van microwave en RFA bij vroeg HCC, met een kortere ablatietijd voor microwave. Lokale tumorprogressie staat niet apart in het abstract; de latere en grotere meta-analyse van Ortiz et al. (Cureus 2026) vond in de gerandomiseerde trials wel minder lokale tumorprogressie na microwave.',
         en='<b>Design:</b> meta-analysis of five randomised trials of percutaneous microwave ablation versus RFA in very early and early HCC (BCLC 0 and A): 413 patients after RFA and 431 after microwave. <b>Results:</b> no significant difference in complete ablation (96.7% after RFA versus 96.9% after microwave; p=0.882), 3-year overall survival (77.5% versus 78.4%; p=0.905), 3-year recurrence-free survival (76.8% versus 77.1%; p=0.935) or complications; mean ablation time was shorter with microwave (14.1 versus 26.9 minutes; p<0.001). <b>Meaning:</b> shows in randomised trials equivalent efficacy and safety of microwave and RFA in early HCC, with a shorter ablation time for microwave. Local tumour progression is not reported separately in the abstract; the later and larger meta-analysis by Ortiz et al. (Cureus 2026) did find less local tumour progression after microwave in the randomised trials.',
         pop={'geen': True, 'bewijs': ['All studies focused on very early and early-stage HCC only (Barcelona Clinic Liver Cancer Stage 0 and A).'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Combined therapy with conventional trans-arterial chemoembolization (cTACE) and microwave ablation (MWA) for hepatocellular carcinoma >3-<5 cm',
         tijdschrift='International Journal of Hyperthermia', jaar=2021, doi='10.1080/02656736.2021.1887941', sk=202102, auteur='Zaitoun et al.',
         score={'d': 'rct', 'n': 278, 'cmp': 1, 't': 'B'},
         vs=['ablatie+tace', 'ablatie'], vsreden='gerandomiseerd: cTACE plus microwave tegen microwave alleen (en tegen TACE alleen)',
         nl='<b>Opzet:</b> gerandomiseerde trial (NCT04721470) bij 278 patiënten met een HCC groter dan 3 en kleiner dan 5 cm: TACE alleen (90), microwave alleen (95) of cTACE plus microwave (93); 265 patiënten in de eindanalyse, respons volgens mRECIST. <b>Resultaten:</b> complete respons 86,5% na de combinatie tegen 54,8% na TACE en 56,5% na microwave (p=0,0002); recidief na 12 maanden 22,47% tegen 60,7% en 51,1% (p=0,0001); 3-jaarsoverleving 69,6% tegen 54,7% en 54,3% (p=0,02). <b>Betekenis:</b> toont bij een HCC van 3 tot 5 cm een betere respons en overleving als cTACE met microwave-ablatie wordt gecombineerd. Respons is een surrogaateindpunt, het abstract noemt het aantal centra niet, en het recidief na microwave alleen (51,1% na 12 maanden) is hoog; de winst geldt voor deze groottegroep, niet voor HCC tot 3 cm.',
         en='<b>Design:</b> randomised trial (NCT04721470) in 278 patients with HCC larger than 3 and smaller than 5 cm: TACE alone (90), microwave alone (95) or cTACE plus microwave (93); 265 patients in the final analysis, response by mRECIST. <b>Results:</b> complete response 86.5% after the combination versus 54.8% after TACE and 56.5% after microwave (p=0.0002); recurrence at 12 months 22.47% versus 60.7% and 51.1% (p=0.0001); 3-year overall survival 69.6% versus 54.7% and 54.3% (p=0.02). <b>Meaning:</b> shows better response and survival for HCC of 3 to 5 cm when cTACE is combined with microwave ablation. Response is a surrogate end point, the abstract does not state the number of centres, and recurrence after microwave alone (51.1% at 12 months) is high; the gain applies to this size group, not to HCC up to 3 cm.',
         pop={'gmin': 3.0, 'gmax': 5.0, 'bewijs': ['This randomized controlled trial (NCT04721470) screened 278 patients with HCC >3-<5 cm.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Hyperthermia ablation combined with transarterial chemoembolization versus monotherapy for hepatocellular carcinoma: A systematic review and meta-analysis',
         tijdschrift='Cancer Medicine', jaar=2021, doi='10.1002/cam4.4350', sk=202110, auteur='Li et al.',
         score={'d': 'meta', 'n': 5036, 'cmp': 1, 't': 'C'},
         vs=['ablatie+tace', 'ablatie'], vsreden='meta-analyse thermale ablatie plus TACE tegen ablatie alleen (en tegen TACE alleen)',
         nl='<b>Opzet:</b> systematische review en meta-analyse van 36 studies (5036 patiënten) naar thermale ablatie gecombineerd met TACE tegen ablatie of TACE alleen bij HCC. <b>Resultaten:</b> tegen ablatie alleen een betere 5-jaarsoverleving na de combinatie (OR 1,90; 95% BI 1,46 tot 2,46), zonder meer toxiciteit; tegen TACE alleen eveneens een betere 5-jaarsoverleving (OR 3,54; 95% BI 1,96 tot 6,37). Bij HCC van 3 cm of kleiner was er geen significant verschil in overleving tussen de combinatie en ablatie alleen. <b>Betekenis:</b> wijst erop dat toegevoegde TACE vooral winst geeft bij tumoren boven 3 cm en niet bij kleine HCC. Het abstract noemt niet hoeveel studies gerandomiseerd waren en geeft geen heterogeniteit; gepoolde odds ratio\'s van overlevingspercentages zijn minder precies dan hazard ratio\'s.',
         en='<b>Design:</b> systematic review and meta-analysis of 36 studies (5036 patients) of thermal ablation combined with TACE versus ablation or TACE alone in HCC. <b>Results:</b> against ablation alone, better 5-year overall survival after the combination (OR 1.90; 95% CI 1.46 to 2.46), without more toxicity; against TACE alone, also better 5-year overall survival (OR 3.54; 95% CI 1.96 to 6.37). For HCC of 3 cm or smaller there was no significant difference in survival between the combination and ablation alone. <b>Meaning:</b> suggests that adding TACE mainly benefits tumours above 3 cm and not small HCC. The abstract does not state how many studies were randomised and reports no heterogeneity; pooled odds ratios of survival rates are less precise than hazard ratios.',
         pop={'geen': True, 'bewijs': ['Subgroup analysis results of small (≤3 cm) HCC revealed that there were no significant differences between the HATACE group and HA monotherapy group in regard to the OS rates'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Liver resection versus radiofrequency ablation for recurrent hepatocellular carcinoma: a systematic review and meta-analysis',
         tijdschrift='International Journal of Hyperthermia', jaar=2021, doi='10.1080/02656736.2021.1933218', sk=202106, auteur='Yang et al.',
         score={'d': 'meta', 'n': 1991, 'cmp': 1, 't': 'B'},
         vs=['rfa', 'chirurgie'], vsreden='meta-analyse resectie tegen RFA bij recidief HCC',
         nl='<b>Opzet:</b> systematische review en meta-analyse van 18 studies (1991 patiënten) naar resectie tegen RFA bij recidief van HCC. <b>Resultaten:</b> betere totale overleving na resectie (HR 0,81; 95% BI 0,68 tot 0,95), met hogere 2-, 3- en 4-jaarsoverleving; over de hele follow-up geen verschil in ziektevrije overleving (HR 0,90; 95% BI 0,76 tot 1,07), wel een hogere ziektevrije overleving na 2 tot 5 jaar na resectie. Na resectie meer majeure complicaties en een langere opname (beide p<0,001). Bij een recidief kleiner dan 3 cm of hoogstens drie haarden was de werkzaamheid gelijk. <b>Betekenis:</b> suggereert dat resectie bij een groter recidief een betere overleving geeft en dat RFA bij een klein recidief (kleiner dan 3 cm, hoogstens drie haarden) een even werkzaam en veiliger alternatief is. Het abstract noemt het aandeel gerandomiseerde of gematchte studies niet; de latere meta-analyse van gerandomiseerde en gematchte studies (Yeow et al., World J Surg 2022) vond geen significant verschil in totale overleving.',
         en='<b>Design:</b> systematic review and meta-analysis of 18 studies (1991 patients) of resection versus RFA for recurrent HCC. <b>Results:</b> better overall survival after resection (HR 0.81; 95% CI 0.68 to 0.95), with higher 2-, 3- and 4-year survival; over the whole follow-up no difference in disease-free survival (HR 0.90; 95% CI 0.76 to 1.07), but higher 2- to 5-year disease-free survival after resection. Resection caused more major complications and a longer hospital stay (both p<0.001). For recurrences smaller than 3 cm or with at most three nodules efficacy was similar. <b>Meaning:</b> suggests that resection gives better survival for larger recurrences and that RFA is an equally effective and safer alternative for small recurrences (smaller than 3 cm, at most three nodules). The abstract does not state the proportion of randomised or matched studies; the later meta-analysis of randomised and matched studies (Yeow et al., World J Surg 2022) found no significant difference in overall survival.',
         pop={'geen': True, 'bewijs': ['Eighteen studies with 1991 patients with recurrent HCC were included.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Microwave ablation versus radiofrequency ablation for subcapsular hepatocellular carcinoma: a propensity score-matched study',
         tijdschrift='European Radiology', jaar=2022, doi='10.1007/s00330-022-08537-5', sk=202201, auteur='Zheng et al.',
         score={'d': 'retro', 'n': 195, 'cmp': 1, 't': 'B'},
         vs=['mwa', 'rfa'], vsreden='microwave tegen RFA bij subcapsulair HCC, propensity-matching',
         nl='<b>Opzet:</b> retrospectieve studie met propensity score matching bij 195 patiënten met een subcapsulair HCC binnen de Milaan-criteria: microwave tegen RFA. <b>Resultaten:</b> cumulatieve lokale tumorprogressie na 1, 3 en 5 jaar 6,7%, 9,6% en 11,4% na microwave tegen 13,4%, 24,6% en 29,1% na RFA (p=0,006); recidief buiten Milaan na 5 jaar 37,4% tegen 53,9% (p=0,03); 5-jaarsoverleving 73,4% tegen 61,4% (p=0,36); majeure complicaties 17,4% tegen 11,6% (p=0,33). <b>Betekenis:</b> wijst erop dat microwave bij een subcapsulair HCC een betere lokale controle geeft dan RFA, zonder significant verschil in overleving of majeure complicaties. Niet-gerandomiseerd; het aantal centra en de grootte van de gematchte groepen staan niet in het abstract, en de majeure complicaties lagen in beide groepen hoger dan de 3,0% in de meta-analyse van prospectieve studies (Doppelt et al., Radiology 2026).',
         en='<b>Design:</b> retrospective study with propensity score matching in 195 patients with a subcapsular HCC within the Milan criteria: microwave versus RFA. <b>Results:</b> cumulative local tumour progression at 1, 3 and 5 years 6.7%, 9.6% and 11.4% after microwave versus 13.4%, 24.6% and 29.1% after RFA (p=0.006); recurrence beyond Milan at 5 years 37.4% versus 53.9% (p=0.03); 5-year overall survival 73.4% versus 61.4% (p=0.36); major complications 17.4% versus 11.6% (p=0.33). <b>Meaning:</b> suggests that microwave gives better local control than RFA for a subcapsular HCC, without a significant difference in survival or major complications. Non-randomised; the number of centres and the size of the matched groups are not reported in the abstract, and major complications in both groups were higher than the 3.0% in the meta-analysis of prospective studies (Doppelt et al., Radiology 2026).',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['In total, 195 patients with subcapsular HCC who met the Milan criteria and underwent MWA or RFA were included.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Long-Term Survival After Surgery Versus Ablation for Early Liver Cancer in a Large, Nationally Representative Cohort',
         tijdschrift='Journal of the American College of Radiology', jaar=2022, doi='10.1016/j.jacr.2022.07.010', sk=202210, auteur='Charalel et al.',
         score={'d': 'retro', 'n': 1215, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='ablatie tegen resectie in SEER-Medicare, propensity-matching',
         nl='<b>Opzet:</b> retrospectieve cohortstudie in de Amerikaanse SEER-Medicare-gegevens (2009 tot 2016): 1215 patiënten met HCC van 5 cm of kleiner na ablatie, resectie of transplantatie; ablatie tegen resectie na propensity score matching op demografie, sociale determinanten, comorbiditeit en ernst van de leverziekte. <b>Resultaten:</b> mediane follow-up 2,71 jaar. Ongecorrigeerde kankerspecifieke 5-jaarsoverleving 56,3% na ablatie tegen 81,7% na resectie. Na matching, ten opzichte van resectie, een hogere sterfte na ablatie (HR 2,04; 95% BI 1,51 tot 2,77), een hogere kankerspecifieke sterfte (HR 2,44; 95% BI 1,56 tot 3,80) en meer recidief (HR 2,12; 95% BI 1,61 tot 2,78). <b>Betekenis:</b> wijst in een oudere Amerikaanse populatie op een kortere overleving na ablatie dan na resectie bij HCC tot 5 cm, anders dan de gerandomiseerde SURF-trial bij HCC tot 3 cm. Matching op declaratie- en registergegevens laat restconfounding toe, omdat ablatie vaker bij minder fitte patiënten wordt gekozen; dezelfde gegevensbron toont lagere kosten na ablatie (Charalel et al., AJR 2024).',
         en='<b>Design:</b> retrospective cohort study in US SEER-Medicare data (2009 to 2016): 1215 patients with HCC of 5 cm or smaller after ablation, resection or transplantation; ablation versus resection after propensity score matching on demographics, social determinants of health, comorbidities and liver disease severity. <b>Results:</b> median follow-up 2.71 years. Unadjusted 5-year cancer-specific survival 56.3% after ablation versus 81.7% after resection. After matching, relative to resection, higher mortality after ablation (HR 2.04; 95% CI 1.51 to 2.77), higher cancer-specific mortality (HR 2.44; 95% CI 1.56 to 3.80) and more recurrence (HR 2.12; 95% CI 1.61 to 2.78). <b>Meaning:</b> suggests shorter survival after ablation than after resection for HCC up to 5 cm in an older US population, unlike the randomised SURF trial in HCC up to 3 cm. Matching on claims and registry data leaves room for residual confounding, as ablation is more often chosen for less fit patients; the same data source shows lower costs after ablation (Charalel et al., AJR 2024).',
         pop={'gmax': 5.0, 'bewijs': ['Using Surveillance, Epidemiology, and End Results Program-Medicare, HCCs less than 5 cm that were treated with AB, SR, or TR in 2009 to 2016 (n = 1,215) were identified'], 'door': DOOR}),
]

# --- Tekstwijzigingen in results ---
MWA_OUD = {
    'nl': ['Microwave-ablatie non-inferieur aan RFA in lokale controle (Vietti Violi et al., Lancet Gastroenterol Hepatol 2018).',
           'Microwave tegen RFA: in een meta-analyse van 38 studies (8347 patienten, waarvan 7 gerandomiseerde trials) minder lokale tumorprogressie na microwave (RR <b>0,67</b>; 95% BI 0,54 tot 0,83; in de gerandomiseerde trials RR 0,55), zonder verschil in overleving of complicaties (Ortiz et al., Cureus 2026).'],
    'en': ['Microwave ablation non-inferior to RFA in local control (Vietti Violi et al., Lancet Gastroenterol Hepatol 2018).',
           'Microwave versus RFA: in a meta-analysis of 38 studies (8347 patients, 7 of them randomised trials) less local tumour progression after microwave (RR <b>0.67</b>; 95% CI 0.54 to 0.83; in the randomised trials RR 0.55), without a difference in survival or complications (Ortiz et al., Cureus 2026).'],
}
MWA_NIEUW = {
    'nl': 'Microwave tegen RFA: microwave-ablatie non-inferieur aan RFA in lokale controle (Vietti Violi et al., Lancet Gastroenterol Hepatol 2018). In een meta-analyse van 38 studies (8347 patienten, waarvan 7 gerandomiseerde trials) minder lokale tumorprogressie na microwave (RR <b>0,67</b>; 95% BI 0,54 tot 0,83; in de gerandomiseerde trials RR 0,55), zonder verschil in overleving of complicaties (Ortiz et al., Cureus 2026); een eerdere meta-analyse van vijf gerandomiseerde trials (844 patiënten) vond geen verschil in volledige ablatie, 3-jaarsoverleving of recidiefvrije overleving (Yu et al., Abdom Radiol 2021).',
    'en': 'Microwave versus RFA: microwave ablation non-inferior to RFA in local control (Vietti Violi et al., Lancet Gastroenterol Hepatol 2018). In a meta-analysis of 38 studies (8347 patients, 7 of them randomised trials) less local tumour progression after microwave (RR <b>0.67</b>; 95% CI 0.54 to 0.83; in the randomised trials RR 0.55), without a difference in survival or complications (Ortiz et al., Cureus 2026); an earlier meta-analysis of five randomised trials (844 patients) found no difference in complete ablation, 3-year overall survival or recurrence-free survival (Yu et al., Abdom Radiol 2021).',
}
COMBI = {
    'nl': '<b>Combinatie met TACE</b> boven 3 cm: in een gerandomiseerde trial bij HCC groter dan 3 en kleiner dan 5 cm (278 patiënten) gaf cTACE plus microwave een hogere 3-jaarsoverleving dan microwave of TACE alleen (<b>69,6% tegen 54,3% en 54,7%</b>; p=0,02) (Zaitoun et al., Int J Hyperthermia 2021). In een meta-analyse van 36 studies (5036 patiënten) gaf toegevoegde TACE een betere 5-jaarsoverleving dan ablatie alleen (OR 1,90; 95% BI 1,46 tot 2,46), maar geen verschil bij HCC van 3 cm of kleiner (Li et al., Cancer Med 2021).',
    'en': '<b>Combination with TACE</b> above 3 cm: in a randomised trial in HCC larger than 3 and smaller than 5 cm (278 patients) cTACE plus microwave gave higher 3-year overall survival than microwave or TACE alone (<b>69.6% versus 54.3% and 54.7%</b>; p=0.02) (Zaitoun et al., Int J Hyperthermia 2021). In a meta-analysis of 36 studies (5036 patients) adding TACE gave better 5-year overall survival than ablation alone (OR 1.90; 95% CI 1.46 to 2.46), but no difference for HCC of 3 cm or smaller (Li et al., Cancer Med 2021).',
}
COMBI_VOOR = {'nl': 'Bij een klein laat recidief van HCC (gerandomiseerde trial', 'en': 'For a small late recurrence of HCC (randomised trial'}

TEKST = {
    'nl': [
        ('(Dai et al., Syst Rev 2026).',
         '(Dai et al., Syst Rev 2026). In Amerikaanse Medicare-gegevens (HCC tot 5 cm, 1215 patiënten na ablatie, resectie of transplantatie, propensity-matching) was de sterfte na ablatie hoger dan na resectie (HR <b>2,04</b>; 95% BI 1,51 tot 2,77), waarbij restconfounding mogelijk is (Charalel et al., J Am Coll Radiol 2022).'),
        ('(Yeow et al., World J Surg 2022).',
         '(Yeow et al., World J Surg 2022). Een bredere meta-analyse (18 studies, 1991 patiënten) gaf wel een betere totale overleving na resectie (HR 0,81; 95% BI 0,68 tot 0,95), met meer majeure complicaties en een langere opname, en een gelijke werkzaamheid bij een recidief kleiner dan 3 cm of hoogstens drie haarden (Yang et al., Int J Hyperthermia 2021).'),
        ('Bij een subcapsulair HCC binnen Milaan gaf IRE minder lokale tumorprogressie na twee jaar dan RFA (8,8% tegen 21,1%; p=0,008) bij gelijke overleving, na een mediane follow-up van 22 maanden (Wang et al., Acad Radiol 2025).',
         'Bij een subcapsulair HCC binnen Milaan gaven zowel microwave (na vijf jaar 11,4% tegen 29,1%; p=0,006; 195 patiënten, propensity-matching; Zheng et al., Eur Radiol 2022) als IRE (na twee jaar 8,8% tegen 21,1%; p=0,008; mediane follow-up 22 maanden; Wang et al., Acad Radiol 2025) minder lokale tumorprogressie dan RFA, bij gelijke overleving.'),
    ],
    'en': [
        ('(Dai et al., Syst Rev 2026).',
         '(Dai et al., Syst Rev 2026). In US Medicare data (HCC up to 5 cm, 1215 patients after ablation, resection or transplantation, propensity matching) mortality was higher after ablation than after resection (HR <b>2.04</b>; 95% CI 1.51 to 2.77), with possible residual confounding (Charalel et al., J Am Coll Radiol 2022).'),
        ('(Yeow et al., World J Surg 2022).',
         '(Yeow et al., World J Surg 2022). A broader meta-analysis (18 studies, 1991 patients) did show better overall survival after resection (HR 0.81; 95% CI 0.68 to 0.95), with more major complications and a longer hospital stay, and similar efficacy for recurrences smaller than 3 cm or with at most three nodules (Yang et al., Int J Hyperthermia 2021).'),
        ('For a subcapsular HCC within Milan, IRE gave less 2-year local tumour progression than RFA (8.8% versus 21.1%; p=0.008) with similar survival, after a median follow-up of 22 months (Wang et al., Acad Radiol 2025).',
         'For a subcapsular HCC within Milan, both microwave (at five years 11.4% versus 29.1%; p=0.006; 195 patients, propensity matching; Zheng et al., Eur Radiol 2022) and IRE (at two years 8.8% versus 21.1%; p=0.008; median follow-up 22 months; Wang et al., Acad Radiol 2025) gave less local tumour progression than RFA, with similar survival.'),
    ],
}

BESLUITEN = {
 # 2022
 '10.1007/s00330-022-08537-5': ('opgenomen', 'microwave tegen RFA bij subcapsulair HCC binnen Milaan (195, PSM): 5-jaars LTP 11,4% tegen 29,1% (p=0,006), OS en majeure complicaties gelijk; ligginglijn in results aangevuld; latest'),
 '10.1111/hepr.13772': ('gezien_archief', 'eencentrum anatomische tegen gewone thermale ablatie bij HCC ≤5 cm (101 paren): lokaal recidief na 3 jaar 0% tegen 10,1%; retrospectieve techniekstudie, raakt de kaarttekst niet'),
 '10.1097/meg.0000000000002393': ('gezien_archief', 'eencentrum resectie tegen RFA bij vroeg recidief (168): OS en PFS gelijk na PSM; de meta-analyse van Yeow (World J Surg 2022) en de RCT van Zhang (Radiology 2025) op de pagina zijn sterker; zelfde groep als Zheng (Eur Radiol 2022), andere populatie'),
 '10.1016/j.ejrad.2022.110498': ('gezien_archief', 'anatomische resectie tegen RFA met marge ≥1 cm bij solitair HCC ≤3 cm (6 centra, 67 paren): OS gelijk, RFS beter na resectie; abstract zonder overlevingsgetallen; SURF (RCT) en Yang (Int J Surg 2025) op de pagina laten dit sterker zien'),
 '10.1016/j.ejim.2022.07.002': ('afgewezen', 'geen ablatievraag: voedingstoestand bij HCC (56 pt, 20% ablatie)'),
 '10.1080/02656736.2022.2112307': ('afgewezen', 'verkeerde populatie: HCC groter dan 5 cm, HAIC met of zonder sequentiële ablatie (228, IPTW); hoort eerder bij haic-hcc'),
 '10.1007/s00270-022-03309-6': ('afgewezen', 'geen getallen: trialprotocol #HOPE4LIVER (histotripsie) zonder resultaten'),
 '10.1007/s00464-022-09826-2': ('gezien_archief', 'resectie tegen RFA bij 80-plussers (65 tegen 37): OS gelijk (p=0,380), DFS beter na resectie, complicaties 64% tegen 14%; klein; de ouderenstudies van Kim (Dig Dis Sci 2024) en Delvecchio (Surg Endosc 2024) op de pagina'),
 '10.2147/jhc.s386264': ('afgewezen', 'verkeerde populatie: solitair HCC ≥5 cm, TACE-MWA tegen resectie (86 na PSM); abstract met afgebroken resultaten'),
 '10.21037/tcr-21-1045': ('gezien_archief', 'eencentrum laparoscopische resectie tegen RFA bij HCC ≤3 cm (PSM): 5-jaars OS 91,8% tegen 79,2% (p=0,060), DFS en lokale RFS beter na resectie; de RCT van Song (Br J Surg 2024) en Masuda (Liver Cancer 2025) op de pagina zijn sterker'),
 '10.1186/s12957-022-02643-w': ('afgewezen', 'zwak bewijs: cTACE-MWA tegen cTACE bij HCC van 3 tot 5 cm, 21 paren; de RCT van Zaitoun (Int J Hyperthermia 2021) is in deze ronde opgenomen'),
 '10.2147/jhc.s370486': ('afgewezen', 'zwak bewijs: TACE plus PEI tegen TACE plus RFA (241, eencentrum retrospectief), geen kerngetallen per arm'),
 '10.1016/j.jacr.2022.07.010': ('opgenomen', 'SEER-Medicare, HCC ≤5 cm (1215), PSM: sterfte na ablatie hoger dan na resectie (HR 2,04; 95% BI 1,51 tot 2,77); belangrijke ongunstige Westerse vergelijking, zelfde bron als de kostenstudie (AJR 2024); regel resectie tegen RFA aangevuld; latest'),
 '10.1038/s41598-022-18341-2': ('afgewezen', 'geen ablatievraag: metformine en TACE-respons'),
 '10.3390/medicina58081016': ('afgewezen', 'zwak bewijs: MWA met of zonder TACE binnen Milaan (66 pt), zonder vergelijkende getallen'),
 '10.3390/jcm11020302': ('gezien_archief', 'eencentrum Korea MWA (50) tegen RFA (100): betere 1- en 2-jaars DFS na MWA, abstract zonder getallen; de meta-analyses van Ortiz (Cureus 2026) en Yu (Abdom Radiol 2021) op de pagina'),
 '10.1080/02656736.2021.2021303': ('afgewezen', 'verkeerde populatie: HCC met portale tumortrombus, TACE plus palliatieve ablatie; hoort bij hcc-tace'),
 '10.1159/000522374': ('gezien_archief', 'RFA plus PEI bij perivasculair HCC (62 tegen 62 tumoren, PSM): 5-jaars LTP 20,4% tegen 40,2% (p=0,032); eencentrum, 2001 tot 2015; de ligginglijn op de pagina noemt het perivasculaire risico al (Kim, JVIR 2025)'),
 '10.1016/j.clinre.2022.101878': ('gezien_archief', 'RFA na downstaging met TACE naar BCLC B1 (50 tegen 110): OS en RFS gelijk; Yan (JVIR 2022) over MWA na downstaging staat al op de pagina'),
 '10.1007/s00330-021-08515-3': ('uitgesteld', 'Nederlandse studie (Groningen, prospectief geregistreerd) over primaire en herhaalde thermale ablatie: 76 van 100 patiënten met recidief kregen herhaalde ablatie, 76,7% kreeg nooit een onbehandelbaar recidief; kandidaat voor een punt herhaalbaarheid in sterk; niet opgenomen omdat het maximum van 6 opnames bereikt was'),
 '10.3389/fimmu.2022.1019772': ('afgewezen', 'zwak bewijs: adjuvante PD-1-remmer na TACE plus ablatie, eenarmig fase 2 met PSM-controle, interim-analyse'),
 '10.21037/tcr-21-1551': ('afgewezen', 'geen ablatievraag: SEER-trends in chirurgie bij HCC'),
 # 2021
 '10.1007/s00261-021-03080-1': ('opgenomen', 'meta-analyse 5 RCT (844): MWA en RFA gelijk in volledige ablatie, OS en RFS, kortere ablatietijd MWA; tegenwicht bij Ortiz (Cureus 2026); MWA-regels in results samengevoegd; latest'),
 '10.1111/jgh.15440': ('gezien_archief', 'meta-analyse 8 RCT (1177): OS en DFS niet significant verschillend, minder complicaties na RFA; zelfde getallen als Wang (ANZ J Surg 2021), mogelijk dubbele publicatie; Charbonneau (HPB 2024, 11 trials) en Patel (JAMA Netw Open 2024) op de pagina zijn recenter en completer'),
 '10.1111/ans.16560': ('gezien_archief', 'meta-analyse 8 RCT (1177), vrijwel dezelfde getallen als Jia (J Gastroenterol Hepatol 2021), mogelijk dubbele publicatie; Charbonneau (HPB 2024) en Patel (JAMA Netw Open 2024) op de pagina zijn recenter'),
 '10.1159/000521665': ('gezien_archief', 'dubbel: de SURF-trial (Liver Cancer 2022) staat al in core (karger.com-link) en is bijgewerkt door Kawaguchi (J Clin Oncol 2025)'),
 '10.21037/hbsn.2020.03.15': ('gezien_archief', 'meta-analyse 5 retrospectieve studies SBRT tegen RFA (4814): 2-jaars OS lager na SBRT (OR 0,63), FFLP hoger (OR 1,66); STEREO (RCT) en Bae (Clin Mol Hepatol 2026) op de pagina zijn sterker'),
 '10.1080/14737140.2021.1891887': ('gezien_archief', 'meta-analyse 9 studies SBRT tegen RFA (6545): RFS beter na SBRT (HR 0,50), OS gelijk (HR 1,03); Bae (Clin Mol Hepatol 2026) en STEREO op de pagina laten hetzelfde beeld sterker zien'),
 '10.1186/s12957-021-02188-4': ('gezien_archief', 'meta-analyse 21 studies TACE plus RFA (3413): OS beter dan RFA alleen (HR 0,63), vooral boven 3 cm; Li (Cancer Med 2021, 36 studies, opgenomen) en Kim (Clin Mol Hepatol 2023, NMA van RCT) dekken dit'),
 '10.1080/02656736.2021.1933218': ('opgenomen', 'meta-analyse 18 studies resectie tegen RFA bij recidief (1991): OS beter na resectie (HR 0,81), gelijk bij recidief <3 cm of ≤3 haarden, meer complicaties na resectie; ongunstig tegenwicht bij Yeow (2022); recidiefregel aangevuld; latest'),
 '10.1007/s00330-020-07610-1': ('gezien_archief', 'Bayesiaanse netwerkmeta 19 studies (3043): geen verschil tussen RFA, MWA en cryo in OS en lokaal recidief; Ortiz (Cureus 2026) en Wade (HTA 2023) op de pagina zijn recenter'),
 '10.2217/fon-2021-0263': ('gezien_archief', 'meta-analyse 11 studies RFA tegen SBRT (8429): OS beter na RFA (HR 0,79; p<0,001), lokale controle beter na SBRT; grotendeels databasestudies met selectie; Bae (2026) en STEREO op de pagina zijn sterker'),
 '10.1080/02656736.2021.1887941': ('opgenomen', 'RCT 278 pt, HCC >3 tot <5 cm: cTACE plus MWA tegen MWA of TACE alleen, 3-jaars OS 69,6% tegen 54,3% en 54,7% (p=0,02); nieuwe themaregel combinatie met TACE; latest'),
 '10.1002/cam4.4350': ('opgenomen', 'meta-analyse 36 studies (5036): ablatie plus TACE betere 5-jaars OS dan ablatie alleen (OR 1,90), geen verschil bij HCC ≤3 cm; themaregel combinatie met TACE; latest'),
 '10.3389/fsurg.2021.788771': ('gezien_archief', 'meta-analyse 10 retrospectieve studies chirurgische tegen percutane RFA: minder lokaal recidief bij chirurgische benadering (OR 1,84), OS gelijk; nichevraag, raakt de kaarttekst niet'),
 '10.1097/sla.0000000000004350': ('gezien_archief', 'meta-analyse 7 RCT en 18 gematchte studies: OS gelijk, 5-jaars RFS beter na resectie in de RCT (HR 0,75); Charbonneau (HPB 2024, 11 RCT) en Patel (JAMA Netw Open 2024) op de pagina tonen hetzelfde met recentere trials'),
 '10.1016/j.hpb.2021.01.009': ('afgewezen', 'geen ablatievraag: NAFLD tegen niet-NAFLD bij curatieve therapie'),
 '10.1007/s00261-021-03122-8': ('afgewezen', 'geen ablatievraag: diagnostische accuratesse LI-RADS TR na locoregionale therapie'),
 '10.2478/raon-2021-0030': ('gezien_archief', 'meta-analyse 4 RCT en 11 observationele studies (2169, leverkanker): minder LTP na MWA in de HCC-RCT (OR 0,40); Ortiz (Cureus 2026, 38 studies) op de pagina is groter en recenter'),
 '10.1097/md.0000000000024585': ('gezien_archief', 'meta-analyse 19 studies (15071): OS en RFS beter na resectie (HR 1,61 en 1,55), hoge heterogeniteit (I² 60 tot 73%); Dai (Syst Rev 2026) en Yang (Int J Surg 2025) op de pagina zijn recenter'),
}

SCREENING_JAREN = (2021, 2022)


def main():
    titels, pmids = {}, {}
    for j in SCREENING_JAREN:
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            k = (it.get('doi') or '').lower()
            if k in BESLUITEN:
                titels.setdefault(k, it['titel'].rstrip('.'))
                pmids.setdefault(k, it.get('pmid'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    for p in PUBS:
        if titels[p['doi'].lower()] != p['titel']:
            sys.exit(f"TITEL WIJKT AF: {p['doi']}")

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

    for taal in ('nl', 'en'):
        res = c[taal]['results']
        # 1. microwave-regels samenvoegen
        if MWA_NIEUW[taal] not in res:
            i0 = [i for i, x in enumerate(res) if x == MWA_OUD[taal][0]]
            i1 = [i for i, x in enumerate(res) if x == MWA_OUD[taal][1]]
            if len(i0) != 1 or len(i1) != 1:
                sys.exit(f'MWA-REGELS NIET GEVONDEN ({taal})')
            res[i1[0]] = MWA_NIEUW[taal]
            del res[i0[0]]
            wijz.append(f'results/{taal}: microwave-regels samengevoegd')
        # 2. themaregel combinatie met TACE
        if COMBI[taal] not in res:
            idx = [i for i, x in enumerate(res) if x.startswith(COMBI_VOOR[taal])]
            if len(idx) != 1:
                sys.exit(f'PLAATS COMBINATIEREGEL NIET GEVONDEN ({taal})')
            res.insert(idx[0], COMBI[taal])
            wijz.append(f'results/{taal}: combinatie met TACE')
        # 3 tot 5. zinnen aanvullen
        for oud, nieuw in TEKST[taal]:
            if any(nieuw in x for x in res):
                continue
            idx = [i for i, x in enumerate(res) if oud in x]
            if len(idx) != 1:
                sys.exit(f'TEKST NIET EENDUIDIG GEVONDEN (results/{taal}): {oud[:50]} -> {len(idx)}')
            res[idx[0]] = res[idx[0]].replace(oud, nieuw)
            wijz.append(f'results/{taal}: {oud[:40]}')

    if len(c['nl']['results']) != len(c['en']['results']):
        sys.exit('RESULTS NL/EN ONGELIJK')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'pmid': pmids[doi.lower()], 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
