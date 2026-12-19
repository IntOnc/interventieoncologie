#!/usr/bin/env python3
# Archiefronde 2026-12-19 (run 3, werker 5), kaart crc-ablatie: 40 open niveau-A-items (2023 tot 2021).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2021.json tot 2023.json
# (geen volledige teksten beschikbaar voor deze items) en, voor LAVA-CRLM en bestaande publicaties,
# uit data/bronnen/abstracts.json.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'crc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(doi='10.1007/s00330-022-09080-z',
         titel='Thermal ablation versus hepatic resection for colorectal cancer with synchronous liver metastases: a propensity score matching study',
         tijdschrift='European Radiology', jaar=2022, sk=202201, auteur='Xu et al.',
         score={'d': 'retro', 'n': 448, 'cmp': 1, 't': 'B'},
         vs=['ablatie', 'chirurgie'], vsreden='thermale ablatie tegen resectie bij synchrone CRLM, propensity-gematcht',
         nl='<b>Opzet:</b> retrospectief cohort (januari 2007 tot december 2018) van 448 patiënten met synchrone colorectale levermetastasen zonder extrahepatische ziekte: resectie (346) tegen thermale ablatie (102), met propensity score matching 1:1. <b>Resultaten:</b> technisch succes bij alle patiënten; majeure complicaties 8,8% na ablatie versus 36,7% na resectie (p<0,001). Vóór matching waren de 5-jaars totale en ziektevrije overleving beter na resectie (p=0,004 en p=0,020), na matching was er geen verschil (p=0,770 en p=0,939). Lokale tumorprogressie kwam vaker voor na ablatie, zowel vóór (p=0,027) als na matching (p=0,029). <b>Betekenis:</b> wijst bij synchrone metastasen op gelijke overleving met veel minder majeure complicaties, maar meer lokale progressie na ablatie. Niet gerandomiseerd; tumorgrootte, ablatiemarge, aantal gematchte paren en de overlevingspercentages zelf staan niet in het abstract.',
         en='<b>Design:</b> retrospective cohort (January 2007 to December 2018) of 448 patients with synchronous colorectal liver metastases without extrahepatic disease: resection (346) versus thermal ablation (102), with 1:1 propensity score matching. <b>Results:</b> technical success in all patients; major complications 8.8% after ablation versus 36.7% after resection (p<0.001). Before matching, 5-year overall and disease-free survival were better after resection (p=0.004 and p=0.020); after matching there was no difference (p=0.770 and p=0.939). Local tumour progression was more frequent after ablation, both before (p=0.027) and after matching (p=0.029). <b>Meaning:</b> suggests equal survival with far fewer major complications for synchronous metastases, but more local progression after ablation. Not randomised; tumour size, ablation margin, the number of matched pairs and the survival rates themselves are not reported in the abstract.',
         vgl_nl='Synchrone metastasen, gematcht: <span class="irplus">geen verschil in 5-jaars totale en ziektevrije overleving (p=0,770 en p=0,939)</span>, majeure complicaties 8,8% tegen 36,7% (p<0,001); wel meer lokale tumorprogressie na ablatie (p=0,029).',
         vgl_en='Synchronous metastases, matched: <span class="irplus">no difference in 5-year overall and disease-free survival (p=0.770 and p=0.939)</span>, major complications 8.8% versus 36.7% (p<0.001); but more local tumour progression after ablation (p=0.029).',
         pop={'geen': True, 'door': DOOR}),
    dict(doi='10.12182/20220560107',
         titel='Comparison of Clinical Efficacy of Thermal Ablation vs. Surgical Resection of Metachronous Colorectal Liver Metastasis',
         tijdschrift='Journal of Sichuan University (Medical Sciences)', jaar=2022, sk=202205, auteur='Yao et al.',
         score={'d': 'retro', 'n': 319, 'mc': 0, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='thermale ablatie tegen resectie bij metachrone CRLM, propensity-gematcht',
         nl='<b>Opzet:</b> retrospectief cohort uit één centrum (Cancer Hospital, Chinese Academy of Medical Sciences, november 2007 tot januari 2021) van 319 patiënten met metachrone colorectale levermetastasen; na propensity score matching 92 tegen 92 patiënten (thermale ablatie tegen resectie). Artikel in het Chinees, abstract in het Engels. <b>Resultaten:</b> mediane totale overleving 49 maanden (95% BI 37 tot 76) na ablatie, korter dan na resectie (p<0,01); vaker intrahepatisch recidief (59,8% versus 23,9%; p<0,01) en een kortere ziektevrije overleving (10 versus 33 maanden; p<0,01), wel een kortere opname (7 versus 14 dagen; p<0,01). Bij vroeg recidief (subgroep vóór matching) geen significant verschil in mediane overleving (29 versus 42 maanden; p=0,35). <b>Betekenis:</b> een ongunstige gematchte vergelijking voor ablatie bij metachrone metastasen. Tumorgrootte, ablatiemarge en techniek staan niet in het abstract, de mediane overleving na resectie wordt niet genoemd en de subgroepanalyse is niet gematcht.',
         en='<b>Design:</b> single-centre retrospective cohort (Cancer Hospital, Chinese Academy of Medical Sciences, November 2007 to January 2021) of 319 patients with metachronous colorectal liver metastases; after propensity score matching 92 versus 92 patients (thermal ablation versus resection). Article in Chinese, abstract in English. <b>Results:</b> median overall survival 49 months (95% CI 37 to 76) after ablation, shorter than after resection (p<0.01); more intrahepatic recurrence (59.8% versus 23.9%; p<0.01) and shorter disease-free survival (10 versus 33 months; p<0.01), but a shorter hospital stay (7 versus 14 days; p<0.01). In early recurrence (subgroup before matching) no significant difference in median survival (29 versus 42 months; p=0.35). <b>Meaning:</b> an unfavourable matched comparison for ablation in metachronous metastases. Tumour size, ablation margin and technique are not reported in the abstract, median survival after resection is not given and the subgroup analysis is unmatched.',
         vgl_nl='Metachrone metastasen, gematcht (92 tegen 92): kortere totale overleving na ablatie (mediaan 49 maanden; p<0,01), meer intrahepatisch recidief (59,8% tegen 23,9%) en kortere ziektevrije overleving (10 tegen 33 maanden); opname 7 tegen 14 dagen.',
         vgl_en='Metachronous metastases, matched (92 versus 92): shorter overall survival after ablation (median 49 months; p<0.01), more intrahepatic recurrence (59.8% versus 23.9%) and shorter disease-free survival (10 versus 33 months); hospital stay 7 versus 14 days.',
         pop={'geen': True, 'door': DOOR}),
    dict(doi='10.1038/s41598-021-03802-x',
         titel='Microwave versus radiofrequency ablation for the treatment of liver malignancies: a randomized controlled phase 2 trial',
         tijdschrift='Scientific Reports', jaar=2022, sk=202201, auteur='Radosevic et al.',
         score={'d': 'rct', 'n': 82, 'cmp': 1, 't': 'C'},
         vs=['mwa', 'rfa'], vsreden='microwave tegen RFA, gerandomiseerd (HCC en levermetastasen)',
         nl='<b>Opzet:</b> gerandomiseerde fase 2-trial (juni 2015 tot april 2020) bij 82 patiënten met HCC of colorectale levermetastasen van 1,5 tot 4 cm: microwave-ablatie (41) tegen RFA (41); primair eindpunt de vorm van de ablatiezone, analyse per protocol (vijf patiënten uitgesloten). <b>Resultaten:</b> microwave gaf grotere ablatiezones (p=0,036). Primair technisch succes 98% (46/47) na microwave versus 90% (45/50) na RFA (p=0,108); lokale tumorprogressie na een mediane follow-up van 2 jaar 21% (10/47) versus 12% (6/50) van de tumoren (OR 1,9; 95% BI 0,66 tot 5,3; p=0,238); majeure complicaties 11% versus 4%, niet significant. <b>Betekenis:</b> gerandomiseerd bewijs zonder verschil in effectiviteit of veiligheid tussen microwave en RFA bij tumoren van 1,5 tot 4 cm. Klein en niet gepowerd op lokale progressie, analyse per tumor en per protocol, en het aandeel colorectale metastasen staat niet in het abstract.',
         en='<b>Design:</b> randomised phase 2 trial (June 2015 to April 2020) of 82 patients with HCC or colorectal liver metastases of 1.5 to 4 cm: microwave ablation (41) versus RFA (41); primary end point the shape of the ablation zone, per-protocol analysis (five patients excluded). <b>Results:</b> microwave created larger ablation zones (p=0.036). Primary technical success 98% (46/47) after microwave versus 90% (45/50) after RFA (p=0.108); local tumour progression after a median follow-up of 2 years 21% (10/47) versus 12% (6/50) of tumours (OR 1.9; 95% CI 0.66 to 5.3; p=0.238); major complications 11% versus 4%, not significant. <b>Meaning:</b> randomised evidence of no difference in effectiveness or safety between microwave and RFA for tumours of 1.5 to 4 cm. Small and not powered for local progression, per-tumour and per-protocol analysis, and the proportion of colorectal metastases is not reported in the abstract.',
         vgl_nl='Gerandomiseerd (82 patiënten, HCC of levermetastasen van 1,5 tot 4 cm): lokale tumorprogressie 21% na microwave tegen 12% na RFA (p=0,238) en technisch succes 98% tegen 90% (p=0,108), geen significant verschil.',
         vgl_en='Randomised (82 patients, HCC or liver metastases of 1.5 to 4 cm): local tumour progression 21% after microwave versus 12% after RFA (p=0.238) and technical success 98% versus 90% (p=0.108), no significant difference.',
         pop={'gmin': 1.5, 'gmax': 4.0, 'bewijs': ['HCC and MT patients with 1.5-4 cm tumors, suitable for ablation, were randomized into MWA or RFA Groups'], 'door': DOOR}),
    dict(doi='10.3390/cancers14030693',
         titel='Biopsy and Margins Optimize Outcomes after Thermal Ablation of Colorectal Liver Metastases',
         tijdschrift='Cancers', jaar=2022, sk=202201, auteur='Vasiniotis Kamarinos et al.',
         score={'d': 'prosp', 'n': 107, 'mc': 0, 'cmp': 0, 't': 'C'},
         vs=[], vsreden='eenarmige prospectieve studie; microwave en RFA niet als vergelijking opgezet',
         nl='<b>Opzet:</b> prospectieve fase 2-studie in één tertiair centrum (november 2009 tot februari 2019) bij 107 patiënten met 182 colorectale levermetastasen kleiner dan 5 cm (gemiddeld 2,0 cm), behandeld met microwave (51%) of RFA (49%); direct na de ablatie een biopsie van het centrum en de rand van de ablatiezone. <b>Resultaten:</b> cumulatieve lokale tumorprogressie 22% (95% BI 17 tot 29) na 12 en 29% (95% BI 23 tot 36) na 24 maanden. Na 12 maanden 7% (95% BI 3 tot 14) bij een tumornegatieve biopsie met een marge van ten minste 5 mm, versus 63% (95% BI 35 tot 85) bij een positieve biopsie met een marge kleiner dan 5 mm (p<0,001). <b>Betekenis:</b> wijst erop dat een met biopsie bevestigde complete ablatie met een marge van ten minste 5 mm de lokale controle bepaalt, ongeacht de modaliteit. Eén expertcentrum; een eerdere publicatie uit dezelfde reeks valideerde een snelle immunofluorescentietest op dit weefsel (JVIR 2022).',
         en='<b>Design:</b> prospective single-centre phase 2 study at a tertiary cancer centre (November 2009 to February 2019) of 107 patients with 182 colorectal liver metastases smaller than 5 cm (mean 2.0 cm), treated with microwave (51%) or RFA (49%); immediately after ablation, biopsy of the centre and margin of the ablation zone. <b>Results:</b> cumulative local tumour progression 22% (95% CI 17 to 29) at 12 and 29% (95% CI 23 to 36) at 24 months. At 12 months 7% (95% CI 3 to 14) with a tumour-negative biopsy and a margin of at least 5 mm, versus 63% (95% CI 35 to 85) with a positive biopsy and a margin below 5 mm (p<0.001). <b>Meaning:</b> suggests that biopsy-proven complete ablation with a margin of at least 5 mm determines local control, regardless of modality. Single expert centre; an earlier report from the same series validated a rapid immunofluorescence assay on this tissue (JVIR 2022).',
         vgl_nl=None, vgl_en=None,
         pop={'gmax': 5.0, 'gmed': 2.0, 'bewijs': ['enrolled patients with CLM < 5 cm in maximum diameter', 'Mean tumor size was 2.0 (range, 0.6-4.6) cm'], 'door': DOOR}),
    dict(doi='10.1016/j.jhepr.2022.100594',
         titel='Comparison of radiofrequency ablation and ablative external radiotherapy for the treatment of intrahepatic malignancies: A hybrid meta-analysis',
         tijdschrift='JHEP Reports', jaar=2022, sk=202201, auteur='Rim et al.',
         score={'d': 'meta', 'n': 4638, 'cmp': 1, 't': 'C'},
         vs=['rfa', 'radiotherapie'], vsreden='RFA tegen ablatieve uitwendige radiotherapie, meta-analyse van vergelijkende studies',
         nl='<b>Opzet:</b> systematische review en meta-analyse (zoekdatum februari 2022, geregistreerd in PROSPERO) van 21 studies met 4638 patiënten die RFA vergeleken met ablatieve uitwendige radiotherapie bij kleine intrahepatische tumoren, overwegend HCC. <b>Resultaten:</b> in de studies naar colorectale metastasen geen verschil in overleving (OR 1,002; p=0,996) of lokale controle (OR 0,649; p=0,484). Over alle studies was de lokale controle beter na radiotherapie (OR 0,458; p<0,001) bij gelijke overleving (OR 1,204; p=0,194). Gepoolde 2-jaarsoverleving bij metastasen 66,4% na RFA versus 60,6% na radiotherapie; complicaties graad 3 of hoger 2,9% versus 2,8% (p=0,952). <b>Betekenis:</b> volgens de auteurs kan radiotherapie effectiever zijn bij tumoren groter dan 2 tot 3 cm of op subfrenische of perivasculaire plaatsen. Overwegend niet-gerandomiseerde studies; het aantal studies en patiënten met colorectale metastasen staat niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis (search February 2022, registered in PROSPERO) of 21 studies with 4638 patients comparing RFA with ablative external beam radiotherapy for small intrahepatic tumours, mostly HCC. <b>Results:</b> in the colorectal metastasis studies no difference in survival (OR 1.002; p=0.996) or local control (OR 0.649; p=0.484). Across all studies local control was better after radiotherapy (OR 0.458; p<0.001) with equal survival (OR 1.204; p=0.194). Pooled 2-year survival in metastasis studies 66.4% after RFA versus 60.6% after radiotherapy; grade 3 or higher complications 2.9% versus 2.8% (p=0.952). <b>Meaning:</b> according to the authors, radiotherapy may be more effective for tumours larger than 2 to 3 cm or in subphrenic or perivascular locations. Mostly non-randomised studies; the number of studies and patients with colorectal metastases is not reported in the abstract.',
         vgl_nl='Meta-analyse van 21 studies (overwegend HCC): bij colorectale metastasen <span class="irplus">geen verschil in overleving (OR 1,002; p=0,996) of lokale controle (OR 0,649; p=0,484)</span>; over alle studies betere lokale controle na radiotherapie (OR 0,458; p<0,001).',
         vgl_en='Meta-analysis of 21 studies (mostly HCC): for colorectal metastases <span class="irplus">no difference in survival (OR 1.002; p=0.996) or local control (OR 0.649; p=0.484)</span>; across all studies better local control after radiotherapy (OR 0.458; p<0.001).',
         pop={'geen': True, 'door': DOOR}),
]

