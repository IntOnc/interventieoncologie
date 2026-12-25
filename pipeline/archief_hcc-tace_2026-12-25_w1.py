#!/usr/bin/env python3
# Archiefronde 2026-12-25 (werker 1), kaart hcc-tace: 40 open niveau-A-items, 2013 (21 items) en 2012 (19 items).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2013.json en 2012.json; voor geen van deze
# items is volledige tekst beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord (PubMed).
# Sorteersleutel: maand niet in de bestanden, geschat.
# Populatie: alle publicaties in core en latest van hcc-tace hebben al een handmatig nagekeken populatie (geen 'auto'
# over); alleen de nieuwe publicaties zijn toegevoegd. Criteria uit het abstract; geen groottecriterium genoemd = geen.
# Dubbele cohorten: Radiology 2013 (Choi) en 10.1148/radiology.13130150 zijn hetzelfde artikel (twee DOI-vormen).
import json, re, sys

DATUM = '2026-12-25'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='alg', doi='10.1038/bjc.2013.85', sk=201303, auteur='Meyer et al.',
         titel='A randomised phase II/III trial of 3-weekly cisplatin-based sequential transarterial chemoembolisation vs embolisation alone for hepatocellular carcinoma',
         tijdschrift='British Journal of Cancer', jaar=2013,
         score={'d': 'rct', 'n': 86, 'cmp': 1},
         vs=['tace', 'tae'], vsreden='sequentiële TACE met cisplatine tegenover bland embolisatie (TAE) met PVA-partikels',
         nl='<b>Opzet:</b> gerandomiseerde fase 2/3-trial bij patiënten met onbehandeld HCC: bland embolisatie met PVA-partikels alleen (TAE) tegenover sequentiële TACE (cisplatine 50 mg intra-arterieel 4 tot 6 uur vóór de PVA-embolisatie), driewekelijks tot driemaal toe; primair eindpunt totale overleving, doelgrootte 322 patiënten voor fase 3. De trial werd na 86 patiënten in fase 2 beëindigd. <b>Resultaten:</b> alle drie de geplande behandelingen kreeg 57,1% (TAE) en 56,8% (TACE). Graad 3 tot 4 toxiciteit 63,5% tegen 83,7% (p=0,019); respons aan het einde van de behandeling (RECIST, CR+PR) 13,2% tegen 32,6% (p=0,04); mediane totale overleving <b>17,3 tegen 16,3 maanden</b> (p=0,74) en progressievrije overleving 7,2 tegen 7,5 maanden (p=0,59). <b>Betekenis:</b> onderpowerd (86 van 322 geplande patiënten), maar geen overlevingswinst van TACE boven embolisatie alleen ondanks een hogere respons en meer toxiciteit; in lijn met de meta-analyse van RCT\'s op de pagina.',
         en='<b>Design:</b> randomised phase 2/3 trial in patients with untreated HCC: bland embolisation with PVA particles alone (TAE) versus sequential TACE (cisplatin 50 mg intra-arterially 4 to 6 hours before the PVA embolisation), 3-weekly for up to three treatments; primary endpoint overall survival, target sample size 322 patients for phase 3. The trial was terminated at phase 2 after 86 patients. <b>Results:</b> all three planned treatments were given to 57.1% (TAE) and 56.8% (TACE). Grade 3 to 4 toxicity 63.5% versus 83.7% (p=0.019); end-of-treatment response (RECIST, CR+PR) 13.2% versus 32.6% (p=0.04); median overall survival <b>17.3 versus 16.3 months</b> (p=0.74) and progression-free survival 7.2 versus 7.5 months (p=0.59). <b>Meaning:</b> underpowered (86 of 322 planned patients), but no survival gain of TACE over embolisation alone despite a higher response and more toxicity; in line with the meta-analysis of RCTs on the page.',
         vgl_nl='Fase 2/3, 86 patiënten: totale overleving 17,3 na TAE tegen 16,3 maanden na TACE (p=0,74); respons 13,2% tegen 32,6%; graad 3 tot 4 toxiciteit 63,5% tegen 83,7%.',
         vgl_en='Phase 2/3, 86 patients: overall survival 17.3 after TAE versus 16.3 months after TACE (p=0.74); response 13.2% versus 32.6%; grade 3 to 4 toxicity 63.5% versus 83.7%.',
         pop={'geen': True, 'bewijs': ['We conducted a randomised phase II/III trial in patients with untreated HCC.'], 'door': DOOR}),
    dict(lijst='latest', groep=None, doi='10.1093/jnci/djs464', sk=201212, auteur='Shi et al.',
         titel='Roles played by chemolipiodolization and embolization in chemoembolization for hepatocellular carcinoma: single-blind, randomized trial',
         tijdschrift='Journal of the National Cancer Institute', jaar=2012,
         score={'d': 'rct', 'n': 365, 'mc': 1, 'cmp': 1},
         vs=[], vsreden='twee TACE-regimes (drievoudig tegen enkelvoudig cytostaticum, met of zonder sponsembolisatie), geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> single-blind gerandomiseerde trial in drie centra bij 365 patiënten met biopsie-bevestigd, irresectabel HCC (mediane tumorgrootte 10,9 cm; 34,5% macrovasculaire invasie): driedubbele chemolipiodolisatie met sponsembolisatie (arm 1, 122 patiënten), driedubbele chemolipiodolisatie zonder embolisatie (arm 2, 121) of chemolipiodolisatie met één cytostaticum en sponsembolisatie (arm 3, 122); vergeleken op totale overleving en tijd tot progressie. <b>Resultaten:</b> mediane overleving en tijd tot progressie 10,5 en 3,6 maanden (arm 1), 10,1 en 3,1 maanden (arm 2) en 5,9 en 3,1 maanden (arm 3). Overleving significant beter in arm 1 dan in arm 3 (p<0,001), niet significant verschillend tussen arm 1 en arm 2 (p=0,20); objectieve respons 45,9%, 29,7% en 18,9%. <b>Betekenis:</b> bij zeer groot HCC bepaalde de keuze van het cytostaticum de overleving meer dan de embolisatie; de groep ligt ver buiten de gebruikelijke BCLC B-populatie en het abstract noemt geen non-inferioriteitsmarge voor het weglaten van embolisatie.',
         en='<b>Design:</b> single-blind randomised trial at three centres in 365 patients with biopsy-confirmed, unresectable HCC (median tumour size 10.9 cm; 34.5% macrovascular invasion): triple-drug chemolipiodolisation with sponge embolisation (arm 1, 122 patients), triple-drug chemolipiodolisation without embolisation (arm 2, 121) or single-drug chemolipiodolisation with sponge embolisation (arm 3, 122); compared on overall survival and time to progression. <b>Results:</b> median survival and time to progression 10.5 and 3.6 months (arm 1), 10.1 and 3.1 months (arm 2) and 5.9 and 3.1 months (arm 3). Survival significantly better in arm 1 than in arm 3 (p<0.001), not significantly different between arm 1 and arm 2 (p=0.20); objective response 45.9%, 29.7% and 18.9%. <b>Meaning:</b> in very large HCC the choice of cytotoxic agent determined survival more than the embolisation; the group lies far outside the usual BCLC B population and the abstract mentions no non-inferiority margin for omitting embolisation.',
         vgl_nl=None, vgl_en=None,
         pop={'gmed': 10.9, 'bewijs': ['The median tumor size was 10.9cm (range = 7-22cm), and 34.5% had macrovascular invasion.'], 'door': DOOR}),
    dict(lijst='latest', groep='gev', doi='10.1148/radiol.13130150', sk=201311, auteur='Choi et al.',
         titel='Sorafenib alone versus sorafenib combined with transarterial chemoembolization for advanced-stage hepatocellular carcinoma: results of propensity score analyses',
         tijdschrift='Radiology', jaar=2013,
         score={'d': 'retro', 'n': 355, 'cmp': 1},
         vs=['tace+systemisch', 'systemisch'], vsreden='sorafenib met herhaalde TACE tegenover sorafenib alleen bij BCLC C',
         nl='<b>Opzet:</b> retrospectieve studie bij 355 patiënten met HCC in BCLC C die tussen april 2007 en juli 2011 minstens 5 weken sorafenib kregen: 164 (46,2%) met herhaalde TACE (of chemolipiodolisatie) erbij, 191 (53,8%) sorafenib alleen; propensity-score-methoden voor tijd tot progressie (mRECIST) en totale overleving; mediane follow-up 5,5 maanden. Vasculaire invasie bij 64,6% en 49,2%. <b>Resultaten:</b> mediane TTP 2,5 tegen 2,1 maanden (p=0,008) en mediane overleving <b>8,9 tegen 5,9 maanden</b> (p=0,009); gecorrigeerde HR 0,74 voor TTP en 0,57 voor overleving. In het gematchte cohort (96 paren) TTP 2,7 tegen 2,1 maanden (p=0,011), maar overleving 9,1 tegen 6,7 maanden niet significant (p=0,21). <b>Betekenis:</b> retrospectief, korte follow-up en inclusie alleen na minstens 5 weken sorafenib; de winst in totale overleving verdween na matching, in lijn met de RCT\'s met sorafenib op de pagina.',
         en='<b>Design:</b> retrospective study of 355 patients with BCLC C HCC who received sorafenib for at least 5 weeks between April 2007 and July 2011: 164 (46.2%) with repeated TACE (or chemolipiodolisation) added, 191 (53.8%) sorafenib alone; propensity score methods for time to progression (mRECIST) and overall survival; median follow-up 5.5 months. Vascular invasion in 64.6% and 49.2%. <b>Results:</b> median TTP 2.5 versus 2.1 months (p=0.008) and median survival <b>8.9 versus 5.9 months</b> (p=0.009); adjusted HR 0.74 for TTP and 0.57 for survival. In the matched cohort (96 pairs) TTP 2.7 versus 2.1 months (p=0.011), but survival 9.1 versus 6.7 months not significant (p=0.21). <b>Meaning:</b> retrospective, short follow-up and inclusion only after at least 5 weeks of sorafenib; the gain in overall survival disappeared after matching, in line with the RCTs with sorafenib on the page.',
         vgl_nl='Retrospectief, BCLC C, 355 patiënten: na matching (96 paren) TTP 2,7 tegen 2,1 maanden (p=0,011); totale overleving 9,1 tegen 6,7 maanden, niet significant (p=0,21).',
         vgl_en='Retrospective, BCLC C, 355 patients: after matching (96 pairs) TTP 2.7 versus 2.1 months (p=0.011); overall survival 9.1 versus 6.7 months, not significant (p=0.21).',
         pop={'geen': True, 'bewijs': ['355 patients with advanced-stage hepatocellular carcinoma (Barcelona Clinic Liver Cancer stage C) who were undergoing sorafenib therapy for at least 5 weeks'], 'door': DOOR}),
    dict(lijst='latest', groep='b', doi='10.1634/theoncologist.2011-0313', sk=201203, auteur='Sansonno et al.',
         titel='Transarterial chemoembolization plus sorafenib: a sequential therapeutic scheme for HCV-related intermediate-stage hepatocellular carcinoma: a randomized clinical trial',
         tijdschrift='The Oncologist', jaar=2012,
         score={'d': 'rct', 'n': 80, 'cmp': 1},
         vs=['tace+systemisch', 'tace'], vsreden='TACE gevolgd door sorafenib tegenover TACE met placebo',
         nl='<b>Opzet:</b> prospectieve, dubbelblinde, placebogecontroleerde eencentrumtrial bij 80 patiënten met HCV-gerelateerd HCC in BCLC B (Child-Pugh A) die allen TACE kregen en 1:1 werden gerandomiseerd voor sorafenib 400 mg tweemaal daags of placebo; eindpunten tijd tot progressie (TTP) en bijwerkingen. <b>Resultaten:</b> 62 van de 80 patiënten (77%; 31 per arm) voltooiden de studie. Mediane TTP <b>9,2 tegen 4,9 maanden</b> (HR 2,5; 95%-BI 1,66 tot 7,56; p<0,001); metachrone multicentrische progressie kwam minder vaak voor met sorafenib (p<0,05); 9 patiënten (22%) stopten wegens bijwerkingen van sorafenib. <b>Betekenis:</b> kleine eencentrumtrial met 23% uitval en zonder overlevingsgegevens in het abstract; grotere trials (TACE-2, SPACE) vonden de winst in TTP niet.',
         en='<b>Design:</b> prospective, double-blind, placebo-controlled single-centre trial in 80 patients with HCV-related BCLC B HCC (Child-Pugh A) who all underwent TACE and were randomised 1:1 to sorafenib 400 mg twice daily or placebo; endpoints time to progression (TTP) and adverse events. <b>Results:</b> 62 of 80 patients (77%; 31 per arm) completed the study. Median TTP <b>9.2 versus 4.9 months</b> (HR 2.5; 95% CI 1.66 to 7.56; p<0.001); metachronous multicentric progression occurred less often with sorafenib (p<0.05); 9 patients (22%) withdrew because of adverse reactions to sorafenib. <b>Meaning:</b> small single-centre trial with 23% dropout and no survival data in the abstract; larger trials (TACE-2, SPACE) did not find the gain in TTP.',
         vgl_nl='80 patiënten, dubbelblind, eencentrum: tijd tot progressie 9,2 maanden met sorafenib bij TACE tegen 4,9 met placebo (p<0,001); 77% voltooide de studie.',
         vgl_en='80 patients, double-blind, single centre: time to progression 9.2 months with sorafenib plus TACE versus 4.9 with placebo (p<0.001); 77% completed the study.',
         pop={'geen': True, 'bewijs': ['80 HCV-infected patients with Barcelona Clinic Liver Cancer stage B HCC underwent the TACE procedure. All had Child-Pugh class A disease.'], 'door': DOOR}),
    dict(lijst='latest', groep='b', doi='10.1371/journal.pone.0068193', sk=201307, auteur='Zhong et al.',
         titel='Comparison of long-term survival of patients with BCLC stage B hepatocellular carcinoma after liver resection or transarterial chemoembolization',
         tijdschrift='PLOS ONE', jaar=2013,
         score={'d': 'retro', 'n': 392, 'cmp': 1},
         vs=['tace', 'chirurgie'], vsreden='TACE tegenover leverresectie bij BCLC B (propensity-scoremodel)',
         nl='<b>Opzet:</b> retrospectieve vergelijking bij HCC in BCLC B: 257 patiënten met leverresectie tegenover 135 met TACE; Kaplan-Meier, Cox-regressie en een propensity-scoremodel. <b>Resultaten:</b> sterfte in het ziekenhuis 3,1% tegen 3,7% (p=0,76); complicaties 28% na resectie tegen 18,5% na TACE (p=0,04). Totale overleving na 1, 3 en 5 jaar 84%, 59% en 37% na resectie tegen 69%, 29% en 14% na TACE (p<0,001); vergelijkbare uitkomst in het propensity-scoremodel. Onafhankelijke voorspellers van slechtere overleving: AFP vanaf 400 ng/ml, ALAT en TACE. <b>Betekenis:</b> niet gerandomiseerd, dus de selectie van fittere patiënten voor resectie kan een deel van het verschil verklaren; in dezelfde richting als de RCT van Yin et al. (J Hepatol 2014) op de pagina.',
         en='<b>Design:</b> retrospective comparison in BCLC B HCC: 257 patients with liver resection versus 135 with TACE; Kaplan-Meier, Cox regression and a propensity score model. <b>Results:</b> hospital mortality 3.1% versus 3.7% (p=0.76); complications 28% after resection versus 18.5% after TACE (p=0.04). Overall survival at 1, 3 and 5 years 84%, 59% and 37% after resection versus 69%, 29% and 14% after TACE (p<0.001); similar results in the propensity score model. Independent predictors of worse survival: AFP of 400 ng/ml or higher, ALT and TACE. <b>Meaning:</b> not randomised, so selection of fitter patients for resection may explain part of the difference; in the same direction as the RCT of Yin et al. (J Hepatol 2014) on the page.',
         vgl_nl='Retrospectief, BCLC B, 392 patiënten: 3-jaarsoverleving 59% na resectie tegen 29% na TACE (p<0,001); complicaties 28% tegen 18,5% (p=0,04).',
         vgl_en='Retrospective, BCLC B, 392 patients: 3-year survival 59% after resection versus 29% after TACE (p<0.001); complications 28% versus 18.5% (p=0.04).',
         pop={'geen': True, 'bewijs': ['A total of 257 and 135 BCLC-B HCC patients undergoing LR and TACE, respectively, were retrospectively evaluated.'], 'door': DOOR}),
    dict(lijst='latest', groep=None, doi='10.1016/j.jvir.2013.01.003', sk=201305, auteur='Ikeda et al.',
         titel='Prospective study of transcatheter arterial chemoembolization for unresectable hepatocellular carcinoma: an Asian cooperative study between Japan and Korea',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2013,
         score={'d': 'prosp', 'n': 99, 'mc': 1, 'cmp': 0},
         vs=[], vsreden='eenarmige prospectieve studie, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> prospectieve, eenarmige Japans-Koreaanse samenwerkingsstudie bij 99 patiënten met irresectabel HCC dat niet voor curatieve behandeling in aanmerking kwam of nog niet was behandeld: TACE met een emulsie van lipiodol en een antracyclinepreparaat, gevolgd door embolisatie met gelatinesponspartikels, zo nodig herhaald; primair eindpunt 2-jaarsoverleving. <b>Resultaten:</b> 2-jaarsoverleving <b>75,0%</b> (95%-BI 65,2 tot 82,8%); mediane tijd tot progressie 7,8 maanden; mediane totale overleving 3,1 jaar; complete respons bij 42 patiënten (42%), partiële bij 31 (31%), respons 73% volgens mRECIST. Graad 3 tot 4 toxiciteit: ALAT-stijging 36%, ASAT-stijging 35%, trombocytopenie 12% en buikpijn 4%. <b>Betekenis:</b> een prospectieve referentie voor conventionele TACE in Azië met vooraf vastgelegd eindpunt; eenarmig, dus zonder vergelijking, en het abstract noemt het BCLC-stadium niet.',
         en='<b>Design:</b> prospective, single-arm Japanese-Korean cooperative study in 99 patients with unresectable HCC unsuitable for curative treatment or with no prior therapy: TACE with an emulsion of lipiodol and an anthracycline agent, followed by embolisation with gelatin sponge particles, repeated as needed; primary endpoint 2-year survival. <b>Results:</b> 2-year survival <b>75.0%</b> (95% CI 65.2 to 82.8%); median time to progression 7.8 months; median overall survival 3.1 years; complete response in 42 patients (42%), partial response in 31 (31%), response 73% by mRECIST. Grade 3 to 4 toxicity: ALT increase 36%, AST increase 35%, thrombocytopenia 12% and abdominal pain 4%. <b>Meaning:</b> a prospective reference for conventional TACE in Asia with a predefined endpoint; single-arm, so without comparison, and the abstract does not mention the BCLC stage.',
         vgl_nl=None, vgl_en=None,
         pop={'geen': True, 'bewijs': ['Patients with unresectable HCC unsuitable for curative treatment or with no prior therapy for HCC were enrolled.'], 'door': DOOR}),
]

