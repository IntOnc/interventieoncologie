#!/usr/bin/env python3
# Kaartenronde 2026-12-25 (zuinig), pagina pve (vena-portae-embolisatie).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
# Zet NIET 'bijgewerkt', nagelopen.json of status.json (dat doet de hoofdronde).
#
# Bronnen van getallen (letterlijk in de abstracts in het repo, data/archief/screening/JJJJ.json):
# - Shindoh et al., J Am Coll Surg 2013 (10.1016/j.jamcollsurg.2012.10.018): 107 patiënten, KGR <2% tegen >=2% per week,
#   leverinsufficiëntie 21.6% vs 0%, 90-dagen levergerelateerde sterfte 8.1% vs 0%, AUC 0.830.
# - Than et al., J Vasc Interv Radiol 2025 (10.1016/j.jvir.2025.08.033): 97 HCC (63 PHVE, 34 PVE), 51.3% vs 27.0%,
#   resectie 95.2% vs 76.5% (P = .008), progressie 3.2% vs 14.7%.
# - Bekki et al., Surgery 2021 (10.1016/j.surg.2020.12.012): 73 PVE, 22 Y90, hypertrofie 63% vs 36%, resectie 85% vs 64% (P = .03).
# - Reese et al., Br J Surg 2025 (10.1093/bjs/znaf198): 302 patiënten (127/61/114), geen resectie 11%/21%/4%, ALPPS HR 1.64.
# - Alvarez et al., Surgery 2018 (10.1016/j.surg.2017.12.027): 431 patiënten, 66% resectie, progressie 67% van de uitval.
# - Welcker et al., PLoS One 2025 (10.1371/journal.pone.0307937): 172 patiënten, KGR 0.025 naar 0.011 (p = 0.005).
# - EMBORES (10.1016/j.eclinm.2026.104262, al op de pagina): "Five patients required repeat embolization" (belasting).
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-25'
K = 'pve'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    eind = True
    if os.path.exists(p):
        with open(p, 'rb') as f:
            f.seek(-1, 2)
            eind = f.read(1) == b'\n'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        if eind:
            f.write('\n')


def norm(u):
    u = u.lower().strip()
    for p in ('https://', 'http://'):
        if u.startswith(p):
            u = u[len(p):]
    for p in ('www.', 'dx.'):
        if u.startswith(p):
            u = u[len(p):]
    u = u.rstrip('/')
    if u.startswith('link.springer.com/article/'):
        u = 'doi.org/' + u[len('link.springer.com/article/'):]
    return u


def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == nieuw_:
            return True
        if s == oud:
            lst[i] = nieuw_
            return True
    print('NIET GEVONDEN:', str(oud)[:90])
    return False


def vervang_veld(obj, sleutel, oud, nieuw_):
    if obj.get(sleutel) == nieuw_:
        return True
    if obj.get(sleutel) == oud:
        obj[sleutel] = nieuw_
        return True
    print('NIET GEVONDEN:', sleutel, str(oud)[:90])
    return False