ANKER_LATEST = 'doi.org/10.1097/js9.0000000000001397'

# ---------------------------------------------------------------- tekstwijzigingen
# 1. results: marge-regel aangevuld met biopsie (Vasiniotis Kamarinos, Cancers 2022)
MARGE = {
    'nl': ('ook een marge van 5 tot 10 mm tegen meer dan 10 mm (<b>RR 3,64</b>; 95% BI 1,31 tot 10,10; Chlorogiannis et al., Cancers 2023).',
           'ook een marge van 5 tot 10 mm tegen meer dan 10 mm (<b>RR 3,64</b>; 95% BI 1,31 tot 10,10; Chlorogiannis et al., Cancers 2023). Een biopsie van de ablatiezone voegt daar iets aan toe: in een prospectieve fase 2-studie (107 patiënten) was de lokale tumorprogressie na 12 maanden <b>7% versus 63%</b> bij een tumornegatieve biopsie met een marge van ten minste 5 mm tegenover een positieve biopsie met een marge kleiner dan 5 mm (p<0,001; Vasiniotis Kamarinos et al., Cancers 2022).'),
    'en': ('as did a margin of 5 to 10 mm versus more than 10 mm (<b>RR 3.64</b>; 95% CI 1.31 to 10.10; Chlorogiannis et al., Cancers 2023).',
           'as did a margin of 5 to 10 mm versus more than 10 mm (<b>RR 3.64</b>; 95% CI 1.31 to 10.10; Chlorogiannis et al., Cancers 2023). Biopsy of the ablation zone adds to this: in a prospective phase 2 study (107 patients), local tumour progression at 12 months was <b>7% versus 63%</b> with a tumour-negative biopsy and a margin of at least 5 mm versus a positive biopsy and a margin below 5 mm (p<0.001; Vasiniotis Kamarinos et al., Cancers 2022).'),
}