# (groep-id, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. tace|tae: Meyer et al., RCT TAE tegenover sequentiële TACE (k, o en b)
    ('alg', 'tace|tae', 'k', 'nl', "in twee RCT's en een meta-analyse", "in drie RCT's en een meta-analyse"),
    ('alg', 'tace|tae', 'k', 'en', 'in two RCTs and a meta-analysis', 'in three RCTs and a meta-analysis'),
    ('alg', 'tace|tae', 'o', 'nl', 'Brown et al., J Clin Oncol 2016);',
     'Brown et al., J Clin Oncol 2016) en tegen sequentiële TACE (17,3 na TAE tegen 16,3 maanden; p=0,74; Meyer et al., Br J Cancer 2013);'),
    ('alg', 'tace|tae', 'o', 'en', 'Brown et al., J Clin Oncol 2016);',
     'Brown et al., J Clin Oncol 2016) and against sequential TACE (17.3 after TAE versus 16.3 months; p=0.74; Meyer et al., Br J Cancer 2013);'),
    ('alg', 'tace|tae', 'b', 'nl', 'Mosconi et al., Cardiovasc Intervent Radiol 2026).',
     'Mosconi et al., Cardiovasc Intervent Radiol 2026); graad 3 tot 4 toxiciteit 83,7% na TACE tegen 63,5% na TAE (p=0,019; Meyer et al., Br J Cancer 2013).'),
    ('alg', 'tace|tae', 'b', 'en', 'Mosconi et al., Cardiovasc Intervent Radiol 2026).',
     'Mosconi et al., Cardiovasc Intervent Radiol 2026); grade 3 to 4 toxicity 83.7% after TACE versus 63.5% after TAE (p=0.019; Meyer et al., Br J Cancer 2013).'),
    # 2. tace+systemisch|tace: Sansonno et al., kleine positieve eencentrum-RCT (n)
    ('b', 'tace+systemisch|tace', 'n', 'nl', 'BMC Cancer 2015) waren negatief.',
     'BMC Cancer 2015) waren negatief. Een kleine dubbelblinde eencentrumtrial vond wel een langere tijd tot progressie met sorafenib bij TACE (9,2 tegen 4,9 maanden; 80 patiënten; Sansonno et al., Oncologist 2012).'),
    ('b', 'tace+systemisch|tace', 'n', 'en', 'BMC Cancer 2015) were negative.',
     'BMC Cancer 2015) were negative. A small double-blind single-centre trial did find a longer time to progression with sorafenib added to TACE (9.2 versus 4.9 months; 80 patients; Sansonno et al., Oncologist 2012).'),
    # 3. tace+systemisch|systemisch: Choi et al., retrospectief gematcht, totale overleving niet significant (o)
    ('gev', 'tace+systemisch|systemisch', 'o', 'nl', ' Bij immuuntherapie langer in een gewogen',
     ' Retrospectief bij BCLC C na matching (96 paren) 9,1 tegen 6,7 maanden, niet significant (p=0,21; Choi et al., Radiology 2013). Bij immuuntherapie langer in een gewogen'),
    ('gev', 'tace+systemisch|systemisch', 'o', 'en', ' With immunotherapy longer in a weighted',
     ' Retrospectively in BCLC C after matching (96 pairs) 9.1 versus 6.7 months, not significant (p=0.21; Choi et al., Radiology 2013). With immunotherapy longer in a weighted'),
    # 4. tace|chirurgie bij BCLC B: Zhong et al., retrospectief, propensity-score (o en b)
    ('b', 'tace|chirurgie', 'o', 'nl', 'Fukami et al., Ann Surg 2020).',
     'Fukami et al., Ann Surg 2020); bij BCLC B retrospectief 3-jaarsoverleving 59% tegen 29% (257 tegen 135 patiënten; p<0,001; vergelijkbaar in een propensity-scoremodel; Zhong et al., PLoS One 2013).'),
    ('b', 'tace|chirurgie', 'o', 'en', 'Fukami et al., Ann Surg 2020).',
     'Fukami et al., Ann Surg 2020); in BCLC B retrospectively 3-year survival 59% versus 29% (257 versus 135 patients; p<0.001; similar in a propensity score model; Zhong et al., PLoS One 2013).'),
    ('b', 'tace|chirurgie', 'b', 'nl', 'Labgaa et al., Liver Cancer 2020).',
     'Labgaa et al., Liver Cancer 2020); complicaties wel vaker na resectie dan na TACE (28% tegen 18,5%; p=0,04; Zhong et al., PLoS One 2013).'),
    ('b', 'tace|chirurgie', 'b', 'en', 'Labgaa et al., Liver Cancer 2020).',
     'Labgaa et al., Liver Cancer 2020); complications more frequent after resection than after TACE (28% versus 18.5%; p=0.04; Zhong et al., PLoS One 2013).'),
]

