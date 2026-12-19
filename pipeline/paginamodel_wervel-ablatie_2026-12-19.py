#!/usr/bin/env python3
"""Inhaalslag paginamodel: wervel-ablatie (2026-12-19). Herhaalbaar: zet velden op een vaste waarde."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'wervel-ablatie'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U_NL = 'https://richtlijnendatabase.nl/richtlijn/wervelmetastasen/overview_-_spinal_metastases.html'
U_KOTECHA = 'https://doi.org/10.1093/neuonc/noaf231'
U_TOMASIAN = 'https://www.ajnr.org/content/39/9/1768'
U_BAGLA = 'https://link.springer.com/article/10.1007/s00270-016-1400-8'


def rij(taal, url):
    for lijst in ('core', 'latest'):
        for r in taal[lijst]:
            if sl(r[2]) == sl(url):
                return r
    raise KeyError(url)


# ---------- literatuurrijen: feitelijke correcties naar de bron ----------
# Tomasian et al. (AJNR 2018) is volgens het abstract retrospectief (ajnr.org nagelezen), niet prospectief.
for taal, oud, nieuw in ((nl, 'prospectieve studie naar gelijktijdige', 'retrospectieve studie in een centrum naar gelijktijdige'),
                         (en, None, None)):
    r = rij(taal, U_TOMASIAN)
    r[5] = 'Tomasian et al.'
    r[6] = {"d": "retro", "t": "C", "n": 27}
r = rij(nl, U_TOMASIAN)
r[3] = r[3].replace('prospectieve studie naar gelijktijdige', 'retrospectieve studie in een centrum naar gelijktijdige')
r[3] = r[3].replace('onderbouwt ablatie met augmentatie voor lokale controle, niet alleen pijn.',
                    'wijst op goede lokale controle na ablatie met augmentatie, bij korte follow-up.')
r = rij(en, U_TOMASIAN)
r[3] = re.sub(r'(?<!retro)(?<!Retro)\b[Pp]rospective (study|series)', lambda m: 'retrospective single-centre ' + m.group(1), r[3])
r[3] = r[3].replace('supports ablation with augmentation for local control, not just pain.', 'points to good local control after ablation with augmentation, at short follow-up.')
# Bagla et al.: het abstract noemt geen tijdstip bij 5,9 naar 2,1.
for taal, a, b in ((nl, '5,9 naar 2,1 na 1 maand', '5,9 naar 2,1'), (en, '5.9 to 2.1 at 1 month', '5.9 to 2.1')):
    r = rij(taal, U_BAGLA)
    r[3] = r[3].replace(a, b)

# ---------- kop ----------
nl['naam_kort'] = 'Wervelablatie'
en['naam_kort'] = 'Spinal ablation'
nl['lay'] = 2
en['lay'] = 2
nl['grade'] = ("Bewijs: meta-analyses van overwegend retrospectieve series en eenarmige prospectieve studies; "
               "één kleine gerandomiseerde fase 2-trial, ablatie met cement bovenop radiotherapie, zonder winst voor pijn; "
               "geen gerandomiseerde vergelijking met radiotherapie alleen, SBRT of chirurgie")
en['grade'] = ("Evidence: meta-analyses of mostly retrospective series and single-arm prospective studies; "
               "one small randomised phase 2 trial, ablation with cement on top of radiotherapy, without benefit for pain; "
               "no randomised comparison with radiotherapy alone, SBRT or surgery")
nl['date'] = 'Herzien: 19 dec 2026 · v2.0'
en['date'] = 'Reviewed: 19 Dec 2026 · v2.0'

# ---------- kernboodschap ----------
nl['bl'] = ("Percutane ablatie van een wervelmetastase, meestal met cementaugmentatie in dezelfde sessie, is een optie voor pijnpalliatie en lokale controle, vooral als radiotherapie onvoldoende helpt of niet meer kan.\n\n"
            "Een meta-analyse van 25 studies wijst op een pijndaling van gemiddeld 4,82 punten na RFA met cement (Chen et al., N Am Spine Soc J 2024). "
            "De enige gerandomiseerde trial vond echter geen betere pijncontrole na 3 maanden wanneer RFA met cement aan conventionele radiotherapie werd toegevoegd (Kotecha et al., Neuro-Oncology 2026). "
            "Ablatie is niet gerandomiseerd vergeleken met radiotherapie alleen, SBRT of chirurgie.")
en['bl'] = ("Percutaneous ablation of a vertebral metastasis, usually with cement augmentation in the same session, is an option for pain palliation and local control, especially when radiotherapy does not help enough or is no longer possible.\n\n"
            "A meta-analysis of 25 studies points to a mean fall in pain of 4.82 points after RFA with cement (Chen et al., N Am Spine Soc J 2024). "
            "The only randomised trial, however, found no better pain control at 3 months when RFA with cement was added to conventional radiotherapy (Kotecha et al., Neuro-Oncology 2026). "
            "Ablation has not been compared in a randomised way with radiotherapy alone, SBRT or surgery.")

# ---------- kracht van IR ----------
nl['sterk'] = {
    "punten": [
        "<b>Snelle pijnverlichting met weinig complicaties</b>: na cryoablatie daalde de pijnscore van 6,8 naar 4,1 binnen 24 uur (Cazzato et al., Eur Radiol 2022); na RFA met cement gepoold 1% complicaties (meta-analyse, 25 studies; Chen et al., N Am Spine Soc J 2024).",
        "<b>Ook na eerdere bestraling</b>: bij een recidief na radiotherapie daalde de pijnscore na microwave met cement van 6,3 naar 1,7 na 1 maand, technisch succes bij alle 82 patiënten (retrospectief; Wang et al., BMC Musculoskelet Disord 2022).",
        "<b class=\"kant\">Kanttekening</b>: bovenop conventionele radiotherapie gaf ablatie met cement geen snellere of betere pijnrespons en vergelijkbare toxiciteit (Kotecha et al., Neuro-Oncology 2026); de ingreep gebeurt in sommige centra onder algehele anesthesie (Khan et al., AJNR 2018)."],
    "bronnen": [
        {"t": "Cazzato et al., Eur Radiol 2022", "u": "https://link.springer.com/article/10.1007/s00330-021-08477-6"},
        {"t": "Chen et al., N Am Spine Soc J 2024", "u": "https://www.nassopenaccess.org/article/S2666-5484(24)00010-6/fulltext"},
        {"t": "Wang et al., BMC Musculoskelet Disord 2022", "u": "https://link.springer.com/article/10.1186/s12891-022-05999-y"},
        {"t": "Kotecha et al., Neuro-Oncology 2026", "u": U_KOTECHA},
        {"t": "Khan et al., AJNR 2018", "u": "https://www.ajnr.org/content/39/7/1376"}],
    "kort": [
        ["Snelle pijnverlichting", "pijnscore 6,8 naar 4,1 binnen 24 uur"],
        ["Ook na eerdere bestraling", "pijnscore 6,3 naar 1,7 na 1 maand"]]}
en['sterk'] = {
    "punten": [
        "<b>Rapid pain relief with few complications</b>: after cryoablation the pain score fell from 6.8 to 4.1 within 24 hours (Cazzato et al., Eur Radiol 2022); after RFA with cement pooled complications were 1% (meta-analysis, 25 studies; Chen et al., N Am Spine Soc J 2024).",
        "<b>Also after prior irradiation</b>: in recurrence after radiotherapy the pain score fell after microwave with cement from 6.3 to 1.7 at 1 month, with technical success in all 82 patients (retrospective; Wang et al., BMC Musculoskelet Disord 2022).",
        "<b class=\"kant\">Caveat</b>: on top of conventional radiotherapy, ablation with cement gave no faster or better pain response and comparable toxicity (Kotecha et al., Neuro-Oncology 2026); in some centres the procedure is done under general anaesthesia (Khan et al., AJNR 2018)."],
    "bronnen": nl['sterk']['bronnen'],
    "kort": [
        ["Rapid pain relief", "pain score 6.8 to 4.1 within 24 hours"],
        ["Also after prior irradiation", "pain score 6.3 to 1.7 at 1 month"]]}

# ---------- in Nederland en richtlijnen ----------
LINK_NL = f'<a href="{U_NL}" target="_blank" rel="noopener">'
nl['nl_regel'] = (f"<b>In Nederland</b> geeft de {LINK_NL}richtlijn Wervelmetastasen (2026)</a> geen aanbeveling over ablatie: ze noemt radiofrequente ablatie alleen als een van de minimaal invasieve pijntechnieken "
                  "en adviseert bij pijn zonder instabiliteit of myelumcompressie radiotherapie met 8 Gy in één fractie.")
en['nl_regel'] = (f"<b>In the Netherlands</b> the {LINK_NL}Dutch spinal metastases guideline (2026)</a> makes no recommendation on ablation: it mentions radiofrequency ablation only as one of the minimally invasive pain techniques "
                  "and advises radiotherapy with a single 8 Gy fraction for pain without instability or cord compression.")
nl['gl_kort'] = {U_NL: "Noemt radiofrequente ablatie alleen als een van de minimaal invasieve pijntechnieken en geeft er geen aanbeveling over. Adviseert bij pijn zonder instabiliteit of myelumcompressie radiotherapie met 8 Gy in één fractie, SBRT te overwegen als duurzame lokale controle belangrijk is, en vertebroplastiek of kyfoplastiek te overwegen bij mechanische pijn door inzakking van het wervellichaam."}
en['gl_kort'] = {U_NL: "Mentions radiofrequency ablation only as one of the minimally invasive pain techniques and makes no recommendation on it. Advises a single 8 Gy fraction of radiotherapy for pain without instability or cord compression, considering SBRT when durable local control matters, and considering vertebroplasty or kyphoplasty for mechanical pain from vertebral body collapse."}
for taal, tekst in (
        (nl, "<b>Bron:</b> de volledig herziene Nederlandse richtlijn Wervelmetastasen (2026), nagelezen via de modules Radiotherapie en Pijnbestrijding. <b>Standpunt:</b> noemt radiofrequente ablatie alleen als een van de minimaal invasieve pijntechnieken, zonder aanbeveling; radiotherapie (8 Gy in één fractie) is de standaard bij pijn zonder instabiliteit of myelumcompressie, SBRT te overwegen voor duurzame lokale controle. <b>Betekenis:</b> in Nederland is ablatie van wervelmetastasen geen richtlijnbehandeling; plaatsing gebeurt per patiënt in het MDO."),
        (en, "<b>Source:</b> the fully revised Dutch guideline on spinal metastases (2026), read via the radiotherapy and pain management modules. <b>Position:</b> mentions radiofrequency ablation only as one of the minimally invasive pain techniques, without a recommendation; radiotherapy (a single 8 Gy fraction) is standard for pain without instability or cord compression, with SBRT to be considered for durable local control. <b>Significance:</b> in the Netherlands, ablation of spinal metastases is not a guideline treatment; it is placed per patient in the multidisciplinary meeting.")):
    for g in taal['guides']:
        if g[2] == U_NL:
            g[3] = tekst

# ---------- geschikt en minder geschikt ----------
nl['crit'] = [
    "<b>Pijnlijke wervelmetastase</b> waarbij radiotherapie onvoldoende helpt of niet meer kan, bijvoorbeeld een <b>recidief na bestraling</b> (Wang et al., BMC Musculoskelet Disord 2022).",
    "<b>Lokale tumorcontrole</b> als doel bij een beperkt aantal metastasen, met cryoablatie of RFA (Cazzato et al., Eur Radiol 2022).",
    "Voldoende afstand tot ruggenmerg en zenuwwortels of <b>thermoprotectie</b>, meestal met <b>cementaugmentatie</b> in dezelfde sessie (Sagoo et al., J Clin Neurosci 2021; Chen et al., N Am Spine Soc J 2024)."]
en['crit'] = [
    "<b>Painful vertebral metastasis</b> where radiotherapy does not help enough or is no longer possible, for example <b>recurrence after irradiation</b> (Wang et al., BMC Musculoskelet Disord 2022).",
    "<b>Local tumour control</b> as the goal in a limited number of metastases, with cryoablation or RFA (Cazzato et al., Eur Radiol 2022).",
    "Sufficient distance to the spinal cord and nerve roots or <b>thermoprotection</b>, usually with <b>cement augmentation</b> in the same session (Sagoo et al., J Clin Neurosci 2021; Chen et al., N Am Spine Soc J 2024)."]
nl['lim'] = [
    "<b>Bovenop conventionele radiotherapie</b> gaf ablatie met cement geen betere pijncontrole na 3 maanden (Kotecha et al., Neuro-Oncology 2026); ablatie in plaats van radiotherapie is niet gerandomiseerd onderzocht.",
    "Nabijheid van <b>ruggenmerg en zenuwwortels</b> beperkt de ablatiezone; thermisch zenuwletsel is beschreven (Khan et al., AJNR 2018; Chen et al., AJNR 2022).",
    "<b>Korte follow-up</b>: in de meta-analyse van RFA met cement gemiddeld 4,41 maanden (Chen et al., N Am Spine Soc J 2024)."]
en['lim'] = [
    "<b>On top of conventional radiotherapy</b>, ablation with cement gave no better pain control at 3 months (Kotecha et al., Neuro-Oncology 2026); ablation instead of radiotherapy has not been studied in a randomised way.",
    "Proximity of the <b>spinal cord and nerve roots</b> limits the ablation zone; thermal nerve injury has been reported (Khan et al., AJNR 2018; Chen et al., AJNR 2022).",
    "<b>Short follow-up</b>: a mean of 4.41 months in the meta-analysis of RFA with cement (Chen et al., N Am Spine Soc J 2024)."]

# ---------- resultaten (platte lijst, hooguit zes themaregels) ----------
nl['results'] = [
    "<b>Pijn na RFA met cement</b>: pijnscore gemiddeld <b>4,82 punten lager</b> na 1 tot 6 maanden (meta-analyse, 25 studies, 947 patiënten; Chen et al., N Am Spine Soc J 2024); prospectief multicentrisch van 5,9 naar 2,1 (50 patiënten; Bagla et al., Cardiovasc Intervent Radiol 2016).",
    "<b>Pijn na cryoablatie</b>: <b>5,03 punten lager</b> na 1 maand (8 overwegend retrospectieve studies, 148 patiënten; Sagoo et al., J Clin Neurosci 2021); van 6,8 naar 4,1 binnen 24 uur (Cazzato et al., Eur Radiol 2022).",
    "<b>Recidief na radiotherapie</b>: na microwave met cement pijnscore van 6,3 naar 1,7 na 1 maand (82 patiënten, retrospectief; Wang et al., BMC Musculoskelet Disord 2022).",
    "<b>Lokale controle</b>: lokale tumorprogressie 5% na 1 tot 6 maanden en 22% na 6 tot 12 maanden na RFA met cement (Chen et al., N Am Spine Soc J 2024); 82,1% lokale controle na curatief bedoelde cryoablatie (23 van 28; Cazzato et al., Eur Radiol 2022).",
    "<b>Veiligheid</b>: complicaties 1% na RFA met cement (Chen et al., N Am Spine Soc J 2024) en graad III tot V 2,0% na cryoablatie (Sagoo et al., J Clin Neurosci 2021); asymptomatische cementlekkage bij 27,8% tot 30% van de laesies na microwave met cement."]
en['results'] = [
    "<b>Pain after RFA with cement</b>: pain score a mean <b>4.82 points lower</b> at 1 to 6 months (meta-analysis, 25 studies, 947 patients; Chen et al., N Am Spine Soc J 2024); prospective multicentre from 5.9 to 2.1 (50 patients; Bagla et al., Cardiovasc Intervent Radiol 2016).",
    "<b>Pain after cryoablation</b>: <b>5.03 points lower</b> at 1 month (8 mostly retrospective studies, 148 patients; Sagoo et al., J Clin Neurosci 2021); from 6.8 to 4.1 within 24 hours (Cazzato et al., Eur Radiol 2022).",
    "<b>Recurrence after radiotherapy</b>: after microwave with cement the pain score fell from 6.3 to 1.7 at 1 month (82 patients, retrospective; Wang et al., BMC Musculoskelet Disord 2022).",
    "<b>Local control</b>: local tumour progression 5% at 1 to 6 months and 22% at 6 to 12 months after RFA with cement (Chen et al., N Am Spine Soc J 2024); 82.1% local control after curative-intent cryoablation (23 of 28; Cazzato et al., Eur Radiol 2022).",
    "<b>Safety</b>: complications 1% after RFA with cement (Chen et al., N Am Spine Soc J 2024) and grade III to V 2.0% after cryoablation (Sagoo et al., J Clin Neurosci 2021); asymptomatic cement leakage in 27.8% to 30% of lesions after microwave with cement."]

# ---------- resultaten per groep ----------
VGL_KEY = 'ablatie+cement+radiotherapie|radiotherapie'
nl['res_groepen'] = [
    {"id": "pijn", "titel": "Pijnlijke wervelmetastasen",
     "regels": [
         {"m": "Pijnscore na RFA met cement, 1 tot 6 maanden", "g": "4,82 punten lager",
          "b": "95% BI 4,48 tot 5,16; meta-analyse, 25 studies, 947 patiënten (Chen et al., N Am Spine Soc J 2024)"},
         {"m": "Pijnscore na RFA, prospectief multicentrisch", "g": "5,9 → 2,1",
          "b": "50 patiënten in 8 Amerikaanse centra, cement bij 96% van de niveaus (Bagla et al., Cardiovasc Intervent Radiol 2016)"},
         {"m": "Pijnscore na cryoablatie, 1 maand", "g": "5,03 punten lager",
          "b": "95% BI 4,24 tot 5,82; systematische review, 8 overwegend retrospectieve studies, 148 patiënten (Sagoo et al., J Clin Neurosci 2021)"},
         {"m": "Recidief na radiotherapie: pijnscore na microwave met cement", "g": "6,3 → 1,7",
          "b": "Na 1 maand, 1,3 na 6 maanden; 82 patiënten, retrospectief (Wang et al., BMC Musculoskelet Disord 2022)"}],
     "vgl_sam": {
         VGL_KEY: {
             "k": "In de enige gerandomiseerde trial gaf RFA met cement bovenop conventionele radiotherapie geen betere pijncontrole na 3 maanden dan radiotherapie alleen.",
             "f": "Pijncontrole na 3 maanden 48% met ablatie tegen 50% zonder (p=0,92); complete pijnrespons 21% tegen 17% (p=0,77); mediane daling van de pijnscore 4 punten in beide armen. Snelheid en duur van de pijnrespons en kwaliteit van leven waren vergelijkbaar (Kotecha et al., Neuro-Oncology 2026).",
             "b": "Toxiciteit vergelijkbaar in beide armen (Kotecha et al., Neuro-Oncology 2026).",
             "n": "Dit berust op één studie: één centrum, fase 2, voortijdig gestopt na 63 patiënten (21 tegen 42); lokale controle en skeletgerelateerde gebeurtenissen staan niet in het abstract. De gerandomiseerde NCT07090122 onderzoekt skeletgerelateerde gebeurtenissen."}}},
    {"id": "lokaal", "titel": "Lokale tumorcontrole",
     "regels": [
         {"m": "Lokale tumorprogressie na RFA met cement", "g": "5%",
          "b": "Na 1 tot 6 maanden; 22% na 6 tot 12 maanden (95% BI 0 tot 48%) en 5% na meer dan 12 maanden; meta-analyse (Chen et al., N Am Spine Soc J 2024)"},
         {"m": "Lokale controle na curatief bedoelde cryoablatie", "g": "82,1%",
          "b": "23 van 28 metastasen, gemiddelde follow-up 25,9 maanden; retrospectief, twee centra (Cazzato et al., Eur Radiol 2022)"},
         {"m": "Lokale controle na microwave met cement", "g": "94,8%",
          "b": "Per wervel na 6 maanden, 140 wervels bij 91 patiënten; retrospectief (Chen et al., AJNR 2022)"},
         {"m": "Lokale controle na bipediculaire RFA met cement", "g": "96%",
          "b": "25 van 26 tumoren, mediane follow-up 16 weken; retrospectief (Tomasian et al., AJNR 2018)"}],
     "vgl_sam": {}},
    {"id": "alg", "titel": "Veiligheid en techniek",
     "regels": [
         {"m": "Complicaties na RFA met cement", "g": "1%",
          "b": "Gepoold, vooral voorbijgaande radiculaire pijn en asymptomatische cementlekkage (Chen et al., N Am Spine Soc J 2024)"},
         {"m": "Complicaties graad III tot V na cryoablatie", "g": "2,0%",
          "b": "3 van 148 patiënten; thermoprotectie bij 61,5% van de procedures (Sagoo et al., J Clin Neurosci 2021)"},
         {"m": "Asymptomatische cementlekkage na microwave met cement", "g": "27,8% en 30%",
          "b": "Per laesie (Wang et al., BMC Musculoskelet Disord 2022) en per wervel (Chen et al., AJNR 2022)"},
         {"m": "Thermisch zenuwletsel", "g": "1,1%",
          "b": "Graad 3, volledig hersteld (Chen et al., AJNR 2022); bij 69 patiënten één S1-zenuwletsel en één huidverbranding (Khan et al., AJNR 2018)"}],
     "vgl_sam": {}}]
en['res_groepen'] = [
    {"id": "pijn", "titel": "Painful vertebral metastases",
     "regels": [
         {"m": "Pain score after RFA with cement, 1 to 6 months", "g": "4.82 points lower",
          "b": "95% CI 4.48 to 5.16; meta-analysis, 25 studies, 947 patients (Chen et al., N Am Spine Soc J 2024)"},
         {"m": "Pain score after RFA, prospective multicentre", "g": "5.9 → 2.1",
          "b": "50 patients at 8 US centres, cement at 96% of levels (Bagla et al., Cardiovasc Intervent Radiol 2016)"},
         {"m": "Pain score after cryoablation, 1 month", "g": "5.03 points lower",
          "b": "95% CI 4.24 to 5.82; systematic review, 8 mostly retrospective studies, 148 patients (Sagoo et al., J Clin Neurosci 2021)"},
         {"m": "Recurrence after radiotherapy: pain score after microwave with cement", "g": "6.3 → 1.7",
          "b": "At 1 month, 1.3 at 6 months; 82 patients, retrospective (Wang et al., BMC Musculoskelet Disord 2022)"}],
     "vgl_sam": {
         VGL_KEY: {
             "k": "In the only randomised trial, RFA with cement on top of conventional radiotherapy gave no better pain control at 3 months than radiotherapy alone.",
             "f": "Pain control at 3 months 48% with ablation versus 50% without (p=0.92); complete pain response 21% versus 17% (p=0.77); median fall in pain score 4 points in both arms. Speed and duration of pain response and quality of life were comparable (Kotecha et al., Neuro-Oncology 2026).",
             "b": "Toxicity comparable in both arms (Kotecha et al., Neuro-Oncology 2026).",
             "n": "This rests on one study: single centre, phase 2, terminated early after 63 patients (21 versus 42); local control and skeletal-related events are not in the abstract. The randomised NCT07090122 is studying skeletal-related events."}}},
    {"id": "lokaal", "titel": "Local tumour control",
     "regels": [
         {"m": "Local tumour progression after RFA with cement", "g": "5%",
          "b": "At 1 to 6 months; 22% at 6 to 12 months (95% CI 0 to 48%) and 5% beyond 12 months; meta-analysis (Chen et al., N Am Spine Soc J 2024)"},
         {"m": "Local control after curative-intent cryoablation", "g": "82.1%",
          "b": "23 of 28 metastases, mean follow-up 25.9 months; retrospective, two centres (Cazzato et al., Eur Radiol 2022)"},
         {"m": "Local control after microwave with cement", "g": "94.8%",
          "b": "Per vertebra at 6 months, 140 vertebrae in 91 patients; retrospective (Chen et al., AJNR 2022)"},
         {"m": "Local control after bipedicular RFA with cement", "g": "96%",
          "b": "25 of 26 tumours, median follow-up 16 weeks; retrospective (Tomasian et al., AJNR 2018)"}],
     "vgl_sam": {}},
    {"id": "alg", "titel": "Safety and technique",
     "regels": [
         {"m": "Complications after RFA with cement", "g": "1%",
          "b": "Pooled, mainly transient radicular pain and asymptomatic cement leakage (Chen et al., N Am Spine Soc J 2024)"},
         {"m": "Grade III to V complications after cryoablation", "g": "2.0%",
          "b": "3 of 148 patients; thermoprotection in 61.5% of procedures (Sagoo et al., J Clin Neurosci 2021)"},
         {"m": "Asymptomatic cement leakage after microwave with cement", "g": "27.8% and 30%",
          "b": "Per lesion (Wang et al., BMC Musculoskelet Disord 2022) and per vertebra (Chen et al., AJNR 2022)"},
         {"m": "Thermal nerve injury", "g": "1.1%",
          "b": "Grade 3, fully recovered (Chen et al., AJNR 2022); in 69 patients one S1 nerve injury and one skin burn (Khan et al., AJNR 2018)"}],
     "vgl_sam": {}}]
nl['vgl_pop'] = {sl(U_KOTECHA): 'pijn'}
en['vgl_pop'] = {sl(U_KOTECHA): 'pijn'}
nl['vgl_res'] = {sl(U_KOTECHA): "Pijncontrole na 3 maanden 48% met RFA en cement plus radiotherapie tegen 50% na radiotherapie alleen (p=0,92); complete respons 21% tegen 17% (p=0,77); toxiciteit en kwaliteit van leven vergelijkbaar."}
en['vgl_res'] = {sl(U_KOTECHA): "Pain control at 3 months 48% with RFA and cement plus radiotherapy versus 50% with radiotherapy alone (p=0.92); complete response 21% versus 17% (p=0.77); toxicity and quality of life comparable."}
for taal in (nl, en):
    taal.pop('vgl_sam', None)
nl['res_noot'] = ("Het bewijs bestaat vooral uit retrospectieve series en meta-analyses daarvan, met uiteenlopende technieken en korte follow-up; lokale controle na cryoablatie liep uiteen van 60% tot 100% (Sagoo et al., J Clin Neurosci 2021). "
                  "De enige gerandomiseerde trial is klein en onderzocht ablatie bovenop radiotherapie, niet in plaats ervan.")
en['res_noot'] = ("The evidence consists mainly of retrospective series and meta-analyses of them, with varying techniques and short follow-up; local control after cryoablation ranged from 60% to 100% (Sagoo et al., J Clin Neurosci 2021). "
                  "The only randomised trial is small and studied ablation on top of radiotherapy, not instead of it.")

# ---------- alternatieven ----------
nl['alts'] = [
    ["Radiotherapie / SBRT", "Standaard bij pijnlijke wervelmetastasen: de richtlijn Wervelmetastasen (2026) adviseert 8 Gy in één fractie bij pijn zonder instabiliteit of myelumcompressie. SBRT (24 Gy in 2 fracties) gaf in een gerandomiseerde trial vaker een volledige pijnrespons na 3 maanden dan conventionele radiotherapie: 35% tegen 14% (Lancet Oncol 2021)."],
    ["Cementaugmentatie alleen", "Bij mechanische pijn door een inzakking zonder noodzaak tot tumorablatie; zie de pagina over vertebroplastiek."],
    ["Chirurgische decompressie / stabilisatie", "Bij instabiliteit of epidurale compressie met neurologische uitval."],
    ["Elektrochemotherapie (ECT)", "Experimentele optie bij laesies met epidurale uitbreiding; beschreven bij 2 patiënten (Cornelis et al., Cardiovasc Intervent Radiol 2019)."]]
en['alts'] = [
    ["Radiotherapy / SBRT", "Standard for painful vertebral metastases: the Dutch spinal metastases guideline (2026) advises a single 8 Gy fraction for pain without instability or cord compression. In a randomised trial, SBRT (24 Gy in 2 fractions) gave a complete pain response at 3 months more often than conventional radiotherapy: 35% versus 14% (Lancet Oncol 2021)."],
    ["Cement augmentation alone", "For mechanical pain from collapse without a need for tumour ablation; see the page on vertebroplasty."],
    ["Surgical decompression / stabilisation", "For instability or epidural compression with neurological deficit."],
    ["Electrochemotherapy (ECT)", "Experimental option for lesions with epidural extension; described in 2 patients (Cornelis et al., Cardiovasc Intervent Radiol 2019)."]]

# ---------- positie ----------
pos = c['pos'][KID]
pos['nl']['g'] = "De Nederlandse richtlijn Wervelmetastasen (2026) geeft geen aanbeveling over ablatie; radiotherapie is de standaard bij pijn."
pos['en']['g'] = "The Dutch spinal metastases guideline (2026) makes no recommendation on ablation; radiotherapy is the standard for pain."
pos['nl']['l'] = ""
pos['en']['l'] = ""

c['bijgewerkt'] = DATUM
c['afkortingen'].setdefault('BMC Musculoskeletal Disorders', 'BMC Musculoskelet Disord')
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
vc['pubs'][sl(U_KOTECHA)] = {"vs": ["rfa+cement+radiotherapie", "radiotherapie"],
                             "reden": "RCT radiotherapie plus RFA met vertebrale augmentatie tegen radiotherapie alleen",
                             "door": "paginamodel " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- vastleggen ----------
NOTITIE = (
    "Richtlijnen: Nederlandse richtlijn Wervelmetastasen (2026) nagelezen via de modules Pijnbestrijding en Radiotherapie: ablatie wordt alleen genoemd (RFA als een van de minimaal invasieve pijntechnieken), zonder aanbeveling; standpunt in guides bijgewerkt (stond 'ablatie vooral aanvullend', niet zo in de richtlijn), gl_kort en nl_regel geschreven. De module Radiotherapie is maar voor ruim de helft gelezen (lange pagina). "
    "NCCN (link naar categorie-overzicht, inlog nodig) niet te openen: standpunt niet nagelezen, geen gl_kort. "
    "Ontbrekende richtlijnen en consensus (niet opgenomen, nieuwe publicaties): NASS Appropriate Use Criteria 2025 (Cho et al., Spine J 2025, doi 10.1016/j.spinee.2024.12.028, staat op vertebroplastiek; abstract in archief: ablatie nooit met overeenstemming passend, in ongeveer de helft onzeker), de CIRSE-standaard voor botablatie 2022 (staat op bot-ablatie) en de NICE-procedurerichtlijn over RFA als aanvulling op kyfoplastiek of vertebroplastiek (alleen in zoekresultaat gezien, niet geopend). "
    "Correcties: Tomasian et al. (AJNR 2018) is retrospectief (ajnr.org nagelezen), stond als prospectief; eerste auteur aangevuld, bewijskracht retro. Bagla: tijdstip 'na 1 maand' bij 5,9 naar 2,1 staat niet in het abstract, weggehaald. "
    "Niet geverifieerd en daarom niet in de zichtbare tekst: Purnomo et al. (Eur Spine J 2026, geen abstract in de repo; SMD-getallen in de samenvatting niet na te lezen) en de systematische review in Diagnostics 2023 (geen abstract). "
    "Kotecha et al.: jaartal 2026 op de pagina, vertebroplastiek noemt 2025 (online 2025); PubMed niet bereikbaar, niet gecontroleerd. Vergelijking vastgelegd in vergelijkingen-correcties als rfa+cement+radiotherapie tegen radiotherapie (vgl_sam in groep pijn, ongunstig en zichtbaar). "
    "Voordelencheck: onderbouwd zijn snelle pijnverlichting (Cazzato, 24 uur), weinig complicaties (Chen meta 1%) en behandelbaarheid na eerdere bestraling (Wang), alle zonder vergelijkingsarm; kanttekening: Kotecha geen snellere of betere pijnrespons dan radiotherapie alleen, toxiciteit gelijk; algehele anesthesie in sommige centra (Khan). "
    "Niet te onderbouwen met vergelijkende getallen: opnameduur, dagbehandeling, sedatie tegen anesthesie, herstel, tijd tot systemische therapie, weefseldiagnose in dezelfde sessie, kosten. "
    "Kosten: Markov-kosteneffectiviteitsmodel (Pract Radiat Oncol 2022, doi 10.1016/j.prro.2021.12.012, archief): RFA duurder en minder effectief dan 8 Gy in één fractie; ongunstig, modelstudie, niet op de pagina, niet opgenomen. "
    "Mogelijk ontbrekende studies: Shaik et al. (Healthcare 2025, kyfoplastiek en radiotherapie met of zonder RFA, staat op vertebroplastiek), de prospectieve RFA-met-cementstudie PMID 31561656 (abstract in repo) en de grote prospectieve OPuS One-studie (Levy et al., CVIR 2023, staat op bot-ablatie). "
    "Stap 5 (lay 2): naam_kort Wervelablatie; res_groepen Pijnlijke wervelmetastasen / Lokale tumorcontrole / Veiligheid en techniek; MOTION (botmetastasen in het algemeen) uit de zichtbare tekst, blijft in de literatuur; pos.l leeg; top-level vgl_sam bestond niet.")
pm = laad('pipeline/paginamodel.json')
for x in pm['paginas']:
    if x['id'] == KID:
        x.update({'status': 'af', 'datum': DATUM, 'notities': NOTITIE, 'voordelen': True, 'opzet2': True})
sla('pipeline/paginamodel.json', pm)
ng = laad('pipeline/nagelopen.json'); ng[KID] = DATUM; sla('pipeline/nagelopen.json', ng)
print('ok')