# 2. results: de regel microwave tegen RFA verhuist naar vgl_sam 'mwa|rfa' (vergelijkingen horen in Per vergelijking)
RESULTS_WEG = {'nl': 'Microwave tegen RFA: in een meta-analyse van vijf retrospectieve studies',
               'en': 'Microwave versus RFA: in a meta-analysis of five retrospective studies'}

# 3. vgl_sam 'mwa|rfa' (nieuw)
VGL_SAM_NIEUW = {
    'mwa|rfa': {
        'nl': 'In een gerandomiseerde fase 2-trial (82 patiënten met HCC of levermetastasen van 1,5 tot 4 cm) gaven microwave en RFA geen significant verschil in lokale tumorprogressie: 21% versus 12% van de tumoren (p=0,238; Radosevic et al., Sci Rep 2022). Een meta-analyse van vijf retrospectieve studies (316 tegen 332 patiënten) vond wel minder lokale tumorprogressie na microwave-ablatie (p<0,05) en een betere 2-jaars ziektevrije overleving (HR 1,60; p=0,02); de auteurs noemen dat bewijs van lage kwaliteit (Tang et al., Clin Res Hepatol Gastroenterol 2023). Een voorkeur voor een van beide modaliteiten is bij colorectale levermetastasen dus niet gerandomiseerd aangetoond.',
        'en': 'In a randomised phase 2 trial (82 patients with HCC or liver metastases of 1.5 to 4 cm), microwave and RFA showed no significant difference in local tumour progression: 21% versus 12% of tumours (p=0.238; Radosevic et al., Sci Rep 2022). A meta-analysis of five retrospective studies (316 versus 332 patients) did find less local tumour progression after microwave ablation (p<0.05) and better 2-year disease-free survival (HR 1.60; p=0.02); the authors rate that evidence as low quality (Tang et al., Clin Res Hepatol Gastroenterol 2023). A preference for either modality in colorectal liver metastases has therefore not been shown in a randomised setting.'},
    # 4. vgl_sam 'ablatie|radiotherapie' (nieuw)
    'ablatie|radiotherapie': {
        'nl': 'In de gerandomiseerde fase 2-trial LAVA-CRLM (100 patiënten, 1 tot 3 metastasen tot 4 cm) was de 1-jaars vrijheid van lokale progressie 77,7% na microwave versus 83,0% na SBRT (HR 0,87; p=0,70); toxiciteit graad 2 of hoger trad op bij 25% versus 3%, en toxiciteit graad 3 of hoger alleen na microwave (vier patiënten, 8%), met één behandelingsgerelateerd overlijden. Een meta-analyse van 21 overwegend niet-gerandomiseerde studies vond in de studies naar colorectale metastasen geen verschil in overleving (OR 1,002; p=0,996) of lokale controle (OR 0,649; p=0,484) tussen RFA en ablatieve radiotherapie (Rim et al., JHEP Rep 2022). Gerandomiseerd bewijs bij 3 tot 5 cm volgt uit COLLISION-XL.',
        'en': 'In the randomised phase 2 trial LAVA-CRLM (100 patients, 1 to 3 metastases up to 4 cm), 1-year freedom from local progression was 77.7% after microwave versus 83.0% after SBRT (HR 0.87; p=0.70); grade 2 or higher toxicity occurred in 25% versus 3%, and grade 3 or higher toxicity only after microwave (four patients, 8%), including one treatment-related death. A meta-analysis of 21 mostly non-randomised studies found no difference in survival (OR 1.002; p=0.996) or local control (OR 0.649; p=0.484) between RFA and ablative radiotherapy in the colorectal metastasis studies (Rim et al., JHEP Rep 2022). Randomised evidence for 3 to 5 cm will come from COLLISION-XL.'},
}