# 5. platte results, themaregel cytostaticum (Shi et al.)
RESULTS = [
    ('nl', '<b>Cytostaticum</b>', 'een watervrije cisplatinesuspensie (Yu et al., Radiology 2025).',
     'een watervrije cisplatinesuspensie (Yu et al., Radiology 2025). Bij zeer groot HCC (mediaan 10,9 cm) gaf een driedubbel regime een langere mediane overleving dan epirubicine alleen (10,5 tegen 5,9 maanden; p<0,001; 365 patiënten); zonder sponsembolisatie was de overleving niet significant korter (10,1 tegen 10,5 maanden; p=0,20; Shi et al., J Natl Cancer Inst 2012).'),
    ('en', '<b>Cytotoxic agent</b>', 'an anhydrous cisplatin suspension (Yu et al., Radiology 2025).',
     'an anhydrous cisplatin suspension (Yu et al., Radiology 2025). In very large HCC (median 10.9 cm) a triple-drug regimen gave a longer median survival than epirubicin alone (10.5 versus 5.9 months; p<0.001; 365 patients); without sponge embolisation survival was not significantly shorter (10.1 versus 10.5 months; p=0.20; Shi et al., J Natl Cancer Inst 2012).'),
]

AFKORTINGEN = {'PLOS ONE': 'PLoS One'}