def vervang_in_rij(lijst, link, oud, nieuw_):
    for r in lijst:
        if norm(r[2]) == norm(link):
            if nieuw_ in r[3] and oud not in r[3]:
                return True
            if oud in r[3]:
                r[3] = r[3].replace(oud, nieuw_)
                return True
    print('NIET GEVONDEN in samenvatting:', link, oud[:60])
    return False


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    raise KeyError(gid)


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
SHI = 'https://doi.org/10.1016/j.jamcollsurg.2012.10.018'
THA = 'https://doi.org/10.1016/j.jvir.2025.08.033'
BEK = 'https://doi.org/10.1016/j.surg.2020.12.012'
REE = 'https://doi.org/10.1093/bjs/znaf198'
ALV = 'https://doi.org/10.1016/j.surg.2017.12.027'
WEL = 'https://doi.org/10.1371/journal.pone.0307937'
nieuw = [
    (
        ["Kinetic Growth Rate after Portal Vein Embolization Predicts Posthepatectomy Outcomes: Toward Zero Liver-Related Mortality in Patients with Colorectal Liver Metastases and Small Future Liver Remnant",
         "Journal of the American College of Surgeons · 2013", SHI,
         "<b>Opzet:</b> retrospectieve analyse van 107 opeenvolgende patiënten met colorectale levermetastasen die na PVE een leverresectie ondergingen bij een gestandaardiseerde toekomstige leverrest van meer dan 20%; de kinetische groeisnelheid (hypertrofie bij de eerste volumetrie gedeeld door het aantal weken na PVE) werd als voorspeller van de uitkomst na resectie vergeleken met het volume van de leverrest en de mate van hypertrofie. <b>Resultaten:</b> de beste afkapwaarden voor leverinsufficiëntie na de operatie waren 29,6% (volume), 7,5% (hypertrofie) en 2,0% per week (groeisnelheid); de groeisnelheid voorspelde het best (AUC 0,830; 95% BI 0,736 tot 0,923). Groei onder 2% per week tegen 2% per week of meer: leverinsufficiëntie 21,6% tegen 0% (p=0,0001) en levergerelateerde 90-dagensterfte 8,1% tegen 0% (p=0,04). <b>Betekenis:</b> onderbouwt de grens van 2% per week die voor het moment van resectie wordt gebruikt. Eén centrum, retrospectief en alleen colorectale metastasen; de afkapwaarden zijn in dezelfde groep bepaald.",
         201301, "Shindoh et al.", {"d": "retro", "n": 107, "t": "C"}],
        ["Kinetic Growth Rate after Portal Vein Embolization Predicts Posthepatectomy Outcomes: Toward Zero Liver-Related Mortality in Patients with Colorectal Liver Metastases and Small Future Liver Remnant",
         "Journal of the American College of Surgeons · 2013", SHI,
         "<b>Design:</b> retrospective analysis of 107 consecutive patients with colorectal liver metastases who underwent liver resection after PVE with a standardized future liver remnant of more than 20%; the kinetic growth rate (degree of hypertrophy at first volumetry divided by the number of weeks after PVE) was compared with remnant volume and degree of hypertrophy as a predictor of outcome after resection. <b>Results:</b> the best cut-offs for postoperative hepatic insufficiency were 29.6% (volume), 7.5% (hypertrophy) and 2.0% per week (growth rate); the growth rate was the most accurate predictor (AUC 0.830; 95% CI 0.736 to 0.923). Growth below 2% per week versus 2% per week or more: hepatic insufficiency 21.6% versus 0% (p=0.0001) and liver-related 90-day mortality 8.1% versus 0% (p=0.04). <b>Significance:</b> supports the 2% per week threshold used to time resection. Single centre, retrospective and colorectal metastases only; the cut-offs were derived in the same cohort.",
         201301, "Shindoh et al.", {"d": "retro", "n": 107, "t": "C"}],
    ),
    (
        ["Simultaneous Portal and Hepatic Vein Embolization versus Portal Vein Embolization Only in Patients with Hepatocellular Carcinoma: A Retrospective Review of Safety and Effectiveness",
         "Journal of Vascular and Interventional Radiology · 2025", THA,
         "<b>Opzet:</b> retrospectieve vergelijking bij 97 patiënten met HCC die na TACE een PVE (34) of een gelijktijdige poortader- en levervene-embolisatie (63) kregen ter voorbereiding op de resectie; volumetrie op CT na mediaan 25 (dubbele embolisatie) en 31 dagen (PVE) (p=0,011); primair eindpunt de absolute hypertrofie van de toekomstige leverrest. <b>Resultaten:</b> na dubbele embolisatie meer absolute hypertrofie (51,3% tegen 27,0%; p<0,001), een hogere mate van hypertrofie (13,4% tegen 10,1%; p=0,01) en een hogere kinetische groeisnelheid (4,2 tegen 2,9% per week; p=0,001); resectie bij 95,2% tegen 76,5% (p=0,008) en minder tumorprogressie in de follow-up (3,2% tegen 14,7%; p=0,049). Eén bijwerking per groep (SIR-graad 1 en 3). <b>Kanttekening:</b> niet gerandomiseerd, met ongelijke groepen en een verschillend meetmoment; de gerandomiseerde DRAGON-PLC onderzoekt deze vraag bij primaire levertumoren.",
         202501, "Than et al.", {"d": "retro", "n": 97, "cmp": 1, "t": "B"}],
        ["Simultaneous Portal and Hepatic Vein Embolization versus Portal Vein Embolization Only in Patients with Hepatocellular Carcinoma: A Retrospective Review of Safety and Effectiveness",
         "Journal of Vascular and Interventional Radiology · 2025", THA,
         "<b>Design:</b> retrospective comparison in 97 patients with HCC who, after TACE, received PVE (34) or simultaneous portal and hepatic vein embolization (63) in preparation for resection; CT volumetry at a median of 25 (double embolization) and 31 days (PVE) (p=0.011); primary endpoint absolute hypertrophy of the future liver remnant. <b>Results:</b> after double embolization greater absolute hypertrophy (51.3% versus 27.0%; p<0.001), a higher degree of hypertrophy (13.4% versus 10.1%; p=0.01) and a higher kinetic growth rate (4.2 versus 2.9% per week; p=0.001); resection in 95.2% versus 76.5% (p=0.008) and less tumour progression during follow-up (3.2% versus 14.7%; p=0.049). One adverse event per group (SIR grades 1 and 3). <b>Caveat:</b> not randomised, with unequal groups and a different timing of volumetry; the randomised DRAGON-PLC trial is addressing this question in primary liver cancer.",
         202501, "Than et al.", {"d": "retro", "n": 97, "cmp": 1, "t": "B"}],
    ),
    (
        ["A comparative study of portal vein embolization versus radiation lobectomy with Yttrium-90 micropheres in preparation for liver resection for initially unresectable hepatocellular carcinoma",
         "Surgery · 2021", BEK,
         "<b>Opzet:</b> retrospectieve vergelijking bij HCC met chronische leverziekte, aanvankelijk niet resectabel door een te kleine leverrest: PVE (73 patiënten) tegenover radio-embolisatie met yttrium-90 als lobectomie (22 patiënten) vóór de resectie. <b>Resultaten:</b> beide bereikten een toekomstige leverrest van meer dan 40%; de hypertrofie was groter na radio-embolisatie (63% tegen 36%; p<0,01), met complete tumorrespons bij 50%. Vóór PVE had 47% een aanvullende ingreep voor tumorcontrole nodig; na radio-embolisatie had 27% een aanvullende ingreep nodig, vooral voor meer groei. De resectie volgde vaker na PVE (85% tegen 64%; p=0,03); tumorprogressie was de meest voorkomende reden om niet te opereren, en na radio-embolisatie werd bij 18% van een operatie afgezien wegens volledige tumorcontrole. <b>Kanttekening:</b> niet gerandomiseerd en met een kleine radio-embolisatiegroep; de keuze voor de techniek hing af van de patiënt.",
         202101, "Bekki et al.", {"d": "retro", "n": 95, "cmp": 1, "t": "C"}],
        ["A comparative study of portal vein embolization versus radiation lobectomy with Yttrium-90 micropheres in preparation for liver resection for initially unresectable hepatocellular carcinoma",
         "Surgery · 2021", BEK,
         "<b>Design:</b> retrospective comparison in HCC with chronic liver disease, initially unresectable because of a small liver remnant: PVE (73 patients) versus yttrium-90 radiation lobectomy (22 patients) before resection. <b>Results:</b> both achieved a future liver remnant of more than 40%; hypertrophy was greater after radioembolization (63% versus 36%; p<0.01), with complete tumour response in 50%. Before PVE 47% needed an additional procedure for tumour control; after radioembolization 27% needed an additional procedure, mainly to induce further growth. Resection followed more often after PVE (85% versus 64%; p=0.03); tumour progression was the most common reason not to operate, and after radioembolization surgery was not pursued in 18% because of complete tumour control. <b>Caveat:</b> not randomised, with a small radioembolization group; the choice of technique depended on the patient.",
         202101, "Bekki et al.", {"d": "retro", "n": 95, "cmp": 1, "t": "C"}],
    ),
    (
        ["Oncological safety of portal vein embolization without prior tumour clearance in the future liver remnant followed by one-stage hepatectomy for bilateral colorectal liver metastases",
         "British Journal of Surgery · 2025", REE,
         "<b>Opzet:</b> retrospectief cohort (2013 tot 2021) van 302 patiënten met bilaterale colorectale levermetastasen en tumor in de toekomstige leverrest: PVE zonder voorafgaande sanering van de leverrest gevolgd door een eentrapshepatectomie (127), tweetrapshepatectomie met eerst sanering en daarna PVE (61) of ALPPS (114). <b>Resultaten:</b> de snelste hypertrofie na ALPPS, daarna na PVE met eentrapshepatectomie. Geen geslaagde resectie bij 11% (PVE met eentrapshepatectomie), 21% (tweetraps met PVE) en 4% (ALPPS) (p<0,001); tijd tot de grote resectie mediaan 6, 9 en 1 week (p<0,001), en bij tweetraps had 23% tijdens de grote resectie een aanvullende resectie of ablatie van de leverrest nodig. Leverfalen, sterfte en totale overleving waren vergelijkbaar; ALPPS was een onafhankelijke risicofactor voor recidief in de lever (HR 1,64; 95% BI 1,00 tot 2,68; p=0,048). <b>Kanttekening:</b> niet gerandomiseerd; de groepen verschilden in leeftijd en ECOG-status, en het recidiefverschil ligt net onder de significantiegrens.",
         202501, "Reese et al.", {"d": "retro", "n": 302, "cmp": 1, "t": "B"}],
        ["Oncological safety of portal vein embolization without prior tumour clearance in the future liver remnant followed by one-stage hepatectomy for bilateral colorectal liver metastases",
         "British Journal of Surgery · 2025", REE,
         "<b>Design:</b> retrospective cohort (2013 to 2021) of 302 patients with bilateral colorectal liver metastases and tumour in the future liver remnant: PVE without prior clearance of the remnant followed by one-stage hepatectomy (127), two-stage hepatectomy with clearance first and PVE afterwards (61) or ALPPS (114). <b>Results:</b> the most rapid hypertrophy after ALPPS, followed by PVE with one-stage hepatectomy. No successful resection in 11% (PVE with one-stage hepatectomy), 21% (two-stage with PVE) and 4% (ALPPS) (p<0.001); median time to major resection 6, 9 and 1 weeks (p<0.001), and in the two-stage group 23% needed additional resection or ablation of the remnant during major resection. Liver failure, mortality and overall survival were comparable; ALPPS was an independent risk factor for liver recurrence (HR 1.64; 95% CI 1.00 to 2.68; p=0.048). <b>Caveat:</b> not randomised; the groups differed in age and ECOG status, and the recurrence difference is borderline significant.",
         202501, "Reese et al.", {"d": "retro", "n": 302, "cmp": 1, "t": "B"}],
    ),
    (
        ["Natural history of portal vein embolization before liver resection: a 23-year analysis of intention-to-treat results",
         "Surgery · 2018", ALV,
         "<b>Opzet:</b> retrospectieve analyse in één hoogvolume hepatobiliair centrum van alle 431 patiënten met PVE vóór een geplande grote hepatectomie (1993 tot 2015), met nadruk op het aandeel dat werkelijk werd gereseceerd (intention to treat). <b>Resultaten:</b> morbiditeit van de PVE 16,7% en sterfte 0,2%; de ipsilaterale percutane toegang gaf minder complicaties dan de contralaterale (10,3% tegen 19,4%; p=0,024). Bij 96% werd een voldoende grote leverrest bereikt, maar slechts 66% kreeg de geplande resectie; ziekteprogressie was de meest voorkomende reden (67%). Bij extrahepatische galwegtumoren volgde vaker geen resectie (45,1% tegen 31,4%; p=0,019), en complicaties van de PVE verhinderden de resectie bij 5%. <b>Betekenis:</b> een groot intention-to-treatcohort waarin een derde na PVE niet aan de resectie toekwam, meer dan in de meta-analyse van Huang et al.; de auteurs waarschuwen tegen PVE bij patiënten die technisch al resectabel zijn. Lange periode met wisselende technieken en embolisatiemiddelen.",
         201801, "Alvarez et al.", {"d": "retro", "n": 431, "t": "C"}],
        ["Natural history of portal vein embolization before liver resection: a 23-year analysis of intention-to-treat results",
         "Surgery · 2018", ALV,
         "<b>Design:</b> retrospective analysis in a single high-volume hepatobiliary centre of all 431 patients with PVE before planned major hepatectomy (1993 to 2015), focusing on the proportion actually resected (intention to treat). <b>Results:</b> PVE morbidity 16.7% and mortality 0.2%; the ipsilateral percutaneous approach gave fewer complications than the contralateral approach (10.3% versus 19.4%; p=0.024). A sufficient liver remnant was reached in 96%, but only 66% underwent the planned resection; disease progression was the most common reason (67%). Extrahepatic biliary tumours were more often not resected (45.1% versus 31.4%; p=0.019), and PVE complications prevented resection in 5%. <b>Significance:</b> a large intention-to-treat cohort in which one third did not reach resection after PVE, more than in the meta-analysis by Huang et al.; the authors warn against PVE in patients who are already technically resectable. Long period with changing techniques and embolic agents.",
         201801, "Alvarez et al.", {"d": "retro", "n": 431, "t": "C"}],
    ),
    (
        ["Negative impact of chemotherapy on kinetic growth rate of the future liver remnant if applied following PVE or ALPPS",
         "PLoS One · 2025", WEL,
         "<b>Opzet:</b> retrospectieve analyse bij 172 patiënten (90 ALPPS, 82 PVE) naar het effect van systemische chemotherapie vóór of tijdens de groeifase op de kinetische groeisnelheid van de toekomstige leverrest; controle mediaan 4,9 weken na PVE en 2,6 weken na de eerste ALPPS-stap. <b>Resultaten:</b> mediane groeisnelheid in de hele groep 2% per week. Chemotherapie vóór de ingreep veranderde de groeisnelheid niet (0,020 tegen 0,024 per week; p=0,949); chemotherapie na PVE of de eerste ALPPS-stap verlaagde haar van 0,025 naar 0,011 per week (p=0,005), significant alleen in de PVE-groep (afname 47%; p=0,005). <b>Kanttekening:</b> retrospectief en niet gerandomiseerd; staat tegenover de bevinding van Fischer et al. (JAMA Surg 2013) dat chemotherapie na PVE de levergroei niet remde. Het abstract noemt geen resectie- of overlevingsuitkomsten.",
         202501, "Welcker et al.", {"d": "retro", "n": 172, "cmp": 1, "t": "C"}],
        ["Negative impact of chemotherapy on kinetic growth rate of the future liver remnant if applied following PVE or ALPPS",
         "PLoS One · 2025", WEL,
         "<b>Design:</b> retrospective analysis of 172 patients (90 ALPPS, 82 PVE) on the effect of systemic chemotherapy before or during the growth phase on the kinetic growth rate of the future liver remnant; follow-up imaging at a median of 4.9 weeks after PVE and 2.6 weeks after ALPPS stage 1. <b>Results:</b> median growth rate in the whole group 2% per week. Chemotherapy before the procedure did not change the growth rate (0.020 versus 0.024 per week; p=0.949); chemotherapy after PVE or ALPPS stage 1 lowered it from 0.025 to 0.011 per week (p=0.005), significant only in the PVE group (decrease 47%; p=0.005). <b>Caveat:</b> retrospective and not randomised; contrasts with the finding of Fischer et al. (JAMA Surg 2013) that chemotherapy after PVE did not retard liver growth. The abstract reports no resection or survival outcomes.",
         202501, "Welcker et al.", {"d": "retro", "n": 172, "cmp": 1, "t": "C"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    bestaand_en = {norm(r[2]) for L in ('core', 'latest') for r in en[L]}
    if norm(rn[2]) not in bestaand and norm(rn[2]) not in bestaand_en:
        nl['latest'].append(rn)
        en['latest'].append(re_)

# ---------- 1b. Samenvattingen: getallen die niet in het abstract staan (taken 34a8dd2c08, bbade1856f) ----------
CAN = 'https://cvirendovasc.springeropen.com/articles/10.1186/s42155-025-00537-y'
vervang_in_rij(nl['latest'], CAN, ', met een vergelijkbare gestandaardiseerde FLR (circa 25,3% in beide groepen) en ernstige complicaties', ', en ernstige complicaties')
vervang_in_rij(en['latest'], CAN, ', with comparable standardized FLR (about 25.3% in both groups) and major complications', ', and major complications')
DR0 = 'https://doi.org/10.1093/bjs/znae087'
vervang_in_rij(nl['latest'], DR0, ' (mediaan niet bereikt versus 20 maanden; HR 0,46), met een hogere kinetische groeisnelheid (3,5 versus 2,5 per week).', ' (mediaan niet bereikt versus 20 maanden; HR 0,46).')
vervang_in_rij(en['latest'], DR0, ' (median not reached versus 20 months; HR 0.46), with a higher kinetic growth rate (3.5 versus 2.5 per week).', ' (median not reached versus 20 months; HR 0.46).')

# ---------- 2. Tekstwijzigingen (vijf) ----------
# (1) crit[2]: de grens van 2% per week met de primaire bron (Shindoh et al. 2013)
vervang_lijst(nl['crit'],
    "Volumetrie 14 tot 28 dagen na de embolisatie; een groei van meer dan 2% per week (kinetische groeisnelheid) geldt als veilig voor de resectie (CIRSE-standaard 2024).",
    "Volumetrie 14 tot 28 dagen na de embolisatie; een groei van 2% per week of meer (kinetische groeisnelheid) geldt als veilig voor de resectie (CIRSE-standaard 2024): daaronder leverinsufficiëntie 21,6% tegen 0% (Shindoh et al., J Am Coll Surg 2013).")
vervang_lijst(en['crit'],
    "Volumetry 14 to 28 days after embolization; growth of more than 2% per week (kinetic growth rate) is considered safe for resection (CIRSE standard 2024).",
    "Volumetry 14 to 28 days after embolization; growth of 2% per week or more (kinetic growth rate) is considered safe for resection (CIRSE standard 2024): below it hepatic insufficiency 21.6% versus 0% (Shindoh et al., J Am Coll Surg 2013).")

# (2) lim[0]: uitval na PVE als bereik; de redenen stonden niet in het abstract van Huang et al.
vervang_lijst(nl['lim'],
    "Bij 24% volgt geen resectie, door onvoldoende groei, tumorprogressie of extrahepatische ziekte (Huang et al., J Cancer 2021).",
    "Geen resectie bij 24% (Huang et al., J Cancer 2021) tot 34%, vooral door ziekteprogressie (431 patiënten; Alvarez et al., Surgery 2018).")
vervang_lijst(en['lim'],
    "In 24% no resection follows, because of insufficient growth, tumour progression or extrahepatic disease (Huang et al., J Cancer 2021).",
    "No resection in 24% (Huang et al., J Cancer 2021) to 34%, mainly because of disease progression (431 patients; Alvarez et al., Surgery 2018).")

# (3) vgl_sam lvd|pve: HCC-vergelijking (Than et al. 2025) in de groep hcc en in de samenvatting per paar
HCC_LVD_NL = {"k": "Bij HCC na TACE gaf dubbele-vene-embolisatie meer groei dan PVE (51,3% tegen 27,0%), vaker een resectie (95,2% tegen 76,5%; p=0,008) en minder tumorprogressie (3,2% tegen 14,7%).",
              "b": "Eén bijwerking per groep, SIR-graad 1 en 3 (Than et al., J Vasc Interv Radiol 2025).",
              "n": "Eén retrospectief cohort (97 patiënten), niet gerandomiseerd; de gerandomiseerde DRAGON-PLC loopt."}
HCC_LVD_EN = {"k": "In HCC after TACE, double vein embolization gave more growth than PVE (51.3% versus 27.0%), more resections (95.2% versus 76.5%; p=0.008) and less tumour progression (3.2% versus 14.7%).",
              "b": "One adverse event per group, SIR grades 1 and 3 (Than et al., J Vasc Interv Radiol 2025).",
              "n": "One retrospective cohort (97 patients), not randomised; the randomised DRAGON-PLC trial is ongoing."}
for taal, obj in ((nl, HCC_LVD_NL), (en, HCC_LVD_EN)):
    g = groep(taal, 'hcc')
    if g['vgl_sam'].get('lvd|pve') not in (None, obj):
        print('LET OP: hcc lvd|pve bestaat al met andere tekst, niet overschreven')
    g['vgl_sam'].setdefault('lvd|pve', obj)
vervang_veld(nl['vgl_sam'], 'lvd|pve',
    "Dubbele-vene-embolisatie gaf in meta-analyses van retrospectieve studies meer groei dan PVE (66% tegen 27%), minder uitval vóór de operatie (13% tegen 25%) en minder perioperatieve sterfte (1% tegen 10%) (Bell et al., BJS Open 2022), en minder leverfalen (OR 0,45; Che et al., J Chin Med Assoc 2025). De gerandomiseerde DRAGON 2 loopt.",
    "Dubbele-vene-embolisatie gaf in meta-analyses van retrospectieve studies meer groei dan PVE (66% tegen 27%), minder uitval vóór de operatie (13% tegen 25%) en minder perioperatieve sterfte (1% tegen 10%) (Bell et al., BJS Open 2022); bij HCC vaker een resectie (95,2% tegen 76,5%; Than et al., J Vasc Interv Radiol 2025). De gerandomiseerde DRAGON 2 loopt.")
vervang_veld(en['vgl_sam'], 'lvd|pve',
    "In meta-analyses of retrospective studies, double vein embolization gave more growth than PVE (66% versus 27%), fewer drop-outs before surgery (13% versus 25%) and lower perioperative mortality (1% versus 10%) (Bell et al., BJS Open 2022), and less liver failure (OR 0.45; Che et al., J Chin Med Assoc 2025). The randomised DRAGON 2 trial is ongoing.",
    "In meta-analyses of retrospective studies, double vein embolization gave more growth than PVE (66% versus 27%), fewer drop-outs before surgery (13% versus 25%) and lower perioperative mortality (1% versus 10%) (Bell et al., BJS Open 2022); in HCC more resections (95.2% versus 76.5%; Than et al., J Vasc Interv Radiol 2025). The randomised DRAGON 2 trial is ongoing.")

# (4) vgl_sam pve|tare: tegenstrijdige HCC-uitkomst (Bekki et al. 2021)
tn, te = groep(nl, 'tech')['vgl_sam']['pve|tare'], groep(en, 'tech')['vgl_sam']['pve|tare']
vervang_veld(tn, 'k',
    "PVE gaf meer groei van de leverrest dan radio-embolisatie (61,5% tegen 29%; p<0,001); vóór grote hepatectomie waren leverfalen en ernstige morbiditeit gelijk.",
    "PVE gaf meer groei van de leverrest dan radio-embolisatie (61,5% tegen 29%; p<0,001), maar bij HCC met chronische leverziekte juist minder (36% tegen 63%), met wel vaker een resectie (85% tegen 64%; p=0,03); leverfalen en ernstige morbiditeit waren gelijk.")
vervang_veld(te, 'k',
    "PVE gave more remnant growth than radioembolization (61.5% versus 29%; p<0.001); before major hepatectomy, liver failure and serious morbidity were similar.",
    "PVE gave more remnant growth than radioembolization (61.5% versus 29%; p<0.001), but less in HCC with chronic liver disease (36% versus 63%), while resection followed more often (85% versus 64%; p=0.03); liver failure and serious morbidity were similar.")
vervang_veld(tn, 'n',
    "Gematcht cohort (26 paren; Garlipp et al., Hepatology 2014) en een Amerikaans register (1240 patiënten); radio-embolisatie behandelt ook de tumor.",
    "Gematcht cohort (26 paren; Garlipp et al., Hepatology 2014), een HCC-cohort (95 patiënten; Bekki et al., Surgery 2021) en een Amerikaans register (1240 patiënten), geen gerandomiseerd; radio-embolisatie behandelt ook de tumor.")
vervang_veld(te, 'n',
    "Matched cohort (26 pairs; Garlipp et al., Hepatology 2014) and a US registry (1240 patients); radioembolization also treats the tumour.",
    "Matched cohort (26 pairs; Garlipp et al., Hepatology 2014), an HCC cohort (95 patients; Bekki et al., Surgery 2021) and a US registry (1240 patients), none randomised; radioembolization also treats the tumour.")
vervang_veld(nl['vgl_sam'], 'pve|tare',
    "PVE gaf meer groei dan radio-embolisatie (61,5% tegen 29%; Garlipp et al., Hepatology 2014), met gelijk ernstig leverfalen (11,2% tegen 9,9%) en ernstige morbiditeit (Hughes et al., Surgery 2026); beide niet gerandomiseerd.",
    "PVE gaf meer groei dan radio-embolisatie (61,5% tegen 29%; Garlipp et al., Hepatology 2014), met gelijk ernstig leverfalen (11,2% tegen 9,9%; Hughes et al., Surgery 2026). Bij HCC juist minder groei (36% tegen 63%) maar vaker een resectie (85% tegen 64%; Bekki et al., Surgery 2021). Geen gerandomiseerde studies.")
vervang_veld(en['vgl_sam'], 'pve|tare',
    "PVE gave more growth than radioembolization (61.5% versus 29%; Garlipp et al., Hepatology 2014), with similar serious liver failure (11.2% versus 9.9%) and serious morbidity (Hughes et al., Surgery 2026); neither randomised.",
    "PVE gave more growth than radioembolization (61.5% versus 29%; Garlipp et al., Hepatology 2014), with similar serious liver failure (11.2% versus 9.9%; Hughes et al., Surgery 2026). In HCC less growth (36% versus 63%) but more resections (85% versus 64%; Bekki et al., Surgery 2021). No randomised studies.")

# (5) vgl_sam pve|chirurgie in de groep crlm: recidief na ALPPS (Reese et al. 2025)
cn, ce = groep(nl, 'crlm')['vgl_sam']['pve|chirurgie'], groep(en, 'crlm')['vgl_sam']['pve|chirurgie']
O_NL = "Vaker recidief in de lever na ALPPS dan na strategieën met PVE (HR 1,64; p=0,048), bij vergelijkbare totale overleving (Reese et al., Br J Surg 2025)."
O_EN = "More liver recurrence after ALPPS than after PVE-based strategies (HR 1.64; p=0.048), with comparable overall survival (Reese et al., Br J Surg 2025)."
if cn.get('o') not in (None, O_NL) or ce.get('o') not in (None, O_EN):
    print('LET OP: crlm pve|chirurgie heeft al een andere o, niet overschreven')
else:
    # 'o' na 'k' invoegen, volgorde k, o, b, n
    for obj, o in ((cn, O_NL), (ce, O_EN)):
        if 'o' not in obj:
            items = list(obj.items())
            obj.clear()
            for kk, vv in items:
                obj[kk] = vv
                if kk == 'k':
                    obj['o'] = o
vervang_veld(cn, 'n',
    "Eén multicentrische RCT (97 patiënten); 12 patiënten met te weinig groei na tweetraps kregen alsnog ALPPS.",
    "Eén multicentrische RCT (97 patiënten); 12 patiënten met te weinig groei na tweetraps kregen alsnog ALPPS. Daarnaast een retrospectief cohort (302 patiënten).")
vervang_veld(ce, 'n',
    "One multicentre RCT (97 patients); 12 patients with too little growth after two-stage were rescued with ALPPS.",
    "One multicentre RCT (97 patients); 12 patients with too little growth after two-stage were rescued with ALPPS. In addition a retrospective cohort (302 patients).")

# vgl_res en vgl_pop voor de nieuwe vergelijkende studies
VR = [
    (THA, 'hcc',
     "Bij HCC na TACE: resectie 95,2% na dubbele-vene-embolisatie tegen 76,5% na PVE (p=0,008); absolute hypertrofie 51,3% tegen 27,0%.",
     "In HCC after TACE: resection 95.2% after double vein embolization versus 76.5% after PVE (p=0.008); absolute hypertrophy 51.3% versus 27.0%."),
    (BEK, 'tech',
     "Bij HCC met chronische leverziekte groei 36% na PVE tegen 63% na radio-embolisatie (p<0,01), maar <span class=\"irplus\">vaker een resectie na PVE (85% tegen 64%)</span>.",
     "In HCC with chronic liver disease growth 36% after PVE versus 63% after radioembolization (p<0.01), but <span class=\"irplus\">more resections after PVE (85% versus 64%)</span>."),
    (REE, 'crlm',
     "Geen resectie bij 11% na PVE met eentrapshepatectomie, 21% na tweetraps met PVE en 4% na ALPPS; <span class=\"irplus\">minder recidief in de lever dan na ALPPS</span> (HR 1,64 voor ALPPS).",
     "No resection in 11% after PVE with one-stage hepatectomy, 21% after two-stage with PVE and 4% after ALPPS; <span class=\"irplus\">less liver recurrence than after ALPPS</span> (HR 1.64 for ALPPS)."),
]
for u, gid, tnl, ten in VR:
    s = norm(u)
    nl['vgl_res'].setdefault(s, tnl)
    en['vgl_res'].setdefault(s, ten)
    nl['vgl_pop'].setdefault(s, gid)
    en['vgl_pop'].setdefault(s, gid)

schrijf('content.json', d)

# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}


def gz(doi, titel, besluit, reden, bron, kaart=K, pmid=None):
    if doi and doi.lower() in al:
        return
    if not doi and pmid and str(pmid) in alp:
        return
    e = {}
    if doi:
        e["doi"] = doi
    if pmid:
        e["pmid"] = str(pmid)
    e.update({"titel": titel, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron})
    G.append(e)
    if doi:
        al.add(doi.lower())
    if pmid:
        alp.add(str(pmid))


NT = {(x.get('doi') or '').lower(): x.get('titel') for x in laad('data/bronnen/nieuw.json')['items']}

# kandidaten (sneeuwbal)
KAND = [
    ('10.1016/j.jamcollsurg.2012.10.018', '23219349', 'Kinetic growth rate after portal vein embolization predicts posthepatectomy outcomes: toward zero liver-related mortality in patients with colorectal liver metastases and small future liver remnant.', K, 'opgenomen', 'retrospectief, 107 CRLM: groeisnelheid <2% per week leverinsufficiëntie 21,6% tegen 0%, primaire bron van de 2%-grens; latest en crit'),
    ('10.1097/sla.0b013e3182733f09', '23095626', 'Tumor progression after preoperative portal vein embolization.', K, 'gezien_archief', 'klein (28 PVE tegen 30 controles), snellere tumorgroei en 3-jaarsoverleving 26% tegen 77% na PVE, verschil waarschijnlijk deels door selectie; ongunstige boodschap staat op de pagina (lim: Fischer, Pommier) en de recidiefvraag is gepoold in Giglio et al. 2016'),
    ('10.1097/sla.0b013e31815ed693', '18376189', 'Combined portal vein embolization and neoadjuvant chemotherapy as a treatment strategy for resectable hepatic colorectal metastases.', K, 'gezien_archief', 'historisch (1999 tot 2004), ongecorrigeerd (71 tegen 100): groei 22% tegen 26% met en zonder chemotherapie, kortere opname na PVE (p=0,03) zonder getallen per arm in het abstract'),
    ('10.1053/jhep.2001.26513', None, 'Proliferative activity of intrahepatic colorectal metastases after preoperative hemihepatic portal vein embolization.', K, 'gezien_archief', 'historisch en klein (18 tegen 29): tumorvolume +20,8% na PVE, slechtere ziektevrije overleving (p=0,004); boodschap staat al in lim, recidief gepoold in Giglio et al. 2016'),
    ('10.1097/00000658-200004000-00005', None, 'Resection of nonresectable liver metastases from colorectal cancer after percutaneous portal vein embolization.', K, 'gezien_archief', 'historisch (30 PVE tegen 88): resectie na PVE 63%, overleving gelijk; nieuwere meta-analyses (Huang, Giglio) op de pagina'),
    ('10.1097/00000658-200011000-00008', None, 'Percutaneous portal vein embolization increases the feasibility and safety of major liver resection for hepatocellular carcinoma in injured liver.', K, 'gezien_archief', 'historisch en klein (10 PVE tegen 19) bij HCC; Charalel (636) en Beppu (148 paren) op de pagina'),
    ('10.1007/bf01655244', None, 'Preoperative portal vein embolization for hepatocellular carcinoma', K, 'wacht_op_index', 'abstract ontbreekt (historische eerste serie, 1986)'),
    ('10.1245/s10434-017-5800-z', '28188502', 'Efficacy of Preoperative Portal Vein Embolization Among Patients with Hepatocellular Carcinoma, Biliary Tract Cancer, and Colorectal Liver Metastases: A Comparative Study Based on Single-Center Experience of 319 Cases.', K, 'gezien_archief', 'één centrum, 319 patiënten: resectie 80%, levergerelateerde 90-dagensterfte 0%, meer uitval bij galweg- en colorectale tumoren (OR 2,75); bevestigt Huang et al. op de pagina'),
    ('10.1259/bjr/29855825', None, 'Portal vein embolisation prior to hepatic resection for colorectal liver metastases and the effects of periprocedure chemotherapy.', K, 'wacht_op_index', 'abstract ontbreekt (kleine serie, 2006)'),
]
for doi, pmid, titel, kaart, besluit, reden in KAND:
    gz(doi, titel, besluit, reden, 'kandidaten', kaart=kaart, pmid=pmid)

# archief niveau B: vergelijkende studies en grootste cohorten
ARCHIEF = [
    ('10.1016/j.jvir.2025.08.033', '40902881', 'Simultaneous Portal and Hepatic Vein Embolization versus Portal Vein Embolization Only in Patients with Hepatocellular Carcinoma: A Retrospective Review of Safety and Effectiveness.', K, 'opgenomen', 'retrospectief, 97 HCC na TACE: dubbele embolisatie tegen PVE resectie 95,2% tegen 76,5%; eerste HCC-vergelijking op de pagina; latest, vgl_sam hcc'),
    ('10.1016/j.surg.2020.12.012', '33648768', 'A comparative study of portal vein embolization versus radiation lobectomy with Yttrium-90 micropheres in preparation for liver resection for initially unresectable hepatocellular carcinoma.', K, 'opgenomen', 'retrospectief, 73 PVE tegen 22 radio-embolisatie bij HCC: meer groei na radio-embolisatie (63% tegen 36%), vaker resectie na PVE (85% tegen 64%); spreekt Garlipp tegen, vgl_sam pve|tare'),
    ('10.1093/bjs/znaf198', '40982475', 'Oncological safety of portal vein embolization without prior tumour clearance in the future liver remnant followed by one-stage hepatectomy for bilateral colorectal liver metastases.', K, 'opgenomen', 'retrospectief, 302 bilaterale CRLM: geen resectie 11% (PVE-OSH), 21% (TSH-PVE), 4% (ALPPS); ALPPS meer recidief in de lever (HR 1,64); vgl_sam crlm'),
    ('10.1016/j.surg.2017.12.027', '29502872', 'Natural history of portal vein embolization before liver resection: a 23-year analysis of intention-to-treat results.', K, 'opgenomen', 'grootste intention-to-treatcohort (431): slechts 66% gereseceerd, ongunstiger dan Huang (76%); latest en lim'),
    ('10.1371/journal.pone.0307937', '40053536', 'Negative impact of chemotherapy on kinetic growth rate of the future liver remnant if applied following PVE or ALPPS.', K, 'opgenomen', 'retrospectief, 172 (82 PVE): chemotherapie na PVE verlaagt de groeisnelheid (0,025 naar 0,011 per week; p=0,005), tegenstrijdig met Fischer 2013 op de pagina; latest'),
    ('10.1016/j.hpb.2025.02.017', '40350358', 'First results from the international registry on liver venous deprivation (EuroLVD).', K, 'gezien_archief', 'eenarmig register (216): groeisnelheid 3,4% per week, 56 uitvallers; geen PVE-arm, DRAGON 1 en de vergelijkende meta-analyses op de pagina dekken LVD'),
    ('10.1097/js9.0000000000001811', '38869986', 'Evaluation of two-stage hepatectomy using portal vein embolization for colorectal liver metastasis: a retrospective nationwide cohort survey in Japan.', K, 'gezien_archief', 'slechts 53 tweetrapspatiënten met PVE uit een landelijke database, geen vergelijking'),
    ('10.1007/s00261-021-03048-1', '33779787', 'Radioembolization versus portal vein embolization for contralateral liver lobe hypertrophy: effect of cirrhosis.', K, 'gezien_archief', 'klein (49 PVE, 24 palliatieve radio-embolisatie): groei 25,3% tegen 7,4%; radio-embolisatie niet ter voorbereiding op resectie; Garlipp en Bekki op de pagina'),
    ('10.1007/s11605-022-05551-2', '36509901', 'Liver Venous Deprivation Versus Portal Vein Embolization Before Major Hepatectomy for Colorectal Liver Metastases: A Retrospective Comparison of Short- and Medium-Term Outcomes.', K, 'gezien_archief', 'klein (17 LVD, 16 PVE), geen verschil in overleving; meta-analyses van Bell en Che op de pagina'),
    ('10.1097/sla.0000000000003905', '32675481', 'Radiological Simultaneous Portohepatic Vein Embolization (RASPE) Before Major Hepatectomy: A Better Way to Optimize Liver Hypertrophy Compared to Portal Vein Embolization.', K, 'gezien_archief', 'gematcht, 73 patiënten: groei 61,18% tegen 28,98%, leverfalen 0 tegen 7; de meta-analyses van Bell (8 studies) en Che (13 studies) op de pagina vatten LVD tegen PVE samen'),
    ('10.1016/j.surg.2019.12.006', '32014304', 'Liver venous deprivation compared to portal vein embolization to induce hypertrophy of the future liver remnant before major hepatectomy: A single center experience.', K, 'gezien_archief', 'klein (21 LVD tegen 39 historische PVE); meta-analyses op de pagina'),
    ('10.21037/hbsn.2019.07.06', '31489302', 'Perioperative impact of liver venous deprivation compared with portal venous embolization in patients undergoing right hepatectomy: preliminary results from the pioneer center.', K, 'gezien_archief', 'klein (16 PVE, 13 LVD), geen verschil; meta-analyses op de pagina'),
    ('10.1007/s00270-018-2075-0', '30238334', 'Preoperative Portal Vein Embolization Alone with Biliary Drainage Compared to a Combination of Simultaneous Portal Vein, Right Hepatic Vein Embolization and Biliary Drainage in Klatskin Tumor.', K, 'afgewezen', 'zwak bewijs: 6 tegen 6 patiënten'),
    ('10.1016/j.hbpd.2020.04.008', '32414576', 'Sequential transcatheter arterial chemoembolization and portal vein embolization before right hemihepatectomy in patients with hepatocellular carcinoma.', K, 'gezien_archief', 'één chirurg, 1993 tot 2017, vier groepen (205): groei 17,46% tegen 12,14% met TACE vooraf; overleving zonder getallen in het abstract; Liao-meta-analyse op de pagina'),
    ('10.1002/bjs.9317', '24227364', 'Portal vein embolization improves rate of resection of extensive colorectal liver metastases without worsening survival.', K, 'gezien_archief', 'MD Anderson (265): curatieve resectie 62,6% na PVE, gelijke overleving als zonder PVE; Giglio-meta-analyse en Huang op de pagina dragen dezelfde boodschap'),
    ('10.1002/bjs.6756', '20087967', 'Impact of portal vein embolization on long-term survival of patients with primarily unresectable colorectal liver metastases.', K, 'gezien_archief', 'historisch en ongecorrigeerd (67 tegen 297): morbiditeit 55% tegen 41,1%, 3-jaarsoverleving 44% tegen 61,0%, met meer en bilobaire metastasen na PVE (selectie); in Giglio-meta-analyse gepoold'),
    ('10.1007/s11605-013-2369-0', '24129824', 'Safety and efficacy of portal vein embolization before planned major or extended hepatectomy: an institutional experience of 358 patients.', K, 'gezien_archief', 'één centrum (358): complicaties 3,9%, resectie 67,0%; bevestigt van Lienden en Huang'),
    ('10.1159/000335718', '22441616', 'Portal vein embolization before extended hepatectomy for biliary cancer: current technique and review of 494 consecutive embolizations.', K, 'gezien_archief', 'grootste galwegserie (494): ingrijpende complicaties 0,6%, geen resectie 24,7% (galblaas 43,2%); Higuchi (3033) en Olthof op de pagina dekken perihilair cholangiocarcinoom'),
    ('10.1016/j.surg.2025.109345', '40157125', 'Postoperative hepatic insufficiency despite preoperative portal vein embolization: Not just about the volumetrics.', K, 'gezien_archief', '6 centra (164): leverinsufficiëntie 12% ondanks PVE, vooral bij galwegtumoren en cholangitis; kandidaat voor pcca bij een volgende herziening'),
    ('10.1016/j.jvir.2018.01.780', '29735260', 'Analysis of Preoperative Portal Vein Embolization Outcomes in Patients with Hepatocellular Carcinoma: A Single-Center Experience.', K, 'gezien_archief', 'één centrum (82 HCC): resectie 84,1%, majeure bijwerkingen 11%; Charalel-meta-analyse op de pagina'),
    ('10.1148/radiol.2342031996', '15591428', 'Preoperative percutaneous portal vein embolization: evaluation of adverse events in 188 patients.', K, 'gezien_archief', 'historisch (188): bijwerkingen 12,8%, leverfalen na PVE vaker bij cirrose (5 van 30 tegen 1 van 157); van Lienden dekt veiligheid'),
    ('10.1007/s00268-014-2513-3', '24748319', 'ALPPS offers a better chance of complete resection in patients with primarily unresectable liver tumors compared with conventional-staged hepatectomies: results of a multicenter analysis.', K, 'gezien_archief', 'retrospectief (48 ALPPS tegen 83 PVE/PVL): complete resectie 83% tegen 66%, 90-dagensterfte 15% tegen 6%; LIGRO-RCT op de pagina'),
    ('10.1007/s11605-019-04145-9', '30820795', 'Two-Stage Hepatectomy and ALPPS for Advanced Bilateral Liver Metastases: a Tailored Approach Balancing Risk and Outcome.', K, 'gezien_archief', 'te klein voor vergelijking (50 tweetraps tegen 8 ALPPS)'),
    ('10.21037/hbsn.2019.10.36', '33575285', 'How should liver hypertrophy be stimulated? A comparison of upfront associating liver partition and portal vein ligation for staged hepatectomy (ALPPS) and portal vein embolization (PVE) with rescue possibility.', K, 'gezien_archief', 'Scandinavisch (189): geslaagde resectie 84,5% tegen 73,3% (p=0,080); LIGRO-RCT uit dezelfde groep op de pagina'),
    ('10.1007/s00270-021-03014-w', '34907454', 'Portal Vein Embolization Using N-Butyl Cyanoacrylate-Glue: What Impact Does a Central Vascular Plug Have?', K, 'gezien_archief', 'techniekdetail (115): plug plus NBCA mate van hypertrofie 13,6% tegen 10,5%, resectie niet verschillend'),
    ('10.1007/s00270-013-0810-0', '24310828', 'Improved hypertrophy of future remnant liver after portal vein embolization with plugs, coils and particles.', K, 'gezien_archief', 'techniekdetail (75): partikels plus plug of coils 53,3% tegen 30,9%; BestFLR (RCT) op de pagina'),
    ('10.1016/j.gassur.2025.102036', '40222551', 'Synchronous portal vein embolization of terminal branches with transcatheter arterial chemoembolization before planned major hepatectomy for hepatitis B virus-related hepatocellular carcinoma: a single-center retrospective cohort study.', K, 'gezien_archief', 'technische variant binnen TACE plus PVE (62 tegen 53), één centrum; kandidaat bij uitbreiding van de HCC-groep'),
    ('10.1007/s13193-025-02202-1', '41283093', 'Role of Portal Vein Embolization Alone in Surgical Management of Locally Advanced Gall Bladder Cancer (PROVE-GBC): A Prospective Clinical Trial.', K, 'gezien_archief', 'klein (35) en ongunstig: slechts 5 geopereerd door progressie; galblaascarcinoom, zelfde boodschap als Ebata 2012 (uitval 43,2%)'),
    ('10.1245/s10434-020-09459-6', '33393036', 'Two-Stage Hepatectomy for Bilateral Colorectal Liver Metastases: A Multi-institutional Analysis.', K, 'gezien_archief', 'tweetrapsserie (196), geen vergelijking van PVE'),
    ('10.1245/s10434-024-16628-4', '39633168', 'Time to Surgery Does Not Affect the Survival Outcome in Patients with Perihilar Cholangiocarcinoma.', K, 'afgewezen', 'buiten de vraag: tijd tot operatie bij perihilair cholangiocarcinoom, PVE alleen als kenmerk'),
]
for doi, pmid, titel, kaart, besluit, reden in ARCHIEF:
    gz(doi, titel, besluit, reden, 'archief', kaart=kaart, pmid=pmid)

# nieuw.json: alle open items met pve in kaarten
NIEUW = [
    ('10.1016/j.hpb.2026.08.486', None, K, 'wacht_op_index', 'congresabstract (HPB 2026, supplement) zonder tekst in de bestanden; titel en type wijzen op een presentatie van opzet en voortgang van de lopende DRAGON 2 en DRAGON-PLC, niet op resultaten (DRAGON 2 nog wervend volgens het register, DRAGON-PLC tot 2032); beide staan al in ongoing'),
    ('10.3389/fsurg.2026.1979361', '42952979', K, 'afgewezen', 'zwak bewijs: narratieve mini-review zonder pooling; referenties niet opgehaald (OpenAlex geblokkeerd)'),
    ('10.1016/j.critrevonc.2026.105404', '42235901', None, 'afgewezen', 'zwak bewijs: narratieve review over conversietherapie bij HCC'),
    ('10.1016/j.ijrobp.2025.12.019', '41448501', None, 'afgewezen', 'buiten de vraag: hypertrofie na TACE, SBRT en immunotherapie (33 patiënten), geen PVE'),
    ('10.1177/00031348261504348', '42970403', None, 'afgewezen', 'zwak bewijs: narratieve review colorectale levermetastasen'),
    ('10.21037/tgh-2025-151', '42291162', K, 'afgewezen', 'zwak bewijs: narratieve review over FLR-vergroting, geen eigen getallen; referenties niet opgehaald (OpenAlex geblokkeerd)'),
    ('10.3390/cancers18223666', '43088194', None, 'afgewezen', 'zwak bewijs: narratieve review met beslisalgoritme'),
    ('10.1097/rct.0000000000001838', '41622645', None, 'afgewezen', 'diermodel (varkens)'),
    ('10.1016/j.amjsurg.2026.117054', '42184577', None, 'afgewezen', 'zwak bewijs: narratieve review colorectale levermetastasen'),
    ('10.1016/j.hpb.2025.12.006', '41419351', K, 'afgewezen', 'dubbel: zelfde cohort (127 PVE met eentrapshepatectomie, 61 tweetraps met PVE, 2013 tot 2021) als Reese et al., Br J Surg 2025, dat is opgenomen; alleen hypertrofie, geen verschil'),
    ('10.1016/j.jvir.2026.108187', None, K, 'wacht_op_index', 'abstract ontbreekt (congresabstract SIR 2026, voorspelling van groei na LVD)'),
    ('10.1245/s10434-026-19107-0', '41586975', None, 'afgewezen', 'geen getallen: auteursreflectie bij een artikel over chemotherapie en groei na PVE bij galwegkanker'),
    ('10.1245/s10434-026-19170-7', '41649781', None, 'afgewezen', 'geen getallen: visual abstract; het onderliggende artikel (gemcitabine en cisplatine, galwegkanker) staat niet in de bestanden'),
    ('10.4329/wjr.121348', '42534200', None, 'afgewezen', 'zwak bewijs: 7 patiënten, PVE om een shunt te sluiten vóór radio-embolisatie (andere indicatie)'),
    ('10.1016/j.jvir.2026.108543', '41577005', None, 'afgewezen', 'zwak bewijs: eenarmig, 28 patiënten radiation lobectomy; Charalel en Bekki op de pagina; eventueel voor hcc-tare'),
    ('10.7759/cureus.103716', '41859573', None, 'afgewezen', 'case report'),
    ('10.7759/cureus.98786', '41523495', K, 'afgewezen', 'zwak bewijs: 15 patiënten; Reese et al. 2025 (302) op de pagina beantwoordt dezelfde vraag'),
    ('10.1245/s10434-026-21082-5', '43197110', None, 'afgewezen', 'case report (video)'),
    ('10.1016/j.ejso.2025.110580', None, K, 'wacht_op_index', 'abstract ontbreekt (congresabstract PVE/HVE tegen ALPPS)'),
    ('10.1016/j.ejso.2025.110907', None, None, 'wacht_op_index', 'abstract ontbreekt (congresabstract, liver-first met dubbele-vene-embolisatie en HIPEC)'),
    ('10.3389/ti.2026.17124', '42787239', None, 'afgewezen', 'buiten IR: auxiliaire levertransplantatie, case'),
    ('10.1007/s00384-026-05157-z', '42301506', K, 'afgewezen', 'zwak bewijs: PVE of ligatie als secundaire risicofactor voor sinusoïdaal letsel (OR 2,819; p=0,046) in 108 patiënten, zonder correctie voor meerdere toetsen; signaal, geen opname'),
    ('10.1186/s12957-026-04415-2', '42169020', None, 'afgewezen', 'case report'),
    ('10.1148/ryai.250808', '42089796', None, 'afgewezen', 'geen klinische uitkomst: segmentatiemodel voor volumetrie'),
    ('10.4103/jmas.jmas_287_25', '41968925', None, 'afgewezen', 'zwak bewijs: 6 patiënten laparoscopische ALPPS'),
    ('10.1016/j.hpb.2026.08.495', None, K, 'wacht_op_index', 'abstract ontbreekt (congresabstract PVE tegen radiation lobectomy bij CRLM)'),
    ('10.1016/j.hpb.2026.08.719', None, None, 'wacht_op_index', 'abstract ontbreekt (congresabstract hypertrofie na radio-embolisatie)'),
    ('10.1016/j.hpb.2026.08.343', None, None, 'wacht_op_index', 'abstract ontbreekt (congresabstract radio-embolisatie vóór rechter hepatectomie bij HCC)'),
    ('10.3390/cancers18233820', '43173870', None, 'afgewezen', 'zwak bewijs: narratieve review radio-embolisatie (hcc-tare)'),
    ('10.1002/ccr3.73835', '42991565', None, 'afgewezen', 'case report'),
    ('10.3389/fsurg.2026.1830529', '42488766', None, 'afgewezen', 'case report'),
    ('10.3389/fsurg.2026.1674944', '41960211', None, 'afgewezen', 'case report (drie patiënten)'),
    ('10.1002/ccr3.71848', '41550392', None, 'afgewezen', 'case report'),
    ('10.1136/bcr-2025-266715', '41453771', None, 'afgewezen', 'case report'),
    ('10.2147/jhc.s587591', '41809560', None, 'afgewezen', 'case report'),
]
for doi, pmid, kaart, besluit, reden in NIEUW:
    titel = NT.get(doi.lower())
    if not titel:
        print('NIET GEVONDEN in nieuw.json:', doi)
        continue
    gz(doi, titel, besluit, reden, 'nieuw', kaart=kaart, pmid=pmid)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('00d02fdcd4', "2335 en 76% komen uit Huang et al. (J Cancer 2021, 10.7150/jca.50371; abstract in data/archief/screening/2021.json): '26 studies including 2335 patients', 'Total 1782 patients (76%) underwent a subsequent liver resection'. De regel noemt Huang bij naam; de taak koppelde de getallen aan Charalel et al."),
    ('9c74f17a85', "37,9% staat in het abstract van van Lienden et al. (Cardiovasc Intervent Radiol 2013, 10.1007/s00270-012-0440-y): 'The mean hypertrophy rate of the FRL after PVE was 37.9 ± 0.1 %'. De taak koppelde het getal aan BestFLR."),
    ('6f3e147acc', "2,8% en 6,1% staan in het abstract van van Lienden et al. (10.1007/s00270-012-0440-y): 'In 51 patients (2.8 %), the hypertrophy response was insufficient', 'In 6.1 %, resection was cancelled because of local tumor progression'. De taak koppelde ze aan Shindoh et al."),
    ('1397548536', "Alle getallen staan in het abstract van DRAGON 1 (Lancet Reg Health Eur 2025, 10.1016/j.lanepe.2025.101284): '102 patients were included from 43 centers', 'Resection was completed in 86 patients (86/96 = 90%)', '(19/86 = 22%)'. De regel noemt DRAGON 1; de taak koppelde hem aan DRAGON 0."),
    ('34a8dd2c08', "71 staat als woord in het abstract (Can et al., 10.1186/s42155-025-00537-y): 'Seventy-one patients underwent selective segmental embolization'. 25,3% staat niet in het abstract en is uit de samenvatting gehaald (artikel niet opgehaald)."),
    ('bbade1856f', "3,5 en 2,5 per week (kinetische groeisnelheid) staan niet in het abstract van DRAGON 0 (10.1093/bjs/znae087) en zijn uit de samenvatting gehaald (volledige tekst niet opgehaald)."),
    ('68bf7a0bb2', "Alle getallen staan in het abstract van Fotiadou et al. (10.1016/j.hpb.2026.04.464), in de notatie '95%CI = 1.23,1.99', '95%CI = 1.75,2.22', '95%CI = 3.24,58.57', '95%CI = 0.21,0.93'; de samenvatting schrijft ze als bereik."),
    ('30de974351', "In het abstract van Fischer et al. (10.1001/jamasurg.2013.2126): 'Two hundred eight tumors were measured in 64 patients' en '(18.9%, P = .03)'."),
    ('342f830550', "Kandidaat opgenomen: Shindoh et al., J Am Coll Surg 2013 (10.1016/j.jamcollsurg.2012.10.018), abstract in data/archief/screening/2013.json; in latest en als bron bij crit (grens van 2% per week)."),
    ('0321399409', "Afgewezen (gezien.json): narratieve mini-review zonder pooling; referenties niet nagelopen omdat OpenAlex geblokkeerd was."),
    ('d7319afa3d', "Afgewezen (gezien.json): narratieve review over conversietherapie bij HCC, geen PVE-uitkomsten."),
    ('6f94d5e2d1', "Afgewezen (gezien.json): hypertrofie na TACE, SBRT en immunotherapie (START-FIT, 33 patiënten), geen PVE."),
    ('fa2fde7e78', "Afgewezen (gezien.json): narratieve review colorectale levermetastasen."),
    ('f468f95249', "Afgewezen (gezien.json): narratieve review (geen gerandomiseerde studie of meta-analyse, ondanks de taakomschrijving)."),
    ('7084310c2c', "Afgewezen (gezien.json): narratieve review met beslisalgoritme."),
    ('c5cc825b48', "In gezien.json als wacht_op_index: congresabstract in HPB 2026 zonder tekst in de bestanden; titel en type wijzen op opzet en voortgang van de lopende DRAGON 2 en DRAGON-PLC, niet op resultaten. Beide trials staan al in ongoing; geen wijziging."),
    ('31d7fdbddd', "belasting.json pve: herhaalbaar 'ja' ingevuld (EMBORES, 10.1016/j.eclinm.2026.104262: 'Five patients required repeat embolization using a permanent agent'). Opname, verdoving en herstel bewust leeg: geen abstract van een bron op de pagina noemt ze letterlijk (de CIRSE-standaard heeft geen abstract in de bestanden)."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['herhaalbaar'].get('waarde'):
    bk['herhaalbaar'] = {"waarde": "ja",
                         "toelichting": "\"Five patients required repeat embolization using a permanent agent because of insufficient hypertrophy\" (EMBORES, na tijdelijke PVE met gelatine)",
                         "bron": "https://doi.org/10.1016/j.eclinm.2026.104262"}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u in (SHI, THA, BEK, REE, ALV, WEL):
    u = norm(u)
    if u not in P['pubs']:
        P['pubs'][u] = {"geen": True, "door": door}
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, kw, r in [
    (norm(THA), ["lvd", "pve"], "ongecorrigeerd", "dubbele-vene-embolisatie tegenover PVE bij HCC na TACE, retrospectief"),
    (norm(BEK), ["pve", "tare"], "ongecorrigeerd", "PVE tegenover radiation lobectomy met yttrium-90 bij HCC, retrospectief"),
    (norm(REE), ["pve", "chirurgie"], "ongecorrigeerd", "PVE-strategieën (eentraps na PVE, tweetraps met PVE) tegenover ALPPS bij bilaterale CRLM, retrospectief"),
    (norm(WEL), ["pve+systemisch", "pve"], "ongecorrigeerd", "chemotherapie tijdens de groeifase tegenover geen chemotherapie na PVE of ALPPS"),
    (norm(SHI), [], None, "voorspellende waarde van de groeisnelheid, geen vergelijking tussen behandelingen"),
    (norm(ALV), [], None, "eenarmig intention-to-treatcohort na PVE"),
    ('doi.org/10.1097/md.0000000000048457', [], None, "ouderen tegenover jongeren, beiden PVE; automatisch ten onrechte pve+chirurgie tegenover pve"),
]:
    if u not in V['pubs']:
        e = {"vs": vs}
        if kw:
            e["kwaliteit"] = kw
        e.update({"reden": r, "door": "handmatig " + DATUM})
        V['pubs'][u] = e
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
