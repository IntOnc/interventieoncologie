#!/usr/bin/env python3
# Kaartenronde 2026-12-25 (zuinig), pagina net-embolisatie (embolisatie bij NET-levermetastasen).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
# Zet NIET 'bijgewerkt', nagelopen.json of status.json (dat doet de hoofdronde).
#
# Bronnen van getallen (letterlijk in de abstracts in het repo: data/archief/screening/JJJJ.json,
# data/bronnen/nieuw.json of data/bronnen/abstracts.json):
# - Meloche-Dumas et al., Ann Surg Oncol 2025 (10.1245/s10434-025-18287-5): 1054 patiënten, 1224 embolisaties, 502 resecties,
#   opname mediaan 1 dag (IQR 1-4) tegen 7 dagen (IQR 5-9), majeure morbiditeit 10% tegen 22,5%, sterfte 40 (3,3%) tegen 11 (2,2%).
# - Guiu et al., J Hepatol 2012 (10.1016/j.jhep.2011.09.012): 120 NET, 88 HCC, 684 scans, 17,2% (82/476) sessies, 30,8% (64/208),
#   DEB-TACE OR 6,63; biloom/infarct DEB OR 9,78 (p=0,002), NET OR 8,13 (p=0,04).
# - Makary et al., Acad Radiol 2023 (10.1016/j.acra.2023.03.042): 287 patiënten, CR 20,9%, PR 46,3%, majeur 2,4%, OS 80,1/49,1/12,3%.
# - Bhagat et al., CVIR 2013 (10.1007/s00270-012-0424-y): 13 patiënten, 5,9 cm, ORR 78%, bilomen 7 (54%).
# - Osborne et al., Ann Surg Oncol 2006 (10.1245/aso.2006.03.071): 120 (59 embolisatie, 61 cytoreductie), 24 tegen 43 maanden (p<.001).
# - Tomozawa et al., JVIR 2018 (10.1016/j.jvir.2018.02.002): 93 patiënten, 15 van 52 cirrose-achtig beeld en portale hypertensie.
# - Currie et al., JVIR 2020 (10.1016/j.jvir.2020.05.019): 63 TACE, 28 TARE; 22% tegen 29%; graad 4-5 6% tegen 27% (P=.06);
#   intrahepatische progressie 75% tegen 43% (P=.005).
# - Vuong et al., Endocr Relat Cancer 2026 (10.1530/erc-26-0128): 27 patiënten, 69 procedures, cardiale complicaties 2 (7%).
# - JTO Clin Res Rep 2026 (10.1016/j.jtocrr.2026.100989, al op de pagina): LTPFS 30,57 tegen 13,9 maanden (p=0,01), OS 43,5 tegen 40,6.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-25'
K = 'net-embolisatie'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    # Behoud de opmaak van het bestaande bestand: indent=1 en (indien aanwezig) een slot-newline.
    eind = True
    if os.path.exists(p):
        with open(p, 'rb') as f:
            f.seek(-1, 2)
            eind = f.read(1) == b'\n'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        if eind:
            f.write('\n')