# ---------------------------------------------------------------- besluiten (doi, pmid, besluit, reden)
OP, GA, AF = 'opgenomen', 'gezien_archief', 'afgewezen'
BESLUITEN = [
    ('10.1016/j.jhep.2013.04.006', '23587474', GA, 'eencentrum cohort (136, minstens twee TACE-cycli voor transplantatie): 5-jaars recidiefvrij 88% bij binnen Milaan of gedownstaged tegen 55% erbuiten, RECIST-progressie voorspelt beter dan Milaan bij verwijzing; prognostische selectiestudie bij transplantatie, geen vergelijking van TACE met een alternatief; XXL en de downstagingregels staan op de pagina'),
    ('10.3748/wjg.v19.i16.2521', '23674854', GA, 'prospectief eencentrum cohort (102) TACE bij zeer oudere patiënten: overleving na 1, 2 en 3 jaar 86%, 41% en 23% bij 75 jaar of ouder, geen verschil in sterfterisico of complicaties na correctie; kleine oudere subgroep (23 patiënten), geen vergelijking met een andere behandeling'),
    ('10.5754/hge121220', '23665467', GA, 'diagnostisch: C-arm CT ziet 97,1% van de kleine laesies (66 patiënten, 174 laesies) tegen 82,2% met DSA en 47,7% met CT; referentie lipiodol-CT na TACE, geen behandeluitkomst; cone-beam-CT staat al op de pagina (Miyayama et al., CVIR 2014)'),
    ('10.2214/ajr.12.10445', '23971463', GA, 'diagnostisch: C-arm CT tegen gadoxetaat-MRI (68 patiënten, 167 HCC): nauwkeurigheid MRI 0,890 tegen 0,681, sensitiviteit bij HCC van 1 cm of kleiner 90,9% tegen 70,5% (p=0,023); voorspelling van respons zwak (odds ratio 8,08; p=0,05); geen behandelvergelijking'),
    ('10.1111/1751-2980.12038', '23324079', GA, 'prospectieve niet-gerandomiseerde studie met propensity-matching (82 sorafenib plus TACE tegen 164 TACE alleen): TTP 6,3 tegen 4,3 maanden (HR 0,60), overleving 7,5 tegen 5,1 maanden (HR 0,61); mediane follow-up maar 21,4 weken en overleving van 5 tot 8 maanden wijst op gevorderd HCC buiten de TACE-indicatie; de RCT\'s (TACE-2, SPACE, STAH) staan op de pagina; Choi 2013 (Radiology) is voor dezelfde vraag opgenomen'),
    ('10.1038/bjc.2013.85', '23449352', OP, 'gerandomiseerde fase 2/3-trial (86, voortijdig beëindigd na fase 2) sequentiële TACE met cisplatine tegen bland embolisatie met PVA: overleving 17,3 (TAE) tegen 16,3 maanden (p=0,74), respons 13,2% tegen 32,6%, graad 3 tot 4 toxiciteit 63,5% tegen 83,7% (p=0,019); onderpowerd, maar een belangrijke negatieve RCT voor de vraag TACE tegen TAE; latest, vgl_res en tekstwijziging tace|tae'),
    ('10.1148/radiol.13130150', '23864102', OP, 'retrospectief (355, BCLC C, sorafenib plus herhaalde TACE tegen sorafenib alleen, propensity-score): overleving 8,9 tegen 5,9 maanden (p=0,009) maar na matching (96 paren) 9,1 tegen 6,7 maanden (p=0,21); korte follow-up (5,5 maanden), inclusie na minstens 5 weken sorafenib; de grootste gematchte vergelijking uit 2013 en passend bij de RCT\'s met TACE bovenop sorafenib; latest, vgl_res en tekstwijziging tace+systemisch|systemisch; mogelijk zelfde cohort als 10.1016/j.jhep.2014.01.014 en 10.1016/j.jvir.2015.12.005 (niet op de pagina)'),
    ('10.1016/j.jvir.2012.11.023', '23380737', GA, 'prospectieve vergelijking van twee DEB-groottes (100 tot 300 micrometer, 39 patiënten, tegen 300 tot 500 micrometer, 22) bij 61 patiënten, niet gerandomiseerd: postembolisatiesyndroom 8% tegen 40% (p=0,011), vermoeidheid 36% tegen 70% (p=0,025), complete respons EASL 59% tegen 36% (p=0,114); klein, één indextumor, kortetermijnrespons; techniekdetail zonder plaats in de zichtbare tekst'),
    ('10.1016/j.jvir.2013.10.007', '24291001', GA, 'degradeerbare zetmeelmicrosferen tegen conventionele TACE met Ethiodol (69 patiënten): objectieve respons 44,1% tegen 48,6%, overleving en complicaties niet verschillend; klein, randomisatie in het abstract niet vermeld, kortetermijnuitkomsten; embolisaatvariant zonder aanvullende waarde bovenop de DEB-TACE-gegevens op de pagina'),
    (None, '24360041', AF, 'zwak bewijs: Chinese eencentrumserie (36 patiënten, 39 laesies) TACE plus CT-geleide RFA bij kleine HCC op moeilijke locaties, zonder vergelijking met een alternatief; lokale progressie na 3 jaar 45,5% tegen 5,9% bij moeilijke locatie; RFA met of zonder TACE staat sterker in Peng et al. (J Clin Oncol 2013) en TORCH op de pagina'),
    ('10.1016/j.jvir.2012.12.022', '23452552', GA, 'technische studie: cone-beam-CT met handmatige en automatische feeder-detectie bij 68 HCC van 3 cm of kleiner (49 patiënten): alle tumoren zichtbaar tegen 72,1% met DSA (p<0,001), 86,8% volledig geëmboliseerd; geen klinische uitkomst; Miyayama et al. (CVIR 2014) op de pagina laat de uitkomst van deze aanpak zien; mogelijk zelfde groep als 10.1007/s00270-008-9468-4'),
    ('10.1148/radiol.13130591', '24475816', GA, 'prognostische beeldvorming: ADC-ratio een maand na TACE voorspelt progressievrije overleving (30 patiënten, nauwkeurigheid 93,3% tegen 53,3% voor mRECIST), geen verband met totale overleving; klein, geen behandelvergelijking'),
    ('10.2214/ajr.12.9798', '24059368', AF, 'geen behandeluitkomst: DCE-MRI-perfusiekwantificatie bij 31 patiënten met HCC, beeldvormingsstudie'),
    ('10.1148/radiology.13130150', None, AF, 'dubbel: zelfde artikel als 10.1148/radiol.13130150 (opgenomen)'),
    ('10.1111/ctr.12273', '24171713', AF, 'buiten kaart: gematchte vergelijking levertransplantatie tegen resectie bij Child-A HCC (201 patiënten, 57 paren), TACE alleen als overbrugging; 5-jaarsoverleving 54,3% tegen 35,7% (p=0,19); geen TACE-vergelijking'),
    ('10.1016/j.jvir.2012.10.021', '23369560', GA, 'prognostische factoren na DEB-TACE (130 patiënten): mediane overleving 14,7 maanden en PFS 5,7 maanden; CLIP 1 of lager en necrose boven 50% onafhankelijk; beschrijvend, geen vergelijking; mogelijk zelfde cohort als PMID 21464864'),
    ('10.1016/j.jval.2013.03.1630', '23947969', GA, 'SEER-Medicare (1228 patiënten, 2000 tot 2007): kosten van $74.788 bij één TACE-sessie tot $148.878 bij vier of meer en overleving van 1,86 tot 3,06 jaar; wie langer leeft krijgt meer sessies (immortal-time bias) en 26% is niet gestadieerd, dus geen causale uitspraak'),
    ('10.1016/j.jvir.2013.01.003', '23466316', OP, 'prospectieve eenarmige multicenterstudie Japan en Korea (99): 2-jaarsoverleving 75,0% (95%-BI 65,2 tot 82,8%), mediane overleving 3,1 jaar, respons 73% (mRECIST), graad 3 tot 4 ALAT-stijging 36%; prospectieve referentie voor conventionele TACE met vooraf vastgelegd eindpunt; latest; mogelijk zelfde cohort als 10.1007/s00535-013-0853-7 (niet op de pagina), dit is de hoofdpublicatie'),
    ('10.1016/j.jvir.2013.10.017', '24295569', GA, 'eenarmige prospectieve serie (64) TACE met superabsorberende microsferen met doxorubicine: respons 67,5% na de eerste sessie, mediane overleving 20,5 maanden, 9 ernstige bijwerkingen; embolisaatvariant zonder vergelijking'),
    (None, '23894903', GA, 'prospectieve observationele serie (80, Karachi) bijwerkingen na TACE: 57,5% bijwerkingen, postembolisatiesyndroom 46,3%, decompensatie bij 7,5% (drie stierven aan sepsis), samenhang met tumor boven 5 cm en lipiodoldosis; eencentrum, geen vergelijking; de veiligheid staat al sterker in Lencioni et al. (Hepatology 2016)'),
    ('10.1371/journal.pone.0068193', '23874536', OP, 'retrospectieve vergelijking BCLC B (257 resectie tegen 135 TACE, propensity-scoremodel): 3-jaarsoverleving 59% tegen 29% (p<0,001), complicaties 28% tegen 18,5% (p=0,04), sterfte in het ziekenhuis gelijk; ongunstig voor TACE en passend bij de RCT van Yin et al. (J Hepatol 2014); selectie van fittere patiënten voor resectie niet uit te sluiten; latest, vgl_res en tekstwijziging tace|chirurgie'),
    ('10.1093/jnci/djs464', '23150720', OP, 'single-blind RCT in drie centra (365, mediane tumor 10,9 cm): driedubbel regime 10,5 tegen epirubicine alleen 5,9 maanden overleving (p<0,001), weglaten van sponsembolisatie niet significant korter (10,1 maanden; p=0,20); de grootste RCT naar de bijdrage van embolisatie en cytostaticum; zeer groot HCC buiten BCLC B; latest en tekstwijziging themaregel cytostaticum'),
    ('10.1016/j.ejca.2011.12.006', '22240282', AF, 'buiten kaart: subgroepanalyse van de Sorafenib Asia-Pacific-trial (226 patiënten), systemische therapie zonder TACE-arm'),
    ('10.1007/s11655-012-1083-1', '22549390', AF, 'zwak bewijs: Chinese kruidenpreparaten (Jiedu plus cinobufacini) tegen adjuvante TACE na resectie (120, case-control, niet gerandomiseerd ondanks screeningopzet rct); de TACE-arm is de controle, geen TACE-uitkomst'),
    ('10.1007/s00330-012-2484-4', '22618520', GA, 'RCT (101) nitroglycerine bij TAE of TACE: lipiodolconcentratie in de tumor 15,05 tegen 4,40 mg/ml (p<0,001) maar geen verschil in respons (p=0,237); surrogaat via dual-energy CT, geen overleving; technische bijkomstigheid'),
    ('10.1186/1471-2407-12-16', '22244160', GA, 'pilot-RCT (30) intraveneus bevacizumab bij TACE: PFS na 16 weken 0,79 tegen 0,19 (p=0,021), overleving 49 tegen 61 maanden (p=0,21), angiografisch primair eindpunt; de latere dubbelblinde trial met bevacizumab werd gestaakt wegens ernstige bijwerkingen (Pinter et al., Radiology 2015, op de pagina)'),
    ('10.5754/hge12138', '22456329', AF, 'surrogaat: microvaatdichtheid en VEGF in resectiepreparaten (95 patiënten), geen klinische uitkomst; randomisatie in het abstract niet vermeld (screening rct onjuist)'),
    (None, '23290909', AF, 'zwak bewijs: Chinees tijdschrift, 97 patiënten, randomisatie na resectie bij HCC met tumortrombus (TACE, portale chemotherapie of beide); geen getallen en p-waarden die elkaar tegenspreken; niet te verifiëren'),
    ('10.1002/14651858.cd009498.pub2', '22972145', AF, 'buiten kaart: Cochrane-review TAE of TACE bij levermetastasen (geen HCC), één kleine RCT (42 patiënten, hoog risico op bias): geen overlevingswinst'),
    ('10.1053/j.seminoncol.2012.05.004', '22846867', GA, 'narratief overzicht (screening meta_rct onjuist) zonder eigen getallen; noemt de SPACE-trial, die op de pagina staat'),
    ('10.5754/hge09654', '22580673', GA, 'adjuvante TACE na resectie, niet gerandomiseerd (721; 145 tegen 576; 1996 tot 2001): 5-jaarsoverleving 55,9% tegen 38,8%, zonder verschil in recidiefpercentage; selectie en oud tijdperk; de RCT Ma et al. (Hepatology 2025) en de meta-analyse in HPB 2020 staan op de pagina'),
    ('10.1634/theoncologist.2011-0313', '22334456', OP, 'dubbelblinde placebogecontroleerde eencentrum-RCT (80) TACE gevolgd door sorafenib bij HCV-gerelateerd BCLC B: TTP 9,2 tegen 4,9 maanden (p<0,001), 23% uitval, geen overlevingsgegevens in het abstract; staat tegenover de negatieve TACE-2 en SPACE; latest, vgl_res en tekstwijziging tace+systemisch|tace'),
    (None, '23327960', AF, 'zwak bewijs: Chinees tijdschrift, 60 patiënten met levertumor en longmetastasen, arseentrioxide plus TACE tegen TACE: objectieve respons 26,7% tegen 0%; surrogaat, klein, geen overleving, buiten de TACE-indicatie'),
    ('10.5754/hge10240', '22251546', AF, 'zwak bewijs: niet-systematisch overzicht van een consensusbijeenkomst (screening meta onjuist), getallen niet te verifiëren; PRECISION V en PRECISION ITALIA staan op de pagina'),
    ('10.3736/jcim20121204', '23257126', AF, 'zwak bewijs en buiten IR: Chinese kruidengeneesmiddelen naast TACE, 47 RCT\'s van lage kwaliteit met sterke heterogeniteit, grotendeels niet gepoold'),
    ('10.1007/s00259-012-2145-5', '22588627', GA, '131I-metuximab plus TACE tegen TACE alleen (138, prospectief niet gerandomiseerd): mediane overleving 26,7 tegen 20,6 maanden (p=0,038); experimentele radio-immunotherapie, niet gerandomiseerd en zonder bevestiging; mogelijk zelfde cohort als 10.1089/cbr.2010.0801'),
    ('10.1007/s10620-012-2029-3', '22271410', GA, 'RCT (124; 42, 39 en 43 per arm) preoperatieve selectieve TACE of TACE met chemolipiodolisatie van de hele lever tegen directe resectie: geen verschil in recidief of overleving; klein, sluit aan bij de bestaande regel dat adjuvante of preoperatieve TACE geen langere overleving geeft (Ma et al., Hepatology 2025; HPB 2020)'),
    ('10.1016/j.ejca.2012.08.022', '22995582', GA, 'responsbeoordeling: mRECIST tegen EASL na TACE (292, prospectief), C-index 0,759 tegen 0,753, responders leven langer (33,8 tegen 17,1 en 30,1 tegen 18,7 maanden); geen behandelvergelijking'),
    ('10.3390/cancers4020549', '24213324', AF, 'narratief overzicht over sorafenib (screening rct onjuist), geen eigen gegevens'),
    ('10.4329/wjr.v4.i9.405', '23024842', AF, 'narratief overzicht van embolisatie (screening rct onjuist), geen eigen gegevens'),
]


