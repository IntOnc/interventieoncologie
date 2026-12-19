#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-tace (ronde 4, werker 1): de volgende 40 open niveau-A-items van 2024,
# na archief_hcc-tace_2026-12-19.py, _w2b.py, _r2.py en _r3w1.py.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2024.json; volledige teksten waren
# voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord (PubMed).
# Sorteersleutel: maand niet in de bestanden, geschat uit de PMID-volgorde.
# Populatie: alle publicaties van hcc-tace staan al in pipeline/populatie-correcties.json (geen 'auto' meer over);
# alleen de vier nieuwe zijn toegevoegd.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


AFKORTINGEN = {
    'Hepatology Research': 'Hepatol Res',
    "Langenbeck's Archives of Surgery": 'Langenbecks Arch Surg',
}

PUBS = [
    dict(lijst='latest',
         titel='External Beam Radiation therapy After Transarterial Chemoembolization Versus Transarterial Chemoembolization Alone for Treatment of Inoperable Hepatocellular Carcinoma: A Randomized Phase 3 Trial',
         tijdschrift='International Journal of Radiation Oncology Biology Physics', jaar=2024, doi='10.1016/j.ijrobp.2024.09.021', sk=202409, auteur='Chen et al.',
         score={'d': 'rct3', 'n': 74, 'mc': 1, 'cmp': 1},
         vs=['tace+radiotherapie', 'tace'], vsreden='externe radiotherapie na TACE tegenover TACE alleen',
         nl='<b>Opzet:</b> gerandomiseerde multicentrische fase 3-trial (2017 tot 2022) bij 74 patiënten met inoperabel HCC beperkt tot de lever, zonder vasculaire invasie; na 2 TACE-cycli gerandomiseerd naar TACE gevolgd door externe radiotherapie (35; mediaan 5500 cGy in 15 fracties) of TACE alleen (39); primair eindpunt totale overleving. De trial werd wegens trage inclusie vroegtijdig gesloten. <b>Resultaten:</b> mediane duur van lokale controle niet bereikt met radiotherapie erbij tegen 13,1 maanden met TACE alleen (p<0,001); progressievrije overleving 15,4 tegen 11,6 maanden (p=0,072) en mediane totale overleving 47,1 tegen 36,8 maanden (p=0,654), beide niet significant; toxiciteit vergelijkbaar. <b>Betekenis:</b> radiotherapie na TACE verbetert de lokale controle, maar de trial toont geen winst in totale overleving, het primaire eindpunt. Door de vroegtijdige sluiting heeft hij te weinig power om een verschil uit te sluiten; de conclusie van de auteurs dat de combinatie een standaardoptie kan zijn, gaat verder dan de data.',
         en='<b>Design:</b> randomised multicentre phase 3 trial (2017 to 2022) of 74 patients with inoperable HCC confined to the liver, without vascular invasion; after 2 cycles of TACE randomised to TACE followed by external-beam radiotherapy (35; median 5500 cGy in 15 fractions) or TACE alone (39); primary end point overall survival. The trial was closed early because of slow accrual. <b>Results:</b> median duration of local control not reached with radiotherapy added versus 13.1 months with TACE alone (p<0.001); progression-free survival 15.4 versus 11.6 months (p=0.072) and median overall survival 47.1 versus 36.8 months (p=0.654), both not significant; similar toxicity. <b>Meaning:</b> radiotherapy after TACE improves local control, but the trial shows no gain in overall survival, the primary end point. Because of the early closure it is underpowered to exclude a difference; the authors\' conclusion that the combination can be a standard option goes beyond the data.',
         vgl_nl='Lokale controle beter met externe radiotherapie na TACE (mediaan niet bereikt tegen 13,1 maanden; p<0,001); progressievrije overleving 15,4 tegen 11,6 maanden (p=0,072) en totale overleving 47,1 tegen 36,8 maanden (p=0,654) niet significant verschillend; 74 patiënten, vroegtijdig gesloten.',
         vgl_en='Better local control with external-beam radiotherapy after TACE (median not reached versus 13.1 months; p<0.001); progression-free survival 15.4 versus 11.6 months (p=0.072) and overall survival 47.1 versus 36.8 months (p=0.654) not significantly different; 74 patients, closed early.',
         pop={'geen': True, 'bewijs': ['74 HCC patients with tumors confined to the liver without vascular invasion'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Exploratory prospective, randomized phase II study of neoadjuvant transcatheter arterial chemoembolization plus surgery versus surgery alone for large hepatocellular carcinoma (CSGO-HBP-005): Clinical Study Group of Osaka University, Hepato-Biliary-Pancreatic Group',
         tijdschrift='Hepatology Research', jaar=2024, doi='10.1111/hepr.14013', sk=202401, auteur='Kobayashi et al.',
         score={'d': 'rct', 'n': 60, 'mc': 1, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='neoadjuvante TACE plus resectie tegenover directe resectie bij HCC groter dan 5 cm',
         nl='<b>Opzet:</b> verkennende gerandomiseerde multicentrische fase 2-trial van de Clinical Study Group of Osaka University bij resectabel HCC groter dan 5 cm: neoadjuvante TACE gevolgd door resectie tegen directe resectie, 30 patiënten per arm; primair eindpunt ziektevrije overleving na 2 jaar. <b>Resultaten:</b> 2-jaars ziektevrije overleving 56,7% tegen 56,1%, 2-jaarsoverleving 80,0% tegen 89,9% en resectiegraad 93,3% tegen 90,0%; mediane necrose na TACE 90,0%; de operatie volgde mediaan 48 tegen 29 dagen na randomisatie (p<0,001), zonder verschil in postoperatieve morbiditeit; minder invasie van de levervene in het resectiepreparaat na TACE (3,6% tegen 22,2%; p=0,0380). <b>Betekenis:</b> neoadjuvante TACE gaf geen langere ziektevrije overleving, maar het uitstel van de operatie ging ook niet samen met meer morbiditeit of progressie. Klein en verkennend: een klinisch relevant verschil is hiermee niet uit te sluiten, en de getallen voor totale overleving zijn te klein voor een conclusie.',
         en='<b>Design:</b> exploratory randomised multicentre phase 2 trial of the Clinical Study Group of Osaka University in resectable HCC larger than 5 cm: neoadjuvant TACE followed by resection versus upfront resection, 30 patients per arm; primary end point 2-year disease-free survival. <b>Results:</b> 2-year disease-free survival 56.7% versus 56.1%, 2-year overall survival 80.0% versus 89.9% and resection rate 93.3% versus 90.0%; median necrosis after TACE 90.0%; surgery followed a median of 48 versus 29 days after randomisation (p<0.001), with no difference in postoperative morbidity; less hepatic vein invasion in the resection specimen after TACE (3.6% versus 22.2%; p=0.0380). <b>Meaning:</b> neoadjuvant TACE did not prolong disease-free survival, but the delay of surgery was not associated with more morbidity or progression either. Small and exploratory: a clinically relevant difference cannot be excluded, and the overall survival numbers are too small for a conclusion.',
         vgl_nl='Bij resectabel HCC groter dan 5 cm (30 patiënten per arm) 2-jaars ziektevrije overleving 56,7% met neoadjuvante TACE tegen 56,1% met directe resectie, zonder meer postoperatieve morbiditeit; verkennende fase 2-trial.',
         vgl_en='In resectable HCC larger than 5 cm (30 patients per arm) 2-year disease-free survival 56.7% with neoadjuvant TACE versus 56.1% with upfront resection, with no more postoperative morbidity; exploratory phase 2 trial.',
         pop={'gmin': 5.0, 'bewijs': ['neoadjuvant TACE followed by surgery (TACE + surgery) or upfront surgery for hepatocellular carcinoma >5 cm'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Radiotherapy is superior to transarterial chemoembolization as adjuvant therapy after narrow-margin hepatectomy in patients with hepatocellular carcinoma: A single-center prospective randomized study',
         tijdschrift="Langenbeck's Archives of Surgery", jaar=2024, doi='10.1007/s00423-024-03249-4', sk=202403, auteur='Bai et al.',
         score={'d': 'rct', 'n': 72, 'cmp': 1},
         vs=['tace', 'radiotherapie'], vsreden='adjuvante TACE tegenover adjuvante radiotherapie na hepatectomie met smalle marge',
         nl='<b>Opzet:</b> gerandomiseerde eencentrumstudie in China (Nanning, 2017 tot 2019) bij 72 patiënten met HCC na hepatectomie met een smalle snijmarge: adjuvante TACE (48) tegen adjuvante radiotherapie (24); eindpunten totale en progressievrije overleving, recidiefpatroon, kosten en veiligheid. <b>Resultaten:</b> 1-, 3- en 5-jaarsoverleving 93,8%, 75,9% en 63,4% na TACE tegen 87,5%, 79,0% en 62,5% na radiotherapie (p=0,071), en ook de progressievrije overleving verschilde niet significant (p=0,071); na TACE vaker intrahepatisch recidief (52,1% tegen 20,8%; p=0,011) en recidief aan de snijrand of diffuus (16,7% tegen 0%), maar minder extrahepatisch recidief (14,6% tegen 37,5%; p=0,034); de totale behandelduur was korter na TACE (13,3 tegen 41,29 dagen), de opname langer (15,1 tegen 11,8 dagen) en de kosten ruim de helft hoger; bijwerkingen vergelijkbaar. <b>Betekenis:</b> geen verschil in overleving tussen beide adjuvante opties, wel minder intrahepatisch recidief na radiotherapie. Klein en eencentrum, met een ongelijke verdeling over de armen (48 tegen 24) die het abstract niet verklaart; de titel ("superior") gaat verder dan de overlevingsdata.',
         en='<b>Design:</b> randomised single-centre study in China (Nanning, 2017 to 2019) of 72 patients with HCC after narrow-margin hepatectomy: adjuvant TACE (48) versus adjuvant radiotherapy (24); end points overall and progression-free survival, recurrence pattern, cost and safety. <b>Results:</b> 1-, 3- and 5-year overall survival 93.8%, 75.9% and 63.4% after TACE versus 87.5%, 79.0% and 62.5% after radiotherapy (p=0.071), and progression-free survival did not differ significantly either (p=0.071); after TACE more intrahepatic recurrence (52.1% versus 20.8%; p=0.011) and marginal or diffuse recurrence (16.7% versus 0%), but less extrahepatic recurrence (14.6% versus 37.5%; p=0.034); overall treatment duration was shorter after TACE (13.3 versus 41.29 days), hospital stay longer (15.1 versus 11.8 days) and cost more than half higher; similar adverse events. <b>Meaning:</b> no difference in survival between the two adjuvant options, but less intrahepatic recurrence after radiotherapy. Small and single-centre, with an unequal split between the arms (48 versus 24) that the abstract does not explain; the title ("superior") goes beyond the survival data.',
         vgl_nl='Na hepatectomie met smalle marge (72 patiënten) geen verschil in totale overleving tussen adjuvante TACE en radiotherapie (5 jaar 63,4% tegen 62,5%; p=0,071), wel vaker intrahepatisch recidief na TACE (52,1% tegen 20,8%; p=0,011); eencentrum.',
         vgl_en='After narrow-margin hepatectomy (72 patients) no difference in overall survival between adjuvant TACE and radiotherapy (5 years 63.4% versus 62.5%; p=0.071), but more intrahepatic recurrence after TACE (52.1% versus 20.8%; p=0.011); single-centre.',
         pop={'geen': True, 'bewijs': ['as postoperative adjuvant therapy after narrow-margin hepatectomy in hepatocellular carcinoma (HCC) patients'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Immune checkpoint inhibitors and anti-vascular endothelial growth factor antibody/tyrosine kinase inhibitors with or without transarterial chemoembolization as first-line treatment for advanced hepatocellular carcinoma (CHANCE2201): a target trial emulation study',
         tijdschrift='EClinicalMedicine', jaar=2024, doi='10.1016/j.eclinm.2024.102622', sk=202405, auteur='Jin et al.',
         score={'d': 'retro', 'n': 1244, 'mc': 1, 'cmp': 1},
         vs=['tace+systemisch', 'systemisch'], vsreden='TACE plus immuuntherapie en anti-VEGF tegenover immuuntherapie en anti-VEGF alleen bij gevorderd HCC',
         nl='<b>Opzet:</b> landelijke Chinese retrospectieve multicenterstudie volgens het target-trial-emulatiekader (CHANCE2201; 2018 tot 2022) bij 1244 patiënten met gevorderd HCC die eerstelijns een checkpointremmer met een anti-VEGF-antilichaam of tyrosinekinaseremmer kregen, met TACE (802) of zonder (442); correctie met gestabiliseerde inverse kansweging; primair eindpunt totale overleving, mediane follow-up 21,1 en 20,6 maanden. <b>Resultaten:</b> mediane totale overleving 22,6 tegen 15,9 maanden (aHR 0,63; 95%-BI 0,53 tot 0,75) en progressievrije overleving 9,9 tegen 7,4 maanden (aHR 0,74); objectieve respons (RECIST 1.1) 41,2% tegen 22,9%; bijwerkingen van graad 3 of hoger bij 22,2% tegen 18,1%. <b>Betekenis:</b> de grootste niet-gerandomiseerde vergelijking van TACE bovenop systemische therapie bij gevorderd HCC wijst op een langere overleving, in dezelfde richting als de gerandomiseerde trial LAUNCH met lenvatinib. Ondanks de weging kan selectie op niet gemeten kenmerken meespelen, en de studie komt alleen uit China; gerandomiseerde bevestiging met immuuntherapie ontbreekt.',
         en='<b>Design:</b> nationwide Chinese retrospective multicentre study following the target trial emulation framework (CHANCE2201; 2018 to 2022) of 1244 patients with advanced HCC who received first-line checkpoint inhibitor therapy with an anti-VEGF antibody or tyrosine kinase inhibitor, with TACE (802) or without (442); adjustment with stabilised inverse probability of treatment weighting; primary end point overall survival, median follow-up 21.1 and 20.6 months. <b>Results:</b> median overall survival 22.6 versus 15.9 months (aHR 0.63; 95% CI 0.53 to 0.75) and progression-free survival 9.9 versus 7.4 months (aHR 0.74); objective response (RECIST 1.1) 41.2% versus 22.9%; grade 3 or higher adverse events in 22.2% versus 18.1%. <b>Meaning:</b> the largest non-randomised comparison of TACE added to systemic therapy in advanced HCC points to longer survival, in the same direction as the randomised LAUNCH trial with lenvatinib. Despite the weighting, selection on unmeasured characteristics may play a role, and the study comes from China only; randomised confirmation with immunotherapy is lacking.',
         vgl_nl='Bij gevorderd HCC (1244 patiënten, gewogen target-trial-emulatie) mediane totale overleving 22,6 tegen 15,9 maanden met TACE bovenop immuuntherapie en een anti-VEGF-middel (aHR 0,63), bijwerkingen van graad 3 of hoger 22,2% tegen 18,1%; niet gerandomiseerd.',
         vgl_en='In advanced HCC (1244 patients, weighted target trial emulation) median overall survival 22.6 versus 15.9 months with TACE added to immunotherapy and an anti-VEGF agent (aHR 0.63), grade 3 or higher adverse events 22.2% versus 18.1%; not randomised.',
         pop={'geen': True, 'bewijs': ['as first-line treatment for advanced HCC'], 'door': DOOR}),
]

NIEUW_VGL = {
    # nieuwe samenvatting voor het paar TACE plus radiotherapie tegen TACE
    'tace+radiotherapie|tace': (
        'In een gerandomiseerde multicentrische fase 3-trial (74 patiënten met inoperabel HCC zonder vasculaire invasie, vroegtijdig gesloten wegens trage inclusie) gaf externe radiotherapie na TACE een betere lokale controle dan TACE alleen (mediaan niet bereikt tegen 13,1 maanden; p<0,001), met vergelijkbare toxiciteit. De progressievrije overleving (15,4 tegen 11,6 maanden; p=0,072) en de totale overleving, het primaire eindpunt (47,1 tegen 36,8 maanden; p=0,654), waren niet significant langer (Chen et al., Int J Radiat Oncol Biol Phys 2024). Dit berust op één kleine trial met te weinig power voor overleving.',
        'In a randomised multicentre phase 3 trial (74 patients with inoperable HCC without vascular invasion, closed early because of slow accrual), external-beam radiotherapy after TACE gave better local control than TACE alone (median not reached versus 13.1 months; p<0.001), with similar toxicity. Progression-free survival (15.4 versus 11.6 months; p=0.072) and overall survival, the primary end point (47.1 versus 36.8 months; p=0.654), were not significantly longer (Chen et al., Int J Radiat Oncol Biol Phys 2024). This rests on one small trial underpowered for survival.'),
}

# (pad, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. vgl_sam preoperatieve TACE: er is nu een (kleine) gerandomiseerde trial
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'nl',
     'Preoperatieve TACE bij resectabel HCC is alleen in retrospectieve, gecorrigeerde cohorten onderzocht, met tegenstrijdige uitkomsten.',
     'Preoperatieve TACE bij resectabel HCC is vooral in retrospectieve, gecorrigeerde cohorten onderzocht, met tegenstrijdige uitkomsten.'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'en',
     'Preoperative TACE for resectable HCC has only been studied in retrospective, adjusted cohorts, with conflicting results.',
     'Preoperative TACE for resectable HCC has mainly been studied in retrospective, adjusted cohorts, with conflicting results.'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'nl',
     'Voor preoperatieve TACE ontbreekt gerandomiseerd bewijs.',
     'Gerandomiseerd is preoperatieve TACE alleen in een kleine verkennende fase 2-trial onderzocht (HCC groter dan 5 cm, 30 patiënten per arm): de 2-jaars ziektevrije overleving was 56,7% tegen 56,1% bij directe resectie, zonder meer postoperatieve morbiditeit (Kobayashi et al., Hepatol Res 2024).'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'en',
     'For preoperative TACE randomised evidence is lacking.',
     'Preoperative TACE has been randomised only in a small exploratory phase 2 trial (HCC larger than 5 cm, 30 patients per arm): 2-year disease-free survival was 56.7% versus 56.1% with upfront resection, with no more postoperative morbidity (Kobayashi et al., Hepatol Res 2024).'),
    # 2. vgl_sam TACE tegen radiotherapie: gerandomiseerde adjuvante vergelijking
    (('vgl_sam', 'tace|radiotherapie'), 'nl',
     'De trials zijn klein en verschillen in dosis en indicatie (definitieve behandeling of brug naar transplantatie of chirurgie).',
     'De trials zijn klein en verschillen in dosis en indicatie (definitieve behandeling of brug naar transplantatie of chirurgie). Als adjuvante behandeling na hepatectomie met een smalle snijmarge vond een kleine gerandomiseerde eencentrumstudie (72 patiënten) geen verschil in totale overleving tussen TACE en radiotherapie (p=0,071), wel vaker intrahepatisch recidief na TACE (52,1% tegen 20,8%; Bai et al., Langenbecks Arch Surg 2024).'),
    (('vgl_sam', 'tace|radiotherapie'), 'en',
     'The trials are small and differ in dose and indication (definitive treatment or bridge to transplantation or surgery).',
     'The trials are small and differ in dose and indication (definitive treatment or bridge to transplantation or surgery). As adjuvant treatment after narrow-margin hepatectomy, a small randomised single-centre study (72 patients) found no difference in overall survival between TACE and radiotherapy (p=0.071), but more intrahepatic recurrence after TACE (52.1% versus 20.8%; Bai et al., Langenbecks Arch Surg 2024).'),
    # 3. vgl_sam TACE plus systemisch tegen systemisch: CHANCE2201
    (('vgl_sam', 'tace+systemisch|systemisch'), 'nl',
     'Twee Chinese retrospectieve multicenterstudies met correctie voor verschillen wijzen in dezelfde richting bij immuuntherapie:',
     'De grootste niet-gerandomiseerde vergelijking, de Chinese target-trial-emulatie CHANCE2201 (1244 patiënten, gewogen), wijst op een langere mediane totale overleving met TACE bovenop een checkpointremmer met een anti-VEGF-middel: 22,6 tegen 15,9 maanden (aHR 0,63), met bijwerkingen van graad 3 of hoger bij 22,2% tegen 18,1% (Jin et al., EClinicalMedicine 2024). Twee Chinese retrospectieve multicenterstudies met correctie voor verschillen wijzen in dezelfde richting bij immuuntherapie:'),
    (('vgl_sam', 'tace+systemisch|systemisch'), 'en',
     'Two Chinese retrospective multicentre studies adjusted for differences point the same way with immunotherapy:',
     'The largest non-randomised comparison, the Chinese target trial emulation CHANCE2201 (1244 patients, weighted), points to longer median overall survival with TACE added to a checkpoint inhibitor with an anti-VEGF agent: 22.6 versus 15.9 months (aHR 0.63), with grade 3 or higher adverse events in 22.2% versus 18.1% (Jin et al., EClinicalMedicine 2024). Two Chinese retrospective multicentre studies adjusted for differences point the same way with immunotherapy:'),
]

BESLUITEN = {
 # opgenomen
 '10.1016/j.ijrobp.2024.09.021': ('opgenomen', 'multicentrische fase 3-RCT (74, vroegtijdig gesloten) EBRT na TACE tegen TACE: lokale controle beter (p<0,001), PFS 15,4 tegen 11,6 mnd (p=0,072) en OS 47,1 tegen 36,8 mnd (p=0,654) niet significant; negatief op primair eindpunt. Geen ander cohort gevonden (mogelijk_zelfde_cohort_als verwees naar zichzelf)'),
 '10.1111/hepr.14013': ('opgenomen', 'verkennende multicentrische fase 2-RCT (30 per arm) neoadjuvante TACE plus resectie tegen directe resectie bij HCC >5 cm: 2-jaars DFS 56,7% tegen 56,1%; enige gerandomiseerde bewijs voor preoperatieve TACE op de pagina, negatief'),
 '10.1007/s00423-024-03249-4': ('opgenomen', 'eencentrum-RCT (72; 48 tegen 24) adjuvante TACE tegen radiotherapie na hepatectomie met smalle marge: OS niet verschillend (p=0,071), intrahepatisch recidief 52,1% tegen 20,8% na TACE; niet hetzelfde cohort als 10.3389/fonc.2020.01205 (retrospectief, TACE plus RT tegen RT bij macrovasculaire invasie)'),
 '10.1016/j.eclinm.2024.102622': ('opgenomen', 'target-trial-emulatie CHANCE2201 (1244, sIPTW) TACE plus ICI en anti-VEGF tegen ICI en anti-VEGF bij gevorderd HCC: OS 22,6 tegen 15,9 mnd (aHR 0,63); grootste gecorrigeerde vergelijking. Ander cohort en andere vraag dan CHANCE2202 (10.1016/j.eclinm.2026.103766, intermediair HCC, TACE plus systemisch tegen TACE), dat al op de pagina staat'),
 # overige 2024
 '10.1200/jco.2024.42.3_suppl.lba432': ('gezien_archief', 'dubbel: congresabstract (ASCO GI 2024) van EMERALD-1; de volledige publicatie (Lancet 2025) staat op de pagina'),
 '10.1177/15347354241293790': ('afgewezen', 'buiten IR: meta van RCTs naar ginsenosiden als adjuvans bij TACE, chirurgie of chemotherapie; lage kwaliteit van de studies'),
 '10.31557/apjcp.2024.25.9.3073': ('gezien_archief', 'gerandomiseerde pilot (42) TACE plus SBRT tegen TACE bij BCLC B: PFS 16 tegen 11 mnd (p=0,003), OS niet bereikt; te klein; de fase 3-trial EBRT na TACE (Chen et al., 10.1016/j.ijrobp.2024.09.021) is opgenomen'),
 '10.1016/j.heliyon.2024.e25237': ('afgewezen', 'prognostische factor (lichaamssamenstelling, sarcopenie HR 1,38), geen vergelijking van behandelingen'),
 '10.20960/nh.05136': ('afgewezen', 'buiten IR: voedingsinterventie na TACE (56), alleen p-waarden'),
 '10.1097/md.0000000000035929': ('afgewezen', 'buiten IR: verpleegkundige interventie rond TACE (86), surrogaatuitkomsten'),
 '10.4251/wjgo.v16.i7.3308': ('afgewezen', 'zwak bewijs: gepoolde eenarmige uitkomsten TACE plus TKI plus ICI (29 studies, 1754), geen vergelijking'),
 '10.1002/14651858.cd012757.pub2': ('afgewezen', 'buiten kaart: Cochrane-review TACE tegen systemische chemotherapie bij colorectale levermetastasen (3 RCTs, 234; zeer lage zekerheid); geen kaart voor TACE bij colorectale levermetastasen'),
 '10.1177/17588359241297080': ('afgewezen', 'prognostische score (AFCRPLITY) bij intra-arteriele therapie plus immuuntherapie, retrospectief; geen behandelvergelijking'),
 '10.1016/j.intimp.2024.111947': ('afgewezen', 'zwak bewijs: beschrijvende real-world studie eerstelijns PD-1-remmers (480), groepen niet vergelijkbaar'),
 '10.1038/s41598-024-53711-y': ('afgewezen', 'predictiemodel postembolisatiesyndroom, retrospectief (258); screening rct onjuist'),
 '10.1001/jamaoncol.2024.4085': ('afgewezen', 'buiten kaart: SBRT plus immuuntherapie (63, 49 met eenmalige TACE vooraf); vraag gaat over SBRT en complete respons, niet over TACE'),
 '10.21037/jgo-23-992': ('afgewezen', 'zwak bewijs: RCT (40) occlusie-TACE tegen cTACE met alleen complete respons tot 3 maanden als uitkomst'),
 '10.1200/jco.2024.42.16_suppl.4102': ('uitgesteld', 'congresabstract (ASCO 2024) van een eencentrum-RCT (90) SBRT plus TACE plus TKI tegen TACE plus TKI bij portatrombus: OS 17,93 tegen 9,61 mnd; HR in abstract >1 gecodeerd; wachten op volledige publicatie'),
 '10.21037/jgo-24-2': ('afgewezen', 'predictiemodel pijn na TACE, retrospectief (255); screening rct onjuist'),
 '10.1016/j.gassur.2024.05.018': ('afgewezen', 'buiten kaart: overzicht van geruptureerd HCC zonder eigen meta-analyse; hoort hooguit bij tumorbloeding'),
 '10.1111/liv.15831': ('gezien_archief', 'eenarmige fase 2 (30) lenvatinib plus sintilimab plus TACE bij BCLC C: PFS 8,0 mnd; geen vergelijking; LAUNCH (RCT) staat op de pagina. Ander cohort dan de genoemde retrospectieve studies'),
 '10.1186/s40001-024-02053-6': ('afgewezen', 'zwak bewijs: retrospectieve vergelijking van twee infusieregimes bij portatrombus, aantallen in abstract onduidelijk (248 tegen 60 plus 74); hoort bij haic-hcc'),
 '10.3389/fimmu.2024.1487353': ('afgewezen', 'geen getallen: netwerkmeta van 8 RCTs adjuvante behandelingen, geen effectgrootten in abstract'),
 '10.19540/j.cnki.cjcmm.20240409.501': ('afgewezen', 'buiten IR: Chinese patentgeneesmiddelen naast TACE'),
 '10.3390/curroncol32010017': ('gezien_archief', 'prospectief cohort (212 van 904) misselijkheid en braken na TACE bij 42%, risicofactoren; bijwerkingenprofiel, voegt niets toe aan de keuze voor TACE'),
 '10.1080/13880209.2024.2349042': ('afgewezen', 'buiten IR: scoping review rijstzemelpreparaat (RBAC)'),
 '10.1111/1754-9485.13794': ('gezien_archief', 'retrospectief (477, PSM) SBRT alleen tegen SBRT na onvolledige TACE bij solitair recidief <=5 cm: lokale controle 88,6% tegen 89,6%; vraag gaat over SBRT, geen verschil'),
 '10.1007/s12672-024-00917-1': ('gezien_archief', 'eencentrum-PSM (456) TACE plus TKI plus ICI tegen TACE: OS 21,9 tegen 16,3 mnd; gerandomiseerde trials (EMERALD-1, LEAP-012) en CHANCE2202 staan op de pagina'),
 '10.1007/s00270-024-03712-1': ('afgewezen', 'prognostische factor (CONUT-score) na cTACE, geen behandelvergelijking'),
 '10.1097/js9.0000000000000941': ('gezien_archief', 'retrospectief multicentrisch (1686) resectie tegen TACE bij BCLC B: 2-jaars RFS 47,7% tegen 19,8%; RFS na TACE en resectie niet goed vergelijkbaar, HR-richting in abstract verwarrend, geen OS; doel is een risicoscore voor resectie. Signalering: de pagina heeft geen vergelijking resectie tegen TACE'),
 '10.1016/j.acra.2024.02.039': ('afgewezen', 'prognostische score (ABPS) bij TACE plus doelgerichte therapie bij portatrombus, geen behandelvergelijking'),
 '10.17998/jlc.2024.03.25': ('gezien_archief', 'retrospectief (483, PSM) resectie tegen TACE bij multinodulair BCLC A binnen Milaan: OS slechter na TACE (aHR 1,81); populatie hoort primair bij resectie of ablatie, geen absolute overlevingscijfers in abstract'),
 '10.3389/fphar.2024.1495343': ('afgewezen', 'buiten IR: traditionele Chinese geneeskunde naast TACE, geen effectgrootten'),
 '10.3389/fonc.2024.1483949': ('afgewezen', 'prognostische factor (TACE-refractairheid volgens CCI), geen behandelvergelijking'),
 '10.7150/jca.87435': ('gezien_archief', 'retrospectief multicentrisch PSM (1056) adjuvante TACE bij MVI: DFS 36 tegen 14 mnd; abstract afgekapt; gerandomiseerde adjuvante trials (Ma et al., Peng et al.) en Li et al. (MVI) staan op de pagina'),
 '10.2147/jhc.s455953': ('gezien_archief', 'retrospectief PSM (444) HAIC tegen TACE bij hoog-risico HCC: PFS 6,1 tegen 3,3 mnd, OS 10,3 tegen 8,2 mnd (p=0,303); RCT Li et al. (JCO 2022) staat op de pagina'),
 '10.1097/js9.0000000000001191': ('afgewezen', 'stratificatieschema (interne arterien op CT) voor adjuvante TACE, retrospectief; geen effectgrootten in abstract'),
 '10.4251/wjgo.v16.i12.4650': ('afgewezen', 'prognostisch nomogram (GGT/albumine) bij TACE, geen behandelvergelijking'),
 '10.18632/aging.205375': ('afgewezen', 'prognostische factor (sarcopenie, meta van 12 studies), geen behandelvergelijking'),
 '10.5306/wjco.v15.i3.447': ('afgewezen', 'geen getallen: meta van 8 gecontroleerde studies TACE plus portastent, geen effectgrootten in abstract'),
}


def zet(c, pad, taal, waarde=None):
    obj = c[taal]
    for p in pad[:-1]:
        obj = obj[p]
    if waarde is None:
        return obj[pad[-1]]
    obj[pad[-1]] = waarde


def main():
    titels = {}
    for it in json.load(open('data/archief/screening/2024.json'))['items']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    for k, v in AFKORTINGEN.items():
        d.setdefault('afkortingen', {}).setdefault(k, v)
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        if p.get('vgl_nl'):
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])

    for k, (nl, en) in NIEUW_VGL.items():
        if k not in c['nl']['vgl_sam']:
            c['nl']['vgl_sam'][k] = nl
            c['en']['vgl_sam'][k] = en
            wijz.append('vgl_sam/' + k)

    for pad, taal, oud, nieuw in VERVANG:
        cur = zet(c, pad, taal)
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        zet(c, pad, taal, cur.replace(oud, nieuw, 1))
        wijz.append(f'{"/".join(map(str, pad))}/{taal}')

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
