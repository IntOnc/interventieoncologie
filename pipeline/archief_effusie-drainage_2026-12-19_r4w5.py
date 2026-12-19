#!/usr/bin/env python3
# Archiefronde 2026-12-19, run 4, werker 5: kaart effusie-drainage (24 open niveau-A-items, alle beoordeeld)
# en daarna thyroid-ablatie (16 open niveau-A-items uit 2022 en 2021, nieuwste eerst). Samen 40 items.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json en data/archief/gemist.json
# (geen volledige tekst beschikbaar in data/archief/volledig/ voor deze items).
import json, re, sys, glob

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    # effusie-drainage
    dict(kaart='effusie-drainage', lijst='core',
         titel='Indwelling Pleural Catheter versus Pleurodesis for Malignant Pleural Effusions. A Systematic Review and Meta-Analysis',
         tijdschrift='Annals of the American Thoracic Society', jaar=2019, url='https://doi.org/10.1513/AnnalsATS.201807-495OC',
         sk=201901, auteur=None, score={'d': 'meta_rct', 'n': 545, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 5 gerandomiseerde trials (545 patiënten) die een getunnelde pleurakatheter vergeleken met chemische pleurodese als eerste behandeling van symptomatisch maligne pleuravocht, uitgevoerd voor de ATS-richtlijn. <b>Resultaten:</b> in geen van de studies een verschil in overleving of kortademigheid; totale opnameduur korter en herhaalde pleurale ingrepen minder vaak met de katheter (RR 0,32; 95% BI 0,18 tot 0,55), cellulitis vaker met de katheter (RR 5,83; 95% BI 1,56 tot 21,8); geen verschil in andere bijwerkingen. <b>Betekenis:</b> de bewijsbasis onder de ATS-aanbeveling om katheter en pleurodese als gelijkwaardige eerste keuze te bespreken; het risico op bias was hoog door het ontbreken van blindering en uitval door overlijden.',
         en='<b>Design:</b> systematic review and meta-analysis of 5 randomised trials (545 patients) comparing an indwelling pleural catheter with chemical pleurodesis as first-line treatment of symptomatic malignant pleural effusion, performed for the ATS guideline. <b>Results:</b> no difference in survival or breathlessness in any of the studies; total hospital stay shorter and repeat pleural interventions less common with the catheter (RR 0.32; 95% CI 0.18 to 0.55), cellulitis more common with the catheter (RR 5.83; 95% CI 1.56 to 21.8); no difference in other adverse events. <b>Meaning:</b> the evidence base for the ATS recommendation to discuss catheter and pleurodesis as equivalent first-line options; the risk of bias was high because of lack of blinding and attrition due to death.',
         pop={'geen': True, 'door': DOOR}),
    dict(kaart='effusie-drainage', lijst='core',
         titel='Randomized Trial of Pleural Fluid Drainage Frequency in Patients with Malignant Pleural Effusions. The ASAP Trial',
         tijdschrift='American Journal of Respiratory and Critical Care Medicine', jaar=2017, url='https://doi.org/10.1164/rccm.201607-1404OC',
         sk=201701, auteur=None, score={'d': 'rct', 'n': 149, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde trial bij patiënten met maligne pleuravocht en een getunnelde pleurakatheter: dagelijkse drainage (73 patiënten) tegen de standaard van drainage om de dag (76 patiënten); primair eindpunt autopleurodese, gedefinieerd als complete of partiële respons op klachten en beeldvorming. <b>Resultaten:</b> autopleurodese bij 47% tegen 24% (p=0,003); mediane tijd tot autopleurodese 54 dagen (95% BI 34 tot 83) tegen 90 dagen (95% BI 70 tot niet te schatten). Geen significant verschil in bijwerkingen, kwaliteit van leven of tevredenheid. <b>Betekenis:</b> samen met AMPLE-2 de basis voor dagelijks draineren als verwijderen van de katheter het doel is; de definitie van autopleurodese omvatte ook een partiële respons.',
         en='<b>Design:</b> randomised trial in patients with malignant pleural effusion and an indwelling pleural catheter: daily drainage (73 patients) versus the standard of every other day drainage (76 patients); primary endpoint autopleurodesis, defined as complete or partial response on symptoms and imaging. <b>Results:</b> autopleurodesis in 47% versus 24% (p=0.003); median time to autopleurodesis 54 days (95% CI 34 to 83) versus 90 days (95% CI 70 to not estimable). No significant difference in adverse events, quality of life or satisfaction. <b>Meaning:</b> together with AMPLE-2 the basis for daily drainage when catheter removal is the goal; the definition of autopleurodesis included a partial response.',
         pop={'geen': True, 'door': DOOR}),
    dict(kaart='effusie-drainage', lijst='latest',
         titel='Quality of life improves after palliative placement of percutaneous tunneled drainage catheter for refractory ascites in prospective study of patients with end-stage cancer',
         tijdschrift='Palliative and Supportive Care', jaar=2019, url='https://doi.org/10.1017/S1478951519000051',
         sk=201901, auteur='Robson et al.', score={'d': 'prosp', 'n': 50, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve studie bij 50 patiënten met kanker in het eindstadium en refractaire ascites die een getunnelde peritoneale katheter (Tenckhoff) kregen; kwaliteit van leven gemeten met EORTC- en McGill-vragenlijsten voor plaatsing, na 2 tot 7 dagen en na 2 tot 4 weken. <b>Resultaten:</b> technisch succes 98%; mediane overleving na plaatsing 38 dagen (95% BI 32 tot 57). Globale kwaliteit van leven verbeterd na 1 week (p=0,03), met blijvende verbetering na 3 weken van kortademigheid (p&lt;0,01), slapeloosheid (p&lt;0,01) en eetlust (p=0,03); McGill-score verbeterd na 1 en 3 weken (p=0,03 en p=0,04). 38 kathetergerelateerde complicaties bij 24 van 45 patiënten (53%); creatinine steeg sneller na plaatsing (p&lt;0,01). <b>Betekenis:</b> patiëntgerapporteerde winst bij een zeer korte levensverwachting, maar ruim de helft van de patiënten kreeg een kathetercomplicatie; de ernst daarvan staat niet in het abstract en de vragenlijsten werden niet door iedereen ingevuld (mediaan 88%).',
         en='<b>Design:</b> prospective study of 50 patients with end-stage cancer and refractory ascites who received a tunnelled peritoneal catheter (Tenckhoff); quality of life measured with EORTC and McGill questionnaires before placement, at 2 to 7 days and at 2 to 4 weeks. <b>Results:</b> technical success 98%; median survival after placement 38 days (95% CI 32 to 57). Global quality of life improved at 1 week (p=0.03), with sustained improvement at 3 weeks in breathlessness (p&lt;0.01), insomnia (p&lt;0.01) and appetite (p=0.03); McGill score improved at 1 and 3 weeks (p=0.03 and p=0.04). 38 catheter-related complications in 24 of 45 patients (53%); creatinine rose faster after placement (p&lt;0.01). <b>Meaning:</b> patient-reported benefit with a very short life expectancy, but more than half of the patients had a catheter complication; their severity is not given in the abstract and not every patient completed the questionnaires (median 88%).',
         pop={'geen': True, 'door': DOOR}),
    # thyroid-ablatie
    dict(kaart='thyroid-ablatie', lijst='latest',
         titel='Microwave Ablation versus Surgical Resection for Solitary T1N0M0 Papillary Thyroid Carcinoma',
         tijdschrift='Radiology', jaar=2022, url='https://pubs.rsna.org/doi/10.1148/radiol.212313',
         sk=202201, auteur='Wei et al.', score={'d': 'retro', 'n': 1029, 'mc': 0, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> retrospectieve studie in één centrum (2015 tot 2021) bij 1029 patiënten met solitair T1N0M0 papillair carcinoom: microwave-ablatie (404) tegen chirurgische resectie (625), gecorrigeerd met propensity-score-matching en inverse probability weighting; mediane follow-up 25 maanden. <b>Resultaten:</b> geen aanwijzing voor verschil in ziekteprogressie bij T1N0M0 (4,0% tegen 4,0%; p=0,97), T1a (3,4% tegen 3,8%; p=0,89) of T1b (6,8% tegen 5,0%; p=0,72). Minder bloedverlies (2 tegen 10 ml) en een kortere ingreep (23 tegen 72 minuten; beide p&lt;0,001). Majeure complicaties 5,4% tegen 6,3% (p=0,75); permanente heesheid alleen na resectie (1,7%; p=0,03). <b>Betekenis:</b> een vroege gecorrigeerde vergelijking met resectie die T1b apart analyseert; majeure complicaties waren na ablatie niet zeldzamer, de follow-up is kort en het is een enkel centrum.',
         en='<b>Design:</b> retrospective single-centre study (2015 to 2021) of 1029 patients with solitary T1N0M0 papillary carcinoma: microwave ablation (404) versus surgical resection (625), adjusted with propensity score matching and inverse probability of treatment weighting; median follow-up 25 months. <b>Results:</b> no evidence of a difference in disease progression in T1N0M0 (4.0% versus 4.0%; p=0.97), T1a (3.4% versus 3.8%; p=0.89) or T1b (6.8% versus 5.0%; p=0.72). Less blood loss (2 versus 10 ml) and a shorter procedure (23 versus 72 minutes; both p&lt;0.001). Major complications 5.4% versus 6.3% (p=0.75); permanent hoarseness only after resection (1.7%; p=0.03). <b>Meaning:</b> an early adjusted comparison with resection that analyses T1b separately; major complications were not less frequent after ablation, follow-up is short and it is a single centre.',
         pop={'nmax': 1, 'bewijs': ['compare the technical effectiveness, disease progression, and complications of MWA and SR for solitary T1N0M0 PTC'], 'door': DOOR}),
]

AFKORTINGEN = {
    'Annals of the American Thoracic Society': 'Ann Am Thorac Soc',
    'American Journal of Respiratory and Critical Care Medicine': 'Am J Respir Crit Care Med',
    'Palliative and Supportive Care': 'Palliat Support Care',
}

# ---------------------------------------------------------------- correctie bewijskracht bestaand item (AMPLE: n stond op 13)
SCORE_CORR = [
    ('effusie-drainage', 'core', 'jamanetwork.com/journals/jama/fullarticle/2664042',
     {'d': 'rct', 'n': 13, 't': 'A'}, {'d': 'rct', 'n': 146, 'mc': 1, 'cmp': 1, 't': 'A'}),
]

# ---------------------------------------------------------------- tekstwijzigingen: zin toevoegen aan een bestaande regel
# (kaart, veld, anker_nl, anker_en, toevoeging_nl, toevoeging_en)
TOEVOEGINGEN = [
    ('effusie-drainage', 'results', 'De keerzijde: in TIME2', 'The trade-off: in TIME2',
     " In de meta-analyse voor de ATS-richtlijn (5 RCT's, 545 patiënten) waren herhaalde pleurale ingrepen minder vaak nodig met de katheter (RR <b>0,32</b>; 95% BI 0,18 tot 0,55) en was cellulitis vaker (RR 5,83; 95% BI 1,56 tot 21,8), zonder verschil in overleving of kortademigheid (Ann Am Thorac Soc 2019).",
     " In the meta-analysis for the ATS guideline (5 RCTs, 545 patients) repeat pleural interventions were less often needed with the catheter (RR <b>0.32</b>; 95% CI 0.18 to 0.55) and cellulitis was more frequent (RR 5.83; 95% CI 1.56 to 21.8), with no difference in survival or breathlessness (Ann Am Thorac Soc 2019)."),
    ('effusie-drainage', 'results', 'Talk via de katheter maakt verwijdering', 'Talc through the catheter makes removal',
     ' Dagelijks draineren doet dat ook: autopleurodese bij <b>47% tegen 24%</b> met drainage om de dag (p=0,003; ASAP, RCT, 149 patiënten, Am J Respir Crit Care Med 2017).',
     ' Daily drainage does so too: autopleurodesis in <b>47% versus 24%</b> with every other day drainage (p=0.003; ASAP, RCT, 149 patients, Am J Respir Crit Care Med 2017).'),
    ('effusie-drainage', 'results', 'Maligne ascites, technisch succes', 'Malignant ascites, technical success',
     ' In een prospectief cohort met Tenckhoff-katheter (50 patiënten) was dat 98% (Palliat Support Care 2019).',
     ' In a prospective cohort with a Tenckhoff catheter (50 patients) it was 98% (Palliat Support Care 2019).'),
    ('effusie-drainage', 'results', 'Maligne ascites, complicaties', 'Malignant ascites, complications',
     ' In dat prospectieve cohort traden 38 kathetergerelateerde complicaties op bij <b>24 van 45</b> patiënten (53%); de ernst staat niet in het abstract (Robson et al., Palliat Support Care 2019).',
     ' In that prospective cohort 38 catheter-related complications occurred in <b>24 of 45</b> patients (53%); their severity is not given in the abstract (Robson et al., Palliat Support Care 2019).'),
]

# zin vervangen binnen een bestaande regel: (kaart, veld, (oud_nl, nieuw_nl), (oud_en, nieuw_en))
VERVANGINGEN = [
    ('thyroid-ablatie', 'lim',
     ('en vergelijkbaar (p=0,08) in het prospectieve microwave-cohort, wel significant',
      'en vergelijkbaar (p=0,08) in het prospectieve microwave-cohort, majeure complicaties 5,4% tegen 6,3% (p=0,75) tegenover resectie bij solitair T1N0M0 (Radiology 2022), wel significant'),
     ('and similar (p=0.08) in the prospective microwave cohort, but significant',
      'and similar (p=0.08) in the prospective microwave cohort, major complications 5.4% versus 6.3% (p=0.75) against resection in solitary T1N0M0 (Radiology 2022), but significant')),
]

# ---------------------------------------------------------------- gezien.json (sleutel: doi, of 'pmid:NUMMER') -> (kaart, besluit, reden)
E = 'effusie-drainage'
T = 'thyroid-ablatie'
BESLUITEN = {
 # effusie-drainage (24)
 '10.7759/cureus.33479': (E, 'afgewezen', 'geen oncologie: overwegend intra-abdominale abcessen en collecties (48 patiënten, enkel centrum), maligne ascites slechts een van de indicaties; geen getunnelde katheter, geen vergelijking'),
 '10.1055/a-1540-7975': (E, 'afgewezen', 'geen oncologie en buiten IR: EUS-geleide galwegdrainage bij benigne cholestase (103 patiënten uit register), endoscopisch'),
 '10.2147/ijgm.s339596': (E, 'afgewezen', 'buiten IR: thoracoscopische argonplasmacoagulatie van pleurametastasen bij maligne pleuravocht, retrospectief enkel centrum (PSM); vergelijkingsarm is drainage met een thoraxdrain, geen getunnelde katheter'),
 '10.1007/s10147-021-01926-8': ('cca-biliair', 'uitgesteld', 'hoort bij cca-biliair, niet effusie-drainage: PSM preoperatieve PTBD tegen endoscopische drainage bij distaal cholangiocarcinoom, 5-jaarsoverleving 35,9% tegen 56,0% (p=0,044); n niet in abstract; samen met Komaya 2015 en 2016 en de seeding-meta-analyse (2019) een ongunstig signaal voor PTBD; beoordelen in een run voor cca-biliair'),
 '10.1080/02656736.2021.1991011': ('hcc-ablatie', 'afgewezen', 'hoort bij hcc-ablatie, niet effusie-drainage: zwak bewijs, retrospectief 40 gematchte paren anti-PD-1 plus RFA tegen RFA bij recidief HCC; pleuravocht alleen als bijwerking'),
 '10.1055/s-0040-1715885': (E, 'gezien_archief', 'narratieve review (Semin Intervent Radiol 2020) over maligne pleuravocht en ascites; besproken trials (TIME2, AMPLE) en de ATS-richtlijn staan op de pagina, geen eigen data'),
 '10.1513/annalsats.201807-495oc': (E, 'opgenomen', 'meta-analyse van 5 RCT\'s (545 patiënten) voor de ATS-richtlijn: herhaalde ingrepen RR 0,32, cellulitis RR 5,83, geen verschil in overleving of kortademigheid; aanvulling op de meta-analyse van 4 RCT\'s (World J Surg Oncol 2020); core en resultaatregel'),
 '10.1186/s12957-019-1656-y': ('cca-biliair', 'uitgesteld', 'hoort bij cca-biliair, niet effusie-drainage: meta-analyse 10 studies (1379 EBD, 1085 PTBD) seeding-metastasen bij resectabele maligne galwegobstructie, 10,5% tegen 22,0% (OR 0,35); belangrijk ongunstig signaal voor PTBD dat op cca-biliair nog ontbreekt; kandidaat voor opname in een run voor cca-biliair'),
 '10.1017/s1478951519000051': (E, 'opgenomen', 'prospectief (50 patiënten) getunnelde peritoneale katheter bij refractaire maligne ascites: kwaliteit van leven verbeterd (p=0,03), technisch succes 98%, mediane overleving 38 dagen, kathetercomplicaties bij 24 van 45 (53%); belangrijk ongunstig complicatiecijfer; latest en twee resultaatregels'),
 '10.1186/s40644-017-0129-1': ('cca-biliair', 'gezien_archief', 'hoort bij cca-biliair, niet effusie-drainage: meta-analyse 3 RCT\'s en 11 retrospectieve studies PTBD tegen EBD (cholangitis OR 0,48, bloeding OR 1,81); achterhaald door de meta-analyse van zes RCT\'s (Bian et al., Front Oncol 2023) en Moll et al. (Clinics 2023) op cca-biliair'),
 '10.1001/jama.2017.17426': (E, 'gezien_archief', 'AMPLE staat al in core (jamanetwork.com/journals/jama/fullarticle/2664042); bewijskracht van dat item gecorrigeerd (n 13 naar 146, multicentrisch, vergelijkend)'),
 '10.1164/rccm.201607-1404oc': (E, 'opgenomen', 'RCT ASAP (149 patiënten): dagelijkse tegen om-de-dag-drainage via getunnelde katheter, autopleurodese 47% tegen 24% (p=0,003); naast AMPLE-2 de tweede RCT over drainagefrequentie; core en resultaatregel'),
 '10.1590/s1806-37562016000000240': (E, 'afgewezen', 'buiten kaart: positie van de punt van een thoraxdrain bij pleurodese aan het bed, geen getunnelde katheter; retrospectieve analyse genest in een cohort (85 patiënten), geen verschil'),
 '10.1016/j.surg.2016.08.008': ('cca-biliair', 'uitgesteld', 'hoort bij cca-biliair, niet effusie-drainage: PSM (71 paren) PTBD tegen EBD voor resectie van perihilair cholangiocarcinoom, slechtere overleving (p=0,018) en meer seeding (p=0,005) na PTBD; zelfde groep (Nagoya) als Komaya 2015 bij distaal CCA, andere populatie; beoordelen in een run voor cca-biliair'),
 '10.1007/s00535-015-1140-6': ('cca-biliair', 'uitgesteld', 'hoort bij cca-biliair, niet effusie-drainage: PSM (82 paren, 30 ziekenhuizen) PTBD tegen EBD voor pancreatoduodenectomie bij distaal cholangiocarcinoom, 5-jaarsoverleving 34,7% tegen 52,5% (p=0,017), seeding 30,7% tegen 10,7% (p=0,006); beoordelen in een run voor cca-biliair'),
 '10.1001/jama.2012.5535': (E, 'gezien_archief', 'TIME2 staat al in core (jamanetwork.com/journals/jama/fullarticle/1167518)'),
 '10.1007/s11547-011-0741-2': ('long-ablatie', 'afgewezen', 'hoort bij long-ablatie, niet effusie-drainage: zwak bewijs, eigen serie RFA (29) en MWA (16) met literatuuroverzicht van complicaties, 2003 tot 2009'),
 '10.1111/j.1478-3231.2008.01910.x': ('hcc-ablatie', 'afgewezen', 'hoort bij hcc-ablatie, niet effusie-drainage: zwak bewijs, pilot met bipolair RFA-aspiratieapparaat bij laparotomie (16 patiënten, 4 weken follow-up)'),
 '10.1097/01.mcp.0000129756.87090.55': (E, 'afgewezen', 'zwak bewijs: narratieve review over pleurodesepraktijk (2004), geen getallen; automatische opzet rct onjuist'),
 '10.1245/aso.2004.04.008': ('long-ablatie', 'afgewezen', 'hoort bij long-ablatie, niet effusie-drainage: zwak bewijs, 23 patiënten RFA van colorectale longmetastasen met 1 jaar follow-up (2004); grotere prospectieve studies op long-ablatie'),
 '10.1097/00128594-200307000-00015': (E, 'afgewezen', 'zwak bewijs: opiniestuk (pro/contra) over pleurodese in dagbehandeling (2003), geen eigen data; automatische opzet rct onjuist'),
 '10.1148/radiol.2231010862': ('hcc-ablatie', 'afgewezen', 'buiten kaart: CT-geleide transthoracale ethanolinjectie bij HCC (51 patiënten, 1994 tot 2001), verouderde techniek; pleuravocht alleen als complicatie'),
 '10.1148/radiology.210.3.r99fe40655': ('hcc-ablatie', 'uitgesteld', 'hoort bij hcc-ablatie, niet effusie-drainage: Livraghi et al. 1999, niet-gerandomiseerde vergelijking RFA tegen ethanolinjectie bij HCC tot 3 cm (86 patiënten), complete necrose 90% tegen 80%; historische mijlpaal, latere RCT\'s nagaan; beoordelen in een run voor hcc-ablatie'),
 '10.1016/s0954-6111(98)90315-8': (E, 'afgewezen', 'zwak bewijs: RCT met 18 evalueerbare patiënten, dunne katheter tegen thoraxdrain voor tetracyclinepleurodese (1998), geen getunnelde katheter'),
 # thyroid-ablatie (16: 2022 en de vijf hoogst gerangschikte van 2021)
 '10.1148/radiol.212313': (T, 'opgenomen', 'PSM en IPTW MWA tegen resectie bij solitair T1N0M0 (404 tegen 625, enkel centrum, mediaan 25 mnd): progressie 4,0% tegen 4,0% (p=0,97), T1b 6,8% tegen 5,0% (p=0,72), majeure complicaties 5,4% tegen 6,3% (p=0,75); ongunstig voor het complicatievoordeel; latest en zin in lim. Zelfde groep (Yu MA) als Zhao et al. Radiology 2024 (multifocaal) op de pagina, andere populatie'),
 '10.1007/s00330-022-08962-6': (T, 'gezien_archief', 'prospectief multicentrisch MWA tegen chirurgie bij T1N0M0 met minimale echografische extrathyreoïdale uitbreiding (92 tegen 106): complicaties 3,3% tegen 3,8%; follow-up 12,7 maanden te kort voor oncologische uitkomst; kapselinvasie beter onderbouwd door Radiology 2023 (461, prospectief) op de pagina'),
 '10.1080/02656736.2022.2129101': (T, 'gezien_archief', 'meta-analyse 10 niet-gerandomiseerde studies RFA bij PTMC (1279): verdwijning 64% op 12 mnd, complicaties 1,8%; achterhaald door Korean J Radiol 2026 (35 studies, 9787 tumoren) op de pagina'),
 '10.3389/fendo.2022.971038': (T, 'gezien_archief', 'meta-analyse 13 niet-gerandomiseerde studies thermale ablatie met minstens 3 jaar follow-up: verdwijning 83%; vijfjaars-meta-analyses (Cho et al. 2021, Acad Radiol 2025) op de pagina laten dit beter zien'),
 '10.3389/fendo.2022.952113': (T, 'gezien_archief', 'meta-analyse 9 studies T1a en T1b: progressie 1,9%, complicaties 6,5%; achterhaald door Korean J Radiol 2026 met T1a/T1b-vergelijking op de pagina'),
 '10.5937/mgiszm2285009j': (T, 'afgewezen', 'zwak bewijs: narratieve review beeldgeleide behandeling van noduli en carcinoom, geen getallen'),
 '10.1111/cen.14857': (T, 'afgewezen', 'geen getallen: systematische review (27 artikelen) over indicaties zonder gepoolde uitkomstcijfers in het abstract'),
 '10.3233/ch-201087': (T, 'gezien_archief', 'PSM RFA tegen open thyreoïdectomie bij PTMC (133 paren): geen recidief in beide groepen, verdwijning 29,3%, kortere opname en lagere kosten; follow-up niet gekwantificeerd; grotere en langere vergelijkingen met lobectomie (Int J Surg 2024, Thyroid 2021) op de pagina'),
 '10.1177/20420188221090005': (T, 'afgewezen', 'buiten IR: serummarker visfatine na thyreoïdectomie en radioactief-jodiumablatie, geen thermale ablatie'),
 '10.1186/s40463-022-00578-6': (T, 'afgewezen', 'buiten kaart: intraoperatieve RFA van benigne contralaterale noduli bij hemithyreoïdectomie, geen percutane ablatie van carcinoom'),
 '10.3389/fonc.2022.1068210': (T, 'afgewezen', 'geen getallen te verifiëren: abstract afgekapt en onduidelijk (resultaten van RFA en uitgestelde chirurgie na PSM niet te herleiden), centrale kliermetastasen 13,4% niet toe te wijzen aan een groep'),
 '10.3348/kjr.2020.1308': (T, 'gezien_archief', 'meta-analyse 4 studies ablatie tegen chirurgie bij PTMC (339 tegen 314): complicaties 3,3% tegen 7,8% (p=0,03), oncologisch geen verschil; achterhaald door de meta-analyse met 15 studies en 5583 patiënten (Endocrine 2026) en de umbrella review op de pagina'),
 '10.1016/j.surg.2021.03.071': (T, 'afgewezen', 'buiten IR: RCT profylactische centrale halsklierdissectie bij thyreoïdectomie; ablatie betekent hier radioactief jodium'),
 '10.3389/fendo.2021.622996': (T, 'afgewezen', 'geen oncologie: systematische review RFA bij benigne noduli'),
 '10.1016/j.amjoto.2021.103204': (T, 'afgewezen', 'zwak bewijs: review RFA bij schildkliercarcinoom zonder gepoolde getallen; automatische opzet rct onjuist'),
 '10.1007/s10103-021-03428-5': (T, 'gezien_archief', 'meta-analyse 13 studies ablatie kliermetastasen (235 patiënten, 445 klieren): verdwijning 70%, recidief 3%, geen majeure complicaties; Toraih et al. 2024 (25 studies) en Zhang et al. 2022 (centrale klieren) op de pagina'),
}

# ---------------------------------------------------------------- populatie van bestaande publicaties (pleuravocht en ascites: geen groottecriterium)
POP_BESTAAND = {u: {'geen': True, 'door': DOOR} for u in [
    'jamanetwork.com/journals/jama/fullarticle/2664042',
    'jamanetwork.com/journals/jama/fullarticle/1167518',
    'link.springer.com/article/10.1186/s12957-020-01940-6',
    'link.springer.com/article/10.1007/s00270-017-1872-1',
    'doi.org/10.1056/nejmoa1716883',
    'doi.org/10.1016/s2213-2600(18)30288-1',
    'doi.org/10.1097/lbr.0000000000001108',
    'mdpi.com/2072-6694/13/12/2926',
    'journals.sagepub.com/doi/10.1177/17562848241310183',
    'pmc.ncbi.nlm.nih.gov/articles/pmc12973668',
]}


def titels_laden():
    titels = {}
    for f in sorted(glob.glob('data/archief/screening/*.json')) + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'):
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
            if it.get('pmid'):
                titels.setdefault('pmid:' + str(it['pmid']), it['titel'].rstrip('.'))
    return titels


def main():
    titels = titels_laden()
    d = json.load(open('content.json'))
    wijz = []

    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, p['url'], p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, p['url'], p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for kaart, lijst, u, oud, nieuw in SCORE_CORR:
        for taal in ('nl', 'en'):
            for r in d['cards'][kaart][taal][lijst]:
                if norm(r[2]) == u and len(r) > 6 and r[6] == oud:
                    r[6] = nieuw
                    wijz.append(f'score {kaart}/{taal} {u}')

    for kaart, veld, anker_nl, anker_en, nl, en in TOEVOEGINGEN:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = d['cards'][kaart][taal][veld]
            idx = [i for i, x in enumerate(lst) if x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: {kaart}/{veld}/{taal}: {anker}')
            i = idx[0]
            if tekst.strip() in lst[i]:
                continue
            lst[i] = lst[i].rstrip() + tekst
            wijz.append(f'{kaart}/{veld}/{taal} aangevuld: {anker}')

    for kaart, veld, (oud_nl, nieuw_nl), (oud_en, nieuw_en) in VERVANGINGEN:
        for taal, oud, nieuw in (('nl', oud_nl, nieuw_nl), ('en', oud_en, nieuw_en)):
            lst = d['cards'][kaart][taal][veld]
            if any(nieuw in x for x in lst):
                continue
            idx = [i for i, x in enumerate(lst) if oud in x]
            if not idx:
                sys.exit(f'TEKST NIET GEVONDEN: {kaart}/{veld}/{taal}: {oud}')
            lst[idx[0]] = lst[idx[0]].replace(oud, nieuw, 1)
            wijz.append(f'{kaart}/{veld}/{taal} zin aangepast')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    nieuw = 0
    for sleutel, (kaart, besluit, reden) in BESLUITEN.items():
        if sleutel in al:
            continue
        rec = {'titel': titels.get(sleutel, ''), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if sleutel.startswith('pmid:'):
            rec = {'pmid': sleutel[5:], **rec}
        else:
            rec = {'doi': sleutel, **rec}
        g.append(rec)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
