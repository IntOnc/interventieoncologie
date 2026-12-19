#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart long-ablatie (werker 3, derde portie). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'long-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest', doi='10.1007/s00330-020-07634-7', tijdschrift='European Radiology', jaar=2021, sk=202101, auteur='Chan et al.',
         score={'d': 'meta', 'n': 792, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 8 niet-gerandomiseerde vergelijkende studies (792 patiënten: 460 resectie, 332 ablatie met RFA of microwave) bij NSCLC stadium I. <b>Resultaten:</b> geen significant verschil in 1- tot 5-jaarsoverleving of kankerspecifieke overleving; wel een betere ziektevrije overleving na 1 en 2 jaar na chirurgie (OR 2,22; 95% BI 1,14 tot 4,34 en OR 2,60; 95% BI 1,21 tot 5,57), niet na 3 tot 5 jaar. In subgroepen geen verschil in overleving tussen lobectomie en microwave-ablatie, maar een betere 1- en 2-jaarsoverleving na sublobaire resectie dan na RFA (OR 2,85; 95% BI 1,33 tot 6,10 en OR 4,54; 95% BI 2,51 tot 8,21). In de twee studies met alleen stadium IA geen verschil in 1- tot 3-jaarsoverleving of ziektevrije overleving. <b>Betekenis:</b> de auteurs houden resectie voor de beste keus en zien ablatie als alternatief bij stadium IA voor wie niet geopereerd kan worden; de studies zijn niet gerandomiseerd, dus selectie (ablatie bij oudere en zwakkere patiënten) kleurt het verschil, en odds ratio\'s op vaste tijdstippen zijn een grove maat.',
         en='<b>Design:</b> systematic review and meta-analysis of 8 non-randomised comparative studies (792 patients: 460 resection, 332 ablation with RFA or microwave) in stage I NSCLC. <b>Results:</b> no significant difference in 1- to 5-year overall or cancer-specific survival; disease-free survival at 1 and 2 years was better after surgery (OR 2.22; 95% CI 1.14 to 4.34 and OR 2.60; 95% CI 1.21 to 5.57), but not at 3 to 5 years. In subgroups no survival difference between lobectomy and microwave ablation, but better 1- and 2-year survival after sublobar resection than after RFA (OR 2.85; 95% CI 1.33 to 6.10 and OR 4.54; 95% CI 2.51 to 8.21). In the two studies with stage IA only, no difference in 1- to 3-year overall or disease-free survival. <b>Meaning:</b> the authors consider resection the optimal choice and ablation an alternative in stage IA for patients who cannot have surgery; the studies are non-randomised, so selection (ablation in older and frailer patients) colours the difference, and odds ratios at fixed time points are a crude measure.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', doi='10.1186/s13019-022-01766-1', tijdschrift='Journal of Cardiothoracic Surgery', jaar=2022, sk=202201, auteur='Li et al.',
         score={'d': 'meta', 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> meta-analyse van 8 studies (literatuur tot november 2020) die sublobaire resectie en ablatie vergelijken bij NSCLC stadium I; het aantal patiënten staat niet in het abstract. <b>Resultaten:</b> na ablatie een kortere opnameduur (gemiddeld verschil 5,93 dagen; 95% BI 0,78 tot 11,07; p=0,02) en een vergelijkbare kans op afstandsrecidief (p=0,75) en complicaties (p=0,27), maar meer lokaal recidief (25,4% tegen 5,0% na resectie; p<0,0001) en een slechtere totale overleving (HR 1,23; 95% BI 1,13 tot 1,33), progressievrije overleving (HR 1,34; 95% BI 1,15 tot 1,55) en kankerspecifieke overleving (HR 1,39; 95% BI 1,15 tot 1,70). Geen aanwijzing voor publicatiebias. <b>Betekenis:</b> ongunstig voor ablatie tegenover sublobaire resectie; alle studies waren observationeel, zodat de slechtere overleving deels kan komen doordat oudere en inoperabele patiënten ablatie kregen.',
         en='<b>Design:</b> meta-analysis of 8 studies (literature to November 2020) comparing sublobar resection with ablation in stage I NSCLC; the number of patients is not given in the abstract. <b>Results:</b> ablation gave a shorter hospital stay (mean difference 5.93 days; 95% CI 0.78 to 11.07; p=0.02) and similar distant recurrence (p=0.75) and complications (p=0.27), but more local recurrence (25.4% versus 5.0% after resection; p<0.0001) and worse overall survival (HR 1.23; 95% CI 1.13 to 1.33), progression-free survival (HR 1.34; 95% CI 1.15 to 1.55) and cancer-specific survival (HR 1.39; 95% CI 1.15 to 1.70). No evidence of publication bias. <b>Meaning:</b> unfavourable for ablation versus sublobar resection; all studies were observational, so the worse survival may partly reflect older and inoperable patients receiving ablation.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', doi='10.1002/jso.27108', tijdschrift='Journal of Surgical Oncology', jaar=2022, sk=202201, auteur='Karam et al.',
         score={'d': 'retro', 'n': 146, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie (april 2011 tot november 2020) bij 146 patiënten met colorectale longmetastasen, behandeld met resectie (65) of beeldgeleide thermale ablatie (81); chirurgie voor perifere metastasen en ablatie voor dieper gelegen metastasen zonder contact met grote vaten. Propensity score matching op aantal, grootte en eenzijdigheid gaf 46 patiënten per groep. <b>Resultaten:</b> na ablatie een kortere opname (2,63 tegen 5,13 dagen; p<0,001) en volgens de auteurs minder morbiditeit (13,1% versus 15,2%; p=0,028); 5-jaarsoverleving 80% en 5-jaars progressievrije overleving 30% in beide groepen (p=0,657 en p=0,504), met vergelijkbare recidiefpatronen. <b>Betekenis:</b> wijst op gelijkwaardige oncologische uitkomsten van ablatie en resectie bij kleine colorectale longmetastasen; klein en niet gerandomiseerd, met een behandelkeuze op ligging, en de p-waarde bij het kleine verschil in morbiditeit is in het abstract niet goed te volgen.',
         en='<b>Design:</b> retrospective study (April 2011 to November 2020) of 146 patients with colorectal lung metastases treated with resection (65) or image-guided thermal ablation (81); surgery for peripheral metastases and ablation for deeper metastases not in contact with major vessels. Propensity score matching on number, size and unilaterality gave 46 patients per group. <b>Results:</b> ablation gave a shorter hospital stay (2.63 versus 5.13 days; p<0.001) and, according to the authors, less morbidity (13.1% versus 15.2%; p=0.028); 5-year overall survival 80% and 5-year progression-free survival 30% in both groups (p=0.657 and p=0.504), with similar recurrence patterns. <b>Meaning:</b> suggests equivalent oncological outcomes of ablation and resection for small colorectal lung metastases; small and non-randomised, with treatment chosen by location, and the p-value for the small difference in morbidity is hard to follow from the abstract.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', doi='10.1016/j.jvir.2023.06.014', tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2023, sk=202301, auteur='Peng et al.',
         score={'d': 'prosp', 'n': 97, 'mc': 0, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> prospectieve, eenarmige studie in één centrum (januari tot oktober 2021) bij patiënten van 70 jaar en ouder met medisch inoperabel NSCLC stadium I; biopsie en CT-geleide microwave-ablatie in dezelfde sessie via een coaxiale techniek. 103 patiënten ingesloten, 97 geanalyseerd; mediane leeftijd 75 jaar, mediane tumordiameter 16 mm (6 tot 33 mm), 87,6% adenocarcinoom. <b>Resultaten:</b> bij een mediane follow-up van 16,0 maanden 1-jaarsoverleving 99,0% en 1-jaars progressievrije overleving 93,7%; geen procedure-gerelateerde sterfte binnen 30 dagen, bijwerkingen meestal mild. <b>Betekenis:</b> prospectief bewijs voor microwave-ablatie bij oudere inoperabele patiënten met stadium I; de follow-up is te kort voor lokale controle of langetermijnoverleving en er is geen vergelijkingsarm.',
         en='<b>Design:</b> prospective, single-arm, single-centre study (January to October 2021) of patients aged 70 years or older with medically inoperable stage I NSCLC; biopsy and CT-guided microwave ablation in the same session using a coaxial technique. 103 patients enrolled, 97 analysed; median age 75 years, median tumour diameter 16 mm (6 to 33 mm), 87.6% adenocarcinoma. <b>Results:</b> at a median follow-up of 16.0 months, 1-year overall survival 99.0% and 1-year progression-free survival 93.7%; no procedure-related deaths within 30 days, adverse events mostly minor. <b>Meaning:</b> prospective evidence for microwave ablation in older inoperable patients with stage I disease; follow-up is too short for local control or long-term survival and there is no comparator arm.',
         pop={'gmed': 1.6, 'bewijs': ['The median diameter of tumors was 16 mm (range, 6-33 mm).'], 'door': DOOR}),
    dict(lijst='latest', doi='10.1016/j.jvir.2022.08.032', tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2022, sk=202201, auteur='Hasegawa et al.',
         score={'d': 'retro', 'n': 70, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> aanvullende, retrospectieve analyse van de prospectieve fase II-studie MLCSG-0802 bij 70 patiënten met colorectale longmetastasen die RFA kregen; 95 tumoren met minstens 12 maanden CT-follow-up, gemiddelde tumorgrootte 1,0 cm. De ablatiemarge werd gemeten als kortste afstand tussen tumorrand en omringend matglas op de CT direct na de ablatie. <b>Resultaten:</b> gemiddelde marge 2,7 mm (0,4 tot 7,3 mm); lokale tumorprogressie bij 6 van 95 tumoren (6%), 6 tot 19 maanden na ablatie, significant vaker bij een marge onder 2 mm (p=0,023), ook in multivariabele analyse (p=0,048) en na bootstrapvalidatie (p=0,025). <b>Betekenis:</b> onderbouwt een minimale ablatiemarge van 2 mm bij kleine colorectale longmetastasen; met maar 6 progressies is de grens statistisch fragiel.',
         en='<b>Design:</b> supplementary retrospective analysis of the prospective phase II trial MLCSG-0802 in 70 patients with colorectal lung metastases treated with RFA; 95 tumours with at least 12 months of CT follow-up, mean tumour size 1.0 cm. The ablative margin was measured as the shortest distance between the tumour edge and the surrounding ground-glass opacity on CT immediately after ablation. <b>Results:</b> mean margin 2.7 mm (0.4 to 7.3 mm); local tumour progression in 6 of 95 tumours (6%), 6 to 19 months after ablation, significantly more often with a margin below 2 mm (p=0.023), also in multivariable analysis (p=0.048) and after bootstrap validation (p=0.025). <b>Meaning:</b> supports a minimum ablative margin of 2 mm for small colorectal lung metastases; with only 6 progressions the threshold is statistically fragile.',
         pop={'gmed': 1.0, 'bewijs': ['The mean tumor size was 1.0 cm ± 0.5 cm.'], 'door': DOOR}),
    dict(lijst='latest', doi='10.1111/codi.15113', tijdschrift='Colorectal Disease', jaar=2020, sk=202001, auteur='Milosevic et al.',
         score={'d': 'rct', 'n': 93, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde non-inferioriteitstrial (PulMiCC, 14 ziekenhuizen, 2010 tot 2016) bij 93 patiënten met reseceerbare colorectale longmetastasen: metastasectomie tegen actieve follow-up zonder resectie; 1 tot 6 longmetastasen, 29% had eerder een levermetastasectomie. <b>Resultaten:</b> mediane overleving 3,5 jaar (95% BI 3,1 tot 6,6) na metastasectomie tegen 3,8 jaar (95% BI 3,1 tot 4,6) in de controlegroep; HR voor overlijden binnen 5 jaar 0,93 (95% BI 0,56 tot 1,56). Chemotherapie en lokale ablatie werden weinig en in beide groepen even vaak gebruikt. <b>Betekenis:</b> geen ablatiestudie, maar de enige gerandomiseerde trial naar lokale behandeling van colorectale longmetastasen: de overleving zonder lokale behandeling is veel beter dan werd aangenomen, dus de lange overleving in ablatie- en resectieseries weerspiegelt grotendeels de selectie. Met 93 patiënten is de trial te klein om een klinisch relevant verschil uit te sluiten.',
         en='<b>Design:</b> randomised non-inferiority trial (PulMiCC, 14 hospitals, 2010 to 2016) in 93 patients with resectable colorectal lung metastases: metastasectomy versus active monitoring without resection; 1 to 6 lung metastases, 29% had prior liver metastasectomy. <b>Results:</b> median survival 3.5 years (95% CI 3.1 to 6.6) after metastasectomy versus 3.8 years (95% CI 3.1 to 4.6) in controls; hazard ratio for death within 5 years 0.93 (95% CI 0.56 to 1.56). Chemotherapy and local ablation were used infrequently and similarly in both groups. <b>Meaning:</b> not an ablation study, but the only randomised trial of local treatment for colorectal lung metastases: survival without local treatment is much better than assumed, so the long survival in ablation and resection series largely reflects selection. With 93 patients the trial is too small to exclude a clinically relevant difference.',
         pop={'nmax': 6, 'bewijs': ['had between one and six lung metastases at a median of 2.7 years after colorectal cancer resection'], 'door': DOOR}),
]

AFKORTINGEN = {'Journal of Cardiothoracic Surgery': 'J Cardiothorac Surg', 'Colorectal Disease': 'Colorectal Dis'}

# ---------------------------------------------------------------- tekstwijzigingen
# (veld, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. ECLIPSE: vage regel gekwantificeerd uit het abstract (J Thorac Oncol 2021)
    ('results', 'nl',
     'Cryoablatie: duurzame lokale controle en een gunstige 5-jaarsoverleving (ECLIPSE; J Thorac Oncol 2021).',
     'Cryoablatie bij longmetastasen (prospectief, 4 centra, 40 patiënten met 1 tot 5 metastasen van ten hoogste 3,5 cm): lokale controle per tumor <b>87,9%</b> na 3 jaar en <b>79,2%</b> na 5 jaar (19 van 24 tumoren), per patiënt 83,3% en 75,0%; totale overleving 63,2% en 46,7% (ECLIPSE; J Thorac Oncol 2021).'),
    ('results', 'en',
     'Cryoablation: durable local control and favourable 5-year survival (ECLIPSE; J Thorac Oncol 2021).',
     'Cryoablation for lung metastases (prospective, 4 centres, 40 patients with 1 to 5 metastases of at most 3.5 cm): local control per tumour <b>87.9%</b> at 3 years and <b>79.2%</b> at 5 years (19 of 24 tumours), per patient 83.3% and 75.0%; overall survival 63.2% and 46.7% (ECLIPSE; J Thorac Oncol 2021).'),
]

# nieuwe regels, ingevoegd na een ankerregel: (veld, anker_nl, anker_en, nl, en)
NIEUWE_REGELS = [
    # 2. prospectief MWA >=70 jaar
    ('results', 'RFA bij hoogrisicopatiënten met NSCLC stadium I', 'RFA in high-risk patients with stage I NSCLC',
     'Microwave-ablatie bij inoperabel NSCLC stadium I vanaf 70 jaar (prospectief, één centrum, 97 patiënten, mediane tumordiameter 16 mm, biopsie in dezelfde sessie): 1-jaarsoverleving <b>99,0%</b> en 1-jaars progressievrije overleving <b>93,7%</b> bij een mediane follow-up van 16,0 maanden, zonder procedure-gerelateerde sterfte binnen 30 dagen (Peng et al., JVIR 2023).',
     'Microwave ablation for inoperable stage I NSCLC from age 70 (prospective, single centre, 97 patients, median tumour diameter 16 mm, biopsy in the same session): 1-year overall survival <b>99.0%</b> and 1-year progression-free survival <b>93.7%</b> at a median follow-up of 16.0 months, with no procedure-related deaths within 30 days (Peng et al., JVIR 2023).'),
    # 3. ablatiemarge
    ('results', 'Colorectale longmetastasen (387 patiënten', 'Colorectal lung metastases (387 patients',
     'Ablatiemarge bij colorectale longmetastasen (aanvullende analyse van de prospectieve fase II-studie MLCSG-0802, 70 patiënten, 95 tumoren van gemiddeld 1,0 cm): lokale tumorprogressie bij <b>6%</b> van de tumoren, significant vaker bij een marge onder 2 mm op de CT direct na RFA (p=0,023; multivariabel p=0,048) (Hasegawa et al., JVIR 2022).',
     'Ablative margin in colorectal lung metastases (supplementary analysis of the prospective phase II trial MLCSG-0802, 70 patients, 95 tumours with a mean size of 1.0 cm): local tumour progression in <b>6%</b> of tumours, significantly more often with a margin below 2 mm on CT immediately after RFA (p=0.023; multivariable p=0.048) (Hasegawa et al., JVIR 2022).'),
    # 4. colorectale longmetastasen: ablatie tegen resectie
    ('results', 'Longmetastasen, drie lokale behandelingen naast elkaar', 'Lung metastases, three local treatments side by side',
     'Colorectale longmetastasen, ablatie tegen resectie (retrospectief, propensity score matching, 46 patiënten per groep): 5-jaarsoverleving <b>80%</b> en 5-jaars progressievrije overleving 30% in beide groepen (p=0,657 en p=0,504), met een opname die na ablatie ongeveer half zo lang was (p<0,001); ablatie werd gekozen voor dieper gelegen en resectie voor perifere metastasen (Karam et al., J Surg Oncol 2022).',
     'Colorectal lung metastases, ablation versus resection (retrospective, propensity score matching, 46 patients per group): 5-year overall survival <b>80%</b> and 5-year progression-free survival 30% in both groups (p=0.657 and p=0.504), with a hospital stay about half as long after ablation (p<0.001); ablation was chosen for deeper and resection for peripheral metastases (Karam et al., J Surg Oncol 2022).'),
    # 5. ablatie tegen chirurgie bij stadium I: twee meta-analyses
    ('results', 'Thermale ablatie tegen wigresectie bij NSCLC stadium I', 'Thermal ablation versus wedge resection for stage I NSCLC',
     'Ablatie tegen chirurgie bij NSCLC stadium I (twee meta-analyses van elk 8 niet-gerandomiseerde studies): in de ene (792 patiënten) geen verschil in 1- tot 5-jaarsoverleving en kankerspecifieke overleving, wel een betere ziektevrije overleving na 1 en 2 jaar na chirurgie (OR <b>2,22 en 2,60</b>) en een betere 1- en 2-jaarsoverleving na sublobaire resectie dan na RFA (OR 2,85 en 4,54) (Chan et al., Eur Radiol 2021). De andere vond tegen sublobaire resectie een kortere opnameduur na ablatie (p=0,02), maar meer lokaal recidief (<b>25,4% versus 5,0%</b>; p<0,0001) en een slechtere totale overleving (HR 1,23; 95% BI 1,13 tot 1,33) (Li et al., J Cardiothorac Surg 2022). In beide kan de selectie van oudere en inoperabele patiënten voor ablatie het verschil deels verklaren.',
     'Ablation versus surgery for stage I NSCLC (two meta-analyses of 8 non-randomised studies each): in one (792 patients) no difference in 1- to 5-year overall and cancer-specific survival, but better disease-free survival at 1 and 2 years after surgery (OR <b>2.22 and 2.60</b>) and better 1- and 2-year survival after sublobar resection than after RFA (OR 2.85 and 4.54) (Chan et al., Eur Radiol 2021). The other found, versus sublobar resection, a shorter hospital stay after ablation (p=0.02), but more local recurrence (<b>25.4% versus 5.0%</b>; p<0.0001) and worse overall survival (HR 1.23; 95% CI 1.13 to 1.33) (Li et al., J Cardiothorac Surg 2022). In both, the selection of older and inoperable patients for ablation may partly explain the difference.'),
    # 6. lim: PulMiCC als context voor overleving na lokale behandeling van longmetastasen
    ('lim', 'De evidence is overwegend prospectief en observationeel', 'The evidence is mostly prospective and observational',
     'Overleving na lokale behandeling van longmetastasen weerspiegelt grotendeels de selectie: in de enige gerandomiseerde trial, naar resectie van colorectale longmetastasen (PulMiCC, 93 patiënten), was de mediane overleving 3,5 jaar na metastasectomie en 3,8 jaar zonder (HR 0,93; 95% BI 0,56 tot 1,56); een gerandomiseerde trial voor ablatie ontbreekt.',
     'Survival after local treatment of lung metastases largely reflects selection: in the only randomised trial, of resection for colorectal lung metastases (PulMiCC, 93 patients), median survival was 3.5 years after metastasectomy and 3.8 years without (HR 0.93; 95% CI 0.56 to 1.56); a randomised trial of ablation is lacking.'),
]

# ---------------------------------------------------------------- gezien.json
# Open gelaten (horen bij een andere kaart die ze ook als kandidaat heeft):
OPEN_GELATEN = {
    '10.1080/02656736.2021.1941311',      # review thermale ablatie oligometastatisch CRC (lever en long): crc-ablatie
    '10.3389/fonc.2022.898964',           # immunotherapie HCC: hcc-tace
    '10.1002/14651858.cd009497.pub3',     # Cochrane electrocoagulatie levermetastasen: hcc-ablatie
    '10.3390/cancers13071608',            # locoregionale behandeling gemetastaseerd pancreascarcinoom: ire-pancreas
}
BESLUITEN = {
 '10.1007/s00330-020-07634-7': ('opgenomen', 'meta-analyse 8 vergelijkende studies (792) chirurgie tegen ablatie stadium I NSCLC: geen verschil in overleving, betere DFS na 1 en 2 jaar na chirurgie, sublobaire resectie beter dan RFA; eerste meta-analyse tegen chirurgie op de kaart; latest en resultaatregel'),
 '10.1186/s13019-022-01766-1': ('opgenomen', 'meta-analyse 8 studies sublobaire resectie tegen ablatie stadium I: lokaal recidief 25,4% tegen 5,0%, OS HR 1,23 in het nadeel van ablatie; belangrijke ongunstige uitkomst; latest en resultaatregel'),
 '10.1002/jso.27108': ('opgenomen', 'retrospectief PSM (46 tegen 46) ablatie tegen resectie colorectale longmetastasen: 5-jaars OS 80% in beide groepen, opname half zo lang; enige directe vergelijking met chirurgie bij CRC-longmetastasen; latest en resultaatregel'),
 '10.1016/j.jvir.2023.06.014': ('opgenomen', 'prospectief eenarmig (97) MWA bij inoperabel stadium I vanaf 70 jaar: 1-jaars OS 99,0%, PFS 93,7%, follow-up 16 maanden; prospectieve MWA-data bij ouderen ontbraken; latest en resultaatregel'),
 '10.1016/j.jvir.2022.08.032': ('opgenomen', 'aanvullende analyse fase II MLCSG-0802 (70 patienten, 95 tumoren): marge <2 mm voorspelt lokale progressie (p=0,023); zelfde cohort als Radiology 2020 op de kaart maar andere vraag (marge); latest en resultaatregel'),
 '10.1111/codi.15113': ('opgenomen', 'RCT PulMiCC (93) metastasectomie tegen geen resectie bij CRC-longmetastasen: mediane OS 3,5 tegen 3,8 jaar (HR 0,93); bron van Treasure (J Thorac Dis 2021) en context voor de selectie achter overleving na longmetastase-ablatie; latest en lim'),
 '10.1016/j.jtho.2021.07.021': ('gezien_archief', 'ECLIPSE staat al op de kaart (core, link jto.org); resultaatregel in deze ronde gekwantificeerd met de cijfers uit het abstract'),
 '10.1007/s00330-023-09804-9': ('gezien_archief', 'secundaire analyse (prognostisch model, 148) van de fase III-RCT van Wei et al. (Eur Radiol 2020), die op de kaart staat; screening rct klopt niet voor deze publicatie'),
 '10.21037/atm-21-6256': ('gezien_archief', 'indirecte vergelijking van enkelarmige SBRT- (87) en RFA-studies (18); lokale controle na RFA niet monotoon (2-jaars 31%, 3-jaars 67%) en dus onbetrouwbaar; Laeseke et al. (Lung Cancer 2023) en de meta-analyse in Chin Med J 2022 op de kaart laten de vergelijking met SBRT beter zien'),
 '10.1186/s13019-022-02090-4': ('gezien_archief', 'meta-analyse 12 Chinese studies ablatie plus chemotherapie tegen chemotherapie (1282); de fase III-RCT van Wei et al. (Eur Radiol 2020) op de kaart laat dit beter zien'),
 '10.1016/j.resinv.2022.01.002': ('gezien_archief', 'meta-analyse 6 retrospectieve studies RFA tegen chirurgie, brede intervallen (gepoolde HR 1,47; 0,94 tot 2,32); Chan et al. (Eur Radiol 2021) en Li et al. (2022), nu opgenomen, zijn completer'),
 '10.1080/02656736.2022.2038281': ('gezien_archief', 'SEER PSM ablatie plus chemotherapie tegen chemotherapie stadium IV (150 tegen 445); de fase III-RCT van Wei et al. op de kaart is sterker bewijs'),
 '10.1080/02656736.2022.2136410': ('gezien_archief', 'PSM 35 tegen 35 MWA tegen sublobaire resectie bij subpleuraal stadium I: slechtere lokale controle na MWA, overleving gelijk; klein; de opgenomen meta-analyses en Yim et al. (Cancer Imaging 2024) laten dit beter zien'),
 '10.1080/02656736.2021.1885755': ('gezien_archief', 'nomogram pleuravocht na MWA (496), voorspelmodel uit een Chinees centrum; screening rct onjuist; complicatiecijfers staan op de kaart via Nguyenhuy et al.'),
 '10.1080/02656736.2021.1902000': ('gezien_archief', 'nomogram pneumothorax na MWA (552; pneumothorax 27,9%), zelfde centrum en overlappende cohorten als de andere nomogramstudies; gepoolde complicatiecijfers van Nguyenhuy et al. op de kaart'),
 '10.1080/02656736.2021.1976852': ('gezien_archief', 'nomogram lokale progressie na MWA (304), zelfde centrum; voorspellers (vaten van 3 mm of meer, diameter) bekend; He et al. en Laeseke et al. op de kaart'),
 '10.1080/02656736.2021.1914353': ('gezien_archief', 'nomogram overleving na MWA (234), zelfde centrum en overlappende cohorten; voegt niets toe aan de kaart'),
 '10.1111/1759-7714.14125': ('gezien_archief', 'MWA bij NSCLC met invasie van een aangrenzende kwab (319, waarvan 34 ALI), zelfde centrum en tijdvak als de nomogramstudies; subgroep te klein'),
 '10.7150/jca.51413': ('gezien_archief', 'SEER RFA (191) tegen SBRT (6004) stadium IA, geen verschil in overleving; Uhlig et al. (Radiology 2018, NCDB, 1102 ablaties) en de meta-analyse in Chin Med J 2022 op de kaart laten hetzelfde groter zien'),
 '10.3390/cancers13205202': ('gezien_archief', 'narratieve review thermale ablatie bij oligometastatisch NSCLC, geen eigen getallen; screening rct onjuist; overzichtsartikel staat al op de kaart'),
 '10.21037/jtd.2020.03.106': ('gezien_archief', 'kritisch opiniestuk (Treasure) over het gebrek aan bewijs voor metastasectomie en ablatie, geen eigen data; de onderliggende RCT PulMiCC (Colorectal Dis 2020) is in deze ronde opgenomen'),
 '10.3779/j.issn.1009-3419.2021.104.09': ('gezien_archief', 'SEER PSM 228 tegen 228 ablatie tegen sublobaire resectie stadium IA, betere overleving na resectie (HR 0,605); Yim et al. (Cancer Imaging 2024, SEER) en de nu opgenomen meta-analyses laten dit beter zien'),
 '10.3390/jcm12082974': ('afgewezen', 'buiten IR: postoperatieve pijnbestrijding na open nefrectomie'),
 '10.31083/j.rcm2406171': ('afgewezen', 'geen oncologie: pulmonaalvene-isolatie bij atriumfibrilleren'),
 '10.1161/jaha.122.027795': ('afgewezen', 'geen oncologie: pulmonaalvene-isolatie bij atriumfibrilleren'),
 '10.1080/02656736.2023.2225817': ('afgewezen', 'zwak bewijs: SEER, thermale ablatie tegen geen ablatie bij inoperabel longcarcinoid; controlegroep zonder lokale behandeling, confounding by indication, abstract deels onleesbaar'),
 '10.1155/2022/4016081': ('afgewezen', 'zwak bewijs: 30 patienten, RFA met of zonder 125I-zaadjes, vaag eindpunt (effective rate) en 9 maanden follow-up'),
 '10.1080/14737167.2022.2050217': ('afgewezen', 'geen getallen: systematische review kosteneffectiviteit van SBRT, geen ablatie-uitkomsten'),
 '10.1155/2022/8157157': ('afgewezen', 'zwak bewijs: acupunctuur plus radiofrequente chirurgie met botmarkers, geen ablatie-uitkomst'),
 '10.3389/fonc.2022.1028132': ('afgewezen', 'geen getallen: narratieve review lokale therapie oligometastatisch NSCLC; screening rct onjuist'),
 '10.1080/02656736.2022.2154577': ('afgewezen', 'zwak bewijs: SEER, 105 ablaties bij inoperabel stadium III tegen radiotherapie; geen gangbare indicatie, behandelintentie en systemische therapie onbekend'),
 '10.3389/fbioe.2022.1011753': ('afgewezen', 'zwak bewijs: MRI- tegen CT-geleide MWA, 45 prospectief tegen historisch cohort, inconsistente statistiek (12% versus 51% met p=0,185)'),
 '10.1007/s00270-022-03223-x': ('afgewezen', 'geen getallen: auteursreactie op commentaar; de meta-analyse van Nguyenhuy et al. staat op de kaart'),
 '10.3389/fonc.2022.984932': ('afgewezen', 'zwak bewijs: SEER, ablatie tegen geen ablatie bij niet-geopereerd stadium II-III; heterogene controlegroep, confounding by indication'),
 '10.1097/md.0000000000029053': ('afgewezen', 'buiten IR: fotodynamische therapie (SEER-Medicare); ablatie alleen als vergelijking voor tijd tot vervolgbehandeling'),
 '10.1155/2021/6624429': ('afgewezen', 'zwak bewijs: meta-analyse van 9 Chinese RCT\'s met alleen responsmaten, inconsistente rapportage (negatieve RR\'s) in het abstract'),
 '10.21037/tlcr-20-994': ('afgewezen', 'geen getallen: narratieve review timing lokale therapie oligometastatisch NSCLC, vooral radiotherapie'),
 '10.21037/jtd-2019-pm-09': ('afgewezen', 'geen getallen: narratieve chirurgische review longmetastasen'),
}


def main():
    titels = {}
    for j in range(2019, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dl = (it.get('doi') or '').lower()
            if dl in BESLUITEN:
                titels.setdefault(dl, (it['titel'].rstrip('.'), it.get('pmid')))
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        titel = titels[p['doi'].lower()][0]
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([titel, venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([titel, venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for veld, taal, oud, nieuw in VERVANG:
        lst = c[taal][veld]
        if any(nieuw in x for x in lst if isinstance(x, str)):
            continue
        idx = [i for i, x in enumerate(lst) if isinstance(x, str) and oud in x]
        if not idx:
            sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
        lst[idx[0]] = lst[idx[0]].replace(oud, nieuw, 1)
        wijz.append(f'{veld}/{taal} vervangen')

    for veld, anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal][veld]
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if isinstance(x, str) and x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'{veld}/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        titel, pmid = titels.get(doi.lower(), ('', None))
        r = {'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            r['pmid'] = str(pmid)
        g.append(r)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    # bestaande publicaties op de kaart zonder correctie, nagelezen in de abstracts in de repo
    pc['pubs'].setdefault('jto.org/article/s1556-0864(21)02336-4/fulltext', {
        'gmax': 3.5, 'nmax': 5,
        'bewijs': ['included patients treated with CA if they had one to five metastatic lung tumors, each with a diameter of less than or equal to 3.5 cm'],
        'door': DOOR})
    pc['pubs'].setdefault('jvir.org/article/s1051-0443(25)00661-x/fulltext', {'geen': True, 'door': DOOR})
    pc['pubs'].setdefault('link.springer.com/article/10.1007/s11604-022-01302-0', {'geen': True, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'open gelaten:', len(OPEN_GELATEN))


if __name__ == '__main__':
    main()
