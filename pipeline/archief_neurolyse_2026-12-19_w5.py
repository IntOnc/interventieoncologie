#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 5: kaart neurolyse. 40 open niveau-A-items beoordeeld (2021 tot 2011, nieuwste
# jaar eerst, binnen een jaar hoogste score eerst). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json en data/archief/gemist.json
# (geen volledige tekst in data/archief/volledig/ voor deze items).
import json, re, sys, glob

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
K = 'neurolyse'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest',
         titel='EUS-Guided Versus Percutaneous Celiac Neurolysis for the Management of Intractable Pain Due to Unresectable Pancreatic Cancer: A Randomized Clinical Trial',
         tijdschrift='Journal of Clinical Medicine', jaar=2020, url='https://doi.org/10.3390/jcm9061666',
         sk=202006, auteur='Yoon et al.', score={'d': 'rct', 'n': 60, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde trial bij 60 patiënten met niet-resectabel pancreascarcinoom en onbehandelbare pijn: EUS-geleide coeliacusneurolyse (30) tegenover percutane coeliacusneurolyse (30); primaire eindpunten daling van de pijnscore (NRS) en van de opiaatbehoefte, follow-up 3 maanden. <b>Resultaten:</b> in beide groepen een blijvende pijndaling tot 3 maanden; het verschil in buikpijn tussen de groepen na 3 maanden was -1,4 punten in het voordeel van de percutane route (p=0,11), voor rugpijn -0,9 (p=0,31). Geen significant verschil in daling van de opiaatbehoefte, pijnrespons, kwaliteit van leven, tevredenheid, bijwerkingen of overleving na 3 maanden. <b>Betekenis:</b> de eerste directe gerandomiseerde vergelijking van beide routes; klein en niet opgezet als non-inferioriteitsstudie, dus geen verschil is nog geen aangetoonde gelijkwaardigheid.',
         en='<b>Design:</b> randomised trial in 60 patients with unresectable pancreatic cancer and intractable pain: EUS-guided coeliac neurolysis (30) versus percutaneous coeliac neurolysis (30); primary endpoints reduction in pain score (NRS) and in opioid requirement, follow-up 3 months. <b>Results:</b> sustained pain reduction up to 3 months in both groups; the between-group difference in abdominal pain at 3 months was -1.4 points in favour of the percutaneous route (p=0.11), for back pain -0.9 (p=0.31). No significant difference in reduction of opioid requirement, pain response, quality of life, satisfaction, adverse events or survival at 3 months. <b>Meaning:</b> the first direct randomised comparison of both routes; small and not designed as a non-inferiority study, so no difference is not yet proven equivalence.',
         pop={'geen': True, 'bewijs': ['Sixty pancreatic cancer patients with intractable pain were randomly assigned to EUS-CN (n = 30) or PCN (n = 30).'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Combined Celiac Ganglia and Plexus Neurolysis Shortens Survival, Without Benefit, vs Plexus Neurolysis Alone',
         tijdschrift='Clinical Gastroenterology and Hepatology', jaar=2019, url='https://doi.org/10.1016/j.cgh.2018.08.040',
         sk=201901, auteur='Levy et al.', score={'d': 'rct', 'n': 110, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde dubbelblinde trial bij patiënten met niet-resectabel ductaal adenocarcinoom van de pancreas en buikpijn: EUS-geleide neurolyse van de plexus coeliacus (60 patiënten) tegenover gecombineerde neurolyse van de ganglia coeliaca (50 patiënten); primaire eindpunten pijn en kwaliteit van leven na 12 weken en overleving. <b>Resultaten:</b> pijnrespons na 12 weken 46,2% met ganglionneurolyse tegen 40,4% met plexusneurolyse (p=0,84), geen verschil in kwaliteit van leven of bijwerkingen. Mediane overleving korter na ganglionneurolyse: 5,59 tegen 10,46 maanden (HR 1,49; 95% BI 1,02 tot 2,19; p=0,042), vooral bij niet-gemetastaseerde ziekte (HR 2,95; 95% BI 1,61 tot 5,45); 12-maandsoverleving 26% tegen 42%. <b>Betekenis:</b> een belangrijk ongunstig signaal voor de agressievere ganglionvariant en een tweede gerandomiseerde aanwijzing (naast de splanchnicus-RCT van Dong) dat neurolyse de overleving kan raken; het mechanisme is onbekend.',
         en='<b>Design:</b> randomised double-blind trial in patients with unresectable pancreatic ductal adenocarcinoma and abdominal pain: EUS-guided coeliac plexus neurolysis (60 patients) versus combined coeliac ganglia neurolysis (50 patients); primary endpoints pain and quality of life at 12 weeks and survival. <b>Results:</b> pain response at 12 weeks 46.2% with ganglia neurolysis versus 40.4% with plexus neurolysis (p=0.84), no difference in quality of life or adverse events. Median survival shorter after ganglia neurolysis: 5.59 versus 10.46 months (HR 1.49; 95% CI 1.02 to 2.19; p=0.042), especially in non-metastatic disease (HR 2.95; 95% CI 1.61 to 5.45); 12-month survival 26% versus 42%. <b>Meaning:</b> an important unfavourable signal for the more aggressive ganglia variant and a second randomised indication (next to the splanchnic RCT by Dong) that neurolysis may affect survival; the mechanism is unknown.',
         pop={'geen': True, 'bewijs': ['We performed a randomized, double-blind trial of patients with unresectable pancreatic ductal adenocarcinoma and abdominal pain'], 'door': DOOR}),
    dict(lijst='core',
         titel='A prospective, randomized, double-blind, placebo controlled trial on the efficacy of ethanol celiac plexus neurolysis in patients with operable pancreatic and periampullary adenocarcinoma',
         tijdschrift='Journal of the American College of Surgeons', jaar=2015, url='https://doi.org/10.1016/j.jamcollsurg.2014.12.013',
         sk=201501, auteur='Lavu et al.', score={'d': 'rct', 'n': 485, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde dubbelblinde placebogecontroleerde trial bij 485 patiënten met operabel pancreas- of periampullair adenocarcinoom (467 geanalyseerd): intraoperatieve coeliacusneurolyse met 50% ethanol tegenover fysiologisch zout, gestratificeerd naar pijn vooraf en resectabiliteit; primair eindpunt pijn op korte en lange termijn. <b>Resultaten:</b> het aandeel resectabele patiënten met meer pijn dan voor de operatie verschilde niet tussen ethanol en zout, niet in de groep met pijn vooraf (22% tegen 18%; RR 1,23; 95% BI 0,34 tot 4,46) en niet in de groep zonder pijn (37% tegen 34%; RR 1,10; 95% BI 0,67 tot 1,81). De resectie zelf verminderde de pijn. <b>Betekenis:</b> de grootste RCT naar coeliacusneurolyse, met een negatieve uitkomst; de auteurs bevelen neurolyse bij resectabele ziekte niet aan. Het gaat om een chirurgische, intraoperatieve techniek en zegt niets over percutane neurolyse bij niet-resectabele ziekte.',
         en='<b>Design:</b> randomised double-blind placebo-controlled trial in 485 patients with operable pancreatic or periampullary adenocarcinoma (467 analysed): intraoperative coeliac plexus neurolysis with 50% ethanol versus normal saline, stratified by preoperative pain and resectability; primary endpoint short-term and long-term pain. <b>Results:</b> the proportion of resectable patients with more pain than before surgery did not differ between ethanol and saline, neither in the group with pain beforehand (22% versus 18%; RR 1.23; 95% CI 0.34 to 4.46) nor in the group without pain (37% versus 34%; RR 1.10; 95% CI 0.67 to 1.81). Resection itself reduced pain. <b>Meaning:</b> the largest RCT of coeliac neurolysis, with a negative result; the authors do not recommend neurolysis in resectable disease. It concerns a surgical, intraoperative technique and says nothing about percutaneous neurolysis in unresectable disease.',
         pop={'geen': True, 'bewijs': ['There were 485 patients who participated in this prospective, randomized, double-blind placebo controlled trial.'], 'door': DOOR}),
    dict(lijst='core',
         titel='Efficacy of the anterior ultrasound-guided superior hypogastric plexus neurolysis in pelvic cancer pain in advanced gynecological cancer patients',
         tijdschrift='Pain Medicine', jaar=2013, url='https://doi.org/10.1111/pme.12106',
         sk=201301, auteur='Mishra et al.', score={'d': 'rct', 'n': 50, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde studie bij 50 patiënten met gevorderde gynaecologische maligniteit en ernstige bekkenpijn: orale morfine (groep I) tegenover echogeleide superior hypogastricus-plexusneurolyse via een voorste benadering (groep II), met morfine als rescue in beide groepen. <b>Resultaten:</b> de VAS-pijnscore daalde in beide groepen, significant meer na neurolyse (p&lt;0,05); het dagelijkse morfinegebruik daalde in de neurolysegroep en de globale tevredenheid was beter na 1 week (p=0,001) en 1 maand (p=0,04); de winst in functioneren was niet significant. <b>Betekenis:</b> gerandomiseerd bewijs voor neurolyse bij viscerale bekkenpijn, maar klein, niet geblindeerd, in één centrum en met een echogeleide benadering die ervaring vraagt; het abstract geeft geen absolute pijnscores.',
         en='<b>Design:</b> randomised study in 50 patients with advanced gynaecological malignancy and severe pelvic pain: oral morphine (group I) versus ultrasound-guided superior hypogastric plexus neurolysis via an anterior approach (group II), with morphine as rescue in both groups. <b>Results:</b> the VAS pain score fell in both groups, significantly more after neurolysis (p&lt;0.05); daily morphine use fell in the neurolysis group and global satisfaction was better at 1 week (p=0.001) and 1 month (p=0.04); the gain in functional capacity was not significant. <b>Meaning:</b> randomised evidence for neurolysis in visceral pelvic pain, but small, unblinded, single-centre and with an ultrasound-guided approach that requires experience; the abstract gives no absolute pain scores.',
         pop={'geen': True, 'bewijs': ['A total of 50 patients diagnosed with the advanced stage of a gynecological malignancy with severe pelvic pain were enrolled'], 'door': DOOR}),
]

AFKORTINGEN = {
    'Journal of Clinical Medicine': 'J Clin Med',
    'Clinical Gastroenterology and Hepatology': 'Clin Gastroenterol Hepatol',
    'Journal of the American College of Surgeons': 'J Am Coll Surg',
    'Pain Medicine': 'Pain Med',
}

# ---------------------------------------------------------------- tekstwijzigingen: zin toevoegen aan een bestaande regel
# (veld, index-anker nl, anker en, toevoeging nl, toevoeging en); bij alts is het anker de naam (element 0)
TOEVOEGINGEN = [
    ('results', 'Overleving, meta-analyse van 4 RCT', 'Survival, meta-analysis of 4 RCTs',
     ' In een dubbelblinde RCT (110 patiënten) gaf EUS-geleide neurolyse van de ganglia coeliaca een <b>kortere mediane overleving</b> dan plexusneurolyse (5,59 tegen 10,46 maanden; HR 1,49; 95% BI 1,02 tot 2,19), zonder betere pijnrespons (46,2% tegen 40,4%) (Levy et al., Clin Gastroenterol Hepatol 2019).',
     ' In a double-blind RCT (110 patients) EUS-guided coeliac ganglia neurolysis gave <b>shorter median survival</b> than plexus neurolysis (5.59 versus 10.46 months; HR 1.49; 95% CI 1.02 to 2.19), without a better pain response (46.2% versus 40.4%) (Levy et al., Clin Gastroenterol Hepatol 2019).'),
    ('lim', 'Het effect op de pijnscore is statistisch bescheiden', 'The effect on the pain score is statistically modest',
     ' Bij resectabel pancreas- of periampullair carcinoom voegde intraoperatieve neurolyse niets toe: in een dubbelblinde RCT (485 patiënten) kreeg 22% tegen 18% met zout meer pijn dan voor de operatie (RR 1,23; 95% BI 0,34 tot 4,46) (Lavu et al., J Am Coll Surg 2015).',
     ' In resectable pancreatic or periampullary cancer intraoperative neurolysis added nothing: in a double-blind RCT (485 patients) 22% versus 18% with saline had more pain than before surgery (RR 1.23; 95% CI 0.34 to 4.46) (Lavu et al., J Am Coll Surg 2015).'),
]
ALTS = [
    ('Endoscopische (EUS-geleide) coeliacus-plexusblokkade', 'Endoscopic (EUS-guided) coeliac plexus block',
     ' In een directe RCT (60 patiënten) gaven beide routes een vergelijkbare pijndaling tot 3 maanden, met een niet-significant verschil van 1,4 punten in het voordeel van de percutane route (p=0,11) en geen verschil in opiaatgebruik (Yoon et al., J Clin Med 2020).',
     ' In a direct RCT (60 patients) both routes gave similar pain reduction up to 3 months, with a non-significant difference of 1.4 points in favour of the percutaneous route (p=0.11) and no difference in opioid use (Yoon et al., J Clin Med 2020).'),
    ('Superior hypogastricus-plexusblokkade of intercostale blokkade', 'Superior hypogastric plexus block or intercostal block',
     ' In een RCT bij 50 patiënten met gevorderde gynaecologische tumoren daalde de pijnscore na echogeleide superior hypogastricusneurolyse meer dan met orale morfine alleen (p&lt;0,05) (Mishra et al., Pain Med 2013).',
     ' In an RCT of 50 patients with advanced gynaecological cancer the pain score fell more after ultrasound-guided superior hypogastric neurolysis than with oral morphine alone (p&lt;0.05) (Mishra et al., Pain Med 2013).'),
]

# ---------------------------------------------------------------- gezien.json: (doi of None, pmid of None) -> (kaart, besluit, reden)
B = [
 # 2021
 ('10.1016/j.jvir.2021.04.023', '33974972', 'hcc-tace', 'uitgesteld', 'hoort bij hcc-tace, niet neurolyse: niet-geblindeerde RCT (92 patiënten) hilus- en coeliacusblokkade als periprocedurele analgesie bij DEB-TACE, minder pijn op dag 1 en 7 (p<0,001) en ongeveer de helft van de opioïden; geen neurolyse bij kankerpijn; beoordelen in een run voor hcc-tace'),
 ('10.1136/bmjspcare-2021-002905', '34635545', K, 'gezien_archief', 'narratieve review over EUS-geleide neurolyse (geen RCT, automatische opzet onjuist); geen eigen data, de besproken trials (Wyse JCO 2011, netwerkmeta-analyse) staan op de pagina'),
 ('10.1016/j.jpra.2021.07.006', '34522756', K, 'afgewezen', 'buiten pagina: systematische review behandeling postmastectomiepijn (27 artikelen, tien modaliteiten), geen coeliacusneurolyse en geen gepoolde getallen'),
 (None, '34323439', K, 'gezien_archief', 'beschrijvende review (44 studies, geen meta-analyse) over technieken van coeliacusblokkade; geen gepoolde getallen, conclusie dat geen techniek de gouden standaard is; Matsumoto 2022 en Okita 2022 op de pagina zijn sterker'),
 ('10.36076/ppj.2021.24.379', None, K, 'gezien_archief', 'dubbel: zelfde beschrijvende review als PMID 34323439 (Vig et al., Pain Physician 2021)'),
 # 2020
 ('10.3390/jcm9061666', '32492883', K, 'opgenomen', 'RCT EUS-geleide tegen percutane coeliacusneurolyse (60 patiënten): verschil in buikpijn na 3 maanden -1,4 in het voordeel van percutaan (p=0,11), geen verschil in opiaten; eerste directe vergelijking van beide routes; latest en zin bij het EUS-alternatief'),
 (None, '32214294', K, 'gezien_archief', 'RCT (58 patiënten) superior hypogastricusneurolyse met of zonder gepulseerde RF van de sacrale wortels: >50% pijndaling na 1 maand 92,9% tegen 57,7%, na 6 maanden geen verschil (p=0,59); combinatietechniek bij bekkenpijn, enkel centrum; de pagina gaat over coeliacusneurolyse, de SHP-neurolyse zelf is onderbouwd met Mishra 2013'),
 ('10.4253/wjge.v12.i8.231', '32879658', K, 'afgewezen', 'buiten pagina: meta-analyse EUS-geleide plaatsing van fiduciële markers bij pancreascarcinoom, geen neurolyse'),
 ('10.1093/pm/pnz151', '31343689', K, 'afgewezen', 'zwak bewijs: retrospectieve serie (46 patiënten) superior hypogastricusneurolyse bij bekkenpijn, NRS 6,9 naar 5,6, geen controlegroep; RCT Mishra 2013 opgenomen'),
 # 2019
 ('10.1016/j.bjan.2018.12.005', '31080008', K, 'afgewezen', 'zwak bewijs: RCT (34 patiënten) CT-geleide coeliacusneurolyse met een tegen twee naalden; falen 30,8% tegen 0% is niet te herleiden tot 17 per arm (vermoedelijk andere noemer), geen verschil in pijn of complicaties'),
 ('10.1016/j.bjane.2019.01.001', None, K, 'afgewezen', 'dubbel: Engelse editie van PMID 31080008 (Abdelghaffar et al.), zelfde reden: zwak bewijs, 34 patiënten, falen 30,8% niet te herleiden'),
 ('10.4103/0028-3886.258049', '31085864', K, 'afgewezen', 'case report: hibernoom met plexus-brachialiscompressie, chirurgische neurolyse; geen kankerpijnbehandeling'),
 # 2018
 ('10.1002/ejp.1274', '29975804', K, 'gezien_archief', 'RCT (60 patiënten, enkel centrum) RFA tegen alcoholneurolyse van de nervi splanchnici: beide effectief, RFA sneller en langer werkzaam volgens de auteurs, maar het abstract geeft geen vergelijkende pijngetallen; splanchnicusneurolyse is op de pagina onderbouwd met Dong 2021 en de meta-analyses van 2024 en 2026. Automatische kaarthint long-ablatie onjuist'),
 (None, '30045592', K, 'afgewezen', 'buiten pagina: thermische tegen gepulseerde RF van het ganglion stellatum bij postmastectomiepijn (neuropathische pijn na behandeling), geen coeliacusneurolyse'),
 ('10.36076/ppj.2018.4.351', None, K, 'afgewezen', 'dubbel van PMID 30045592 (ganglion stellatum bij postmastectomiepijn), buiten pagina'),
 ('10.1016/j.gie.2018.08.005', '30120957', K, 'gezien_archief', 'kleine enkelblinde RCT (26 patiënten) EUS-geleide RFA tegen EUS-coeliacusneurolyse: minder pijn op PAN26 (49,0 tegen 57,0; p<0,001); endoscopische techniek, te klein om de pagina te veranderen'),
 (None, '30282394', K, 'afgewezen', 'geen getallen: retrospectieve serie van 507 patiënten (455 na 5 maanden) retrocrurale fenolneurolyse onder doorlichting; het abstract noemt geen pijnscores of opiaatcijfers, alleen 6,7% vasculaire contrastopname'),
 ('10.1016/j.cgh.2018.08.040', '30217513', K, 'opgenomen', 'dubbelblinde RCT (110 patiënten) ganglion- tegen plexusneurolyse: geen pijnwinst (46,2% tegen 40,4%; p=0,84) maar kortere mediane overleving (5,59 tegen 10,46 maanden; HR 1,49); belangrijk ongunstig overlevingssignaal; automatische opzet prosp onjuist (gerandomiseerd); latest en zin in de overlevingsregel. Doi et al. (Endoscopy 2013, 68 patiënten) vond eerder wel een hogere pijnrespons met ganglionneurolyse'),
 ('10.2174/1574887113666171221113503', '29268689', K, 'afgewezen', 'zwak bewijs: narratieve review over operatieve EUS, geen getallen over neurolyse'),
 # 2017
 ('10.1007/s00520-017-3888-0', '28956176', K, 'gezien_archief', 'meta-analyse 6 RCT\'s (437 patiënten) bilaterale tegen unilaterale EUS-coeliacusneurolyse: geen verschil in pijn (SMD 0,31; p=0,23), minder analgetica bilateraal (RR 0,66); endoscopische techniekvraag, voegt aan de pagina over percutane neurolyse niets toe'),
 ('10.1186/s40349-017-0080-4', '28373906', K, 'gezien_archief', 'meta-analyse 23 ongecontroleerde series HIFU van de pancreastumor (865 patiënten), pijnvermindering bij 0,81 (95% BI 0,76 tot 0,86) met significante heterogeniteit; andere behandeling, geen vergelijking met neurolyse'),
 ('10.1111/jgh.13478', '27356212', K, 'gezien_archief', 'retrospectieve vergelijking (123 patiënten, enkel centrum) EUS-ethanolablatie van de tumor plus neurolyse tegen neurolyse alleen: langere pijnverlichting (18 tegen 10 weken; p=0,004); niet gecorrigeerd voor selectie, endoscopische combinatietechniek'),
 (None, '28339435', K, 'gezien_archief', 'retrospectieve PSM-analyse (110 met neurolyse, Korea) geen verschil in overleving (278 tegen 180 dagen; p=0,127); het overlevingsbeeld staat op de pagina met de meta-analyse van Ye 2021, Zylberberg 2022 en de RCT\'s van Dong en Levy'),
 ('10.36076/ppj.2017.e365', None, K, 'gezien_archief', 'dubbel van PMID 28339435 (Oh et al., Pain Physician 2017)'),
 # 2016
 ('10.3109/15360288.2016.1167804', '27092398', K, 'afgewezen', 'zwak bewijs: casusserie van 11 patiënten intercostale blokkade en neurolyse (automatische opzet rct onjuist)'),
 ('10.1002/jmri.25246', '27019192', K, 'gezien_archief', 'prospectieve serie (39 patiënten) MRI-geleide neurolyse bij 0,23 T: pijnverlichting bij 92,3% na 1 maand en 35,5% na 3 maanden, diarree 23,1%, hypotensie 35,9%; techniekvariant, het beloop staat beter in de meta-analyse van Matsumoto 2022'),
 ('10.1016/j.gie.2016.03.1496', '27048974', K, 'afgewezen', 'buiten pagina: prospectieve EUS-serie (51 patiënten) over hartfrequentiestijging tijdens injectie als voorspeller, geen effect op opiaten of overleving; endoscopische techniekdetail'),
 # 2015
 ('10.1016/j.gie.2014.12.036', '25800661', K, 'gezien_archief', 'retrospectieve case-controlstudie (417 neurolyse tegen 840 controles, enkel centrum): kortere overleving na neurolyse (193 tegen 246 dagen; HR 1,32), niet gecorrigeerd voor pijnernst en ziektelast; het overlevingsbeeld staat op de pagina met Ye 2021, Zylberberg 2022 en de RCT\'s van Dong en Levy'),
 ('10.14309/00000434-201510001-01460', None, K, 'afgewezen', 'dubbel: congresabstract van hetzelfde cohort als Bang et al., Gastrointest Endosc 2016 (51 patiënten, hartfrequentie tijdens EUS-neurolyse)'),
 # 2014
 ('10.1016/j.jamcollsurg.2014.12.013', '25667135', K, 'opgenomen', 'dubbelblinde placebogecontroleerde RCT (485 patiënten) intraoperatieve ethanolneurolyse bij resectabel pancreas- en periampullair carcinoom: geen verschil in pijnverergering (22% tegen 18%; RR 1,23); grootste RCT, belangrijke negatieve uitkomst; automatische opzet prosp onjuist; core en zin in lim'),
 (None, '24981695', K, 'afgewezen', 'zwak bewijs: Tsjechische narratieve review over pijn bij chronische pancreatitis en pancreascarcinoom, geen getallen (automatische opzet rct onjuist)'),
 ('10.1097/ajp.0b013e3182869d68', '23446083', K, 'afgewezen', 'zwak bewijs: retrospectieve serie (32 patiënten) voorspellers na superior hypogastricusneurolyse, succes 53,1%; geen controlegroep'),
 # 2013
 ('10.1111/papr.12083', None, K, 'gezien_archief', 'meta-analyse van 7 RCT\'s coeliacusblokkade tegen medicatie: lagere pijn op 4 weken, niet op 8 weken, minder medicatie; geen getallen in het abstract en achterhaald door Okita 2022 (10 RCT\'s) op de pagina'),
 ('10.1055/s-0032-1326225', '23616126', K, 'gezien_archief', 'multicentrische RCT (68 patiënten) EUS-ganglionneurolyse tegen EUS-plexusneurolyse: positieve respons 73,5% tegen 45,5% (p=0,026) op dag 7; endoscopische techniek, de grotere dubbelblinde RCT van Levy 2019 (110 patiënten, overleving korter na ganglionneurolyse) is opgenomen'),
 ('10.1111/pme.12106', '23577819', K, 'opgenomen', 'RCT (50 patiënten) echogeleide superior hypogastricusneurolyse tegen orale morfine bij gynaecologische bekkenpijn: meer pijndaling (p<0,05), betere tevredenheid na 1 week (p=0,001); onderbouwt het alternatief SHP-blokkade dat op de pagina zonder studie stond; core en zin bij alternatieven'),
 ('10.1111/pme.12176', '23802777', K, 'gezien_archief', 'systematische review (66 publicaties) met meta-analyses van percutane RCT\'s: pijn en opiaten lager, EUS alleen observationeel; abstract zonder getallen, achterhaald door Okita 2022, Cochrane 2011 en de netwerkmeta-analyse 2022 op de pagina'),
 ('10.1055/s-0033-1350368', '23897530', K, 'afgewezen', 'buiten pagina: handdosis van de radioloog bij CT-geleide ingrepen (16 pijnbehandelingen), geen patiëntuitkomst'),
 # 2012
 ('10.14309/00000434-201210001-00113', None, K, 'afgewezen', 'case report: ischemische maagschade na EUS-coeliacusneurolyse (congresabstract)'),
 # 2011
 ('10.1002/14651858.cd007519.pub2', '21412903', K, 'gezien_archief', 'staat al in core als pubmed.ncbi.nlm.nih.gov/21412903 (Cochrane 2011, 6 RCT\'s, 358 patiënten)'),
 ('10.1016/j.gie.2011.07.073', '22000795', K, 'gezien_archief', 'enkelblinde RCT (50 patiënten) EUS-neurolyse met een of twee injecties: pijnverlichting 69% tegen 81% (p=0,340), mediane duur 11 tegen 14 weken; endoscopische techniekvraag zonder verschil'),
]

# ---------------------------------------------------------------- populatie van bestaande publicaties (kankerpijn: geen groottecriterium)
POP_BESTAAND = {u: {'geen': True, 'door': DOOR} for u in [
    'pubmed.ncbi.nlm.nih.gov/14996778',
    'onlinelibrary.wiley.com/doi/10.1111/papr.13143',
    'pubmed.ncbi.nlm.nih.gov/21412903',
    'ncbi.nlm.nih.gov/books/nbk66341',
    'doi.org/10.1200/jco.2010.32.2750',
    'doi.org/10.3344/kjp.26106',
    'link.springer.com/article/10.1007/s00261-022-03670-7',
    'pubs.rsna.org/doi/abs/10.1148/rg.316115526',
    'doi.org/10.1016/j.gie.2020.01.011',
    'doi.org/10.1097/mcg.0000000000001773',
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
    c = d['cards'][K]
    wijz = []

    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, p['url'], p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, p['url'], p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for veld, anker_nl, anker_en, nl, en in TOEVOEGINGEN:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal][veld]
            idx = [i for i, x in enumerate(lst) if x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {anker}')
            i = idx[0]
            if tekst.strip() in lst[i]:
                continue
            lst[i] = lst[i].rstrip() + tekst
            wijz.append(f'{veld}/{taal} aangevuld: {anker}')

    for naam_nl, naam_en, nl, en in ALTS:
        for taal, naam, tekst in (('nl', naam_nl, nl), ('en', naam_en, en)):
            idx = [i for i, x in enumerate(c[taal]['alts']) if x[0] == naam]
            if not idx:
                sys.exit(f'ALTERNATIEF NIET GEVONDEN: {taal}: {naam}')
            a = c[taal]['alts'][idx[0]]
            if tekst.strip() in a[1]:
                continue
            a[1] = a[1].rstrip() + tekst
            wijz.append(f'alts/{taal} aangevuld: {naam}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x['pmid']) for x in g if x.get('pmid')}
    nieuw = 0
    for doi, pmid, kaart, besluit, reden in B:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        titel = titels.get(doi.lower(), '') if doi else ''
        titel = titel or titels.get('pmid:' + pmid, '') if pmid else titel
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': titel, 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(B), Counter(x[3] for x in B), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