# 5. vgl_sam 'ablatie|chirurgie': zin over twee gematchte cohorten (synchroon tegen metachroon)
VGL_SAM_CHIR = {
    'nl': ('55,2% versus 55,1% (Hansen et al., Ann Surg Oncol 2026).',
           '55,2% versus 55,1% (Hansen et al., Ann Surg Oncol 2026). Twee propensity-gematchte retrospectieve cohorten lopen uiteen: bij synchrone metastasen geen verschil in 5-jaars totale overleving (p=0,770) bij minder majeure complicaties (8,8% versus 36,7%), maar meer lokale progressie na ablatie (Xu et al., Eur Radiol 2022); bij metachrone metastasen een kortere ziektevrije overleving na ablatie (10 versus 33 maanden) en een kortere totale overleving (p<0,01; Yao et al., 2022).'),
    'en': ('55.2% versus 55.1% (Hansen et al., Ann Surg Oncol 2026).',
           '55.2% versus 55.1% (Hansen et al., Ann Surg Oncol 2026). Two propensity-matched retrospective cohorts diverge: for synchronous metastases no difference in 5-year overall survival (p=0.770) with fewer major complications (8.8% versus 36.7%), but more local progression after ablation (Xu et al., Eur Radiol 2022); for metachronous metastases shorter disease-free survival after ablation (10 versus 33 months) and shorter overall survival (p<0.01; Yao et al., 2022).'),
}