def titels_ophalen():
    t = {}
    bronnen = [json.load(open(f'data/archief/screening/{j}.json'))['items'] for j in (2013, 2012)]
    bronnen.append(json.load(open('data/archief/gemist.json'))['items'])
    ov = json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']
    bronnen.append(ov)
    for items in bronnen:
        for it in items:
            tt = re.sub(r'^\[(.*)\]$', r'\1', it['titel'].rstrip('.'))
            if it.get('doi'):
                t.setdefault(it['doi'].lower(), tt)
            if it.get('pmid'):
                t.setdefault('pmid:' + str(it['pmid']), tt)
    return t


def main():
    titels = titels_ophalen()

    def titel(doi, pmid):
        return (doi and titels.get(doi.lower())) or (pmid and titels.get('pmid:' + str(pmid)))
    ontbreekt = [b for b in BESLUITEN if not titel(b[0], b[1])]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []
    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    bestaand_t = {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaand_t:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal][p['lijst']].append([p['titel'], venue, url, p[taal], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        if p['groep']:
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for taal in ('nl', 'en'):
            c[taal]['vgl_pop'].setdefault(norm(url), p['groep'] or 'alg')

    for gid, paar, veld, taal, oud, nieuw in VERVANG:
        groep = next(g for g in c[taal]['res_groepen'] if g['id'] == gid)
        vs = groep['vgl_sam'][paar]
        cur = vs[veld]
        if nieuw in cur:
            continue
        if cur.count(oud) != 1:
            sys.exit(f'ANKER NIET EENDUIDIG: {gid}/{paar}/{veld}/{taal}: {oud[:60]}')
        vs[veld] = cur.replace(oud, nieuw, 1)
        wijz.append(f'res_groepen/{gid}/vgl_sam/{paar}/{veld}/{taal}')

    for taal, kop, oud, nieuw in RESULTS:
        idx = [j for j, r in enumerate(c[taal]['results']) if r.startswith(kop)]
        if len(idx) != 1:
            sys.exit(f'RESULTAATREGEL NIET GEVONDEN ({taal}): {kop}')
        r = c[taal]['results'][idx[0]]
        if nieuw in r:
            continue
        if r.count(oud) != 1:
            sys.exit(f'ANKER NIET EENDUIDIG results ({taal})')
        c[taal]['results'][idx[0]] = r.replace(oud, nieuw, 1)
        wijz.append(f'results {kop} ({taal})')

    for a, b in AFKORTINGEN.items():
        d['afkortingen'].setdefault(a, b)
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for doi, pmid, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        e = {}
        if doi:
            e['doi'] = doi
        if pmid:
            e['pmid'] = pmid
        e.update({'titel': titel(doi, pmid), 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
        nieuw += 1
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')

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

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', dict(Counter(b[2] for b in BESLUITEN)), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
