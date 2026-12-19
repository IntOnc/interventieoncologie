#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart wervel-embolisatie (werker 5). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json (geen volledige tekst beschikbaar).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'wervel-embolisatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest', titel='Benefits of Preoperative Embolization in Surgery for Hypervascular Spinal Tumors: A Meta-Analysis',
         tijdschrift='Spine', jaar=2026, doi='10.1097/brs.0000000000005635', sk=202601, auteur='Daher et al.',
         score={'d': 'meta', 'n': 565, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> meta-analyse van 15 vergelijkende studies naar chirurgie van hypervasculaire wervelkolomtumoren met preoperatieve embolisatie (340 patienten) tegen zonder embolisatie (225 patienten), literatuur tot mei 2025, met een subanalyse van studies zonder significant verschil in de omvang van de chirurgie tussen de groepen. <b>Resultaten:</b> over alle studies samen geen significant verschil op enige uitkomst. In studies met vergelijkbaar ingrijpende chirurgie geen verschil in bloedverlies (p=0,75); alleen in de overige studies meer bloedverlies zonder embolisatie (gemiddeld verschil 283,08 ml; 95%-BI 2,21 tot 563,95; p=0,05). <b>Betekenis:</b> de auteurs concluderen dat het vermeende voordeel kan berusten op confounding door de omvang van de chirurgie en dat de keuze voor embolisatie individueel moet zijn. Gepoolde niet-gerandomiseerde studies (niveau III); het abstract meldt geen uitsplitsing naar angiografische vasculariteit.',
         en='<b>Design:</b> meta-analysis of 15 comparative studies of surgery for hypervascular spinal tumours with preoperative embolization (340 patients) versus without embolization (225 patients), literature up to May 2025, with a subanalysis of studies without a significant difference in surgical invasiveness between groups. <b>Results:</b> across all studies no significant difference in any outcome. In studies with comparable surgical invasiveness no difference in blood loss (p=0.75); only in the remaining studies more blood loss without embolization (mean difference 283.08 mL; 95% CI 2.21 to 563.95; p=0.05). <b>Meaning:</b> the authors conclude that the perceived benefit may reflect confounding by surgical invasiveness and that the decision to embolize should be individualised. Pooled non-randomised studies (level III); the abstract reports no breakdown by angiographic vascularity.',
         pop={'geen': True, 'bewijs': ['comparative studies evaluating perioperative outcomes of preoperative embolization (E) versus no embolization (NE) in the surgical treatment of hypervascular spinal tumors'], 'door': DOOR}),
    dict(lijst='latest', titel='Effects of preoperative embolization on outcomes in histopathologically nonhypervascular spinal metastases: a propensity score-matched study',
         tijdschrift='Journal of Neurosurgery: Spine', jaar=2025, doi='10.3171/2025.6.spine25223', sk=202501, auteur='Liao et al.',
         score={'d': 'retro', 'n': 152, 'mc': 0, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve propensity-score-gematchte studie bij 152 patienten met histopathologisch niet-hypervasculaire thoracolumbale wervelmetastasen, geopereerd van januari 2018 tot december 2022; 55 gematchte paren (110 patienten) met of zonder preoperatieve embolisatie. <b>Resultaten:</b> embolisatie tegen geen embolisatie: bloedverlies mediaan 600 ml (IQR 300 tot 1200) versus 900 ml (IQR 500 tot 1800) (p=0,02), massaal bloedverlies (2500 ml of meer) 5,5% versus 18,2% (p=0,03; OR 0,26; 95%-BI 0,06 tot 0,91). Geen verschil in transfusie, operatieduur, heroperatie of sterfte na 30 en 90 dagen; 1 ruggenmerginfarct door de embolisatie. Het effect op massaal bloedverlies was groter bij aankleuring op CT-DSA en bij zeer ingrijpende chirurgie (interactie p=0,02 en p=0,03). <b>Betekenis:</b> spreekt de gematchte studie van Groot et al. (2022) tegen, die bij niet-hypervasculaire metastasen geen verschil vond; enkelcentrisch en retrospectief, met vasculariteit bepaald op histologie in plaats van angiografie.',
         en='<b>Design:</b> retrospective propensity score matched study of 152 patients with histopathologically nonhypervascular thoracolumbar spinal metastases operated on between January 2018 and December 2022; 55 matched pairs (110 patients) with or without preoperative embolization. <b>Results:</b> embolization versus no embolization: blood loss median 600 mL (IQR 300 to 1200) versus 900 mL (IQR 500 to 1800) (p=0.02), massive blood loss (2500 mL or more) 5.5% versus 18.2% (p=0.03; OR 0.26; 95% CI 0.06 to 0.91). No difference in transfusion, operation time, reoperation or 30-day and 90-day mortality; 1 embolization-related spinal cord infarction. The effect on massive blood loss was larger with hyperenhancement on CT-DSA and with highly invasive surgery (interaction p=0.02 and p=0.03). <b>Meaning:</b> contradicts the matched study by Groot et al. (2022), which found no difference in nonhypervascular metastases; single-centre and retrospective, with vascularity defined by histology rather than angiography.',
         pop={'geen': True, 'bewijs': ['152 patients diagnosed with nonhypervascular thoracolumbar spinal metastases who underwent surgery between January 2018 and December 2022'], 'door': DOOR}),
    dict(lijst='latest', titel='Surgical Outcomes After Preoperative Embolization in Hypervascular Spinal Metastases: A Propensity Scored Study of 191 Patients',
         tijdschrift='Spine', jaar=2024, doi='10.1097/brs.0000000000005182', sk=202401, auteur='Pierik et al.',
         score={'d': 'retro', 'n': 191, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve propensity-score-gematchte case-controlstudie in 2 academische centra bij 191 patienten met wervelmetastasen van hypervasculaire histologie, zoals niercelcarcinoom; na matching 46 patienten met tegen 46 zonder preoperatieve embolisatie. Tumoren groter dan 9 cm³ konden door de matching niet worden geanalyseerd. <b>Resultaten:</b> embolisatie tegen geen embolisatie: geschat bloedverlies 948 ml (IQR 500 tot 1750) versus 1100 ml (IQR 388 tot 1925) (p=0,68), hemoglobinemassaverlies 201 g versus 232 g (p=0,18); in regressieanalyses geen verband met bloedverlies of transfusie. De 1-jaarsoverleving was hoger na embolisatie (65% versus 43%; p=0,05), vermoedelijk door selectie. <b>Betekenis:</b> een belangrijke negatieve gecorrigeerde studie: bij tumoren kleiner dan 9 cm³ hoeft spoedchirurgie volgens de auteurs niet te wachten op embolisatie. Hypervascularisatie werd bepaald op histologie, niet op angiografie.',
         en='<b>Design:</b> retrospective propensity score matched case-control study at 2 academic centres of 191 patients with spinal metastases from hypervascular histologies such as renal cell carcinoma; after matching 46 patients with versus 46 without preoperative embolization. Tumours larger than 9 cm³ could not be analysed because of the matching constraints. <b>Results:</b> embolization versus no embolization: estimated blood loss 948 mL (IQR 500 to 1750) versus 1100 mL (IQR 388 to 1925) (p=0.68), haemoglobin mass loss 201 g versus 232 g (p=0.18); in regression analyses no association with blood loss or transfusion. 1-year survival was higher after embolization (65% versus 43%; p=0.05), probably due to selection. <b>Meaning:</b> an important negative adjusted study: for tumours smaller than 9 cm³ the authors state that urgent surgery need not be delayed for embolization. Hypervascularity was defined by histology, not angiography.',
         pop={'geen': True, 'bewijs': ['The constraints of propensity score matching did not allow analysis of patients with tumor volumes >9 cm 3'], 'door': DOOR}),
    dict(lijst='latest', titel='The Optimal Time between Embolization and Surgery for Hypervascular Spinal Metastatic Tumors : A Systematic Review and Meta-Analysis',
         tijdschrift='Journal of Korean Neurosurgical Society', jaar=2023, doi='10.3340/jkns.2022.0204', sk=202301, auteur='Yuh et al.',
         score={'d': 'meta', 'n': 390, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 7 direct vergelijkende studies naar het interval tussen trans-arteriele embolisatie en chirurgie bij hypervasculaire wervelmetastasen: 196 patienten met vroege chirurgie (binnen 1 tot 2 dagen) en 194 met late chirurgie. <b>Resultaten:</b> over het geheel geen verschil in bloedverlies naar interval (gemiddeld verschil 86,3 ml; 95%-BI -95,5 tot 268,1; p=0,35). Na complete embolisatie minder bloedverlies bij chirurgie binnen 24 uur (gemiddeld verschil 233,3 ml; 95%-BI 76,0 tot 390,5; p=0,004); na partiele embolisatie geen verschil. <b>Betekenis:</b> ondersteunt chirurgie binnen 24 uur na complete embolisatie; de winst komt uit een subgroepanalyse van een kleine meta-analyse en is daarmee hypothesevormend.',
         en='<b>Design:</b> systematic review and meta-analysis of 7 direct comparative studies on the interval between transarterial embolization and surgery for hypervascular spinal metastases: 196 patients with early surgery (within 1 to 2 days) and 194 with late surgery. <b>Results:</b> overall no difference in blood loss by interval (mean difference 86.3 mL; 95% CI -95.5 to 268.1; p=0.35). After complete embolization less blood loss with surgery within 24 hours (mean difference 233.3 mL; 95% CI 76.0 to 390.5; p=0.004); after partial embolization no difference. <b>Meaning:</b> supports surgery within 24 hours after complete embolization; the gain comes from a subgroup analysis of a small meta-analysis and is therefore hypothesis-generating.',
         pop={'geen': True, 'bewijs': ['direct comparative studies of EBL stratified by the timing of surgery after TAE for spinal metastasis'], 'door': DOOR}),
    dict(lijst='latest', titel='Neoadjuvant Arterial Embolization of Spine Metastases Associated With Improved Local Control in Patients Receiving Surgical Decompression and Stereotactic Body Radiotherapy',
         tijdschrift='Neurosurgery', jaar=2023, doi='10.1227/neu.0000000000002411', sk=202301, auteur='Damante et al.',
         score={'d': 'retro', 'n': 117, 'mc': 0, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve studie uit 1 centrum (2012 tot 2020) bij 117 patienten met wervelmetastasen van solide tumoren, behandeld met chirurgie en adjuvante SBRT: 47 (40,2%) met en 70 (59,8%) zonder preoperatieve arteriele embolisatie; lokale controle op MRI. <b>Resultaten:</b> embolisatie tegen geen embolisatie: mediane lokale controle 14,2 versus 6,3 maanden (p=0,0434). Een embolisatiegraad van 82,5% of meer voorspelde betere lokale controle (AUC 0,808; p<0,0001); pijnscores daalden direct na embolisatie (p<0,001). <b>Betekenis:</b> eerste aanwijzing voor een effect van embolisatie op lokale controle naast bloedverlies, maar niet gerandomiseerd en zonder gemelde correctie voor verschillen tussen de groepen; de auteurs vragen om prospectief onderzoek.',
         en='<b>Design:</b> retrospective single-centre study (2012 to 2020) of 117 patients with spinal metastases from solid tumours treated with surgery and adjuvant SBRT: 47 (40.2%) with and 70 (59.8%) without preoperative arterial embolization; local control on MRI. <b>Results:</b> embolization versus no embolization: median local control 14.2 versus 6.3 months (p=0.0434). Embolization of 82.5% or more predicted better local control (AUC 0.808; p<0.0001); pain scores fell immediately after embolization (p<0.001). <b>Meaning:</b> first signal of an effect of embolization on local control beyond blood loss, but not randomised and without reported adjustment for differences between groups; the authors call for prospective study.',
         pop={'geen': True, 'bewijs': ['117 patients with spinal metastases from various solid tumor malignancies managed with surgery and adjuvant SBRT with or without preoperative spinal arterial embolization'], 'door': DOOR}),
    dict(lijst='core', titel='Preoperative Embolization of Spinal Tumors: A Systematic Review and Meta-Analysis',
         tijdschrift='World Neurosurgery', jaar=2015, doi='10.1016/j.wneu.2015.11.064', sk=201501, auteur='Griessenauer et al.',
         score={'d': 'meta', 'n': 1305, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 37 studies (1305 patienten) naar preoperatieve embolisatie van wervelkolomtumoren, over techniek, effectiviteit en complicaties. <b>Resultaten:</b> niercelcarcinoom was 47,4% (95%-BI 39,4 tot 55,4) van alle geemboliseerde tumoren; complete devascularisatie 68,3% (95%-BI 60,0 tot 76,6); complicaties 3,1% (95%-BI 1,2 tot 4,9). Polyvinylalcohol en Onyx gaven vergelijkbaar bloedverlies en een vergelijkbaar percentage complete embolisatie; in recentere studies was het bloedverlies lager dan in oudere, bij een gelijkblijvend percentage complete embolisatie. <b>Betekenis:</b> de breedste synthese over techniek en veiligheid; volgens de auteurs gefragmenteerd en grotendeels retrospectief bewijs met wisselende technieken, zonder gepoolde vergelijking met geen embolisatie.',
         en='<b>Design:</b> systematic review and meta-analysis of 37 studies (1305 patients) of preoperative embolization of spinal tumours, covering technique, efficacy and complications. <b>Results:</b> renal cell carcinoma made up 47.4% (95% CI 39.4 to 55.4) of all embolized tumours; complete devascularization 68.3% (95% CI 60.0 to 76.6); complications 3.1% (95% CI 1.2 to 4.9). Polyvinyl alcohol and Onyx gave similar blood loss and similar rates of complete embolization; more recent studies reported lower blood loss than earlier ones, with a stable rate of complete embolization. <b>Meaning:</b> the broadest synthesis on technique and safety; according to the authors fragmented and largely retrospective evidence with varying techniques, without a pooled comparison with no embolization.',
         pop={'geen': True, 'bewijs': ['original studies, studies of ≥ 10 patients (except Onyx because of the scarcity of available data), embolization through vascular access, and reporting of the embolic agent used'], 'door': DOOR}),
]

AFKORTINGEN = {'World Neurosurgery': 'World Neurosurg', 'Journal of Korean Neurosurgical Society': 'J Korean Neurosurg Soc'}

# ---------------------------------------------------------------- tekstwijzigingen
# (pad, taal, oude tekst (deel), nieuwe tekst (deel)); pad = veldnaam in cards[KAART][taal] of 'pos.v'.
VERVANG = [
    # 1. bl: recentere meta-analyse zonder consistent voordeel
    ('bl', 'nl',
     'maar het voordeel is vooral aangetoond bij tumoren die angiografisch hypervasculair zijn.',
     'maar het voordeel is vooral aangetoond bij tumoren die angiografisch hypervasculair zijn. Een recentere meta-analyse van 15 vergelijkende studies (2026) vond echter geen consistent voordeel: minder bloedverlies werd alleen gezien in studies die niet corrigeerden voor verschillen in de omvang van de chirurgie.'),
    ('bl', 'en',
     'but the benefit is mainly demonstrated for tumours that are angiographically hypervascular.',
     'but the benefit is mainly demonstrated for tumours that are angiographically hypervascular. A more recent meta-analysis of 15 comparative studies (2026), however, found no consistent benefit: less blood loss was seen only in studies that did not account for differences in surgical invasiveness.'),
    # 2. pos.v: [[verify]] vervangen door geverifieerde getallen (Gao et al., World Neurosurg 2021, abstract)
    ('pos.v', 'nl',
     'Preoperatieve embolisatie verlaagt het intraoperatieve bloedverlies significant in een systematische review en meta-analyse; het gepoolde verschil in milliliters en het effect op transfusiebehoefte zijn nog te verifiëren. [[verify]]',
     'Embolisatie tegen geen embolisatie bij hypervasculaire tumoren, in een meta-analyse van 12 studies (744 patienten): intraoperatief bloedverlies gemiddeld 1171,49 ml lager (95%-BI 59,88 tot 2283,10; p=0,039), 3,13 eenheden minder transfusie (p<0,001); bij niet-hypervasculaire tumoren geen verschil (Gao et al., World Neurosurg 2021). Gecorrigeerde vergelijkingen zijn niet eenduidig (Pierik et al., Spine 2024; Daher et al., Spine 2026).'),
    ('pos.v', 'en',
     'Preoperative embolisation significantly reduces intraoperative blood loss in a systematic review and meta-analysis; the pooled difference in millilitres and the effect on transfusion requirement still need verification. [[verify]]',
     'Embolization versus no embolization in hypervascular tumours, in a meta-analysis of 12 studies (744 patients): intraoperative blood loss on average 1171.49 mL lower (95% CI 59.88 to 2283.10; p=0.039), 3.13 units less transfusion (p<0.001); no difference in nonhypervascular tumours (Gao et al., World Neurosurg 2021). Adjusted comparisons are not consistent (Pierik et al., Spine 2024; Daher et al., Spine 2026).'),
    # 5. results: veiligheid met getal
    ('results', 'nl',
     'Doorgaans goed verdragen, met een post-embolisatiesyndroom als meest voorkomende bijwerking.',
     'Doorgaans goed verdragen, met een post-embolisatiesyndroom als meest voorkomende bijwerking. In een meta-analyse van 37 studies (1305 patienten) was de complicatiekans <b>3,1%</b> (95%-BI 1,2 tot 4,9) en werd complete devascularisatie bereikt bij 68,3% (Griessenauer et al., World Neurosurg 2015).'),
    ('results', 'en',
     'Generally well tolerated, with a post-embolisation syndrome the most common adverse event.',
     'Generally well tolerated, with a post-embolisation syndrome the most common adverse event. In a meta-analysis of 37 studies (1305 patients) the complication rate was <b>3.1%</b> (95% CI 1.2 to 4.9) and complete devascularization was achieved in 68.3% (Griessenauer et al., World Neurosurg 2015).'),
]

# Correcties in bestaande literatuurrijen: (url-fragment, taal, element-index, oud, nieuw)
RIJ_CORRECTIES = [
    # 6. Groot et al.: de armen waren omgedraaid (abstract: non-PE 0.6 l, PE 0.9 l)
    ('pubmed.ncbi.nlm.nih.gov/35263662', 'nl', 3, 'verschilde niet tussen embolisatie en controle (0,6 l versus 0,9 l, p 0,32)',
     'verschilde niet tussen embolisatie en controle (0,9 l versus 0,6 l, p=0,32)'),
    ('pubmed.ncbi.nlm.nih.gov/35263662', 'en', 3, 'did not differ between embolization and control (0.6 L versus 0.9 L, p 0.32)',
     'did not differ between embolization and control (0.9 L versus 0.6 L, p=0.32)'),
    # Gao et al.: tijdschrift was als afkorting van een verkeerd blad ingevuld (DOI 10.1016/j.wneu.2021.06.062)
    ('sciencedirect.com/science/article/abs/pii/s1878875021008937', 'nl', 1, 'Eur J Surg Oncol · 2021', 'World Neurosurgery · 2021'),
    ('sciencedirect.com/science/article/abs/pii/s1878875021008937', 'en', 1, 'Eur J Surg Oncol · 2021', 'World Neurosurgery · 2021'),
]

# 3 en 4. nieuwe resultaatregels, ingevoegd na een ankerregel
NIEUWE_REGELS = [
    ('Het voordeel is vooral aangetoond bij', 'The benefit is mainly demonstrated for',
     'Gecorrigeerde vergelijkingen (propensity score) zijn niet eenduidig. Bij hypervasculaire histologie (46 tegen 46 patienten, tumoren kleiner dan 9 cm³) embolisatie tegen geen embolisatie: bloedverlies <b>948 versus 1100 ml</b> (p=0,68), zonder verschil in transfusie (Pierik et al., Spine 2024). Bij niet-hypervasculaire metastasen geen verschil in een studie met 53 paren (p=0,32) (Groot et al., Spine J 2022), maar wel in een studie met 55 paren: mediaan <b>600 versus 900 ml</b> (p=0,02), met 1 ruggenmerginfarct door de embolisatie (Liao et al., J Neurosurg Spine 2025).',
     'Adjusted comparisons (propensity score) are not consistent. In hypervascular histologies (46 versus 46 patients, tumours smaller than 9 cm³) embolization versus no embolization: blood loss <b>948 versus 1100 mL</b> (p=0.68), with no difference in transfusion (Pierik et al., Spine 2024). In nonhypervascular metastases no difference in a study of 53 pairs (p=0.32) (Groot et al., Spine J 2022), but a difference in a study of 55 pairs: median <b>600 versus 900 mL</b> (p=0.02), with 1 embolization-related spinal cord infarction (Liao et al., J Neurosurg Spine 2025).'),
    ('Gecorrigeerde vergelijkingen (propensity score)', 'Adjusted comparisons (propensity score)',
     'Timing: in een meta-analyse van 7 studies (196 patienten met vroege en 194 met late chirurgie) maakte het interval over het geheel niet uit (p=0,35); na complete embolisatie gaf chirurgie binnen 24 uur <b>233,3 ml</b> minder bloedverlies (95%-BI 76,0 tot 390,5; p=0,004) (Yuh et al., J Korean Neurosurg Soc 2023).',
     'Timing: in a meta-analysis of 7 studies (196 patients with early and 194 with late surgery) the interval made no overall difference (p=0.35); after complete embolization, surgery within 24 hours gave <b>233.3 mL</b> less blood loss (95% CI 76.0 to 390.5; p=0.004) (Yuh et al., J Korean Neurosurg Soc 2023).'),
]

# ---------------------------------------------------------------- gezien.json
BESLUITEN = {
 '10.1097/brs.0000000000005635': ('opgenomen', 'meta-analyse 15 vergelijkende studies (340 met, 225 zonder embolisatie): geen consistent voordeel, minder bloedverlies alleen in studies zonder correctie voor omvang chirurgie; belangrijke ongunstige uitkomst; latest, bl en pos.v bijgewerkt'),
 '10.1177/21925682261416419': ('afgewezen', 'buiten kaart: narratieve review van AO Spine-registers over primaire wervelkolomtumoren, geen embolisatie-uitkomsten'),
 '10.1186/s12883-026-05328-z': ('afgewezen', 'case report: systematische review van case reports over hemangioblastoom in de zwangerschap, embolisatie bij 5'),
 '10.14245/ns.26520256.0128': ('afgewezen', 'buiten IR: chirurgische vergelijking sagittale tegen totale wervelresectie; embolisatie alleen als matchingvariabele'),
 '10.1016/j.spinee.2024.12.032': ('gezien_archief', 'staat al op de kaart (Al-Mistarehi et al., Spine J 2025); samenvatting op de kaart mist de getallen uit het abstract (EBL -284,37 ml; p=0,002), betrouwbaarheidsinterval in het abstract is verminkt'),
 '10.3171/2025.6.spine25223': ('opgenomen', 'PSM 55 paren, histopathologisch niet-hypervasculaire metastasen: bloedverlies 600 tegen 900 ml (p=0,02), 1 ruggenmerginfarct; spreekt Groot et al. 2022 tegen; latest en results'),
 '10.1097/brs.0000000000005556': ('afgewezen', 'commentaar: brief bij Pierik et al. (Spine 2024), geen eigen data en geen abstract'),
 '10.1177/15910199241227990': ('gezien_archief', 'meta-analyse Onyx (11 studies, 127 patienten): complicaties 1%, complete blushreductie 52%; kleine, heterogene data; veiligheid breder getoond door Griessenauer et al. 2015 op de kaart'),
 '10.3390/jcm13185586': ('afgewezen', 'buiten kaart: ribhemangioom, systematische review van case reports'),
 '10.1097/brs.0000000000005182': ('opgenomen', 'PSM 46 tegen 46 bij hypervasculaire histologie (twee centra): geen verschil in bloedverlies (948 tegen 1100 ml; p=0,68) of transfusie; belangrijke negatieve gecorrigeerde studie; latest en results; brief van Matsuo et al. (10.1097/brs.0000000000005556) is commentaar'),
 '10.1007/s00586-023-07898-9': ('gezien_archief', 'meta-analyse 17 studies over alle wervelkolomtumoren: WMD 324,15 ml, maar het 95%-BI in het abstract (89,50 tot 1640,9) lijkt overgenomen uit een andere studie; voegt niets toe aan Gao et al. 2021 en Gong et al. 2021 op de kaart'),
 '10.1016/j.jocn.2023.05.015': ('afgewezen', 'buiten kaart: LMWH bij preoperatieve DVT bij wervelmetastasen; screening noemde RCT, feitelijk prospectief cohort'),
 '10.3340/jkns.2022.0204': ('opgenomen', 'meta-analyse 7 studies naar interval embolisatie tot chirurgie: overall geen verschil (p=0,35), na complete embolisatie binnen 24 uur 233,3 ml minder bloedverlies (p=0,004); latest en results'),
 '10.1227/neu.0000000000002411': ('opgenomen', 'retrospectief 117 (screening noemde prospectief): chirurgie en SBRT met tegen zonder embolisatie, mediane lokale controle 14,2 tegen 6,3 maanden (p=0,0434); nieuw eindpunt, zonder correctie voor selectie; latest'),
 '10.3389/fonc.2023.1110917': ('afgewezen', 'geen kaart: bronchiale arteriele chemo-embolisatie bij NSCLC, geen wervelembolisatie'),
 '10.1016/j.jocn.2022.03.040': ('afgewezen', 'buiten kaart: aneurysmatische botcyste van de wervelkolom (benigne), embolisatie niet apart geanalyseerd'),
 '10.3390/cancers14040937': ('afgewezen', 'buiten kaart: inoperabele reuzenceltumor van de wervelkolom (primair, benigne), SAE tegen denosumab en radiotherapie; kaart gaat over hypervasculaire metastasen'),
 '10.1016/j.wneu.2022.05.107': ('afgewezen', 'buiten kaart: intraossaal hemangioom van de schedel, case reports'),
 '10.1016/j.spinee.2022.03.001': ('gezien_archief', 'staat al op de kaart (Groot et al., Spine J 2022); armen in de samenvatting omgedraaid, gecorrigeerd (abstract: zonder embolisatie 0,6 l, met embolisatie 0,9 l)'),
 '10.1016/j.wneu.2021.06.062': ('gezien_archief', 'staat al op de kaart (Gao et al.); tijdschrift stond als Eur J Surg Oncol, gecorrigeerd naar World Neurosurgery; getallen nu gebruikt voor pos.v'),
 '10.1016/j.ijrobp.2021.07.1690': ('afgewezen', 'buiten kaart: fase 2 separatiechirurgie en SBRT; embolisatie onderdeel van het protocol maar niet geevalueerd'),
 '10.1016/j.clinimag.2021.04.001': ('afgewezen', 'buiten kaart: embolisatie van appendiculaire bottumoren buiten de wervelkolom, enkelcentrische serie met review zonder controlegroep'),
 '10.1016/j.wneu.2021.10.105': ('afgewezen', 'buiten kaart: spinaal hemangioblastoom (intramedullair, benigne), narratieve synthese'),
 '10.31083/j.jin2002053': ('afgewezen', 'zwak bewijs: systematische review van 44 casussen metastatisch feochromocytoom, geen embolisatie-uitkomsten'),
 '10.3389/fonc.2020.597476': ('gezien_archief', 'staat al op de kaart (Gong et al., Front Oncol 2021)'),
 '10.1136/neurintsurg-2019-015764': ('afgewezen', 'buiten kaart: transradiale toegang bij neurointerventies, 22 tumorembolisaties zonder aparte uitkomst'),
 '10.1097/brs.0000000000003181': ('afgewezen', 'buiten kaart: symptomatisch wervelhemangioom (benigne), meta-analyses niet significant'),
 '10.21608/mjcu.2020.125475': ('afgewezen', 'zwak bewijs: 33 gemengde bottumoren (deels extremiteit en schedel), enkelcentrisch, zonder vergelijkingsarm'),
 '10.1016/j.jocn.2018.12.014': ('afgewezen', 'geen oncologie: radiochirurgie bij spinale arterioveneuze malformaties'),
 '10.3171/2018.8.peds18393': ('afgewezen', 'buiten kaart: glomus caroticum bij kinderen, 21 casussen'),
 '10.1016/j.neuchi.2017.08.001': ('afgewezen', 'buiten kaart: wervelhemangioom (benigne), serie van 27'),
 '10.1136/neurintsurg-2017-013350': ('gezien_archief', 'meta-analyse 6 studies: SMD 0,58 niet significant (p=0,09), alleen significant zonder Rehak et al.; achterhaald door de grotere meta-analyses van Gao et al. 2021 en Gong et al. 2021 op de kaart'),
 '10.1177/0284185116668215': ('gezien_archief', 'betrouwbaarheidsstudie (46, uit de RCT van Clausen et al.): matige overeenstemming over vasculariteit op DSA-blush (kappa 0,57 tussen en 0,55 binnen beoordelaars); screening noemde RCT; relevant voor de selectie op angiografie, als signalering gemeld'),
 '10.1186/s12913-016-1423-5': ('afgewezen', 'geen oncologie: congresbundel'),
 '10.1097/brs.0000000000001818': ('afgewezen', 'buiten kaart: benigne primaire wervelkolomtumoren (reuzenceltumor, botcyste, osteoid osteoom), systematische review zonder pooling'),
 '10.1016/j.wneu.2015.11.064': ('opgenomen', 'meta-analyse 37 studies (1305): complete devascularisatie 68,3%, complicaties 3,1%; breedste veiligheidsgegevens, kaart noemde geen complicatiecijfer; core en results'),
 '10.1016/j.jvs.2015.08.053': ('afgewezen', 'buiten kaart: onderbreking van de arteria hypogastrica, vooral obstetrie en vaatchirurgie'),
 '10.1016/j.jvir.2014.11.014': ('gezien_archief', 'staat al op de kaart (Clausen et al., JVIR 2015)'),
 '10.1016/j.spinee.2015.10.045': ('afgewezen', 'buiten kaart: reuzenceltumor van de wervelkolom (primair), systematische review zonder pooling'),
 '10.1016/j.spinee.2012.10.031': ('gezien_archief', 'staat al op de kaart (Thiex et al., Spine J 2013); screening noemde RCT, feitelijk retrospectief cohort'),
}

# populatie van bestaande publicaties die in deze ronde zijn nagelezen (abstract in data/archief/screening)
POP_BESTAAND = {
    'pmc.ncbi.nlm.nih.gov/articles/pmc7874195': {'geen': True, 'bewijs': ['retrospective studies and randomized controlled trials (RCTs) comparing the IBL between an embolization group (EG) and non-embolization group (NEG) for spinal metastases'], 'door': DOOR},
    'sciencedirect.com/science/article/abs/pii/s1878875021008937': {'geen': True, 'bewijs': ['compared the outcomes of patients treated surgically for spinal metastatic disease with or without preoperative embolization'], 'door': DOOR},
    'pubmed.ncbi.nlm.nih.gov/25636672': {'geen': True, 'bewijs': ['scheduled for decompression and posterior thoracic/lumbar spinal instrumentation and randomly assigned to either preoperative embolization (n = 23) or a control group (n = 22)'], 'door': DOOR},
    'pubmed.ncbi.nlm.nih.gov/23218826': {'geen': True, 'bewijs': ['One hundred four patients with spinal tumors referred for preoperative embolization.'], 'door': DOOR},
    'pubmed.ncbi.nlm.nih.gov/35263662': {'geen': True, 'bewijs': ['Patients 18 years of age or older undergoing surgery for spinal metastases originating from primary non-thyroid, non-renal cell, and non-hepatocellular tumors'], 'door': DOOR},
    'sciencedirect.com/science/article/abs/pii/s1529943025000178': {'geen': True, 'bewijs': ['Twenty-nine studies were included, yielding 14,199 patients, from which 1,134 underwent surgery with adjunctive embolization.'], 'door': DOOR},
}


def vervang_in(obj, sleutel, oud, nieuw, label):
    tekst = obj[sleutel]
    if isinstance(tekst, str):
        if nieuw in tekst:
            return False
        if oud not in tekst:
            sys.exit(f'ANKER NIET GEVONDEN: {label}: {oud[:60]}')
        obj[sleutel] = tekst.replace(oud, nieuw, 1)
        return True
    lst = tekst
    if any(isinstance(x, str) and nieuw in x for x in lst):
        return False
    for i, x in enumerate(lst):
        if isinstance(x, str) and oud in x:
            lst[i] = x.replace(oud, nieuw, 1)
            return True
    sys.exit(f'ANKER NIET GEVONDEN: {label}: {oud[:60]}')


def main():
    titels = {}
    for j in range(2003, 2027):
        try:
            items = json.load(open(f'data/archief/screening/{j}.json'))['items']
        except FileNotFoundError:
            continue
        for it in items:
            if it.get('doi') in BESLUITEN:
                titels.setdefault(it['doi'], it['titel'])
    for it in json.load(open('data/archief/gemist.json'))['items']:
        if it.get('doi') in BESLUITEN:
            titels.setdefault(it['doi'], it['titel'])

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # publicaties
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

    # tekstvervangingen
    for pad, taal, oud, nieuw in VERVANG:
        if pad == 'pos.v':
            gedaan = vervang_in(d['pos'][KAART][taal], 'v', oud, nieuw, f'pos.v/{taal}')
        else:
            gedaan = vervang_in(c[taal], pad, oud, nieuw, f'{pad}/{taal}')
        if gedaan:
            wijz.append(f'{pad}/{taal}')

    # correcties in literatuurrijen
    for frag, taal, idx, oud, nieuw in RIJ_CORRECTIES:
        rijen = [r for k in ('core', 'latest') for r in c[taal][k] if norm(r[2]) == frag]
        if not rijen:
            sys.exit(f'RIJ NIET GEVONDEN: {frag}')
        r = rijen[0]
        if nieuw in r[idx]:
            continue
        if oud not in r[idx]:
            sys.exit(f'ANKER NIET GEVONDEN in rij {frag}/{taal}: {oud[:60]}')
        r[idx] = r[idx].replace(oud, nieuw, 1)
        wijz.append(f'rij {frag} {taal}')

    # nieuwe resultaatregels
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

    # geen em- of en-dash in wat dit script toevoegt
    alles = json.dumps([PUBS, VERVANG, NIEUWE_REGELS, RIJ_CORRECTIES, BESLUITEN], ensure_ascii=False)
    if '\u2013' in alles or '\u2014' in alles:
        sys.exit('EM- OF EN-DASH IN NIEUWE TEKST')

    if wijz:
        d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw_gezien = 0
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        if not titels.get(doi):
            sys.exit(f'GEEN TITEL GEVONDEN: {doi}')
        g.append({'doi': doi, 'titel': titels[doi], 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        nieuw_gezien += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for k, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(k, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw_gezien)
    from collections import Counter
    print(Counter(b for b, _ in BESLUITEN.values()))


if __name__ == '__main__':
    main()
