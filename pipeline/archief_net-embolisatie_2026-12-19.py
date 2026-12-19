#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart net-embolisatie (werker 3). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (voor bestaande kaartpublicaties uit data/bronnen/abstracts.json). Geen volledige tekst beschikbaar.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'net-embolisatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='core', titel='Liver Embolisation for Patients with Neuroendocrine Neoplasms: Systematic Review',
         tijdschrift='Neuroendocrinology', jaar=2020, doi='10.1159/000507194', sk=202001, auteur='Kanabar et al.',
         score={'d': 'meta', 'n': 5545, 't': 'C'},
         nl='<b>Opzet:</b> systematische review van 101 studies (16 prospectief) met 5545 patiënten met neuro-endocriene neoplasieën die enige vorm van leverembolisatie kregen; mediaan 39 patiënten per studie (spreiding 5 tot 214). <b>Resultaten:</b> gepoolde partiële respons 36,6% en stabiele ziekte 38,9%; symptomatische respons bij 55,2%. Mediane progressievrije overleving 18,4 maanden (95% BI 15,5 tot 21,2) en totale overleving 40,7 maanden (95% BI 35,2 tot 46,2). De meest voorkomende bijwerkingen waren buikpijn (48,8%) en misselijkheid (48,1%). De uitkomst verschilde niet significant tussen de vormen van embolisatie. <b>Kanttekening:</b> de kwaliteit van de onderliggende studies was beperkt, overwegend retrospectief; de auteurs vragen om prospectieve studies naar de beste vorm van embolisatie.',
         en='<b>Design:</b> systematic review of 101 studies (16 prospective) with 5545 patients with neuroendocrine neoplasms who underwent any type of liver embolisation; median 39 patients per study (range 5 to 214). <b>Results:</b> pooled partial response 36.6% and stable disease 38.9%; symptomatic response in 55.2%. Median progression-free survival 18.4 months (95% CI 15.5 to 21.2) and overall survival 40.7 months (95% CI 35.2 to 46.2). The most common toxicities were abdominal pain (48.8%) and nausea (48.1%). Outcome did not differ significantly between types of embolisation. <b>Caveat:</b> the quality of the underlying studies was limited, mostly retrospective; the authors call for prospective studies on the best form of embolisation.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='core', titel='Radioembolization Versus Bland Embolization for Hepatic Metastases from Small Intestinal Neuroendocrine Tumors: Short-Term Results of a Randomized Clinical Trial',
         tijdschrift='World Journal of Surgery', jaar=2018, doi='10.1007/s00268-017-4324-9', sk=201801, auteur='Elf et al.',
         score={'d': 'rct', 'n': 11, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde pilotstudie bij 11 patiënten met levermetastasen van dunnedarm-NET die niet in aanmerking kwamen voor chirurgie of lokale ablatie: radio-embolisatie met Y-90 (6 patiënten) tegen bland hepatische arteriële embolisatie (TAE, 5 patiënten). <b>Resultaten:</b> na 3 maanden partiële respons volgens RECIST 1.1 bij alle patiënten na TAE en bij geen enkele na radio-embolisatie (p=0,0022); na 6 maanden 80% (4/5) tegen 33% (2/6), niet significant. DWI-MRI voorspelde de respons niet. <b>Kanttekening:</b> zeer klein, korte follow-up en alleen surrogaateindpunten; de auteurs zien TAE als een veilige optie en vragen om grotere studies naar de plaats van radio-embolisatie.',
         en='<b>Design:</b> randomised pilot study of 11 patients with liver metastases from small intestinal NET not amenable to surgery or local ablation: Y-90 radioembolisation (6 patients) versus bland hepatic arterial embolisation (TAE, 5 patients). <b>Results:</b> at 3 months all patients after TAE and none after radioembolisation had a partial response by RECIST 1.1 (p=0.0022); at 6 months 80% (4/5) versus 33% (2/6), not significant. DWI-MRI did not predict response. <b>Caveat:</b> very small, short follow-up and surrogate endpoints only; the authors regard TAE as a safe option and call for larger studies on the role of radioembolisation.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Chemoembolization Versus Radioembolization for Neuroendocrine Liver Metastases: A Meta-analysis Comparing Clinical Outcomes',
         tijdschrift='Annals of Surgical Oncology', jaar=2021, doi='10.1245/s10434-020-09469-4', sk=202101, auteur='Ngo et al.',
         score={'d': 'meta', 'n': 643, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> meta-analyse van 6 cohortstudies (643 patiënten) die chemo-embolisatie (TACE) vergelijken met radio-embolisatie (TARE) bij neuro-endocriene levermetastasen; er waren geen gerandomiseerde studies. <b>Resultaten:</b> betere totale overleving na TACE (OR 1,92; 95% BI 1,14 tot 3,22; p=0,014); de totale overleving per studie liep van 16,8 tot 81,9 maanden na TACE en van 14,5 tot 66,8 maanden na TARE. Geen verschil in lever-progressievrije overleving (OR 1,01; p=0,96) of tumorrespons. Majeure complicaties 6,9% na TACE tegen 8,5% na TARE (p=0,71). <b>Kanttekening:</b> uitsluitend observationele studies; de groepen waren vergelijkbaar in leeftijd, geslacht, levertumorlast, graad en ECOG, maar selectie is niet uit te sluiten. De auteurs vragen om een gerandomiseerde trial.',
         en='<b>Design:</b> meta-analysis of 6 cohort studies (643 patients) comparing chemoembolisation (TACE) with radioembolisation (TARE) for neuroendocrine liver metastases; there were no randomised studies. <b>Results:</b> better overall survival after TACE (OR 1.92; 95% CI 1.14 to 3.22; p=0.014); overall survival per study ranged from 16.8 to 81.9 months after TACE and from 14.5 to 66.8 months after TARE. No difference in hepatic progression-free survival (OR 1.01; p=0.96) or tumour response. Major complications 6.9% after TACE versus 8.5% after TARE (p=0.71). <b>Caveat:</b> observational studies only; the groups were similar in age, sex, hepatic tumour burden, grade and ECOG, but selection cannot be excluded. The authors call for a randomised trial.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Additional holmium-166 radioembolisation after lutetium-177-dotatate in patients with neuroendocrine tumour liver metastases (HEPAR PLuS): a single-centre, single-arm, open-label, phase 2 study',
         tijdschrift='The Lancet Oncology', jaar=2020, doi='10.1016/s1470-2045(20)30027-9', sk=202001, auteur='Braat et al.',
         score={'d': 'prosp', 'n': 31, 't': 'A'},
         nl='<b>Opzet:</b> eenarmige fase 2-studie in het UMC Utrecht (HEPAR PLuS) bij patiënten met graad 1 of 2 neuro-endocriene neoplasieën en drie of meer meetbare levermetastasen, die binnen 20 weken na vier cycli PRRT (177Lu-dotatate) holmium-166-radio-embolisatie kregen; 31 patiënten behandeld, 30 evalueerbaar voor het primaire eindpunt. <b>Resultaten:</b> objectieve respons in het behandelde levervolume na 3 maanden bij 13 van 30 patiënten (43%; 95% BI 26 tot 63). Graad 3 tot 4 toxiciteit binnen 6 maanden onder meer buikpijn (10%), verhoogd gamma-GT (54%) en lymfopenie (23%); een fatale radio-embolisatie-geïnduceerde leverziekte (3%). <b>Kanttekening:</b> klein en zonder controlegroep; of de aanvullende radio-embolisatie de progressievrije overleving verlengt, moet volgens de auteurs een gerandomiseerde studie uitwijzen.',
         en='<b>Design:</b> single-arm phase 2 study at UMC Utrecht (HEPAR PLuS) in patients with grade 1 or 2 neuroendocrine neoplasms and three or more measurable liver metastases, who received holmium-166 radioembolisation within 20 weeks after four cycles of PRRT (177Lu-dotatate); 31 patients treated, 30 evaluable for the primary endpoint. <b>Results:</b> objective response in the treated liver volume at 3 months in 13 of 30 patients (43%; 95% CI 26 to 63). Grade 3 to 4 toxicities within 6 months included abdominal pain (10%), increased gamma-GT (54%) and lymphocytopenia (23%); one fatal radioembolisation-induced liver disease (3%). <b>Caveat:</b> small and without a control group; according to the authors a randomised study must show whether additional radioembolisation prolongs progression-free survival.',
         pop={'geen': True, 'bewijs': ['three or more measurable liver metastases according to Response Evaluation Criteria In Solid Tumors (RECIST) version 1.1 criteria'], 'door': DOOR}),
    dict(lijst='latest', titel='Chemoembolization using streptozotocin versus embolization in metastatic NETs',
         tijdschrift='Endocrine-Related Cancer', jaar=2025, doi='10.1530/erc-25-0298', sk=202501, auteur='Védie et al.',
         score={'d': 'retro', 'n': 116, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> cohortstudie van alle patiënten met pancreas- of dunnedarm-NET en levermetastasen die tussen 2006 en 2022 volgens een gestandaardiseerd protocol chemo-embolisatie met streptozotocine (TACE-STZ, 1500 mg/m2) of bland embolisatie (TAE) kregen: 116 patiënten, 58 per groep, met correctie via een propensity score. <b>Resultaten:</b> objectieve respons (RECIST 1.1) 43% na TACE-STZ tegen 22% na TAE (p=0,045; gecorrigeerde OR 2,71; 95% BI 1,08 tot 7,17; p=0,038). Langere progressievrije overleving na TACE-STZ bij pancreas-NET (12,9 tegen 6,4 maanden, p=0,026), niet bij dunnedarm-NET (16,1 tegen 15,1 maanden, p=0,47). Lage APNG-expressie voorspelde respons op TACE-STZ (70% tegen 16%, p<0,001), verkennend. <b>Kanttekening:</b> niet gerandomiseerd en een ongelijke verdeling van de primaire tumor (TACE-STZ 43 van 58 pancreas-NET, TAE 42 van 58 dunnedarm-NET).',
         en='<b>Design:</b> cohort study of all patients with pancreatic or small intestine NET and liver metastases treated between 2006 and 2022 under a standardised protocol of chemoembolisation with streptozotocin (TACE-STZ, 1500 mg/m2) or bland embolisation (TAE): 116 patients, 58 per group, adjusted with a propensity score. <b>Results:</b> objective response (RECIST 1.1) 43% after TACE-STZ versus 22% after TAE (p=0.045; adjusted OR 2.71; 95% CI 1.08 to 7.17; p=0.038). Longer progression-free survival after TACE-STZ in pancreatic NET (12.9 versus 6.4 months, p=0.026), not in small intestine NET (16.1 versus 15.1 months, p=0.47). Low APNG expression predicted response to TACE-STZ (70% versus 16%, p<0.001), exploratory. <b>Caveat:</b> not randomised, with an unequal distribution of primary tumours (TACE-STZ 43 of 58 pancreatic NET, TAE 42 of 58 small intestine NET).',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Surgical liver debulking and bland embolization for controlling liver metastases in patients with neuroendocrine tumors: A comparative effectiveness analysis',
         tijdschrift='Surgery', jaar=2026, doi='10.1016/j.surg.2026.110594', sk=202601, auteur='Lu et al.',
         score={'d': 'retro', 'n': 78, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie uit een centrum bij 78 patiënten met NET-levermetastasen (34 dunne darm, 29 pancreas, 15 overig), met inverse probability of treatment weighting (IPTW) op primaire tumor, Ki-67, levertumorvolume en extrahepatische metastasen: chirurgische debulking alleen (24), chirurgie gevolgd door TAE (23), alleen TAE (26) of TAE gevolgd door chirurgie (5). <b>Resultaten:</b> de TAE-groep had vaker Ki-67 >20% (26,9% tegen 9,6%, p=0,03) en een grotere tumorlast (mediaan 231 tegen 150 mL, p=0,04). Na weging was de mediane progressievrije overleving 13 maanden (95% BI 12 tot 19) bij chirurgie alleen of eerst tegen 9 maanden (95% BI 5 tot 30) bij embolisatie alleen of eerst (p=0,003). Serotonine daalde na chirurgie (1170 naar 434 ng/mL, p=0,027), niet na embolisatie (p=0,31). <b>Kanttekening:</b> klein en uit een centrum; ondanks de weging blijft selectie op resectabiliteit waarschijnlijk. De auteurs adviseren chirurgie eerst bij geschikte patiënten en TAE bij recidief of niet-resectabele ziekte.',
         en='<b>Design:</b> retrospective single-centre study of 78 patients with NET liver metastases (34 small bowel, 29 pancreas, 15 other), with inverse probability of treatment weighting (IPTW) on primary site, Ki-67, liver tumour volume and extrahepatic metastases: surgical debulking only (24), surgery followed by TAE (23), TAE only (26) or TAE followed by surgery (5). <b>Results:</b> the TAE group more often had Ki-67 >20% (26.9% versus 9.6%, p=0.03) and a greater tumour burden (median 231 versus 150 mL, p=0.04). After weighting, median progression-free survival was 13 months (95% CI 12 to 19) for surgery only or first versus 9 months (95% CI 5 to 30) for embolisation only or first (p=0.003). Serotonin decreased after surgery (1170 to 434 ng/mL, p=0.027), not after embolisation (p=0.31). <b>Caveat:</b> small and single-centre; despite weighting, selection by resectability remains likely. The authors advise surgery first in suitable patients and TAE for recurrent or unresectable disease.',
         pop={'geen': True, 'door': DOOR}),
]
# HEPAR PLuS: geen groottecriterium, wel minimaal drie laesies (past niet in nmax).

AFKORTINGEN = {'Endocrine-Related Cancer': 'Endocr Relat Cancer', 'World Journal of Surgery': 'World J Surg'}

# ---------------------------------------------------------------- tekstwijzigingen
# 1. vervang de kwalitatieve regel over symptoomrespons door het getal uit Kanabar et al.
VERVANG = [
    ('results', 'nl', 'Hoge symptomatische respons bij functionele NET (carcinoïdsyndroom).',
     'Symptomatische respons bij <b>55,2%</b> en partiële respons bij 36,6% in een systematische review van 101 studies (5545 patiënten, 16 prospectief), met een mediane progressievrije overleving van 18,4 maanden en zonder significant verschil tussen de vormen van embolisatie (Kanabar et al., Neuroendocrinology 2020).'),
    ('results', 'en', 'High symptomatic response in functional NET (carcinoid syndrome).',
     'Symptomatic response in <b>55.2%</b> and partial response in 36.6% in a systematic review of 101 studies (5545 patients, 16 prospective), with a median progression-free survival of 18.4 months and no significant difference between types of embolisation (Kanabar et al., Neuroendocrinology 2020).'),
]

# 2 tot en met 6. nieuwe resultaatregels, ingevoegd na een ankerregel (anker nl, anker en, tekst nl, tekst en)
NIEUWE_REGELS = [
    ('Over 2 jaar vergelijkbare, aanhoudende symptoomcontrole', 'Comparable, durable symptom control over 2 years',
     'Chemo-embolisatie met streptozotocine (TACE-STZ) tegen TAE, cohort met propensity-correctie (116 patiënten): objectieve respons <b>43% versus 22%</b> (p=0,045); langere progressievrije overleving alleen bij pancreas-NET (12,9 versus 6,4 maanden, p=0,026), niet bij dunnedarm-NET (p=0,47) (Védie et al., Endocr Relat Cancer 2025).',
     'Chemoembolisation with streptozotocin (TACE-STZ) versus TAE, propensity-adjusted cohort (116 patients): objective response <b>43% versus 22%</b> (p=0.045); longer progression-free survival only in pancreatic NET (12.9 versus 6.4 months, p=0.026), not in small intestine NET (p=0.47) (Védie et al., Endocr Relat Cancer 2025).'),
    ('Chemo-embolisatie met streptozotocine (TACE-STZ) tegen TAE', 'Chemoembolisation with streptozotocin (TACE-STZ) versus TAE',
     'TACE tegen radio-embolisatie, meta-analyse van 6 cohortstudies (643 patiënten): betere totale overleving na TACE (OR <b>1,92</b>; 95% BI 1,14 tot 3,22; p=0,014), zonder verschil in lever-progressievrije overleving (p=0,96) of majeure complicaties (6,9% versus 8,5%, p=0,71); er zijn geen gerandomiseerde vergelijkingen (Ngo et al., Ann Surg Oncol 2021).',
     'TACE versus radioembolisation, meta-analysis of 6 cohort studies (643 patients): better overall survival after TACE (OR <b>1.92</b>; 95% CI 1.14 to 3.22; p=0.014), with no difference in hepatic progression-free survival (p=0.96) or major complications (6.9% versus 8.5%, p=0.71); there are no randomised comparisons (Ngo et al., Ann Surg Oncol 2021).'),
    ('TACE tegen radio-embolisatie, meta-analyse', 'TACE versus radioembolisation, meta-analysis',
     'Radio-embolisatie tegen TAE bij dunnedarm-NET, gerandomiseerde pilot (11 patiënten): partiële respons na 3 maanden bij geen van de 6 versus alle 5 patiënten (p=0,0022), na 6 maanden <b>33% versus 80%</b> (niet significant); te klein voor conclusies (Elf et al., World J Surg 2018).',
     'Radioembolisation versus TAE in small intestinal NET, randomised pilot (11 patients): partial response at 3 months in none of 6 versus all 5 patients (p=0.0022), at 6 months <b>33% versus 80%</b> (not significant); too small for conclusions (Elf et al., World J Surg 2018).'),
    ('Radio-embolisatie (Y-90, hars), meta-analyse van 12 studies', 'Radioembolization (Y-90, resin), meta-analysis of 12 studies',
     'Holmium-166-radio-embolisatie na PRRT bij drie of meer levermetastasen (HEPAR PLuS, eenarmige fase 2, 31 patiënten): objectieve respons in het behandelde levervolume <b>43%</b> (95% BI 26 tot 63), met een fatale radio-embolisatie-geïnduceerde leverziekte (Braat et al., Lancet Oncol 2020).',
     'Holmium-166 radioembolisation after PRRT in three or more liver metastases (HEPAR PLuS, single-arm phase 2, 31 patients): objective response in the treated liver volume <b>43%</b> (95% CI 26 to 63), with one fatal radioembolisation-induced liver disease (Braat et al., Lancet Oncol 2020).'),
    ('Symptomatische respons bij <b>55,2%</b>', 'Symptomatic response in <b>55.2%</b>',
     'TAE tegen chirurgische debulking, retrospectief met IPTW (78 patiënten, een centrum): mediane progressievrije overleving <b>9 versus 13 maanden</b> (p=0,003) in het voordeel van chirurgie eerst; de TAE-groep had vaker Ki-67 >20% en een grotere tumorlast (Lu et al., Surgery 2026).',
     'TAE versus surgical debulking, retrospective with IPTW (78 patients, single centre): median progression-free survival <b>9 versus 13 months</b> (p=0.003) in favour of surgery first; the TAE group more often had Ki-67 >20% and a greater tumour burden (Lu et al., Surgery 2026).'),
]

# ---------------------------------------------------------------- gezien.json
BESLUITEN = {
 '10.1159/000551977': ('gezien_archief', 'post-hoc beeldvormingsanalyse (220; LDT-cohort uit RETNET, 77): patroon van levermetastasen voorspelde respons of PFS niet; vergelijking tussen niet-gerandomiseerde cohorten (LDT, PRRT, CapTem); RETNET staat al op de kaart'),
 '10.1245/s10434-026-20383-z': ('afgewezen', 'buiten IR: chirurgische cytoreductie (293), embolisatie alleen als latere behandeling genoemd; screening noemde vergelijkend voor embolisatie'),
 '10.21037/tcr-2026-1896': ('afgewezen', 'zwak bewijs: retrospectieve serie van 34 patiënten met NEC (niet NET), TACE meestal met HAIC; screening noemde prospectief 60 (60 = aantal sessies); de beperkte rol bij NEC staat al bij de beperkingen'),
 '10.1016/j.surg.2026.110594': ('opgenomen', 'IPTW-vergelijking chirurgische debulking tegen TAE (78): mediane PFS 13 tegen 9 maanden (p=0,003) in het voordeel van chirurgie eerst; ongunstige uitkomst voor IR, met selectie op resectabiliteit; latest en nieuwe resultaatregel'),
 '10.1016/j.critrevonc.2025.104697': ('gezien_archief', 'systematische review TARE (11 studies, OS 809): mediane OS 33 maanden; achterhaald door de grotere meta-analyse van 43 studies (Diagnostics 2026) en Devcic et al. 2014 op de kaart'),
 '10.1016/j.jvir.2024.12.286': ('afgewezen', 'congresabstract met pilotdata over lipiodoldepositie (technisch eindpunt), geen abstracttekst of uitkomsten beschikbaar'),
 '10.3389/fendo.2025.1601185': ('gezien_archief', 'narratieve review (systematic review in titel, geen pooling) over niet-functionele GEP-NET-levermetastasen; de kaart heeft al een recenter overzichtsartikel over levergerichte behandeling'),
 '10.1530/erc-25-0298': ('opgenomen', 'propensity-gecorrigeerde vergelijking TACE-STZ tegen TAE (116): ORR 43% tegen 22%, PFS-winst alleen bij pancreas-NET; enige vergelijking met streptozotocine-TACE; latest en nieuwe resultaatregel'),
 '10.1111/jne.70034': ('uitgesteld', 'PSM HEPAR PLuS tegen PRRT alleen (24 gematcht): 2-jaars hPFS 82% tegen 50%, geen verschil in PFS (31 tegen 30 maanden) of OS; klein; vervolg op de opgenomen fase 2-studie (Lancet Oncol 2020); limiet van 6 opnames bereikt, kandidaat voor een volgende ronde'),
 '10.3390/cancers17020309': ('gezien_archief', 'retrospectieve serie TAE uit een centrum (267): respons 65,9% (RECIST) en verband tussen respons en OS, dat vooral selectie weerspiegelt; TAE-uitkomsten staan beter onderbouwd op de kaart via RETNET'),
 '10.1016/j.hpb.2024.08.011': ('gezien_archief', 'staat al op de kaart (latest, pubmed 39271375): PSM TACE tegen TAE (412)'),
 '10.3390/diagnostics13243652': ('afgewezen', 'zwak bewijs: retrospectief (70) over periprocedurele profylaxe bij TARE, gemengd NET en colorectaal, plus literatuuroverzicht zonder pooling; screening noemde meta-analyse 534'),
 'pmid:37658556': ('afgewezen', 'buiten IR: overzicht van radiofarmaca voor diagnostiek en PRRT; screening noemde RCT'),
 '10.7759/cureus.40592': ('gezien_archief', 'systematische review TACE tegen TARE (14 observationele studies) zonder pooling; dezelfde vraag beter beantwoord door de opgenomen meta-analyse van Ngo et al. 2021'),
 '10.1007/s11547-023-01685-8': ('afgewezen', 'verkeerde kaart: 4D-flow-MRI na TACE bij HCC'),
 '10.1186/s12957-023-03253-w': ('afgewezen', 'verkeerde kaart: DEB-TACE bij colorectale levermetastasen (35, retrospectief)'),
 '10.1186/s12876-022-02366-y': ('afgewezen', 'verkeerde kaart: EZ-ALBI bij intermediair HCC met TACE'),
 '10.1111/jne.13146': ('uitgesteld', 'ENETS 2022 guidance carcinoïdsyndroom en carcinoïde hartziekte; mogelijk richtlijn voor de kaart, maar het standpunt over leverembolisatie staat niet in de beschikbare tekst (alleen embolisatie als uitlokker van een carcinoïde crisis); volledige tekst nodig'),
 '10.1245/s10434-020-09469-4': ('opgenomen', 'meta-analyse 6 cohortstudies TACE tegen TARE (643): betere OS na TACE (OR 1,92; p=0,014), geen verschil in hPFS of majeure complicaties; ongunstig voor TARE; latest en nieuwe resultaatregel'),
 '10.1007/s00270-020-02642-y': ('gezien_archief', 'CIRT-register (1027, alle tumortypen): NET-subgroep mediane OS 33,1 maanden zonder verdere details; NET-specifieke registers (RESiN) staan al op de kaart'),
 '10.1007/s11912-021-01030-0': ('gezien_archief', 'narratieve review levergerichte behandeling NEN; de kaart heeft al een recenter overzichtsartikel (Curr Treat Options Oncol 2023); screening noemde RCT'),
 '10.2196/25357': ('afgewezen', 'geen oncologische uitkomst: kwaliteit van patiënteninformatie over TACE op websites'),
 '10.26574/maedica.2020.16.4.695': ('afgewezen', 'narratieve review over carcinoiden zonder IR-gegevens'),
 '10.21037/hbsn.2019.07.11': ('afgewezen', 'zwak bewijs: 8 patiënten met leverresectie na radio-embolisatie; screening noemde prospectief 494 (dat is de omvang van de database)'),
 '10.1967/s002449912210': ('afgewezen', 'algemene narratieve review Y-90-radio-embolisatie, niet NET-specifiek'),
 '10.3390/jcm9072302': ('gezien_archief', 'narratieve review IR bij NET-levermetastasen (2020); maximaal drie overzichtsartikelen, recentere staat al op de kaart'),
 '10.1159/000507194': ('opgenomen', 'grootste systematische review leverembolisatie bij NEN (101 studies, 5545): symptomatische respons 55,2%, PR 36,6%, mediane PFS 18,4 en OS 40,7 maanden, geen verschil tussen vormen; kwantificeert de kwalitatieve resultaatregel over symptoomrespons; core'),
 '10.1016/s1470-2045(20)30027-9': ('opgenomen', 'HEPAR PLuS (Lancet Oncol, UMC Utrecht): fase 2, 31 patiënten, Ho-166-radio-embolisatie na PRRT, ORR 43% in behandeld volume, een fatale REILD; Nederlandse mijlpaal voor de sequentie PRRT en radio-embolisatie; latest en nieuwe resultaatregel'),
 '10.1007/s00330-020-07380-w': ('afgewezen', 'verkeerde populatie: farmacokinetiek bij cTACE, vooral HCC (26 van 30), 3 NET-patiënten'),
 '10.1097/mpa.0000000000001625': ('afgewezen', 'buiten IR: invloed van 68Ga-DOTATOC-PET-CT op het beleid'),
 '10.1002/jso.26223': ('afgewezen', 'zwak bewijs en gemengde populatie: radiatiesegmentectomie bij 36 patiënten met diverse metastasen (28% NET)'),
 '10.5152/dir.2020.19543': ('afgewezen', 'buiten kaart: distale radialistoegang, vooral TACE bij HCC (4 NET-procedures), alleen technische eindpunten'),
 '10.3390/jcm8030403': ('uitgesteld', 'meta-analyse 11 vergelijkende studies (1108) bij GEP-NET-levermetastasen: betere 5-jaars OS na chirurgie dan na embolisatie (OR 0,18; p=0,006), met hoog risico op bias en confounding by indication; ongunstige uitkomst voor IR die op de kaart hoort, maar de limiet van 6 opnames is bereikt; kandidaat voor een volgende ronde'),
 '10.1159/000499497': ('afgewezen', 'buiten kaart: PRRT bij feochromocytoom en paraganglioom'),
 '10.1053/j.tvir.2019.02.008': ('afgewezen', 'narratieve review Y-90 bij diverse tumoren, niet NET-specifiek'),
 '10.1016/j.hpb.2018.12.014': ('wacht_op_index', 'geen abstract in de archiefbestanden; systematische review en meta-analyse radio-embolisatie bij NET-levermetastasen (HPB 2019)'),
 '10.1016/j.ejca.2019.09.021': ('uitgesteld', 'FFCD EVACEL fase II (74): everolimus na hepatische arteriële embolisatie, primair eindpunt (hPFS 24 maanden) niet gehaald (33%), ORR 54%, graad 3 tot 4 leverenzymstijging 55%; prospectieve negatieve combinatiestudie, limiet van 6 opnames bereikt; kandidaat voor een volgende ronde'),
 '10.1016/j.ejrad.2018.01.012': ('gezien_archief', 'systematische review TARE (870 patiënten, 2018): mediane overleving 28 maanden; achterhaald door de meta-analyse van 43 studies (2221, Diagnostics 2026) op de kaart'),
 '10.1007/s00268-017-4324-9': ('opgenomen', 'enige gerandomiseerde vergelijking radio-embolisatie tegen bland embolisatie (pilot, 11): PR na 3 maanden 0/6 tegen 5/5 (p=0,0022), na 6 maanden niet significant; klein, ongunstig voor radio-embolisatie op korte termijn; core en nieuwe resultaatregel'),
 '10.1186/s12957-018-1446-y': ('gezien_archief', 'narratieve review behandelopties PNET-levermetastasen zonder pooling; voegt niets toe'),
}

# bestaande kaartpublicaties: populatie nagelezen in data/bronnen/abstracts.json, geen groottecriterium in het abstract
BESTAAND_GEEN = ['doi.org/10.3747/co.27.6205', 'pubmed.ncbi.nlm.nih.gov/16134179', 'pubmed.ncbi.nlm.nih.gov/30603975',
                 'pubmed.ncbi.nlm.nih.gov/32032719', 'pubmed.ncbi.nlm.nih.gov/35232410', 'pubmed.ncbi.nlm.nih.gov/39271375']


def titels_laden():
    t = {}
    for j in range(1996, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            for k in (it.get('doi'), 'pmid:%s' % it.get('pmid')):
                if k and k.lower() in {x.lower() for x in BESLUITEN}:
                    t.setdefault(k.lower(), it['titel'])
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        for k in (it.get('doi'), 'pmid:%s' % it.get('pmid')):
            if k:
                t.setdefault(k.lower(), it['titel'])
    return t


def main():
    titels = titels_laden()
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
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for veld, taal, oud, nieuw in VERVANG:
        lst = c[taal][veld]
        if nieuw in lst:
            continue
        if oud not in lst:
            sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
        lst[lst.index(oud)] = nieuw
        wijz.append(f'{veld}/{taal} vervangen')

    for anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal]['results']
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if isinstance(x, str) and x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'results/{taal} nieuw')

    if wijz:
        d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g} | {'pmid:%s' % x['pmid'] for x in g if x.get('pmid')}
    for sleutel, (besluit, reden) in BESLUITEN.items():
        if sleutel.lower() in al:
            continue
        e = {}
        if sleutel.startswith('pmid:'):
            e['pmid'] = sleutel[5:]
        else:
            e['doi'] = sleutel
        e.update({'titel': titels.get(sleutel.lower(), ''), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u in BESTAAND_GEEN:
        pc['pubs'].setdefault(u, {'geen': True, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
