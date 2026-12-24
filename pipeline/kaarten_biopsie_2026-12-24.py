#!/usr/bin/env python3
# Kaartenronde 2026-12-24, pagina biopsie (een werker, alleen deze pagina).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen:
# - VERITAS (Lentz et al., N Engl J Med 2025, 10.1056/NEJMoa2414059): abstract niet in de repo; getallen gelezen op
#   PMC12640718 en bevestigd in het verslag van ASCO Post (juni 2025). Titel volgens PubMed (PMID 40387025).
# - Dassie et al. (CVIR Oncology 2026), Klein et al. (JVIR 2026), Nuciforo et al. (Eur J Cancer 2026): abstract in
#   data/bronnen/nieuw.json. Zensen et al. (RoFo 2025, DeGIR): abstract in data/archief/screening/2025.json.
# - Chae et al. (Sci Rep 2019), Kim et al. (Radiology 2024), Marinelli et al. (Eur J Radiol 2026), Hoang et al.
#   (CVIR 2018): abstracts in data/bronnen/abstracts.json.
# - van Putten et al. (Nature Medicine 2026): 888 en 89% in het abstract volgens researchinformation.umcutrecht.nl en
#   cancer.fr; 57% en 91% (cytologie tegen biopten) niet te verifieren en daarom uit de zichtbare tekst gehaald.
import json, os, re, hashlib

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'biopsie'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    # zoals het bestand al geschreven is: indent=1, met of zonder afsluitende regelovergang
    eind = open(p, encoding='utf-8').read().endswith('\n') if os.path.exists(p) else True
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
    return u.rstrip('/')