def schrijf_content(p, o):
    # content.json staat in deze kloon met indent=1 opgeslagen (zie publiceren.md, stap 2); behoud dat.
    with open(p, encoding='utf-8') as f:
        ruw = f.read(200)
    compact = not ruw.startswith('{\n')
    with open(p, 'w', encoding='utf-8') as f:
        if compact:
            json.dump(o, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(o, f, ensure_ascii=False, indent=1)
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


def vervang_tekst(obj, sleutel, oud, nieuw_):
    # vervang een deelstring binnen een veld (idempotent)
    s = obj.get(sleutel, '')
    if nieuw_ in s and oud not in s:
        return True
    if oud in s:
        obj[sleutel] = s.replace(oud, nieuw_)
        return True
    print('NIET GEVONDEN:', sleutel, oud[:90])
    return False


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    raise KeyError(gid)


def zet_sleutels(obj, volgorde):
    # zet de sleutels van een dict in een vaste volgorde (voor een nieuw toegevoegd veld)
    oud = dict(obj)
    obj.clear()
    for k in volgorde:
        if k in oud:
            obj[k] = oud[k]
    for k in oud:
        if k not in obj:
            obj[k] = oud[k]


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
MEL = 'https://doi.org/10.1245/s10434-025-18287-5'
GUI = 'https://doi.org/10.1016/j.jhep.2011.09.012'
MAK = 'https://doi.org/10.1016/j.acra.2023.03.042'
BHA = 'https://doi.org/10.1007/s00270-012-0424-y'
OSB = 'https://doi.org/10.1245/aso.2006.03.071'
TOM = 'https://doi.org/10.1016/j.jvir.2018.02.002'
CUR = 'https://doi.org/10.1016/j.jvir.2020.05.019'
VUO = 'https://doi.org/10.1530/erc-26-0128'
JTO = 'https://doi.org/10.1016/j.jtocrr.2026.100989'

nieuw = [
    (
        ["Contemporary Short-Term Outcomes of Liver-Directed Therapy for Neuroendocrine Tumor Liver Metastases",
         "Annals of Surgical Oncology · 2025", MEL,
         "<b>Opzet:</b> retrospectief populatiecohort (2000 tot 2019) van patiënten met gemetastaseerde NET die een leverembolisatie of een leverresectie ondergingen: 1054 patiënten met 1224 embolisaties en 502 resecties; uitkomsten waren 30-daagse majeure morbiditeit (Clavien-Dindo graad 3 tot 5) en sterfte. <b>Resultaten:</b> mediane opnameduur 1 dag (interkwartielafstand 1 tot 4) na embolisatie tegen 7 dagen (5 tot 9) na resectie; majeure morbiditeit na 10% van de embolisaties, waaronder 40 sterfgevallen (3,3%), tegen 22,5% na resectie, waaronder 11 sterfgevallen (2,2%); na resectie ging een leeftijd boven 70 jaar samen met meer majeure morbiditeit (OR 2,08). <b>Betekenis:</b> grote, recente cijfers over de korte termijn: korte opname na embolisatie, met een sterfte die volgens de auteurs vergelijkbaar is met die na resectie. De twee groepen bestaan uit verschillende patiënten en zijn niet tegen elkaar gecorrigeerd.",
         202501, "Meloche-Dumas et al.", {"d": "retro", "n": 1054, "mc": 1, "cmp": 1, "t": "B"}],
        ["Contemporary Short-Term Outcomes of Liver-Directed Therapy for Neuroendocrine Tumor Liver Metastases",
         "Annals of Surgical Oncology · 2025", MEL,
         "<b>Design:</b> retrospective population-based cohort (2000 to 2019) of patients with metastatic NET undergoing liver embolisation or liver resection: 1054 patients with 1224 embolisations and 502 resections; outcomes were 30-day major morbidity (Clavien-Dindo grade 3 to 5) and mortality. <b>Results:</b> median length of stay 1 day (interquartile range 1 to 4) after embolisation versus 7 days (5 to 9) after resection; major morbidity after 10% of embolisations, including 40 deaths (3.3%), versus 22.5% after resection, including 11 deaths (2.2%); after resection, age over 70 years was associated with more major morbidity (OR 2.08). <b>Significance:</b> large, recent short-term data: a short stay after embolisation, with mortality that the authors consider comparable with that after resection. The two groups consist of different patients and were not adjusted against each other.",
         202501, "Meloche-Dumas et al.", {"d": "retro", "n": 1054, "mc": 1, "cmp": 1, "t": "B"}],
    ),
    (
        ["Liver/biliary injuries following chemoembolisation of endocrine tumours and hepatocellular carcinoma: lipiodol vs. drug-eluting beads",
         "Journal of Hepatology · 2012", GUI,
         "<b>Opzet:</b> analyse van 684 CT- en MRI-scans bij opeenvolgende patiënten die chemo-embolisatie kregen voor een goed gedifferentieerde gemetastaseerde NET (120) of een HCC (88), met lipiodol of met drug-eluting beads (DEB-TACE); lever- en galwegschade ingedeeld als gedilateerde galweg, vernauwing of trombose van de vena portae en biloom of leverinfarct. <b>Resultaten:</b> lever- of galwegschade na 17,2% van de sessies (82 van 476), bij 30,8% van de patiënten (64 van 208); onafhankelijk geassocieerd met DEB-TACE (OR 6,63; p<0,001), ongeacht het tumortype; biloom of leverinfarct hing samen met DEB-TACE (OR 9,78; p=0,002) en met NET (OR 8,13; p=0,04) en werd conservatief behandeld. <b>Betekenis:</b> verklaart waarom DEB-TACE in de niet-cirrotische lever van NET-patiënten meer galwegschade geeft; de auteurs adviseren voorzichtigheid met DEB-TACE in de niet-cirrotische lever. Retrospectief, met schade op beeldvorming als eindpunt.",
         201201, "Guiu et al.", {"d": "retro", "n": 208, "cmp": 1, "t": "A"}],
        ["Liver/biliary injuries following chemoembolisation of endocrine tumours and hepatocellular carcinoma: lipiodol vs. drug-eluting beads",
         "Journal of Hepatology · 2012", GUI,
         "<b>Design:</b> analysis of 684 CT and MRI scans in consecutive patients undergoing chemoembolisation for a well-differentiated metastatic NET (120) or HCC (88), with lipiodol or with drug-eluting beads (DEB-TACE); liver and biliary injuries classified as dilated bile duct, portal vein narrowing or thrombosis, and biloma or liver infarct. <b>Results:</b> liver or biliary injury after 17.2% of sessions (82 of 476), in 30.8% of patients (64 of 208); independently associated with DEB-TACE (OR 6.63; p<0.001), irrespective of tumour type; biloma or liver infarct was associated with DEB-TACE (OR 9.78; p=0.002) and with NET (OR 8.13; p=0.04) and was managed conservatively. <b>Significance:</b> explains why DEB-TACE causes more biliary injury in the non-cirrhotic liver of NET patients; the authors advise caution with DEB-TACE in the non-cirrhotic liver. Retrospective, with imaging injury as the endpoint.",
         201201, "Guiu et al.", {"d": "retro", "n": 208, "cmp": 1, "t": "A"}],
    ),
    (
        ["Clinical Outcomes of DEB-TACE in Hepatic Metastatic Neuroendocrine Tumors: A 5-Year Single-Institutional Experience",
         "Academic Radiology · 2023", MAK,
         "<b>Opzet:</b> retrospectief cohort uit één centrum (2014 tot 2019) van 287 opeenvolgende patiënten met NET-levermetastasen behandeld met DEB-TACE; bilobaire ziekte bij 90,2%, grootste tumor gemiddeld 4,9 cm. <b>Resultaten:</b> na een maand complete respons (mRECIST) bij 20,9% en partiële respons bij 46,3%; majeure complicaties 2,4%; totale overleving 80,1% na 1 jaar, 49,1% na 3 jaar en 12,3% na 5 jaar; gemiddelde progressievrije overleving 14,4 maanden. <b>Betekenis:</b> de grootste DEB-TACE-serie bij NET, met weinig majeure complicaties, in contrast met de gesloten DEB-TACE-arm in RETNET. Respons en complicaties zijn na een maand gemeten; late galwegschade kan daardoor buiten beeld zijn gebleven.",
         202301, "Makary et al.", {"d": "retro", "n": 287, "mc": 0, "t": "C"}],
        ["Clinical Outcomes of DEB-TACE in Hepatic Metastatic Neuroendocrine Tumors: A 5-Year Single-Institutional Experience",
         "Academic Radiology · 2023", MAK,
         "<b>Design:</b> single-centre retrospective cohort (2014 to 2019) of 287 consecutive patients with NET liver metastases treated with DEB-TACE; bilobar disease in 90.2%, largest tumour a mean of 4.9 cm. <b>Results:</b> at one month complete response (mRECIST) in 20.9% and partial response in 46.3%; major complications 2.4%; overall survival 80.1% at 1 year, 49.1% at 3 years and 12.3% at 5 years; mean progression-free survival 14.4 months. <b>Significance:</b> the largest DEB-TACE series in NET, with few major complications, in contrast to the closed DEB-TACE arm of RETNET. Response and complications were measured at one month, so late biliary injury may have been missed.",
         202301, "Makary et al.", {"d": "retro", "n": 287, "mc": 0, "t": "C"}],
    ),
    (
        ["Phase II study of chemoembolization with drug-eluting beads in patients with hepatic neuroendocrine metastases: high incidence of biliary injury",
         "CardioVascular and Interventional Radiology · 2013", BHA,
         "<b>Opzet:</b> tussentijdse veiligheidsanalyse van een fase 2-studie met DEB-TACE (doxorubicine-beads van 100 tot 300 μm) bij 13 patiënten met NET-levermetastasen; tumorlast 4 tot 75%, doellaesie gemiddeld 5,9 cm. <b>Resultaten:</b> technisch succes bij alle 13; na een maand objectieve respons van de doellaesie 78% (EASL); graad 3 tot 4-toxiciteit vooral vermoeidheid (23%); bilomen bij 7 patiënten (54%), allen met meerdere kleine laesies (<4 cm); vier hadden percutane drainage nodig, drie wegens een abces. <b>Betekenis:</b> de onverwacht hoge incidentie van galwegschade dwong tot onderbreking van de trial. Zeer klein, maar een vroeg signaal over DEB-TACE bij NET.",
         201301, "Bhagat et al.", {"d": "prosp", "n": 13, "t": "B"}],
        ["Phase II study of chemoembolization with drug-eluting beads in patients with hepatic neuroendocrine metastases: high incidence of biliary injury",
         "CardioVascular and Interventional Radiology · 2013", BHA,
         "<b>Design:</b> interim safety analysis of a phase 2 trial of DEB-TACE (doxorubicin beads of 100 to 300 μm) in 13 patients with NET liver metastases; tumour burden 4 to 75%, target lesion a mean of 5.9 cm. <b>Results:</b> technical success in all 13; at one month objective response of the target lesion 78% (EASL); grade 3 to 4 toxicity mainly fatigue (23%); bilomas in 7 patients (54%), all with multiple small lesions (<4 cm); four needed percutaneous drainage, three for an abscess. <b>Significance:</b> the unexpectedly high incidence of biliary injury forced interruption of the trial. Very small, but an early signal about DEB-TACE in NET.",
         201301, "Bhagat et al.", {"d": "prosp", "n": 13, "t": "B"}],
    ),
    (
        ["Improved outcome with cytoreduction versus embolization for symptomatic hepatic metastases of carcinoid and neuroendocrine tumors",
         "Annals of Surgical Oncology · 2006", OSB,
         "<b>Opzet:</b> retrospectieve analyse uit de prospectieve database van één instituut van 120 patiënten met symptomatische gemetastaseerde carcinoïd- en neuro-endocriene tumoren: 59 embolisatie en 61 cytoreductie (23 palliatief, met resttumor); performancestatus vooraf vergelijkbaar. <b>Resultaten:</b> complete symptoomverlichting 59% na embolisatie tegen 69% na cytoreductie, partieel 32% tegen 23% (p=0,08); verlichting gemiddeld 22 tegen 35 maanden (p<0,001); gemiddelde overleving 24 tegen 43 maanden (p<0,001), na palliatieve cytoreductie 32 maanden (p<0,001 tegen embolisatie). <b>Betekenis:</b> ongunstig voor embolisatie, maar niet gerandomiseerd en niet gecorrigeerd voor uitgebreidheid van de ziekte, dus selectie op resectabiliteit is waarschijnlijk. Het abstract geeft alleen gemiddelden.",
         200601, "Osborne et al.", {"d": "retro", "n": 120, "mc": 0, "cmp": 1, "t": "B"}],
        ["Improved outcome with cytoreduction versus embolization for symptomatic hepatic metastases of carcinoid and neuroendocrine tumors",
         "Annals of Surgical Oncology · 2006", OSB,
         "<b>Design:</b> retrospective analysis from a single institution's prospective database of 120 patients with symptomatic metastatic carcinoid and neuroendocrine tumours: 59 embolisation and 61 cytoreduction (23 palliative, with residual disease); pretreatment performance status similar. <b>Results:</b> complete symptom relief 59% after embolisation versus 69% after cytoreduction, partial 32% versus 23% (p=0.08); relief lasted a mean of 22 versus 35 months (p<0.001); mean survival 24 versus 43 months (p<0.001), 32 months after palliative cytoreduction (p<0.001 versus embolisation). <b>Significance:</b> unfavourable for embolisation, but not randomised and not adjusted for disease extent, so selection by resectability is likely. The abstract reports means only.",
         200601, "Osborne et al.", {"d": "retro", "n": 120, "mc": 0, "cmp": 1, "t": "B"}],
    ),
    (
        ["Long-Term Toxicity after Transarterial Radioembolization with Yttrium-90 Using Resin Microspheres for Neuroendocrine Tumor Liver Metastases",
         "Journal of Vascular and Interventional Radiology · 2018", TOM,
         "<b>Opzet:</b> retrospectieve analyse van 93 patiënten met NET-levermetastasen na radio-embolisatie met Y-90-harsbolletjes: 48 unilobair en 45 gefaseerd bilobair. <b>Resultaten:</b> ascites (p=0,002) en extrahepatische metastasen (p=0,038) vooraf voorspelden kortere overleving; bij 52 patiënten met meer dan een jaar follow-up stegen alkalische fosfatase, ASAT en ALAT, maar slechts 4 hadden graad 3-serologische toxiciteit; een beeld van cirrose en portale hypertensie bij 15 van 52, vaker na bilobaire behandeling; geen leverfalen door radio-embolisatie en geen graad 4-toxiciteit. <b>Betekenis:</b> op lange termijn meestal veilig, maar bij een deel van de patiënten blijvende leververanderingen, vooral na behandeling van beide leverkwabben. Retrospectief, zonder vergelijkingsgroep.",
         201801, "Tomozawa et al.", {"d": "retro", "n": 93, "t": "B"}],
        ["Long-Term Toxicity after Transarterial Radioembolization with Yttrium-90 Using Resin Microspheres for Neuroendocrine Tumor Liver Metastases",
         "Journal of Vascular and Interventional Radiology · 2018", TOM,
         "<b>Design:</b> retrospective analysis of 93 patients with NET liver metastases after radioembolisation with Y-90 resin microspheres: 48 unilobar and 45 staged bilobar. <b>Results:</b> baseline ascites (p=0.002) and extrahepatic metastases (p=0.038) predicted shorter survival; in 52 patients with more than one year of follow-up alkaline phosphatase, AST and ALT rose, but only 4 had grade 3 serological toxicity; imaging signs of cirrhosis-like morphology and portal hypertension in 15 of 52, more often after bilobar treatment; no radioembolisation-related liver failure and no grade 4 toxicity. <b>Significance:</b> mostly safe in the long term, but lasting liver changes in some patients, especially after treatment of both lobes. Retrospective, without a comparison group.",
         201801, "Tomozawa et al.", {"d": "retro", "n": 93, "t": "B"}],
    ),
    (
        ["Chronic Hepatotoxicity in Patients with Metastatic Neuroendocrine Tumor: Transarterial Chemoembolization versus Transarterial Radioembolization",
         "Journal of Vascular and Interventional Radiology · 2020", CUR,
         "<b>Opzet:</b> retrospectieve analyse uit één instituut van NET-patiënten die alleen chemo-embolisatie (63; 2006 tot 2016) of alleen radio-embolisatie (28; 2005 tot 2014) kregen en minstens een jaar overleefden; blijvende levertoxiciteit graad 3 of hoger vanaf 6 maanden na de eerste behandeling. <b>Resultaten:</b> chronische levertoxiciteit bij 22% (14 van 63) na chemo-embolisatie, vooral bilirubinestijging, tegen 29% (8 van 28) na radio-embolisatie, vooral ascites, met 2 graad 5-events; graad 4 tot 5-leverschade bij 6% tegen 27% van de patiënten (p=0,06); intrahepatische progressie 75% tegen 43% (p=0,005). <b>Betekenis:</b> late leverschade komt na beide behandelingen voor, maar is na radio-embolisatie vaker klinisch (decompensatie) en na chemo-embolisatie vooral biochemisch. Klein, niet gerandomiseerd en niet gecorrigeerd.",
         202001, "Currie et al.", {"d": "retro", "n": 91, "mc": 0, "cmp": 1, "t": "B"}],
        ["Chronic Hepatotoxicity in Patients with Metastatic Neuroendocrine Tumor: Transarterial Chemoembolization versus Transarterial Radioembolization",
         "Journal of Vascular and Interventional Radiology · 2020", CUR,
         "<b>Design:</b> single-institution retrospective analysis of NET patients who received only chemoembolisation (63; 2006 to 2016) or only radioembolisation (28; 2005 to 2014) and survived at least one year; durable hepatic toxicity of grade 3 or higher from 6 months after the first treatment. <b>Results:</b> chronic hepatic toxicity in 22% (14 of 63) after chemoembolisation, mainly bilirubin elevation, versus 29% (8 of 28) after radioembolisation, mainly ascites, with 2 grade 5 events; grade 4 to 5 liver injury in 6% versus 27% of patients (p=0.06); intrahepatic progression 75% versus 43% (p=0.005). <b>Significance:</b> late liver injury occurs after both treatments, but is more often clinical (decompensation) after radioembolisation and mainly biochemical after chemoembolisation. Small, not randomised and not adjusted.",
         202001, "Currie et al.", {"d": "retro", "n": 91, "mc": 0, "cmp": 1, "t": "B"}],
    ),
    (
        ["Hepatic arterial embolization procedures in neuroendocrine tumors with carcinoid heart disease: a retrospective single-center study on safety and feasibility",
         "Endocrine-Related Cancer · 2026", VUO,
         "<b>Opzet:</b> retrospectieve studie uit één centrum (2001 tot 2025) van 27 patiënten met NET-levermetastasen en een met echocardiografie bevestigde carcinoïde hartziekte (ernstig bij 52%, rechtszijdig klepgebrek bij 96%), met 69 embolisaties: bland, conventioneel en met drug-eluting beads. <b>Resultaten:</b> geen procedure- of cardiovasculair gerelateerde sterfte; twee cardiale complicaties (7%), beide bij ernstig klepgebrek vooraf, en vier extracardiale complicaties; carcinoïdsymptomen en 5-HIAA in de urine daalden significant, hartklachten bleven stabiel; mediane overleving 6,25 jaar, 5-jaarsoverleving 60%. <b>Betekenis:</b> embolisatie lijkt ook bij carcinoïde hartziekte haalbaar in een expertisecentrum met multidisciplinaire zorg, terwijl richtlijnen nu adviseren eerst de hartziekte te behandelen. Klein en retrospectief; de auteurs vragen om prospectieve multicentrische studies.",
         202607, "Vuong et al.", {"d": "retro", "n": 27, "mc": 0, "t": "C"}],
        ["Hepatic arterial embolization procedures in neuroendocrine tumors with carcinoid heart disease: a retrospective single-center study on safety and feasibility",
         "Endocrine-Related Cancer · 2026", VUO,
         "<b>Design:</b> single-centre retrospective study (2001 to 2025) of 27 patients with NET liver metastases and carcinoid heart disease confirmed on echocardiography (severe in 52%, right-sided valvular disease in 96%), with 69 embolisations: bland, conventional and with drug-eluting beads. <b>Results:</b> no procedure-related or cardiovascular death; two cardiac complications (7%), both in patients with severe pre-existing valvular disease, and four extracardiac complications; carcinoid syndrome symptoms and urinary 5-HIAA decreased significantly, cardiac symptoms remained stable; median overall survival 6.25 years, 5-year survival 60%. <b>Significance:</b> embolisation appears feasible even with carcinoid heart disease in an expert centre with multidisciplinary care, whereas current guidelines suggest managing the cardiac disease first. Small and retrospective; the authors call for prospective multicentre studies.",
         202607, "Vuong et al.", {"d": "retro", "n": 27, "mc": 0, "t": "C"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)

# Samenvatting HPB 2024 (TACE tegen TAE): p-notatie compact maken (geen tekstwijziging, alleen notatie).
for taal, oud_, nieuw_ in ((nl, '(p 0,', '(p=0,'), (en, '(p 0.', '(p=0.')):
    for r in taal['latest']:
        if norm(r[2]) == 'pubmed.ncbi.nlm.nih.gov/39271375' and oud_ in r[3]:
            r[3] = r[3].replace(oud_, nieuw_)

# ---------- 2. Tekstwijzigingen (zes) ----------
# (1) lim[0] DEB-TACE: toon ('wordt afgeraden' als eigen oordeel weg) en primair bewijs voor galwegschade, met de tegenstem.
vervang_lijst(nl['lim'],
    "<b>DEB-TACE</b> wordt afgeraden: 40% ernstige bijwerkingen, boven de vooraf gestelde grens van 20%; de arm werd gesloten (RETNET; Soulen et al., JVIR 2025).",
    "<b>DEB-TACE</b>: in RETNET 40% ernstige bijwerkingen, boven de vooraf gestelde grens van 20%, waarna de arm werd gesloten (Soulen et al., JVIR 2025); bilomen en leverinfarcten hingen onafhankelijk samen met DEB-TACE (OR 9,78) en met NET (OR 8,13) (Guiu et al., J Hepatol 2012). Een retrospectieve serie van 287 patiënten meldde 2,4% majeure complicaties na een maand (Makary et al., Acad Radiol 2023).")
vervang_lijst(en['lim'],
    "<b>DEB-TACE</b> is discouraged: 40% serious adverse events, above the pre-set threshold of 20%; the arm was closed (RETNET; Soulen et al., JVIR 2025).",
    "<b>DEB-TACE</b>: in RETNET 40% serious adverse events, above the pre-set threshold of 20%, after which the arm was closed (Soulen et al., JVIR 2025); bilomas and liver infarcts were independently associated with DEB-TACE (OR 9.78) and with NET (OR 8.13) (Guiu et al., J Hepatol 2012). A retrospective series of 287 patients reported 2.4% major complications at one month (Makary et al., Acad Radiol 2023).")

# (2) lim[1] radio-embolisatie: leverschade onderbouwd met primaire studies in plaats van alleen een review.
vervang_lijst(nl['lim'],
    "<b>Radio-embolisatie</b> kan blijvende leverschade geven; bij latere PRRT-kandidaten gaat de voorkeur vaak naar TAE of cTACE (Current Treatment Options in Oncology 2023).",
    "<b>Radio-embolisatie</b> kan blijvende leverschade geven: graad 4 tot 5-leverschade bij 27% tegen 6% na chemo-embolisatie (p=0,06; 91 patiënten; Currie et al., JVIR 2020) en een beeld van cirrose en portale hypertensie bij 15 van 52 patiënten, vaker na bilobaire behandeling (Tomozawa et al., JVIR 2018). Bij latere PRRT-kandidaten gaat de voorkeur vaak naar TAE of cTACE (Current Treatment Options in Oncology 2023).")
vervang_lijst(en['lim'],
    "<b>Radioembolisation</b> can cause lasting liver damage; in future PRRT candidates TAE or cTACE is often preferred (Current Treatment Options in Oncology 2023).",
    "<b>Radioembolisation</b> can cause lasting liver damage: grade 4 to 5 liver injury in 27% versus 6% after chemoembolisation (p=0.06; 91 patients; Currie et al., JVIR 2020) and imaging signs of cirrhosis and portal hypertension in 15 of 52 patients, more often after bilobar treatment (Tomozawa et al., JVIR 2018). In future PRRT candidates TAE or cTACE is often preferred (Current Treatment Options in Oncology 2023).")

# (3) sterk: opname na embolisatie tegenover resectie (Meloche-Dumas et al. 2025), relatief uitgedrukt, met de sterfte erbij.
vervang_lijst(nl['sterk']['punten'],
    "<b>Radio-embolisatie meestal poliklinisch</b>: 92% van de radio-embolisaties ging poliklinisch, tegen minstens één nacht opname bij 99% na chemo-embolisatie (niet gerandomiseerd; J Am Coll Surg 2020); een systematische review bevestigt de kortere opname (Temperley et al.).",
    "<b>Korte opname</b>: na leverembolisatie ruim 80% korter dan na leverresectie, minder majeure morbiditeit (10% tegen 22,5%) en volgens de auteurs vergelijkbare sterfte (3,3% tegen 2,2%; niet gecorrigeerd, 1054 patiënten; Meloche-Dumas et al., Ann Surg Oncol 2025); radio-embolisatie 92% poliklinisch (J Am Coll Surg 2020).")
vervang_lijst(en['sterk']['punten'],
    "<b>Radioembolisation mostly outpatient</b>: 92% of radioembolisations were outpatient, whereas 99% stayed at least one night after chemoembolisation (not randomised; J Am Coll Surg 2020); a systematic review confirms the shorter stay (Temperley et al.).",
    "<b>Short hospital stay</b>: after liver embolisation more than 80% shorter than after liver resection, less major morbidity (10% versus 22.5%) and, according to the authors, comparable mortality (3.3% versus 2.2%; not adjusted, 1054 patients; Meloche-Dumas et al., Ann Surg Oncol 2025); radioembolisation 92% outpatient (J Am Coll Surg 2020).")
vervang_lijst(nl['sterk']['kort'], ["Meestal poliklinisch", "radio-embolisatie 92% poliklinisch, tegen opname bij 99% na chemo-embolisatie"],
              ["Korte opname", "ruim 80% korter dan na leverresectie; radio-embolisatie 92% poliklinisch"])
vervang_lijst(en['sterk']['kort'], ["Mostly outpatient", "radioembolisation 92% outpatient, versus admission in 99% after chemoembolisation"],
              ["Short stay", "more than 80% shorter than after liver resection; radioembolisation 92% outpatient"])
for taal, t in ((nl, "Meloche-Dumas et al., Ann Surg Oncol 2025 (embolisatie en resectie, opname)"),
                (en, "Meloche-Dumas et al., Ann Surg Oncol 2025 (embolisation and resection, hospital stay)")):
    br = taal['sterk']['bronnen']
    if not any(b['u'] == MEL for b in br):
        br.insert(1, {"t": t, "u": MEL})

# (4) vergelijking TAE|chirurgie: ongecorrigeerde, voor embolisatie ongunstige serie van Osborne et al. erbij.
vervang_veld(nl['vgl_sam'], 'tae|chirurgie',
    "Er is geen gerandomiseerde vergelijking. Een gewogen studie uit één centrum (78 patiënten) vond een langere progressievrije overleving met chirurgische debulking eerst dan met embolisatie eerst: 13 tegen 9 maanden (p=0,003; Lu et al.). Een multicentrische gematchte analyse (753 patiënten) vond bij asymptomatische patiënten met meer dan 25% leverbetrokkenheid geen verschil in langetermijnuitkomst (p=0,78; Ann Surg Oncol 2011).",
    "Geen gerandomiseerde vergelijking. Een gewogen studie (78 patiënten) vond langere progressievrije overleving met chirurgische debulking eerst: 13 tegen 9 maanden (p=0,003; Lu et al.). Een gematchte analyse (753 patiënten) vond bij asymptomatische patiënten met meer dan 25% leverbetrokkenheid geen verschil (p=0,78). Een ongecorrigeerde serie bij symptomatische patiënten vond kortere overleving na embolisatie: 24 tegen 43 maanden (p<0,001; Osborne et al.).")
vervang_veld(en['vgl_sam'], 'tae|chirurgie',
    "There is no randomised comparison. A weighted single-centre study (78 patients) found longer progression-free survival with surgical debulking first than with embolisation first: 13 versus 9 months (p=0.003; Lu et al.). A multicentre matched analysis (753 patients) found no difference in long-term outcome in asymptomatic patients with more than 25% liver involvement (p=0.78; Ann Surg Oncol 2011).",
    "No randomised comparison. A weighted study (78 patients) found longer progression-free survival with surgical debulking first: 13 versus 9 months (p=0.003; Lu et al.). A matched analysis (753 patients) found no difference in asymptomatic patients with more than 25% liver involvement (p=0.78). An unadjusted series in symptomatic patients found shorter survival after embolisation: 24 versus 43 months (p<0.001; Osborne et al.).")
g_nl, g_en = groep(nl, 'tae')['vgl_sam']['tae|chirurgie'], groep(en, 'tae')['vgl_sam']['tae|chirurgie']
vervang_veld(g_nl, 'k',
    "Geen gerandomiseerde vergelijking: in een kleine gewogen studie langere progressievrije overleving met chirurgie eerst, in een grote multicentrische gematchte analyse geen verschil bij asymptomatische patiënten met veel leverziekte.",
    "Geen gerandomiseerde vergelijking: in een kleine gewogen studie langere progressievrije overleving met chirurgie eerst en in een ongecorrigeerde serie langere overleving na cytoreductie; in een grote multicentrische gematchte analyse geen verschil bij asymptomatische patiënten met veel leverziekte.")
vervang_veld(g_en, 'k',
    "No randomised comparison: in a small weighted study longer progression-free survival with surgery first, in a large multicentre matched analysis no difference in asymptomatic patients with extensive liver disease.",
    "No randomised comparison: in a small weighted study longer progression-free survival with surgery first and in an unadjusted series longer survival after cytoreduction; in a large multicentre matched analysis no difference in asymptomatic patients with extensive liver disease.")
vervang_veld(g_nl, 'o',
    "Geen verschil in langetermijnuitkomst tussen chirurgie en intra-arteriële therapie bij asymptomatische patiënten met meer dan 25% leverbetrokkenheid (p=0,78; 753 patiënten uit negen centra, Ann Surg Oncol 2011).",
    "Geen verschil in langetermijnuitkomst tussen chirurgie en intra-arteriële therapie bij asymptomatische patiënten met meer dan 25% leverbetrokkenheid (p=0,78; 753 patiënten uit negen centra, Ann Surg Oncol 2011). Bij symptomatische patiënten gemiddelde overleving 24 maanden na embolisatie tegen 43 maanden na cytoreductie (p<0,001; 120 patiënten, niet gecorrigeerd; Osborne et al., Ann Surg Oncol 2006).")
vervang_veld(g_en, 'o',
    "No difference in long-term outcome between surgery and intra-arterial therapy in asymptomatic patients with more than 25% liver involvement (p=0.78; 753 patients from nine centres, Ann Surg Oncol 2011).",
    "No difference in long-term outcome between surgery and intra-arterial therapy in asymptomatic patients with more than 25% liver involvement (p=0.78; 753 patients from nine centres, Ann Surg Oncol 2011). In symptomatic patients mean survival 24 months after embolisation versus 43 months after cytoreduction (p<0.001; 120 patients, not adjusted; Osborne et al., Ann Surg Oncol 2006).")
vervang_veld(g_nl, 'n',
    "Twee retrospectieve studies met weging of propensity matching (78 en 753 patiënten); de embolisatiegroepen hadden meer tumorlast, dus selectie op resectabiliteit blijft waarschijnlijk.",
    "Twee retrospectieve studies met weging of propensity matching (78 en 753 patiënten) en een ongecorrigeerde serie (120 patiënten); in de gewogen studie had de embolisatiegroep meer tumorlast, en selectie op resectabiliteit blijft in alle drie waarschijnlijk.")
vervang_veld(g_en, 'n',
    "Two retrospective studies with weighting or propensity matching (78 and 753 patients); the embolisation groups had more tumour burden, so selection by resectability remains likely.",
    "Two retrospective studies with weighting or propensity matching (78 and 753 patients) and an unadjusted series (120 patients); in the weighted study the embolisation group had more tumour burden, and selection by resectability remains likely in all three.")
OK = norm(OSB)
nl['vgl_res'].setdefault(OK, "Symptomatische patiënten: gemiddelde overleving 24 maanden na embolisatie tegen 43 maanden na cytoreductie (p<0,001); complete symptoomverlichting 59% tegen 69% (p=0,08). Niet gecorrigeerd.")
en['vgl_res'].setdefault(OK, "Symptomatic patients: mean survival 24 months after embolisation versus 43 months after cytoreduction (p<0.001); complete symptom relief 59% versus 69% (p=0.08). Not adjusted.")

# (5) vergelijking TAE|radio-embolisatie: de studie bij longcarcinoïd stond al op de pagina maar ontbrak in de samenvatting.
vervang_veld(nl['vgl_sam'], 'tae|tare',
    "In een gerandomiseerde pilot (11 patiënten) had na 3 maanden iedereen na TAE een partiële respons en niemand na radio-embolisatie (p=0,0022); na 6 maanden was het verschil niet significant (Elf et al.). Dit berust op één studie.",
    "In een gerandomiseerde pilot (11 patiënten) had na 3 maanden iedereen na TAE een partiële respons en niemand na radio-embolisatie (p=0,0022); na 6 maanden was het verschil niet significant (Elf et al.). Een retrospectieve serie bij longcarcinoïd (30 patiënten) vond juist langere lokale tumorprogressievrije overleving na radio-embolisatie, zonder overlevingsverschil. Beide studies zijn klein.")
vervang_veld(en['vgl_sam'], 'tae|tare',
    "In a randomised pilot (11 patients), everyone had a partial response at 3 months after TAE and no one after radioembolisation (p=0.0022); at 6 months the difference was not significant (Elf et al.). This rests on one study.",
    "In a randomised pilot (11 patients), everyone had a partial response at 3 months after TAE and no one after radioembolisation (p=0.0022); at 6 months the difference was not significant (Elf et al.). A retrospective series in lung carcinoid (30 patients) found longer local tumour progression-free survival after radioembolisation, with no survival difference. Both studies are small.")
t_nl, t_en = groep(nl, 'tare')['vgl_sam']['tae|tare'], groep(en, 'tare')['vgl_sam']['tae|tare']
vervang_veld(t_nl, 'k',
    "In een kleine gerandomiseerde pilot vaker vroege respons na TAE dan na radio-embolisatie; na 6 maanden geen significant verschil.",
    "Twee kleine studies met een verschillende uitkomst: in een gerandomiseerde pilot vaker vroege respons na TAE, in een retrospectieve serie bij longcarcinoïd langere lokale tumorprogressievrije overleving na radio-embolisatie.")
vervang_veld(t_en, 'k',
    "In a small randomised pilot, more early responses after TAE than after radioembolisation; no significant difference at 6 months.",
    "Two small studies with different results: in a randomised pilot more early responses after TAE, in a retrospective series in lung carcinoid longer local tumour progression-free survival after radioembolisation.")
t_nl.setdefault('o', "Bij longcarcinoïd mediaan 40,6 maanden na TAE tegen 43,5 maanden na radio-embolisatie (p=0,49; JTO Clin Res Rep 2026).")
t_en.setdefault('o', "In lung carcinoid median 40.6 months after TAE versus 43.5 months after radioembolisation (p=0.49; JTO Clin Res Rep 2026).")
vervang_veld(t_nl, 'l',
    "Partiële respons na 3 maanden 5 van 5 na TAE tegen 0 van 6 na radio-embolisatie (p=0,0022); na 6 maanden 4 van 5 tegen 2 van 6, niet significant (Elf et al., World J Surg 2018).",
    "Partiële respons na 3 maanden 5 van 5 na TAE tegen 0 van 6 na radio-embolisatie (p=0,0022); na 6 maanden 4 van 5 tegen 2 van 6, niet significant (Elf et al., World J Surg 2018). Bij longcarcinoïd lokale tumorprogressievrije overleving 13,9 maanden na TAE tegen 30,57 maanden na radio-embolisatie (p=0,01; 30 patiënten, retrospectief; JTO Clin Res Rep 2026).")
vervang_veld(t_en, 'l',
    "Partial response at 3 months 5 of 5 after TAE versus 0 of 6 after radioembolisation (p=0.0022); at 6 months 4 of 5 versus 2 of 6, not significant (Elf et al., World J Surg 2018).",
    "Partial response at 3 months 5 of 5 after TAE versus 0 of 6 after radioembolisation (p=0.0022); at 6 months 4 of 5 versus 2 of 6, not significant (Elf et al., World J Surg 2018). In lung carcinoid local tumour progression-free survival 13.9 months after TAE versus 30.57 months after radioembolisation (p=0.01; 30 patients, retrospective; JTO Clin Res Rep 2026).")
vervang_veld(t_nl, 'n',
    "Dit berust op één studie: 11 patiënten, korte follow-up en alleen respons als eindpunt.",
    "Twee kleine studies: een gerandomiseerde pilot van 11 patiënten met korte follow-up en alleen respons als eindpunt, en een retrospectieve serie van 30 patiënten met longcarcinoïd, waarin gelijktijdig everolimus ook samenging met langere lokale tumorprogressievrije overleving.")
vervang_veld(t_en, 'n',
    "This rests on one study: 11 patients, short follow-up and response as the only endpoint.",
    "Two small studies: a randomised pilot of 11 patients with short follow-up and response as the only endpoint, and a retrospective series of 30 patients with lung carcinoid, in which concurrent everolimus was also associated with longer local tumour progression-free survival.")
zet_sleutels(t_nl, ['k', 'o', 'p', 'l', 'b', 'n'])
zet_sleutels(t_en, ['k', 'o', 'p', 'l', 'b', 'n'])
JK = norm(JTO)
nl['vgl_res'].setdefault(JK, "Longcarcinoïd: lokale tumorprogressievrije overleving 13,9 maanden na TAE tegen 30,57 maanden na radio-embolisatie (p=0,01); totale overleving 40,6 tegen 43,5 maanden (p=0,49). Niet gecorrigeerd.")
en['vgl_res'].setdefault(JK, "Lung carcinoid: local tumour progression-free survival 13.9 months after TAE versus 30.57 months after radioembolisation (p=0.01); overall survival 40.6 versus 43.5 months (p=0.49). Not adjusted.")

# (6) vergelijking chemo-embolisatie|radio-embolisatie: late leverschade en intrahepatische progressie (Currie et al. 2020).
vervang_veld(nl['vgl_sam'], 'tace|tare',
    "Er is geen gerandomiseerde vergelijking. Een meta-analyse van 6 cohorten vond een betere overleving na chemo-embolisatie (OR 1,92; p=0,014), zonder verschil in lever-progressievrije overleving of majeure complicaties (Ngo et al.). Een multi-institutioneel cohort vond geen overlevingsverschil, wel meer ziektecontrole na chemo-embolisatie en vaker poliklinische behandeling na radio-embolisatie (J Am Coll Surg 2020).",
    "Geen gerandomiseerde vergelijking. Een meta-analyse van 6 cohorten vond betere overleving na chemo-embolisatie (OR 1,92; p=0,014), zonder verschil in lever-progressievrije overleving of majeure complicaties (Ngo et al.); een multi-institutioneel cohort vond geen overlevingsverschil (J Am Coll Surg 2020). Na radio-embolisatie minder intrahepatische progressie (43% tegen 75%), maar vaker graad 4 tot 5-leverschade (27% tegen 6%; Currie et al.).")
vervang_veld(en['vgl_sam'], 'tace|tare',
    "There is no randomised comparison. A meta-analysis of 6 cohorts found better survival after chemoembolisation (OR 1.92; p=0.014), with no difference in hepatic progression-free survival or major complications (Ngo et al.). A multi-institutional cohort found no survival difference, but more disease control after chemoembolisation and more outpatient treatment after radioembolisation (J Am Coll Surg 2020).",
    "No randomised comparison. A meta-analysis of 6 cohorts found better survival after chemoembolisation (OR 1.92; p=0.014), with no difference in hepatic progression-free survival or major complications (Ngo et al.); a multi-institutional cohort found no survival difference (J Am Coll Surg 2020). After radioembolisation less intrahepatic progression (43% versus 75%), but more grade 4 to 5 liver injury (27% versus 6%; Currie et al.).")
r_nl, r_en = groep(nl, 'tare')['vgl_sam']['tace|tare'], groep(en, 'tare')['vgl_sam']['tace|tare']
vervang_veld(r_nl, 'p',
    "Lever-progressievrije overleving gelijk (OR 1,01; p=0,96; Ngo et al.); ziektecontrole na de eerste behandeling 96% na chemo-embolisatie tegen 83% na radio-embolisatie (p<0,01; J Am Coll Surg 2020).",
    "Lever-progressievrije overleving gelijk (OR 1,01; p=0,96; Ngo et al.); ziektecontrole na de eerste behandeling 96% na chemo-embolisatie tegen 83% na radio-embolisatie (p<0,01; J Am Coll Surg 2020). Bij wie minstens een jaar overleefde intrahepatische progressie 75% na chemo-embolisatie tegen 43% na radio-embolisatie (p=0,005; Currie et al., JVIR 2020).")
vervang_veld(r_en, 'p',
    "Hepatic progression-free survival equal (OR 1.01; p=0.96; Ngo et al.); disease control after the first treatment 96% after chemoembolisation versus 83% after radioembolisation (p<0.01; J Am Coll Surg 2020).",
    "Hepatic progression-free survival equal (OR 1.01; p=0.96; Ngo et al.); disease control after the first treatment 96% after chemoembolisation versus 83% after radioembolisation (p<0.01; J Am Coll Surg 2020). In patients surviving at least one year intrahepatic progression 75% after chemoembolisation versus 43% after radioembolisation (p=0.005; Currie et al., JVIR 2020).")
vervang_veld(r_nl, 'b',
    "Majeure complicaties 6,9% tegen 8,5% (p=0,71; Ngo et al.). 92% van de radio-embolisaties poliklinisch, tegen minstens één nacht opname bij 99% na chemo-embolisatie (J Am Coll Surg 2020).",
    "Majeure complicaties 6,9% tegen 8,5% (p=0,71; Ngo et al.). 92% van de radio-embolisaties poliklinisch, tegen minstens één nacht opname bij 99% na chemo-embolisatie (J Am Coll Surg 2020). Chronische levertoxiciteit graad 3 of hoger bij 22% na chemo-embolisatie tegen 29% na radio-embolisatie, graad 4 tot 5 bij 6% tegen 27% (p=0,06; 91 patiënten; Currie et al., JVIR 2020).")
vervang_veld(r_en, 'b',
    "Major complications 6.9% versus 8.5% (p=0.71; Ngo et al.). 92% of radioembolisations outpatient, versus at least one night in hospital in 99% after chemoembolisation (J Am Coll Surg 2020).",
    "Major complications 6.9% versus 8.5% (p=0.71; Ngo et al.). 92% of radioembolisations outpatient, versus at least one night in hospital in 99% after chemoembolisation (J Am Coll Surg 2020). Chronic hepatic toxicity of grade 3 or higher in 22% after chemoembolisation versus 29% after radioembolisation, grade 4 to 5 in 6% versus 27% (p=0.06; 91 patients; Currie et al., JVIR 2020).")
CK = norm(CUR)
nl['vgl_res'].setdefault(CK, "Chronische levertoxiciteit (graad 3 of hoger) 22% na TACE tegen 29% na radio-embolisatie, graad 4 tot 5 6% tegen 27% (p=0,06); intrahepatische progressie 75% tegen 43% (p=0,005).")
en['vgl_res'].setdefault(CK, "Chronic hepatic toxicity (grade 3 or higher) 22% after TACE versus 29% after radioembolisation, grade 4 to 5 6% versus 27% (p=0.06); intrahepatic progression 75% versus 43% (p=0.005).")

# vgl_pop: koppel de vergelijkende studies aan hun groep
for taal in (nl, en):
    taal['vgl_pop'].setdefault(OK, 'tae')
    taal['vgl_pop'].setdefault(JK, 'tare')
    taal['vgl_pop'].setdefault(CK, 'tare')

schrijf_content('content.json', d)

# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}


def gz(doi, pmid, titel, besluit, reden, bron, kaart=K):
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


BESLUITEN = [
    # opgenomen
    ('10.1245/s10434-025-18287-5', '40946123', 'Contemporary Short-Term Outcomes of Liver-Directed Therapy for Neuroendocrine Tumor Liver Metastases.', 'opgenomen',
     'populatiecohort 1054 patiënten (1224 embolisaties, 502 resecties): opname mediaan 1 tegen 7 dagen, majeure morbiditeit 10% tegen 22,5%, sterfte 3,3% tegen 2,2%; latest, sterk en belasting (opname)', 'archief', K),
    ('10.1016/j.jhep.2011.09.012', '22027582', 'Liver/biliary injuries following chemoembolisation of endocrine tumours and hepatocellular carcinoma: lipiodol vs. drug-eluting beads.', 'opgenomen',
     '208 patiënten (120 NET, 88 HCC): galwegschade onafhankelijk geassocieerd met DEB-TACE (OR 6,63), biloom/infarct met DEB-TACE (OR 9,78) en NET (OR 8,13); latest en lim', 'archief', K),
    ('10.1016/j.acra.2023.03.042', '37105803', 'Clinical Outcomes of DEB-TACE in Hepatic Metastatic Neuroendocrine Tumors: A 5-Year Single-Institutional Experience.', 'opgenomen',
     'grootste DEB-TACE-serie bij NET (287), majeure complicaties 2,4% na een maand; tegenstem bij RETNET, met kanttekening korte follow-up; latest en lim', 'archief', K),
    ('10.1007/s00270-012-0424-y', '22722717', 'Phase II study of chemoembolization with drug-eluting beads in patients with hepatic neuroendocrine metastases: high incidence of biliary injury.', 'opgenomen',
     'prospectieve fase 2 (13): bilomen 54%, trial onderbroken; klein, maar primair signaal over DEB-TACE bij NET; latest', 'kandidaten', K),
    ('10.1245/aso.2006.03.071', '16511671', 'Improved outcome with cytoreduction versus embolization for symptomatic hepatic metastases of carcinoid and neuroendocrine tumors.', 'opgenomen',
     'vergelijkend, ongecorrigeerd (59 embolisatie, 61 cytoreductie): gemiddelde overleving 24 tegen 43 maanden, ongunstig voor embolisatie; latest, vgl_res en vgl_sam tae|chirurgie', 'kandidaten', K),
    ('10.1016/j.jvir.2018.02.002', '29724520', 'Long-Term Toxicity after Transarterial Radioembolization with Yttrium-90 Using Resin Microspheres for Neuroendocrine Tumor Liver Metastases.', 'opgenomen',
     '93 patiënten, lange follow-up: cirrose-achtig beeld en portale hypertensie bij 15 van 52, vaker bilobair; primaire bron voor lim (leverschade)', 'kandidaten', K),
    ('10.1016/j.jvir.2020.05.019', '33004146', 'Chronic Hepatotoxicity in Patients with Metastatic Neuroendocrine Tumor: Transarterial Chemoembolization versus Transarterial Radioembolization.', 'opgenomen',
     'vergelijkend (63 TACE, 28 TARE): chronische levertoxiciteit 22% tegen 29%, graad 4-5 6% tegen 27%, intrahepatische progressie 75% tegen 43%; latest, lim en vgl tace|tare', 'archief', K),
    ('10.1530/erc-26-0128', '42439375', 'Hepatic arterial embolization procedures in neuroendocrine tumors with carcinoid heart disease: a retrospective single-center study on safety and feasibility.', 'opgenomen',
     '27 patiënten met carcinoïde hartziekte, 69 embolisaties: geen procedure- of cardiovasculaire sterfte, cardiale complicaties 7%; klein maar unieke vraag; latest', 'nieuw', K),
    # nieuw.json
    ('10.1371/journal.pone.0352018', '42447129', 'Yttrium-90 radioembolization for neuroendocrine liver metastases: baseline vascularity predicts cytoreduction efficacy.', 'afgewezen',
     'zwak bewijs: retrospectief, 30 patiënten, exploratieve beeldvormingsvoorspeller (ETV/TTV); mOS 33,0 maanden, al gedekt door grotere series', 'nieuw', K),
    ('10.21037/jgo-2026-1-0055', '42169939', 'Transarterial embolization combined with octreotide long-acting release in treating rectal neuroendocrine tumor liver metastases: a single-institutional experience.', 'gezien_archief',
     'eenarmig retrospectief, 84 patiënten met rectale NET: ORR 84,5%, mediane HPFS 11,1 maanden; niche-subgroep, één centrum, geen vergelijking', 'nieuw', K),
    ('10.1200/jco.2026.44.16_suppl.e16308', None, 'Efficacy and safety of intra-arterial liver-directed therapies in unresectable neuroendocrine carcinoma liver metastases', 'gezien_archief',
     'congresabstract, 30 patiënten met NEC (graad 3), gemengde technieken grotendeels met HAIC: ORR 36,7%, mOS 8,35 maanden; te klein en niet volledig gepubliceerd', 'nieuw', K),
    ('10.1016/j.jvir.2026.108122', None, 'Abstract No. 110 Safety and Clinical Implications of Concurrent Biopsy of Neuroendocrine Liver Metastases at the Time of Liver-Directed Therapy', 'wacht_op_index',
     'abstract ontbreekt (congresabstract SIR 2026)', 'nieuw', K),
    ('10.1016/j.jvir.2026.108085', None, 'Abstract No. 76 Outcomes of Transarterial Radioembolization as Salvage Liver-Directed Therapy in Patients with Poor Response to First-Line Bland or Chemoembolization for Neuroendocrine Liver Metastases', 'wacht_op_index',
     'abstract ontbreekt (congresabstract SIR 2026)', 'nieuw', K),
    ('10.1016/j.jvir.2026.108102', None, 'Abstract No. 91 Impact of Metabolic Syndrome on Outcomes in Patients with Neuroendocrine Tumor Liver Metastases Treated with Liver-Directed Therapy', 'wacht_op_index',
     'abstract ontbreekt (congresabstract SIR 2026)', 'nieuw', K),
    ('10.1016/j.hpb.2026.04.155', None, 'IMPACT OF PRIMARY LIVER-DIRECTED THERAPIES FOR SMALL BOWEL NEUROENDOCRINE LIVER METASTASIS', 'wacht_op_index',
     'abstract ontbreekt (congresabstract HPB)', 'nieuw', K),
    ('10.1016/j.hpb.2026.08.1124', None, 'Yttrium-90 Selective Internal Radiation Therapy for Liver-dominant Progression in Metastatic Pancreatic Neuroendocrine Tumor: A Case Report', 'afgewezen',
     'case report', 'nieuw', K),
    ('10.1007/s00432-026-06675-7', '43184753', 'Transarterial chemoembolization for the management of liver metastases from gastric cancer.', 'afgewezen',
     'geen NET: TACE bij levermetastasen van maagcarcinoom (34 patiënten); past op geen bestaande pagina', 'nieuw', None),
    ('10.1007/978-1-0716-5619-8_20', '42926279', 'Radiopharmaceuticals for Melanoma Theranostics.', 'afgewezen',
     'buiten IR: boekhoofdstuk over radiofarmaca bij melanoom', 'nieuw', None),
    ('10.1200/go-25-00741', '42906001', 'Patterns of Care, Resource Disparities, and Professional Perceptions in Neuroendocrine Tumors in Mexico: A Nationwide Survey of Medical Oncologists.', 'afgewezen',
     'geen getallen over behandeling: enquête onder oncologen over zorgpatronen', 'nieuw', K),
    ('10.53738/revmed.2026.22.978.e48624', '42902975', '[Digestive neuroendocrine tumors : the importance of a multidisciplinary approach].', 'afgewezen',
     'geen getallen: algemeen Franstalig overzicht', 'nieuw', K),
    ('10.1002/pro6.70094', '42812750', '177Lu-labeled amidoxime-functionalized biodegradable microspheres for transarterial radioembolization of hepatocellular carcinoma.', 'afgewezen',
     'preklinisch (in vitro), HCC; geen patiëntuitkomsten', 'nieuw', None),
    ('10.1097/rlu.0000000000006139', '42546267', 'Combination Treatment Strategies With Peptide Receptor Radionuclide Therapy: The Current Status and Potential Future Applications in Theranostics of Neuroendocrine Tumors.', 'afgewezen',
     'buiten IR: narratief overzicht van PRRT-combinaties', 'nieuw', K),
    ('10.1097/rlu.0000000000006409', '42080614', 'Multidisciplinary Management of Metastatic Pancreatic Neuroendocrine Tumor Using a Combination of Beta, Alpha Radionuclide and Ethanol Ablation Therapies.', 'afgewezen',
     'case report', 'nieuw', K),
    ('10.1210/jendso/bvag046', '41822462', 'Hepatic embolization for Cushing syndrome from metastatic tumors: a single-center case series.', 'afgewezen',
     'case report: serie van 4 patiënten', 'nieuw', K),
    ('10.3892/etm.2026.13375', '43208142', 'Refractory carcinoid syndrome caused by liver metastases of a pulmonary neuroendocrine tumor: A case report.', 'afgewezen',
     'case report', 'nieuw', K),
    ('10.21873/invivo.14335', '42049452', 'New Pathological Insights into Biomarkers for Multimodal Therapeutic Approach in Hepatic Neuroendocrine Tumors: A Detailed Case Report.', 'afgewezen',
     'case report', 'nieuw', K),
    # kandidaten.json
    ('10.1007/s12020-013-0130-9', '24385266', 'Transarterial embolization (TAE) is equally effective and slightly safer than transarterial chemoembolization (TACE) to manage liver metastases in neuroendocrine tumors.', 'gezien_archief',
     'retrospectief, 30 patiënten (17 TAE, 13 TACE), ongecorrigeerd: PFS niet verschillend, postembolisatiesyndroom 41% tegen 61%; TACE|TAE staat sterker op de pagina (RETNET, Maire, meta-analyse)', 'kandidaten', K),
    ('10.1111/hpb.12326', None, 'Role of hepatic intra-arterial therapies in metastatic neuroendocrine tumours (NET): guidelines from the NET-Liver-Metastases Consensus Conference.', 'afgewezen',
     'dubbel: staat al in guides (HPB, sciencedirect S1365182X15311667)', 'kandidaten', K),
    ('10.1016/j.ijrobp.2011.07.041', '22137020', 'Radioembolization for neuroendocrine liver metastases: safety, imaging, and long-term outcomes.', 'wacht_op_index',
     'abstract ontbreekt in de bestanden', 'kandidaten', K),
    ('10.1097/sla.0b013e3181d3d24a', '20395859', 'Factors predicting response and survival after yttrium-90 radioembolization of unresectable neuroendocrine tumor liver metastases: a critical appraisal of 48 cases.', 'gezien_archief',
     'eencentrum, 48 patiënten (2003 tot 2009): mediane overleving 35 maanden, CR 15% en PR 40%; grotere en recentere series op de pagina (RESiN, Braat)', 'kandidaten', K),
    ('10.1002/bjs.6931', '20205229', 'Radioembolization with yttrium microspheres for neuroendocrine tumour liver metastases.', 'wacht_op_index',
     'abstract ontbreekt in de bestanden', 'kandidaten', K),
    ('10.1097/sla.0b013e3181728a45', '18520231', '90Y Radioembolization for metastatic neuroendocrine liver tumors: preliminary results from a multi-institutional experience.', 'gezien_archief',
     'fase 2, 42 patiënten, glas tegen hars niet gerandomiseerd: mediane overleving 22 en 28 maanden (p=0,82); historisch, grotere series op de pagina', 'kandidaten', K),
    ('10.1097/coc.0b013e31815e4557', '18525307', 'Radioembolization for unresectable neuroendocrine hepatic metastases using resin 90Y-microspheres: early results in 148 patients.', 'gezien_archief',
     'retrospectief, 10 instituten, 148 patiënten (2008): PR 60,5%, mediane overleving 70 maanden; historisch, RESiN (170, prospectief) en Braat (244) op de pagina', 'kandidaten', K),
    ('10.1002/(sici)1097-0142(19981201)83:11<2293::aid-cncr8>3.0.co;2-e', None, 'Liver embolizations of patients with malignant neuroendocrine gastrointestinal tumors', 'wacht_op_index',
     'abstract ontbreekt in de bestanden (historisch, 1998)', 'kandidaten', K),
    ('10.1007/s00270-019-02350-2', '31646375', 'Radioembolization with 90Y Resin Microspheres of Neuroendocrine Liver Metastases After Initial Peptide Receptor Radionuclide Therapy.', 'wacht_op_index',
     'abstract ontbreekt in de bestanden (radio-embolisatie na PRRT; HEPAR PLuS staat op de pagina)', 'kandidaten', K),
    ('10.1016/j.jvir.2017.07.008', '28888827', 'Tumor Dose Response in Yttrium-90 Resin Microsphere Embolization for Neuroendocrine Liver Metastases: A Tumor-Specific Analysis with Dose Estimation Using SPECT-CT.', 'gezien_archief',
     '15 patiënten, 55 tumoren: dosis-respons (285,8 tegen 128,1 Gy); te klein, dosisboodschap staat er met Ahmed et al. 2026 (prospectief)', 'kandidaten', K),
    ('10.1007/s00270-011-0248-1', '21847708', 'Radioembolization of symptomatic, unresectable neuroendocrine hepatic metastases using yttrium-90 microspheres.', 'gezien_archief',
     '42 patiënten: symptoomverbetering bij 36 van 38, PR 22,5%; klein, symptoomverlichting gedekt door Kanabar (5545)', 'kandidaten', K),
    ('10.1007/s11605-008-0640-6', '18709512', 'Hepatic neuroendocrine metastases: chemo- or bland embolization?', 'gezien_archief',
     'drie centra, 100 patiënten (49 HACE, 51 HAE), ongecorrigeerd: overleving 25,5 tegen 25,7 maanden (p=0,79), morbiditeit 2,4% tegen 6,6%; zelfde boodschap als de RCT\'s en meta-analyse op de pagina', 'kandidaten', K),
    # archief niveau B (vergelijkend of groot)
    ('10.2967/jnumed.121.262561', '34475236', '90Y Radioembolization in the Treatment of Neuroendocrine Neoplasms: Results of an International Multicenter Retrospective Study.', 'afgewezen',
     'dubbel: staat al in latest (jnm.snmjournals.org/content/63/5/679)', 'archief', K),
    ('10.1007/s11864-023-01152-6', '38100020', 'Liver-Directed Therapy for Neuroendocrine Tumor Metastases in the Era of Peptide Receptor Radionuclide Therapy.', 'afgewezen',
     'dubbel: staat al in latest (pmc.ncbi.nlm.nih.gov/articles/PMC10781814)', 'archief', K),
    ('10.1016/j.jvir.2015.12.103', None, 'Embolotherapy for neuroendocrine tumor liver metastases: prognostic factors for hepatic progression-free survival and overall survival', 'afgewezen',
     'dubbel: congresabstract van Chen et al., Cardiovasc Intervent Radiol 2016, dat al op de pagina staat', 'archief', K),
    ('10.1007/s00432-025-06274-y', '40775073', 'Comparison of TACE alone versus TACE combined with synchronous ablation for neuroendocrine neoplasms with liver metastases.', 'gezien_archief',
     'geen getallen: retrospectief (46 tegen 62), abstract geeft geen overleving of PFS per groep', 'archief', K),
    ('10.3390/cancers16152703', '39123431', 'Safety and Efficacy of Peptide Receptor Radionuclide Therapy (PRRT) Following Bland Embolization for Metastatic Neuroendocrine Tumors.', 'gezien_archief',
     '171 PRRT-patiënten, 61 met eerdere TAE: graad 3-4 hepatotoxiciteit niet verschillend (p=0,548); relevant voor de volgorde, maar alleen p-waarden, geen percentages', 'archief', K),
    ('10.3390/cancers15215202', '37958376', 'Hepatic Hilar Block as an Adjunct to Transarterial Embolization of Neuroendocrine Tumors: A Retrospective Review of Safety and Efficacy.', 'gezien_archief',
     '85 patiënten, 165 sessies, maar slechts 12 met hilusblok: geen verschil in pijn of opname (2,2 tegen 2,8 dagen); te klein voor een uitspraak', 'archief', K),
    ('10.1016/j.jvir.2016.05.014', '27499157', 'Conventional versus Drug-Eluting Bead Transarterial Chemoembolization for Neuroendocrine Tumor Liver Metastases.', 'gezien_archief',
     'eencentrum, 177 behandelingen: symptoomrespons 47% na cTACE tegen 30% na DEB-TACE, postembolisatiesyndroom 67% tegen 50%; per behandeling, 1 maand; DEB-vraag gedekt door RETNET, Guiu en Makary 2023', 'archief', K),
    ('10.1016/j.jvir.2013.09.013', '24365504', 'Factors affecting periprocedural morbidity and mortality and long-term patient survival after arterial embolization of hepatic neuroendocrine metastases.', 'gezien_archief',
     '137 patiënten, 320 HAE (1996 tot 2007): 30-daagse sterfte 1% electief tegen 8,5% urgent; kandidaat voor lim bij een volgende ronde', 'archief', K),
    ('10.1080/13651820802356564', '19088924', 'Treatment response to transcatheter arterial embolization and chemoembolization in primary and metastatic tumors of the liver.', 'gezien_archief',
     'gemengde primaire en secundaire levertumoren (79), RECIST-PR 12,3%; niet NET-specifiek', 'archief', K),
    ('10.1097/00130404-200307000-00008', '12967136', 'Hepatic artery embolization and chemoembolization for treatment of patients with metastatic carcinoid tumors: the M.D. Anderson experience.', 'gezien_archief',
     'historisch (1992 tot 2000), 69 patiënten met carcinoïd; nieuwere vergelijkingen op de pagina', 'archief', K),
    ('10.1002/bjs.6587', '19358175', 'Prolonged survival after hepatic artery embolization in patients with midgut carcinoid syndrome.', 'gezien_archief',
     '107 patiënten met midgut-carcinoïdsyndroom: mediane overleving 56 maanden, complicaties 7,5%, sterfte 1,9%, herhaalde HAE mogelijk; eenarmig, Kanabar dekt dit', 'archief', K),
    ('10.1007/s00270-018-02160-y', '30627774', 'Outcomes After Transarterial Embolization of Neuroendocrine Tumor Liver Metastases Using Spherical Particles of Different Sizes.', 'gezien_archief',
     '160 patiënten: initiële respons 64% met deeltjes <100 µm tegen 42% met ≥100 µm (p=0,007), complicaties gelijk; techniekvraag, kandidaat voor results bij een volgende ronde', 'archief', K),
    ('10.1097/rlu.0000000000001818', '28832377', 'Safety and Effectiveness of 177Lu-DOTATATE Peptide Receptor Radionuclide Therapy After Regional Hepatic Embolization in Patients With Somatostatin-Expressing Neuroendocrine Tumors.', 'gezien_archief',
     '143 PRRT-patiënten met en zonder eerdere embolisatie: toxiciteit vergelijkbaar (p=0,246); gaat over PRRT, niet over embolisatie', 'archief', K),
    ('10.1016/j.jvir.2019.06.003', '31353191', 'Radioembolization-Induced Chronic Hepatotoxicity: A Single-Center Cohort Analysis.', 'gezien_archief',
     'gemengde tumoren (54% NET), 98 patiënten: chronische hepatotoxiciteit 13%, 5% sterfte door decompensatie; NET-specifieke vergelijking van dezelfde groep (Currie 2020) opgenomen', 'archief', K),
    ('10.1016/j.surg.2011.05.008', '21801968', 'Multimodality treatment of neuroendocrine liver metastases.', 'gezien_archief',
     '127 patiënten, RFA, resectie of embolisatie naar ziekte-uitbreiding gekozen; geen vergelijkbare groepen', 'archief', K),
]
for doi, pmid, titel, besluit, reden, bron, kaart in BESLUITEN:
    gz(doi, pmid, titel, besluit, reden, bron, kaart)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
TAKEN = [
    # net-embolisatie
    ('d7b43d2047', "33 maanden hoort bij RESiN (BMC Cancer 2022, pubmed.ncbi.nlm.nih.gov/35232410), niet bij Braat et al.: abstract 'Median OS was 33 months [(95% CI: 25-not reached (NR)]'. De regel noemt RESiN al bij naam; de taak koppelde het getal aan de verkeerde bron."),
    ('85f8866729', "10,7 en 29,3 staan letterlijk in het abstract van HPB 2024 (PMID 39271375), aaneengeschreven: 'improved mean PFS (21.8vs10.7 months, p = 0.002)' en '(23.3%vs29.3%, p = 0.247)'. p-notatie in de samenvatting compact gemaakt."),
    ('9ea75e2f01', "0,03, 0,04 en 0,31 staan in het abstract van Lu et al. (Surgery 2026, 10.1016/j.surg.2026.110594) zonder voorloopnul: 'P = .03', 'P = .04', 'P = .31'."),
    ('8f587b9e7a', "belasting.json net-embolisatie: opname '1 nacht' (Meloche-Dumas et al., Ann Surg Oncol 2025: 'Median length of hospital stay was 1 day (interquartile range [IQR] 1-4) for liver embolization') en herhaalbaar 'ja' (Varker et al., J Gastrointest Surg 2007: 'Repeat TACE ... is safe and offers a viable treatment option'). Verdoving en herstel bewust leeg: geen bron op de pagina noemt ze letterlijk."),
    ('17e2f3750a', "Opgenomen in latest (Bhagat et al., CVIR 2013): fase 2, 13 patiënten, bilomen 54%."),
    ('39d2c71274', "Beoordeeld, gezien_archief: 30 patiënten, ongecorrigeerd; TACE tegen TAE staat sterker op de pagina."),
    ('ec68fe1ddb', "Dubbel: de NET-Liver-Metastases Consensus (HPB) staat al in guides (sciencedirect S1365182X15311667)."),
    ('404876d148', "Staat in gezien.json als uitgesteld (2026-12-25): narratieve review, referenties niet na te lopen (OpenAlex niet bereikbaar in deze ronde)."),
    ('4dc4233893', "Zelfde publicatie als 404876d148 (Curr Oncol Rep 2026): uitgesteld tot de referenties via OpenAlex nagelopen kunnen worden."),
    ('60a7a7dbd5', "Afgewezen (zwak bewijs): 30 patiënten, exploratieve beeldvormingsvoorspeller."),
    ('21765909ae', "Opgenomen in latest (Vuong et al., Endocr Relat Cancer 2026): 27 patiënten met carcinoïde hartziekte; retrospectief, geen RCT of meta-analyse zoals de taak vermoedde."),
]
TAKEN_ANDERE_KAARTEN = [
    # getal_herleiden op andere kaarten (prioriteit 2); getal staat letterlijk in het abstract van een andere bron op dezelfde regel
    ('7aa353ca3c', "histotripsie results[4]: 6,2% van 146 procedures staat in het abstract van Poe et al. (J Vasc Interv Radiol 2026, 10.1016/j.jvir.2026.108882): 'Among 146 procedures, 9 patients (6.2%) developed Grade 1, 2, or 3 HAKI'. De taak koppelde het getal aan Liu et al."),
    ('16123898b8', "wervel-embolisatie results[1]: in het abstract van Huang et al. (Eur Radiol 2023, PMID 36449062): 'The cohort comprised 126 consecutive patients' en 'in the hypervascular and nonhypervascular groups (p = 0.01 and 0.03)'. De taak koppelde de getallen aan Thiex et al."),
    ('6d50224c99', "urineweg-drainage results[4]: 56,5% staat in het abstract van Selman Mert et al. (Actas Urol Esp 2026, 10.1016/j.acuroe.2026.501993): 'pyelonephritis occurred in 65 patients (56.5%)'."),
    ('81c6de5320', "tumorbloeding results[5]: in het abstract van Yu et al. (Br J Radiol 2024, 10.1093/bjr/tqae037): 'rebleeding, post-embolization ischaemia rates were 97.0%, 20.7%, and 7.5%'. De taak koppelde de getallen aan Tao et al."),
    ('e832779c5c', "tumorbloeding results[2]: in het abstract van Chen et al. (Jpn J Radiol 2021, 10.1007/s11604-020-01051-y): 'In the systematic review cohort of 201 patients, there was technical success in 99.0%, clinical success in 80.9%'."),
    ('a203eb6723', "thyroid-ablatie results[4]: in het abstract van Toraih et al. (Surg Oncol 2024, 10.1016/j.suronc.2024.102180): 'MWA showed ... disappearance rate (87.6 %)' en 'EA (81.8 %, 58.4 %)'."),
    ('e42fd17922', "thyroid-ablatie results[3]: de regel noemt JAMA Surg 2024 (10.1001/jamasurg.2023.5202, abstract in data/archief/screening): 'subcapsular tumor location 2 mm or less ... (hazard ratio [HR], 3.36' en 'multifocal tumors (HR, 2.27'. De taak koppelde de getallen aan Jing et al."),
    ('19e3c73536', "neurolyse results[5]: in het abstract van Matsumoto et al. (Abdom Radiol 2022, 10.1007/s00261-022-03670-7): 'diarrhea, hypotension, nausea or vomiting ... were 18% (95% CI 8-37%, ...), 16% (95% CI 2-58%, ...), 6%'."),
    ('8e28802067', "long-ablatie results[4]: 25% en 15% staan in het abstract van Fan et al. (Int J Surg 2025, 10.1097/js9.0000000000004089): 'The 3-year LTP rate was significantly higher in KRAS-mutant patients (25.0%) than wild-type (15.0%)'."),
    ('c04fd7b379', "lymfe-interventies results[4]: in het abstract van Aly et al. (J Vasc Interv Radiol 2024, 10.1016/j.jvir.2024.02.015): 'Thirty-nine patients who underwent 55 procedures' en 'Four grade 1 procedural adverse events were recorded'."),
]
for i, r in TAKEN + TAKEN_ANDERE_KAARTEN:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
        klaar.add(i)
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['opname'].get('waarde'):
    bk['opname'] = {"waarde": "1 nacht",
                    "toelichting": "\"Median length of hospital stay was 1 day (interquartile range [IQR] 1-4) for liver embolization\" (Meloche-Dumas et al., Ann Surg Oncol 2025); radio-embolisatie meestal poliklinisch (92%, J Am Coll Surg 2020)",
                    "bron": MEL}
if not bk['herhaalbaar'].get('waarde'):
    bk['herhaalbaar'] = {"waarde": "ja",
                         "toelichting": "\"Repeat TACE for patients with hepatic carcinoid metastases failing first TACE or having evidence of disease progression is safe and offers a viable treatment option\" (Varker et al., J Gastrointest Surg 2007)",
                         "bron": "https://doi.org/10.1007/s11605-007-0235-7"}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
POP = {
    norm(MEL): {"geen": True},
    norm(GUI): {"geen": True},
    norm(MAK): {"gmed": 4.9, "bewijs": ["mean largest tumor diameter measuring 4.9 ± 2.8 cm"]},
    norm(BHA): {"gmed": 5.9, "bewijs": ["mean targeted tumor size was 5.9 cm"]},
    norm(OSB): {"geen": True},
    norm(TOM): {"geen": True},
    norm(CUR): {"geen": True},
    norm(VUO): {"geen": True},
    # bestaande publicaties op de pagina zonder handmatige vastlegging (abstract nagelezen, geen groottecriterium)
    'karger.com/nen/article/96/4/294/227190': {"geen": True},
    norm(JTO): {"geen": True},
    'jnm.snmjournals.org/content/63/5/679': {"geen": True},
    'mdpi.com/2075-4418/16/1/111': {"geen": True},
    'doi.org/10.1007/s11605-007-0235-7': {"geen": True},
}
for u, v in POP.items():
    if u not in P['pubs']:
        e = dict(v)
        e['door'] = door
        P['pubs'][u] = e
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(OSB), ["tae", "chirurgie"], "embolisatie tegenover cytoreductie bij symptomatische NET-levermetastasen; retrospectief, niet gecorrigeerd"),
    (norm(CUR), ["tace", "tare"], "chemo-embolisatie tegenover radio-embolisatie bij NET, late levertoxiciteit; retrospectief, niet gecorrigeerd"),
    (norm(MEL), [], "beschrijvend cohort: embolisatie en resectie bij verschillende patiënten, geen gecorrigeerde vergelijking tussen de behandelingen"),
    (norm(GUI), [], "lipiodol-TACE tegen DEB-TACE en NET tegen HCC als risicofactoren voor galwegschade; techniekvariant binnen chemo-embolisatie"),
    ('doi.org/10.1007/s11605-007-0235-7', [], "herhaalde tegen eerste chemo-embolisatie: dezelfde behandeling, geen vergelijking tussen behandelingen"),
    ('doi.org/10.1002/bjs.9262', [], "chirurgie en/of RFA tegen een gemengde niet-chirurgische groep bij dunnedarm-NET; automatisch ten onrechte rfa+chirurgie tegen rfa"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
