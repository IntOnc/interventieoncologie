#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart cca-arterieel (werker 4). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
# Sorteersleutel: maand onbekend in de archiefbestanden, dus JJJJ01 (zoals eerdere archiefrondes).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'cca-arterieel'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


def ntitel(t):
    return re.sub(r'[^a-z0-9]', '', (t or '').lower())


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest', titel='First-line chemotherapy with selective internal radiation therapy for intrahepatic cholangiocarcinoma: The French ACABi GERCOR PRONOBIL cohort',
         tijdschrift='JHEP Reports', jaar=2025, doi='10.1016/j.jhepr.2024.101279', sk=202501, auteur='Adamus et al.',
         score={'d': 'retro', 'n': 277, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse (Real-SIRTCCA) binnen het Franse landelijke observationele cohort ACABi-GERCOR-PRONOBIL: 277 patienten met gevorderd iCCA met beperkte of geen extrahepatische ziekte en eerstelijns gemcitabine plus platina, 88 met gelijktijdige SIRT en 189 met alleen chemotherapie (2007 tot 2023). In de chemotherapiegroep werden patienten met leverbetrokkenheid >50% en extrahepatische metastasen uitgesloten; correctie met propensity score en IPTW. <b>Resultaten:</b> chemotherapie met SIRT tegen alleen chemotherapie: mediane progressievrije overleving 10,8 versus 5,5 maanden (HR 0,54; 95%-BI 0,41 tot 0,71; p<0,0001), mediane totale overleving 22,5 versus 15,1 maanden (HR 0,76; 95%-BI 0,57 tot 1,01, een trend), objectieve respons 58,3% versus 28,5% en resectie 18,7% versus 8,8% (p=0,0279). Na IPTW was de totale overleving beter met SIRT (HR 0,70; 95%-BI 0,58 tot 0,85; p=0,0004), evenals de progressievrije overleving (HR 0,55) en het resectiepercentage (OR 2,94). <b>Betekenis:</b> de grootste vergelijkende studie van SIRT plus eerstelijns chemotherapie tegen chemotherapie alleen; niet gerandomiseerd, dus residuele selectie blijft mogelijk, en de auteurs vragen om gerandomiseerde bevestiging.',
         en='<b>Design:</b> retrospective analysis (Real-SIRTCCA) within the French nationwide observational cohort ACABi-GERCOR-PRONOBIL: 277 patients with advanced iCCA with limited or no extrahepatic disease and first-line gemcitabine plus platinum, 88 with concurrent SIRT and 189 with chemotherapy alone (2007 to 2023). In the chemotherapy group, patients with liver involvement >50% and extrahepatic metastases were excluded; adjustment with propensity score and IPTW. <b>Results:</b> chemotherapy with SIRT versus chemotherapy alone: median progression-free survival 10.8 versus 5.5 months (HR 0.54; 95% CI 0.41 to 0.71; p<0.0001), median overall survival 22.5 versus 15.1 months (HR 0.76; 95% CI 0.57 to 1.01, a trend), objective response 58.3% versus 28.5% and resection 18.7% versus 8.8% (p=0.0279). After IPTW overall survival was better with SIRT (HR 0.70; 95% CI 0.58 to 0.85; p=0.0004), as were progression-free survival (HR 0.55) and resection rate (OR 2.94). <b>Meaning:</b> the largest comparative study of SIRT plus first-line chemotherapy versus chemotherapy alone; not randomised, so residual selection remains possible, and the authors call for randomised confirmation.',
         pop={'geen': True, 'bewijs': ['advanced iCCA with limited or no extrahepatic disease, treated with first-line gemcitabine plus platinum chemotherapy +/- concurrent SIRT'], 'door': DOOR}),
    dict(lijst='core', titel='Transarterial Chemoembolization and Radioembolization for Unresectable Intrahepatic Cholangiocarcinoma-a Systemic Review and Meta-Analysis',
         tijdschrift='CardioVascular and Interventional Radiology', jaar=2021, doi='10.1007/s00270-021-02800-w', sk=202101, auteur='Mosconi et al.',
         score={'d': 'meta', 'n': 1695, 't': 'B'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 31 studies (1695 patienten) bij niet-resectabel iCCA, gepubliceerd tot maart 2020: 13 over TACE (906 patienten) en 18 over TARE (789 patienten). <b>Resultaten:</b> mediane overleving 14,2 maanden na TACE en 13,5 maanden na TARE, met een klein verschil na 1 jaar (d=0,112) en een verwaarloosbaar verschil na 2 en 3 jaar; objectieve respons 20,6% na TACE en 19,3% na TARE; klinische bijwerkingen vaker na TACE (58,5%) dan na TARE (43,0%). <b>Betekenis:</b> indirecte vergelijking van afzonderlijke studies met matige heterogeniteit tussen de groepen; geen van beide technieken gaf langere overleving, TARE gaf minder bijwerkingen, en de keuze hangt volgens de auteurs af van beschikbaarheid, leverfunctie en laesiegrootte.',
         en='<b>Design:</b> systematic review and meta-analysis of 31 studies (1695 patients) in unresectable iCCA, published up to March 2020: 13 on TACE (906 patients) and 18 on TARE (789 patients). <b>Results:</b> median survival 14.2 months after TACE and 13.5 months after TARE, with a small difference at 1 year (d=0.112) and a negligible difference at 2 and 3 years; objective response 20.6% after TACE and 19.3% after TARE; clinical adverse events more frequent after TACE (58.5%) than after TARE (43.0%). <b>Meaning:</b> indirect comparison of separate studies with moderate heterogeneity between the groups; neither technique gave longer survival, TARE had fewer adverse events, and according to the authors the choice depends on availability, liver function and lesion size.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='core', titel='Selective Internal Radiation Therapy with Yttrium-90 Resin Microspheres Followed by Gemcitabine plus Cisplatin for Unresectable Intrahepatic Cholangiocarcinoma: A Phase 2 Single-Arm Multicenter Clinical Trial',
         tijdschrift='Liver Cancer', jaar=2022, doi='10.1159/000525489', sk=202201, auteur='Chan et al.',
         score={'d': 'prosp', 'n': 24, 'mc': 1, 't': 'B'},
         nl='<b>Opzet:</b> eenarmige multicentrische fase 2-studie (NCT02167711) bij niet-resectabel iCCA: SIRT met resin-Y-90-microsferen (120 Gy op de tumor), gevolgd door gemcitabine en cisplatine; 31 patienten gescreend en 24 ingesloten. <b>Resultaten:</b> mediane overleving 13,6 maanden (95%-BI 5,4 tot 21,6) in de intention-to-treat-populatie. Alle 24 kregen SIRT, maar 8 kregen geen chemotherapie, onder meer door snelle progressie (4). Bij de 16 die wel chemotherapie kregen was de mediane overleving 21,6 maanden en de mediane progressievrije overleving 9 maanden. Respons 25% en ziektecontrole 75%; graad 3 of hoger behandelgerelateerde bijwerkingen bij minder dan 10%. <b>Betekenis:</b> SIRT voorafgaand aan chemotherapie is haalbaar, maar een derde van de patienten kwam niet aan chemotherapie toe; klein en zonder controlegroep, de beste volgorde van SIRT en chemotherapie blijft open.',
         en='<b>Design:</b> single-arm multicentre phase 2 trial (NCT02167711) in unresectable iCCA: SIRT with resin Y-90 microspheres (120 Gy to the tumour), followed by gemcitabine and cisplatin; 31 patients screened and 24 enrolled. <b>Results:</b> median survival 13.6 months (95% CI 5.4 to 21.6) in the intention-to-treat population. All 24 received SIRT, but 8 did not receive chemotherapy, among other reasons because of rapid progression (4). In the 16 who did receive chemotherapy, median survival was 21.6 months and median progression-free survival 9 months. Response rate 25% and disease control 75%; grade 3 or higher treatment-related adverse events in fewer than 10%. <b>Meaning:</b> SIRT before chemotherapy is feasible, but a third of patients never started chemotherapy; small and without a control group, the best sequence of SIRT and chemotherapy remains open.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Hepatic arterial infusion chemotherapy versus transarterial chemoembolization in patients with unresectable intrahepatic cholangiocarcinoma: a multicenter retrospective cohort study',
         tijdschrift='European Radiology', jaar=2025, doi='10.1007/s00330-025-11557-6', sk=202501, auteur='Zhang et al.',
         score={'d': 'retro', 'n': 181, 'mc': 1, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve cohortstudie in drie ziekenhuizen (2016 tot 2023) bij 181 patienten met niet-resectabel iCCA met HAIC (24), conventionele TACE (73) of DEB-TACE (84) als eerste behandeling; propensity score matching. <b>Resultaten:</b> HAIC tegen cTACE: mediane overleving 10,3 versus 5,1 maanden (p=0,0042), objectieve respons 29,2% versus 4,1% (p=0,002) en ziektecontrole 95,8% versus 43,8% (p<0,001). HAIC tegen DEB-TACE: geen verschil in overleving (10,3 versus 12,5 maanden; p=0,61). De uitkomsten bleven gelijk na matching; na matching geen verschil in bijwerkingen. <b>Betekenis:</b> ongunstig voor cTACE bij iCCA, terwijl DEB-TACE en HAIC vergelijkbaar waren; kleine HAIC-groep en retrospectief, dus selectie bij de keuze van de techniek is niet uit te sluiten.',
         en='<b>Design:</b> retrospective cohort study in three hospitals (2016 to 2023) of 181 patients with unresectable iCCA treated with HAIC (24), conventional TACE (73) or DEB-TACE (84) as initial treatment; propensity score matching. <b>Results:</b> HAIC versus cTACE: median survival 10.3 versus 5.1 months (p=0.0042), objective response 29.2% versus 4.1% (p=0.002) and disease control 95.8% versus 43.8% (p<0.001). HAIC versus DEB-TACE: no difference in survival (10.3 versus 12.5 months; p=0.61). Results were consistent after matching; after matching there was no difference in adverse events. <b>Meaning:</b> unfavourable for cTACE in iCCA, while DEB-TACE and HAIC were comparable; small HAIC group and retrospective, so selection in the choice of technique cannot be excluded.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='core', titel='The effect of adjuvant therapy for patients with intrahepatic cholangiocarcinoma after surgical resection: A systematic review and meta-analysis',
         tijdschrift='PLoS One', jaar=2020, doi='10.1371/journal.pone.0229292', sk=202001, auteur='Ke et al.',
         score={'d': 'meta', 'n': 10181, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 22 studies (10181 patienten, 1990 tot 2019) naar adjuvante therapie na resectie van iCCA, waaronder 309 patienten met adjuvante TACE, 832 met chemotherapie, 1192 met radiotherapie en 6424 zonder adjuvante therapie. <b>Resultaten:</b> adjuvante therapie in het algemeen tegen geen adjuvante therapie: HR voor totale overleving 0,63 (95%-BI 0,52 tot 0,74) en voor recidiefvrije overleving 0,74 (95%-BI 0,58 tot 0,90). Voor adjuvante TACE was de HR voor totale overleving 0,56 (95%-BI 0,31 tot 0,82). <b>Betekenis:</b> wijst op een overlevingsvoordeel van adjuvante TACE na resectie, maar de TACE-subgroep is klein, de opzet van de onderliggende studies staat niet in het abstract en de auteurs noemen bevestiging nodig.',
         en='<b>Design:</b> systematic review and meta-analysis of 22 studies (10181 patients, 1990 to 2019) on adjuvant therapy after resection of iCCA, including 309 patients with adjuvant TACE, 832 with chemotherapy, 1192 with radiotherapy and 6424 without adjuvant therapy. <b>Results:</b> adjuvant therapy overall versus none: HR for overall survival 0.63 (95% CI 0.52 to 0.74) and for recurrence-free survival 0.74 (95% CI 0.58 to 0.90). For adjuvant TACE the HR for overall survival was 0.56 (95% CI 0.31 to 0.82). <b>Meaning:</b> points to a survival benefit of adjuvant TACE after resection, but the TACE subgroup is small, the design of the underlying studies is not given in the abstract and the authors state that confirmation is needed.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', titel='Transarterial Chemoembolization Following Curative Resection May Not Improve Survival for Hepatitis B Virus Associated Intrahepatic Cholangiocarcinoma: Propensity Score Weighting Analysis',
         tijdschrift='Journal of Hepatocellular Carcinoma', jaar=2025, doi='10.2147/jhc.s518418', sk=202501, auteur='Liu et al.',
         score={'d': 'retro', 'n': 356, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie bij 356 patienten met hepatitis B-geassocieerd iCCA na R0-resectie: 77 met adjuvante TACE en 279 met alleen resectie, met propensity score weighting; mediane follow-up 45,3 maanden. <b>Resultaten:</b> adjuvante TACE had geen effect op de totale overleving (p=0,629), voor en na weging, en ook niet per TNM-stadium. Na weging was het recidiefrisico hoger met TACE (HR 1,53; 95%-BI 1,02 tot 2,28; p=0,0071), vooral in stadium III (p=0,0014) en IV (p=0,0051); in stadium I en II geen effect op recidiefvrije overleving. <b>Betekenis:</b> een ongunstige uitkomst voor adjuvante TACE na resectie bij HBV-geassocieerd iCCA, in tegenspraak met de gunstige meta-analyse van Ke et al. (2020); de auteurs noemen de subgroepen in stadium III en IV te klein voor een harde conclusie.',
         en='<b>Design:</b> retrospective study of 356 patients with hepatitis B associated iCCA after R0 resection: 77 with adjuvant TACE and 279 with resection alone, with propensity score weighting; median follow-up 45.3 months. <b>Results:</b> adjuvant TACE had no effect on overall survival (p=0.629), before or after weighting, nor within TNM stages. After weighting the recurrence risk was higher with TACE (HR 1.53; 95% CI 1.02 to 2.28; p=0.0071), mainly in stage III (p=0.0014) and IV (p=0.0051); no effect on recurrence-free survival in stage I and II. <b>Meaning:</b> an unfavourable result for adjuvant TACE after resection in HBV associated iCCA, contradicting the favourable meta-analysis by Ke et al. (2020); the authors consider the stage III and IV subgroups too small for a firm conclusion.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {}

# ---------------------------------------------------------------- tekstwijzigingen
# (veld, taal, oude tekst (deel), nieuwe tekst (deel)). veld 'pos.v' wijst naar d['pos'][KAART][taal]['v'];
# 'core:<urlnorm>' wijst naar de samenvatting van een literatuurrij.
SCHARTZ = 'jvir.org/article/s1051-0443(22)00092-6/abstract'
VERVANG = [
    # 1. results: getal JVIR 2022 klopte niet met het abstract (mediane overleving 12,7 maanden, niet rond 14)
    ('results', 'nl',
     'TARE bij niet-resectabel iCCA: mediane overleving rond <b>14 maanden</b> in een systematische review en meta-analyse (JVIR 2022).',
     'TARE bij niet-resectabel iCCA: mediane overleving <b>12,7 maanden</b> (95%-BI 10,6 tot 14,8), ziektecontrole 82,3% en downstaging naar resectie bij 11% in een systematische review en meta-analyse van 21 studies (921 patienten) (Schartz et al., JVIR 2022).'),
    ('results', 'en',
     'TARE for unresectable iCCA: median survival around <b>14 months</b> in a systematic review and meta-analysis (JVIR 2022).',
     'TARE for unresectable iCCA: median survival <b>12.7 months</b> (95% CI 10.6 to 14.8), disease control 82.3% and downstaging to resection in 11% in a systematic review and meta-analysis of 21 studies (921 patients) (Schartz et al., JVIR 2022).'),
    # 2. pos.v: zelfde getal
    ('pos.v', 'nl',
     'TARE alleen geeft een mediane overleving rond 14 maanden (meta-analyse, JVIR 2022).',
     'TARE gaf in een meta-analyse van 21 studies een mediane overleving van 12,7 maanden (JVIR 2022).'),
    ('pos.v', 'en',
     'TARE alone gives median survival around 14 months (meta-analysis, JVIR 2022).',
     'TARE gave a median survival of 12.7 months in a meta-analysis of 21 studies (JVIR 2022).'),
    # 3. samenvatting Schartz et al. in core
    ('core:' + SCHARTZ, 'nl',
     '<b>Resultaten:</b> een mediane overleving rond 14 maanden met hoge ziektecontrole en een aanvaardbaar veiligheidsprofiel.',
     '<b>Resultaten:</b> 21 studies met 921 patienten; ziektecontrole 82,3% (95%-BI 76,7 tot 87,8; I² 81%), downstaging naar resectie bij 11% (95%-BI 6,1 tot 15,9), mediane progressievrije overleving 7,8 maanden en mediane totale overleving 12,7 maanden (95%-BI 10,6 tot 14,8; I² 62%).'),
    ('core:' + SCHARTZ, 'en',
     '<b>Results:</b> median survival around 14 months with high disease control and an acceptable safety profile.',
     '<b>Results:</b> 21 studies with 921 patients; disease control 82.3% (95% CI 76.7 to 87.8; I² 81%), downstaging to resection in 11% (95% CI 6.1 to 15.9), median progression-free survival 7.8 months and median overall survival 12.7 months (95% CI 10.6 to 14.8; I² 62%).'),
    # 4. results: TACE-regel met getallen (Mosconi 2021, Zhang 2025)
    ('results', 'nl',
     'TACE is een alternatief bij patiënten die niet in aanmerking komen voor radio-embolisatie.',
     'TACE is een alternatief bij patiënten die niet in aanmerking komen voor radio-embolisatie. In een meta-analyse van 31 studies (1695 patienten) was de mediane overleving <b>14,2 maanden</b> na TACE en <b>13,5 maanden</b> na TARE, met klinische bijwerkingen bij 58,5% tegen 43,0% (Mosconi et al., CVIR 2021). Binnen TACE wijst een retrospectieve studie (181 patienten) op een kortere overleving na cTACE dan na HAIC (5,1 tegen 10,3 maanden; p=0,0042), terwijl DEB-TACE en HAIC niet verschilden (12,5 tegen 10,3 maanden; p=0,61) (Eur Radiol 2025).'),
    ('results', 'en',
     'TACE is an alternative for patients not eligible for radioembolization.',
     'TACE is an alternative for patients not eligible for radioembolization. In a meta-analysis of 31 studies (1695 patients) median survival was <b>14.2 months</b> after TACE and <b>13.5 months</b> after TARE, with clinical adverse events in 58.5% versus 43.0% (Mosconi et al., CVIR 2021). Within TACE, a retrospective study (181 patients) points to shorter survival after cTACE than after HAIC (5.1 versus 10.3 months; p=0.0042), while DEB-TACE and HAIC did not differ (12.5 versus 10.3 months; p=0.61) (Eur Radiol 2025).'),
]

# 5 en 6. nieuwe resultaatregels, ingevoegd na een ankerregel
NIEUWE_REGELS = [
    ('MISPHEC (Y-90 + chemo', 'MISPHEC (Y-90 + chemo',
     'SIRT plus eerstelijns chemotherapie tegen chemotherapie alleen: in een gecorrigeerde Franse landelijke cohortstudie (277 patienten) mediane progressievrije overleving <b>10,8 tegen 5,5 maanden</b> (HR 0,54; p<0,0001) en resectie bij 18,7% tegen 8,8%; na IPTW ook langere totale overleving (HR 0,70; p=0,0004). Niet gerandomiseerd (Real-SIRTCCA; Adamus et al., JHEP Rep 2025).',
     'SIRT plus first-line chemotherapy versus chemotherapy alone: in an adjusted French nationwide cohort study (277 patients) median progression-free survival <b>10.8 versus 5.5 months</b> (HR 0.54; p<0.0001) and resection in 18.7% versus 8.8%; after IPTW also longer overall survival (HR 0.70; p=0.0004). Not randomised (Real-SIRTCCA; Adamus et al., JHEP Rep 2025).'),
    ('TACE is een alternatief', 'TACE is an alternative',
     'Adjuvante TACE na resectie: een meta-analyse vond een HR voor totale overleving van <b>0,56</b> (95%-BI 0,31 tot 0,82; 309 patienten met TACE) (Ke et al., PLoS One 2020), maar in een gewogen cohort van 356 patienten met HBV-geassocieerd iCCA gaf adjuvante TACE geen langere overleving (p=0,629) en een hoger recidiefrisico (HR 1,53; p=0,0071) (J Hepatocell Carcinoma 2025). Het bewijs is observationeel en tegenstrijdig.',
     'Adjuvant TACE after resection: a meta-analysis found an HR for overall survival of <b>0.56</b> (95% CI 0.31 to 0.82; 309 patients with TACE) (Ke et al., PLoS One 2020), but in a weighted cohort of 356 patients with HBV associated iCCA adjuvant TACE gave no longer survival (p=0.629) and a higher recurrence risk (HR 1.53; p=0.0071) (J Hepatocell Carcinoma 2025). The evidence is observational and conflicting.'),
]

# ---------------------------------------------------------------- populatie (bestaand, bron auto, nagelezen)
POP_BESTAAND = {
    'doi.org/10.1245/s10434-013-3127-y': {'gmed': 8.1, 'bewijs': ['Median tumor size was 8.1 cm, and 47.5% patients had a solitary lesion.'], 'door': DOOR},
    'doi.org/10.1016/j.jhep.2026.06.022': {'geen': True, 'bewijs': ['Multifocal disease was found in 92 patients (65%) and 58 (41%) had tumors larger than 10 cm.'], 'door': DOOR},
    SCHARTZ: {'geen': True, 'door': DOOR},
}

# ---------------------------------------------------------------- gezien.json
BESLUITEN = {
 '10.1016/j.jhep.2026.07.012': ('uitgesteld', 'narratieve review (J Hepatol 2026, Nederlandse auteurs) over locoregionale therapie bij CCA; kandidaat-overzichtsartikel, maar referenties via OpenAlex nalopen kon in deze run niet; screening noemde rct, feitelijk review'),
 '10.1007/s00259-026-08007-w': ('gezien_archief', 'retrospectieve multicentrische dosimetriestudie (180): mediane overleving glas 17,4 tegen resin 16,6 maanden (p=0,80); hypothesevormend, overleving na TARE staat beter onderbouwd op de kaart (CIRT, meta-analyses); screening noemde prosp, feitelijk retrospectief'),
 '10.1186/s12885-026-15822-9': ('gezien_archief', 'HAIC plus TACE tegen chemotherapie, retrospectief PSM (82): geen verschil in totale overleving (13,9 tegen 13,4 maanden), alleen PFS langer; klein, HAIC-vergelijking beter in Eur Radiol 2025 (opgenomen)'),
 '10.1177/17588359261426823': ('afgewezen', 'zwak bewijs: 12 patienten met multimodale behandeling, waarvan 3 TARE'),
 '10.1016/j.gassur.2025.102155': ('afgewezen', 'buiten kaart: pathologische studie perineurale invasie bij gecombineerd HCC-CCA'),
 '10.3390/curroncol32020082': ('gezien_archief', 'narratieve review locoregionale therapie iCCA; screening noemde rct; overzichtsartikelen Cocozza 2023 en de systematische review Liver Int 2026 staan op de kaart'),
 '10.1016/j.prp.2025.156335': ('afgewezen', 'buiten kaart: pathologisch necrosegradering bij gecombineerd HCC-CCA'),
 '10.1007/s00330-025-11557-6': ('opgenomen', 'retrospectief PSM (181): HAIC tegen cTACE 10,3 tegen 5,1 maanden (p=0,0042), HAIC tegen DEB-TACE geen verschil (p=0,61); ongunstige uitkomst voor cTACE; zelfde groep en periode als Radiol Med 2024 (Jiang et al.), dit is de grootste; latest en results'),
 '10.2147/jhc.s518418': ('opgenomen', 'PSW (356): adjuvante TACE na R0-resectie bij HBV-iCCA geen overlevingswinst (p=0,629), meer recidief (HR 1,53); ongunstige uitkomst; latest en nieuwe resultaatregel adjuvant'),
 '10.1016/j.canlet.2025.218026': ('afgewezen', 'zwak bewijs: 15 patienten, gemengde populatie (iCCA en levermetastasen), microbellen-radiosensitisatie, verschil niet significant (p=0,06)'),
 '10.1186/s12880-024-01440-z': ('afgewezen', 'buiten kaart: AI-voorspelling van recidief, geen trans-arteriele behandeling bij iCCA'),
 '10.1016/j.jhepr.2024.101279': ('opgenomen', 'Real-SIRTCCA (277, IPTW): chemo plus SIRT tegen chemo alleen PFS 10,8 tegen 5,5 maanden (HR 0,54), na IPTW OS HR 0,70; grootste vergelijkende studie; latest en nieuwe resultaatregel'),
 '10.1080/17474124.2024.2402358': ('gezien_archief', 'narratieve review intra-arteriele therapie iCCA, screening noemde meta; overzichtsartikelen staan al op de kaart'),
 '10.1007/s11547-024-01781-3': ('gezien_archief', 'TACE plus chemotherapie tegen chemotherapie (118, na PSM 16 paren); zelfde groep en periode als Eur Radiol 2025 (opgenomen); te klein na matching, TACE plus systeemtherapie beter onderbouwd door WJSO 2025 op de kaart'),
 '10.1016/j.jvir.2024.08.006': ('gezien_archief', 'DEM-TACE plus chemotherapie tegen chemotherapie, retrospectief PSM (70): OS 18,6 tegen 11,9 maanden; zelfde boodschap staat sterker op de kaart (WJSO 2025, 71 paren; Real-SIRTCCA voor SIRT)'),
 '10.3390/cancers15194727': ('gezien_archief', 'narratieve review intra-arteriele therapie iCCA, screening noemde rct; overzichtsartikel Cocozza 2023 staat op de kaart'),
 '10.3389/fgstr.2023.1270264': ('gezien_archief', 'dubbel: staat al op de kaart (Cocozza et al., overzichtsartikel)'),
 '10.1097/sla.0000000000006061': ('afgewezen', 'buiten kaart: TARE en resectie bij HCC, hoort bij hcc-tare'),
 '10.1016/j.jvir.2023.01.014': ('gezien_archief', 'NCDB-analyse met propensity matching: OS 17,5 tegen 7,2 maanden; aantal patienten niet in abstract en de niet-TARE-groep omvat onbehandelden, residuele confounding; overleving na TARE staat beter op de kaart'),
 '10.1016/j.jvir.2022.02.016': ('gezien_archief', 'dubbel: staat al op de kaart (Schartz et al., JVIR 2022); bij nalezen bleek de mediane overleving 12,7 maanden, niet rond 14; samenvatting, results en pos.v gecorrigeerd'),
 '10.3390/jcm11185334': ('afgewezen', 'buiten kaart: review microballon-interventies bij alle levertumoren, geen pooling, geen iCCA-getallen'),
 '10.3390/cancers15010050': ('afgewezen', 'buiten IR: review SBRT plus immuuntherapie'),
 '10.1016/j.jvir.2022.10.042': ('gezien_archief', 'RESiN-register (95, prospectief observationeel): mediane OS 14 maanden, graad 3 tot 4 bilirubinetoxiciteit 7%; zelfde boodschap staat op de kaart via de gecombineerde CIRT-analyse (174, CVIR 2023)'),
 '10.3390/curroncol29060306': ('gezien_archief', 'systematische review dosimetrie en gelijktijdige chemotherapie bij SIRT, geen gepoolde uitkomsten'),
 '10.1007/s00104-022-01660-5': ('afgewezen', 'geen getallen: Duitstalige chirurgische overzichtsartikel over neoadjuvante therapie bij CCA'),
 '10.1007/s00117-021-00946-9': ('gezien_archief', 'Duitstalig overzicht van de Duitse S3-richtlijn 2021 (intra-arteriele therapie aanbevolen bij leverdominant iCCA); de richtlijn zelf zou in guides kunnen, niet dit overzicht'),
 '10.1159/000525489': ('opgenomen', 'fase 2 eenarmig multicentrisch (24): SIRT gevolgd door gemcitabine-cisplatine, ITT mediane OS 13,6 maanden, 8 van 24 kregen geen chemotherapie; tweede prospectieve trial naast MISPHEC; core'),
 '10.3389/fimmu.2022.940009': ('gezien_archief', 'DEB-TACE plus immuuntherapie tegen chemotherapie (49, 20 paren); klein, zelfde vraag beter in WJSO 2025 (71 paren) op de kaart'),
 '10.3389/fonc.2021.611118': ('gezien_archief', 'HAIC tegen TACE (126) zonder vermelde correctie voor selectie; screening noemde rct, feitelijk retrospectief; zelfde vraag beter in Eur Radiol 2025 (opgenomen)'),
 '10.1007/s00270-021-02800-w': ('opgenomen', 'meta-analyse 31 studies (1695): TACE 14,2 tegen TARE 13,5 maanden, bijwerkingen 58,5% tegen 43,0%; indirecte vergelijking; core en results'),
 '10.1200/jco.2021.39.3_suppl.308': ('gezien_archief', 'congresabstract CIRT (120); zelfde cohort als de gecombineerde CIRT-analyse (CVIR 2023) die op de kaart staat'),
 '10.7150/ijms.50883': ('afgewezen', 'buiten kaart: prognose gecombineerd HCC-CCA tegen HCC en iCCA na resectie, TACE alleen als prognostische factor'),
 '10.21037/jgo-20-443': ('gezien_archief', 'adjuvante TACE bij iCCA met microvasculaire invasie (223, IPTW/PSM): geen effect in de hele groep, alleen in subgroepen; adjuvante TACE nu op de kaart via Ke et al. 2020 en Liu et al. 2025'),
 '10.3390/jcm10122732': ('afgewezen', 'zwak bewijs: 14 patienten met TACE plus chemotherapie tegen 59 historische controles'),
 '10.1371/journal.pone.0229292': ('opgenomen', 'meta-analyse adjuvante therapie na resectie iCCA (22 studies, 10181; TACE 309): TACE HR OS 0,56; core en nieuwe resultaatregel adjuvant, naast de ongunstige studie van Liu et al. 2025'),
 '10.1093/gastro/goz074': ('afgewezen', 'buiten kaart: editorial over TARE, vooral HCC, geen iCCA-getallen; screening noemde prosp'),
 '10.1016/j.currproblcancer.2020.100614': ('gezien_archief', 'systematische review conversie (132 patienten, 27 gereseceerd) met wisselende behandelingen en inconsistente uitkomsten; downstaging staat op de kaart via MISPHEC en Schartz et al.'),
 '10.1016/j.hbpd.2020.07.004': ('afgewezen', 'buiten kaart: narratieve review gecombineerd HCC-CCA'),
 '10.1016/j.hbpd.2020.02.005': ('uitgesteld', 'TACE tegen microgolfablatie bij recidief iCCA na resectie (275, PSM): TACE HR 0,69; raakt ook cca-ablatie (ongunstig voor ablatie) en hoort samen met de ablatieliteratuur gewogen te worden'),
 '10.1186/s12885-020-07138-z': ('afgewezen', 'verkeerde populatie: adjuvante TACE bij gecombineerd HCC-CCA, niet iCCA'),
}


def main():
    titels = {}
    for j in range(2019, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            if (it.get('doi') or '').lower() in BESLUITEN:
                titels.setdefault(it['doi'].lower(), it['titel'])
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'])

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # publicaties
    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    bestaand_t = {ntitel(r[0]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand or ntitel(p['titel']) in bestaand_t:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    # tekstvervangingen
    for veld, taal, oud, nieuw in VERVANG:
        if veld == 'pos.v':
            tekst = d['pos'][KAART][taal]['v']
            if nieuw in tekst:
                continue
            if oud not in tekst:
                sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
            d['pos'][KAART][taal]['v'] = tekst.replace(oud, nieuw, 1)
            wijz.append(f'{veld}/{taal}'); continue
        if veld.startswith('core:'):
            doel = veld[5:]
            rij = [r for k in ('core', 'latest') for r in c[taal][k] if norm(r[2]) == doel]
            if not rij:
                sys.exit(f'RIJ NIET GEVONDEN: {doel}')
            r = rij[0]
            if nieuw in r[3]:
                continue
            if oud not in r[3]:
                sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
            r[3] = r[3].replace(oud, nieuw, 1)
            wijz.append(f'samenvatting {doel}/{taal}'); continue
        lst = c[taal][veld]
        if any(nieuw in x for x in lst if isinstance(x, str)):
            continue
        for i, x in enumerate(lst):
            if isinstance(x, str) and oud in x:
                lst[i] = x.replace(oud, nieuw, 1); break
        else:
            sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
        wijz.append(f'{veld}/{taal}')

    # nieuwe resultaatregels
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

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for k, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(k, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    from collections import Counter
    print('besluiten:', len(BESLUITEN), Counter(b for b, _ in BESLUITEN.values()))
    leeg = [k for k in BESLUITEN if not titels.get(k.lower())]
    if leeg:
        print('ZONDER TITEL:', leeg)


if __name__ == '__main__':
    main()
