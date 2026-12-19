#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 6 (run 2): 60 grensgevallen uit data/archief/grens.json,
# "sterke opzet maar geen kaart op regels", nieuwste eerst (2021 en 2020), na aftrek van gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is; items die al in gezien.json staan (doi of pmid)
# worden overgeslagen. Kaartteksten worden alleen gewijzigd als de oude tekst nog letterlijk zo staat.
# Alle getallen komen letterlijk uit het abstract in data/archief/grens.json / screening/JJJJ.json.
# Geen wijzigingen aan kaarttekst van hcc-tace, hcc-ablatie, sarcoom-lokaal, leverperfusie en cca-ablatie.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
VERBODEN = {'hcc-tace', 'hcc-ablatie', 'sarcoom-lokaal', 'leverperfusie', 'cca-ablatie'}


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart='gastrostomie', lijst='latest',
         titel='A randomized, controlled trial of the efficacy of percutaneous transesophageal gastro-tubing (PTEG) as palliative care for patients with malignant bowel obstruction: the JIVROSG0805 trial',
         venue='Supportive Care in Cancer · 2020', url='https://doi.org/10.1007/s00520-019-05066-8', sk=202001,
         score={'d': 'rct', 'n': 40, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde trial (JIVROSG0805, inclusie oktober 2009 tot januari 2015) bij 40 patiënten met maligne darmobstructie zonder chirurgische optie en een Palliative Prognostic Index onder 6: percutane transoesofageale gastrostomie (PTEG, 21) tegen een neusmaagsonde (19). Primair eindpunt was de oppervlakte onder de curve van de symptoomscore (0 slechtst, 10 geen klachten) over 2 weken. <b>Resultaten:</b> gemiddelde oppervlakte onder de curve 149,6 (95% BI 120,3 tot 178,8) na PTEG tegen 44,9 (95% BI 16,4 tot 73,5) met neusmaagsonde (p&lt;0,0001); kwaliteit van leven volgens EQ-5D en SF-8 hoger na PTEG (p=0,0036 en p=0,0020). Geen verschil in overleving en geen ernstige bijwerkingen. <b>Kanttekening:</b> klein en open, met trage inclusie. Het abstract schrijft de hogere oppervlakte in één zin toe aan de neusmaagsondegroep; de getallen, de schaal en de conclusie van de auteurs wijzen op minder klachten na PTEG.',
         en='<b>Design:</b> randomised trial (JIVROSG0805, enrolment October 2009 to January 2015) in 40 patients with malignant bowel obstruction without a surgical option and a Palliative Prognostic Index below 6: percutaneous transesophageal gastro-tubing (PTEG, 21) versus a nasogastric tube (19). The primary endpoint was the area under the curve of the symptom score (0 worst, 10 no symptoms) over 2 weeks. <b>Results:</b> mean area under the curve 149.6 (95% CI 120.3 to 178.8) after PTEG versus 44.9 (95% CI 16.4 to 73.5) with a nasogastric tube (p&lt;0.0001); quality of life by EQ-5D and SF-8 higher after PTEG (p=0.0036 and p=0.0020). No difference in survival and no serious adverse events. <b>Caveat:</b> small and open-label, with slow accrual. One sentence of the abstract attributes the higher area to the nasogastric group; the numbers, the scale and the authors\' conclusion point to fewer symptoms after PTEG.',
         pop={'geen': True, 'bewijs': ['The subjects were patients with malignant bowel obstruction with no prospect of improvement, for whom surgery was not indicated and with a Palliative Prognostic Index of < 6.'], 'door': DOOR}),
    dict(kaart='bot-consolidatie', lijst='latest',
         titel='Augmented versus non-augmented percutaneous cementoplasty for the treatment of metastatic impending fractures of proximal femur: A systematic review',
         venue='Injury · 2020', url='https://doi.org/10.1016/j.injury.2020.02.045', sk=202001,
         score={'d': 'meta', 'n': 343, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review van 12 klinische studies (343 patiënten) naar percutane cementoplastiek met fixatiemateriaal (geaugmenteerd) en zonder, bij dreigende pathologische fracturen van het proximale femur door metastasen; primair eindpunt de pijnvermindering op de VAS. <b>Resultaten:</b> geen verschil op enige uitkomst: VAS-daling 4,6 ± 1,7 na cement alleen en 4,3 ± 2,5 met augmentatie (p=0,41); latere fractuur 7% tegen 5% (p=0,4); proceduretijd 57,9 tegen 56,5 minuten (p=0,58); cementlekkage in heupgewricht of weke delen 5% tegen 8% (p=0,16). Majeure systemische complicaties alleen na augmentatie (6 patiënten, 4%), alle met succes behandeld. <b>Kanttekening:</b> kleine studies, waarvan de groepen grotendeels uit verschillende studies zijn gepoold, zodat selectie (augmentatie bij grotere of minder stabiele laesies) het beeld kan vertekenen. De auteurs adviseren de keuze per patiënt te maken naar grootte en ligging van de laesie.',
         en='<b>Design:</b> systematic review of 12 clinical studies (343 patients) on percutaneous cementoplasty with (augmented) and without fixation hardware for impending pathological fractures of the proximal femur from metastases; primary endpoint pain relief on the VAS. <b>Results:</b> no difference in any outcome: VAS reduction 4.6 ± 1.7 with cement alone and 4.3 ± 2.5 with augmentation (p=0.41); subsequent fracture 7% versus 5% (p=0.4); procedure time 57.9 versus 56.5 minutes (p=0.58); cement leakage into the hip joint or soft tissues 5% versus 8% (p=0.16). Major systemic complications only after augmentation (6 patients, 4%), all treated successfully. <b>Caveat:</b> small studies whose groups were largely pooled from different studies, so selection (augmentation for larger or less stable lesions) may bias the picture. The authors advise an individual choice based on lesion size and location.',
         pop={'geen': True, 'bewijs': ['Studies relevant to cementoplasty of the proximal femur were included.'], 'door': DOOR}),
    dict(kaart='long-ablatie', lijst='latest',
         titel='Sublobar resection compared with stereotactic body radiation therapy and ablation for early stage non-small cell lung cancer: A National Cancer Database study',
         venue='The Journal of Thoracic and Cardiovascular Surgery · 2020', url='https://doi.org/10.1016/j.jtcvs.2019.11.132', sk=202001,
         score={'d': 'retro', 'n': 53973, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse van de National Cancer Database (2004 tot 2014) bij klinisch stadium I NSCLC (T1-T2aN0M0) met sublobaire resectie (30.451), SBRT (22.134) of ablatie (1388) als enige behandeling, met propensity score matching (1062 ablatie tegen 1984 sublobaire resectie; 9967 tegen 9967 voor SBRT). <b>Resultaten:</b> relatieve 5-jaarsoverleving 71% na sublobaire resectie, 46% na SBRT en 37% na ablatie. Na matching kortere overleving na ablatie (HR 1,906; 95% BI 1,730 tot 2,101; p&lt;0,001) en na SBRT (HR 1,559; 95% BI 1,497 tot 1,623; p&lt;0,001) dan na sublobaire resectie, ook bij tumoren van 2 cm of kleiner. <b>Kanttekening:</b> ongunstig voor ablatie en de grootste afzonderlijke vergelijking met sublobaire resectie, maar registerdata: operabiliteit, longfunctie, ablatietechniek en lokale controle ontbreken, zodat ongemeten confounding (ablatie bij inoperabele patiënten) een groot deel van het verschil kan verklaren. De auteurs noemen hun resultaten zelf voorlopig.',
         en='<b>Design:</b> retrospective National Cancer Database analysis (2004 to 2014) of clinical stage I NSCLC (T1-T2aN0M0) treated with sublobar resection (30,451), SBRT (22,134) or ablation (1388) as sole treatment, with propensity score matching (1062 ablation versus 1984 sublobar resection; 9967 versus 9967 for SBRT). <b>Results:</b> 5-year relative survival 71% after sublobar resection, 46% after SBRT and 37% after ablation. After matching, shorter survival after ablation (HR 1.906; 95% CI 1.730 to 2.101; p&lt;0.001) and after SBRT (HR 1.559; 95% CI 1.497 to 1.623; p&lt;0.001) than after sublobar resection, also in tumours of 2 cm or smaller. <b>Caveat:</b> unfavourable for ablation and the largest single comparison with sublobar resection, but registry data: operability, lung function, ablation technique and local control are missing, so unmeasured confounding (ablation in inoperable patients) may explain much of the difference. The authors themselves call their results preliminary.',
         vgl_nl='Stadium I NSCLC (National Cancer Database, gematcht): kortere overleving na ablatie dan na sublobaire resectie (HR 1,906), ook bij tumoren van 2 cm of kleiner.',
         vgl_en='Stage I NSCLC (National Cancer Database, matched): shorter survival after ablation than after sublobar resection (HR 1.906), also in tumours of 2 cm or smaller.',
         pop={'geen': True, 'bewijs': ['Patients with clinical stage I (T1-T2aN0M0) NSCLC from 2004 to 2014 who were treated with SLR, SBRT, or ablation as the sole treatment were identified from the National Cancer Database.'], 'door': DOOR}),
    dict(kaart='cca-biliair', lijst='latest',
         titel='Endoscopic Versus Percutaneous Preoperative Biliary Drainage in Patients With Klatskin Tumor Undergoing Curative Surgery: A Systematic Review and Meta-Analysis of Short-Term and Long-Term Outcomes',
         venue='Surgical Innovation · 2020', url='https://doi.org/10.1177/1553350620911291', sk=202001,
         score={'d': 'meta', 'n': 1436, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 9 observationele studies (1436 patiënten) naar preoperatieve endoscopische (EBD) tegen percutane galwegdrainage (PBD) bij perihilair cholangiocarcinoom (klatskintumor) vóór curatieve resectie; risico op bias volgens de Newcastle-Ottawa-schaal. <b>Resultaten:</b> na endoscopische drainage meer procedurecomplicaties (OR 2,24; p=0,001), conversie naar een andere drainagemethode (OR 11,16; p&lt;0,00001), cholangitis (OR 4,58; p&lt;0,0001) en pancreatitis (OR 8,90; p=0,009); geen verschil in technisch succes (OR 0,79; p=0,50), 30-dagenmortaliteit (OR 0,61; p=0,16) of majeure postoperatieve complicaties (OR 0,60; p=0,06). Op lange termijn na endoscopische drainage minder entmetastasen (OR 0,46; p=0,0004) en recidief na 5 jaar (OR 0,72; p=0,010) en een betere 5-jaarsoverleving (OR 1,62; p=0,001). <b>Kanttekening:</b> alleen observationele studies; de percutane groep had vaker een hogere Bismuth-Corlette-klasse en verder gevorderde tumoren, zodat de langetermijnverschillen door indicatie kunnen komen, zoals de auteurs zelf schrijven. De gerandomiseerde DRAINAGE-trial (Lancet Gastroenterol Hepatol 2018) op deze pagina weegt zwaarder.',
         en='<b>Design:</b> systematic review and meta-analysis of 9 observational studies (1436 patients) of preoperative endoscopic (EBD) versus percutaneous biliary drainage (PBD) in perihilar cholangiocarcinoma (Klatskin tumour) before curative resection; risk of bias by the Newcastle-Ottawa Scale. <b>Results:</b> after endoscopic drainage more procedure-related complications (OR 2.24; p=0.001), conversion to another drainage method (OR 11.16; p&lt;0.00001), cholangitis (OR 4.58; p&lt;0.0001) and pancreatitis (OR 8.90; p=0.009); no difference in technical success (OR 0.79; p=0.50), 30-day mortality (OR 0.61; p=0.16) or major postoperative complications (OR 0.60; p=0.06). In the long term, after endoscopic drainage less seeding metastasis (OR 0.46; p=0.0004) and 5-year recurrence (OR 0.72; p=0.010) and better 5-year survival (OR 1.62; p=0.001). <b>Caveat:</b> observational studies only; the percutaneous group more often had a higher Bismuth-Corlette class and more advanced tumours, so the long-term differences may reflect indication, as the authors themselves state. The randomised DRAINAGE trial (Lancet Gastroenterol Hepatol 2018) on this page carries more weight.',
         pop={'geen': True, 'bewijs': ['We conducted a search of electronic information sources to identify all studies comparing EBD and PBD in patients with Klatskin tumor undergoing curative surgery.'], 'door': DOOR}),
    dict(kaart='pve', lijst='latest',
         titel='Contralateral Liver Hypertrophy and Oncological Outcome Following Radioembolization with 90Y-Microspheres: A Systematic Review',
         venue='Cancers · 2020', url='https://doi.org/10.3390/cancers12020294', sk=202002,
         score={'d': 'meta', 'n': 602, 't': 'C'},
         nl='<b>Opzet:</b> systematische review van 16 studies (602 patiënten, gepubliceerd 2008 tot 2020) naar contralaterale leverhypertrofie en oncologische uitkomst na unilaterale radio-embolisatie met 90Y-microsferen. <b>Resultaten:</b> mediane kinetische groei van de contralaterale leverkwab 0,7% per week, licht afnemend in de tijd; lokale tumorcontrole 84%; resectie na radio-embolisatie bij 109 van 362 patiënten (30%). <b>Kanttekening:</b> kleine, niet-vergelijkende series zonder directe vergelijking met PVE. De auteurs achten radio-embolisatie vóór grote hepatectomie veilig met een veelbelovende oncologische uitkomst, maar vinden gecontroleerde trials nodig.',
         en='<b>Design:</b> systematic review of 16 studies (602 patients, published 2008 to 2020) on contralateral liver hypertrophy and oncological outcome after unilateral radioembolisation with 90Y microspheres. <b>Results:</b> median kinetic growth rate of the contralateral lobe 0.7% per week, declining slightly over time; local tumour control 84%; resection after radioembolisation in 109 of 362 patients (30%). <b>Caveat:</b> small, non-comparative series without a direct comparison with PVE. The authors consider radioembolisation before major hepatectomy safe with a promising oncological outcome, but call for controlled trials.',
         pop={'geen': True, 'bewijs': ['The aim of the present systematic review was to summarize the evidence of contralateral liver hypertrophy and oncological outcome following unilateral treatment with radioembolization.'], 'door': DOOR}),
]

AFKORTINGEN = {'Injury': 'Injury', 'Surgical Innovation': 'Surg Innov', 'Cancers': 'Cancers'}

# Tekstwijzigingen op lijstvelden: (kaart, veld, index, oud_nl, nieuw_nl, oud_en, nieuw_en)
TEKST = [
    ('gastrostomie', 'results', 9,
     'Symptoomverlichting is de sterkste uitkomst: verlichting van misselijkheid en braken bij <b>77 tot 92%</b>, consistent over de radiologische, endoscopische en transoesofageale route. In een transoesofageale serie daalde de prevalentie van misselijkheid van 87,2% naar 8,5% en van braken naar 4,3%.',
     'Symptoomverlichting is de sterkste uitkomst: verlichting van misselijkheid en braken bij <b>77 tot 92%</b>, consistent over de radiologische, endoscopische en transoesofageale route. In een transoesofageale serie daalde de prevalentie van misselijkheid van 87,2% naar 8,5% en van braken naar 4,3%. In een gerandomiseerde trial (40 patiënten) gaf PTEG minder klachten en een betere kwaliteit van leven dan een neusmaagsonde (EQ-5D p=0,0036; Support Care Cancer 2020).',
     'Symptom relief is the strongest outcome: relief of nausea and vomiting in <b>77 to 92%</b>, consistent across the radiological, endoscopic and transoesophageal routes. In one transoesophageal series the prevalence of nausea fell from 87.2% to 8.5% and of vomiting to 4.3%.',
     'Symptom relief is the strongest outcome: relief of nausea and vomiting in <b>77 to 92%</b>, consistent across the radiological, endoscopic and transoesophageal routes. In one transoesophageal series the prevalence of nausea fell from 87.2% to 8.5% and of vomiting to 4.3%. In a randomised trial (40 patients) PTEG gave fewer symptoms and better quality of life than a nasogastric tube (EQ-5D p=0.0036; Support Care Cancer 2020).'),
    ('bot-consolidatie', 'results', 8,
     'Cement met of zonder fixatie, proximaal femur (40 patiënten, prospectief, niet gerandomiseerd): goede tot uitstekende pijnverlichting bij <b>89% met fixatie</b> tegen 57% met cement alleen (p=0,034) (Tian et al., Cardiovasc Intervent Radiol 2015).',
     'Cement met of zonder fixatie, proximaal femur (40 patiënten, prospectief, niet gerandomiseerd): goede tot uitstekende pijnverlichting bij <b>89% met fixatie</b> tegen 57% met cement alleen (p=0,034) (Tian et al., Cardiovasc Intervent Radiol 2015). Een systematische review (12 studies, 343 patiënten) vond daarentegen geen verschil in pijnvermindering (p=0,41) of latere fracturen (7% zonder en 5% met fixatie; p=0,4), wel majeure systemische complicaties bij 4% na augmentatie (Injury 2020).',
     'Cement with or without fixation, proximal femur (40 patients, prospective, not randomised): good to excellent pain relief in <b>89% with fixation</b> versus 57% with cement alone (p=0.034) (Tian et al., Cardiovasc Intervent Radiol 2015).',
     'Cement with or without fixation, proximal femur (40 patients, prospective, not randomised): good to excellent pain relief in <b>89% with fixation</b> versus 57% with cement alone (p=0.034) (Tian et al., Cardiovasc Intervent Radiol 2015). A systematic review (12 studies, 343 patients), by contrast, found no difference in pain relief (p=0.41) or subsequent fractures (7% without and 5% with fixation; p=0.4), but major systemic complications in 4% after augmentation (Injury 2020).'),
    ('bot-consolidatie', 'crit', 2,
     '<b>Cement alleen</b> vooral in spongieus bot onder drukbelasting, zoals het acetabulumdak en het sacrum; bij torsie- en buigkrachten, zoals in de femurhals en lange pijpbeenderen, schroeven of andere interne versterking toevoegen (Tian et al., Cardiovasc Intervent Radiol 2015).',
     '<b>Cement alleen</b> vooral in spongieus bot onder drukbelasting, zoals het acetabulumdak en het sacrum; bij torsie- en buigkrachten, zoals in de femurhals en lange pijpbeenderen, schroeven of andere interne versterking overwegen. Of dat bij het proximale femur meer oplevert dan cement alleen, is niet eenduidig (Tian et al., Cardiovasc Intervent Radiol 2015; Injury 2020).',
     '<b>Cement alone</b> mainly in cancellous bone under compression, such as the acetabular roof and the sacrum; under torsional and bending forces, such as in the femoral neck and long bones, add screws or other internal reinforcement (Tian et al., Cardiovasc Intervent Radiol 2015).',
     '<b>Cement alone</b> mainly in cancellous bone under compression, such as the acetabular roof and the sacrum; under torsional and bending forces, such as in the femoral neck and long bones, consider screws or other internal reinforcement. Whether this adds to cement alone in the proximal femur is not clear-cut (Tian et al., Cardiovasc Intervent Radiol 2015; Injury 2020).'),
    ('cca-biliair', 'lim', 2,
     'Percutane drainage kent een externe drain-fase, met risico op verplaatsing, infectie en ongemak.',
     'Percutane drainage kent een externe drain-fase, met risico op verplaatsing, infectie en ongemak. Vóór resectie van perihilair CCA ging percutane drainage in observationele studies samen met meer entmetastasen dan endoscopische drainage (OR 0,46 voor endoscopisch; Surg Innov 2020).',
     'Percutaneous drainage involves an external drain phase, with risk of displacement, infection and discomfort.',
     'Percutaneous drainage involves an external drain phase, with risk of displacement, infection and discomfort. Before resection of perihilar CCA, percutaneous drainage was associated in observational studies with more seeding metastasis than endoscopic drainage (OR 0.46 for endoscopic; Surg Innov 2020).'),
]

# Tekstwijzigingen in vgl_sam (dict per paar): (kaart, sleutel, oud_nl, nieuw_nl, oud_en, nieuw_en)
VGL_SAM = [
    ('long-ablatie', 'ablatie|chirurgie',
     'de andere een slechtere overleving en meer lokaal recidief tegenover sublobaire resectie (25,4% tegen 5,0%; Li et al. 2022). ',
     'de andere een slechtere overleving en meer lokaal recidief tegenover sublobaire resectie (25,4% tegen 5,0%; Li et al. 2022). Ook in de National Cancer Database was de overleving na ablatie korter dan na sublobaire resectie, na matching en bij tumoren tot 2 cm (HR 1,906; J Thorac Cardiovasc Surg 2020), zonder gegevens over operabiliteit. ',
     'the other worse survival and more local recurrence versus sublobar resection (25.4% versus 5.0%; Li et al. 2022). ',
     'the other worse survival and more local recurrence versus sublobar resection (25.4% versus 5.0%; Li et al. 2022). In the National Cancer Database, too, survival after ablation was shorter than after sublobar resection, after matching and in tumours up to 2 cm (HR 1.906; J Thorac Cardiovasc Surg 2020), without data on operability. '),
]

RJ = 'buiten IR: radiojodium'
RT = 'buiten IR: radiotherapie'
CRLM_TACE = 'geen kaart: TACE bij colorectale levermetastasen'
# doi -> (pmid, kaart, besluit, reden); titels komen uit data/archief/grens.json
BESLUITEN = {
 '10.1002/hed.26594': ('33470031', None, 'afgewezen', RJ),
 '10.1080/02656736.2021.1937714': (None, None, 'afgewezen', 'buiten IR: hyperthermie bij inductiechemotherapie'),
 '10.1007/s10147-020-01847-y': ('33387088', 'prostaat-ablatie', 'gezien_archief', 'meta-analyse van 56 overwegend niet-vergelijkende studies (7383) met gepoolde proporties per techniek (cryoablatie, HIFU, IRE, VTP); de nieuwere meta-analyse focale therapie tegen prostatectomie (Int Urol Nephrol 2026) en de review naar focale IRE (Transl Androl Urol 2025) op de pagina laten dit beter zien'),
 '10.7759/cureus.12937': ('33643743', None, 'afgewezen', RJ),
 '10.1001/jamaoto.2021.0288': ('33792650', None, 'afgewezen', RJ),
 '10.1093/bjs/znaa155': ('33611431', None, 'afgewezen', CRLM_TACE + ' (RCT tweede lijn, 168 patienten: cTACE plus chemotherapie tegen chemotherapie, PFS 6,7 tegen 3,8 maanden, OS niet verschillend)'),
 '10.1080/02656736.2021.1973584': (None, None, 'afgewezen', 'buiten IR: hyperthermie bij chemoradiatie van cervixcarcinoom'),
 '10.1016/j.jvir.2021.03.116': (None, 'rcc-ablatie', 'afgewezen', 'geen getallen: congresabstract zonder tekst'),
 '10.14309/ctg.0000000000000286': ('33443944', None, 'afgewezen', 'buiten IR: prognostische scores bij sorafenib'),
 '10.1080/17434440.2021.1864323': ('33307870', 'thyroid-ablatie', 'afgewezen', 'geen getallen: systematische review van 5 studies naar laserablatie van halskliermetastasen zonder gepoolde getallen in het abstract; de pagina heeft vergelijkende studies (Int J Hyperthermia 2025)'),
 '10.1016/j.jvir.2021.08.011': (None, 'crc-tare', 'afgewezen', 'geen getallen: commentaar'),
 '10.1007/s00330-020-07253-2': ('32960329', None, 'afgewezen', CRLM_TACE + ' (kleine RCT DSM-TACE tegen cTACE, 50 patienten)'),
 '10.1016/j.dld.2021.03.023': ('33896751', None, 'afgewezen', 'geen kaart: transarteriële infusiechemotherapie en embolisatie bij carcinoom van de gastro-oesofageale overgang met levermetastasen'),
 '10.1007/s00330-021-07837-6': ('33786656', None, 'afgewezen', 'geen kaart: beeldvormende responsbeoordeling (LI-RADS treatment response) na locoregionale therapie'),
 '10.1016/s1470-2045(20)30753-1': ('33794207', None, 'afgewezen', RT + ' (brachytherapie cervixcarcinoom)'),
 '10.1007/s10143-020-01292-5': ('32318920', None, 'afgewezen', RT + ' (radiochirurgie paragangliomen)'),
 '10.1245/s10434-020-09107-z': ('32920723', None, 'afgewezen', 'buiten IR: voorspelmodel chirurgie bij atypische borstlaesies'),
 '10.1155/2021/6642971': ('33708253', None, 'afgewezen', RJ),
 '10.1016/j.jvir.2021.02.025': ('33811997', 'long-ablatie', 'gezien_archief', 'National Cancer Database, propensity-gematcht (817 thermale ablatie tegen 4085 SBRT): overleving vergelijkbaar (HR 1,07), alleen bij niet-kleincellige NET langer na ablatie (verkennende subgroep); dezelfde database en vraag als Uhlig et al. (Radiology 2018) op de pagina'),
 '10.1016/j.wneu.2021.04.075': ('33905910', None, 'afgewezen', 'geen kaart: stereotactische thalamotomie bij kankerpijn (neurochirurgisch)'),
 '10.1038/s41443-020-00357-9': ('32999435', 'prostaat-ablatie', 'afgewezen', 'geen getallen: systematische review erectiele functie na focale therapie zonder gepoolde getallen'),
 '10.1080/17474124.2021.1869937': ('33356652', None, 'afgewezen', 'geen kaart: thermale ablatie van levermetastasen van pancreascarcinoom (retrospectief, PSM, 104 patienten)'),
 '10.3389/fendo.2020.603432': ('33716951', None, 'afgewezen', RJ),
 '10.1111/papr.12991': ('33350042', None, 'afgewezen', 'geen kaart: percutane cervicale cordotomie bij kankerpijn'),
 '10.1016/j.urology.2020.09.036': ('33031842', None, 'afgewezen', 'buiten IR: ureteroscopische behandeling van urotheelcarcinoom van de hoge urinewegen'),
 '10.1016/j.clcc.2020.10.001': ('33223477', None, 'afgewezen', 'buiten IR: systemische therapie (bevacizumab)'),
 '10.1007/s11912-021-01057-3': ('33864144', 'ire-pancreas', 'afgewezen', 'geen getallen: narratief overzicht percutane behandelingen bij LAPC'),
 '10.1038/s41391-020-0244-0': ('32636487', 'prostaat-ablatie', 'gezien_archief', 'prospectief register, één centrum, 83 mannen na partiële cryoablatie: in-field persisterende ziekte bij 7,1% op de biopsie na 6 maanden; klein en kort, de pagina toont oncologische uitkomsten van focale cryotherapie en HIFU op grotere schaal (Eur Urol 2026)'),
 '10.3171/2020.1.jns19788': ('32217797', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van intracraniële meningeomen'),
 '10.1007/s00256-020-03616-4': ('32965551', 'biopsie', 'afgewezen', 'geen klinische uitkomst: kwaliteitsproces radiologie-pathologiecorrelatie bij bot- en wekedelentumoren'),
 '10.1109/tbme.2021.3075772': ('33905320', 'crc-ire', 'afgewezen', 'geen klinische uitkomst: numerieke behandelplanning van IRE (modelstudie)'),
 '10.1007/s00259-021-05188-4': ('33443618', 'hcc-tare', 'afgewezen', 'geen klinische uitkomst: PET/CT-beeldvorming en dosimetrie na Y-90 (techniek)'),
 '10.1016/j.jss.2020.10.027': ('33278792', None, 'afgewezen', 'geen kaart: interstitiële laserthermotherapie bij LAPC (fase 2a, 15 patienten)'),
 '10.1177/20503121211005229': ('33854776', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van glomus caroticum-tumoren'),
 '10.3390/jcm10061305': ('33810058', None, 'afgewezen', 'geen kaart: elektrochemotherapie bij lokaal gevorderd pancreascarcinoom (fase I/II, 25 patienten)'),
 '10.20524/aog.2021.0574': ('33654350', 'net-embolisatie', 'afgewezen', 'geen getallen: narratief overzicht behandeling van NET-levermetastasen'),
 '10.1016/j.jhepr.2020.100215': ('33392490', None, 'afgewezen', 'buiten IR: systemische therapie (ramucirumab)'),
 '10.3390/cancers13071622': ('33915692', 'ect', 'gezien_archief', 'prospectief multicentrisch (55), kwaliteit van leven na palliatieve ECT bij vulvacarcinoom (VAS 6,1 naar 4,3); primaire mucocutane tumor buiten de vraag van de pagina (cutane en subcutane metastasen), kwaliteit van leven na ECT staat er al (J Eur Acad Dermatol Venereol 2022)'),
 '10.1007/s00247-021-05039-2': ('33759024', None, 'afgewezen', RJ),
 '10.1007/s00345-020-03275-z': ('32488359', 'prostaat-ablatie', 'gezien_archief', '50 patienten, één centrum, focale IRE van apicale laesies: geen complicaties van graad 3 of hoger, in-field rest 2,5%; de systematische review naar focale IRE (Transl Androl Urol 2025) op de pagina dekt dit'),
 '10.3389/fmed.2020.624997': ('33644089', None, 'afgewezen', 'geen kaart: RFA bij niet-resectabel pancreascarcinoom (narratief overzicht)'),
 '10.1016/j.clon.2021.03.013': ('33832838', None, 'afgewezen', RT + ' (blaas)'),
 '10.17235/reed.2020.7109/2020': ('33226258', None, 'afgewezen', 'geen kaart: EUS-geleide ethanolablatie van insulinoom (endoscopisch, casus)'),
 '10.1016/j.urolonc.2020.09.016': ('33032922', None, 'afgewezen', 'buiten IR: cystectomie na intravesicale thermochemotherapie'),
 '10.3174/ajnr.a6938': ('33509917', 'biopsie', 'gezien_archief', 'haalbaarheid van PET/CT-echofusie voor FNA van halsklieren (96 patienten, één centrum); navigatietechniek zonder vergelijkende klinische uitkomst, voegt aan de pagina niets toe'),
 '10.1007/s11547-020-01218-7': ('32405924', None, 'afgewezen', 'geen oncologie: stereotactische bestraling bij hartritmestoornissen'),
 '10.3174/ajnr.a6999': ('33632733', None, 'afgewezen', 'geen kaart: cervicale cordotomie bij kankerpijn (beeldvorming)'),
 '10.21037/apm-20-1128': ('32921069', None, 'afgewezen', 'geen getallen: narratief overzicht oligometastatisch mammacarcinoom'),
 '10.1016/s2468-1253(19)30422-4': ('32164877', None, 'afgewezen', 'geen kaart: adjuvante intra-arteriële radio-immunotherapie (131I-metuximab) na resectie van HCC (gerandomiseerde fase 2)'),
 '10.1016/j.jtcvs.2019.11.132': ('32033815', 'long-ablatie', 'opgenomen', 'National Cancer Database, PSM (1062 ablatie tegen 1984 sublobaire resectie): kortere overleving na ablatie (HR 1,906), ook tot 2 cm; grootste afzonderlijke vergelijking, ongunstig voor ablatie, met kanttekening ongemeten confounding; latest, vgl_res en zin in vgl_sam ablatie tegen chirurgie'),
 '10.1177/1553350620911291': ('32172684', 'cca-biliair', 'opgenomen', 'meta-analyse 9 observationele studies (1436): preoperatief percutaan minder complicaties en cholangitis, maar meer entmetastasen (OR 0,46 voor endoscopisch) en slechtere 5-jaarsoverleving, met confounding door indicatie; latest en zin in lim'),
 '10.1016/j.jvir.2019.12.461': (None, 'wervel-embolisatie', 'afgewezen', 'geen getallen: congresabstract zonder tekst'),
 '10.1158/1078-0432.ccr-19-1223': ('31558480', None, 'afgewezen', 'buiten IR: systemische therapie bij gemetastaseerd uveamelanoom'),
 '10.1016/j.jvir.2019.12.462': (None, 'rcc-ablatie', 'afgewezen', 'geen getallen: congresabstract zonder tekst'),
 '10.3389/fonc.2020.01634': ('33014822', 'biopsie', 'gezien_archief', 'één centrum, 522 coaxiale biopsieën bij 457 patienten: histologische diagnose bij 96%, opname door complicaties 3,3%; de prospectieve moleculaire biopsiestudies op de pagina (Eur J Cancer 2016, NPJ Precis Oncol 2021) laten dit beter zien'),
 '10.1007/s00520-019-05066-8': ('31494734', 'gastrostomie', 'opgenomen', 'RCT (40): PTEG tegen neusmaagsonde bij maligne darmobstructie, minder klachten en betere kwaliteit van leven (EQ-5D p=0,0036), geen verschil in overleving; enige RCT voor PTEG; latest en zin in results. Abstract noemt in één zin de verkeerde groep, getallen en conclusie zijn eenduidig'),
 '10.3390/cancers12020294': ('32012709', 'pve', 'opgenomen', 'systematische review 16 studies (602): contralaterale groei 0,7% per week na unilaterale radio-embolisatie, lokale controle 84%, resectie 30%; enige synthese over radio-embolisatie als alternatief voor PVE; latest, geen tekstwijziging'),
 '10.1186/s12885-020-07029-3': ('32539683', None, 'afgewezen', RJ),
 '10.1245/s10434-020-08601-8': ('32418078', 'haic-hcc', 'gezien_archief', 'voorlopig rapport (127 patienten) van dezelfde trial NCT03192618 als de volledige publicatie in J Clin Oncol 2023 (315 patienten) op de pagina'),
 '10.1016/j.injury.2020.02.045': ('32087931', 'bot-consolidatie', 'opgenomen', 'systematische review 12 studies (343): cementoplastiek proximaal femur met en zonder fixatie, geen verschil in pijn of fracturen, majeure systemische complicaties 4% na augmentatie; nuanceert Tian et al. 2015; latest en zinnen in results en crit'),
}


def main():
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')
    for p in PUBS:
        assert p['kaart'] not in VERBODEN
    for t in TEKST:
        assert t[0] not in VERBODEN
    for t in VGL_SAM:
        assert t[0] not in VERBODEN
    d = json.load(open('content.json'))
    wijz = []

    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        bestaand |= {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) not in bestaand and p['titel'].lower() not in bestaand:
            for taal in ('nl', 'en'):
                rij = [p['titel'], p['venue'], p['url'], p[taal], p['sk'], None, p['score']]
                c[taal][p['lijst']].append(rij)
            wijz.append(f"pub {p['kaart']}/{p['lijst']}: {p['url']}")
        if 'vgl_nl' in p:
            for taal in ('nl', 'en'):
                c[taal].setdefault('vgl_res', {})
                if norm(p['url']) not in c[taal]['vgl_res']:
                    c[taal]['vgl_res'][norm(p['url'])] = p['vgl_' + taal]
                    wijz.append(f"vgl_res {p['kaart']}/{taal}")
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for kaart, veld, i, oud_nl, nieuw_nl, oud_en, nieuw_en in TEKST:
        for taal, oud, nieuw in (('nl', oud_nl, nieuw_nl), ('en', oud_en, nieuw_en)):
            lijst = d['cards'][kaart][taal][veld]
            if lijst[i] == nieuw:
                continue
            if lijst[i] != oud:
                sys.exit(f'TEKST GEWIJZIGD door ander, opnieuw beslissen: {kaart}/{taal}/{veld}[{i}]: {lijst[i]}')
            lijst[i] = nieuw
            wijz.append(f'tekst {kaart}/{taal}/{veld}[{i}]')

    for kaart, sleutel, oud_nl, nieuw_nl, oud_en, nieuw_en in VGL_SAM:
        for taal, oud, nieuw in (('nl', oud_nl, nieuw_nl), ('en', oud_en, nieuw_en)):
            vs = d['cards'][kaart][taal]['vgl_sam']
            if nieuw in vs[sleutel]:
                continue
            if vs[sleutel].count(oud) != 1:
                sys.exit(f'VGL_SAM GEWIJZIGD door ander, opnieuw beslissen: {kaart}/{taal}/{sleutel}: {vs[sleutel]}')
            vs[sleutel] = vs[sleutel].replace(oud, nieuw)
            wijz.append(f'vgl_sam {kaart}/{taal}/{sleutel}')

    if wijz:
        d['bijgewerkt'] = DATUM
        json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = overgeslagen = 0
    for doi, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        if doi in al_doi or (pmid and pmid in al_pmid):
            overgeslagen += 1
            continue
        rec = {'doi': doi}
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': titels[doi].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), Counter(v[2] for v in BESLUITEN.values()), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
