#!/usr/bin/env python3
"""Inhaalslag paginamodel 19-12-2026, werker 6: bc-cryo (alle stappen en stap 5, lay 2).
Herdraaibaar: zet de velden van deze pagina op een vaste inhoud.
Getallen uit data/bronnen/abstracts.json (ICE3 5 en 3 jaar, FROST, Tan, FIRST, Z1072, Roca Navarro,
Nori Cucchiari, Chang, Ward 2024, Jean, Kawamoto, Matsumoto, Wu), uit de bestaande samenvatting op de pagina
(Pusceddu 2017, geen abstract in de repo) en uit de nagelezen ASBrS-resource guide (februari 2026, PDF) en het
Cigna-vergoedingsbeleid 0540 (maart 2026) dat NCCN versie 5.2025 aanhaalt.
Correcties: het oude getal 96,3% voor ICE3 staat niet in de bron (5-jaars IBTR 4,3%, borstkankeroverleving 96,7%);
exacte titels van ICE3 (5 en 3 jaar) en Tan et al. hersteld."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda p: os.path.join(ROOT, p)
ID = 'bc-cryo'
DATUM = '2026-12-19'


def schrijf_zoals(p, d, origineel):
    eind = '\n' if origineel.endswith('\n') else ''
    ea = '\\u00' in origineel and 'é' not in origineel
    with open(P(p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=ea, indent=1) + eind)


GL_NCCN = 'https://www.nccn.org/guidelines/category_1'
GL_ASBRS_OUD = 'https://www.breastsurgeons.org/resources/statements'
GL_ASBRS = 'https://www.breastsurgeons.org/docs/statements/asbrs-treatment-of-benign-and-malignant-tumors-of-the-breast-2026-02-24.pdf'
ASBRS_TITEL = 'Use of Transcutaneous and Percutaneous Ablation for the Treatment of Benign and Malignant Tumors of the Breast'

U_ICE3 = 'https://link.springer.com/article/10.1245/s10434-024-16181-0'
U_ICE3_3 = 'https://link.springer.com/article/10.1245/s10434-021-10501-4'
U_FROST = 'https://link.springer.com/article/10.1245/s10434-025-18991-2'
U_TAN = 'https://doi.org/10.1007/s12282-024-01643-w'
U_PUSC = 'https://doi.org/10.1155/2017/3839012'
K_MATS = 'doi.org/10.21037/gs-24-394'
K_WU = 'doi.org/10.1007/s00270-025-04269-3'

TITELS = {
    U_ICE3: 'Cryoablation Without Excision for Early-Stage Breast Cancer: ICE3 Trial 5-Year Follow-Up on Ipsilateral Breast Tumor Recurrence',
    U_ICE3_3: 'Cryoablation Without Excision for Low-Risk Early-Stage Breast Cancer: 3-Year Interim Analysis of Ipsilateral Breast Tumor Recurrence in the ICE3 Trial',
    U_TAN: 'Local recurrence and residual tumor rates following cryoablation for small early-stage breast cancers: systemic review and meta-analysis',
}
BEWIJS = {
    U_ICE3: {'d': 'prosp', 'n': 194, 'mc': 1, 'cmp': 0, 't': 'B'},
    U_ICE3_3: {'d': 'prosp', 'n': 194, 'mc': 1, 'cmp': 0, 't': 'B'},
    U_FROST: {'d': 'prosp', 'n': 83, 'mc': 1, 'cmp': 0, 't': 'B'},
}
SORTEER = {U_ICE3: 202409}
AUTEUR = {U_PUSC: 'Pusceddu et al.', U_FROST: 'Holmes et al.'}

T = {
 'nl': {
  'naam_kort': 'Cryoablatie',
  'grade': 'Bewijs: prospectieve eenarmige trials (ICE3, 194 patiënten; FROST, 83), treat-and-resect-studies en een meta-analyse van niet-vergelijkende studies; tegenover chirurgie alleen een gematcht cohort en een kostenmodel, geen gerandomiseerde studie (COOL-IT loopt).',
  'bl': 'Percutane cryoablatie is een borstsparende behandeling zonder operatie voor klein (≤1,5 cm), laag-risico mammacarcinoom bij oudere vrouwen, voorlopig in studieverband of in een register.\n\nIn de prospectieve, niet-gerandomiseerde ICE3-trial (194 vrouwen van 60 jaar en ouder) was het ipsilateraal borsttumorrecidief na 5 jaar 4,3% (Fine et al., Ann Surg Oncol 2024). FROST vond 3,64% bij een mediane follow-up van 6,1 jaar (Holmes et al., Ann Surg Oncol 2025). De indicatie is smal: unifocaal, hormoonreceptorpositief, HER2-negatief en graad 1 tot 2. Een gerandomiseerde vergelijking met chirurgie ontbreekt; COOL-IT loopt.',
  'crit': [
   'Unifocaal invasief ductaal carcinoom <b>≤1,5 cm</b>, graad 1 tot 2, hormoonreceptorpositief en HER2-negatief, goed zichtbaar op echografie en klinisch kliernegatief (ASBrS 2026; ICE3, Fine et al., Ann Surg Oncol 2024).',
   'Vooral vrouwen van <b>70 jaar en ouder</b> (ASBrS 2026), of patiënten die niet geopereerd kunnen of willen worden (Jean et al., JVIR 2025).',
   'Met endocriene therapie; onder 70 jaar meestal ook radiotherapie (FROST; Holmes et al., Ann Surg Oncol 2025). Besproken in een mamma-MDO.'
  ],
  'lim': [
   'Lobulair carcinoom, uitgebreide intraductale component, multifocale ziekte, lymfangioinvasie of na neoadjuvante therapie (ASBrS 2026); een DCIS-component gaf vaker restziekte (4 van 22; Roca Navarro et al., Breast Cancer Res Treat 2024).',
   'Buiten de trialcriteria (grotere of ongunstige tumoren): cumulatief recidief 18,2% na 3 jaar (Ward et al., AJR 2024).',
   'Geen resectiepreparaat voor marge- en okselstadiëring; echografie en mammografie sluiten restziekte slecht uit, MRI beter (Sanvido et al., Breast Cancer Res 2026).'
  ],
  'results': [
   '<b>Recidief zonder excisie</b>: ipsilateraal borsttumorrecidief na 5 jaar <b>4,3%</b> in ICE3 (194 vrouwen van 60 jaar en ouder, ≤1,5 cm; Fine et al., Ann Surg Oncol 2024) en <b>3,64%</b> in FROST (83 patiënten, mediane follow-up 6,1 jaar; Holmes et al., Ann Surg Oncol 2025); gepoold 1,1% in een meta-analyse van 7 niet-vergelijkende studies (Tan et al., Breast Cancer 2025).',
   '<b>Volledige ablatie bij behandelen en reseceren</b>: geen resterend invasief carcinoom bij <b>97,9%</b> in FIRST (48 patiënten tot 2,5 cm; Sanvido et al., Breast Cancer Res 2026); volledige ablatie van invasief carcinoom en DCIS bij <b>75,9%</b> in ACOSOG Z1072 (66 van 87 tumoren tot 2 cm; Simmons et al., Ann Surg Oncol 2016).',
   '<b>DCIS en tumorgrootte bepalen de restziekte</b>: resterend invasief carcinoom bij <b>1 van 38</b> zuiver invasief ductale tumoren tegen <b>4 van 22</b> met een DCIS-component (Roca Navarro et al., Breast Cancer Res Treat 2024); volledige ablatie 100% tot 15 mm tegen 84,6% daarboven (Nori Cucchiari et al., Clin Breast Cancer 2025).',
   '<b>Buiten de trialcriteria</b>: cumulatief ipsilateraal recidief <b>18,2%</b> na 3 jaar bij 112 patiënten die niet voor trials in aanmerking kwamen (Ward et al., AJR 2024); lokaal recidief 10% (6 van 60) bij tumoren tot 9 cm (Jean et al., JVIR 2025).',
   '<b>Kwetsbare en gemetastaseerde patiënten</b>: volledige ablatie bij <b>100%</b> van 20 patiënten met een mediane leeftijd van 87 jaar (Chang et al., Eur J Surg Oncol 2026); bij gemetastaseerde ziekte lokaal recidief bij 20% (7 van 35) na gemiddeld 46 maanden (Pusceddu et al., Biomed Res Int 2017).',
   '<b>Veiligheid en beeldvorming</b>: geen ernstige apparaatgerelateerde bijwerkingen in ICE3 en geen ernstige bijwerkingen in FROST; lichte complicaties bij <b>6,3%</b> (Ward et al., AJR 2024). MRI sluit restziekte het best uit (negatief voorspellende waarde 93,0%, echografie 9,3%; Sanvido et al., Breast Cancer Res 2026).'
  ],
  'sterk_punten': [
   '<b>Onder plaatselijke verdoving, vaak dezelfde dag naar huis</b>: bij 20 kwetsbare patiënten (mediane leeftijd 87 jaar) werd 95% onder lokale verdoving of bewaakte sedatie behandeld en ging 45% dezelfde dag naar huis (Chang et al., Eur J Surg Oncol 2026).',
   '<b>Tevredener en goedkoper dan borstsparende chirurgie</b>: BREAST-Q-tevredenheid 71,0 tegen 56,3 in een gematcht Japans cohort (Matsumoto et al., Gland Surg 2025); in een Amerikaans kostenmodel lagere kosten bij 0,01 tot 0,09 QALY meer (Wu et al., Cardiovasc Intervent Radiol 2025).',
   '<b class="kant">Kanttekening</b>: in het Japanse cohort kreeg 26,8% na chirurgie chemotherapie en niemand na cryoablatie, wat op gunstiger geselecteerde patiënten wijst (Matsumoto et al., Gland Surg 2025); zonder resectiepreparaat ontbreekt de pathologische marge-beoordeling.'
  ],
  'sterk_kort': [
   ['Plaatselijke verdoving', '95% onder lokale verdoving of sedatie, 45% dezelfde dag naar huis'],
   ['Tevredener', 'BREAST-Q 71,0 tegen 56,3 na borstsparende chirurgie'],
   ['Lagere kosten', 'goedkoper dan borstsparende chirurgie bij 0,01 tot 0,09 QALY meer (Amerikaans model)']
  ],
  'res_groepen': [
   {'id': 'zonder', 'titel': 'Cryoablatie zonder excisie, laag-risico', 'regels': [
     {'m': 'Ipsilateraal borsttumorrecidief na 5 jaar', 'g': '4,3%', 'b': '194 vrouwen van 60 jaar en ouder, ≤1,5 cm; borstkankeroverleving 96,7% (ICE3; Fine et al., Ann Surg Oncol 2024)'},
     {'m': 'Ipsilateraal borsttumorrecidief na 5 jaar', 'g': '3,64%', 'b': '83 patiënten, mediane follow-up 6,1 jaar; 2,08% vanaf 70 jaar, 5,80% bij 50 tot 69 jaar (FROST; Holmes et al., Ann Surg Oncol 2025)'},
     {'m': 'Gepoold lokaal recidief', 'g': '1,1%', 'b': '7 studies, 530 patiënten, tumoren tot 20 mm, zonder controlegroep (Tan et al., Breast Cancer 2025)'}
    ],
    'vgl_sam': {'ablatie|chirurgie': {
     'k': 'Recidief en overleving zijn nooit rechtstreeks met borstsparende chirurgie vergeleken; een gematcht cohort en een kostenmodel wijzen op <span class="irplus">hogere tevredenheid en lagere kosten</span>.',
     'f': 'BREAST-Q-tevredenheid 71,0 tegen 56,3 na gemiddeld 4 jaar, 76 patiënten, propensity-gematcht (Matsumoto et al., Gland Surg 2025).',
     'b': 'In een Amerikaans model (horizon 5 jaar) lagere kosten bij 0,01 tot 0,09 QALY meer; chirurgie werd gunstiger als de 5-jaars kankeroverleving na cryoablatie onder 90,0% zou liggen (Wu et al., Cardiovasc Intervent Radiol 2025).',
     'n': 'Na chirurgie kreeg 26,8% chemotherapie, na cryoablatie niemand: de groepen verschillen. Het model leunt op de eenarmige ICE3-uitkomsten. De gerandomiseerde COOL-IT-trial loopt.'
    }}},
   {'id': 'resectie', 'titel': 'Volledige ablatie bij behandelen en reseceren', 'vgl_sam': {}, 'regels': [
     {'m': 'Geen resterend invasief carcinoom', 'g': '97,9%', 'b': '48 patiënten tot 2,5 cm; inclusief DCIS 89,6%, tot 2,0 cm 96,9% (FIRST; Sanvido et al., Breast Cancer Res 2026)'},
     {'m': 'Volledige ablatie van invasief carcinoom en DCIS', 'g': '75,9%', 'b': '66 van 87 tumoren tot 2 cm, multicentrische fase 2; 92% als ziekte buiten de ablatiezone niet meetelt (ACOSOG Z1072; Simmons et al., Ann Surg Oncol 2016)'},
     {'m': 'Resterend invasief carcinoom', 'g': '1 van 38', 'b': 'Zuiver invasief ductaal tot 2 cm, tegen 4 van 22 met een DCIS-component (Roca Navarro et al., Breast Cancer Res Treat 2024)'},
     {'m': 'Gepoold resttumorpercentage', 'g': '8,2%', 'b': '5 studies, 220 patiënten, na uitsluiten van één uitbijter; 12,0% met alle studies (Tan et al., Breast Cancer 2025)'}
    ]},
   {'id': 'buiten', 'titel': 'Buiten de trialcriteria of niet operabel', 'vgl_sam': {}, 'regels': [
     {'m': 'Ipsilateraal borsttumorrecidief, cumulatief na 3 jaar', 'g': '18,2%', 'b': '112 patiënten die niet voor trials in aanmerking kwamen, multicentrisch en retrospectief; 12 van 110 (Ward et al., AJR 2024)'},
     {'m': 'Lokaal recidief', 'g': '10%', 'b': '6 van 60, tumoren tot 9 cm, gemiddelde follow-up 21 maanden, retrospectief (Jean et al., JVIR 2025)'},
     {'m': 'Volledige ablatie na een jaar', 'g': '100%', 'b': '20 kwetsbare patiënten, mediane leeftijd 87 jaar, tumoren tot 3 cm (Chang et al., Eur J Surg Oncol 2026)'},
     {'m': 'Lokaal recidief bij gemetastaseerde ziekte', 'g': '20%', 'b': '7 van 35 na gemiddeld 46 maanden, behandeld met nieuwe cryoablatie (Pusceddu et al., Biomed Res Int 2017)'}
    ]},
   {'id': 'alg', 'titel': 'Veiligheid en techniek', 'vgl_sam': {}, 'regels': [
     {'m': 'Ernstige apparaatgerelateerde bijwerkingen', 'g': 'geen', 'b': '194 patiënten (ICE3; Fine et al., Ann Surg Oncol 2024); geen ernstige bijwerkingen in FROST (Holmes et al., Ann Surg Oncol 2025)'},
     {'m': 'Lichte complicaties', 'g': '6,3%', 'b': '7 van 112, geen matige of ernstige (Ward et al., AJR 2024); één lichte huidverbranding (2,1%) in FIRST (Sanvido et al., Breast Cancer Res 2026)'},
     {'m': 'Volledige ablatie tot 15 mm tegen groter', 'g': '100% tegen 84,6%', 'b': '39 tumoren, prospectief (Nori Cucchiari et al., Clin Breast Cancer 2025)'},
     {'m': 'Negatief voorspellende waarde van MRI voor restziekte', 'g': '93,0%', 'b': 'Echografie 9,3%, mammografie 34,9% (Sanvido et al., Breast Cancer Res 2026); in Z1072 MRI 81,2% (Simmons et al., Ann Surg Oncol 2016)'}
    ]}
  ],
  'res_noot': 'Het bewijs komt uit eenarmige prospectieve studies bij geselecteerde, vooral oudere vrouwen met endocriene therapie; recidief en overleving zijn nooit rechtstreeks met chirurgie vergeleken. De gerandomiseerde COOL-IT-trial (cryoablatie tegen lumpectomie) heeft als primaire einddatum april 2033.',
  'vgl_res': {
   K_MATS: '<span class="irplus">Hogere tevredenheid na cryoablatie</span> (BREAST-Q 71,0 tegen 56,3); na borstsparende therapie kreeg 26,8% chemotherapie, na cryoablatie niemand (p=0,003).',
   K_WU: 'Modelstudie met ICE3-uitkomsten: <span class="irplus">lagere kosten</span> bij 0,01 tot 0,09 QALY meer; chirurgie gunstiger bij een 5-jaars kankeroverleving na cryoablatie onder 90,0%.'
  },
  'gl_kort': {
   GL_ASBRS: 'Cryoablatie komt in aanmerking bij vrouwen van 70 jaar en ouder met een unifocaal, op echografie goed zichtbaar invasief ductaal carcinoom ≤1,5 cm, graad 1 tot 2, hormoonreceptorpositief, HER2-negatief, Ki67 onder 15% of genomisch laag risico, en klinisch kliernegatief. Niet bij lobulair carcinoom, uitgebreide intraductale component, multifocale ziekte, lymfangioinvasie, stollingsstoornis of na neoadjuvante therapie. Deelname aan registers en trials wordt geadviseerd; de FDA liet cryoablatie in oktober 2025 voor deze groep toe.',
   GL_NCCN: 'Volgens een Amerikaans vergoedingsbeleid (Cigna, maart 2026) noemt versie 5.2025 cryoablatie, laserablatie, microwave-ablatie en RFA niet als behandeling van mammacarcinoom; Cigna beschouwt deze ablaties als niet medisch noodzakelijk.'
  },
  'guide_sam': {
   GL_ASBRS: '<b>Bron:</b> resource guide van de American Society of Breast Surgeons over ablatie van goed- en kwaadaardige borsttumoren, bijgewerkt op 24 februari 2026 (oorspronkelijk maart 2022). <b>Standpunt:</b> cryoablatie bij vrouwen van 70 jaar en ouder met een unifocaal, echografisch zichtbaar, laag-risico invasief ductaal carcinoom ≤1,5 cm (graad 1 tot 2, hormoonreceptorpositief, HER2-negatief) en een kliernegatieve oksel; niet bij lobulair carcinoom, uitgebreide intraductale component, multifocale ziekte of lymfangioinvasie. Deelname aan registers en trials wordt geadviseerd; de leercurve is aanzienlijk. <b>Betekenis:</b> de meest concrete indicatiestelling, in lijn met de FDA-toelating van oktober 2025.',
   GL_NCCN: '<b>Bron:</b> de Amerikaanse NCCN-richtlijn voor borstkanker (versie 5.2025), alleen na registratie in te zien; nagelezen via het vergoedingsbeleid van Cigna (maart 2026) dat haar aanhaalt. <b>Standpunt:</b> cryoablatie en andere percutane ablatie (laser, microwave, RFA) worden niet genoemd als behandeling van mammacarcinoom. <b>Betekenis:</b> cryoablatie hoort in de Amerikaanse standaardrichtlijn nog niet bij de behandelopties.'
  },
  'pos_g': 'Nog geen standaard. NCCN (versie 5.2025) noemt cryoablatie niet; de ASBrS (2026) beperkt haar tot vrouwen van 70 jaar en ouder met een laag-risico tumor ≤1,5 cm en adviseert registers en trials.',
  'pos_v': 'ICE3 (194 patiënten, eenarmig): ipsilateraal borsttumorrecidief na 5 jaar 4,3% (Fine et al., Ann Surg Oncol 2024). Er is geen gerandomiseerde vergelijking met borstsparende chirurgie; COOL-IT loopt.',
  'sam': {
   U_ICE3: '<b>Opzet:</b> prospectieve, multicentrische, niet-gerandomiseerde trial (ICE3) naar cryoablatie zonder excisie bij vrouwen van 60 jaar en ouder met een unifocaal, echografisch zichtbaar invasief ductaal carcinoom ≤1,5 cm, graad 1 tot 2, hormoonreceptorpositief en HER2-negatief; 194 patiënten (gemiddelde leeftijd 74,9 jaar, gemiddelde tumor 7,4 bij 8,1 mm). <b>Resultaten:</b> na een gemiddelde follow-up van 54,16 maanden was het ipsilateraal borsttumorrecidief na 5 jaar 4,3% en de borstkankeroverleving 96,7%; bij de 124 patiënten met alleen endocriene therapie was het recidief 3,7%. Geen ernstige apparaatgerelateerde bijwerkingen; lichte (88,2%) en matige (9,6%) bijwerkingen verdwenen zonder restverschijnselen; minder distress na 6 maanden (p<0,001). <b>Kanttekening:</b> eenarmig, zonder vergelijking met chirurgie; de grootste prospectieve studie van cryoablatie zonder excisie.',
   U_ICE3_3: '<b>Opzet:</b> interim-analyse na 3 jaar van de prospectieve, eenarmige ICE3-trial (194 vrouwen van 60 jaar en ouder, invasief ductaal carcinoom ≤1,5 cm, hormoonreceptorpositief, HER2-negatief). <b>Resultaten:</b> na een gemiddelde follow-up van 34,83 maanden ipsilateraal borsttumorrecidief bij 2,06% (4 van 194); apparaatgerelateerde bijwerkingen licht bij 18,4% en matig bij 2,4%, geen ernstige; meer dan 95% van de patiënten en 98% van de artsen tevreden over het cosmetisch resultaat. <b>Betekenis:</b> inmiddels aangevuld met de 5-jaarsresultaten.',
   U_TAN: '<b>Opzet:</b> systematische review en meta-analyse van 12 studies naar cryoablatie van mammacarcinomen tot 20 mm: 7 studies (530 patiënten) met cryoablatie alleen en 5 studies (220 patiënten) met cryoablatie gevolgd door chirurgie. <b>Resultaten:</b> gepoold lokaal recidief na cryoablatie alleen 1,1% (95%-BI 0,42 tot 3,03; I² 0%); gepoold resttumorpercentage na cryoablatie en chirurgie 12,0% (I² 76,1%), en 8,2% na uitsluiten van één uitbijter. <b>Kanttekening:</b> geen vergelijkende studies; de auteurs vinden de percentages vergelijkbaar met recidief na borstsparende therapie en heroperatie na borstsparende chirurgie, maar manen tot voorzichtigheid.',
  },
  'frost_opzet': '<b>Opzet:</b> prospectieve multicentrische fase 2-trial (FROST) bij vrouwen van 50 jaar en ouder met stadium I, hormoonreceptorpositief, HER2-negatief, kliernegatief invasief ductaal carcinoom; vanaf 70 jaar alleen endocriene therapie, bij 50 tot 69 jaar endocriene therapie plus radiotherapie; 83 cryoablaties (mediane tumor 9 mm), mediane follow-up 6,1 jaar.',
 },
 'en': {
  'naam_kort': 'Cryoablation',
  'grade': 'Evidence: prospective single-arm trials (ICE3, 194 patients; FROST, 83), treat-and-resect studies and a meta-analysis of non-comparative studies; against surgery only a matched cohort and a cost model, no randomised trial (COOL-IT is ongoing).',
  'bl': 'Percutaneous cryoablation is a breast-conserving treatment without surgery for small (≤1.5 cm), low-risk breast cancer in older women, for now within a trial or a registry.\n\nIn the prospective, non-randomised ICE3 trial (194 women aged 60 or older) the 5-year ipsilateral breast tumour recurrence was 4.3% (Fine et al., Ann Surg Oncol 2024). FROST found 3.64% at a median follow-up of 6.1 years (Holmes et al., Ann Surg Oncol 2025). The indication is narrow: unifocal, hormone receptor-positive, HER2-negative and grade 1 to 2. A randomised comparison with surgery is lacking; COOL-IT is ongoing.',
  'crit': [
   'Unifocal invasive ductal carcinoma <b>≤1.5 cm</b>, grade 1 to 2, hormone receptor-positive and HER2-negative, well visible on ultrasound and clinically node-negative (ASBrS 2026; ICE3, Fine et al., Ann Surg Oncol 2024).',
   'Mainly women aged <b>70 or older</b> (ASBrS 2026), or patients who cannot or will not undergo surgery (Jean et al., JVIR 2025).',
   'With endocrine therapy; under 70 usually also radiotherapy (FROST; Holmes et al., Ann Surg Oncol 2025). Discussed in a breast MDT.'
  ],
  'lim': [
   'Lobular carcinoma, extensive intraductal component, multifocal disease, lymphovascular invasion or after neoadjuvant therapy (ASBrS 2026); a DCIS component more often left residual disease (4 of 22; Roca Navarro et al., Breast Cancer Res Treat 2024).',
   'Outside trial criteria (larger or unfavourable tumours): cumulative recurrence 18.2% at 3 years (Ward et al., AJR 2024).',
   'No surgical specimen for margin and axillary staging; ultrasound and mammography exclude residual disease poorly, MRI better (Sanvido et al., Breast Cancer Res 2026).'
  ],
  'results': [
   '<b>Recurrence without excision</b>: 5-year ipsilateral breast tumour recurrence <b>4.3%</b> in ICE3 (194 women aged 60 or older, ≤1.5 cm; Fine et al., Ann Surg Oncol 2024) and <b>3.64%</b> in FROST (83 patients, median follow-up 6.1 years; Holmes et al., Ann Surg Oncol 2025); pooled 1.1% in a meta-analysis of 7 non-comparative studies (Tan et al., Breast Cancer 2025).',
   '<b>Complete ablation in treat-and-resect studies</b>: no residual invasive carcinoma in <b>97.9%</b> in FIRST (48 patients up to 2.5 cm; Sanvido et al., Breast Cancer Res 2026); complete ablation of invasive carcinoma and DCIS in <b>75.9%</b> in ACOSOG Z1072 (66 of 87 tumours up to 2 cm; Simmons et al., Ann Surg Oncol 2016).',
   '<b>DCIS and tumour size determine residual disease</b>: residual invasive carcinoma in <b>1 of 38</b> pure invasive ductal tumours versus <b>4 of 22</b> with a DCIS component (Roca Navarro et al., Breast Cancer Res Treat 2024); complete ablation 100% up to 15 mm versus 84.6% above (Nori Cucchiari et al., Clin Breast Cancer 2025).',
   '<b>Outside trial criteria</b>: cumulative ipsilateral recurrence <b>18.2%</b> at 3 years in 112 patients ineligible for trials (Ward et al., AJR 2024); local recurrence 10% (6 of 60) with tumours up to 9 cm (Jean et al., JVIR 2025).',
   '<b>Frail and metastatic patients</b>: complete ablation in <b>100%</b> of 20 patients with a median age of 87 years (Chang et al., Eur J Surg Oncol 2026); in metastatic disease local recurrence in 20% (7 of 35) after a mean of 46 months (Pusceddu et al., Biomed Res Int 2017).',
   '<b>Safety and imaging</b>: no serious device-related adverse events in ICE3 and no serious adverse events in FROST; minor complications in <b>6.3%</b> (Ward et al., AJR 2024). MRI best excludes residual disease (negative predictive value 93.0%, ultrasound 9.3%; Sanvido et al., Breast Cancer Res 2026).'
  ],
  'sterk_punten': [
   '<b>Under local anaesthesia, often home the same day</b>: in 20 frail patients (median age 87 years), 95% were treated under local anaesthesia or monitored sedation and 45% went home the same day (Chang et al., Eur J Surg Oncol 2026).',
   '<b>More satisfied and cheaper than breast-conserving surgery</b>: BREAST-Q satisfaction 71.0 versus 56.3 in a matched Japanese cohort (Matsumoto et al., Gland Surg 2025); in a US cost model lower costs with 0.01 to 0.09 QALY more (Wu et al., Cardiovasc Intervent Radiol 2025).',
   '<b class="kant">Caveat</b>: in the Japanese cohort 26.8% received chemotherapy after surgery and none after cryoablation, pointing to more favourably selected patients (Matsumoto et al., Gland Surg 2025); without a surgical specimen there is no pathological margin assessment.'
  ],
  'sterk_kort': [
   ['Local anaesthesia', '95% under local anaesthesia or sedation, 45% home the same day'],
   ['More satisfied', 'BREAST-Q 71.0 versus 56.3 after breast-conserving surgery'],
   ['Lower cost', 'cheaper than breast-conserving surgery with 0.01 to 0.09 QALY more (US model)']
  ],
  'res_groepen': [
   {'id': 'zonder', 'titel': 'Cryoablation without excision, low-risk', 'regels': [
     {'m': '5-year ipsilateral breast tumour recurrence', 'g': '4.3%', 'b': '194 women aged 60 or older, ≤1.5 cm; breast cancer survival 96.7% (ICE3; Fine et al., Ann Surg Oncol 2024)'},
     {'m': '5-year ipsilateral breast tumour recurrence', 'g': '3.64%', 'b': '83 patients, median follow-up 6.1 years; 2.08% from age 70, 5.80% at 50 to 69 years (FROST; Holmes et al., Ann Surg Oncol 2025)'},
     {'m': 'Pooled local recurrence', 'g': '1.1%', 'b': '7 studies, 530 patients, tumours up to 20 mm, without a control group (Tan et al., Breast Cancer 2025)'}
    ],
    'vgl_sam': {'ablatie|chirurgie': {
     'k': 'Recurrence and survival have never been compared directly with breast-conserving surgery; a matched cohort and a cost model point to <span class="irplus">higher satisfaction and lower costs</span>.',
     'f': 'BREAST-Q satisfaction 71.0 versus 56.3 after a mean of 4 years, 76 patients, propensity matched (Matsumoto et al., Gland Surg 2025).',
     'b': 'In a US model (5-year horizon) lower costs with 0.01 to 0.09 QALY more; surgery became favourable if 5-year cancer survival after cryoablation fell below 90.0% (Wu et al., Cardiovasc Intervent Radiol 2025).',
     'n': 'After surgery 26.8% received chemotherapy, after cryoablation none: the groups differ. The model relies on the single-arm ICE3 outcomes. The randomised COOL-IT trial is ongoing.'
    }}},
   {'id': 'resectie', 'titel': 'Complete ablation in treat-and-resect studies', 'vgl_sam': {}, 'regels': [
     {'m': 'No residual invasive carcinoma', 'g': '97.9%', 'b': '48 patients up to 2.5 cm; including DCIS 89.6%, up to 2.0 cm 96.9% (FIRST; Sanvido et al., Breast Cancer Res 2026)'},
     {'m': 'Complete ablation of invasive carcinoma and DCIS', 'g': '75.9%', 'b': '66 of 87 tumours up to 2 cm, multicentre phase 2; 92% if disease outside the ablation zone is not counted (ACOSOG Z1072; Simmons et al., Ann Surg Oncol 2016)'},
     {'m': 'Residual invasive carcinoma', 'g': '1 of 38', 'b': 'Pure invasive ductal up to 2 cm, versus 4 of 22 with a DCIS component (Roca Navarro et al., Breast Cancer Res Treat 2024)'},
     {'m': 'Pooled residual tumour rate', 'g': '8.2%', 'b': '5 studies, 220 patients, after excluding one outlier; 12.0% with all studies (Tan et al., Breast Cancer 2025)'}
    ]},
   {'id': 'buiten', 'titel': 'Outside trial criteria or unfit for surgery', 'vgl_sam': {}, 'regels': [
     {'m': 'Ipsilateral breast tumour recurrence, cumulative at 3 years', 'g': '18.2%', 'b': '112 patients ineligible for trials, multicentre and retrospective; 12 of 110 (Ward et al., AJR 2024)'},
     {'m': 'Local recurrence', 'g': '10%', 'b': '6 of 60, tumours up to 9 cm, mean follow-up 21 months, retrospective (Jean et al., JVIR 2025)'},
     {'m': 'Complete ablation at one year', 'g': '100%', 'b': '20 frail patients, median age 87 years, tumours up to 3 cm (Chang et al., Eur J Surg Oncol 2026)'},
     {'m': 'Local recurrence in metastatic disease', 'g': '20%', 'b': '7 of 35 after a mean of 46 months, treated with repeat cryoablation (Pusceddu et al., Biomed Res Int 2017)'}
    ]},
   {'id': 'alg', 'titel': 'Safety and technique', 'vgl_sam': {}, 'regels': [
     {'m': 'Serious device-related adverse events', 'g': 'none', 'b': '194 patients (ICE3; Fine et al., Ann Surg Oncol 2024); no serious adverse events in FROST (Holmes et al., Ann Surg Oncol 2025)'},
     {'m': 'Minor complications', 'g': '6.3%', 'b': '7 of 112, no moderate or major (Ward et al., AJR 2024); one minor skin burn (2.1%) in FIRST (Sanvido et al., Breast Cancer Res 2026)'},
     {'m': 'Complete ablation up to 15 mm versus larger', 'g': '100% versus 84.6%', 'b': '39 tumours, prospective (Nori Cucchiari et al., Clin Breast Cancer 2025)'},
     {'m': 'Negative predictive value of MRI for residual disease', 'g': '93.0%', 'b': 'Ultrasound 9.3%, mammography 34.9% (Sanvido et al., Breast Cancer Res 2026); in Z1072 MRI 81.2% (Simmons et al., Ann Surg Oncol 2016)'}
    ]}
  ],
  'res_noot': 'The evidence comes from single-arm prospective studies in selected, mainly older women on endocrine therapy; recurrence and survival have never been compared directly with surgery. The randomised COOL-IT trial (cryoablation versus lumpectomy) has a primary completion date of April 2033.',
  'vgl_res': {
   K_MATS: '<span class="irplus">Higher satisfaction after cryoablation</span> (BREAST-Q 71.0 versus 56.3); after breast conservation therapy 26.8% received chemotherapy, after cryoablation none (p=0.003).',
   K_WU: 'Modelling study using ICE3 outcomes: <span class="irplus">lower costs</span> with 0.01 to 0.09 QALY more; surgery favourable if 5-year cancer survival after cryoablation fell below 90.0%.'
  },
  'gl_kort': {
   GL_ASBRS: 'Cryoablation may be considered in women aged 70 or older with a unifocal, ultrasound-visible invasive ductal carcinoma ≤1.5 cm, grade 1 to 2, hormone receptor-positive, HER2-negative, Ki67 below 15% or genomically low risk, and clinically node-negative. Not in lobular carcinoma, extensive intraductal component, multifocal disease, lymphovascular invasion, coagulopathy or after neoadjuvant therapy. Participation in registries and trials is advised; the FDA cleared cryoablation for this group in October 2025.',
   GL_NCCN: 'According to a US coverage policy (Cigna, March 2026), version 5.2025 does not include cryoablation, laser ablation, microwave ablation or RFA as a treatment for breast cancer; Cigna considers these ablations not medically necessary.'
  },
  'guide_sam': {
   GL_ASBRS: '<b>Source:</b> resource guide of the American Society of Breast Surgeons on ablation of benign and malignant breast tumours, updated 24 February 2026 (originally March 2022). <b>Position:</b> cryoablation in women aged 70 or older with a unifocal, ultrasound-visible, low-risk invasive ductal carcinoma ≤1.5 cm (grade 1 to 2, hormone receptor-positive, HER2-negative) and a node-negative axilla; not in lobular carcinoma, extensive intraductal component, multifocal disease or lymphovascular invasion. Participation in registries and trials is advised; the learning curve is significant. <b>Significance:</b> the most concrete indication, in line with the FDA clearance of October 2025.',
   GL_NCCN: '<b>Source:</b> the US NCCN guideline for breast cancer (version 5.2025), viewable only after registration; checked via the Cigna coverage policy (March 2026) that cites it. <b>Position:</b> cryoablation and other percutaneous ablation (laser, microwave, RFA) are not included as a treatment for breast cancer. <b>Significance:</b> cryoablation is not yet among the treatment options in the US standard guideline.'
  },
  'pos_g': 'Not yet standard. NCCN (version 5.2025) does not include cryoablation; the ASBrS (2026) limits it to women aged 70 or older with a low-risk tumour ≤1.5 cm and advises registries and trials.',
  'pos_v': 'ICE3 (194 patients, single arm): 5-year ipsilateral breast tumour recurrence 4.3% (Fine et al., Ann Surg Oncol 2024). There is no randomised comparison with breast-conserving surgery; COOL-IT is ongoing.',
  'sam': {
   U_ICE3: '<b>Design:</b> prospective, multicentre, non-randomised trial (ICE3) of cryoablation without excision in women aged 60 or older with a unifocal, ultrasound-visible invasive ductal carcinoma ≤1.5 cm, grade 1 to 2, hormone receptor-positive and HER2-negative; 194 patients (mean age 74.9 years, mean tumour 7.4 by 8.1 mm). <b>Results:</b> at a mean follow-up of 54.16 months the 5-year ipsilateral breast tumour recurrence was 4.3% and breast cancer survival 96.7%; in the 124 patients on endocrine therapy only, recurrence was 3.7%. No serious device-related adverse events; minor (88.2%) and moderate (9.6%) adverse events resolved without residual effects; less distress at 6 months (p<0.001). <b>Caveat:</b> single arm, without comparison with surgery; the largest prospective study of cryoablation without excision.',
   U_ICE3_3: '<b>Design:</b> 3-year interim analysis of the prospective, single-arm ICE3 trial (194 women aged 60 or older, invasive ductal carcinoma ≤1.5 cm, hormone receptor-positive, HER2-negative). <b>Results:</b> at a mean follow-up of 34.83 months, ipsilateral breast tumour recurrence in 2.06% (4 of 194); device-related adverse events mild in 18.4% and moderate in 2.4%, none severe; more than 95% of patients and 98% of physicians satisfied with the cosmetic result. <b>Significance:</b> since complemented by the 5-year results.',
   U_TAN: '<b>Design:</b> systematic review and meta-analysis of 12 studies of cryoablation of breast cancers up to 20 mm: 7 studies (530 patients) with cryoablation only and 5 studies (220 patients) with cryoablation followed by surgery. <b>Results:</b> pooled local recurrence after cryoablation only 1.1% (95% CI 0.42 to 3.03; I² 0%); pooled residual tumour rate after cryoablation and surgery 12.0% (I² 76.1%), and 8.2% after excluding one outlier. <b>Caveat:</b> no comparative studies; the authors consider the rates comparable with recurrence after breast-conserving therapy and re-excision after breast-conserving surgery, but urge caution.',
  },
  'frost_opzet': '<b>Design:</b> prospective multicentre phase 2 trial (FROST) in women aged 50 or older with stage I, hormone receptor-positive, HER2-negative, node-negative invasive ductal carcinoma; from age 70 endocrine therapy only, at 50 to 69 years endocrine therapy plus radiotherapy; 83 cryoablations (median tumour 9 mm), median follow-up 6.1 years.',
 }
}


def main():
    craw = open(P('content.json'), encoding='utf-8').read()
    c = json.loads(craw)
    kaart = c['cards'][ID]
    for t in ('nl', 'en'):
        d, x = kaart[t], T[t]
        d['lay'] = 2
        d['naam_kort'] = x['naam_kort']
        d['grade'] = x['grade']
        d['date'] = 'Herzien: 19 dec 2026 · v2.0' if t == 'nl' else 'Reviewed: 19 Dec 2026 · v2.0'
        d['bl'] = x['bl']
        d['crit'] = x['crit']
        d['lim'] = x['lim']
        d['results'] = x['results']
        d['sterk'] = {
            'punten': x['sterk_punten'],
            'bronnen': [
                {'t': 'Chang et al., Eur J Surg Oncol 2026', 'u': 'https://doi.org/10.1016/j.ejso.2026.112213'},
                {'t': 'Matsumoto et al., Gland Surg 2025', 'u': 'https://doi.org/10.21037/gs-24-394'},
                {'t': 'Wu et al., Cardiovasc Intervent Radiol 2025', 'u': 'https://doi.org/10.1007/s00270-025-04269-3'},
            ],
            'kort': x['sterk_kort'],
        }
        d['res_groepen'] = json.loads(json.dumps(x['res_groepen']))
        d['res_noot'] = x['res_noot']
        d['vgl_pop'] = {K_MATS: 'zonder', K_WU: 'zonder'}
        d['vgl_res'] = x['vgl_res']
        d.pop('nl_regel', None)  # geen Nederlandse richtlijn of vergoedingsstandpunt op de pagina
        # richtlijnen: ASBrS naar de nagelezen resource guide (februari 2026)
        for g in d['guides']:
            if g[2] in (GL_ASBRS_OUD, GL_ASBRS):
                g[0] = ASBRS_TITEL
                g[1] = 'ASBrS · 2026'
                g[2] = GL_ASBRS
                g[3] = x['guide_sam'][GL_ASBRS]
                g[4] = 202602
            elif g[2] == GL_NCCN:
                g[1] = 'NCCN · 2025'
                g[3] = x['guide_sam'][GL_NCCN]
                g[4] = 202510
        d['gl_kort'] = x['gl_kort']
        # literatuur: exacte titels, juiste samenvattingen en bewijsgegevens
        for lijst in ('core', 'latest'):
            for r in d[lijst]:
                u = r[2]
                if u in TITELS:
                    r[0] = TITELS[u]
                if u in x['sam']:
                    r[3] = x['sam'][u]
                if u in SORTEER:
                    r[4] = SORTEER[u]
                if u in AUTEUR:
                    while len(r) < 6:
                        r.append(None)
                    r[5] = AUTEUR[u]
                if u in BEWIJS:
                    while len(r) < 7:
                        r.append(None)
                    r[6] = BEWIJS[u]
                if u == U_FROST:
                    kop = '<b>Resultaten:</b>' if t == 'nl' else '<b>Results:</b>'
                    i = r[3].find(kop)
                    if i > 0:
                        r[3] = x['frost_opzet'] + ' ' + r[3][i:]
        pos = c['pos'][ID][t]
        pos['g'] = x['pos_g']
        pos['l'] = ''
        pos['v'] = x['pos_v']
    c['bijgewerkt'] = DATUM
    schrijf_zoals('content.json', c, craw)

    praw = open(P('pipeline/paginamodel.json'), encoding='utf-8').read()
    pm = json.loads(praw)
    for r in pm['paginas']:
        if r['id'] == ID:
            r.update({'status': 'af', 'datum': DATUM, 'opzet2': True, 'voordelen': True, 'notities': NOTITIES})
    schrijf_zoals('pipeline/paginamodel.json', pm, praw)

    nraw = open(P('pipeline/nagelopen.json'), encoding='utf-8').read()
    na = json.loads(nraw)
    na[ID] = DATUM
    schrijf_zoals('pipeline/nagelopen.json', na, nraw)

    braw = open(P('pipeline/belasting.json'), encoding='utf-8').read()
    be = json.loads(braw)
    kb = be['kaarten'].setdefault(ID, {})
    kawa = 'https://doi.org/10.1007/s12282-024-01584-4'
    if not (kb.get('verdoving') or {}).get('waarde'):
        kb['verdoving'] = {'waarde': 'lokaal', 'toelichting': 'echogeleide cryoablatie onder lokale verdoving (Kawamoto et al., Breast Cancer 2024); bij kwetsbare patiënten 95% onder lokale verdoving of bewaakte sedatie (Chang et al., Eur J Surg Oncol 2026)', 'bron': kawa}
    if not (kb.get('opname') or {}).get('waarde'):
        kb['opname'] = {'waarde': 'dagbehandeling', 'toelichting': 'uit te voeren op de polikliniek (Kawamoto et al., Breast Cancer 2024)', 'bron': kawa}
    for veld in ('herstel', 'herhaalbaar'):
        kb.setdefault(veld, {'waarde': None, 'toelichting': '', 'bron': None})
    schrijf_zoals('pipeline/belasting.json', be, braw)


NOTITIES = ('19-12-2026 werker 6: alle stappen en stap 5 (lay 2). Fout hersteld: 96,3% voor ICE3 stond niet in de bron; '
            'het abstract (en de ASBrS-guide) geeft 5-jaars ipsilateraal recidief 4,3% en borstkankeroverleving 96,7%. Exacte titels '
            'van ICE3 (5 jaar en 3 jaar) en Tan et al. (\"systemic review\") hersteld; samenvattingen ICE3, ICE3-interim, Tan (12,0% '
            'en 8,2% na uitbijter) en opzet FROST naar het abstract; bewijsgegevens FROST en ICE3-interim, auteur Pusceddu en Holmes '
            'via Crossref. Richtlijnen: ASBrS-resource guide (24-2-2026, PDF) geopend en nagelezen, guide-link van de '
            'statementspagina naar de PDF gezet; NCCN zelf niet te openen (registratie), gl_kort steunt op het Cigna-beleid 0540 '
            '(maart 2026) dat versie 5.2025 aanhaalt: cryoablatie niet genoemd. Geen Nederlandse richtlijn op de pagina, dus geen '
            'nl_regel; de NABON-richtlijn Borstkanker is niet nagelezen of toegevoegd. Vergelijkingen: ablatie|chirurgie (Matsumoto, '
            'PSM; Wu, Markov-model) met vgl_sam en vgl_res; Wu staat in vergelijkingen.json als gecorrigeerd, maar is een modelstudie. '
            'Voordelencheck: onderbouwd zijn verdoving en dagbehandeling (Chang, Kawamoto; zonder chirurgische vergelijkingsarm), '
            'tevredenheid (Matsumoto) en kosten (Wu, zonder relatieve maat in het abstract). Niet te onderbouwen met studies op de '
            'pagina: complicaties, herstel, tijd tot systemische of radiotherapie en kosten tegenover chirurgie in echte patienten. '
            'Ontbrekende sleutelstudie: Khan et al., Ann Surg Oncol 2022/2023 (doi 10.1245/s10434-022-12570-5), cryoablatie tegen '
            'resectie met kosten (gemiddeld 2221,70 tegen 16.896,50 dollar, p<0,001) en BREAST-Q, 14 tegen 20 patienten; niet in '
            'gezien.json. Signaal: verwijzingen \"Ward et al.\" linken op de site naar Ward 2019 (review) in plaats van Ward 2024, '
            'omdat beide rijen dezelfde auteur hebben.')

if __name__ == '__main__':
    main()