def kaal(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', t or '')).strip()


def taak_id_regel(tekst):
    """Zelfde sleutel als pipeline/slim.py voor een getal_herleiden-taak op een resultaatregel."""
    rid = hashlib.sha1((K + '|' + kaal(tekst)).encode()).hexdigest()[:10]
    return hashlib.sha1(f'getal_herleiden|{K}|{rid}'.encode()).hexdigest()[:10]


def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == nieuw_:
            return True
        if s == oud:
            lst[i] = nieuw_
            return True
    print('NIET GEVONDEN:', str(oud)[:90])
    return False


def zet(obj, sleutel, oud, nieuw_):
    if obj.get(sleutel) == nieuw_:
        return True
    if obj.get(sleutel) == oud:
        obj[sleutel] = nieuw_
        return True
    print('NIET GEVONDEN:', sleutel, str(oud)[:80])
    return False


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
VERITAS = 'https://doi.org/10.1056/NEJMoa2414059'
DASSIE = 'https://doi.org/10.1007/s44343-026-00051-5'
KLEIN = 'https://doi.org/10.1016/j.jvir.2025.107989'
NUCIFORO = 'https://doi.org/10.1016/j.ejca.2026.116819'
ZENSEN = 'https://doi.org/10.1055/a-2600-3915'
ROFO = 'RöFo - Fortschritte auf dem Gebiet der Röntgenstrahlen und der bildgebenden Verfahren'
nieuw = [
    (
        ["Navigational Bronchoscopy or Transthoracic Needle Biopsy for Lung Nodules",
         "New England Journal of Medicine · 2025", VERITAS,
         "<b>Opzet:</b> gerandomiseerde non-inferioriteitstrial (VERITAS) bij 234 patiënten met een perifere longnodus van 10 tot 30 mm met een intermediair of hoog risico, die navigatiebronchoscopie (121) of CT-geleide transthoracale naaldbiopsie (113) kregen; de diagnose werd tot 12 maanden bevestigd. <b>Resultaten:</b> diagnostische accuratesse 79,0% (94 van 119) na navigatiebronchoscopie tegen 73,6% (81 van 110) na transthoracale biopsie, verschil 5,4 procentpunt (95% BI -6,5 tot 17,2; p=0,003 voor non-inferioriteit, p=0,17 voor superioriteit); pneumothorax 3,3% tegen 28,3% en thoraxdrain, opname of beide 0,8% tegen 11,5%. <b>Conclusie:</b> navigatiebronchoscopie was niet inferieur aan transthoracale biopsie, met minder complicaties. <b>Kanttekening:</b> ongunstig voor de percutane route op veiligheid; de diagnostische accuratesse verschilde niet significant, en de uitkomst geldt voor nodi van 10 tot 30 mm.",
         202505, "Lentz et al.", {"d": "rct", "n": 234, "cmp": 1, "t": "A"}],
        ["Navigational Bronchoscopy or Transthoracic Needle Biopsy for Lung Nodules",
         "New England Journal of Medicine · 2025", VERITAS,
         "<b>Design:</b> randomised non-inferiority trial (VERITAS) in 234 patients with a peripheral lung nodule of 10 to 30 mm at intermediate or high risk, who underwent navigational bronchoscopy (121) or CT-guided transthoracic needle biopsy (113); the diagnosis was confirmed through 12 months. <b>Results:</b> diagnostic accuracy 79.0% (94 of 119) after navigational bronchoscopy versus 73.6% (81 of 110) after transthoracic biopsy, difference 5.4 percentage points (95% CI -6.5 to 17.2; p=0.003 for non-inferiority, p=0.17 for superiority); pneumothorax 3.3% versus 28.3% and chest tube, hospital admission or both 0.8% versus 11.5%. <b>Conclusion:</b> navigational bronchoscopy was non-inferior to transthoracic biopsy, with fewer complications. <b>Caveat:</b> unfavourable for the percutaneous route on safety; diagnostic accuracy did not differ significantly, and the result applies to nodules of 10 to 30 mm.",
         202505, "Lentz et al.", {"d": "rct", "n": 234, "cmp": 1, "t": "A"}],
    ),
    (
        ["Core needle biopsy in patients with suspected lymphoproliferative disease: diagnostic yield in a large single-center cohort and procedural techniques",
         "CVIR Oncology · 2026", DASSIE,
         "<b>Opzet:</b> retrospectief eencentrumcohort (Milaan, 2010 tot 2022) van 1059 volwassen en pediatrische patiënten met verdenking op een lymfoproliferatieve aandoening, met beeldgeleide core-biopsie als eerste procedure. <b>Resultaten:</b> een conclusieve diagnose bij 1023 van 1059 patiënten (96,6%; 95% BI 95,3 tot 97,5); bij de 882 patiënten met uiteindelijk een lymfoom was de core-biopsie bij 846 (95,9%) diagnostisch zonder aanvullende procedure en hadden 36 (4,1%) alsnog een excisiebiopsie nodig; echogeleid 95,8% en CT-geleid 97,1%; geen complicaties van graad 2 of hoger (CTCAE v5). <b>Conclusie:</b> de auteurs zien core-biopsie als veilige eerste stap bij verdenking op lymfoom, met een snelle excisiebiopsie als de uitslag niet conclusief is. <b>Kanttekening:</b> retrospectief en uit één expertisecentrum.",
         202609, "Dassie et al.", {"d": "retro", "n": 1059, "mc": 0, "cmp": 0, "t": "B"}],
        ["Core needle biopsy in patients with suspected lymphoproliferative disease: diagnostic yield in a large single-center cohort and procedural techniques",
         "CVIR Oncology · 2026", DASSIE,
         "<b>Design:</b> retrospective single-centre cohort (Milan, 2010 to 2022) of 1059 adult and paediatric patients with suspected lymphoproliferative disease, with image-guided core needle biopsy as the first procedure. <b>Results:</b> a conclusive diagnosis in 1023 of 1059 patients (96.6%; 95% CI 95.3 to 97.5); in the 882 patients ultimately diagnosed with lymphoma, core biopsy was diagnostic without further procedures in 846 (95.9%) and 36 (4.1%) still required excisional biopsy; ultrasound-guided 95.8% and CT-guided 97.1%; no complications of grade 2 or higher (CTCAE v5). <b>Conclusion:</b> the authors see core biopsy as a safe first step in suspected lymphoma, with prompt excisional biopsy when the result is not conclusive. <b>Caveat:</b> retrospective and from a single expert centre.",
         202609, "Dassie et al.", {"d": "retro", "n": 1059, "mc": 0, "cmp": 0, "t": "B"}],
    ),
    (
        ["Percutaneous Adrenal Biopsies in Patients with Cancer: The Utility of Preprocedural Endocrine Workup",
         "Journal of Vascular and Interventional Radiology · 2026", KLEIN,
         "<b>Opzet:</b> retrospectief eencentrumcohort van 426 patiënten met een bekende of vermoede maligniteit die 487 CT-geleide bijnierbiopten kregen (2011 tot 2023), meestal zonder endocriene voorbereiding (die gebeurde bij 8,2%). <b>Resultaten:</b> technisch succes 99,8% (486 van 487) en diagnostisch succes 97,1% (473 van 487); bij 2,9% week de histologie af van de bekende primaire tumor; 3 nieuwe feochromocytomen (0,61%); bijwerkingen bij 9,2%, meest graad 1 tot 2, met 6 van graad 3 (4 bloedingen en 2 keer hypertensie). <b>Conclusie:</b> de auteurs vinden endocriene voorbereiding bij patiënten met kanker mogelijk niet nodig, ondanks internationale richtlijnen. <b>Kanttekening:</b> retrospectief en eencentrum; geldt voor patiënten met kanker, niet voor het toevallig gevonden bijniergezwel (vergelijk Quayle et al., Surgery 2007).",
         202601, "Klein et al.", {"d": "retro", "n": 426, "mc": 0, "cmp": 0, "t": "B"}],
        ["Percutaneous Adrenal Biopsies in Patients with Cancer: The Utility of Preprocedural Endocrine Workup",
         "Journal of Vascular and Interventional Radiology · 2026", KLEIN,
         "<b>Design:</b> retrospective single-centre cohort of 426 patients with known or suspected malignancy who underwent 487 CT-guided adrenal biopsies (2011 to 2023), mostly without endocrine workup (performed in 8.2%). <b>Results:</b> technical success 99.8% (486 of 487) and diagnostic success 97.1% (473 of 487); in 2.9% histology differed from the known primary tumour; 3 new phaeochromocytomas (0.61%); adverse events in 9.2%, mostly grade 1 to 2, with 6 of grade 3 (4 haemorrhages and 2 cases of hypertension). <b>Conclusion:</b> the authors consider endocrine workup possibly unnecessary in patients with cancer, despite international guidelines. <b>Caveat:</b> retrospective and single-centre; applies to patients with cancer, not to the incidentally found adrenal mass (compare Quayle et al., Surgery 2007).",
         202601, "Klein et al.", {"d": "retro", "n": 426, "mc": 0, "cmp": 0, "t": "B"}],
    ),
    (
        ["Quality and safety of research biopsies in oncology clinical trials",
         "European Journal of Cancer · 2026", NUCIFORO,
         "<b>Opzet:</b> retrospectief eencentrumcohort (2017 tot 2020) van 3104 onderzoeksbiopten bij 1983 patiënten met solide tumoren in klinische trials. <b>Resultaten:</b> complicaties van enige graad bij 15% van de procedures en majeure complicaties (graad 3 of hoger) bij 0,9%; gemiddeld 2,2 monsters per procedure, mediaan tumorgehalte 70%, bij 68% meer dan 50%. Echogeleiding (OR 2,48) en CT-geleiding (OR 1,56) en meerdere monsters per procedure (OR 1,71) voorspelden een monster van hoge kwaliteit; biopten van viscerale organen gaven meer majeure complicaties (OR 9,09), echogeleiding minder (OR 0,31). <b>Kanttekening:</b> eencentrum en retrospectief, bij trialdeelnemers.",
         202605, "Nuciforo et al.", {"d": "retro", "n": 1983, "mc": 0, "cmp": 0, "t": "B"}],
        ["Quality and safety of research biopsies in oncology clinical trials",
         "European Journal of Cancer · 2026", NUCIFORO,
         "<b>Design:</b> retrospective single-centre cohort (2017 to 2020) of 3104 research biopsy procedures in 1983 patients with solid tumours in clinical trials. <b>Results:</b> complications of any grade in 15% of procedures and major complications (grade 3 or higher) in 0.9%; on average 2.2 samples per procedure, median tumour content 70%, with 68% above 50%. Ultrasound guidance (OR 2.48), CT guidance (OR 1.56) and multiple samples per procedure (OR 1.71) predicted a high-quality sample; biopsies of visceral organs carried more major complications (OR 9.09), ultrasound guidance fewer (OR 0.31). <b>Caveat:</b> single-centre and retrospective, in trial participants.",
         202605, "Nuciforo et al.", {"d": "retro", "n": 1983, "mc": 0, "cmp": 0, "t": "B"}],
    ),
    (
        ["Current Use, Effectiveness, and Safety of Image-Guided Bone Biopsies: Insights from the Registry of the German Society for Interventional Radiology and Minimally Invasive Therapy (DeGIR) Data 2018-2022",
         ROFO + " · 2025", ZENSEN,
         "<b>Opzet:</b> analyse van het prospectief bijgehouden, vrijwillige register van de Duitse vereniging voor interventieradiologie (DeGIR): 17.397 beeldgeleide diagnostische botpuncties in 214 centra in Duitsland, Oostenrijk en Zwitserland (2018 tot 2022), 34% poliklinisch. <b>Resultaten:</b> technisch succes 98,9% (17.201 van 17.397) en histologisch representatief 93,2% (10.316 van 11.071); poliklinisch technisch succes 99,3% tegen 98,6% klinisch (p<0,0001), maar representatief 91,1% tegen 93,5% (p=0,001); complicaties 0,62% (108), de majeure vooral parenchymbloeding. <b>Kanttekening:</b> vrijwillige registratie; technisch succes is de plaatsing van de naald in de laesie, geen diagnostische uitslag, en de representativiteit was bekend bij 11.071 puncties.",
         202505, "Zensen et al.", {"d": "prosp", "n": 17397, "mc": 1, "cmp": 0, "t": "C"}],
        ["Current Use, Effectiveness, and Safety of Image-Guided Bone Biopsies: Insights from the Registry of the German Society for Interventional Radiology and Minimally Invasive Therapy (DeGIR) Data 2018-2022",
         ROFO + " · 2025", ZENSEN,
         "<b>Design:</b> analysis of the prospectively maintained, voluntary registry of the German Society for Interventional Radiology (DeGIR): 17,397 image-guided diagnostic bone punctures in 214 centres in Germany, Austria and Switzerland (2018 to 2022), 34% as outpatients. <b>Results:</b> technical success 98.9% (17,201 of 17,397) and histological representativeness 93.2% (10,316 of 11,071); outpatient technical success 99.3% versus 98.6% for inpatients (p<0.0001), but representativeness 91.1% versus 93.5% (p=0.001); complications 0.62% (108), the major ones mainly parenchymal bleeding. <b>Caveat:</b> voluntary registration; technical success is placement of the needle in the lesion, not a diagnostic result, and representativeness was known for 11,071 punctures.",
         202505, "Zensen et al.", {"d": "prosp", "n": 17397, "mc": 1, "cmp": 0, "t": "C"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    titels = {r[0].lower() for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand and rn[0].lower() not in titels:
        nl['latest'].append(rn)
        en['latest'].append(re_)

# ---------- 1b. Bewijskrachtelement aanvullen waar het ontbrak (n uit het abstract) ----------
for taal in (nl, en):
    for r in taal['core']:
        if norm(r[2]) == norm('https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0323695') and len(r) > 6 and r[6] is None:
            r[6] = {"d": "retro", "n": 12117, "mc": 1, "cmp": 0, "t": "C"}   # 12117 biopsieen in 194 centra
        if norm(r[2]) == norm('https://link.springer.com/article/10.1007/s00330-022-09011-y') and len(r) > 6 and r[6] is None:
            r[6] = {"d": "retro", "n": 65, "mc": 0, "cmp": 0, "t": "B"}      # 65 scleroserende botbiopten

# ---------- 2. Tekstwijzigingen (zes) ----------
# (1) results[0] en res_groepen 'mol': cytologie 57% tegen 91% niet te verifieren in abstract of opgehaalde pagina (taak 55048b11bc)
R0_NL_OUD = "<b>Moleculaire diagnostiek</b>: gepoold 89,5% geschikt bij niet-kleincellig longcarcinoom (Marinelli et al., Eur J Radiol 2026); whole genome sequencing geslaagd bij 89% van 888 monsters, cytologie 57% tegen 91% voor biopten (van Putten et al., Nature Medicine 2026); een protocol van tien passages bracht de geschiktheid van 69% naar 92% (Hoang et al., CVIR 2018)."
R0_NL = "<b>Moleculaire diagnostiek</b>: gepoold 89,5% geschikt bij niet-kleincellig longcarcinoom (Marinelli et al., Eur J Radiol 2026); whole genome sequencing geslaagd bij 89% van 888 monsters (van Putten et al., Nature Medicine 2026); een protocol van tien passages bracht de geschiktheid van 69% naar 92% (Hoang et al., CVIR 2018)."
R0_EN_OUD = "<b>Molecular profiling</b>: pooled 89.5% adequate in non-small cell lung cancer (Marinelli et al., Eur J Radiol 2026); whole genome sequencing succeeded in 89% of 888 samples, cytology 57% versus 91% for biopsies (van Putten et al., Nature Medicine 2026); a ten-pass protocol raised adequacy from 69% to 92% (Hoang et al., CVIR 2018)."
R0_EN = "<b>Molecular profiling</b>: pooled 89.5% adequate in non-small cell lung cancer (Marinelli et al., Eur J Radiol 2026); whole genome sequencing succeeded in 89% of 888 samples (van Putten et al., Nature Medicine 2026); a ten-pass protocol raised adequacy from 69% to 92% (Hoang et al., CVIR 2018)."
vervang_lijst(nl['results'], R0_NL_OUD, R0_NL)
vervang_lijst(en['results'], R0_EN_OUD, R0_EN)
for taal, oud, nieuw_ in (
        (nl, "888 monsters in Nederland; cytologie 57% tegen 91% voor biopten en resectiepreparaten (van Putten et al., Nature Medicine 2026)",
             "888 monsters in Nederland (van Putten et al., Nature Medicine 2026)"),
        (en, "888 samples in the Netherlands; cytology 57% versus 91% for biopsies and resection specimens (van Putten et al., Nature Medicine 2026)",
             "888 samples in the Netherlands (van Putten et al., Nature Medicine 2026)")):
    g = next(g for g in taal['res_groepen'] if g['id'] == 'mol')
    r = next((r for r in g['regels'] if r.get('b') in (oud, nieuw_)), None)
    if r:
        r['b'] = nieuw_
    else:
        print('NIET GEVONDEN: mol-regel')

# (2) results[1] en res_groepen 'long': diagnostische opbrengst 94,1% (Kim) staat niet in het abstract; vervangen door
#     het gepoolde niet-diagnostische percentage uit de meta-analyse van Chae et al. (abstract), Kim blijft voor pneumothorax.
R1_NL_OUD = "<b>Long</b>: diagnostisch bij 94,1% van 827 coaxiale biopsieën, pneumothorax 20,7%, zonder verband met het aantal cores (Kim et al., Radiology 2024); majeure complicaties 5,7% in een meta-analyse (Heerink et al., Eur Radiol 2017)."
R1_NL = "<b>Long</b>: niet-diagnostisch gepoold 6,8% van 35.059 biopsieën (Chae et al., Sci Rep 2019); pneumothorax 20,7% bij 827 coaxiale biopsieën, zonder verband met het aantal cores (Kim et al., Radiology 2024); majeure complicaties 5,7% in een meta-analyse (Heerink et al., Eur Radiol 2017)."
R1_EN_OUD = "<b>Lung</b>: diagnostic in 94.1% of 827 coaxial biopsies, pneumothorax 20.7%, with no association with core number (Kim et al., Radiology 2024); major complications 5.7% in a meta-analysis (Heerink et al., Eur Radiol 2017)."
R1_EN = "<b>Lung</b>: non-diagnostic in a pooled 6.8% of 35,059 biopsies (Chae et al., Sci Rep 2019); pneumothorax 20.7% in 827 coaxial biopsies, with no association with core number (Kim et al., Radiology 2024); major complications 5.7% in a meta-analysis (Heerink et al., Eur Radiol 2017)."
vervang_lijst(nl['results'], R1_NL_OUD, R1_NL)
vervang_lijst(en['results'], R1_EN_OUD, R1_EN)
LONG = {
    'nl': ({"m": "Diagnostische opbrengst, coaxiaal", "g": "94,1%", "b": "827 biopsieën; pneumothorax 20,7%, thoraxdrain 3,9%, niet meer per extra core (Kim et al., Radiology 2024)"},
           {"m": "Niet-diagnostische uitslag", "g": "6,8%", "b": "Meta-analyse van 143 studies, 35.059 biopsieën (Chae et al., Sci Rep 2019)"},
           "Meta-analyse, 8133 procedures (Heerink et al., Eur Radiol 2017)",
           "Meta-analyse, 8133 procedures (Heerink et al., Eur Radiol 2017); pneumothorax 20,7% en thoraxdrain 3,9% bij 827 coaxiale biopsieën, niet meer per extra core (Kim et al., Radiology 2024)"),
    'en': ({"m": "Diagnostic yield, coaxial", "g": "94.1%", "b": "827 biopsies; pneumothorax 20.7%, chest tube 3.9%, no increase per extra core (Kim et al., Radiology 2024)"},
           {"m": "Non-diagnostic result", "g": "6.8%", "b": "Meta-analysis of 143 studies, 35,059 biopsies (Chae et al., Sci Rep 2019)"},
           "Meta-analysis, 8133 procedures (Heerink et al., Eur Radiol 2017)",
           "Meta-analysis, 8133 procedures (Heerink et al., Eur Radiol 2017); pneumothorax 20.7% and chest tube 3.9% in 827 coaxial biopsies, no increase per extra core (Kim et al., Radiology 2024)"),
}
for t, (kim_oud, chae, hb_oud, hb_nieuw) in LONG.items():
    g = next(g for g in c[t]['res_groepen'] if g['id'] == 'long')
    for i, r in enumerate(g['regels']):
        if r == kim_oud:
            g['regels'][i] = chae
        if r.get('b') == hb_oud:
            r['b'] = hb_nieuw
    if chae not in g['regels'] or not any(r.get('b') == hb_nieuw for r in g['regels']):
        print('NIET GEVONDEN: long-regels', t)

# (3) vgl_sam 'biopsie|endoscopisch' (pagina-niveau): VERITAS erbij, en cureren tot binnen 60 woorden
zet(nl['vgl_sam'], 'biopsie|endoscopisch',
    "Een meta-analyse bij pancreaslaesies vond percutaan een hogere gepoolde sensitiviteit dan via EUS (89,6% tegen 80,6%) bij gelijke specificiteit; percutaan werden vaker grotere tumoren gebiopteerd (Paramythiotis et al., J Clin Med 2024). Bij perifere longlaesies was CT-geleide biopsie in een kleine RCT vaker diagnostisch dan EBUS met geleidehuls bij laesies kleiner dan 2 cm (80% tegen 50%), met meer pneumothorax (Intern Med J 2012).",
    "VERITAS-trial, longnodi van 10 tot 30 mm: diagnostische accuratesse van CT-geleide biopsie 73,6% versus 79,0% voor navigatiebronchoscopie, die niet inferieur was (p=0,003); pneumothorax 28,3% versus 3,3% (Lentz et al., N Engl J Med 2025). Onder 2 cm vaker diagnostisch dan EBUS in een kleine RCT (80% tegen 50%). Pancreas: gepoolde sensitiviteit 89,6% tegen 80,6% voor EUS (meta-analyse).")
zet(en['vgl_sam'], 'biopsie|endoscopisch',
    "A meta-analysis of pancreatic lesions found higher pooled sensitivity percutaneously than via EUS (89.6% versus 80.6%) with similar specificity; larger tumours were more often biopsied percutaneously (Paramythiotis et al., J Clin Med 2024). In peripheral lung lesions a small RCT found CT-guided biopsy more often diagnostic than EBUS with guide sheath in lesions smaller than 2 cm (80% versus 50%), with more pneumothorax (Intern Med J 2012).",
    "VERITAS trial, lung nodules of 10 to 30 mm: diagnostic accuracy of CT-guided biopsy 73.6% versus 79.0% for navigational bronchoscopy, which was non-inferior (p=0.003); pneumothorax 28.3% versus 3.3% (Lentz et al., N Engl J Med 2025). Below 2 cm more often diagnostic than EBUS in a small RCT (80% versus 50%). Pancreas: pooled sensitivity 89.6% versus 80.6% for EUS (meta-analysis).")

# (4) res_groepen 'long', vgl_sam 'biopsie|endoscopisch': VERITAS als sterkste bron voorop
LVGL = {
    'nl': ({"k": "Bij perifere longlaesies <span class=\"irplus\">vaker diagnostisch bij laesies kleiner dan 2 cm</span> dan EBUS met geleidehuls (80% tegen 50%; p=0,05), maar met meer pneumothorax (10 tegen 3; p=0,02).",
            "n": "Eén kleine gerandomiseerde trial (64 deelnemers, 57 geëvalueerd); ernstig COPD en laesies tegen pleura of hilus uitgesloten (Intern Med J 2012). Dit berust op één studie."},
           {"k": "Bij perifere longnodi van 10 tot 30 mm was navigatiebronchoscopie in een RCT niet inferieur aan CT-geleide biopsie (diagnostische accuratesse 73,6% versus 79,0%; p=0,003; VERITAS, Lentz et al., N Engl J Med 2025); in een kleinere RCT was CT-geleide biopsie <span class=\"irplus\">vaker diagnostisch bij laesies kleiner dan 2 cm</span> dan EBUS met geleidehuls (80% tegen 50%; p=0,05).",
            "b": "Meer belasting bij de percutane route: pneumothorax 28,3% tegen 3,3% en thoraxdrain, opname of beide 11,5% tegen 0,8% (VERITAS); in de kleinere RCT pneumothorax 10 tegen 3 (p=0,02).",
            "n": "Twee RCT's: VERITAS (234 patiënten) en een kleine trial (64 deelnemers, 57 geëvalueerd; ernstig COPD en laesies tegen pleura of hilus uitgesloten; Intern Med J 2012)."}),
    'en': ({"k": "In peripheral lung lesions <span class=\"irplus\">more often diagnostic in lesions smaller than 2 cm</span> than EBUS with guide sheath (80% versus 50%; p=0.05), but with more pneumothorax (10 versus 3; p=0.02).",
            "n": "One small randomised trial (64 participants, 57 evaluated); severe COPD and lesions touching pleura or hilum excluded (Intern Med J 2012). This rests on a single study."},
           {"k": "In peripheral lung nodules of 10 to 30 mm, navigational bronchoscopy was non-inferior to CT-guided biopsy in an RCT (diagnostic accuracy 73.6% versus 79.0%; p=0.003; VERITAS, Lentz et al., N Engl J Med 2025); in a smaller RCT CT-guided biopsy was <span class=\"irplus\">more often diagnostic in lesions smaller than 2 cm</span> than EBUS with guide sheath (80% versus 50%; p=0.05).",
            "b": "Higher burden with the percutaneous route: pneumothorax 28.3% versus 3.3% and chest tube, admission or both 11.5% versus 0.8% (VERITAS); in the smaller RCT pneumothorax 10 versus 3 (p=0.02).",
            "n": "Two RCTs: VERITAS (234 patients) and a small trial (64 participants, 57 evaluated; severe COPD and lesions touching pleura or hilum excluded; Intern Med J 2012)."}),
}
for t, (oud, nieuw_) in LVGL.items():
    g = next(g for g in c[t]['res_groepen'] if g['id'] == 'long')
    zet(g['vgl_sam'], 'biopsie|endoscopisch', oud, nieuw_)

# (5) res_noot: VERITAS bij de RCT's van percutane tegen endoscopische bemonstering
zet(nl, 'res_noot',
    "Het bewijs komt uit grote series, registers en meta-analyses van niet-gerandomiseerde studies; de RCT's vergelijken vormen van geleiding, naaldtype of percutane tegen endoscopische bemonstering (Intern Med J 2012), niet naald- met chirurgische biopsie. Studies naar recidief na longbiopsie zijn observationeel en niet eenduidig (Hong et al., Thorax 2021; Ahn et al., Radiology 2025).",
    "Het bewijs komt uit grote series, registers en meta-analyses van niet-gerandomiseerde studies; de RCT's vergelijken vormen van geleiding, naaldtype of percutane tegen endoscopische bemonstering (Intern Med J 2012; VERITAS, N Engl J Med 2025), niet naald- met chirurgische biopsie. Studies naar recidief na longbiopsie zijn observationeel en niet eenduidig (Hong et al., Thorax 2021; Ahn et al., Radiology 2025).")
zet(en, 'res_noot',
    "The evidence comes from large series, registries and meta-analyses of non-randomised studies; the RCTs compare forms of guidance, needle type or percutaneous versus endoscopic sampling (Intern Med J 2012), not needle with surgical biopsy. Studies of recurrence after lung biopsy are observational and inconsistent (Hong et al., Thorax 2021; Ahn et al., Radiology 2025).",
    "The evidence comes from large series, registries and meta-analyses of non-randomised studies; the RCTs compare forms of guidance, needle type or percutaneous versus endoscopic sampling (Intern Med J 2012; VERITAS, N Engl J Med 2025), not needle with surgical biopsy. Studies of recurrence after lung biopsy are observational and inconsistent (Hong et al., Thorax 2021; Ahn et al., Radiology 2025).")

# (6) alts 'Endoscopische bemonstering': navigatiebronchoscopie als gelijkwaardige route bij perifere longnodi (VERITAS)
for taal, oud, nieuw_ in (
        (nl, "Bij laesies in of direct naast de tractus digestivus of de luchtwegen, zoals pancreas (EUS) en mediastinale klieren (EBUS).",
             "Bij laesies in of direct naast de tractus digestivus of de luchtwegen, zoals pancreas (EUS) en mediastinale klieren (EBUS); bij perifere longnodi van 10 tot 30 mm was navigatiebronchoscopie in een RCT niet inferieur, met minder pneumothorax (VERITAS; Lentz et al., N Engl J Med 2025)."),
        (en, "For lesions in or directly adjacent to the digestive tract or airways, such as the pancreas (EUS) and mediastinal nodes (EBUS).",
             "For lesions in or directly adjacent to the digestive tract or airways, such as the pancreas (EUS) and mediastinal nodes (EBUS); in peripheral lung nodules of 10 to 30 mm navigational bronchoscopy was non-inferior in an RCT, with less pneumothorax (VERITAS; Lentz et al., N Engl J Med 2025).")):
    a = next((a for a in taal['alts'] if a[1] in (oud, nieuw_)), None)
    if a:
        a[1] = nieuw_
    else:
        print('NIET GEVONDEN: alts endoscopisch')

# ---------- 3. Per-studieregel en groepskoppeling voor VERITAS ----------
VK = norm(VERITAS)
nl['vgl_res'].setdefault(VK, "Diagnostische accuratesse 73,6% (81 van 110) na transthoracale biopsie tegen 79,0% (94 van 119) na navigatiebronchoscopie, die niet inferieur was (p=0,003); pneumothorax 28,3% tegen 3,3%.")
en['vgl_res'].setdefault(VK, "Diagnostic accuracy 73.6% (81 of 110) after transthoracic biopsy versus 79.0% (94 of 119) after navigational bronchoscopy, which was non-inferior (p=0.003); pneumothorax 28.3% versus 3.3%.")
for taal in (nl, en):
    taal['vgl_pop'].setdefault(VK, 'long')

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

GEZIEN = [
[
"10.21037/qims-2024-2975",
"41816046",
"Correlation between positive biopsy rates and contrast-enhanced ultrasound findings in patients with pancreatic cancer: a retrospective analysis of percutaneous ultrasound-guided fine-needle aspiration",
"gezien_archief",
"eencentrum, factoren voor punctiesucces bij pancreas-FNA; kaart heeft meta-analyse percutaan tegen EUS",
"archief"
],
[
"10.1177/10225536261439408",
"41937504",
"Predictors of re-biopsy in percutaneous musculoskeletal tumor biopsies: A single-center retrospective cohort study",
"gezien_archief",
"eencentrum, voorspellers van herbiopsie; bot en weke delen al gedekt door Winkler, Weigl en DeGIR-register",
"archief"
],
[
"10.1016/j.anndiagpath.2026.152607",
"41520489",
"Percutaneous renal mass biopsies with no viable lesional cells - Recognizing different histologic patterns can help predict nondiagnostic vs. true negative biopsy and guide clinical management",
"gezien_archief",
"pathologische patronen bij niet-diagnostisch nierbiopt; kaart heeft meta-analyses Mjaess en Stokes",
"archief"
],
[
"10.1016/j.acra.2026.02.033",
"41935848",
"Comparative Evaluation of Four-Group Matched Design: Transoral Versus Percutaneous Core Needle Biopsy with Conventional Ultrasound and Contrast-Enhanced Ultrasound Guidance for Oropharyngeal and Adjacent Space Lesions",
"gezien_archief",
"hoofd-halsniche, transoraal tegen percutaan, eencentrum, gematcht retrospectief",
"archief"
],
[
"10.1007/s44343-026-00051-5",
None,
"Core needle biopsy in patients with suspected lymphoproliferative disease: diagnostic yield in a large single-center cohort and procedural techniques",
"opgenomen",
"grootste cohort core-biopsie bij verdenking lymfoom (1059 patiënten), conclusief 96,6%; geverifieerd in abstract; latest",
"archief"
],
[
"10.1177/20584601261424494",
"41800182",
"A retrospective study on diagnostic yield, tumor types, and complications of CT-guided bone biopsies",
"gezien_archief",
"eencentrum botbiopsie (473 patiënten); groter bewijs op kaart (Winkler, DeGIR-register)",
"archief"
],
[
"10.1002/jcu.70177",
"41527163",
"Diagnostic Value of Percutaneous Ultrasound-Guided Core Needle Biopsy for Pancreatic Lesions: A Retrospective Study of 796 Cases",
"gezien_archief",
"eencentrum echogeleide pancreasbiopsie (777); meta-analyse op kaart",
"archief"
],
[
"10.1016/j.jvir.2025.107989",
"41490768",
"Percutaneous Adrenal Biopsies in Patients with Cancer: The Utility of Preprocedural Endocrine Workup",
"opgenomen",
"JVIR 2026, 487 CT-geleide bijnierbiopten bij kanker: diagnostisch 97,1%, graad 3 bij 6; nuanceert Quayle 2007; latest",
"archief"
],
[
"10.1016/j.ejca.2026.116819",
"42214824",
"Quality and safety of research biopsies in oncology clinical trials",
"opgenomen",
"3104 onderzoeksbiopten bij 1983 patiënten, majeure complicaties 0,9%, echo onafhankelijk minder majeure complicaties; latest",
"archief"
],
[
"10.1002/jso.70427",
"42954045",
"An Analysis of CT-Guided Percutaneous Core Needle Biopsy of Tibial Lesions: How Successful Are We?",
"gezien_archief",
"klein (43 CT-geleide biopten van de tibia, 58,1% diagnostisch); twijfelgeval, zie verslag",
"archief"
],
[
"10.1177/08927790261510835",
"43114706",
"Ultrasound-Guided Percutaneous Renal Mass Biopsy: Diagnostic Yield and Safety over 12 Years at a Large Tertiary Center",
"gezien_archief",
"eencentrum nierbiopsie (709); meta-analyses op kaart",
"archief"
],
[
"10.1186/s13058-025-02212-5",
"41639723",
"Associations of local breast density with patient characteristics and risk of breast cancer among women undergoing diagnostic breast biopsy",
"afgewezen",
"buiten IR: borstdensiteit als risicofactor, geen biopsie-uitkomst",
"archief"
],
[
"10.1186/s12891-026-09498-2",
"41545990",
"Diagnostic value and related factors of ultrasound-guided percutaneous needle biopsy in bone lesions suspicious for tumor",
"gezien_archief",
"eencentrum echogeleide botbiopsie (345)",
"archief"
],
[
"10.3390/curroncol33040192",
"42041711",
"Percutaneous Image-Guided Non-Target Renal Biopsy in Cancer Patients: A Tertiary Cancer Center Experience",
"afgewezen",
"buiten kaart: niet-gerichte nierbiopsie voor nierfunctie, geen tumorbiopsie",
"archief"
],
[
"10.18295/2075-0528.2980",
"41924208",
"Computed Tomography-Guided Percutaneous Core Needle Biopsy of Lung Lesions: Factors influencing diagnostic yield and complications",
"afgewezen",
"zwak bewijs: eencentrum, 105 patiënten",
"archief"
],
[
"10.1007/s00256-026-05444-4",
"43043429",
"Ultrasound-guided biopsy for osteolytic lesions of the appendicular skeleton without extra-osseous component",
"gezien_archief",
"echo tegen CT bij osteolytische laesies, 100 patiënten",
"archief"
],
[
"10.1016/j.ejrad.2026.112827",
"41921241",
"Comparison of cone beam CT and conventional CT guided pediatric spine biopsies",
"gezien_archief",
"stralingsdosis cone-beam CT tegen CT bij kinderen; techniek tegen techniek",
"archief"
],
[
"10.1016/j.ejrad.2026.112809",
"41903375",
"CEUS-guided percutaneous core needle biopsy for peritoneal lesions: A 10-year retrospective study on initial diagnostic yield and associated factors",
"gezien_archief",
"CEUS-geleide peritoneumbiopsie (253); kaart heeft peritoneumbiopsie",
"archief"
],
[
"10.1007/s11547-026-02201-4",
"41886172",
"Environmental impact of percutaneous core-needle breast biopsy in 101 Senonetwork Italian breast cancer centers",
"afgewezen",
"buiten kaart: enquête milieu-impact mammabiopsie",
"archief"
],
[
"10.4329/wjr.125901",
"42964659",
"Diagnostic performance of computed tomography-guided percutaneous bone biopsy in musculoskeletal oncology: A single-center cohort study",
"afgewezen",
"zwak bewijs: 64 procedures eencentrum",
"archief"
],
[
"10.1016/j.crad.2026.107499",
"42981980",
"Ultrasound-guided microwave ablation for biopsy-proven breast fibroadenomas ≤3 cm: clinical, imaging, and safety outcomes at 12-month follow-up",
"afgewezen",
"buiten kaart: ablatie van fibroadenomen",
"archief"
],
[
"10.1111/tid.70217",
"41992574",
"Lung Biopsies in Patients Referred for Allogeneic Hematopoietic Cell Transplantation: Diagnostic Accuracy, Diagnostic Yield, and Clinical Utility",
"afgewezen",
"geen oncologie: longbiopsie bij infectie na stamceltransplantatie",
"archief"
],
[
"10.1016/j.jacr.2025.05.008",
"40373985",
"Impact of the COVID-19 Pandemic on Breast Biopsy Delays: Factors Contributing to Disparities Across Prepandemic, Shutdown, and Postshutdown Periods",
"afgewezen",
"buiten IR: zorgvertraging tijdens COVID-19",
"archief"
],
[
"10.1159/000544794",
"40418928",
"Ultrasonography-Guided Core-Needle Biopsy for Newly Diagnosed Large B-Cell Lymphomas: Analysis on Diagnostic Efficacy and Safety in an Italian Retrospective Study",
"gezien_archief",
"echogeleide core-biopsie bij grootcellig B-cellymfoom (800); groter recenter cohort Dassie et al. opgenomen",
"archief"
],
[
"10.1177/10225536251411641",
"41449833",
"Diagnostic accuracy and safety of core needle biopsy for musculoskeletal lesions: A retrospective cohort study from a tertiary referral center",
"gezien_archief",
"eencentrum core-biopsie bot en weke delen (426)",
"archief"
],
[
"10.21037/jtd-2025-1727",
"41522103",
"Impacting factors of diagnostic accuracy of ultrasound-guided percutaneous core needle biopsy in mediastinal lesions: an analysis with 622 cases",
"gezien_archief",
"echogeleide mediastinumbiopsie (622), factoren accuratesse",
"archief"
],
[
"10.1186/s12890-025-03872-x",
"40817041",
"The association between core number and complications in ultrasound-guided percutaneous lung core needle biopsy for subpleural primary lung cancer: a retrospective study",
"gezien_archief",
"echogeleide subpleurale longbiopsie (1151): aantal cores niet geassocieerd met complicaties; bevestigt Kim et al. op kaart",
"archief"
],
[
"10.1002/cam4.71228",
"41020334",
"A Multicenter Study on Unnecessary Rebiopsies in CT-Guided Percutaneous Transthoracic Needle Biopsy of Pulmonary Lesions",
"gezien_archief",
"multicentrisch 12.882 longbiopten, herbiopsie 6,5%; ondersteunt meerdere cores, al onderbouwd op kaart",
"archief"
],
[
"10.1016/j.urolonc.2025.09.001",
"41047326",
"IsoPSA density improves risk stratification and biopsy decision-making for clinically significant prostate cancer",
"afgewezen",
"buiten IR: biomarker prostaatcarcinoom",
"archief"
],
[
"10.1055/a-2600-3915",
"40409284",
"Current Use, Effectiveness, and Safety of Image-Guided Bone Biopsies: Insights from the Registry of the German Society for Interventional Radiology and Minimally Invasive Therapy (DeGIR) Data 2018-2022",
"opgenomen",
"DeGIR-register 17.397 botbiopten in 214 centra: technisch succes 98,9%, representatief 93,2%, complicaties 0,62%; latest",
"archief"
],
[
"10.1177/15579883251315099",
"40018864",
"Variation in Clinically Significant Prostate Cancer on Fusion Biopsy of PI-RADS 3-5 Lesions Based on Ethnicity",
"afgewezen",
"buiten IR: prevalentie prostaatcarcinoom per etniciteit",
"archief"
],
[
"10.1093/jbi/wbaf036",
"41183358",
"Vacuum-assisted Biopsy and Surgical Correlation in HER2-positive and Triple-Negative Breast Cancer Subtypes in MRI Responders After Neoadjuvant Systemic Therapy. BISUCO TRIAL",
"afgewezen",
"buiten kaart: vacuümbiopsie mamma na neoadjuvante therapie, 25 patiënten",
"archief"
],
[
"10.21037/qims-2025-1246",
"41367767",
"Dual-energy CT multiparametric analysis improves diagnostic accuracy and reduces complications in percutaneous transthoracic needle biopsy",
"afgewezen",
"zwak bewijs: techniekstudie dual-energy CT, eencentrum",
"archief"
],
[
"10.21037/jtd-24-1812",
"40223984",
"Comparison of laser-guided technology and conventional manual percutaneous lung biopsy: a single-center retrospective study",
"afgewezen",
"zwak bewijs: lasergeleiding, eencentrum 141",
"archief"
],
[
"10.1016/j.chpulm.2025.100201",
"42548507",
"Combined Ultrasound-Guided Thoracentesis, Percutaneous Pleural Biopsy, and Indwelling Pleural Catheter Insertion as the First Intervention in Patients With High Likelihood of Malignant Pleural Effusion",
"afgewezen",
"buiten kaart: pleurakatheter bij maligne effusie (effusie-drainage), 16 patiënten",
"archief"
],
[
"10.1016/j.urolonc.2025.09.002",
"41016893",
"Diagnostic accuracy of percutaneous renal mass biopsy in patients undergoing robot-assisted partial nephrectomy for localized renal cell carcinoma",
"gezien_archief",
"accuratesse nierbiopt voor subtype en graad (275)",
"archief"
],
[
"10.1016/j.acra.2025.01.021",
"39934080",
"Outcomes of CT-Guided Percutaneous Transthoracic Needle Biopsy of Cavitary Pulmonary Nodules",
"gezien_archief",
"CT-geleide biopsie caviterende longnodi (202)",
"archief"
],
[
"10.2147/copd.s530756",
"40672057",
"Novel Laser System-Assisted CT-Guided Percutaneous Transthoracic Lung Biopsy in Patients with COPD Combined with Pulmonary Nodules",
"afgewezen",
"zwak bewijs: 30 patiënten",
"archief"
],
[
"10.1007/s00259-025-07338-4",
"40414994",
"PSMA radioligand uptake correlates with PSMA expression in high-grade glioma and brain metastasis: insights from a prospective PET-MRI guided multiregional biopsy study",
"afgewezen",
"buiten IR: PET-onderzoek met neurochirurgische biopten",
"archief"
],
[
"10.1016/j.resinv.2025.09.004",
"40945332",
"Efficacy and feasibility of percutaneous needle biopsy in molecular profiling of thoracic cancers via next-generation sequencing",
"gezien_archief",
"NGS-haalbaarheid percutane thoraxbiopsie (285); Marinelli-meta-analyse op kaart",
"archief"
],
[
"10.1016/j.jacr.2025.11.014",
"41242583",
"Evaluating the Association Between Allostatic Load and Malignancy on Image-Guided Breast Biopsy",
"afgewezen",
"buiten IR: allostatische belasting en mammapathologie",
"archief"
],
[
"10.1067/j.cpradiol.2025.09.019",
"41062338",
"Image-guided core needle biopsy for soft tissue sarcomas: Diagnostic accuracy in determining grade and malignant potential",
"gezien_archief",
"core-biopsie wekedelensarcoom graad (83)",
"archief"
],
[
"10.21037/jtd-2025-105",
"40809215",
"Synchronous percutaneous microwave ablation combined with percutaneous biopsy for highly suspected malignant pulmonary nodules: a retrospective study",
"afgewezen",
"buiten kaart: gelijktijdige microwaveablatie en biopsie (long-ablatie)",
"archief"
],
[
"10.21037/qims-24-1104",
"39995703",
"The value of contrast-enhanced ultrasound fusion imaging in percutaneous liver biopsy for liver lesions invisible on conventional B-mode ultrasound",
"afgewezen",
"zwak bewijs: 70 patiënten, fusietechniek",
"archief"
],
[
"10.1097/rct.0000000000001753",
"40262732",
"Imaging Features and Reliability of Percutaneous Biopsy of Metanephric Adenoma of the Kidney",
"afgewezen",
"zwak bewijs: zeldzame entiteit, kleine serie",
"archief"
],
[
"10.1097/rct.0000000000001772",
"40569010",
"Superior Performance of Synchronized Percutaneous Microwave Ablation and Immediate Percutaneous Biopsy for Highly Suspected Malignant Pulmonary Ground-Glass Nodules",
"afgewezen",
"buiten kaart: gelijktijdige microwaveablatie en biopsie (long-ablatie)",
"archief"
],
[
"10.1055/s-0045-1808259",
"41523342",
"CT-Guided Percutaneous Core Needle Biopsy of Small Pulmonary Nodules (< 2 cm): How Efficient is it as a Diagnostic Tool in Ruling Out Metastatic Disease?",
"gezien_archief",
"CT-geleide biopsie kleine longnodi (169)",
"archief"
],
[
"10.1186/s40644-025-00901-0",
"40544289",
"Efficacy and safety in synchronous core-needle biopsy and cryoablation for highly suspicious malignant pulmonary nodule",
"afgewezen",
"buiten kaart: gelijktijdige cryoablatie en biopsie (long-ablatie)",
"archief"
],
[
"10.3389/fneph.2025.1615779",
"40842646",
"The safety of percutaneous renal biopsy for acute kidney injury in metastatic renal cell cancer patients with reduced nephron mass",
"afgewezen",
"buiten kaart: nierfunctiebiopsie bij acute nierschade",
"archief"
],
[
"10.7759/cureus.98400",
"41487749",
"Liver Biopsy During Pregnancy: A Review",
"afgewezen",
"zwak bewijs: narratief overzicht",
"archief"
],
[
"10.1007/s11547-025-02087-8",
"40971097",
"Accuracy and safety of percutaneous CT-guided pancreatic biopsies",
"afgewezen",
"zwak bewijs: 90 patiënten",
"archief"
],
[
"10.4329/wjr.v17.i5.104808",
"40503478",
"Computed tomography-guided percutaneous biopsy for assessing tumor heterogeneity in neuroendocrine tumor metastases to the liver",
"gezien_archief",
"tumorheterogeniteit Ki-67 bij NET-levermetastasen (92)",
"archief"
],
[
"10.1007/s11604-024-01703-3",
"39538065",
"Risk factors of non-diagnostic percutaneous liver tumor biopsy: a single-center retrospective analysis of 938 biopsies based on cause of error",
"gezien_archief",
"oorzaken niet-diagnostisch leverbiopt (938 biopten, eencentrum)",
"archief"
],
[
"10.1097/ms9.0000000000002539",
"39359751",
"Diagnostic accuracy of percutaneous transthoracic needle biopsy among peripheral pulmonary lesions: a multicenter observational study",
"gezien_archief",
"multicentrisch 1317 PTNB, accuratesse; Chae-meta-analyse op kaart",
"archief"
],
[
"10.7717/peerj.18232",
"39430567",
"Risk factors associated with air embolism following computed tomography-guided percutaneous lung biopsy: a retrospective case-control study",
"uitgesteld",
"getallen in abstract inconsistent (incidentie 2,16% bij 28 van 32.748); niet opnemen tot volledige tekst gecontroleerd",
"archief"
],
[
"10.21037/tau-24-91",
"39280658",
"Application of warning biopsies in percutaneous nephrolithotomy",
"afgewezen",
"buiten IR: biopten tijdens percutane nefrolithotomie",
"archief"
],
[
"10.12998/wjcc.v12.i19.3791",
"38994323",
"Evaluating the efficacy of percutaneous puncture biopsy guided by contrast-enhanced ultrasound for peripheral pulmonary lesions",
"gezien_archief",
"CEUS-geleide longbiopsie (237)",
"archief"
],
[
"10.1007/s00330-024-10705-8",
"38528137",
"Effect of smoking on the diagnostic results and complication rates of percutaneous transthoracic needle biopsy",
"gezien_archief",
"roken en uitkomst PTNB (2715)",
"archief"
],
[
"10.1007/s00259-024-07000-5",
"39614910",
"Real-time diagnosis of sampled lesions in targeted biopsy of prostate Cancer using a novel tracer [64Cu] Cu-DOTA-PSMA-3Q: a pilot preclinical study",
"afgewezen",
"zwak bewijs: pilot, 18 patiënten",
"archief"
],
[
"10.1016/j.ejrad.2024.111331",
"38295550",
"Optimizing lung biopsy procedures:Comparative analysis of diagnostic efficacy and safety in experimental low-dose, conventional low-dose, and standard-dose CT-guided approaches",
"gezien_archief",
"lage-dosis CT-protocollen (273)",
"archief"
],
[
"10.7759/cureus.54049",
"38481913",
"Applications Used to Increase the Accuracy Rate of Transthoracic Lung Biopsies Performed in Centers for Molecular Biological Diagnosis and Targeted Therapy for Oncology",
"afgewezen",
"zwak bewijs: eencentrum, beschrijvend",
"archief"
],
[
"10.1007/s00261-024-04211-0",
"38430264",
"Clinical indications, safety, and effectiveness of percutaneous image-guided adrenal mass biopsy: an 8-year retrospective analysis in 160 patients",
"gezien_archief",
"bijnierbiopsie (186); grotere JVIR-serie Klein et al. opgenomen",
"archief"
],
[
"10.3390/cancers16040835",
"38398226",
"Safety and Diagnostic Efficacy of Image-Guided Biopsy of Small Renal Masses",
"gezien_archief",
"biopsie kleine niertumoren (167)",
"archief"
],
[
"10.1016/j.crad.2024.10.005",
"39532056",
"Percutaneous core needle biopsy for para-aortic retroperitoneal lesions: impact of size and location on diagnostic accuracy of computed tomography-guided biopsy and feasibility of ultrasound guidance",
"gezien_archief",
"para-aortale retroperitoneale biopsie (317)",
"archief"
],
[
"10.5114/wiitm.2024.135411",
"38974758",
"Accuracy, safety, and diagnostic prediction of percutaneous renal mass biopsy and subsequent changes in treatment",
"gezien_archief",
"nierbiopsie (158)",
"archief"
],
[
"10.1016/j.jvir.2024.09.008",
"39322178",
"Correlation of Needle Biopsy-Acquired Histopathologic Grade of Hepatocellular Carcinoma with Outcomes after Thermal Ablation",
"afgewezen",
"buiten kaart: prognostiek graad HCC na ablatie (hcc-ablatie)",
"archief"
],
[
"10.1007/s00264-024-06361-8",
"39482378",
"Towards optimized biopsy use in vertebral compression fractures: integrating risk assessment for better clinical decision-making",
"gezien_archief",
"biopsie bij vertebroplastiek; past eerder bij vertebroplastiek",
"archief"
],
[
"10.1007/s11547-024-01772-4",
"38512617",
"Histology profiling of lung tumors: tru-cut versus full-core system for CT-guided biopsies",
"gezien_archief",
"tru-cut tegen full-core naald, techniek tegen techniek",
"archief"
],
[
"10.1159/000538743",
"38599179",
"Synchronous Computed Tomography-Guided Percutaneous Transthoracic Needle Biopsy and Microwave Ablation for Highly Suspicious Malignant Pulmonary Ground-Glass Nodules",
"afgewezen",
"buiten kaart: gelijktijdige biopsie en microwaveablatie (long-ablatie)",
"archief"
],
[
"10.1186/s12890-024-03307-z",
"39375667",
"The nodule-pleura relationship affects pneumothorax in CT-guided percutaneous transthoracic needle biopsy: avoiding to cross pleural tail sign may reduce the incidence of pneumothorax",
"gezien_archief",
"pleurastaartteken en pneumothorax",
"archief"
],
[
"10.1148/rycan.230186",
"38847615",
"Molecular Breast Imaging Biopsy with a Dual-Detector System",
"afgewezen",
"buiten kaart: moleculaire mammabeeldvorming, 21 patiënten",
"archief"
],
[
"10.1001/jamasurg.2023.6382",
"38091020",
"Benign Breast Disease and Breast Cancer Risk in the Percutaneous Biopsy Era",
"afgewezen",
"buiten IR: risico mammacarcinoom na benigne biopt",
"archief"
],
[
"10.1088/1361-6560/ad2c9f",
"38394681",
"Path planning algorithm for percutaneous puncture lung mass biopsy procedure based on the multi-objective constraints and fuzzy optimization",
"afgewezen",
"zwak bewijs: padplanningsalgoritme zonder klinische uitkomsten",
"archief"
],
[
"10.1007/s00330-024-10656-0",
"38400904",
"Magnetic resonance imaging-guided renal biopsy shows high safety and diagnostic yield: a tertiary cancer center experience",
"gezien_archief",
"MRI-geleide nierbiopsie (150)",
"archief"
],
[
"10.1007/s00261-024-04706-w",
"39729098",
"Image-guided percutaneous mesenteric biopsy: diagnostic yield and safety profile",
"gezien_archief",
"mesenteriumbiopsie (188)",
"archief"
],
[
"10.1007/s00270-025-04319-w",
"41457174",
"Diagnostic Yield of Percutaneous Core Needle Biopsy Immediately After Cryoablation",
"afgewezen",
"zwak bewijs: 20 biopten na cryoablatie",
"nieuw"
],
[
"10.1055/s-0046-1815906",
None,
"Efficacy of Percutaneous Brush Cytology in Diagnosing Malignant Biliary Obstruction",
"afgewezen",
"buiten kaart: percutane galwegcytologie (cca-biliair)",
"nieuw"
],
[
"10.1055/s-0045-1813656",
None,
"Analysis of US-Guided Core Needle Biopsy of Breast Lesions in a Tertiary Cancer Centre",
"afgewezen",
"buiten kaart: mammabiopsie",
"nieuw"
],
[
"10.4274/dir.2026.263222",
"41674112",
"Radiomics-based differentiation of benign and malignant breast masses on contrast-enhanced mammography: a reproducible workflow using open-source tools",
"afgewezen",
"buiten IR: radiomics mammografie",
"nieuw"
],
[
"10.1055/s-0046-1829656",
None,
"Diagnostic Dilemma of Nonresolving Lung Consolidation: Role of Percutaneous CT-Guided Transthoracic Lung Biopsy",
"afgewezen",
"geen oncologie: niet-oplossende consolidatie",
"nieuw"
],
[
"10.1183/13993003/erj.42.suppl_57.p3100",
None,
"An image-guided diagnostic pathway for undiagnosed pleural exudates",
"afgewezen",
"congresabstract 2013, kleine pleurale serie",
"nieuw"
],
[
"10.3171/2025.11.peds25373",
"41871435",
"Diagnostic yield from minimally invasive pediatric brain tumor biopsies in the molecular era",
"afgewezen",
"buiten IR: neurochirurgische hersenbiopten",
"nieuw"
],
[
"10.1038/s41467-026-79622-2",
"43064706",
"Expert operating skills learning-based intelligent shared control method for a CT-guided percutaneous biopsy robot",
"afgewezen",
"zwak bewijs: robottechniek zonder klinische uitkomsten",
"nieuw"
],
[
"10.1016/j.crad.2026.107490",
"42950463",
"A decade of image-guided pleural biopsies: a multicentre retrospective study assessing diagnostic yield and complication rate",
"gezien_archief",
"multicentrisch pleurabiopsie (287 procedures), opbrengst 85,6 en 89,2%; kaart heeft RCT Metintas",
"nieuw"
],
[
"10.1016/j.crad.2026.107293",
"41865650",
"Imaging diagnosis of soft-tissue tumours: current concepts and clinical guidance",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.1067/j.cpradiol.2026.01.005",
"41548994",
"Threading the needle: Tips and tricks for challenging percutaneous abdominopelvic biopsies",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.3390/jcm15176904",
"42739907",
"Quantitative Hepatobiliary Phase Signal Analysis of HCC Nodules on Gd-EOB-DTPA-Enhanced MRI: A Potential Imaging Biomarker Associated with Disease Control After Conventional Transarterial Chemoembolization (cTACE)",
"afgewezen",
"buiten kaart: MRI-voorspeller na cTACE (hcc-tace)",
"nieuw"
],
[
"10.1186/s12880-026-02840-z",
"43181692",
"Application of Contrast-Enhanced Ultrasound (CEUS)-guided percutaneous biopsy in the diagnosis of central-type lung cancer patients with bronchoscopy contraindications or failed",
"afgewezen",
"zwak bewijs: 32 patiënten",
"nieuw"
],
[
"10.15407/exp-oncology.2026.03.269",
"43122443",
"WHEN THE HEART REVEALS THE KIDNEY: CARDIAC MASS AS THE INITIAL CLUE TO AN SMARCB1/INI1-DEFICIENT RENAL TUMOR WITH MEDULLARY PHENOTYPE",
"afgewezen",
"case report",
"nieuw"
],
[
"10.1016/j.urology.2026.11.020",
"43113019",
"Rapid Frozen-Section Analysis of MRI-Targeted Prostate Biopsy Cores to Guide Focal Ablation: A Clinical Audit",
"afgewezen",
"buiten kaart: vriescoupe prostaatbiopten (prostaat-ablatie)",
"nieuw"
],
[
"10.1186/s13000-026-01827-2",
"43086918",
"Precision diagnostics in pediatric bone tumors: practical considerations and practice updates",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.1016/j.thorsurg.2026.05.015",
"43045204",
"Approach to Mediastinal Biopsy: A Review of Image-Guided, Bronchoscopic, and Surgical Techniques",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.3389/fped.2026.1971804",
"43022493",
"Hemorrhagic complications following open surgical biopsy in pediatric liver tumors: 3 cases, a review of literature and a plea for image-guided core needle biopsy",
"afgewezen",
"case report: 3 gevallen met literatuuroverzicht",
"nieuw"
],
[
"10.4274/dir.2026.264362",
"43001201",
"Predictive factors for non-diagnostic results of computed tomography-guided percutaneous core needle biopsy of the lung: focus on computed tomography findings",
"gezien_archief",
"voorspellers niet-diagnostische longbiopsie; Chae-meta-analyse op kaart",
"nieuw"
],
[
"10.1016/j.surg.2026.110709",
"42887412",
"The implications of molecular alterations in cytologically benign thyroid nodules",
"afgewezen",
"buiten kaart: schildklier",
"nieuw"
],
[
"10.1371/journal.pone.0357210",
"42886641",
"Histopathologic spectrum of focal liver lesions diagnosed by ultrasound-guided percutaneous liver biopsy and predictors of hepatocellular carcinoma: A single-center experience from Sub-Saharan Africa",
"gezien_archief",
"histopathologie focale leverlaesies na echogeleide biopsie",
"nieuw"
],
[
"10.3390/medsci14050541",
"42783413",
"Precision Diagnostics in Prostate Cancer: Integrating Biomarkers, Imaging, Genomics, and Artificial Intelligence in Contemporary United States Practice",
"afgewezen",
"buiten IR: narratief overzicht prostaatdiagnostiek",
"nieuw"
],
[
"10.1016/j.jpurol.2026.106134",
"42710460",
"Lymphoma presenting as a genitourinary lesion in children: A case series highlighting diagnostic challenges and the risk of unnecessary organ resection",
"afgewezen",
"case report: kleine serie",
"nieuw"
],
[
"10.1007/s41030-026-00377-8",
"42678501",
"Advanced Bronchoscopic Approaches to Peripheral Pulmonary Lesions: a Narrative Review of Current and Emerging Techniques",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.3892/ol.2026.15794",
"42602409",
"Accuracy of percutaneous ultrasound-guided needle biopsy of abdominal lymph nodes for the diagnosis of malignant disease",
"gezien_archief",
"echogeleide biopsie abdominale lymfeklieren, eencentrum",
"nieuw"
],
[
"10.14744/hf.2026.06659",
"42564432",
"Evaluation of percutaneous endobiliary punch biopsy in suspected malignant biliary strictures: Five-year experience from a tertiary center",
"afgewezen",
"buiten kaart: endobiliaire biopsie (cca-biliair)",
"nieuw"
],
[
"10.1016/j.amjoto.2026.104896",
"42541817",
"Diagnostic accuracy and influencing factors of preoperative biopsies in sinonasal malignancy",
"afgewezen",
"buiten IR: sinonasale biopten",
"nieuw"
],
[
"10.3390/medsci14030409",
"42506377",
"Primary Lymphomas of the Female Genital Tract: Recognizing the Rare Mimicker of Gynecologic Malignancy",
"afgewezen",
"buiten IR: overzicht lymfomen genitaal",
"nieuw"
],
[
"10.1093/jbi/wbag019",
"42479170",
"Institutional Review of BI-RADS 5 and BI-RADS 4C Lesions Over 5 Years Following Surgical Excision: Analysis of Radiology-Pathology Correlation",
"afgewezen",
"buiten kaart: mamma",
"nieuw"
],
[
"10.3390/ijms27135880",
"42450153",
"Morphologic, Immunohistochemical, and Molecular Features of Laser-Ablated Thyroid Nodules: Diagnostic Pitfalls and Differential Diagnosis with Thyroid Carcinoma",
"afgewezen",
"buiten kaart: schildklierpathologie na laserablatie",
"nieuw"
],
[
"10.1002/cam4.72123",
"42449514",
"Pancreatic Metastasis of Clear Cell Renal Cell Carcinoma: Challenges in Percutaneous Biopsy and Contrast-Enhanced Ultrasound Imaging Features",
"afgewezen",
"zwak bewijs: kleine serie",
"nieuw"
],
[
"10.1080/03091902.2026.2698512",
"42422931",
"Microwave-assisted thermal profiling of blood: a potential biomarker for differentiating cancer and non-cancer states",
"afgewezen",
"geen IR",
"nieuw"
],
[
"10.47162/rjme.67.1.07",
"42402738",
"Clinicopathological and immunohistochemical profile of breast lesions diagnosed by core needle biopsy: a retrospective study from Sf. Ioan Hospital, Bucharest, Romania",
"afgewezen",
"buiten IR: immunohistochemie mamma",
"nieuw"
],
[
"10.2147/ijwh.s615833",
"42344608",
"Massive Ovarian Fibrothecoma Mimicking Advanced Ovarian Cancer in a High-Risk Patient: Diagnostic Challenges and Selective Use of Preoperative Biopsy",
"afgewezen",
"case report",
"nieuw"
],
[
"10.1007/s10549-026-07990-w",
"42257745",
"Risk of malignancy after diagnosis of radial sclerosing lesion without atypia",
"afgewezen",
"buiten kaart: mamma",
"nieuw"
],
[
"10.4046/trd.2026.0067",
"42186165",
"Recent Updates on Endobronchial Ultrasound-Guided Transbronchial Needle Aspiration and Its Clinical Implications",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.1016/j.jasc.2026.04.003",
"42140836",
"Integrating clinical, imaging, and cytopathological data in lymph node fine needle aspiration biopsy: from the Sydney system to the World Health Organization reporting system for lymph node, spleen, and thymus cytopathology",
"afgewezen",
"zwak bewijs: overzicht cytologie",
"nieuw"
],
[
"10.1093/nop/npaf112",
"42131762",
"Imaging features and the role of image-guided biopsy for assessment of premalignant versus malignant peripheral nerve sheath tumors in neurofibromatosis type 1",
"afgewezen",
"zwak bewijs: kleine serie",
"nieuw"
],
[
"10.1016/j.clinimag.2026.110792",
"41932101",
"Enhancing SLN metastasis diagnosis in breast cancer: A comparative study of percutaneous and intravenous CEUS with FNA",
"afgewezen",
"buiten kaart: schildwachtklier mamma",
"nieuw"
],
[
"10.1093/jbi/wbaf070",
"41712430",
"Factors Associated With Procedural Complications in Lactating Patients Undergoing Image-Guided Core-Needle Breast Biopsy",
"afgewezen",
"buiten kaart: mamma",
"nieuw"
],
[
"10.1155/ije/5566118",
"41613783",
"Medium-Term Study Results of Ultrasound-Guided Radiofrequency Ablation for Thyroid Follicular Neoplasm With Low SUV in PET/CT",
"afgewezen",
"buiten kaart: schildklierablatie",
"nieuw"
],
[
"10.1159/000550594",
"41587146",
"Lymph Node Fine-Needle Aspiration Cytology: Technique, Rapid On-Site Evaluation, and Ultrasound Guidance",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.1007/s00064-025-00926-5",
"41575504",
"[General principles of biopsy technique and approaches in soft tissue and bone sarcomas]",
"afgewezen",
"zwak bewijs: chirurgisch technisch overzicht",
"nieuw"
],
[
"10.1177/18632521261444250",
"42064237",
"What's new in pediatric bone sarcomas and benign bone tumors",
"afgewezen",
"zwak bewijs: narratief overzicht",
"nieuw"
],
[
"10.1186/s40580-026-00591-9",
"43222114",
"Ablation-based assessment of the contributions of SERS spectral regions from serum extracellular vesicles to deep learning performance in non-small cell lung cancer",
"afgewezen",
"geen IR",
"nieuw"
],
[
"10.1016/j.ijtb.2026.04.005",
"43228522",
"Diagnosis of pancreatic tuberculosis: A case series of seven patients from a high-burden setting with high diagnostic yield and avoidance of unnecessary surgery",
"afgewezen",
"geen oncologie: pancreastuberculose",
"nieuw"
],
[
"10.1200/jco.2026.44.16_suppl.e23505",
None,
"Diagnostic yield of percutaneous versus open surgical biopsy for tibial bone lesions: A retrospective review",
"uitgesteld",
"congresabstract; percutaan tegen open biopsie tibia 52,3% tegen 85% diagnostisch (104 biopten, ongecorrigeerd); wacht op volledige publicatie",
"nieuw"
],
[
"10.7759/cureus.97985",
"41466937",
"Percutaneous Computed Tomography (CT)-Guided Biopsy of Focal Chest Wall Lesions: A Retrospective Cohort Study",
"afgewezen",
"zwak bewijs: eencentrum 143",
"nieuw"
],
[
"10.3390/cancers18050871",
"41827804",
"Clinical Utility of PROSTest: A Prospective Study Suggesting Reduction in Unnecessary MRI and Biopsy in Men Evaluated for Prostate Cancer",
"afgewezen",
"buiten IR",
"nieuw"
],
[
"10.3389/fonc.2025.1701146",
"41626154",
"Radiomics-based optimization of target selection in CT-guided percutaneous lung cancer biopsy: a retrospective study",
"afgewezen",
"zwak bewijs: radiomics, retrospectief",
"nieuw"
],
[
"10.3389/fonc.2026.1860920",
"43100734",
"Diagnostic efficacy of percutaneous computed tomography-guided needle biopsy of suspected malignant pancreatic lesions using a large needle: a retrospective cohort study from a single academic institution",
"gezien_archief",
"CT-geleide pancreasbiopsie met grote naald, eencentrum",
"nieuw"
],
[
"10.3389/fonc.2026.1874234",
"42453869",
"SinglePass electrocautery device for closure of lung and mediastinal biopsy: a case series of 5 patients",
"afgewezen",
"case report: 5 patiënten",
"nieuw"
],
[
"10.3390/diagnostics16050811",
"41828088",
"AI-Assisted OCT Imaging for Core Needle Biopsy Guidance: The 1st in Humans Study",
"afgewezen",
"zwak bewijs: eerste haalbaarheid",
"nieuw"
],
[
"10.3389/fonc.2026.1788203",
"41959896",
"A retrospective clinical analysis of pediatric mediastinal space-occupying lesions in a Chinese children's hospital from 2015 to 2024",
"afgewezen",
"zwak bewijs: beschrijvende serie",
"nieuw"
],
[
"10.1186/s12887-026-07680-y",
"43218424",
"Guideline-discordant biopsy in suspected bilateral Wilms tumor and its surgical complications: a case report from a low-resource setting and review of current protocols",
"afgewezen",
"case report",
"nieuw"
],
[
"10.1016/j.radcr.2026.06.031",
"42403648",
"Real-time contrast-enhanced ultrasound-guided percutaneous biopsy in the diagnosis of malignant solitary fibrous tumor of liver: A case report and review of the literature",
"afgewezen",
"case report",
"nieuw"
],
[
"10.2147/jaa.s561357",
"41458325",
"CT-Guided Percutaneous Lung Biopsy in the Diagnosis of Asthma-Associated Chronic Eosinophilic Pneumonia: A Case Report",
"afgewezen",
"case report",
"nieuw"
],
[
"10.7759/cureus.107688",
"42199575",
"Primary Retroperitoneal Mature Cystic Teratoma in an Adult Diagnosed Using Percutaneous Needle Biopsy: A Case Report",
"afgewezen",
"case report",
"nieuw"
],
[
"10.3389/fonc.2026.1838923",
"42614150",
"Retroperitoneal paraganglioma mimicking a solid pseudopapillary neoplasm of the pancreatic tail and confirmed by percutaneous biopsy: a case report",
"afgewezen",
"case report",
"nieuw"
],
[
"10.3389/fonc.2026.1967294",
"42903229",
"Case Report: Diagnostic utility of pleural tissue debris retrieved during percutaneous drainage for the diagnosis of malignant pleural effusion and molecular profiling",
"afgewezen",
"case report",
"nieuw"
],
[
"10.3389/fonc.2026.1918735",
"42698421",
"Primary splenic angiosarcoma presenting with multiple bone destruction as the initial manifestation: a case report and narrative review",
"afgewezen",
"case report",
"nieuw"
],
[
"10.3389/fonc.2026.1755977",
"41727648",
"Case Report: CT-guided biopsy of a mediastinal mass in the visceral compartment",
"afgewezen",
"case report",
"nieuw"
]
]

# ---------- 4. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G}


def gz(doi, titel, besluit, reden, bron='nieuw', kaart=K, pmid=None):
    if doi.lower() in al:
        return
    e = {"doi": doi, "titel": titel, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron}
    if pmid:
        e["pmid"] = pmid
    G.append(e)
    al.add(doi.lower())


gz('10.1056/nejmoa2414059', 'Navigational Bronchoscopy or Transthoracic Needle Biopsy for Lung Nodules', 'opgenomen',
   'RCT (VERITAS, 234 patiënten): navigatiebronchoscopie niet inferieur aan CT-geleide biopsie (79,0% tegen 73,6%), pneumothorax 3,3% tegen 28,3%; ongunstig voor de percutane route op veiligheid; getallen op PMC12640718 en in ASCO Post; latest',
   bron='eigen', pmid='40387025')
for doi, pmid, titel, besluit, reden, bron in GEZIEN:
    gz(doi, titel, besluit, reden, bron=bron, pmid=pmid)
gz('10.1148/radiol.2321030821', 'Large Liver Tumors: Protocol for Radiofrequency Ablation and Its Clinical Application in 110 Patients',
   'afgewezen', 'buiten kaart: RFA van grote levertumoren (hcc-ablatie), geen biopsie', bron='kandidaten', kaart=None)
schrijf('pipeline/gezien.json', G)

# ---------- 5. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('55048b11bc', "Resultaatregel results[0] noemt drie bronnen; de automatische koppeling toetste alles tegen Hoang et al. 89,5% staat in het abstract van Marinelli et al. (10.1016/j.ejrad.2026.113344): 'pooled molecular/genotyping adequacy of 89.5%'. 888 en 89% staan in het abstract van van Putten et al. (Nature Medicine 2026; niet in abstracts.json), gelezen op researchinformation.umcutrecht.nl en bevestigd door cancer.fr: '888 patients', 'succeeded in 89% of cases'. 69% en 92% staan in het abstract van Hoang et al. 57% en 91% (cytologie tegen biopten) waren niet te verifieren (nature.com niet opgehaald) en zijn uit results[0] en res_groepen gehaald."),
    (taak_id_regel(R0_NL), "Nieuwe tekst van results[0] (ronde 2026-12-24): 89,5% in het abstract van Marinelli et al. (10.1016/j.ejrad.2026.113344); 888 en 89% in het abstract van van Putten et al. (Nature Medicine 2026, gelezen op researchinformation.umcutrecht.nl en cancer.fr); 69% en 92% in het abstract van Hoang et al. (10.1007/s00270-017-1861-4)."),
    ('20a54535d3', "94,1% (diagnostisch, 778 van 827) staat niet in het abstract van Kim et al. (Radiology 2024) en de volledige tekst was niet op te halen; uit results[1] en res_groepen gehaald en vervangen door het gepoolde niet-diagnostische percentage uit Chae et al. 827 en 20,7% staan in het abstract van Kim: 'A total of 827 patients', 'Pneumothorax was noted in 171 of 827 (20.7%)'."),
    (taak_id_regel(R1_NL), "Nieuwe tekst van results[1] (ronde 2026-12-24): 6,8% en 35.059 in het abstract van Chae et al. (10.1038/s41598-019-48805-x): '143 studies with 35,059 biopsies', 'pooled incidence of non-diagnostic results was 6.8%'; 827 en 20,7% in het abstract van Kim et al. (10.1148/radiol.232168); 5,7% in het abstract van Heerink et al. (10.1007/s00330-016-4357-8)."),
    ('894829cb64', "96% en 93% staan in het abstract van Wu et al. (10.1148/radiol.212317): 'The overall diagnostic accuracy rate of CEUS-GB was 96% (983 of 1026) versus 93% (953 of 1030)'. De regel noemt ook Graf et al. (1,9%, 0,02%, 12.117; in dat abstract)."),
    ('bb4433a033', "90% staat in het abstract van Mjaess et al. (10.1016/j.eururo.2026.07.002): 'The pooled diagnostic yield of RTB was 90%', net als 3% en 0%; 96,7% en 97,8% in het abstract van Yoo et al. De automatische koppeling toetste tegen Yoo."),
    ('41286125f6', "2321 en 98,2% staan in het abstract van Winkler et al. (10.1007/s00330-024-10663-1): 'Diagnostic yield was 98.2% (2279/2321)'; 74% in het abstract van Suh et al. (10.2214/ajr.18.20243): 'was 74% (95% CI, 62-84%)'; 88,5% in het abstract van Weigl et al."),
    ('124617b692', "2,58 staat in het abstract van Hong et al. (10.1136/thoraxjnl-2020-216492): 'sHR, 2.58'; 21,1% en 13,7% in het abstract van Jung et al. (10.1245/s10434-025-18820-6): '21.1 %' en '13.7 %'. De automatische koppeling toetste tegen Ahn et al."),
    ('54ea1f8c05', "De p-waarden staan in het abstract van Ahn et al. (10.1148/radiol.250415) als 'P = .03', 'P = .29', 'P = .79' en 'P = .19'; de automatische getallenherkenning leest een getal met voorloop-punt niet."),
    ('729dda0c80', "Staan in het abstract van Stokes et al. (10.1111/bju.70045) als proporties: '95% confidence interval [CI] 0.96-1.00' en '95% CI 0.84-1.00'; 21 staat uitgeschreven: 'Twenty-one non-randomised cohorts'."),
    ('0310187477', "Staan in het abstract van Kubo et al. (10.1097/md.0000000000011567) als proportie: '95% confidential interval, CI: 0.81-0.87'."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
        klaar.add(i)
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 6. belasting.json (deels: verdoving en herstel staan in geen abstract op de pagina) ----------
B = laad('pipeline/belasting.json')
b = B['kaarten'].setdefault(K, {})
if not (b.get('opname') or {}).get('waarde'):
    b['opname'] = {"waarde": "dagbehandeling", "toelichting": "\"Biopsy was performed in an outpatient setting in 87.6% of the cases.\" (392 patiënten, weke delen)", "bron": "https://doi.org/10.3390/cancers13225659"}
if not (b.get('herhaalbaar') or {}).get('waarde'):
    b['herhaalbaar'] = {"waarde": "ja", "toelichting": "\"non-diagnostic rate on first (8%) and second biopsy attempt (9%)\" (nierbiopsie, 21 cohorten)", "bron": "https://doi.org/10.1111/bju.70045"}
for v in ('verdoving', 'herstel'):
    b.setdefault(v, {"waarde": None, "toelichting": "", "bron": None})
schrijf('pipeline/belasting.json', B)

# ---------- 7. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    (norm(VERITAS), {"gmin": 1.0, "gmax": 3.0, "bewijs": ["Nodules were 10 to 30 mm (verslag van VERITAS in ASCO Post, juni 2025; abstract niet in de repo)"]}),
    (norm(DASSIE), {"geen": True}),
    (norm(KLEIN), {"geen": True}),
    (norm(NUCIFORO), {"geen": True}),
    (norm(ZENSEN), {"geen": True}),
    ('nature.com/articles/s41591-026-04280-2', {"geen": True}),
    ('academic.oup.com/bjsopen/article/8/3/zrae050/7673142', {"geen": True}),
    ('nature.com/articles/s41698-021-00234-8', {"geen": True}),
]:
    if u not in P['pubs']:
        v = dict(v)
        v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 8. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, v in [
    (norm(VERITAS), {"vs": ["biopsie", "endoscopisch"], "reden": "CT-geleide transthoracale naaldbiopsie tegenover navigatiebronchoscopie bij perifere longnodi (RCT, VERITAS)"}),
    (norm(DASSIE), {"vs": [], "reden": "eenarmig cohort core-biopsie bij verdenking op lymfoom; excisiebiopsie alleen als vervolg, geen vergelijkende arm"}),
    (norm(KLEIN), {"vs": [], "reden": "eenarmige serie bijnierbiopten, geen vergelijking tussen behandelingen"}),
    (norm(NUCIFORO), {"vs": [], "reden": "cohort onderzoeksbiopten; echo tegen CT is een determinant, geen vergelijking tussen behandelingen"}),
    (norm(ZENSEN), {"vs": [], "reden": "register botbiopten; poliklinisch tegen klinisch is geen vergelijking tussen behandelingen"}),
]:
    if u not in V['pubs']:
        v = dict(v)
        v['door'] = 'handmatig ' + DATUM
        V['pubs'][u] = v
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
