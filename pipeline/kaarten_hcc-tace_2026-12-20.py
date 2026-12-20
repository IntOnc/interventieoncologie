#!/usr/bin/env python3
# Dagronde per kaart, 2026-12-20, werker 4: pagina hcc-tace.
# Herdraaibaar: elke stap controleert of hij al gedaan is en werkt op de verse inhoud van content.json.
# Getallen: nieuwe publicaties uit de letterlijke abstracts in data/bronnen/nieuw.json; de totale overleving van
# EMERALD-1 (ESMO GI 2026, abstract 183O) uit dailyreporter.esmo.org en oncologynews.com.au (beide gelezen, gelijk);
# de HR 0,98 voor LEAP-012 (ESMO 2026, 1678RO) uit oncodaily.com, bevestigd in de titel op morningglorysciences.com.
import json, re, sys, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATUM = '2026-12-20'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


def laad(p):
    return json.load(open(os.path.join(ROOT, p), encoding='utf-8'))


def schrijf(p, d, compact=False):
    with open(os.path.join(ROOT, p), 'w', encoding='utf-8') as f:
        if compact:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')


c = laad('content.json')
kaart = c['cards'][KAART]
fouten = []

# ---------------------------------------------------------------- 1. nieuwe publicaties (latest)
PUBS = [
    dict(titel='Impact of Procedural Quality on Outcomes of Transarterial Chemoembolization for Hepatocellular Carcinoma: A Multicenter Study',
         tijd='Liver Cancer · 2026', url='https://doi.org/10.1159/000550734', sk=202602, auteur='Jiang et al.',
         score={'d': 'retro', 'n': 3059, 'mc': 1, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> multicentrische retrospectieve cohortstudie (2009 tot 2022) bij 3059 patiënten met HCC (hooguit 4 tumoren, maximaal 7 cm) en TACE als eerste en enige behandeling: precisie-TACE volgens vooraf vastgelegde technische criteria voor angiografie, katheterisatie, embolisaat, eindpunt van de embolisatie en evaluatie (n=2286) tegen TACE die daar niet aan voldeed (n=773). <b>Resultaten:</b> objectieve respons na de eerste TACE 59,4% versus 47,0% (p<0,001), over alle sessies 70,6% versus 59,8% (p<0,001); mediane progressievrije overleving 14,00 versus 10,80 maanden (HR 0,787; 95%-BI 0,719 tot 0,861) en totale overleving 33,63 versus 26,37 maanden (HR 0,792; 95%-BI 0,716 tot 0,876; beide p<0,001); verhoogd bilirubine 17,4% versus 33,8% (p<0,001). Een kwaliteitsscore hing samen met de respons. <b>Betekenis:</b> technisch zorgvuldig uitgevoerde TACE ging samen met betere uitkomsten en minder levertoxiciteit. Niet gerandomiseerd; het abstract noemt geen correctie voor verschillen tussen de groepen, en centrum- en operateurseffecten kunnen meespelen.',
         en='<b>Design:</b> multicentre retrospective cohort study (2009 to 2022) in 3059 patients with HCC (up to 4 tumours, maximum 7 cm) and TACE as first and only treatment: precision TACE meeting predefined technical criteria for angiography, catheterisation, embolic agent, embolisation end point and assessment (n=2286) versus TACE that did not (n=773). <b>Results:</b> objective response after the first TACE 59.4% versus 47.0% (p<0.001), over all sessions 70.6% versus 59.8% (p<0.001); median progression-free survival 14.00 versus 10.80 months (HR 0.787; 95% CI 0.719 to 0.861) and overall survival 33.63 versus 26.37 months (HR 0.792; 95% CI 0.716 to 0.876; both p<0.001); elevated bilirubin 17.4% versus 33.8% (p<0.001). A quality score correlated with response. <b>Significance:</b> technically careful TACE was associated with better outcomes and less liver toxicity. Not randomised; the abstract reports no adjustment for differences between groups, and centre and operator effects may contribute.',
         pop={'gmax': 7.0, 'nmax': 4, 'bewijs': ['HCC patients with ≤4 tumors (maximum diameter ≤7 cm) treated with TACE monotherapy as first-line treatment'], 'door': DOOR},
         vs={'vs': [], 'reden': 'technische kwaliteit binnen TACE, geen vergelijking tussen behandelingen', 'door': 'handmatig ' + DATUM}),
    dict(titel='Radiologic Morphologies Predict Tumor Response and Patient Survival Following Chemoembolization for Single Large (>5 to ≤10 cm) Hepatocellular Carcinoma',
         tijd='Journal of Vascular and Interventional Radiology · 2026', url='https://doi.org/10.1016/j.jvir.2026.108861', sk=202605, auteur='Kim et al.',
         score={'d': 'retro', 'n': 391, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve studie (2007 tot 2023) bij 391 onbehandelde patiënten met behouden leverfunctie en een solitair HCC van meer dan 5 tot 10 cm, zonder macrovasculaire invasie of metastasen buiten de lever, met TACE als eerste behandeling; indeling naar radiologische morfologie volgens de Liver Cancer Study Group of Japan. <b>Resultaten:</b> complete respons 91% bij het ingekapseld nodulaire type, 86% bij extranodulaire groei, 71% bij het confluerend multinodulaire en 36% bij het infiltratieve type (p<0,001); majeure complicaties 7%, 12%, 10% en 14% (p=0,5); mediane progressievrije en totale overleving 42 en 81, 22 en 75, 19 en 43, en 5 en 26 maanden (p<0,001). <b>Betekenis:</b> bij een groot solitair HCC voorspelt de morfologie op beeldvorming de respons en overleving na TACE; het infiltratieve type reageerde slecht. Eén retrospectieve studie zonder vergelijkingsarm.',
         en='<b>Design:</b> retrospective study (2007 to 2023) in 391 treatment-naive patients with preserved liver function and a single HCC of more than 5 to 10 cm, without macrovascular invasion or extrahepatic metastases, with TACE as first-line treatment; classification by radiological morphology according to the Liver Cancer Study Group of Japan. <b>Results:</b> complete response 91% for the encapsulated nodular type, 86% with extranodular growth, 71% for the confluent multinodular and 36% for the infiltrative type (p<0.001); major adverse events 7%, 12%, 10% and 14% (p=0.5); median progression-free and overall survival 42 and 81, 22 and 75, 19 and 43, and 5 and 26 months (p<0.001). <b>Significance:</b> in a large single HCC, morphology on imaging predicts response and survival after TACE; the infiltrative type responded poorly. A single retrospective study without a comparison arm.',
         pop={'gmin': 5.0, 'gmax': 10.0, 'nmax': 1, 'bewijs': ['inoperable, single large (>5 to ≤10 cm) hepatocellular carcinoma (HCC)'], 'door': DOOR},
         vs={'vs': [], 'reden': 'prognostische factor binnen TACE, geen vergelijking tussen behandelingen', 'door': 'handmatig ' + DATUM}),
]

op_kaart = {norm(r[2]) for L in ('nl', 'en') for l in ('core', 'latest') for r in kaart[L][l]}
popc = laad('pipeline/populatie-correcties.json')
vglc = laad('pipeline/vergelijkingen-correcties.json')
for p in PUBS:
    k = norm(p['url'])
    if k not in op_kaart:
        for L in ('nl', 'en'):
            kaart[L]['latest'].append([p['titel'], p['tijd'], p['url'], p[L], p['sk'], p['auteur'], p['score']])
    popc['pubs'][k] = p['pop']
    vglc['pubs'][k] = p['vs']


def rij(L, deel):
    for lijst in ('core', 'latest'):
        for r in kaart[L][lijst]:
            if deel in r[2]:
                return r
    raise KeyError(deel)


def vervang(obj, sleutel, oud, nieuw, label):
    tekst = obj[sleutel]
    if nieuw in tekst:
        return
    if oud not in tekst:
        fouten.append('niet gevonden: ' + label)
        return
    obj[sleutel] = tekst.replace(oud, nieuw)


# ---------------------------------------------------------------- 2. samenvattingen terug naar het abstract (taken getal_herleiden)
# LAUNCH: objectieve respons volgens het abstract (mRECIST), plus HR
r = rij('nl', '10.1200/JCO.22.00392')
r[3] = r[3].replace('De combinatie verbeterde de mediane totale overleving (17,8 vs 11,5 maanden) en de objectieve respons (45,9% vs 20,8%).',
                    'De combinatie verbeterde de mediane totale overleving (17,8 vs 11,5 maanden; HR 0,45; p<0,001) en de objectieve respons volgens mRECIST (54,1% vs 25,0%).')
r = rij('en', '10.1200/JCO.22.00392')
r[3] = r[3].replace('The combination improved median overall survival (17.8 vs 11.5 months) and objective response (45.9% vs 20.8%).',
                    'The combination improved median overall survival (17.8 vs 11.5 months; HR 0.45; p<0.001) and objective response by mRECIST (54.1% vs 25.0%).')

# TACE-technieken (J Cancer Res Clin Oncol 2024): alleen getallen uit het abstract
NL_TECH = '<b>Opzet:</b> retrospectieve single-centerstudie (2008 tot 2021) bij 192 patiënten met HCC en een eerste TACE: conventionele TACE (n=45), DEB-TACE (n=84) en TACE met degradeerbare zetmeelmicrosferen (DSM-TACE, n=63), voor brug of downstaging naar transplantatie of palliatief. <b>Resultaten:</b> DEB-TACE en DSM-TACE gaven een hogere ziektecontrole volgens mRECIST na 4 tot 6 weken dan conventionele TACE, vooral bij brug of downstaging (p<0,05); de mediane progressievrije overleving verschilde niet (10,0, 7,0 en 10,0 maanden; p=0,436). DEB-TACE gaf in de palliatieve groep meer bijwerkingen en een lichte bilirubinestijging. <b>Betekenis:</b> praktijkgegevens voor de techniekkeuze binnen TACE; klein en niet gerandomiseerd.'
EN_TECH = '<b>Design:</b> retrospective single-centre study (2008 to 2021) in 192 patients with HCC and a first TACE: conventional TACE (n=45), DEB-TACE (n=84) and TACE with degradable starch microspheres (DSM-TACE, n=63), for bridging or downstaging to transplantation or palliation. <b>Results:</b> DEB-TACE and DSM-TACE gave higher disease control by mRECIST at 4 to 6 weeks than conventional TACE, especially for bridging or downstaging (p<0.05); median progression-free survival did not differ (10.0, 7.0 and 10.0 months; p=0.436). DEB-TACE caused more adverse events and a slight bilirubin rise in the palliative group. <b>Significance:</b> real-world data for technique choice within TACE; small and not randomised.'
for L, t in (('nl', NL_TECH), ('en', EN_TECH)):
    r = rij(L, '10.1007/s00432-024-05722-5')
    r[3] = t
    while len(r) < 7:
        r.append(None)
    if not r[6]:
        r[6] = {'d': 'retro', 'n': 192, 'mc': 0, 'cmp': 1, 't': 'C'}

# Hoge doxorubicineconcentratie (CVIR Oncology 2025): getallen die niet in het abstract staan eruit
NL_DOX = '<b>Opzet:</b> retrospectieve cohortstudie bij patiënten met HCC en conventionele TACE met doxorubicine 2 mg/ml tegen 25 mg/ml; primair eindpunt totale overleving, met correctie voor BCLC-stadium, Child-Pugh-score en ECOG-status. <b>Resultaten:</b> geen verschil in totale overleving (p=0,757), met een mediane overleving van 788 dagen (25,6 maanden) bij de lage en 710 dagen (23,3 maanden) bij de hoge concentratie. Respons en ziektevrije overleving na 1, 2 en 3 jaar verschilden niet, en postembolisatiesyndroom nam niet toe (p=0,617). In Cox-regressie was vooral het BCLC-stadium bepalend (stadium B HR 5,51, p=0,004; stadium C HR 8,83, p=0,003). <b>Conclusie:</b> een hogere doxorubicineconcentratie leverde geen aantoonbaar voordeel op; de auteurs wijzen op verschillen in uitgangssituatie, met meer gevorderde ziekte in het latere cohort.'
EN_DOX = '<b>Design:</b> retrospective cohort study in patients with HCC and conventional TACE with doxorubicin 2 mg/ml versus 25 mg/ml; primary end point overall survival, adjusted for BCLC stage, Child-Pugh score and ECOG status. <b>Results:</b> no difference in overall survival (p=0.757), with median survival of 788 days (25.6 months) with the low and 710 days (23.3 months) with the high concentration. Response and disease-free survival at 1, 2 and 3 years did not differ, and post-embolisation syndrome did not increase (p=0.617). In Cox regression BCLC stage dominated (stage B HR 5.51, p=0.004; stage C HR 8.83, p=0.003). <b>Conclusion:</b> a higher doxorubicin concentration gave no demonstrable benefit; the authors point to baseline differences, with more advanced disease in the later cohort.'
for L, t in (('nl', NL_DOX), ('en', EN_DOX)):
    r = rij(L, '10.1007/s44343-025-00022-2')
    r[3] = t
    if len(r) > 6 and isinstance(r[6], dict):
        r[6].pop('n', None)

# TACE plus apatinib (BMC Med 2025): getallen die niet in het abstract staan eruit
NL_APA = '<b>Opzet:</b> multicentrische, open-label gerandomiseerde fase 3-trial (2018 tot 2021; ChiCTR1800018621): conventionele TACE plus apatinib (500 mg per dag vanaf dag 4) tegen TACE alleen bij niet-resectabel HCC; 196 patiënten gerandomiseerd, in het abstract 86 tegen 92; primair eindpunt progressievrije overleving. <b>Resultaten:</b> mediane progressievrije overleving 6,1 versus 3,4 maanden (p<0,0001); mediane totale overleving 28,9 versus 24,0 maanden (p=0,0005); tijd tot niet meer met TACE te behandelen progressie 26,8 versus 20,1 maanden (p=0,0003); objectieve respons 58,1% versus 31,5% (p<0,001). Bijwerkingen meest graad 1 tot 2, geen behandelingsgerelateerde sterfte. <b>Conclusie:</b> gunstig voor de combinatie, maar open-label en uit één land; de progressievrije overleving van 3,4 maanden in de controle-arm is kort.'
EN_APA = '<b>Design:</b> multicentre, open-label randomised phase 3 trial (2018 to 2021; ChiCTR1800018621): conventional TACE plus apatinib (500 mg daily from day 4) versus TACE alone in unresectable HCC; 196 patients randomised, 86 versus 92 in the abstract; primary end point progression-free survival. <b>Results:</b> median progression-free survival 6.1 versus 3.4 months (p<0.0001); median overall survival 28.9 versus 24.0 months (p=0.0005); time to untreatable progression 26.8 versus 20.1 months (p=0.0003); objective response 58.1% versus 31.5% (p<0.001). Adverse events mostly grade 1 to 2, no treatment-related deaths. <b>Conclusion:</b> favourable for the combination, but open-label and from one country; the progression-free survival of 3.4 months in the control arm is short.'
for L, t in (('nl', NL_APA), ('en', EN_APA)):
    r = rij(L, '10.1186/s12916-025-04159-y')
    r[3] = t

# Leverabces: eerste auteur (Yunan Wang, data/auteurs.json) zodat de resultaatregel aan de bron koppelt
for L in ('nl', 'en'):
    r = rij(L, '10.21037/qims-24-1166')
    while len(r) < 7:
        r.append(None)
    if not r[5]:
        r[5] = 'Wang et al.'

# ---------------------------------------------------------------- 3. tekstwijzigingen
VR = {'nl': kaart['nl']['vgl_res'], 'en': kaart['en']['vgl_res']}
EM1 = 'doi.org/10.1016/s0140-6736(24)02551-0'
LEAP = 'doi.org/10.1016/s0140-6736(24)02575-3'
# (1) EMERALD-1: totale overleving gerapporteerd (ESMO GI 2026)
VR['nl'][EM1] = 'EMERALD-1: progressievrije overleving 15,0 met durvalumab en bevacizumab tegen 8,2 maanden (HR 0,77; p=0,032); totale overleving 29,9 tegen 33,3 maanden (HR 1,10; p=0,470; ESMO GI 2026).'
VR['en'][EM1] = 'EMERALD-1: progression-free survival 15.0 with durvalumab and bevacizumab versus 8.2 months (HR 0.77; p=0.032); overall survival 29.9 versus 33.3 months (HR 1.10; p=0.470; ESMO GI 2026).'
# (2) LEAP-012: langere follow-up (ESMO 2026)
VR['nl'][LEAP] = 'LEAP-012: progressievrije overleving 14,6 tegen 10,0 maanden (HR 0,66); totale overleving bij langere follow-up gelijk (HR 0,98; ESMO 2026); graad 3 of hoger bijwerkingen 71% tegen 32%.'
VR['en'][LEAP] = 'LEAP-012: progression-free survival 14.6 versus 10.0 months (HR 0.66); overall survival equal at longer follow-up (HR 0.98; ESMO 2026); grade 3 or higher adverse events 71% versus 32%.'
for L, oud, nieuw in (
        ('nl', 'in EMERALD-3 39,5 tegen 34,7 maanden (HR 0,84; p=0,18), in TACTICS',
         'in EMERALD-3 39,5 tegen 34,7 maanden (HR 0,84; p=0,18), in EMERALD-1 29,9 tegen 33,3 maanden (HR 1,10) en in LEAP-012 HR 0,98 (beide congresabstracts 2026), in TACTICS'),
        ('en', 'in EMERALD-3 39.5 versus 34.7 months (HR 0.84; p=0.18), in TACTICS',
         'in EMERALD-3 39.5 versus 34.7 months (HR 0.84; p=0.18), in EMERALD-1 29.9 versus 33.3 months (HR 1.10) and in LEAP-012 HR 0.98 (both congress abstracts 2026), in TACTICS')):
    for g in kaart[L]['res_groepen']:
        vs = (g.get('vgl_sam') or {}).get('tace+systemisch|tace')
        if vs:
            vervang(vs, 'o', oud, nieuw, L + ' vgl_sam o tace+systemisch|tace')

# (3) results: techniek en selectiviteit, met Jiang et al. 2026
RES3 = {
    'nl': '<b>Techniek en selectiviteit</b>: alleen retrospectief onderzocht; TACE volgens vooraf vastgelegde technische criteria gaf vaker objectieve respons na de eerste sessie (<b>59,4% versus 47,0%</b>) en een langere totale overleving (HR 0,792; 3059 patiënten; Jiang et al., Liver Cancer 2026); bij HCC kleiner dan 3 cm vaker lokale tumorprogressie na subsegmentale dan na segmentale TACE (38% versus 7,5%; 89 patiënten; Fronda et al., La Radiologia Medica 2026).',
    'en': '<b>Technique and selectivity</b>: studied only retrospectively; TACE meeting predefined technical criteria gave objective response after the first session more often (<b>59.4% versus 47.0%</b>) and longer overall survival (HR 0.792; 3059 patients; Jiang et al., Liver Cancer 2026); for HCC smaller than 3 cm more local tumour progression after subsegmental than after segmental TACE (38% versus 7.5%; 89 patients; Fronda et al., La Radiologia Medica 2026).'}
# (4) results: leverabces met eerste auteur; DEB en cytostaticum ingekort (cureren)
RES4 = {'nl': '<b>Leverabces</b>: gepoolde incidentie <b>0,54%</b> over 32 overwegend observationele studies, met een abcesgerelateerde sterfte van 7,73% (Wang et al., Quant Imaging Med Surg 2025).',
        'en': '<b>Liver abscess</b>: pooled incidence <b>0.54%</b> across 32 mostly observational studies, with abscess-related mortality of 7.73% (Wang et al., Quant Imaging Med Surg 2025).'}
RES1 = {'nl': '<b>DEB-TACE of conventionele TACE</b>: objectieve respons <b>52% versus 44%</b> (p=0,11; PRECISION V, gerandomiseerd, 212 patiënten; Lammer et al., CVIR 2010); bij selectieve TACE vaker complete respons na conventionele TACE (75,2% versus 27,6%; 200 patiënten; Ikeda et al., Liver Cancer 2022).',
        'en': '<b>DEB-TACE or conventional TACE</b>: objective response <b>52% versus 44%</b> (p=0.11; PRECISION V, randomised, 212 patients; Lammer et al., CVIR 2010); in selective TACE more complete responses after conventional TACE (75.2% versus 27.6%; 200 patients; Ikeda et al., Liver Cancer 2022).'}
RES2 = {'nl': '<b>Cytostaticum</b>: geen verschil in totale overleving tussen cisplatine en epirubicine (<b>HR 0,90</b>; p=0,22; 455 patiënten; Aramaki et al., Eur J Cancer 2021) of miriplatine en epirubicine (HR 1,01; 247 patiënten; Ikeda et al., J Gastroenterol 2017); kleinere RCT\'s wijzen op winst met idarubicine (Liu et al., Radiology 2025) en een watervrije cisplatinesuspensie (Yu et al., Radiology 2025).',
        'en': '<b>Cytotoxic agent</b>: no difference in overall survival between cisplatin and epirubicin (<b>HR 0.90</b>; p=0.22; 455 patients; Aramaki et al., Eur J Cancer 2021) or miriplatin and epirubicin (HR 1.01; 247 patients; Ikeda et al., J Gastroenterol 2017); smaller RCTs point to benefit with idarubicin (Liu et al., Radiology 2025) and an anhydrous cisplatin suspension (Yu et al., Radiology 2025).'}


def zet_result(L, sleutelwoorden, nieuw):
    res = kaart[L]['results']
    if nieuw in res:
        return
    for i, x in enumerate(res):
        if any(x.startswith('<b>' + s) for s in sleutelwoorden):
            res[i] = nieuw
            return
    fouten.append('resultaatregel niet gevonden: ' + L + ' ' + str(sleutelwoorden))


for L in ('nl', 'en'):
    zet_result(L, ['Selectiviteit', 'Selectivity', 'Techniek en selectiviteit', 'Technique and selectivity'], RES3[L])
    zet_result(L, ['Leverabces', 'Liver abscess'], RES4[L])
    zet_result(L, ['DEB-TACE of conventionele', 'DEB-TACE or conventional'], RES1[L])
    zet_result(L, ['Cytostaticum', 'Cytotoxic agent'], RES2[L])
    for g in kaart[L]['res_groepen']:
        for rg in g.get('regels', []):
            if rg.get('m') in ('Leverabces', 'Liver abscess') and 'Wang et al.' not in rg.get('b', ''):
                rg['b'] = rg['b'].replace('(Quant Imaging Med Surg 2025)', '(Wang et al., Quant Imaging Med Surg 2025)')

# (5) cureren: vgl_res boven 30 woorden ingekort, vgl_sam per paar bondiger
VR['nl']['pubmed.ncbi.nlm.nih.gov/31801872'] = 'TACTICS: progressievrije overleving 25,2 met sorafenib tegen 13,5 maanden (p=0,006); totale overleving niet significant langer (HR 0,861; p=0,40; Kudo et al., Liver Cancer 2022).'
VR['en']['pubmed.ncbi.nlm.nih.gov/31801872'] = 'TACTICS: progression-free survival 25.2 with sorafenib versus 13.5 months (p=0.006); overall survival not significantly longer (HR 0.861; p=0.40; Kudo et al., Liver Cancer 2022).'
VR['nl']['doi.org/10.1016/j.hpb.2019.12.013'] = '40 studies (10 RCT\'s; 11.165 patiënten): langere totale overleving met adjuvante TACE (HR 0,71), niet zonder microvasculaire invasie (HR 1,14); kortere ziektevrije overleving (HR 1,20); overwegend niet gerandomiseerd.'
VR['en']['doi.org/10.1016/j.hpb.2019.12.013'] = '40 studies (10 RCTs; 11,165 patients): longer overall survival with adjuvant TACE (HR 0.71), not without microvascular invasion (HR 1.14); shorter disease-free survival (HR 1.20); mostly non-randomised.'
VR['nl']['doi.org/10.3390/cancers11081084'] = 'Buiten up-to-seven: totale overleving 37,9 met lenvatinib tegen 21,3 maanden met cTACE (HR 0,48), progressievrij 16,0 tegen 3,0 maanden; ALBI slechter alleen na cTACE. Niet gerandomiseerd (30 tegen 60).'
VR['en']['doi.org/10.3390/cancers11081084'] = 'Beyond up-to-seven: overall survival 37.9 with lenvatinib versus 21.3 months with cTACE (HR 0.48), progression-free 16.0 versus 3.0 months; ALBI worse only after cTACE. Not randomised (30 versus 60).'

VGL_SAM = {
    'nl': {
        'tace|conservatief': 'Na 2 jaar 63% tegen 27% overleving in één kleine RCT (Llovet et al.).',
        'tace+systemisch|tace': 'Langere progressievrije overleving (HR 0,69), geen aangetoonde winst in totale overleving (HR 0,88), meer bijwerkingen.',
        'tace+systemisch|systemisch': 'TACE bovenop lenvatinib verlengde de overleving (LAUNCH, HR 0,45); bovenop sorafenib niet significant.',
        'tace|tare': 'Gelijke overleving (HR 0,82; vier RCT\'s), minder bijwerkingen na TARE (Mirza et al.).',
        'tace|tae': 'Bland embolisatie gelijkwaardig aan TACE in een RCT (Mosconi et al.) en zes RCT\'s samen (HR 1,10).',
        'tace+chirurgie|chirurgie': 'Adjuvante of preoperatieve TACE: geen langere overleving in de grootste RCT en de meta-analyse.',
        'ablatie+tace|tace': 'RFA na TACE: 88,6 tegen 35,1 maanden overleving (TORCH, HR 0,50).',
        'ablatie+tace|ablatie': 'TACE met RFA beter dan RFA alleen bij HCC kleiner dan 7 cm (HR 0,525; één RCT).',
        'tace|radiotherapie': 'Radiotherapie: betere lokale controle (HR 0,16), gelijke totale overleving (Kuehnle et al.).',
        'tace|hai': 'FOLFOX-HAIC verlengde de overleving bij groot HCC (HR 0,58; Li et al.; Chinese trials).',
        'hai+tace|tace': 'Bij HCC groter dan 10 cm langer met HAIC erbij (26,8 tegen 20,4 maanden); niet gerandomiseerd.',
        'tace+radiotherapie|tace': 'Twee recente RCT\'s: geen langere overleving, meer levertoxiciteit in TACERTE; oudere RCT\'s met hoog risico op bias: RR 0,80.',
        'tace|chirurgie': 'Langere overleving na resectie (HR 0,52; niet gerandomiseerd) en na downstaging na transplantatie (XXL).',
        'tace|systemisch': 'TACE-ongeschikt HCC: langer met atezolizumab en bevacizumab (HR 0,47), korter met sorafenib.',
        'tace+systemisch+chirurgie|chirurgie': 'Neoadjuvante TACE met TKI en immuuntherapie: langer dan directe resectie (HR 0,70); niet gerandomiseerd.'},
    'en': {
        'tace|conservatief': 'At 2 years 63% versus 27% survival in one small RCT (Llovet et al.).',
        'tace+systemisch|tace': 'Longer progression-free survival (HR 0.69), no proven gain in overall survival (HR 0.88), more adverse events.',
        'tace+systemisch|systemisch': 'TACE added to lenvatinib prolonged survival (LAUNCH, HR 0.45); added to sorafenib not significantly.',
        'tace|tare': 'Equal survival (HR 0.82; four RCTs), fewer adverse events after TARE (Mirza et al.).',
        'tace|tae': 'Bland embolisation equivalent to TACE in an RCT (Mosconi et al.) and six RCTs combined (HR 1.10).',
        'tace+chirurgie|chirurgie': 'Adjuvant or preoperative TACE: no longer survival in the largest RCT and the meta-analysis.',
        'ablatie+tace|tace': 'RFA after TACE: 88.6 versus 35.1 months survival (TORCH, HR 0.50).',
        'ablatie+tace|ablatie': 'TACE with RFA better than RFA alone in HCC smaller than 7 cm (HR 0.525; one RCT).',
        'tace|radiotherapie': 'Radiotherapy: better local control (HR 0.16), equal overall survival (Kuehnle et al.).',
        'tace|hai': 'FOLFOX-HAIC prolonged survival in large HCC (HR 0.58; Li et al.; Chinese trials).',
        'hai+tace|tace': 'In HCC larger than 10 cm longer with added HAIC (26.8 versus 20.4 months); not randomised.',
        'tace+radiotherapie|tace': 'Two recent RCTs: no longer survival, more liver toxicity in TACERTE; older RCTs at high risk of bias: RR 0.80.',
        'tace|chirurgie': 'Longer survival after resection (HR 0.52; non-randomised) and after downstaging with transplantation (XXL).',
        'tace|systemisch': 'TACE-unsuitable HCC: longer with atezolizumab and bevacizumab (HR 0.47), shorter with sorafenib.',
        'tace+systemisch+chirurgie|chirurgie': 'Neoadjuvant TACE with TKI and immunotherapy: longer than upfront resection (HR 0.70); not randomised.'}}
for L in ('nl', 'en'):
    vs = kaart[L]['vgl_sam']
    for k, v in VGL_SAM[L].items():
        if k in vs:          # alleen bestaande paren inkorten; een paar dat een andere ronde verwijderde blijft weg
            vs[k] = v
        else:
            fouten.append('vgl_sam-paar ontbreekt: ' + L + ' ' + k)

c['bijgewerkt'] = DATUM

for L in ('nl', 'en'):
    s = json.dumps(kaart[L], ensure_ascii=False)
    if '\u2013' in s or '\u2014' in s:
        fouten.append('em/en-dash in ' + L)
for L in ('core', 'latest', 'guides', 'ongoing'):
    if len(kaart['nl'][L]) != len(kaart['en'][L]):
        fouten.append('lengte ongelijk ' + L)

if fouten:
    print('FOUTEN:', *fouten, sep='\n  ')
    sys.exit(1)

schrijf('content.json', c)
schrijf('pipeline/populatie-correcties.json', popc)
schrijf('pipeline/vergelijkingen-correcties.json', vglc)

# ---------------------------------------------------------------- 4. gezien.json
G = [
    # nieuw.json, hoogste score eerst (45 items)
    ('10.1055/s-0045-1815730', 'afgewezen', 'regionale consensus (India), geen nieuwe aanbeveling naast BCLC en AASLD'),
    ('10.1097/hep.0000000000001834', 'gezien_archief', 'Noord-Amerikaanse Delphi-consensus (BEACON-HCC), geen richtlijn; niet in guides'),
    ('10.1016/j.annonc.2026.06.007', 'afgewezen', 'dubbel: responsanalyse van EMERALD-3 (al op de pagina); congresabstract zonder abstract'),
    ('10.1016/j.annonc.2026.05.226', 'gezien_archief', 'totale overleving EMERALD-1 verwerkt in vgl_res van de Lancet-publicatie; getallen gelezen op dailyreporter.esmo.org en oncologynews.com.au'),
    ('10.1245/s10434-026-20690-5', 'afgewezen', 'narratieve review'),
    ('10.3389/fgstr.2026.1926294', 'afgewezen', 'trialprotocol, geen uitkomsten'),
    ('10.2147/jhc.s638164', 'afgewezen', 'buiten kaart (TARE na TACE-combinatie), single-arm retrospectief'),
    ('10.2147/jhc.s614872', 'afgewezen', 'trialprotocol, buiten kaart'),
    ('10.1097/hep.0000000000001798', 'afgewezen', 'commentaar, geen eigen data'),
    ('10.1159/lic/admag009', 'afgewezen', 'voorspellingsmodel (radiomics), geen behandeluitkomst'),
    ('10.1159/lic/admag032', 'afgewezen', 'prognostische subgroep na resectie, buiten kaart'),
    ('10.1093/bjr/tqag100', 'afgewezen', 'zwak bewijs: 87 patiënten, single-center, vraag over systemische therapie'),
    ('10.1080/20450923.2026.2736861', 'afgewezen', 'claimsdata zonder adequate correctie; TACE-TARE-verschil niet robuust in gevoeligheidsanalyse'),
    ('10.1093/gastro/goag060', 'afgewezen', 'narratieve review'),
    ('10.1016/j.hoc.2026.05.007', 'afgewezen', 'narratieve review'),
    ('10.21037/jgo-2026-1-0023', 'afgewezen', 'buiten kaart (systemische conversietherapie), single-center'),
    ('10.3389/fradi.2026.1763042', 'afgewezen', 'regionale consensus (Vietnam)'),
    ('10.1136/bmjgast-2025-002154', 'afgewezen', 'narratieve review'),
    ('10.1016/j.biomaterials.2026.124208', 'afgewezen', 'narratieve review, preklinisch'),
    ('10.1186/s12885-026-15930-6', 'afgewezen', 'buiten kaart (TARE), 32 patiënten'),
    ('10.3390/curroncol33030172', 'afgewezen', 'narratieve review'),
    ('10.21037/cco-25-53', 'afgewezen', 'narratieve review'),
    ('10.21037/cco-25-72', 'afgewezen', 'buiten kaart (SIRT)'),
    ('10.1172/jci205400', 'afgewezen', 'basaal onderzoek'),
    ('10.1007/s44343-025-00028-w', 'afgewezen', 'zwak bewijs: retrospectief, angiografisch surrogaateindpunt'),
    ('10.1200/jco.2026.44.16_suppl.e16188', 'afgewezen', 'congresabstract, single-arm retrospectief'),
    ('10.1200/jco.2026.44.19_suppl.295', 'afgewezen', 'congresabstract, single-arm retrospectief (51 patiënten)'),
    ('10.2147/ijgm.s631752', 'afgewezen', 'narratieve review, buiten IR'),
    ('10.1080/17474124.2026.2702585', 'afgewezen', 'narratieve review'),
    ('10.1016/j.aohep.2026.102237', 'afgewezen', 'narratieve review'),
    ('10.3389/fmed.2026.1811918', 'afgewezen', 'narratieve review'),
    ('10.21037/jgo-2025-459', 'afgewezen', 'single-arm, klein; past eerder bij haic-hcc'),
    ('10.1016/j.jvir.2026.108861', 'opgenomen', 'retrospectief, 391 patiënten met solitair HCC van 5 tot 10 cm; morfologie voorspelt respons en overleving na TACE'),
    ('10.1016/j.jvir.2026.108926', 'afgewezen', 'zwak bewijs: 53 patiënten, pathologisch surrogaateindpunt; past eerder bij hcc-tare'),
    ('10.1186/s12876-026-05235-0', 'afgewezen', 'voorspellingsmodel, retrospectief, niet gecorrigeerd voor indicatie'),
    ('10.1016/j.annonc.2026.08.1969', 'gezien_archief', 'langetermijn-OS LEAP-012 (HR 0,98) verwerkt in vgl_res van de Lancet-publicatie; gelezen op oncodaily.com, HR bevestigd op morningglorysciences.com'),
    ('10.1200/jco.2026.44.2_suppl.477', 'afgewezen', 'buiten kaart (adjuvante immuuntherapie na resectie of ablatie)'),
    ('10.1097/hep.0000000000001775', 'afgewezen', 'diermodel en celstudie'),
    ('10.1200/jco.2026.44.17_suppl.lba4000', 'afgewezen', 'dubbel: EMERALD-3 staat op de pagina (Lancet Oncol 2026)'),
    ('10.1001/jamaoncol.2026.1884', 'afgewezen', 'editorial'),
    ('10.1016/j.annonc.2026.08.1995', 'wacht_op_index', 'abstract ontbreekt; RCT TACE plus camrelizumab en apatinib tegen camrelizumab en apatinib, volgen bij volledige publicatie'),
    ('10.1159/000550734', 'opgenomen', 'multicentrisch retrospectief, 3059 patiënten; technische kwaliteit van TACE hangt samen met respons en overleving'),
    ('10.1159/000551332', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.1016/j.ejrad.2026.113167', 'gezien_archief', 'single-arm retrospectief (180 patiënten, DEB-TACE met HepaSpheres bij groot HCC); geen vergelijking'),
    ('10.2174/0113816128435921260221114109', 'afgewezen', 'narratieve review'),
    # archief niveau A, 2013 (hoogste score eerst; de archiefronde werkt aflopend vanaf 2017)
    ('10.1007/s13277-013-1449-9', 'gezien_archief', 'verouderde meta-analyse TACE plus RFA; RCT Peng (J Clin Oncol 2013) en TORCH staan op de pagina'),
    ('10.3748/wjg.v19.i24.3872', 'gezien_archief', 'verouderde meta-analyse TACE plus RFA; RCT\'s op de pagina'),
    ('10.5754/hge121025', 'gezien_archief', 'verouderde meta-analyse DEB tegen conventionele TACE; PRECISION V en Ikeda 2022 op de pagina'),
    ('10.1148/radiol.13130498', 'gezien_archief', 'RCT transarteriële ethanolablatie tegen TACE: geen verschil in totale overleving (p=0,358), vroeg gestopt; techniek niet in gebruik'),
    ('10.1186/1471-230x-13-51', 'gezien_archief', 'verouderde meta-analyse preoperatieve TACE; nieuwere meta-analyse (Acta Chir Belg 2023) op de pagina'),
    ('10.1186/1477-7819-11-240', 'afgewezen', 'buiten IR (adjuvant interferon)'),
    ('10.3736/jintegrmed2013021', 'afgewezen', 'buiten IR (kruidengeneeskunde)'),
    ('10.1155/2013/526024', 'gezien_archief', 'meta-analyse TACE plus PEI bij HCC >3 cm; combinatie verouderd, Chinese RCT\'s'),
    ('10.1097/meg.0b013e32835a0a07', 'gezien_archief', 'verouderde meta-analyse RFA plus TACE tegen RFA; RCT Peng op de pagina'),
    ('10.1155/2013/487919', 'afgewezen', 'buiten IR (Chinese geneesmiddelen)'),
    ('10.1016/j.jvir.2013.03.013', 'gezien_archief', 'RCT oplosbare gelatinedeeltjes (73 patiënten): gelijke respons, minder arteriële schade; embolisaat buiten Japan niet gangbaar'),
    ('10.1055/s-0033-1333648', 'afgewezen', 'narratieve review (verkeerd als meta-analyse gescreend)'),
    ('10.1371/journal.pone.0068453', 'gezien_archief', 'verouderde meta-analyse TACE plus lokale therapie'),
    ('10.1007/s00432-013-1568-0', 'afgewezen', 'zwak bewijs (43 patiënten), jodium-125-streng niet gangbaar'),
    ('10.3760/cma.j.issn.0253-3766.2013.02.016', 'afgewezen', 'zwak bewijs (32 patiënten), Chinees'),
    ('10.3760/cma.j.issn.1007-3418.2013.10.003', 'afgewezen', 'niet gangbaar middel, Chinees'),
    ('10.1016/j.ejrad.2013.05.006', 'afgewezen', 'technische software, geen klinische uitkomst'),
    ('10.1007/s10620-013-2872-x', 'gezien_archief', 'verouderde meta-analyse TACE plus sorafenib; fase 3-trials op de pagina'),
    ('10.1002/14651858.cd009498.pub3', 'afgewezen', 'buiten kaart (levermetastasen)'),
    ('10.1002/14651858.cd008717.pub2', 'afgewezen', 'buiten kaart (levermetastasen, PEI)'),
    ('10.1016/j.ejca.2013.05.011', 'gezien_archief', 'fase II TSU-68 (orantinib) na TACE, niet significant; opgevolgd door fase 3 ORIENTAL op de pagina'),
    ('10.1159/000345891', 'afgewezen', 'responsbeoordeling (diagnostiek), geen behandeluitkomst'),
]
gz = laad('pipeline/gezien.json')
bekend = {(x.get('doi') or '').lower() for x in gz}
titels = {}
for x in laad('data/bronnen/nieuw.json')['items']:
    titels[(x.get('doi') or '').lower()] = (x.get('titel'), 'nieuw')
for x in laad('data/archief/overzicht.json')['kaarten'][KAART]['kandidaten']:
    titels.setdefault((x.get('doi') or '').lower(), (x.get('titel'), 'archief'))
nieuw = 0
for doi, besluit, reden in G:
    if doi.lower() in bekend:
        continue
    t, bron = titels.get(doi.lower(), (None, 'nieuw'))
    gz.append({'doi': doi, 'titel': t, 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': bron})
    nieuw += 1
schrijf('pipeline/gezien.json', gz)

# ---------------------------------------------------------------- 5. taken afgehandeld
TA = [
    ('fa58c6bf8d', 'getallen staan letterlijk in het abstract met middenpunt als decimaalteken (HR 0·99; p=0·94)'),
    ('47f2cd4054', 'getallen staan letterlijk in het abstract met middenpunt als decimaalteken (0·77; 8·2)'),
    ('796368417c', 'getallen staan letterlijk in het abstract met middenpunt als decimaalteken'),
    ('333a5d1ec1', 'getallen staan letterlijk in het abstract met middenpunt als decimaalteken'),
    ('51b08cddee', 'getallen staan letterlijk in het abstract met middenpunt als decimaalteken'),
    ('206e947b12', 'HR 1,090 staat in het abstract als 1·090; 31·1 en 32·3 ook'),
    ('afc20e8e6b', '25 en 89 staan in het abstract als woord (Twenty-five, Eighty-nine)'),
    ('707ce82179', 'p=0,01 en p=0,16 staan in het abstract als p =.01 en p =.16'),
    ('3cdbef2b01', 'samenvatting gecorrigeerd naar het abstract: objectieve respons mRECIST 54,1% versus 25,0%'),
    ('3f3d82e3c6', 'samenvatting herschreven met alleen abstractgetallen; 96,4/95,2/82,2% en p=0,008 eruit'),
    ('802cbf585b', 'samenvatting herschreven met alleen abstractgetallen; aantallen procedures, complicatie- en opnamecijfers eruit'),
    ('9805d02e2e', 'samenvatting herschreven met alleen abstractgetallen; HR 0,45/0,55, 15 centra en 280 eruit (volledige tekst niet bereikbaar)'),
    ('3433741134', 'eerste auteur (Wang et al.) toegevoegd aan de literatuurrij en de resultaatregel'),
]
ta = laad('pipeline/taken-afgehandeld.json')
lijst = ta if isinstance(ta, list) else ta.setdefault('taken', [])
ids = {x.get('id') for x in lijst}
for i, r in TA:
    if i not in ids:
        lijst.append({'id': i, 'datum': DATUM, 'reden': r})
with open(os.path.join(ROOT, 'pipeline/taken-afgehandeld.json'), 'w', encoding='utf-8') as f:
    json.dump(ta, f, ensure_ascii=False, indent=1)
print('klaar; gezien nieuw:', nieuw)