AFKORTINGEN = {'Scientific Reports': 'Sci Rep', 'Journal of Sichuan University (Medical Sciences)': 'J Sichuan Univ Med Sci'}

# vergelijkingscorrectie voor een bestaande publicatie: Tang et al. vergelijkt microwave met RFA
VGL_CORR_BESTAAND = {
    'doi.org/10.1016/j.clinre.2023.102182': {'vs': ['mwa', 'rfa'], 'reden': 'meta-analyse microwave tegen RFA (automatisch herkend als mwa+rfa tegen mwa)', 'door': DOOR},
}

# ---------------------------------------------------------------- besluiten (doi, pmid, besluit, reden)
BESLUITEN = [
 ('10.14366/usg.22208', '37337360', 'gezien_archief', 'retrospectief eencentrum (Herlev, 284 pt): ablatie met en zonder extrahepatische ziekte, propensity-gecorrigeerd HR 1,45; AmCORE-studie over extrahepatische ziekte (Cancers 2024, 941 pt) op de pagina laat hetzelfde beter zien'),
 ('10.1016/j.clcc.2023.08.007', '37730473', 'afgewezen', 'buiten kaart: herhaalde lokale behandeling (resectie of ablatie samen) tegen palliatieve chemotherapie na conversiehepatectomie; geen ablatie-specifieke uitkomst'),
 ('10.1016/j.ejca.2023.03.038', '37119639', 'gezien_archief', 'MAVERRIC staat al op de pagina (link via ejcancer.com, daarom niet herkend); populatie nu vastgelegd'),
 ('10.1016/j.ejca.2023.113400', '37922632', 'afgewezen', 'buiten kaart: HAI-oxaliplatine plus systemische therapie, eenarmige fase 2 (35 pt); ablatie alleen als vervolgbehandeling'),
 ('10.1007/s00464-023-09873-3', '36710284', 'afgewezen', 'buiten IR: handgeassisteerde tegen volledig laparoscopische resectie'),
 ('10.1245/s10434-023-13530-3', '37183198', 'gezien_archief', 'resectie met RFA tegen resectie alleen, eencentrum PSM (128 pt): geen verschil in DFS (p=0,064) of DSS na matching; landelijke HPB 2024 en Frontiers 2025 op de pagina dekken dit beter; mogelijk zelfde cohort als 10.1002/wjs.12616'),
 ('10.1016/s1470-2045(22)00506-x', '36058227', 'afgewezen', 'buiten IR: RFS als surrogaat voor OS na resectie (MSKCC plus meta-analyse adjuvante trials); methodologisch relevant, geen ablatievraag'),
 ('10.1016/j.jhepr.2022.100594', '36561128', 'opgenomen', 'hybride meta-analyse 21 studies (4638 pt) RFA tegen ablatieve radiotherapie: bij CRLM geen verschil in OS (OR 1,002) of lokale controle (OR 0,649; p=0,484), over alles betere lokale controle na RT; latest, vgl_res en nieuwe vgl_sam ablatie tegen radiotherapie'),
 ('10.3389/fonc.2022.973418', '36132151', 'afgewezen', 'buiten IR: neoadjuvante chemotherapie voor resectie; screening rct onjuist (retrospectief PSM)'),
 ('10.1007/s00464-022-09567-2', '36076101', 'afgewezen', 'verkeerde populatie: kwalitatieve review van MWA-apparaten, 55% HCC en 10% CRLM, geen gepoolde CRLM-uitkomst'),
 ('10.1038/s41598-021-03802-x', '35013377', 'opgenomen', 'gerandomiseerde fase 2-trial MWA tegen RFA (82 pt, HCC en CRLM 1,5 tot 4 cm): LTP 21% tegen 12% (p=0,238), TS 98% tegen 90%; enige gerandomiseerde modaliteitsvergelijking, tegenwicht voor retrospectieve meta-analyse (Tang 2023); latest, vgl_res, nieuwe vgl_sam mwa tegen rfa'),
 ('10.1080/02656736.2021.1941311', '35477367', 'afgewezen', 'narratieve review; screening rct onjuist; getallen uit CLOCC staan al via de primaire bron op de pagina'),
 ('10.3390/cancers14051305', '35267612', 'gezien_archief', 'gepoolde analyse 12 studies (395 pt) MWA bij resectabele CRLM, eenarmig, 5-jaars OS 44,8%; MAVERRIC en CIEMAR op de pagina zijn sterker'),
 ('10.1007/s00464-022-09815-5', '36542137', 'gezien_archief', 'meta-analyse 11 studies (HCC en CRLM <5 cm): MWA en RFA gelijk, laparoscopische MWA meer complicaties dan percutane; 8 van 11 studies hoog of onzeker risico op bias; RCT (Radosevic 2022) nu op de pagina'),
 ('10.2214/ajr.22.28603', '36516005', 'gezien_archief', 'upfront tegen uitgestelde ablatie (9 centra, 440 pt, PSM): betere PFS bij upfront (HR 0,62), OS gelijk; zelfde vraag en groep als de grotere landelijke analyse (Radiology 2026, 1047 pt) op de pagina; zie ook 10.1148/radiol.223135'),
 ('10.1016/j.ijsu.2022.106966', '36334878', 'afgewezen', 'commentaar op de meta-analyse (Int J Surg 2021) die op de pagina staat; geen eigen data'),
 ('10.1007/s00330-022-09080-z', '35999370', 'opgenomen', 'PSM synchrone CRLM (448 pt, 346 resectie, 102 ablatie): na matching geen verschil in 5-jaars OS en DFS (p=0,770 en 0,939), majeure complicaties 8,8% tegen 36,7%, meer LTP na ablatie (p=0,029); latest, vgl_res en zin in vgl_sam ablatie tegen chirurgie'),
 ('10.1016/j.ejso.2022.01.008', '35078702', 'gezien_archief', 'Nederlands multicentrisch PSM RFA tegen resectie: slechts 36 tegen 36 na matching, tumorgrootte na matching ongelijk (2,5 tegen 3,4 cm), geen significante verschillen (5-jaars OS 42% tegen 53%; p=0,09); te klein, COLLISION en MAVERRIC op de pagina zijn sterker'),
 ('10.3390/cancers14030693', '35158963', 'opgenomen', 'prospectieve fase 2 (MSKCC, 107 pt, 182 CRLM <5 cm): LTP na 12 maanden 7% bij negatieve biopsie en marge ≥5 mm tegen 63% bij positieve biopsie en marge <5 mm; voegt biopsie toe aan het margebewijs; latest en resultaatregel marge; meest complete publicatie van deze reeks (zie 10.1016/j.jvir.2021.11.008)'),
 ('10.4103/jcrt.jcrt_291_21', '36204883', 'afgewezen', 'verkeerde populatie: risicofactoren voor infectie of recidief na ablatie bij leverkanker, overwegend HCC met HBV'),
 ('10.12182/20220560107', '35642158', 'opgenomen', 'PSM metachrone CRLM (eencentrum, 92 tegen 92): kortere OS (mediaan 49 mnd na ablatie; p<0,01) en DFS (10 tegen 33 mnd) na ablatie, opname 7 tegen 14 dagen; belangrijke ongunstige gematchte vergelijking als tegenwicht; latest, vgl_res en zin in vgl_sam ablatie tegen chirurgie'),
 ('10.3390/jcm11206178', '36294499', 'afgewezen', 'buiten kaart: DEBIRI-TACE (CIREL), haalbaarheid en veiligheid; geen ablatie-uitkomst'),
 ('10.14366/usg.21212', '36464955', 'gezien_archief', 'echo- tegen CT-geleide ablatie (PSM 116 paren): kortere procedure en lagere kosten met echo, minder LTP alleen in subgroepen (>60 jaar, perivasculair); technische vraag, losse subgroep-p-waarden'),
 ('10.3390/cancers14246253', '36551738', 'gezien_archief', 'techniek: PET/CT-geleide ablatie (125 pt) verbetert detectie en margebeoordeling; geen klinische uitkomst'),
 ('10.1080/02656736.2021.1965224', '35465802', 'gezien_archief', 'techniek: volumetrie van ablatiezones in MAVERRIC (71 pt); geen klinische uitkomst; zelfde trial als MAVERRIC op de pagina'),
 ('10.3390/cancers14215320', '36358739', 'gezien_archief', 'NAC plus RFA tegen NAC plus resectie, PSM (190 pt): OS gelijk, PFS opvallend beter na RFA (1-jaars 86,9% tegen 57,4%), wat op restselectie wijst; eencentrum, aantal na matching niet in abstract; overlappend cohort met 10.3389/fonc.2021.758552; gematchte studies op de pagina sterker'),
 ('10.3389/fonc.2022.1023301', '36505851', 'afgewezen', 'zwak bewijs: 20 tegen 20 patiënten (resectie met intraoperatieve MWA tegen resectie alleen)'),
 ('10.1155/2022/9690401', '35726221', 'afgewezen', 'zwak bewijs: TACE plus ablatie (80 pt) zonder vergelijkingsarm en zonder getallen in het abstract'),
 ('10.5152/dir.2021.20520', '34318754', 'afgewezen', 'narratieve review over ablatie plus embolisatie bij 3 tot 5 cm; screening meta_rct onjuist (de meta-analyse betreft HCC)'),
 ('10.3390/cancers13163926', '34439081', 'gezien_archief', 'narratieve review (beginselen en bewijs van ablatie bij CRLM), screening rct onjuist; geen eigen getallen, recentere consensus (Lancet Oncol 2026) op de pagina'),
 ('10.1093/bjs/znaa145', '33749772', 'afgewezen', 'buiten kaart: gecentraliseerde resectabiliteitsbeoordeling (RAXO); ablatie samengevoegd met R2-resectie'),
 ('10.1016/j.hbpd.2021.05.004', '34127382', 'gezien_archief', 'netwerk-meta-analyse MWA, RFA en resectie: resectie beter, resectiegroep jonger met lagere CEA (confounding); Ansab (TCR 2025, GRADE) en Yang (Int J Surg 2021) op de pagina dekken dit'),
 ('10.3390/cancers13112769', '34199556', 'gezien_archief', 'AmCORE herhaalde ablatie (100) tegen herhaalde resectie (36) bij recidief: OS HR 0,986, opname 2,1 tegen 4,8 dagen; multivariabel gecorrigeerd, niet gematcht, kleine resectiearm; de propensity-analyse (Anticancer Res 2026) op de pagina is sterker; ondersteunt sterk-punt herhaalbaarheid'),
 ('10.4414/smw.2021.20390', '33631027', 'afgewezen', 'narratieve review multimodale behandeling; screening rct onjuist'),
 ('10.3390/cancers13030378', '33561088', 'gezien_archief', 'meta-analyse 20 observationele studies: geen bewijs voor NAC voor herhaalde lokale behandeling; raakt de kaarttekst niet'),
 ('10.1016/j.ijsu.2021.105924', '33746056', 'afgewezen', 'commentaar op de meta-analyse (Int J Surg 2021) die op de pagina staat; geen eigen data'),
 ('10.1016/j.ijsu.2021.106115', '34563703', 'afgewezen', 'commentaar op de meta-analyse (Int J Surg 2021) die op de pagina staat; geen eigen data'),
 ('10.1016/j.ijsu.2021.105954', '33895347', 'afgewezen', 'commentaar op de meta-analyse (Int J Surg 2021) die op de pagina staat; geen eigen data'),
 ('10.1097/coc.0000000000000803', '33710135', 'afgewezen', 'buiten kaart: surveillance bij ouderen na resectie; ablatiestudies bij ouderen volgens de auteurs beperkt'),
 ('10.1016/j.jvir.2021.11.008', '34800623', 'gezien_archief', 'zelfde MSKCC-reeks als 10.3390/cancers14030693 (opgenomen): immunofluorescentietest van de ablatiezone, 12-maands LTP-vrije overleving 59% tegen 78%; de Cancers-publicatie is completer'),
]

