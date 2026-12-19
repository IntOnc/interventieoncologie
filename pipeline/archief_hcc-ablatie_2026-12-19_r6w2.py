#!/usr/bin/env python3
# Archiefronde 2026-12-19 22:01, kaart hcc-ablatie (werker 2, run r6): 40 open niveau-A-items uit 2019
# (hoogste score eerst), na aftrek van pipeline/gezien.json. Daarna blijven er 8 open in 2019.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2019.json; voor deze items
# stond geen volledige tekst in data/archief/volledig. Eerste auteur uit het veld 'auteurs' van de
# screening. Geen publicatiemaand in de bestanden te bevestigen: sorteersleutel 201901.
# Opgenomen (4, latest): Chu (Liver Int 2019), Kaibori (Ann Surg 2019), Chu (JVIR 2019), Shi (Radiology 2019).
# Tekstwijzigingen (6, beide talen):
#  1. crit[1] (tot 2 cm): Chu 2019 toegevoegd (ongunstig voor RFA);
#  2. crit[2] (ouderen): Kaibori 2019 toegevoegd (ongunstig voor RFA);
#  3. results, regel "Na downstaging": Shi 2019 (RFA) toegevoegd;
#  4 tot 6. vgl_res-regels voor Chu (Liver Int), Kaibori en Chu (JVIR), met vgl_pop.
# Populatie: de vier opgenomen publicaties. Bestaande publicaties op de kaart met bron auto: geen meer
# (alle literatuur heeft al een correctie; alleen richtlijnen zonder populatie).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Surgical resection versus radiofrequency ablation very early-stage HCC (≤2 cm Single HCC): A propensity score analysis',
         tijdschrift='Liver International', jaar=2019, doi='10.1111/liv.14258', sk=201901, auteur='Chu et al.',
         score={'d': 'retro', 'n': 1208, 'cmp': 1, 't': 'C'},
         vs=['rfa', 'chirurgie'], vsreden='resectie tegen RFA bij BCLC 0 (tot 2 cm), inverse probability weighting',
         groep='klein',
         vgl_nl='Solitair tot 2 cm, gewogen, mediane follow-up 86,2 maanden: 15-jaarsoverleving 51,6% na RFA tegen 60,4% na resectie (aHR 1,29) en recidiefvrije overleving 23,6% tegen 37%.',
         vgl_en='Solitary up to 2 cm, weighted, median follow-up 86.2 months: 15-year overall survival 51.6% after RFA versus 60.4% after resection (aHR 1.29) and recurrence-free survival 23.6% versus 37%.',
         nl='<b>Opzet:</b> retrospectieve studie in één groot levercentrum (2000 tot 2013) bij 1208 patiënten met een zeer vroeg HCC (BCLC 0: solitair, tot 2 cm, Child-Pugh A): 631 na resectie en 577 na RFA als eerste behandeling, gecorrigeerd met inverse probability weighting. <b>Resultaten:</b> mediane follow-up 86,2 maanden. Na weging 15-jaarsoverleving 60,4% na resectie tegen 51,6% na RFA (gecorrigeerde HR 1,29 voor RFA; p=0,0378) en 15-jaars recidiefvrije overleving 37% tegen 23,6% (p<0,001). <b>Betekenis:</b> wijst erop dat resectie ook bij een HCC tot 2 cm op lange termijn een betere overleving en minder recidief geeft dan RFA. Niet gerandomiseerd en uit één centrum, met behandelingen vanaf 2000; complicaties en opnameduur staan niet in het abstract. De gerandomiseerde SURF-trial (Kawaguchi et al., J Clin Oncol 2025) vond bij HCC tot 3 cm geen significant verschil in overleving.',
         en='<b>Design:</b> retrospective study in one large liver centre (2000 to 2013) of 1208 patients with very early HCC (BCLC 0: solitary, up to 2 cm, Child-Pugh A): 631 after resection and 577 after RFA as first-line treatment, adjusted with inverse probability weighting. <b>Results:</b> median follow-up 86.2 months. After weighting, 15-year overall survival 60.4% after resection versus 51.6% after RFA (adjusted HR 1.29 for RFA; p=0.0378) and 15-year recurrence-free survival 37% versus 23.6% (p<0.001). <b>Meaning:</b> suggests that resection also gives better long-term survival and less recurrence than RFA for HCC up to 2 cm. Non-randomised and single-centre, with treatments from 2000 onwards; complications and hospital stay are not reported in the abstract. The randomised SURF trial (Kawaguchi et al., J Clin Oncol 2025) found no significant survival difference in HCC up to 3 cm.',
         pop={'gmax': 2.0, 'nmax': 1, 'bewijs': ['BCLC stage 0; a single tumour ≤2 cm, Child-Pugh A class, eastern cooperative oncology group [ECOG] 0'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Treatment Optimization for Hepatocellular Carcinoma in Elderly Patients in a Japanese Nationwide Cohort',
         tijdschrift='Annals of Surgery', jaar=2019, doi='10.1097/sla.0000000000002751', sk=201901, auteur='Kaibori et al.',
         score={'d': 'retro', 'n': 6490, 'mc': 1, 'cmp': 1, 't': 'A'},
         vs=['rfa', 'chirurgie'], vsreden='resectie tegen RFA bij 75-plussers, propensity-matching bij tumoren tot 3 cm',
         groep='klein',
         vgl_nl='75 jaar of ouder, tot 3 cm, gematcht: kortere overleving (HR 1,57; p=0,009) en recidiefvrije overleving (HR 1,64) na RFA dan na resectie.',
         vgl_en='Aged 75 or older, up to 3 cm, matched: shorter overall survival (HR 1.57; p=0.009) and recurrence-free survival (HR 1.64) after RFA than after resection.',
         nl='<b>Opzet:</b> Japans landelijk cohort van 6490 patiënten van 75 jaar of ouder met vroeg HCC, behandeld met resectie (2020), RFA (1888), microwave (193) of TACE (2389); resectie tegen RFA bij tumoren tot 3 cm vergeleken na propensity score matching. <b>Resultaten:</b> in het hele cohort, ongecorrigeerd, een kortere recidiefvrije overleving na RFA dan na resectie (HR 1,22; 95% BI 1,09 tot 1,37) zonder verschil in overleving (HR 1,01; 95% BI 0,87 tot 1,17; p=0,919). Na matching bij tumoren tot 3 cm een kortere recidiefvrije overleving (HR 1,64; 95% BI 1,29 tot 2,10) en totale overleving (HR 1,57; 95% BI 1,12 tot 2,20; p=0,009) na RFA. <b>Betekenis:</b> wijst erop dat resectie bij 75-plussers met een HCC tot 3 cm minder recidief en een langere overleving geeft dan RFA. Niet gerandomiseerd; het aantal gematchte patiënten, complicaties en opnameduur staan niet in het abstract, en ouderen die geopereerd worden zijn waarschijnlijk fitter.',
         en='<b>Design:</b> Japanese nationwide cohort of 6490 patients aged 75 or older with early HCC, treated with resection (2020), RFA (1888), microwave (193) or TACE (2389); resection versus RFA compared after propensity score matching in tumours up to 3 cm. <b>Results:</b> in the whole cohort, unadjusted, shorter recurrence-free survival after RFA than after resection (HR 1.22; 95% CI 1.09 to 1.37) without a difference in overall survival (HR 1.01; 95% CI 0.87 to 1.17; p=0.919). After matching in tumours up to 3 cm, shorter recurrence-free survival (HR 1.64; 95% CI 1.29 to 2.10) and overall survival (HR 1.57; 95% CI 1.12 to 2.20; p=0.009) after RFA. <b>Meaning:</b> suggests that in patients aged 75 or older with HCC up to 3 cm resection gives less recurrence and longer survival than RFA. Non-randomised; the number of matched patients, complications and hospital stay are not reported in the abstract, and older patients selected for surgery are probably fitter.',
         pop={'gmax': 3.0, 'bewijs': ['We used matching propensity score analysis (PSA) between the HR and RFA subgroups with tumors ≤3 cm to overcome baseline bias.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Chemoembolization Combined with Radiofrequency Ablation for Medium-Sized Hepatocellular Carcinoma: A Propensity-Score Analysis',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2019, doi='10.1016/j.jvir.2019.06.006', sk=201901, auteur='Chu et al.',
         score={'d': 'retro', 'n': 538, 'cmp': 1, 't': 'B'},
         vs=['ablatie+tace', 'ablatie'], vsreden='TACE plus RFA tegen RFA alleen (en TACE alleen) bij solitair HCC van 3,1 tot 5,0 cm, IPW',
         groep='groot',
         vgl_nl='Solitair 3,1 tot 5,0 cm, gewogen: 10-jaarsoverleving 41,8% met TACE plus RFA tegen 11,9% met RFA alleen en 28,4% met TACE alleen (p=0,022).',
         vgl_en='Solitary 3.1 to 5.0 cm, weighted: 10-year overall survival 41.8% with TACE plus RFA versus 11.9% with RFA alone and 28.4% with TACE alone (p=0.022).',
         nl='<b>Opzet:</b> retrospectieve studie in één centrum (2000 tot 2016) bij 538 patiënten met een solitair HCC van 3,1 tot 5,0 cm: TACE plus RFA (109), TACE alleen (314) of RFA alleen (115) als eerste behandeling, gecorrigeerd met inverse probability weighting. <b>Resultaten:</b> mediane follow-up 46,2 maanden. Ongewogen mediane overleving 85 maanden na de combinatie, 56,5 na TACE en 52,1 na RFA (p=0,01). Na weging 10-jaarsoverleving 41,8% na de combinatie tegen 28,4% na TACE alleen en 11,9% na RFA alleen (p=0,022). <b>Betekenis:</b> ondersteunt bij een solitair HCC van 3 tot 5 cm de combinatie van TACE en RFA boven RFA of TACE alleen, in lijn met de gerandomiseerde trials (Peng et al., J Clin Oncol 2013; Zaitoun et al., Int J Hyperthermia 2021). Niet gerandomiseerd en uit één centrum; de groepen verschilden in Child-Pugh-klasse, albumine en tumorgrootte, en lokale controle en complicaties staan niet in het abstract.',
         en='<b>Design:</b> single-centre retrospective study (2000 to 2016) of 538 patients with a solitary HCC of 3.1 to 5.0 cm: TACE plus RFA (109), TACE alone (314) or RFA alone (115) as first-line treatment, adjusted with inverse probability weighting. <b>Results:</b> median follow-up 46.2 months. Unweighted median overall survival 85 months after the combination, 56.5 after TACE and 52.1 after RFA (p=0.01). After weighting, 10-year overall survival 41.8% after the combination versus 28.4% after TACE alone and 11.9% after RFA alone (p=0.022). <b>Meaning:</b> supports, for a solitary HCC of 3 to 5 cm, combining TACE and RFA over RFA or TACE alone, in line with the randomised trials (Peng et al., J Clin Oncol 2013; Zaitoun et al., Int J Hyperthermia 2021). Non-randomised and single-centre; the groups differed in Child-Pugh class, albumin and tumour size, and local control and complications are not reported in the abstract.',
         pop={'gmin': 3.1, 'gmax': 5.0, 'nmax': 1, 'bewijs': ['as first-line treatment for a single medium-sized (3.1-5.0 cm) HCC'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Radiofrequency Ablation Following Downstaging of Hepatocellular Carcinoma by Using Transarterial Chemoembolization: Long-term Outcomes',
         tijdschrift='Radiology', jaar=2019, doi='10.1148/radiol.2019181991', sk=201901, auteur='Shi et al.',
         score={'d': 'retro', 'n': 429, 'cmp': 1, 't': 'A'},
         vs=[], vsreden='RFA na downstaging tegen RFA bij primair binnen Milaan; geen vergelijking tussen behandelingen',
         groep=None,
         nl='<b>Opzet:</b> retrospectieve studie (januari 2012 tot juli 2017) bij 72 patiënten die na downstaging met TACE binnen de Milaan-criteria kwamen en daarna RFA kregen, tegen 357 patiënten die primair binnen Milaan vielen en RFA als eerste behandeling kregen; propensity score matching. <b>Resultaten:</b> na matching 1-, 3- en 5-jaarsoverleving 99%, 80% en 66% na downstaging tegen 94%, 84% en 69% (p=0,74); ziektevrije overleving na 5 jaar 24% tegen 37% (p=0,39); geen verschil in majeure complicaties (p=0,73). <b>Betekenis:</b> toont dat RFA na geslaagde downstaging met TACE een vergelijkbare overleving geeft als RFA bij patiënten die primair binnen Milaan vallen. Niet gerandomiseerd; alleen patiënten bij wie downstaging slaagde zijn meegenomen, en de ziektevrije overleving na 5 jaar lag lager (24% tegen 37%), zonder significant verschil.',
         en='<b>Design:</b> retrospective study (January 2012 to July 2017) of 72 patients who were downstaged to within the Milan criteria with TACE and then received RFA, versus 357 patients initially within Milan who received RFA as first-line treatment; propensity score matching. <b>Results:</b> after matching, 1-, 3- and 5-year overall survival 99%, 80% and 66% after downstaging versus 94%, 84% and 69% (p=0.74); 5-year disease-free survival 24% versus 37% (p=0.39); no difference in major complications (p=0.73). <b>Meaning:</b> shows that RFA after successful downstaging with TACE gives survival comparable to RFA in patients initially within Milan. Non-randomised; only patients with successful downstaging were included, and 5-year disease-free survival was lower (24% versus 37%), without a significant difference.',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['to meet Milan criteria (one lesion up to 5 cm or no more than three lesions ≤3 cm without vascular invasion or extrahepatic metastasis)'], 'door': DOOR}),
]

TEKST = {
    'crit': {
        'nl': [
            ('(HR 1,61; Fan et al., Medicine 2020).',
             '(HR 1,61; Fan et al., Medicine 2020). Ook een gewogen cohort met lange follow-up vond dat (aHR 1,29; Chu et al., Liver Int 2019).'),
            ('(Conticchio et al., World J Gastroenterol 2021), een Koreaans cohort niet (Kim et al., Dig Dis Sci 2024).',
             '(Conticchio et al., World J Gastroenterol 2021) en een Japans landelijk cohort bij 75-plussers (HR 1,57; Kaibori et al., Ann Surg 2019), een Koreaans cohort niet (Kim et al., Dig Dis Sci 2024).'),
        ],
        'en': [
            ('(HR 1.61; Fan et al., Medicine 2020).',
             '(HR 1.61; Fan et al., Medicine 2020). A weighted cohort with long follow-up found the same (aHR 1.29; Chu et al., Liver Int 2019).'),
            ('(Conticchio et al., World J Gastroenterol 2021), a Korean cohort did not (Kim et al., Dig Dis Sci 2024).',
             '(Conticchio et al., World J Gastroenterol 2021), as did a Japanese nationwide cohort aged 75 or older (HR 1.57; Kaibori et al., Ann Surg 2019); a Korean cohort did not (Kim et al., Dig Dis Sci 2024).'),
        ],
    },
    'results': {
        'nl': [
            ('(p=0,162; Yan et al., J Vasc Interv Radiol 2022).',
             '(p=0,162; Yan et al., J Vasc Interv Radiol 2022); na RFA, bij downstaging tot binnen Milaan, 66% versus 69% (p=0,74; Shi et al., Radiology 2019).'),
        ],
        'en': [
            ('(p=0.162; Yan et al., J Vasc Interv Radiol 2022).',
             '(p=0.162; Yan et al., J Vasc Interv Radiol 2022); after RFA, with downstaging to within Milan, 66% versus 69% (p=0.74; Shi et al., Radiology 2019).'),
        ],
    },
}

BESLUITEN = {
 '10.1016/j.transproceed.2019.08.027': ('afgewezen', 'geen ablatievraag: prognostische waarde van de ALBI-graad (meta-analyse)'),
 '10.1186/s12885-019-5740-z': ('afgewezen', 'zwak bewijs: adjuvante CIK-celtherapie na resectie of RFA, retrospectief 59 tegen 59 gematcht; screening als RCT is onjuist'),
 '10.1016/j.jimed.2019.07.004': ('afgewezen', 'zwak bewijs: 23 patiënten, galwegkoeling via PTCD tegen ENBD bij microwave nabij centrale galwegen'),
 '10.1111/liv.14258': ('opgenomen', 'BCLC 0 tot 2 cm, eencentrum IPW (1208), mediane follow-up 86,2 maanden: 15-jaars OS 51,6% na RFA tegen 60,4% (aHR 1,29), RFS 23,6% tegen 37%; belangrijke ongunstige uitkomst met lange follow-up; crit (tot 2 cm) aangevuld; latest'),
 '10.1016/j.ejso.2019.04.023': ('gezien_archief', 'Italiaans PSM (91 paren) resectie tegen RFA bij solitair klein HCC: 5-jaars OS 70% tegen 60% (p=0,666), RFS 36% tegen 21%; SURF (RCT), Song (Br J Surg 2024) en Giuliante (JHEP Rep 2025) op de pagina zijn sterker'),
 '10.1016/j.jvir.2018.09.030': ('gezien_archief', 'cTACE plus RFA tegen resectie bij solitair HCC van 3 tot 5 cm (60 tegen 139, 52 gematcht): OS 54,0% tegen 75,0% na 5 jaar (p=0,055), opname korter; klein eencentrum; Kariyama (J Liver Cancer 2023) en Lin (Med Sci Monit 2020) op de pagina'),
 '10.1016/j.ejso.2019.10.026': ('gezien_archief', 'RFA tegen laparoscopische resectie (314 tegen 163, PSM): OS en RFS beter na resectie, minder complicaties en lagere kosten na RFA; abstract zonder overlevingsgetallen; Song (Br J Surg 2024) en Giuliante (JHEP Rep 2025) op de pagina'),
 '10.1016/j.jvir.2019.06.006': ('opgenomen', 'TACE plus RFA tegen RFA of TACE alleen bij solitair HCC 3,1 tot 5,0 cm (538, IPW): 10-jaars OS 41,8% tegen 11,9% en 28,4% (p=0,022); langste follow-up voor de combinatie, steunt de RCT van Peng en Zaitoun; vgl_res; latest'),
 '10.1111/hepr.13348': ('afgewezen', 'verkeerde vergelijking: TACE plus RFA tegen TACE alleen bij BCLC A/B, abstract afgebroken; hoort eerder bij hcc-tace'),
 '10.1002/hep.30591': ('gezien_archief', 'radiotherapie tegen RFA (106 tegen 106 gematcht): 3-jaars OS 69,1% tegen 70,4%, lokaal recidief lager na radiotherapie (ongematcht 5,3% tegen 12,9%); STEREO (RCT), Kim (J Hepatol 2020) en Bae (Clin Mol Hepatol 2026) op de pagina laten dit sterker zien'),
 '10.3389/fonc.2019.00113': ('gezien_archief', 'SEER resectie tegen RFA naar leeftijd en grootte (PSM): bij 65-plussers met tumor tot 20 mm geen verschil; abstract deels afgebroken; Lin (Eur J Surg Oncol 2026, SEER) en Rasic (J Surg Oncol 2023, NCDB) op de pagina'),
 '10.7150/jca.29850': ('afgewezen', 'verkeerde vergelijking en surrogaateindpunt: macrovasculaire-invasievrije overleving na resectie, TACE-RFA of TACE bij BCLC A/B'),
 '10.2147/ott.s224809': ('gezien_archief', 'SEER RFA, resectie en transplantatie tot 5 cm (7664, IPW): abstract afgebroken en kerngetallen niet te verifiëren; Lin (Eur J Surg Oncol 2026) op de pagina'),
 '10.1016/j.surg.2019.05.007': ('gezien_archief', 'operatieve (niet-percutane) microwave tegen resectie bij solitair HCC tot 5 cm, eencentrum 1994 tot 2015 (94 paren): 5- en 10-jaars OS gelijk (77% en 48% tegen 76% en 47%), RFS slechter boven 3 cm; Qi (Eur J Surg Oncol 2026) op de pagina'),
 '10.1177/1758835919874652': ('gezien_archief', 'microwave tegen resectie binnen Milaan (PSM 116): RFS 30,6% tegen 57,5%, OS gelijk (HR 0,85); abstract deels afgebroken; Qi (Eur J Surg Oncol 2026) en Zheng (Int J Hyperthermia 2020) op de pagina'),
 '10.1097/sla.0000000000002751': ('opgenomen', 'Japans landelijk cohort 75-plussers (6490): na matching tot 3 cm OS en RFS korter na RFA (HR 1,57 en 1,64); grootste ouderencohort, ongunstig voor RFA; crit (ouderen) aangevuld; latest'),
 '10.7150/jca.29501': ('gezien_archief', 'resectie plus intraoperatieve RFA tegen resectie alleen bij 2 of 3 haarden: OS en RFS gelijk, meer lokaal recidief (25,71% tegen 14,32%); chirurgische combinatie, raakt de kaarttekst niet'),
 '10.1111/ecc.13146': ('afgewezen', 'geen ablatievraag: voorspellers van kwaliteit van leven bij leverkanker'),
 '10.1016/j.jhepr.2019.02.003': ('afgewezen', 'narratieve review (vooral systemische therapie); screening als RCT is onjuist'),
 '10.21873/invivo.11618': ('afgewezen', 'narratieve review over ouderen met HCC, zonder eigen getallen; screening als RCT is onjuist'),
 '10.1016/j.jhep.2019.03.027': ('afgewezen', 'geen ablatievraag: DAA na curatieve behandeling van HCC bij HCV'),
 '10.1007/s00261-019-01959-8': ('afgewezen', 'zwak bewijs: parallelle tegen gekruiste antenneplaatsing bij microwave (48 tegen 23 haarden), geen significant verschil'),
 '10.1080/02656736.2019.1640899': ('gezien_archief', 'niet-gerandomiseerde vergelijking CEUS-CT/MR-fusie tegen CEUS tijdens ablatie: technische effectiviteit 99,2% tegen 94,2%, LTP gelijk; de RCT van Huang (Int J Hyperthermia 2019) op de pagina is sterker'),
 '10.1080/2162402x.2019.1615818': ('afgewezen', 'translationeel: systemische immuunveranderingen na RFA, geen klinische vergelijking'),
 '10.1053/j.gastro.2019.02.046': ('afgewezen', 'geen ablatievraag: AGA-advies over DAA en HCC'),
 '10.1007/s11605-019-04229-6': ('afgewezen', 'geen getallen: RFA tegen resectie bij solitair HCC 3 tot 5 cm, abstract zonder kerngetallen'),
 '10.1016/j.acra.2019.02.010': ('afgewezen', 'review over perfusie-CT, geen ablatie-uitkomsten'),
 '10.2147/cmar.s213581': ('gezien_archief', 'microwave tegen TACE bij solitair HCC tot 5 cm (58 paren): OS en PFS beter na microwave, alleen p-waarden; Kim (Eur Radiol 2024) en Abdelmalak (Cancers 2024) op de pagina'),
 '10.1111/hepr.13276': ('afgewezen', 'geen ablatievraag: splenectomie bij curatieve behandeling bij Child B'),
 '10.21037/hbsn.2018.11.19': ('afgewezen', 'verkeerde vergelijking: resectie plus RFA tegen TACE bij multifocaal HCC buiten Milaan'),
 '10.1007/s00520-019-04776-3': ('afgewezen', 'geen ablatievraag: voorspellers van symptomen en depressie'),
 '10.1097/md.0000000000016279': ('gezien_archief', 'resectie tegen RFA bij HCC kleiner dan 2 cm (154): OS gelijk, meer recidief na RFA maar beter behandelbaar; klein; Chu (Liver Int 2019, in deze ronde opgenomen) en Fan (Medicine 2020) op de pagina'),
 '10.1007/s00270-019-02394-4': ('afgewezen', 'zwak bewijs: cryoablatie tegen RFA bij perivasculair HCC, 25 tegen 25 gematcht, geen significant verschil'),
 '10.1097/coc.0000000000000583': ('afgewezen', 'geen ablatievraag: HCC bij hemochromatose'),
 '10.2214/ajr.18.20993': ('gezien_archief', 'ablatie voor transplantatie (66 tegen 90): perioperatieve sterfte en morbiditeit gelijk; brugbehandeling, raakt de kaarttekst niet'),
 '10.1159/000502479': ('gezien_archief', 'intermediair HCC (BCLC B) in Japan: RFA en resectie beter dan TACE bij B1/B2; buiten de kernpopulatie van de kaart, Kariyama (J Liver Cancer 2023) staat er al'),
 '10.1016/j.ijsu.2019.10.006': ('gezien_archief', 'resectie tegen RFA bij solitair HCC tot 2 cm (80 paren): OS en DFS gelijk na PSM; Chu (Liver Int 2019, groter, langere follow-up) in deze ronde opgenomen'),
 '10.3390/cancers11081116': ('afgewezen', 'zwak bewijs: SBRT tegen herhaalde RFA bij rest-HCC, 23 gematchte paren'),
 '10.2147/cmar.s218532': ('afgewezen', 'geen ablatievraag: biomarker DKK1'),
 '10.1148/radiol.2019181991': ('opgenomen', 'RFA na downstaging met TACE (72) tegen primair binnen Milaan (357), PSM: 5-jaars OS 66% tegen 69% (p=0,74); RFA-tegenhanger van Yan (JVIR 2022); results-regel downstaging aangevuld; latest'),
}

SCREENING_JAREN = (2019,)


def main():
    titels, pmids = {}, {}
    for j in SCREENING_JAREN:
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            k = (it.get('doi') or '').lower()
            if k in BESLUITEN:
                titels.setdefault(k, it['titel'].rstrip('.'))
                pmids.setdefault(k, it.get('pmid'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    for p in PUBS:
        if titels[p['doi'].lower()] != p['titel']:
            sys.exit(f"TITEL WIJKT AF: {p['doi']}")

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        if p.get('groep'):
            for t in ('nl', 'en'):
                if norm(url) not in c[t]['vgl_res']:
                    c[t]['vgl_res'][norm(url)] = p['vgl_' + t]
                    wijz.append(f'vgl_res/{t}: {p["doi"]}')
                c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    for veld, per_taal in TEKST.items():
        for taal, paren in per_taal.items():
            lst = c[taal][veld]
            for oud, nieuw in paren:
                if any(nieuw in x for x in lst):
                    continue
                idx = [i for i, x in enumerate(lst) if oud in x]
                if len(idx) != 1:
                    sys.exit(f'TEKST NIET EENDUIDIG GEVONDEN ({veld}/{taal}): {oud[:50]} -> {len(idx)}')
                lst[idx[0]] = lst[idx[0]].replace(oud, nieuw)
                wijz.append(f'{veld}/{taal}: {oud[:40]}')

    for veld in ('crit', 'results', 'latest'):
        if len(c['nl'][veld]) != len(c['en'][veld]):
            sys.exit(f'{veld} NL/EN ONGELIJK')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'pmid': pmids[doi.lower()], 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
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
