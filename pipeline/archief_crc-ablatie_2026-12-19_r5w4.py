#!/usr/bin/env python3
# Archiefronde 2026-12-19 (run 5, werker 4), kaart crc-ablatie: 40 open niveau-A-items (2021 tot 2017).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2017.json tot 2021.json
# (geen volledige teksten beschikbaar voor deze items).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'crc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(doi='10.1016/j.ejso.2019.12.002',
         titel='Microwave ablation versus resection for colorectal cancer liver metastases - A propensity score analysis from a population-based nationwide registry',
         tijdschrift='European Journal of Surgical Oncology', jaar=2020, sk=202001, auteur='Tinguely et al.',
         score={'d': 'retro', 'n': 727, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='microwave-ablatie tegen resectie, landelijk Zweeds register, propensity-gematcht (≤3 cm)', groep='klein',
         nl='<b>Opzet:</b> landelijk populatiegebaseerd Zweeds register (2013 tot 2016) van patiënten met colorectale levermetastasen tot 3 cm die als eerste ingreep microwave-ablatie (82) of resectie (645) kregen; propensity score matching op patiënt- en tumorkenmerken (70 tegen 201 patiënten). <b>Resultaten:</b> vóór matching verschilden de groepen in leeftijd, ASA-klasse, comorbiditeit, ligging van de primaire tumor, aantal metastasen en eerdere chemotherapie, met een 3-jaarsoverleving van 69% na microwave versus 76% na resectie (p=0,005). Na matching geen verschil: 3-jaarsoverleving 76% versus 76% (p=0,253), mediane overleving 48 maanden (95% BI 40,1 tot 56,1) na microwave versus 54,7 maanden (95% BI 48,6 tot 60,9) na resectie. <b>Betekenis:</b> retrospectief en gematcht, niet gerandomiseerd, dus resterende selectie blijft mogelijk; het register dekt wel een heel land.',
         en='<b>Design:</b> nationwide population-based Swedish registry (2013 to 2016) of patients with colorectal liver metastases up to 3 cm who underwent microwave ablation (82) or resection (645) as first intervention; propensity score matching on patient and tumour factors (70 versus 201 patients). <b>Results:</b> before matching the groups differed in age, ASA class, comorbidity, primary tumour location, number of metastases and previous chemotherapy, with 3-year survival of 69% after microwave versus 76% after resection (p=0.005). After matching no difference: 3-year survival 76% versus 76% (p=0.253), median survival 48 months (95% CI 40.1 to 56.1) after microwave versus 54.7 months (95% CI 48.6 to 60.9) after resection. <b>Meaning:</b> retrospective and matched, not randomised, so residual selection remains possible; the registry does cover an entire country.',
         vgl_nl='Landelijk register, tot 3 cm, gematcht: <span class="irplus">3-jaarsoverleving 76% na microwave en na resectie</span> (p=0,253); mediane overleving 48 tegen 54,7 maanden.',
         vgl_en='Nationwide registry, up to 3 cm, matched: <span class="irplus">3-year survival 76% after microwave and after resection</span> (p=0.253); median survival 48 versus 54.7 months.',
         pop={'gmax': 3.0, 'bewijs': ['All patients undergoing liver resection or MWA as a first intervention for CRCLM measuring ≤ 3 cm between 2013 and 2016 in Sweden'], 'door': DOOR}),
    dict(doi='10.1016/j.ejso.2020.07.030',
         titel='Impact of patient, primary tumor and metastatic pattern including tumor location on survival in patients undergoing ablation or resection for colorectal liver metastases: A population-based national cohort study',
         tijdschrift='European Journal of Surgical Oncology', jaar=2020, sk=202001, auteur='Scherman et al.',
         score={'d': 'retro', 'n': 1325, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='ablatie tegen resectie, landelijk Zweeds cohort, gewogen propensity score (alle groottes)', groep='klein',
         nl='<b>Opzet:</b> landelijk populatiegebaseerd Zweeds cohort van patiënten die in 2009 tot 2013 radicaal aan een colorectaal carcinoom werden geopereerd en ook voor levermetastasen werden behandeld: 1200 met resectie en 125 met alleen ablatie; multivariabele analyse en gewogen propensity score-analyse. <b>Resultaten:</b> relatieve 5-jaarsoverleving 32,0% (22,4% tot 41,9%) na ablatie versus 54,7% (50,9% tot 58,4%) na resectie. Ablatie verdubbelde in de multivariabele analyse het risico op overlijden binnen 5 jaar, bevestigd na weging (HR 2,1; 95% BI 1,5 tot 3,0). Ook tumorgrootte, ligging in segment 4, 6, 7 of 8 en progressie onder voorafgaande chemotherapie waren prognostisch. <b>Betekenis:</b> een ongunstige landelijke uitkomst over alle tumorgroottes; niet gerandomiseerd, en de keuze voor ablatie hangt samen met kenmerken die een weging niet volledig opvangt (confounding by indication).',
         en='<b>Design:</b> nationwide population-based Swedish cohort of patients radically operated for colorectal cancer in 2009 to 2013 and also treated for liver metastases: 1200 with resection and 125 with ablation only; multivariable analysis and weighted propensity score analysis. <b>Results:</b> relative 5-year survival 32.0% (22.4% to 41.9%) after ablation versus 54.7% (50.9% to 58.4%) after resection. In multivariable analysis ablation doubled the risk of death within 5 years, confirmed after weighting (HR 2.1; 95% CI 1.5 to 3.0). Tumour size, location in segment 4, 6, 7 or 8 and progression on preoperative chemotherapy were also prognostic. <b>Meaning:</b> an unfavourable nationwide result across all tumour sizes; not randomised, and the choice of ablation is linked to factors that weighting does not fully capture (confounding by indication).',
         vgl_nl='Landelijk cohort, alle groottes, gewogen: relatieve 5-jaarsoverleving 32,0% na ablatie tegen 54,7% na resectie; sterfterisico verdubbeld na ablatie (HR 2,1; 95% BI 1,5 tot 3,0).',
         vgl_en='Nationwide cohort, all sizes, weighted: relative 5-year survival 32.0% after ablation versus 54.7% after resection; risk of death doubled after ablation (HR 2.1; 95% CI 1.5 to 3.0).',
         pop={'geen': True, 'door': DOOR}),
    dict(doi='10.7717/peerj.8398',
         titel='Resection vs. ablation for lesions characterized as resectable-ablative within the colorectal liver oligometastases criteria: a propensity score matching from retrospective study',
         tijdschrift='PeerJ', jaar=2020, sk=202001, auteur='Luo et al.',
         score={'d': 'retro', 'n': 421, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='complete ablatie tegen R0-resectie bij resectabel-ableerbare oligometastasen, propensity-gematcht', groep='groot',
         nl='<b>Opzet:</b> retrospectief cohort (januari 2008 tot mei 2018) van 421 patiënten met colorectale leveroligometastasen die zowel resectabel als ableerbaar waren (hooguit 5, tot 5 cm, beperkt tot de lever): R0-resectie (250) tegen complete ablatie (171), na propensity score matching 145 tegen 145. <b>Resultaten:</b> 5-jaarsoverleving 42,5% na ablatie versus 53,6% na resectie en 8-jaarsoverleving 32,9% versus 45,1% (p=0,075). Mediane lever-progressievrije overleving 15 versus 35 maanden (p=0,011); bij metastasen tot 3 cm geen verschil, boven 3 cm 5 versus 11 maanden (p=0,001), en bij een hoge klinische risicoscore 10 versus 18 maanden (p=0,043). <b>Betekenis:</b> niet gerandomiseerd; steunt een grens bij 3 cm, maar de subgroepanalyses zijn niet gecorrigeerd voor meervoudig toetsen.',
         en='<b>Design:</b> retrospective cohort (January 2008 to May 2018) of 421 patients with colorectal liver oligometastases that were both resectable and ablatable (at most 5, up to 5 cm, confined to the liver): R0 resection (250) versus complete ablation (171), after propensity score matching 145 versus 145. <b>Results:</b> 5-year survival 42.5% after ablation versus 53.6% after resection and 8-year survival 32.9% versus 45.1% (p=0.075). Median liver progression-free survival 15 versus 35 months (p=0.011); for metastases up to 3 cm no difference, above 3 cm 5 versus 11 months (p=0.001), and with a high clinical risk score 10 versus 18 months (p=0.043). <b>Meaning:</b> not randomised; supports a threshold at 3 cm, but the subgroup analyses are not corrected for multiple testing.',
         vgl_nl='Gematcht (145 tegen 145, tot 5 cm): 5-jaarsoverleving 42,5% tegen 53,6% (p=0,075); lever-progressievrije overleving 15 tegen 35 maanden, <span class="irplus">onder 3 cm geen verschil</span>, boven 3 cm 5 tegen 11 maanden.',
         vgl_en='Matched (145 versus 145, up to 5 cm): 5-year survival 42.5% versus 53.6% (p=0.075); liver progression-free survival 15 versus 35 months, <span class="irplus">no difference below 3 cm</span>, above 3 cm 5 versus 11 months.',
         pop={'gmax': 5.0, 'nmax': 5, 'bewijs': ['The metastasis was characterized by only limited to liver with number ≤5, size ≤5 cm, and resectable-ablative'], 'door': DOOR}),
    dict(doi='10.1007/s00432-018-2692-7',
         titel='Liver metastases from colorectal cancer: propensity score-based comparison of stereotactic body radiation therapy vs. microwave ablation',
         tijdschrift='Journal of Cancer Research and Clinical Oncology', jaar=2018, sk=201801, auteur='Franzese et al.',
         score={'d': 'retro', 'n': 135, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'radiotherapie'], vsreden='microwave-ablatie tegen SBRT, gewogen (IPTW)', groep='klein',
         nl='<b>Opzet:</b> retrospectief cohort (2009 tot 2016) van 135 patiënten met 214 colorectale levermetastasen (hooguit drie, kleiner dan 4 cm, zonder gelijktijdige chemotherapie), behandeld met microwave-ablatie of SBRT; correctie met inverse probability of treatment weighting. <b>Resultaten:</b> mediane follow-up 24,5 maanden. De 1-jaars vrijheid van lokale progressie was 84% (95% BI 0,72 tot 0,91) na microwave versus 91% (95% BI 81 tot 95) na SBRT (p=0,0214); minder lokaal recidief na SBRT (gecorrigeerde HR 0,31; 95% BI 0,13 tot 0,70; p=0,005; gewogen HR 0,38; 95% BI 0,18 tot 0,80; p=0,011). <b>Betekenis:</b> een ongunstige niet-gerandomiseerde uitkomst voor ablatie; de auteurs zien het voordeel van SBRT vooral boven 30 mm. De gerandomiseerde LAVA-CRLM vond geen significant verschil.',
         en='<b>Design:</b> retrospective cohort (2009 to 2016) of 135 patients with 214 colorectal liver metastases (at most three, smaller than 4 cm, no concurrent chemotherapy), treated with microwave ablation or SBRT; adjusted with inverse probability of treatment weighting. <b>Results:</b> median follow-up 24.5 months. 1-year freedom from local progression was 84% (95% CI 0.72 to 0.91) after microwave versus 91% (95% CI 81 to 95) after SBRT (p=0.0214); less local relapse after SBRT (adjusted HR 0.31; 95% CI 0.13 to 0.70; p=0.005; weighted HR 0.38; 95% CI 0.18 to 0.80; p=0.011). <b>Meaning:</b> an unfavourable non-randomised result for ablation; the authors see the SBRT advantage mainly above 30 mm. The randomised LAVA-CRLM trial found no significant difference.',
         vgl_nl='Gewogen (135 patiënten, kleiner dan 4 cm): 1-jaars vrijheid van lokale progressie 84% na microwave tegen 91% na SBRT; meer lokaal recidief na microwave (gewogen HR 0,38; p=0,011).',
         vgl_en='Weighted (135 patients, smaller than 4 cm): 1-year freedom from local progression 84% after microwave versus 91% after SBRT; more local relapse after microwave (weighted HR 0.38; p=0.011).',
         pop={'gmax': 4.0, 'nmax': 3, 'bewijs': ['maximum diameter of the liver lesions less than 4 cm', 'no more than three liver lesions'], 'door': DOOR}),
    dict(doi='10.3389/fonc.2020.553556',
         titel='Ten-Year Outcomes of Percutaneous Radiofrequency Ablation for Colorectal Cancer Liver Metastases in Perivascular vs. Non-Perivascular Locations: A Propensity-Score Matched Study',
         tijdschrift='Frontiers in Oncology', jaar=2020, sk=202001, auteur='Jiang et al.',
         score={'d': 'retro', 'n': 388, 'cmp': 0, 't': 'C'},
         vs=[], vsreden='ligging (perivasculair tegen niet-perivasculair) binnen RFA, geen behandelvergelijking', groep=None,
         nl='<b>Opzet:</b> retrospectief cohort van 388 opeenvolgende patiënten met colorectale levermetastasen die tussen januari 2006 en december 2018 percutane RFA kregen; propensity score matching van perivasculaire tegen niet-perivasculaire metastasen (104 tegen 104). <b>Resultaten:</b> cumulatieve lokale tumorprogressie na 1, 3 en 5 jaar 14,8%, 18,9% en 18,9% perivasculair versus 13,1%, 15,5% en 15,5% niet-perivasculair (HR 1,224; p=0,567); 5- en 10-jaarsoverleving 23,9% en 18,7% versus 27,2% en 22,6% (p=0,801). Majeure complicaties 1,0% in beide groepen. Tumorgrootte was de enige onafhankelijke voorspeller van lokale tumorprogressie (HR 2,314; p=0,002); een diameter boven 3 cm, een rechtszijdige primaire tumor, meerdere tumoren en extrahepatische metastasen voorspelden een kortere overleving. <b>Betekenis:</b> suggereert dat perivasculaire ligging op zich geen reden is om van RFA af te zien; retrospectief en niet gerandomiseerd.',
         en='<b>Design:</b> retrospective cohort of 388 consecutive patients with colorectal liver metastases who underwent percutaneous RFA between January 2006 and December 2018; propensity score matching of perivascular versus non-perivascular metastases (104 versus 104). <b>Results:</b> cumulative local tumour progression at 1, 3 and 5 years 14.8%, 18.9% and 18.9% perivascular versus 13.1%, 15.5% and 15.5% non-perivascular (HR 1.224; p=0.567); 5- and 10-year survival 23.9% and 18.7% versus 27.2% and 22.6% (p=0.801). Major complications 1.0% in both groups. Tumour size was the only independent predictor of local tumour progression (HR 2.314; p=0.002); a diameter above 3 cm, a right-sided primary, multiple tumours and extrahepatic metastases predicted shorter survival. <b>Meaning:</b> suggests that perivascular location by itself is no reason to forgo RFA; retrospective and not randomised.',
         vgl_nl=None, vgl_en=None,
         pop={'geen': True, 'door': DOOR}),
]

# ---------------------------------------------------------------- tekstwijzigingen (5: vgl_sam klein ablatie|chirurgie,
# vgl_sam klein ablatie|radiotherapie, platte vgl_sam ablatie|radiotherapie, vgl_sam groot ablatie|chirurgie, results)
GROEP_WIJZ = [
    # 1a. klein / ablatie|chirurgie / o: gematcht Zweeds landelijk register tot 3 cm (Tinguely 2020)
    ('klein', 'ablatie|chirurgie', 'o', {
        'nl': ('55,2% tegen 55,1% (Hansen et al., Ann Surg Oncol 2026).',
               '55,2% tegen 55,1% (Hansen et al., Ann Surg Oncol 2026). Gematcht Zweeds landelijk register: 3-jaarsoverleving 76% tegen 76% (Tinguely et al., Eur J Surg Oncol 2020).'),
        'en': ('55.2% versus 55.1% (Hansen et al., Ann Surg Oncol 2026).',
               '55.2% versus 55.1% (Hansen et al., Ann Surg Oncol 2026). Matched Swedish nationwide registry: 3-year survival 76% versus 76% (Tinguely et al., Eur J Surg Oncol 2020).'),
    }),
    # 1b. klein / ablatie|chirurgie / l: landelijk Zweeds cohort over alle groottes (Scherman 2020) bij de bestaande zin
    ('klein', 'ablatie|chirurgie', 'l', {
        'nl': ('(HR 1,56; Ansab et al., Transl Cancer Res 2025)',
               '(HR 1,56; Ansab et al., Transl Cancer Res 2025; in een landelijk Zweeds cohort HR 2,1, Scherman et al., Eur J Surg Oncol 2020)'),
        'en': ('(HR 1.56; Ansab et al., Transl Cancer Res 2025)',
               '(HR 1.56; Ansab et al., Transl Cancer Res 2025; in a Swedish nationwide cohort HR 2.1, Scherman et al., Eur J Surg Oncol 2020)'),
    }),
    # 2. klein / ablatie|radiotherapie / l: gewogen cohort met minder lokaal recidief na SBRT (Franzese 2018)
    ('klein', 'ablatie|radiotherapie', 'l', {
        'nl': ('(HR 0,87; p=0,70) (LAVA-CRLM; Risumlund et al., Lancet Reg Health Eur 2026).',
               '(HR 0,87; p=0,70) (LAVA-CRLM; Risumlund et al., Lancet Reg Health Eur 2026). Een gewogen cohort (135 patiënten) vond wel minder lokaal recidief na SBRT (HR 0,38; p=0,011; Franzese et al., J Cancer Res Clin Oncol 2018).'),
        'en': ('(HR 0.87; p=0.70) (LAVA-CRLM; Risumlund et al., Lancet Reg Health Eur 2026).',
               '(HR 0.87; p=0.70) (LAVA-CRLM; Risumlund et al., Lancet Reg Health Eur 2026). A weighted cohort (135 patients) did find less local relapse after SBRT (HR 0.38; p=0.011; Franzese et al., J Cancer Res Clin Oncol 2018).'),
    }),
    # 4. groot / ablatie|chirurgie / l: gematcht cohort met grens bij 3 cm (Luo 2020)
    ('groot', 'ablatie|chirurgie', 'l', {
        'nl': ('lokale controle niet significant verschillend (HR 1,48; p=0,31) (AmCORE; Cancers 2026).',
               'lokale controle niet significant verschillend (HR 1,48; p=0,31) (AmCORE; Cancers 2026). Gematcht cohort: boven 3 cm lever-progressievrije overleving 5 tegen 11 maanden (p=0,001), tot 3 cm geen verschil (Luo et al., PeerJ 2020).'),
        'en': ('local control not significantly different (HR 1.48; p=0.31) (AmCORE; Cancers 2026).',
               'local control not significantly different (HR 1.48; p=0.31) (AmCORE; Cancers 2026). Matched cohort: above 3 cm liver progression-free survival 5 versus 11 months (p=0.001), no difference up to 3 cm (Luo et al., PeerJ 2020).'),
    }),
]
# 3. vgl_sam (plat) ablatie|radiotherapie: zin over het gewogen cohort (Franzese 2018)
VGL_SAM_RT = {
    'nl': ('tussen RFA en ablatieve radiotherapie (Rim et al., JHEP Rep 2022).',
           'tussen RFA en ablatieve radiotherapie (Rim et al., JHEP Rep 2022). Een gewogen retrospectief cohort (135 patiënten) vond wel minder lokaal recidief na SBRT dan na microwave (HR 0,38; p=0,011; Franzese et al., J Cancer Res Clin Oncol 2018).'),
    'en': ('between RFA and ablative radiotherapy in the colorectal metastasis studies (Rim et al., JHEP Rep 2022).',
           'between RFA and ablative radiotherapy in the colorectal metastasis studies (Rim et al., JHEP Rep 2022). A weighted retrospective cohort (135 patients) did find less local relapse after SBRT than after microwave (HR 0.38; p=0.011; Franzese et al., J Cancer Res Clin Oncol 2018).'),
}
# 5. results: regel perivasculaire ligging aangevuld (Jiang 2020)
RESULTS_PERIVASC = {
    'nl': ('(p=0,009).',
           '(p=0,009). Een gematcht cohort (104 tegen 104, percutane RFA) vond daarentegen geen verschil: lokale tumorprogressie na 5 jaar <b>18,9% versus 15,5%</b> perivasculair tegen niet-perivasculair (p=0,567; Jiang et al., Front Oncol 2020).'),
    'en': ('(p=0.009).',
           '(p=0.009). A matched cohort (104 versus 104, percutaneous RFA), however, found no difference: 5-year local tumour progression <b>18.9% versus 15.5%</b> perivascular versus non-perivascular (p=0.567; Jiang et al., Front Oncol 2020).'),
}
RESULTS_ANKER = {'nl': 'perivasculaire ligging (OR 6,673)', 'en': 'perivascular location (OR 6.673)'}

AFKORTINGEN = {'PeerJ': 'PeerJ'}

# ---------------------------------------------------------------- besluiten (doi, pmid, besluit, reden)
BESLUITEN = [
 ('10.1080/02656736.2021.1892835', '33657952', 'gezien_archief', 'resectie plus open MWA (57) tegen resectie alleen (380), eencentrum PSM: OS en DFS gelijk, meer intrahepatisch recidief; geen getallen in abstract; landelijke HPB 2024 en Frontiers 2025 op de pagina dekken resectie plus ablatie beter'),
 ('10.4143/crt.2021.674', '34645129', 'uitgesteld', 'RFA tegen SBRT, IPTW (222 pt): abstract in het repo afgebroken midden in de resultaten (tussen "p" en "2 cm"), algemene FFLP-cijfers ontbreken; opnieuw beoordelen met volledig abstract (SBRT beter boven 2 cm, HR 0,153)'),
 ('10.1016/j.hpb.2021.03.014', '33934959', 'gezien_archief', 'resectie plus IORFA bij meervoudige irresectabele CRLM tegen resectie alleen (PSM): 3-jaars OS 54,2% tegen 60,9% (p=0,389); Frontiers 2025 en HPB 2024 op de pagina dekken dit'),
 ('10.1080/02656736.2021.1968511', '34423716', 'gezien_archief', 'percutane MWA tegen resectie PSM (184 pt): OS gelijk, LTPFS slechter na MWA (p=0,049), opname 1 tegen 7 dagen, majeure complicaties 2% tegen 12,9%; zelfde patroon als Xu (Eur Radiol 2022) en COLLISION op de pagina'),
 ('10.3389/fonc.2021.758552', '34745996', 'gezien_archief', 'NAC plus RFA tegen RFA alleen: slechts 29 gematchte paren, eencentrum; overlappend cohort met 10.3390/cancers14215320 (eerder gezien_archief); geen basis voor een uitspraak over neoadjuvante therapie'),
 ('10.3310/hta24210', '32370822', 'gezien_archief', 'LAVA (VK/NL) RCT resectie tegen ablatie bij hoog chirurgisch risico: gestopt na de pilot, 9 gerandomiseerd van 59 geschikt, geen uitkomsten; COLLISION op de pagina laat zien dat de vergelijking wel te randomiseren is'),
 ('10.5009/gnl19233', '32036644', 'afgewezen', 'buiten IR: narratieve review ALPPS-register; screening rct onjuist'),
 ('10.14366/usg.20052', '32660211', 'afgewezen', 'verkeerde populatie: beeldfusie bij RFA, 69 van 70 patiënten HCC, één CRLM'),
 ('10.3389/fonc.2020.561669', '33312946', 'gezien_archief', 'meta-analyse RFA tegen resectie bij solitaire CRLM (10 studies): resectie beter, gelijk bij ≤3 cm; geen getallen in abstract; Ansab (TCR 2025) en Yang (Int J Surg 2021) op de pagina dekken dit'),
 ('10.1371/journal.pone.0230914', '32320417', 'afgewezen', 'buiten kaart: meta-analyse overwegend leverchirurgie bij ouderen; geen gepoolde ablatie-uitkomst'),
 ('10.1016/j.ejso.2020.07.030', '32828581', 'opgenomen', 'landelijk Zweeds cohort 2009 tot 2013 (1200 resectie, 125 ablatie): relatieve 5-jaarsoverleving 32,0% tegen 54,7%, gewogen HR 2,1 (1,5 tot 3,0); belangrijke ongunstige populatiegebaseerde uitkomst; latest, vgl_res en zin in vgl_sam klein ablatie tegen chirurgie'),
 ('10.1016/j.hpb.2020.10.003', '33218949', 'gezien_archief', 'Nederlands landelijk register (DHCA) resectie plus ablatie tegen resectie, PSM 734 paren: opname 6 tegen 7 dagen, 30-dagenmortaliteit 0,7% tegen 2,3%, verschil verdwijnt na correctie voor majeure hepatectomie; zelfde register als HPB 2024 op de pagina'),
 ('10.7717/peerj.8398', '32025372', 'opgenomen', 'PSM resectabel-ableerbare oligometastasen (145 tegen 145): 5-jaars OS 42,5% tegen 53,6% (p=0,075), lever-PFS boven 3 cm 5 tegen 11 maanden (p=0,001), tot 3 cm geen verschil; steunt de 3 cm-grens naast AmCORE; latest, vgl_res en zin in vgl_sam groot'),
 ('10.1002/jso.26237', '32976655', 'gezien_archief', 'chirurgische MWA, gemengde tumoren (179 pt): LR 13,1% bij CRLM, alleen marge modificeerbaar; margemeta-analyse (Chlorogiannis 2023) op de pagina sterker; zelfde reeks als 10.1016/j.surg.2017.10.026'),
 ('10.1016/j.hpb.2019.12.003', '31959486', 'afgewezen', 'buiten kaart: HAI-pomp bij chirurgie/ablatie, geen ablatie-uitkomst'),
 ('10.3389/fonc.2020.553556', '33178581', 'opgenomen', 'percutane RFA perivasculair tegen niet-perivasculair, PSM 104 paren, 10 jaar follow-up: 5-jaars LTP 18,9% tegen 15,5% (p=0,567), majeure complicaties 1%; nuanceert de resultaatregel over perivasculaire ligging; latest en resultaatregel'),
 ('10.1245/s10434-020-08243-w', '32060758', 'gezien_archief', 'laparoscopische tegen open chirurgische ablatie (PSM 110 laesies per groep): ASR na 12 maanden 9,1% tegen 8,2%; chirurgische techniekvraag, raakt de pagina niet'),
 ('10.1002/jhbp.868', '33200538', 'afgewezen', 'buiten kaart: Japanse richtlijn voor levermetastasen van niet-colorectale primaire tumoren'),
 ('10.1007/s00270-020-02646-8', '32974773', 'afgewezen', 'buiten kaart: DEBIRI-TACE (CIREL-interimanalyse); ablatie alleen bij 8% in combinatie'),
 ('10.1186/s12957-020-01849-0', '32312256', 'gezien_archief', 'RFA tegen herhaalde resectie bij recidief (194 pt, PSM): OS en DFS gelijk, minder complicaties; geen getallen in abstract; Anticancer Res 2026 op de pagina sterker'),
 ('10.1016/j.ejso.2019.12.003', '31862133', 'gezien_archief', 'meta-analyse 20 studies (860 pt) LAT bij resectabele CRLM, laag bewijs: resectie beter (RFA 5-jaars OS RR 0,76); Ansab (TCR 2025, GRADE) en Yang (Int J Surg 2021) op de pagina'),
 ('10.1016/j.hpb.2019.10.003', '31668753', 'afgewezen', 'buiten kaart: prognostische waarde primaire tumorlokalisatie na resectie en/of ablatie, overwegend resectie; geen ablatie-specifieke uitkomst'),
 ('10.1007/s00464-019-06754-6', '30887184', 'afgewezen', 'buiten IR: laparoscopische herhaalde leverresectie'),
 ('10.1016/j.hpb.2018.12.010', '30718184', 'gezien_archief', 'ACS-NSQIP resectie plus intraoperatieve ablatie tegen resectie alleen (PSM 692 paren): minder morbiditeit (22% tegen 13%); abstract deels afgebroken; landelijke HPB 2024 op de pagina dekt resectie plus ablatie'),
 ('10.3389/fonc.2019.01052', '31750233', 'gezien_archief', 'systematische review ablatie tegen resectie (18 studies), geen gepoolde getallen; recentere meta-analyses op de pagina'),
 ('10.1245/s10434-018-07133-6', '30830537', 'gezien_archief', 'techniek: fluorescentiebeoordeling van de ablatiezone (34 pt, MSKCC), concordantie 94%; geen klinische uitkomst; Vasiniotis Kamarinos (Cancers 2022) op de pagina'),
 ('10.1016/j.ejso.2019.12.002', '31837931', 'opgenomen', 'landelijk Zweeds register MWA tegen resectie ≤3 cm (2013 tot 2016), PSM 70 tegen 201: 3-jaars OS 76% tegen 76% (p=0,253); populatiegebaseerde gematchte vergelijking voor kleine metastasen, naast MAVERRIC; latest, vgl_res en zin in vgl_sam klein'),
 ('10.3389/fonc.2019.00929', '31608232', 'afgewezen', 'zwak bewijs: stereotactische RFA bij 36 tachtigplussers, gemengd HCC en metastasen, CRLM-aantal niet in abstract'),
 ('10.1016/j.ejrad.2018.03.015', '29685527', 'gezien_archief', 'cTACE palliatief tegen cTACE gevolgd door ablatie (452 pt): OS 12,6 tegen 25,8 maanden, groepen niet vergelijkbaar (selectie op ableerbaarheid); cTACE geen standaard bij CRLM'),
 ('10.1186/s12885-018-4716-8', '30111304', 'gezien_archief', 'studieprotocol COLLISION; de resultaten (Lancet Oncol 2025) staan op de pagina'),
 ('10.1016/j.hpb.2018.05.012', '29929785', 'gezien_archief', 'MWA (thermosphere) tegen RFA, retrospectief (105 pt): LR per laesie 10% tegen 20% (p=0,020); RCT (Radosevic 2022) en meta-analyse (Tang 2023) op de pagina'),
 ('10.1002/ajum.12088', '34760508', 'gezien_archief', 'systematische review prognostische factoren na echogeleide percutane ablatie (18 studies): mediane 3-jaarsoverleving 58%; geen gepoolde analyse; raakt de pagina niet'),
 ('10.2967/jnumed.117.194506', '29439012', 'gezien_archief', 'MSKCC-reeks (39 pt): biopsie-positief 80% tegen 29% LTP, SUV-ratio voorspellend; Vasiniotis Kamarinos (Cancers 2022) op de pagina is de completere publicatie'),
 ('10.1371/journal.pone.0193385', '29543821', 'gezien_archief', 'synchrone CRLM: RFA tegen resectie bij simultane ingreep, gematcht 5-jaars OS 39,4% tegen 37,5% (p=0,782); Xu (Eur Radiol 2022) op de pagina dekt synchrone ziekte'),
 ('10.1007/s00432-018-2692-7', '29934790', 'opgenomen', 'MWA tegen SBRT, IPTW (135 pt, <4 cm): 1-jaars FFLP 84% tegen 91%, gewogen HR 0,38 (p=0,011) in het voordeel van SBRT; ongunstige gecorrigeerde vergelijking naast LAVA-CRLM; latest, vgl_res en zinnen in vgl_sam ablatie tegen radiotherapie'),
 ('10.1007/s00270-018-1937-9', '29582125', 'gezien_archief', 'prognostisch: rechtszijdige primaire tumor slechter na RFA (102 pt, PSM); raakt de kaarttekst niet'),
 ('10.1007/s00330-018-5469-0', '29736846', 'gezien_archief', 'diagnostiek: MRI gevoeliger dan CT en PET/CT voor lokale behandeling (80 casussen); CAMINO (Lancet Oncol 2023) op de pagina sterker'),
 ('10.1186/s12957-018-1494-3', '30322402', 'gezien_archief', 'RFA tegen resectie bij resectabele CRLM, PSM 46 tegen 92: OS gelijk, DFS korter na RFA behalve ≤3 cm; klein; Luo (PeerJ 2020) en AmCORE laten hetzelfde beter zien'),
 ('10.1016/j.ejso.2016.12.004', '28109674', 'gezien_archief', 'IRE eencentrum niet-gerandomiseerd (30 pt, 23 CRLM): succes 65,8% na 6 maanden; COLDFIRE-2 op de pagina sterker'),
 ('10.1016/j.hpb.2017.05.011', '28687147', 'gezien_archief', 'meta-analyse RFA tegen resectie: minder complicaties (OR 0,44), meer lokaal recidief (OR 9,56) en lagere 5-jaars OS (OR 2,35); oudere en kleinere versie van Yang (Int J Surg 2021) op de pagina'),
]
# Niet vastgelegd: 10.1245/s10434-017-5839-x (neuro-endocriene levermetastasen) staat ook in de wachtrij van
# net-embolisatie; die kaart beoordeelt het item.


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
    # publicaties, vgl_res en vgl_pop
    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        key = norm(url)
        if key not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal]['latest'].append([p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append(f"pub {p['doi']}")
        if p['vgl_nl']:
            for taal in ('nl', 'en'):
                c[taal].setdefault('vgl_res', {}).setdefault(key, p['vgl_' + taal])
        if p['groep']:
            for taal in ('nl', 'en'):
                c[taal].setdefault('vgl_pop', {}).setdefault(key, p['groep'])
    # 1, 2 en 4: velden in res_groepen
    for gid, paar, veld, teksten in GROEP_WIJZ:
        for taal, (oud, nieuw) in teksten.items():
            g = [x for x in c[taal]['res_groepen'] if x['id'] == gid]
            if len(g) != 1:
                sys.exit(f'GROEP NIET GEVONDEN: {gid}/{taal}')
            obj = g[0]['vgl_sam'][paar]
            s, gw = vervang_eenmaal(obj[veld], oud, nieuw, f'{gid}/{paar}/{veld}/{taal}')
            obj[veld] = s
            if gw:
                wijz.append(f'res_groepen {gid} {paar} {veld}/{taal}')
    # 3. platte vgl_sam ablatie|radiotherapie
    for taal, (oud, nieuw) in VGL_SAM_RT.items():
        s, gw = vervang_eenmaal(c[taal]['vgl_sam']['ablatie|radiotherapie'], oud, nieuw, f'vgl_sam rt/{taal}')
        c[taal]['vgl_sam']['ablatie|radiotherapie'] = s
        if gw:
            wijz.append(f'vgl_sam ablatie|radiotherapie/{taal}')
    # 5. results perivasculair
    for taal, (oud, nieuw) in RESULTS_PERIVASC.items():
        lst = c[taal]['results']
        idx = [i for i, x in enumerate(lst) if RESULTS_ANKER[taal] in x]
        if len(idx) != 1:
            sys.exit(f'ANKER NIET GEVONDEN: results perivasculair/{taal}')
        s, gw = vervang_eenmaal(lst[idx[0]], oud, nieuw, f'results/{taal}')
        lst[idx[0]] = s
        if gw:
            wijz.append(f'results perivasculair/{taal}')
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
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
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')
    # vergelijkingen
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