POP_BESTAAND = {
    'ejcancer.com/article/s0959-8049(23)00175-2/fulltext': {'gmax': 3.0, 'nmax': 5, 'bewijs': ['Patients with no more than 5 CRLM no larger than 30 mm']},
    'doi.org/10.1016/j.jvir.2026.108855': {'gmed': 1.6, 'bewijs': ['The median tumor diameter was 1.6 cm (interquartile range, 1.1-2.4 cm)']},
    'doi.org/10.1016/j.lanepe.2026.101879': {'gmax': 4.0, 'nmax': 3, 'bewijs': ['Adults with one to three colorectal liver metastases, each ≤4.0 cm']},
    'doi.org/10.1007/s00270-026-04578-1': {'gmax': 3.0, 'nmax': 9, 'bewijs': ['≤9 local treatment-naïve CRLM measuring ≤3 cm']},
    'doi.org/10.1016/j.esmoop.2025.105508': {'geen': True},
    'doi.org/10.1001/jama.2026.1929': {'geen': True},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for x in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        dd = (x.get('doi') or '').lower()
        if dd in want:
            t.setdefault(dd, re.sub(r'^\[(.*)\]$', r'\1', x['titel'].rstrip('.')))
    return t


def vervang_eenmaal(tekst, oud, nieuw, wat):
    if nieuw in tekst:
        return tekst, False
    if tekst.count(oud) != 1:
        sys.exit(f'ANKER NIET EENDUIDIG: {wat}: {oud[:70]}')
    return tekst.replace(oud, nieuw), True


def main():
    titels = titels_ophalen()
    ontbreekt = [b[0] for b in BESLUITEN if b[0].lower() not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # publicaties en vgl_res
    for p in PUBS:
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

    # 1. results: marge
    for taal, (oud, nieuw) in MARGE.items():
        lst = c[taal]['results']
        idx = [i for i, x in enumerate(lst) if oud in x or nieuw in x]
        if len(idx) != 1:
            sys.exit(f'ANKER NIET GEVONDEN: results marge/{taal}')
        s, g = vervang_eenmaal(lst[idx[0]], oud, nieuw, f'results/{taal}')
        lst[idx[0]] = s
        if g:
            wijz.append(f'results marge/{taal}')

    # 2. results: regel microwave tegen RFA weg (verhuist naar vgl_sam mwa|rfa)
    for taal, begin in RESULTS_WEG.items():
        lst = c[taal]['results']
        weg = [x for x in lst if x.startswith(begin)]
        for x in weg:
            lst.remove(x)
            wijz.append(f'results mwa-rfa weg/{taal}')

    # 3 en 4. nieuwe vgl_sam-paren
    for paar, teksten in VGL_SAM_NIEUW.items():
        for taal in ('nl', 'en'):
            vs = c[taal].setdefault('vgl_sam', {})
            if paar not in vs:
                vs[paar] = teksten[taal]
                wijz.append(f'vgl_sam {paar}/{taal} nieuw')

    # 5. vgl_sam ablatie|chirurgie
    for taal, (oud, nieuw) in VGL_SAM_CHIR.items():
        s, g = vervang_eenmaal(c[taal]['vgl_sam']['ablatie|chirurgie'], oud, nieuw, f'vgl_sam chir/{taal}')
        c[taal]['vgl_sam']['ablatie|chirurgie'] = s
        if g:
            wijz.append(f'vgl_sam ablatie|chirurgie/{taal}')

    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, pmid, besluit, reden in BESLUITEN:
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'pmid': pmid, 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    # vergelijkingen
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    for k, v in VGL_CORR_BESTAAND.items():
        vc['pubs'].setdefault(k, v)
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
