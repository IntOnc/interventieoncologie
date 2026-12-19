#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart tumorbloeding (werker 2). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'tumorbloeding'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest', titel='Transcatheter arterial embolisation (TAE) to treat acute upper gastrointestinal bleeding secondary to gastric cancer: A systematic review and meta-analysis',
         tijdschrift='The Surgeon', jaar=2024, doi='10.1016/j.surge.2024.09.009', sk=202401, auteur='Hall et al.',
         score={'d': 'meta', 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 7 studies (2000 tot 2023), allemaal retrospectief, naar trans-arteriële embolisatie bij acute bloeding uit de bovenste tractus door maagcarcinoom, meestal na falende endoscopische behandeling. <b>Resultaten:</b> technisch succes 94,9%, klinisch succes 72% (95% BI 66 tot 79%), nabloeding 11% (95% BI 3 tot 18%), majeure complicaties 2,4% (ischemie en orgaanperforatie) en 30-daagse mortaliteit 26,4%, vooral door progressie van de onderliggende ziekte en niet door de procedure. <b>Betekenis:</b> de enige gepoolde analyse specifiek voor bloedend maagcarcinoom; klein aantal retrospectieve studies zonder vergelijkingsarm, en het aantal patiënten staat niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis of 7 studies (2000 to 2023), all retrospective, of transarterial embolisation for acute upper gastrointestinal bleeding from gastric cancer, mostly after failed endoscopic treatment. <b>Results:</b> technical success 94.9%, clinical success 72% (95% CI 66 to 79%), rebleeding 11% (95% CI 3 to 18%), major complications 2.4% (ischaemia and organ perforation) and 30-day mortality 26.4%, mainly from progression of the underlying disease rather than the procedure. <b>Meaning:</b> the only pooled analysis specific to bleeding gastric cancer; a small number of retrospective studies without a comparator arm, and the number of patients is not given in the abstract.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Comparative analysis among therapeutic modalities in ruptured hepatocellular carcinoma and identification of imaging predictors for survival',
         tijdschrift='BMC Cancer', jaar=2024, doi='10.1186/s12885-024-12829-y', sk=202401, auteur='Nimitrungtawee et al.',
         score={'d': 'retro', 'n': 186, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie van één Thais centrum (2012 tot 2021) bij 186 patiënten met een geruptureerd hepatocellulair carcinoom, behandeld met trans-arteriële embolisatie, chirurgie (perihepatische packing of leverresectie) of alleen ondersteunende zorg; verschillen vooraf gewogen met inverse probability of treatment weighting (IPTW). <b>Resultaten:</b> 90-dagen- en 1-jaarsmortaliteit over de hele groep 64% en 84%. Tegenover alleen ondersteunende zorg was de 1-jaarsmortaliteit lager na embolisatie (HR 0,56; 95% BI 0,33 tot 0,96) en na chirurgie (HR 0,52; 95% BI 0,28 tot 0,95), met een winst in beperkte gemiddelde overleving binnen het eerste jaar van +55,40 dagen (embolisatie) en +68,43 dagen (chirurgie). Actieve contrastextravasatie en bloeding in beide leverkwabben waren onafhankelijke prognostische factoren. <b>Betekenis:</b> embolisatie en chirurgie gaven een vergelijkbaar overlevingsvoordeel van ongeveer 2 maanden; ondanks de weging blijft selectie door indicatie mogelijk in één centrum.',
         en='<b>Design:</b> retrospective single-centre study from Thailand (2012 to 2021) of 186 patients with ruptured hepatocellular carcinoma treated with transarterial embolisation, surgery (perihepatic packing or hepatectomy) or best supportive care alone; baseline differences weighted with inverse probability of treatment weighting (IPTW). <b>Results:</b> 90-day and 1-year mortality across the cohort 64% and 84%. Compared with best supportive care, 1-year mortality was lower after embolisation (HR 0.56; 95% CI 0.33 to 0.96) and after surgery (HR 0.52; 95% CI 0.28 to 0.95), with a gain in restricted mean survival time within the first year of +55.40 days (embolisation) and +68.43 days (surgery). Active contrast extravasation and bleeding in both lobes were independent prognostic factors. <b>Meaning:</b> embolisation and surgery gave a comparable survival benefit of about 2 months; despite weighting, confounding by indication remains possible in a single centre.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Research progress of spontaneous ruptured hepatocellular carcinoma: Systematic review and meta-analysis',
         tijdschrift='Frontiers in Oncology', jaar=2022, doi='10.3389/fonc.2022.973857', sk=202201, auteur='Wang et al.',
         score={'d': 'meta', 'n': 556, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 8 retrospectieve studies (556 patiënten) met een spontaan geruptureerd hepatocellulair carcinoom: spoedresectie (285) tegen trans-arteriële embolisatie gevolgd door uitgestelde leverresectie (271). <b>Resultaten:</b> na embolisatie met uitgestelde resectie minder perioperatief bloedverlies en minder transfusie; geen significant verschil in operatieduur, complicaties, mortaliteit, tumorrecidief, 1-, 2- en 3-jaarsoverleving of ziektevrije overleving. De 5-jaarsoverleving was lager na spoedresectie (HR 1,52; 95% BI 1,14 tot 2,03; p=0,005). <b>Betekenis:</b> steunt embolisatie als eerste stap met resectie in een tweede tempo bij resectabele patiënten; alleen retrospectieve studies, en wie een uitgestelde resectie haalde is een geselecteerde groep.',
         en='<b>Design:</b> systematic review and meta-analysis of 8 retrospective studies (556 patients) with spontaneously ruptured hepatocellular carcinoma: emergency resection (285) versus transarterial embolisation followed by staged hepatectomy (271). <b>Results:</b> embolisation with staged resection gave less perioperative blood loss and less transfusion; no significant difference in operative time, complications, mortality, tumour recurrence, 1-, 2- and 3-year overall survival or disease-free survival. Five-year overall survival was lower after emergency resection (HR 1.52; 95% CI 1.14 to 2.03; p=0.005). <b>Meaning:</b> supports embolisation as a first step with resection in a second stage in resectable patients; retrospective studies only, and patients who reached staged resection are a selected group.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Trans-arterial embolization of renal cell carcinoma: a systematic review and meta-analysis',
         tijdschrift='Abdominal Radiology', jaar=2022, doi='10.1007/s00261-022-03502-8', sk=202201, auteur='Wright et al.',
         score={'d': 'meta', 'n': 237, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 9 studies (8 retrospectieve series en één niet-gerandomiseerde prospectieve studie) met 237 patiënten met niercelcarcinoom die embolisatie van de primaire tumor kregen; gemiddelde tumordiameter 9,3 cm, 121 patiënten in stadium IV. <b>Resultaten:</b> van de 60 patiënten die voor pijn en hematurie werden behandeld, verbeterde de pijn bij 59 (98,3%) en de hematurie bij 57 (95%); gepoolde kans op verbetering van hematurie 0,923 (0,809 tot 0,971). Bijwerkingen: koorts 48,5%, flankpijn 30,4%, misselijkheid 24,5%, hematurie 5,1% en hematoom 2,5%. Slechts één studie vond een betere overleving na embolisatie. <b>Betekenis:</b> de enige gepoolde gegevens over embolisatie bij symptomatisch niercelcarcinoom; kleine, heterogene series zonder vergelijkingsgroep voor de symptoomcontrole.',
         en='<b>Design:</b> systematic review and meta-analysis of 9 studies (8 retrospective series and one non-randomised prospective trial) with 237 patients with renal cell carcinoma who underwent embolisation of the primary tumour; mean tumour diameter 9.3 cm, 121 patients in stage IV. <b>Results:</b> of the 60 patients treated for pain and haematuria, pain improved in 59 (98.3%) and haematuria in 57 (95%); pooled event rate for haematuria improvement 0.923 (0.809 to 0.971). Adverse events: fever 48.5%, flank pain 30.4%, nausea 24.5%, haematuria 5.1% and haematoma 2.5%. Only one study found better survival after embolisation. <b>Meaning:</b> the only pooled data on embolisation for symptomatic renal cell carcinoma; small, heterogeneous series without a comparator group for symptom control.',
         pop={'gmed': 9.3, 'bewijs': ['with a mean tumor diameter of 9.3 cm (5.2-10.5)'], 'door': DOOR}),
    dict(lijst='latest', titel='Management of post-radiation carotid blowout syndrome in patients with head and neck cancer: A systematic review',
         tijdschrift='Radiotherapy and Oncology', jaar=2024, doi='10.1016/j.radonc.2024.110502', sk=202401, auteur='Zhu et al.',
         score={'d': 'meta', 'n': 917, 't': 'B'},
         nl='<b>Opzet:</b> systematische review van 39 artikelen met 917 patiënten met een carotid-blowoutsyndroom na bestraling van hoofd-halskanker; behandelingen waren embolisatie, stent, bypasschirurgie, chirurgische ligatie, elektrocoagulatie, lapbedekking, arterieel herstel en tamponnade. <b>Resultaten:</b> 30-daagse, 1-jaars- en 2-jaarsoverleving 85,2%, 48,9% en 37,0%, mediane overleving 11,3 maanden; ziekteprogressie en nabloeding waren de belangrijkste doodsoorzaken. Nabloeding was het hoogst na een stent (35,6%) en het laagst na bypasschirurgie (1,4%); neurologische complicaties het hoogst na ligatie (32,0%) en het laagst na bypass (10,8%). <b>Betekenis:</b> endovasculaire embolisatie en stent zijn de gangbare behandeling; de vergelijking tussen behandelingen is beschrijvend en bypass werd bij geselecteerde patiënten toegepast.',
         en='<b>Design:</b> systematic review of 39 articles with 917 patients with post-radiation carotid blowout syndrome in head and neck cancer; treatments were embolisation, stent, bypass surgery, surgical ligation, electrocoagulation, flap coverage, arterial repair and packing. <b>Results:</b> 30-day, 1-year and 2-year overall survival 85.2%, 48.9% and 37.0%, median survival 11.3 months; disease progression and rebleeding were the main causes of death. Rebleeding was highest after a stent (35.6%) and lowest after bypass surgery (1.4%); neurological complications highest after ligation (32.0%) and lowest after bypass (10.8%). <b>Meaning:</b> endovascular embolisation and stenting are the mainstream treatment; the comparison between treatments is descriptive and bypass was used in selected patients.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Endovascular Management of Post-Irradiated Carotid Blowout Syndrome in Patients with Lower Neck Cancers',
         tijdschrift='European Journal of Vascular and Endovascular Surgery', jaar=2024, doi='10.1016/j.ejvs.2023.12.036', sk=202401, auteur='Yu et al.',
         score={'d': 'prosp', 'n': 59, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve cohortstudie van één centrum (2015 tot 2021) bij 59 patiënten met een carotid-blowoutsyndroom na bestraling van een laag-cervicale tumor: reconstructie met een stentgraft (28) tegen deconstructie, occlusie van de arterie na een geslaagde ballonocclusietest (31); niet gerandomiseerd, drie patiënten gingen na een mislukte test over naar reconstructie. <b>Resultaten:</b> reconstructie tegen deconstructie: nabloeding 46% versus 32% (p=0,27), hemostatische periode 9,4 versus 14,2 maanden (p=0,59), neurologische complicaties 14% versus 16% (p=0,84) en overleving 11,8 versus 15,1 maanden (p=0,61). <b>Betekenis:</b> geen significant verschil, maar met 59 patiënten te klein om een klinisch relevant verschil in nabloeding uit te sluiten; nabloeding na een stent blijft frequent.',
         en='<b>Design:</b> single-centre prospective cohort study (2015 to 2021) of 59 patients with post-irradiated carotid blowout syndrome from lower neck cancers: reconstruction with a stent graft (28) versus deconstruction, arterial occlusion after a successful balloon test occlusion (31); not randomised, three patients crossed to reconstruction after a failed test. <b>Results:</b> reconstruction versus deconstruction: rebleeding 46% versus 32% (p=0.27), haemostatic period 9.4 versus 14.2 months (p=0.59), neurological complications 14% versus 16% (p=0.84) and survival 11.8 versus 15.1 months (p=0.61). <b>Meaning:</b> no significant difference, but with 59 patients too small to exclude a clinically relevant difference in rebleeding; rebleeding after a stent remains frequent.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'The Surgeon': 'Surgeon', 'BMC Cancer': 'BMC Cancer',
               'European Journal of Vascular and Endovascular Surgery': 'Eur J Vasc Endovasc Surg'}

# ---------------------------------------------------------------- tekstwijzigingen
# (veld, taal, oude tekst (deel), nieuwe tekst (deel)); vervangen per item in de lijst.
VERVANG = [
    # 1. lim: niertumor heeft nu een gepoolde, zij het zwakke, dataset
    ('lim', 'nl',
     'Voor bloeding uit een niertumor bestaat geen geverifieerde kwantitatieve dataset; de cijfers voor blaasbloeding mogen daar niet op worden toegepast.',
     'Voor bloeding uit een niertumor zijn er vooral kleine retrospectieve series: in een meta-analyse verbeterde de hematurie bij 57 van 60 behandelde patiënten (95%), maar zonder vergelijkingsgroep en in een populatie met grote tumoren (gemiddeld 9,3 cm), voor de helft in stadium IV; de cijfers voor blaasbloeding mogen daar niet op worden toegepast.'),
    ('lim', 'en',
     'For bleeding from a renal tumour there is no verified quantitative dataset; the bladder figures should not be applied to it.',
     'For bleeding from a renal tumour there are mainly small retrospective series: in a meta-analysis haematuria improved in 57 of 60 treated patients (95%), but without a comparator group and in a population with large tumours (mean 9.3 cm), half of them stage IV; the bladder figures should not be applied to it.'),
    # 2. crit: carotid blowout als indicatie
    ('crit', 'nl',
     'of een geruptureerd hepatocellulair carcinoom.',
     'of een geruptureerd hepatocellulair carcinoom, en het <b>carotid-blowoutsyndroom</b> na bestraling van hoofd-halskanker.'),
    ('crit', 'en',
     'or a ruptured hepatocellular carcinoma.',
     'or a ruptured hepatocellular carcinoma, and <b>carotid blowout syndrome</b> after radiotherapy for head and neck cancer.'),
]

# nieuwe resultaatregels, ingevoegd na een ankerregel
NIEUWE_REGELS = [
    # 3. nier
    ('Bloeding uit de blaas bij kankerpatiënten', 'Bladder bleeding in cancer patients',
     'Niercelcarcinoom (meta-analyse van 9 studies, 237 patiënten, gemiddelde tumordiameter 9,3 cm, 121 in stadium IV): bij de 60 patiënten die voor pijn en hematurie werden behandeld, verbeterde de hematurie na embolisatie bij <b>95%</b> (57 patiënten) en de pijn bij 98,3%, met koorts bij 48,5% en flankpijn bij 30,4% van alle patiënten. Het bewijs bestaat uit acht retrospectieve series en één niet-gerandomiseerde prospectieve studie (Wright et al., Abdom Radiol 2022).',
     'Renal cell carcinoma (meta-analysis of 9 studies, 237 patients, mean tumour diameter 9.3 cm, 121 in stage IV): of the 60 patients treated for pain and haematuria, haematuria improved after embolisation in <b>95%</b> (57 patients) and pain in 98.3%, with fever in 48.5% and flank pain in 30.4% of all patients. The evidence consists of eight retrospective series and one non-randomised prospective study (Wright et al., Abdom Radiol 2022).'),
    # 4. maagcarcinoom
    ('Gastro-intestinale bloeding (systematische review', 'Gastrointestinal bleeding (systematic review',
     'Bloeding uit de bovenste tractus door maagcarcinoom (meta-analyse van 7 retrospectieve studies): technisch succes <b>94,9%</b>, klinisch succes <b>72%</b> (95% BI 66 tot 79%), nabloeding 11% (95% BI 3 tot 18%), majeure complicaties 2,4% en 30-daagse mortaliteit 26,4%, vooral door progressie van de ziekte en niet door de procedure (Hall et al., Surgeon 2024).',
     'Upper gastrointestinal bleeding from gastric cancer (meta-analysis of 7 retrospective studies): technical success <b>94.9%</b>, clinical success <b>72%</b> (95% CI 66 to 79%), rebleeding 11% (95% CI 3 to 18%), major complications 2.4% and 30-day mortality 26.4%, mainly from disease progression rather than the procedure (Hall et al., Surgeon 2024).'),
    # 5. geruptureerd HCC: vergelijkingen
    ('Geruptureerd hepatocellulair carcinoom (meta-analyse', 'Ruptured hepatocellular carcinoma (meta-analysis',
     'Geruptureerd hepatocellulair carcinoom, behandelingen vergeleken: in een retrospectieve studie (186 patiënten, gewogen met IPTW) gaven <span class="irplus">embolisatie en chirurgie een vergelijkbaar overlevingsvoordeel</span> tegenover alleen ondersteunende zorg, met een lagere 1-jaarsmortaliteit (HR <b>0,56</b> na embolisatie en 0,52 na chirurgie) en ongeveer 2 maanden winst; de 1-jaarsmortaliteit over de hele groep was 84% (Nimitrungtawee et al., BMC Cancer 2024). Een meta-analyse van 8 retrospectieve studies (556 patiënten) vond na embolisatie met uitgestelde resectie minder bloedverlies en transfusie dan na spoedresectie, zonder verschil in complicaties, mortaliteit en 1- tot 3-jaarsoverleving, en een lagere 5-jaarsoverleving na spoedresectie (HR 1,52; p=0,005) (Wang et al., Front Oncol 2022).',
     'Ruptured hepatocellular carcinoma, treatments compared: in a retrospective study (186 patients, weighted with IPTW) <span class="irplus">embolisation and surgery gave a comparable survival benefit</span> over best supportive care alone, with lower 1-year mortality (HR <b>0.56</b> after embolisation and 0.52 after surgery) and a gain of about 2 months; 1-year mortality across the cohort was 84% (Nimitrungtawee et al., BMC Cancer 2024). A meta-analysis of 8 retrospective studies (556 patients) found less blood loss and transfusion after embolisation with staged resection than after emergency resection, with no difference in complications, mortality and 1- to 3-year survival, and lower 5-year survival after emergency resection (HR 1.52; p=0.005) (Wang et al., Front Oncol 2022).'),
    # 6. carotid blowout
    ('Bloedend gevorderd longcarcinoom met massieve hemoptoë', 'Bleeding advanced lung cancer with massive haemoptysis',
     'Carotid-blowoutsyndroom na bestraling van hoofd-halskanker (systematische review, 39 artikelen, 917 patiënten): embolisatie en stent waren de meest gebruikte behandelingen; 30-daagse, 1-jaars- en 2-jaarsoverleving <b>85,2%</b>, 48,9% en 37,0%. Nabloeding was het hoogst na een stent (35,6%) en het laagst na bypasschirurgie bij geselecteerde patiënten (1,4%) (Zhu et al., Radiother Oncol 2024). In een prospectieve, niet-gerandomiseerde vergelijking bij 59 patiënten met laag-cervicale tumoren gaf reconstructie met een stentgraft tegen occlusie van de arterie geen significant verschil in nabloeding (46% versus 32%; p=0,27) of neurologische complicaties (14% versus 16%; p=0,84) (Yu et al., Eur J Vasc Endovasc Surg 2024).',
     'Carotid blowout syndrome after radiotherapy for head and neck cancer (systematic review, 39 articles, 917 patients): embolisation and stenting were the most used treatments; 30-day, 1-year and 2-year survival <b>85.2%</b>, 48.9% and 37.0%. Rebleeding was highest after a stent (35.6%) and lowest after bypass surgery in selected patients (1.4%) (Zhu et al., Radiother Oncol 2024). In a prospective, non-randomised comparison of 59 patients with lower neck tumours, reconstruction with a stent graft versus arterial occlusion showed no significant difference in rebleeding (46% versus 32%; p=0.27) or neurological complications (14% versus 16%; p=0.84) (Yu et al., Eur J Vasc Endovasc Surg 2024).'),
]

# ---------------------------------------------------------------- gezien.json
# Open gelaten: horen bij een andere kaart (die ze ook als kandidaat heeft) of moeten daar beoordeeld worden.
OPEN_GELATEN = {
    '10.1097/brs.0000000000005635',     # preoperatieve embolisatie wervel: wervel-embolisatie
    '10.1016/j.spinee.2024.12.032',     # idem
    '10.1007/s00586-023-07898-9',       # idem
    '10.3340/jkns.2022.0204',           # idem
    '10.1016/j.eururo.2026.07.002',     # nierbiopsie: hoort bij kaart biopsie
    '10.1007/s00261-026-05859-6',       # bijnierreview: adrenal-ablatie
    '10.1016/j.clinimag.2026.110994',   # histotripsie-complicaties: kaart histotripsie
    '10.1016/j.jvir.2023.03.001',       # kostenonderzoek IR: lymfe-interventies (kandidaat daar)
    '10.1016/j.jvir.2022.04.032',       # PTBD-bloeding: effusie-drainage (kandidaat daar)
    '10.5173/ceju.2022.125',            # cryoablatie nier: rcc-ablatie
}
BESLUITEN = {
 '10.1016/j.surge.2024.09.009': ('opgenomen', 'meta-analyse 7 retrospectieve studies, embolisatie bij bloedend maagcarcinoom: technisch 94,9%, klinisch 72%, nabloeding 11%, 30-daagse mortaliteit 26,4%; eerste tumorspecifieke gepoolde GI-data op de pagina; latest en nieuwe resultaatregel'),
 '10.1186/s12885-024-12829-y': ('opgenomen', 'retrospectief met IPTW (186), geruptureerd HCC: embolisatie en chirurgie vergelijkbaar beter dan ondersteunende zorg (HR 0,56 en 0,52); vergelijkend, ontbrak; latest en resultaatregel'),
 '10.3389/fonc.2022.973857': ('opgenomen', 'meta-analyse 8 retrospectieve studies (556), geruptureerd HCC: embolisatie met uitgestelde resectie tegen spoedresectie, 5-jaarsoverleving beter (HR 1,52; p=0,005); latest en resultaatregel'),
 '10.1007/s00261-022-03502-8': ('opgenomen', 'meta-analyse 9 studies (237) embolisatie niercelcarcinoom: hematurie verbeterd bij 95% van 60 behandelde patienten; vult het gat in lim (geen dataset niertumorbloeding); latest, resultaatregel en lim bijgewerkt'),
 '10.1016/j.radonc.2024.110502': ('opgenomen', 'systematische review 39 artikelen (917) carotid-blowoutsyndroom na bestraling hoofd-halskanker; tumorgerelateerde bloeding die op de pagina ontbrak; latest, resultaatregel en crit'),
 '10.1016/j.ejvs.2023.12.036': ('opgenomen', 'prospectief vergelijkend (59) stentgraft tegen arteriele occlusie bij carotid blowout: nabloeding 46% tegen 32% (p=0,27); enige vergelijking van endovasculaire strategieen; latest en resultaatregel'),
 '10.1002/hed.27875': ('gezien_archief', 'systematische review (182) plus retrospectief cohort (51) bloeding na bestraling HNSCC, prognostisch (mediane overleving 2,2 maanden); de grotere review van Zhu et al. (Radiother Oncol 2024, 917) op de pagina laat het beter zien'),
 '10.1055/a-2495-2813': ('gezien_archief', 'kosten-utiliteitsmodel TC-325 tegen standaard endoscopie bij maligne bovenste GI-bloeding (VK); endoscopisch alternatief, het RCT-bewijs staat al op de pagina via Saeed et al. (Dig Dis Sci 2024)'),
 '10.1055/a-1906-4769': ('gezien_archief', 'RCT (59) TC-325 tegen beste klinische zorg bij maligne bovenste GI-bloeding: geen verschil in 30-daagse mortaliteit of nabloeding; endoscopisch alternatief, de meta-analyse van vier RCT\'s (Saeed et al., Dig Dis Sci 2024) op de pagina geeft het RCT-beeld'),
 '10.3390/jpm13121649': ('gezien_archief', 'proportionele meta-analyse massieve hemoptoe (30 studies, 2467), niet tumorspecifiek; BAE in het algemeen staat beter op de pagina via Tao et al. (6032) en Sethi et al. (CVIR 2026)'),
 '10.3389/fonc.2023.1110917': ('gezien_archief', 'prospectief eenarmig (43) DEB-BACE bij refractair NSCLC, hemoptoe gecontroleerd bij 12; bloeding geen primaire indicatie, DEB-BACE bij hemoptoe staat er met Liu et al. (Biomol Biomed 2025, 144)'),
 '10.21037/cco-22-102': ('gezien_archief', 'systematische review palliatieve interventies gevorderd maagcarcinoom (66 studies), geen getallen voor embolisatie in het abstract; Hall et al. (Surgeon 2024) op de pagina geeft de gepoolde cijfers'),
 '10.1186/s42155-024-00458-2': ('afgewezen', 'geen oncologie: rectale arterie-embolisatie bij hemorroiden'),
 '10.1016/j.jceh.2024.101404': ('afgewezen', 'buiten IR: SBRT bij HCC met portatrombose'),
 '10.3389/fcvm.2024.1506143': ('afgewezen', 'geen oncologie-interventie: katheterablatie bij atriumfibrilleren'),
 '10.1016/j.colsurfb.2024.114323': ('afgewezen', 'diermodel, geen oncologie: microcapsule bij longembolie'),
 '10.1136/bcr-2023-258641': ('afgewezen', 'case report: juveniel nasofaryngeaal angiofibroom'),
 '10.4081/aiua.2023.12018': ('afgewezen', 'geen kaart: preoperatieve nierarterie-embolisatie voor nefrectomie (geen tumorbloeding); bovendien onduidelijke effectmaat (SMD in mL)'),
 '10.1038/s41391-023-00698-8': ('afgewezen', 'geen kaart: focale therapie prostaatcarcinoom, functionele uitkomsten (narratieve review)'),
 '10.1002/hed.27318': ('afgewezen', 'geen kaart: preoperatieve embolisatie glomus caroticum (benigne paraganglioom)'),
 '10.1016/j.jocn.2023.05.015': ('afgewezen', 'buiten IR: LMWH bij DVT voor wervelchirurgie'),
 '10.3390/jpm13111581': ('afgewezen', 'zwak bewijs: retrospectieve serie van 16 patienten, NBCA-lipiodol bij geruptureerd HCC'),
 '10.1016/s2468-1253(22)00087-5': ('afgewezen', 'geen oncologie: variceale embolisatie bij TIPS'),
 '10.3310/zdeg6110': ('afgewezen', 'geen oncologie: myomen (FEMME)'),
 '10.1055/a-1640-2830': ('afgewezen', 'geen oncologie: narratief overzicht ulcuslijden en H. pylori'),
 '10.21037/tau-22-189': ('afgewezen', 'zwak bewijs: serie van 8 patienten, DEB-PACE bij prostaatcarcinoom'),
 '10.1155/2022/2471039': ('afgewezen', 'geen getallen: abstract zonder uitkomstcijfers, opzet onduidelijk (willekeurige selectie en tumormarkers)'),
 '10.1016/j.radcr.2022.07.010': ('afgewezen', 'case report: twee patienten met glomus caroticum'),
 '10.17116/hirurgia2022031101': ('afgewezen', 'geen getallen: narratief overzicht bloedend maagcarcinoom (Russisch)'),
 '10.17116/hirurgia2022061102': ('afgewezen', 'dubbel en geen getallen: tweede publicatie van hetzelfde Russische overzicht'),
}


def main():
    titels = {}
    for j in range(2020, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            if (it.get('doi') or '').lower() in BESLUITEN:
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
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

    for anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal]['results']
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'results/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    # bestaande publicaties op de pagina, nagekeken in data/bronnen/abstracts.json: geen groottecriterium
    for u in ['link.springer.com/article/10.1186/s13017-019-0223-8', 'link.springer.com/article/10.1007/s11604-020-01051-y',
              'link.springer.com/article/10.1186/s42155-023-00360-3', 'doi.org/10.1111/liv.70332',
              'doi.org/10.21037/jgo-2025-1-1083', 'doi.org/10.1016/j.cllc.2024.11.008', 'doi.org/10.5152/tud.2023.22224']:
        pc['pubs'].setdefault(u, {'geen': True, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'open gelaten:', len(OPEN_GELATEN))


if __name__ == '__main__':
    main()
