#!/usr/bin/env python3
# Kaartenronde 2026-12-25 (zuinig), pagina vertebroplastiek (cementaugmentatie bij wervelmetastasen).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo, data/archief/screening/JJJJ.json):
# - Winston et al., Neurosurgery 2026 (10.1227/neu.0000000000003846): "Forty-two of 445 patients (9.8%) failed kyphoplasty",
#   318 dagen, 10.3% (95% CI 7.5%-13.6%), HR 1.09 / 1.16 / 1.05 / 1.93, "spinal instability neoplastic score >=11".
# - Stringam et al., Radiol Imaging Cancer 2025 (10.1148/rycan.240122): "638 spinal levels in 335 patients", 15% (93 of 638),
#   13% (81 of 638), 30% (190 of 638), "81% (519 of 638)", 10.4%, "0.6% (four of 638)".
# - Bae et al., Spine J 2016 (10.1016/j.spinee.2015.11.033): "Three hundred forty-two patients", VAS 5.8 naar 2.7,
#   "206 patients (60%)", 70% SVP en 104 BKP, compressie 47% tegen 30%.
# - Chew et al., Clin Radiol 2011 (data/bronnen/abstracts.json): "under local anaesthetic" (belasting, verdoving).
# - Kobayashi et al., Ann Oncol 2009 (data/bronnen/abstracts.json): "Median time to response was 1 day" (belasting, herstel).
# - data/bronnen/trials.json NCT04242589: ACTIVE_NOT_RECRUITING, inclusie 22, primair klaar 2027-03-01, update 2026-11-04.
import json, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-25'
K = 'vertebroplastiek'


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


def vervang_tekst(lst, i, oud, nieuw_):
    """Vervang een deel van een rij-samenvatting (element 3 van een literatuurrij)."""
    s = lst[i]
    if nieuw_ in s and oud not in s:
        return True
    if oud in s:
        lst[i] = s.replace(oud, nieuw_)
        return True
    print('NIET GEVONDEN:', str(oud)[:90])
    return False


def rij(lijst, url):
    for r in lijst:
        if norm(r[2]) == norm(url):
            return r
    return None


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
WIN = 'https://doi.org/10.1227/neu.0000000000003846'
STR = 'https://doi.org/10.1148/rycan.240122'
BAE = 'https://doi.org/10.1016/j.spinee.2015.11.033'
nieuw = [
    (
        ["Predictors of Kyphoplasty Failures Requiring Surgical Stabilization in Patients With Cancer With Pathological Vertebral Body Fractures.",
         "Neurosurgery · 2026", WIN,
         "<b>Opzet:</b> retrospectieve analyse in één kankercentrum (2015 tot 2020) van 445 patiënten met een pathologische thoracolumbale wervelfractuur door metastasen, behandeld met kyfoplastiek van één of twee niveaus; primaire uitkomst was falen van de kyfoplastiek, gedefinieerd als terugkeer naar de operatiekamer voor schroeffixatie, geanalyseerd met competing-risk-regressie. <b>Resultaten:</b> 42 van de 445 patiënten (9,8%) faalden, gemiddeld 318 dagen na de ingreep; cumulatieve incidentie na 5 jaar 10,3% (95% BI 7,5% tot 13,6%). Na onderlinge correctie gingen een grotere focale kyfosehoek (HR 1,09), een hogere SINS-score (HR 1,16), meer vernauwing van het wervelkanaal (HR 1,05) en aantasting van de achterste elementen (HR 1,93) samen met meer falen; geslacht, leeftijd, ligging en type botlaesie niet. <b>Kanttekening:</b> retrospectief en één centrum; falen telt alleen wie opnieuw werd geopereerd, dus wie daarvoor te ziek was valt erbuiten. <b>Betekenis:</b> de auteurs adviseren bij een SINS-score van 11 of hoger, aangedane achterste elementen, vernauwing van het kanaal en duidelijke kyfose eerst chirurgische stabilisatie te overwegen, vooral bij een verwachte lange overleving.",
         202601, "Winston et al.", {"d": "retro", "n": 445, "mc": 0, "cmp": 0, "t": "C"}],
        ["Predictors of Kyphoplasty Failures Requiring Surgical Stabilization in Patients With Cancer With Pathological Vertebral Body Fractures.",
         "Neurosurgery · 2026", WIN,
         "<b>Design:</b> retrospective analysis at a single cancer centre (2015 to 2020) of 445 patients with a pathological thoracolumbar vertebral fracture from metastases, treated with one or two level kyphoplasty; the primary outcome was kyphoplasty failure, defined as return to the operating room for pedicle screw fixation, analysed with competing risk regression. <b>Results:</b> 42 of 445 patients (9.8%) failed, at a mean of 318 days after the procedure; 5-year cumulative incidence 10.3% (95% CI 7.5% to 13.6%). After mutual adjustment a larger focal kyphotic angle (HR 1.09), a higher SINS score (HR 1.16), more spinal canal compromise (HR 1.05) and posterior element involvement (HR 1.93) were associated with more failure; sex, age, location and type of bone lesion were not. <b>Caveat:</b> retrospective and single centre; failure counts only patients who were operated again, so those too ill for surgery are not captured. <b>Meaning:</b> the authors advise considering up-front surgical stabilisation with a SINS score of 11 or more, posterior element involvement, canal compromise and marked kyphosis, particularly with anticipated long survival.",
         202601, "Winston et al.", {"d": "retro", "n": 445, "mc": 0, "cmp": 0, "t": "C"}],
    ),
    (
        ["Safety, Efficacy, and Adjacent-level Fracture Risk Following Vertebral Augmentation and Radiofrequency Ablation for the Treatment of Spine Metastases in Patients with Cancer.",
         "Radiology: Imaging Cancer · 2025", STR,
         "<b>Opzet:</b> retrospectieve studie in één instituut (januari 2017 tot september 2020) bij 335 kankerpatiënten met 638 behandelde niveaus: cementaugmentatie met of zonder RFA bij pathologische wervelfracturen; primaire uitkomst pijn op de VAS (0 tot 10) vóór de ingreep, bij de eerste controle en na 2 tot 4 weken. Epidurale tumor bij 15%, retropulsie van botfragmenten bij 13% en erosie van de achterwand bij 30% van de niveaus. <b>Resultaten:</b> duidelijke pijnvermindering (meer dan 2 punten) bij 81% (519 van 638); fractuur van een aangrenzend niveau bij 10,4% van de patiënten; complicaties van graad 3 of hoger (CTCAE) bij 0,6% (4 van 638). RFA en behandeling lumbaal gingen samen met minder epidurale cementlekkage. <b>Kanttekening:</b> retrospectief, één centrum, korte follow-up en geen vergelijking van pijn met en zonder RFA. <b>Betekenis:</b> grote recente serie uit een kankercentrum met veel technisch moeilijke niveaus en weinig ernstige complicaties.",
         202501, "Stringam et al.", {"d": "retro", "n": 335, "mc": 0, "cmp": 0, "t": "B"}],
        ["Safety, Efficacy, and Adjacent-level Fracture Risk Following Vertebral Augmentation and Radiofrequency Ablation for the Treatment of Spine Metastases in Patients with Cancer.",
         "Radiology: Imaging Cancer · 2025", STR,
         "<b>Design:</b> retrospective single-institution study (January 2017 to September 2020) of 335 patients with cancer and 638 treated levels: vertebral augmentation with or without RFA for pathological spine fractures; primary outcome pain on the VAS (0 to 10) before the procedure, at first follow-up and at 2 to 4 weeks. Epidural tumour in 15%, retropulsion of bone fragments in 13% and posterior wall erosion in 30% of levels. <b>Results:</b> substantial pain improvement (more than 2 points) in 81% (519 of 638); adjacent-level fracture in 10.4% of patients; complications of grade 3 or higher (CTCAE) in 0.6% (4 of 638). RFA and lumbar treatment were associated with less epidural cement leakage. <b>Caveat:</b> retrospective, single centre, short follow-up and no comparison of pain with and without RFA. <b>Meaning:</b> a large recent cancer-centre series with many technically difficult levels and few serious complications.",
         202501, "Stringam et al.", {"d": "retro", "n": 335, "mc": 0, "cmp": 0, "t": "B"}],
    ),
    (
        ["Percutaneous vertebroplasty for patients with metastatic compression fractures of the thoracolumbar spine: clinical and radiological factors affecting functional outcomes.",
         "The Spine Journal · 2016", BAE,
         "<b>Opzet:</b> retrospectieve observationele studie (National Cancer Center Korea, maart 2002 tot september 2013) bij 342 patiënten met een pijnlijke metastatische compressiefractuur van een solide tumor (myeloom en leukemie uitgesloten), behandeld met vertebroplastiek (70%) of ballonkyfoplastiek (104 patiënten); effectief was een daling van de VAS van ten minste 3 punten. <b>Resultaten:</b> de VAS daalde gemiddeld van 5,8 naar 2,7; effectief bij 206 patiënten (60%). Paravertebrale uitbreiding en aantasting van de achterste kolom stonden pijnverbetering niet in de weg: patiënten met radiculopathie, aantasting van de achterste kolom of van meer dan vier van de zes kolommen hadden vooraf meer pijn en verbeterden vaker effectief. Ballonkyfoplastiek gaf geen grotere pijnwinst dan vertebroplastiek, bij een grotere inzakking vooraf (gemiddeld 47% tegen 30%). Andere botmetastasen gingen samen met minder verbetering van de KPS. <b>Kanttekening:</b> retrospectief; de vergelijking tussen kyfoplastiek en vertebroplastiek is niet gecorrigeerd. <b>Betekenis:</b> grote oncologische serie die laat zien dat uitbreiding naar de achterste kolom geen reden hoeft te zijn om van cementaugmentatie af te zien.",
         201601, "Bae et al.", {"d": "retro", "n": 342, "mc": 0, "cmp": 0, "t": "C"}],
        ["Percutaneous vertebroplasty for patients with metastatic compression fractures of the thoracolumbar spine: clinical and radiological factors affecting functional outcomes.",
         "The Spine Journal · 2016", BAE,
         "<b>Design:</b> retrospective observational study (National Cancer Center Korea, March 2002 to September 2013) of 342 patients with a painful metastatic compression fracture from a solid cancer (myeloma and leukaemia excluded), treated with vertebroplasty (70%) or balloon kyphoplasty (104 patients); effective was defined as a VAS drop of at least 3 points. <b>Results:</b> VAS fell from a mean of 5.8 to 2.7; effective in 206 patients (60%). Paravertebral extension and posterior column involvement did not preclude pain improvement: patients with radiculopathy, posterior column involvement or involvement of more than four of six columns had more pain at baseline and improved effectively more often. Balloon kyphoplasty gave no greater pain improvement than vertebroplasty, despite more collapse at baseline (mean 47% versus 30%). Other bone metastases were associated with less KPS improvement. <b>Caveat:</b> retrospective; the kyphoplasty versus vertebroplasty comparison is unadjusted. <b>Meaning:</b> a large oncological series showing that extension into the posterior column need not be a reason to forgo cement augmentation.",
         201601, "Bae et al.", {"d": "retro", "n": 342, "mc": 0, "cmp": 0, "t": "C"}],
    ),
]
for rnl, ren in nieuw:
    al = {norm(r[2]) for lst in ('core', 'latest') for r in nl[lst]}
    if norm(rnl[2]) not in al:
        nl['latest'].append(rnl)
        en['latest'].append(ren)

# ---------- 2. Samenvattingen: getallen die niet in het abstract staan (taken 1e69f46daf, ad21b337d4) ----------
# Bouza et al. 2009: 306 patiënten en 741 niveaus staan niet in het abstract (alleen "seven relevant studies").
r_nl, r_en = rij(nl['core'], 'https://bmcpalliatcare.biomedcentral.com/articles/10.1186/1472-684X-8-12'), rij(en['core'], 'https://bmcpalliatcare.biomedcentral.com/articles/10.1186/1472-684X-8-12')
vervang_tekst(r_nl, 3, "7 studies (2003 tot 2008) met 306 patienten en 741 behandelde wervelniveaus met ballonkyfoplastiek", "7 niet-gerandomiseerde studies (2003 tot 2008) naar ballonkyfoplastiek")
vervang_tekst(r_en, 3, "7 studies (2003 to 2008) with 306 patients and 741 treated vertebral levels undergoing balloon kyphoplasty", "7 non-randomised studies (2003 to 2008) of balloon kyphoplasty")
# Hu et al. 2022: "bijna 70%" is afgeleid en naar boven afgerond; de absolute kosten staan al in de samenvatting.
r_nl, r_en = rij(nl['latest'], 'https://doi.org/10.1055/s-0042-1758121'), rij(en['latest'], 'https://doi.org/10.1055/s-0042-1758121')
vervang_tekst(r_nl, 3, "klinisch bescheiden, tegen bijna 70% hogere kosten.", "klinisch bescheiden, tegen duidelijk hogere kosten.")
vervang_tekst(r_en, 3, "clinically modest, at almost 70% higher cost.", "clinically modest, at clearly higher cost.")

# ---------- 3. Lopende studie NCT04242589: status volgens trials.json ----------
r_nl, r_en = rij(nl['ongoing'], 'https://clinicaltrials.gov/study/NCT04242589'), rij(en['ongoing'], 'https://clinicaltrials.gov/study/NCT04242589')
vervang_tekst(r_nl, 3, "<b>Status:</b> Recruiting, opgegeven primaire einddatum september 2025, laatste registratie-update 26 juni 2025.",
              "<b>Status:</b> actief, werving gesloten (Active, not recruiting), 22 patiënten ingeschreven volgens het register; opgegeven primaire einddatum maart 2027, laatste registratie-update 4 november 2026.")
vervang_tekst(r_en, 3, "<b>Status:</b> Recruiting, stated primary completion September 2025, last registry update 26 June 2025.",
              "<b>Status:</b> Active, not recruiting, 22 patients enrolled according to the registry; stated primary completion March 2027, last registry update 4 November 2026.")
for r in (r_nl, r_en):
    if r[4] == 202506:
        r[4] = 202611

# ---------- 4. Tekstwijzigingen (vijf) ----------
# (1) lim[0]: kyfoplastiek faalt vaker bij instabiliteitskenmerken (Winston et al. 2026); Shimony-zin ingekort.
vervang_lijst(nl['lim'],
    "Instabiliteit, epidurale compressie of neurologische uitval vragen eerst beoordeling voor chirurgische stabilisatie of decompressie; daar was het oordeel van NASS meestal onzeker (Cho et al., Spine J 2025). Lichte tot matige epidurale uitbreiding bleek in een retrospectieve serie geen beletsel: bij 50 patiënten, 18 met contact met ruggenmerg of zenuwwortels, verschilden pijn en mobiliteit niet naar de mate van uitbreiding en vroeg geen complicatie om chirurgie (Shimony et al., Radiology 2004).",
    "Instabiliteit, epidurale compressie of neurologische uitval vragen eerst beoordeling voor chirurgische stabilisatie of decompressie; daar was het oordeel van NASS meestal onzeker (Cho et al., Spine J 2025). Na kyfoplastiek had 9,8% van 445 kankerpatiënten later alsnog schroeffixatie nodig, vaker bij een hogere SINS-score, aangedane achterste elementen, vernauwing van het wervelkanaal en meer kyfose (retrospectief; Winston et al., Neurosurgery 2026). Lichte tot matige epidurale uitbreiding was in een retrospectieve serie (50 patiënten) geen beletsel: pijn en mobiliteit verschilden niet naar de mate van uitbreiding (Shimony et al., Radiology 2004).")
vervang_lijst(en['lim'],
    "Instability, epidural compression or neurological deficit first require assessment for surgical stabilisation or decompression; there the NASS rating was mostly uncertain (Cho et al., Spine J 2025). Mild to moderate epidural involvement proved no barrier in a retrospective series: in 50 patients, 18 with contact with the spinal cord or nerve roots, pain and mobility did not differ by degree of involvement and no complication required surgery (Shimony et al., Radiology 2004).",
    "Instability, epidural compression or neurological deficit first require assessment for surgical stabilisation or decompression; there the NASS rating was mostly uncertain (Cho et al., Spine J 2025). After kyphoplasty 9.8% of 445 patients with cancer later still needed pedicle screw fixation, more often with a higher SINS score, posterior element involvement, spinal canal compromise and more kyphosis (retrospective; Winston et al., Neurosurgery 2026). Mild to moderate epidural involvement was no barrier in a retrospective series (50 patients): pain and mobility did not differ by degree of involvement (Shimony et al., Radiology 2004).")

# (2) results[0] Pijn en functie: twee grote oncologische series (Stringam et al. 2025; Bae et al. 2016).
PIJN_NL = "<b>Pijn en functie</b>: in een systematische review (3426 patiënten, overwegend niet-gerandomiseerd) daalde de pijnscore bij de eerste controle van 7,48 naar 3,00 na vertebroplastiek en van 7,05 naar 2,96 na kyfoplastiek; de ODI verbeterde van 74,68 naar 17,73 en van 66,02 naar 34,73 (Sorensen et al., Spine J 2019). In een prospectieve serie (115 patiënten) daalde de VAS mediaan 4 punten (Markmiller et al., 2015). In een prospectieve fase 1/2-studie (33 patiënten) reageerde 70% (95% BI 54% tot 83%) na 1 week, met een mediane tijd tot respons van 1 dag (Kobayashi et al., Ann Oncol 2009)."
PIJN_EN = "<b>Pain and function</b>: in a systematic review (3426 patients, mostly non-randomised) the pain score at first follow-up fell from 7.48 to 3.00 after vertebroplasty and from 7.05 to 2.96 after kyphoplasty; ODI improved from 74.68 to 17.73 and from 66.02 to 34.73 (Sorensen et al., Spine J 2019). In a prospective series (115 patients) VAS fell by a median of 4 points (Markmiller et al., 2015). In a prospective phase 1/2 study (33 patients) 70% (95% CI 54% to 83%) responded at 1 week, with a median time to response of 1 day (Kobayashi et al., Ann Oncol 2009)."
vervang_lijst(nl['results'], PIJN_NL, PIJN_NL + " In twee retrospectieve kankercentrumseries had 81% van 638 niveaus meer dan 2 punten minder pijn (Stringam et al., Radiol Imaging Cancer 2025) en daalde de VAS van 5,8 naar 2,7, zonder verschil tussen kyfoplastiek en vertebroplastiek (Bae et al., Spine J 2016).")
vervang_lijst(en['results'], PIJN_EN, PIJN_EN + " In two retrospective cancer-centre series 81% of 638 levels had more than 2 points less pain (Stringam et al., Radiol Imaging Cancer 2025) and VAS fell from 5.8 to 2.7, with no difference between kyphoplasty and vertebroplasty (Bae et al., Spine J 2016).")

# (3) res_groepen pijn: ODI samengevoegd in de Sorensen-regel; vrijgekomen regel voor Stringam et al. 2025.
gp_nl, gp_en = groep(nl, 'pijn')['regels'], groep(en, 'pijn')['regels']
vervang_lijst(gp_nl,
    {"m": "Pijnscore bij de eerste controle, vertebroplastiek", "g": "7,48 → 3,00", "b": "Kyfoplastiek 7,05 → 2,96; systematische review, 3426 patiënten, overwegend niet-gerandomiseerd (Sorensen et al., Spine J 2019)"},
    {"m": "Pijnscore bij de eerste controle, vertebroplastiek", "g": "7,48 → 3,00", "b": "Kyfoplastiek 7,05 → 2,96; ODI 74,68 → 17,73 en 66,02 → 34,73; systematische review, 3426 patiënten, overwegend niet-gerandomiseerd (Sorensen et al., Spine J 2019)"})
vervang_lijst(gp_en,
    {"m": "Pain score at first follow-up, vertebroplasty", "g": "7.48 → 3.00", "b": "Kyphoplasty 7.05 → 2.96; systematic review, 3426 patients, mostly non-randomised (Sorensen et al., Spine J 2019)"},
    {"m": "Pain score at first follow-up, vertebroplasty", "g": "7.48 → 3.00", "b": "Kyphoplasty 7.05 → 2.96; ODI 74.68 → 17.73 and 66.02 → 34.73; systematic review, 3426 patients, mostly non-randomised (Sorensen et al., Spine J 2019)"})
vervang_lijst(gp_nl,
    {"m": "Oswestry Disability Index, vertebroplastiek", "g": "74,68 → 17,73", "b": "Kyfoplastiek 66,02 → 34,73 (Sorensen et al., Spine J 2019)"},
    {"m": "Meer dan 2 punten minder pijn, kankercentrum", "g": "81%", "b": "519 van 638 niveaus bij 335 patiënten, waarvan 15% met epidurale tumor en 30% met erosie van de achterwand; retrospectief (Stringam et al., Radiol Imaging Cancer 2025)"})
vervang_lijst(gp_en,
    {"m": "Oswestry Disability Index, vertebroplasty", "g": "74.68 → 17.73", "b": "Kyphoplasty 66.02 → 34.73 (Sorensen et al., Spine J 2019)"},
    {"m": "More than 2 points less pain, cancer centre", "g": "81%", "b": "519 of 638 levels in 335 patients, 15% with epidural tumour and 30% with posterior wall erosion; retrospective (Stringam et al., Radiol Imaging Cancer 2025)"})

# (4) res_groepen alg: ernstige complicaties in de grote kankercentrumserie.
ga_nl, ga_en = groep(nl, 'alg')['regels'], groep(en, 'alg')['regels']
vervang_lijst(ga_nl,
    {"m": "Symptomatische complicaties", "g": "3,41%", "b": "Alle complicaties samen 25,5%; systematische review van 76 studies, 3234 patiënten (Correia et al., J Bone Oncol 2026); een oudere review (30 studies, 987 patiënten) telde vijf sterfgevallen door de ingreep (Chew et al., Clin Radiol 2011)"},
    {"m": "Symptomatische complicaties", "g": "3,41%", "b": "Alle complicaties samen 25,5%; systematische review van 76 studies, 3234 patiënten (Correia et al., J Bone Oncol 2026); graad 3 of hoger bij 0,6% van 638 niveaus in een recente kankercentrumserie (Stringam et al., Radiol Imaging Cancer 2025); een oudere review (30 studies, 987 patiënten) telde vijf sterfgevallen door de ingreep (Chew et al., Clin Radiol 2011)"})
vervang_lijst(ga_en,
    {"m": "Symptomatic complications", "g": "3.41%", "b": "All complications together 25.5%; systematic review of 76 studies, 3234 patients (Correia et al., J Bone Oncol 2026); an older review (30 studies, 987 patients) counted five procedure-related deaths (Chew et al., Clin Radiol 2011)"},
    {"m": "Symptomatic complications", "g": "3.41%", "b": "All complications together 25.5%; systematic review of 76 studies, 3234 patients (Correia et al., J Bone Oncol 2026); grade 3 or higher in 0.6% of 638 levels in a recent cancer-centre series (Stringam et al., Radiol Imaging Cancer 2025); an older review (30 studies, 987 patients) counted five procedure-related deaths (Chew et al., Clin Radiol 2011)"})

# (5) results[3] Veiligheid: dezelfde aanvulling in de platte lijst.
vervang_lijst(nl['results'],
    "<b>Veiligheid</b>: in een systematische review van 76 studies (3234 patiënten) gewogen 25,5% complicaties maar <b>3,41% symptomatisch</b>; cementlekkage 20,7% (meestal asymptomatisch, vaker gevonden bij CT-controle: 28,6% versus 11,9%) en longcementembolie 1,08% (Correia et al., J Bone Oncol 2026). Bij cervicale vertebroplastiek (130 patiënten) 1,5% ernstige complicaties, waaronder één fatale cementmigratie (0,7%) (Clarençon et al., Eur Radiol 2019). Een oudere systematische review (30 studies, 987 patiënten met metastasen of myeloom) telde vijf sterfgevallen door de ingreep en 19 andere ernstige complicaties (Chew et al., Clin Radiol 2011).",
    "<b>Veiligheid</b>: in een systematische review van 76 studies (3234 patiënten) gewogen 25,5% complicaties maar <b>3,41% symptomatisch</b>; cementlekkage 20,7% (meestal asymptomatisch, vaker gevonden bij CT-controle: 28,6% versus 11,9%) en longcementembolie 1,08% (Correia et al., J Bone Oncol 2026); graad 3 of hoger bij 0,6% van 638 niveaus (Stringam et al., Radiol Imaging Cancer 2025). Bij cervicale vertebroplastiek (130 patiënten) 1,5% ernstige complicaties, waaronder één fatale cementmigratie (0,7%) (Clarençon et al., Eur Radiol 2019). Een oudere systematische review (30 studies, 987 patiënten met metastasen of myeloom) telde vijf sterfgevallen door de ingreep en 19 andere ernstige complicaties (Chew et al., Clin Radiol 2011).")
vervang_lijst(en['results'],
    "<b>Safety</b>: in a systematic review of 76 studies (3234 patients) weighted 25.5% complications but <b>3.41% symptomatic</b>; cement leakage 20.7% (mostly asymptomatic, found more often with CT follow-up: 28.6% versus 11.9%) and pulmonary cement embolism 1.08% (Correia et al., J Bone Oncol 2026). In cervical vertebroplasty (130 patients) 1.5% major complications, including one fatal cement migration (0.7%) (Clarençon et al., Eur Radiol 2019). An older systematic review (30 studies, 987 patients with metastases or myeloma) counted five procedure-related deaths and 19 further serious complications (Chew et al., Clin Radiol 2011).",
    "<b>Safety</b>: in a systematic review of 76 studies (3234 patients) weighted 25.5% complications but <b>3.41% symptomatic</b>; cement leakage 20.7% (mostly asymptomatic, found more often with CT follow-up: 28.6% versus 11.9%) and pulmonary cement embolism 1.08% (Correia et al., J Bone Oncol 2026); grade 3 or higher in 0.6% of 638 levels (Stringam et al., Radiol Imaging Cancer 2025). In cervical vertebroplasty (130 patients) 1.5% major complications, including one fatal cement migration (0.7%) (Clarençon et al., Eur Radiol 2019). An older systematic review (30 studies, 987 patients with metastases or myeloma) counted five procedure-related deaths and 19 further serious complications (Chew et al., Clin Radiol 2011).")

# vgl_pop: de nieuwe studies zijn geen vergelijkingen; Stringam en Bae horen bij pijn, Winston bij veiligheid en techniek.
for taal in (nl, en):
    taal['vgl_pop'].setdefault(norm(STR), 'pijn')
    taal['vgl_pop'].setdefault(norm(BAE), 'pijn')
    taal['vgl_pop'].setdefault(norm(WIN), 'alg')

schrijf('content.json', d)

# ---------- 5. gezien.json ----------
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


# exacte titels en PMID's uit de bronbestanden
TIT, PM = {}, {}
for x in laad('data/archief/overzicht.json')['kaarten'][K]['kandidaten']:
    s = (x.get('doi') or '').lower() or 'pmid:' + str(x.get('pmid'))
    TIT[s] = x['titel']
    if x.get('pmid'):
        PM[s] = str(x['pmid'])
        TIT.setdefault('pmid:' + str(x['pmid']), x['titel'])
for x in laad('data/bronnen/nieuw.json')['items']:
    s = (x.get('doi') or '').lower() or 'pmid:' + str(x.get('pmid'))
    TIT[s] = x['titel']
    if x.get('pmid'):
        PM.setdefault(s, str(x['pmid']))
for x in laad('data/kandidaten.json')['kandidaten']:
    s = (x.get('doi') or '').lower()
    if s:
        TIT.setdefault(s, x.get('titel'))


def zet(sleutel, besluit, reden, bron, kaart=K):
    if sleutel.startswith('pmid:'):
        doi, pmid = None, sleutel[5:]
    else:
        doi, pmid = sleutel, PM.get(sleutel.lower())
    titel = TIT.get(sleutel.lower()) or TIT.get('pmid:' + str(pmid))
    if not titel:
        print('GEEN TITEL:', sleutel)
        return
    gz(doi, titel, besluit, reden, bron, kaart=kaart, pmid=pmid)


GO, GA, AF, WO = 'opgenomen', 'gezien_archief', 'afgewezen', 'wacht_op_index'
ARCHIEF = [
    # opgenomen
    ('10.1227/neu.0000000000003846', GO, 'retrospectief, 445 kankerpatiënten: 9,8% faalde na kyfoplastiek en kreeg alsnog schroeffixatie; voorspellers van instabiliteit (lim)', K),
    ('10.1148/rycan.240122', GO, 'retrospectief, 335 kankerpatiënten en 638 niveaus: 81% meer dan 2 punten minder pijn, graad 3 of hoger 0,6% (results, veiligheid)', K),
    ('10.1016/j.spinee.2015.11.033', GO, 'retrospectief, 342 patiënten met solide tumoren: VAS 5,8 naar 2,7, aantasting achterste kolom geen beletsel, kyfoplastiek niet beter dan vertebroplastiek (ongecorrigeerd); screening noemde ten onrechte n=206', K),
    # gezien, niet opgenomen (oncologisch relevant, maar zwakker of gedekt)
    ('10.1016/j.jbo.2021.100365', GA, 'retrospectief, 309 patiënten: lekkage 61,17%, intern gevalideerd risicomodel (AUROC 0,69); lekkagecijfers al gedekt door Correia 2026 en Corcos 2014', K),
    ('10.1007/s00330-018-5647-0', GA, 'intracardiale cementembolie bij 3,9% (symptomatisch 0,32% van de ingrepen) in een gemengde serie van 1512 patiënten, 39,9% maligne; geen aparte oncologische cijfers', K),
    ('10.1007/s00256-012-1365-x', GA, 'eenarmige serie (202 patiënten), lekkage 58,6% en longcementembolie 7,8% zonder majeure complicaties; gedekt door de reviews op de pagina', K),
    ('10.1016/j.wneu.2017.08.130', GA, 'ongecorrigeerde overlevingsvergelijking conservatief, vertebroplastiek en open chirurgie (140 patiënten, longkanker); overleving weerspiegelt selectie', K),
    ('10.1016/j.ijrobp.2019.01.072', GA, 'fase 2, 29 patiënten (23 met profylactische vertebroplastiek na SABR), vergelijking met historische controle; te klein en profylactische indicatie', K),
    ('10.1016/j.jbo.2024.100615', GA, 'retrospectief myeloom (51 met cement tegen 102 zonder): langere PFS en OS na cement weerspiegelen waarschijnlijk selectie', K),
    ('10.1080/02688697.2020.1729959', GA, 'klein (67), ongecorrigeerd, subtotale resectie tegen vertebroplastiek; pijn gelijk, geen getallen per arm', K),
    ('10.1002/jso.22101', GA, 'klein (73 myeloompatiënten), retrospectief en ongecorrigeerd: kyfoplastiek tegen radiotherapie of alleen systemisch', K),
    ('10.1186/s12885-016-2495-7', GA, 'retrospectief myeloom (183): kyfoplastiek of brace per protocol, uitkomst vooral afhankelijk van tijd tot presentatie; ongecorrigeerd', K),
    ('10.36076/ppj.2011/14/447', GA, 'retrospectief, 201 ingrepen: 88% respons; volgorde van radiotherapie en cement maakte voor de pijn niet uit (ander eindpunt dan Jomy 2026, geen getallen per volgorde); zelfde publicatie als PMID 21927049', K),
    ('pmid:21927049', GA, 'zelfde publicatie als 10.36076/ppj.2011/14/447', K),
    ('10.3390/jcm14092908', GA, 'gemengde populatie (888 patiënten, osteoporose en tumor): lekkage per techniek, ongecorrigeerd voor indicatie', K),
    ('10.1007/s00270-006-0146-0', GA, 'gemengde, overwegend osteoporotische serie (283, gemiddelde leeftijd 73,8); geen aparte oncologische cijfers', K),
    ('10.1016/j.jvir.2009.01.037', GA, 'gemengde serie (525); patiënten zonder kanker vaker pijnvrij (OR 1,60), geen aparte oncologische cijfers', K),
    ('pmid:39087971', GA, 'gemengde, overwegend niet-oncologische serie (1318 kyfoplastieken), nieuwe fracturen; geen aparte oncologische cijfers', K),
    ('10.1016/j.acra.2022.11.015', GA, 'techniekvariant (unipediculair tegen bipediculair), klein (82) en retrospectief', K),
    ('10.1186/s13018-023-03608-9', GA, 'klein (87), ongecorrigeerd, kyfoplastiek tegen chirurgische fixatie bij achterwanddefect', K),
    ('10.1016/j.jvir.2012.06.007', GA, 'eenarmige serie (92 patiënten met longkanker), geen majeure complicaties; gedekt door de reviews op de pagina', K),
    ('pmid:24762595', GA, 'klein (80), retrospectief, kyfoplastiek tegen vertebroplastiek; voor dezelfde vraag is Bae et al. 2016 (342) opgenomen', K),
    ('10.1007/s00256-020-03473-1', GA, 'klein (63), retrospectief: RFA plus cement gaf geen extra pijnwinst tegenover kyfoplastiek; ongecorrigeerd, sluit aan bij vgl_sam', K),
    ('10.1016/j.ejrad.2025.112017', GA, 'ongecorrigeerde vergelijking (23 tegen 46): na 24 weken betere lokale controle (91,30% tegen 78,26%) en minder lekkage met MWA; komt als niet-gecorrigeerde studie niet in aanmerking voor de vergelijking', K),
    ('10.1016/j.clineuro.2018.08.014', AF, 'geen oncologie: osteoporotische NSQIP-populatie (uitgezaaide kanker als risicofactor voor 30-dagensterfte, OR 7,09)', None),
    ('10.1016/j.spinee.2014.08.274', AF, 'dubbel: congresversie van Korovessis et al. (Spine 2014), al op de pagina', K),
    ('10.1186/s12891-023-07041-1', AF, 'geen oncologie: osteoporotische fracturen zonder oncologisch proces', None),
    ('10.1007/s00402-010-1236-7', AF, 'geen oncologie: refractuur na vertebroplastiek bij osteoporose', None),
    # geen oncologie op titel
    ('10.1186/s12891-020-03279-1', AF, 'geen oncologie: osteoporotische fracturen', None),
    ('10.2106/jbjs.22.00469', AF, 'geen oncologie: osteoporotische fracturen', None),
    ('10.2147/ijgm.s625537', AF, 'geen oncologie: osteoporose', None),
    ('10.4065/83.1.54', AF, 'geen oncologie: osteoporose', None),
    ('10.1007/s00330-007-0684-0', AF, 'geen oncologie: osteonecrose', None),
    ('10.3389/fmed.2025.1664157', AF, 'geen oncologie: osteoporose', None),
    ('10.1097/01.brs.0000141176.63158.8e', AF, 'geen oncologie: osteoporose', None),
    ('10.1186/s13018-019-1499-9', AF, 'geen oncologie: osteoporose', None),
    ('10.1097/md.0000000000009287', AF, 'geen oncologie: ziekte van Kümmell', None),
    ('10.1016/j.wneu.2025.124630', AF, 'geen oncologie: osteoporose', None),
    ('pmid:26431134', AF, 'geen oncologie: osteoporose', None),
    ('10.1007/s00270-020-02480-y', AF, 'geen oncologie: osteoporose', None),
    ('10.1007/s00774-009-0052-z', AF, 'geen oncologie: bisfosfonaten en osteonecrose', None),
    ('10.1177/2192568220982282', AF, 'geen oncologie: osteoporotische fracturen bij ouderen', None),
    ('10.1016/j.jbo.2023.100515', AF, 'geen oncologie: hemangiomen', None),
    ('10.1097/ajp.0b013e31805593be', AF, 'geen oncologie: osteoporotische of traumatische fracturen', None),
    ('10.1007/s00330-013-2787-0', AF, 'geen oncologie: insufficiëntiefracturen', None),
    # buiten IR
    ('pmid:33047579', AF, 'buiten IR: complicaties van open wervelchirurgie', None),
    ('10.3390/healthcare11222962', AF, 'buiten IR: wondrevisie na chirurgie', None),
    ('10.1186/s13014-017-0887-8', AF, 'buiten IR: chirurgische complicaties na SBRT', None),
    ('10.1038/s41598-021-87121-1', AF, 'buiten IR: chirurgische strategie', None),
    ('10.1016/j.spinee.2016.03.043', AF, 'buiten IR: bloedtransfusie bij chirurgie', None),
    ('10.3171/2016.10.focus16368', AF, 'buiten IR: radiochirurgie', None),
    ('10.1001/jamaoncol.2021.7008', AF, 'buiten IR: fractuurrisico na SBRT', None),
    ('10.1016/j.ijrobp.2015.05.035', AF, 'buiten IR: radiochirurgie', None),
    ('10.1016/j.adro.2018.04.002', AF, 'buiten IR: SBRT', None),
    ('10.36740/wlek202307117', AF, 'buiten IR: chirurgisch beslismodel', None),
    ('10.3171/2020.7.spine20829', AF, 'buiten IR: epidemiologie van skeletcomplicaties', None),
    ('10.1016/j.clon.2009.09.023', AF, 'buiten IR: epidemiologie', None),
    ('10.1016/j.otsr.2020.03.032', AF, 'buiten IR: heupprothese bij acetabulummetastasen', None),
    ('10.1007/s00586-012-2615-2', AF, 'buiten IR: chirurgie bij cauda-equinacompressie', None),
    ('10.21037/jss-24-135', AF, 'buiten IR: chirurgische decompressie', None),
    ('10.1016/j.wneu.2019.06.182', AF, 'buiten IR: kyfoplastiek met open instrumentatie tegen lange instrumentatie', None),
    ('10.1111/os.14063', AF, 'buiten IR: open decompressie en schroeffixatie met MWA', None),
    ('10.3791/67185', AF, 'buiten IR: separatiechirurgie', None),
    ('10.1186/s12957-025-04148-8', AF, 'buiten IR: separatiechirurgie', None),
    ('10.12200/j.issn.1003-0034.2020.05.016', AF, 'buiten IR: open decompressie', None),
    ('10.12659/msm.925169', AF, 'buiten IR: open decompressie', None),
    ('10.1111/os.13316', AF, 'buiten IR: open chirurgie met schroeven', None),
    # geen uitkomsten van de behandeling
    ('10.1007/s11547-021-01353-9', AF, 'geen uitkomsten: biopsie vóór vertebroplastiek', None),
    ('10.4103/0028-3886.125249', AF, 'geen uitkomsten: biopsie', None),
    ('10.1016/j.wneu.2018.10.116', AF, 'geen uitkomsten: pathologie als toevalsbevinding', None),
    ('10.1097/brs.0000000000004963', AF, 'geen uitkomsten: onverwachte maligniteit bij biopsie', None),
    ('10.1186/s12891-022-05117-y', AF, 'geen uitkomsten: biopsie-instrument', None),
    ('10.1148/radiol.2020190553', AF, 'geen uitkomsten: MRI-diagnostiek', None),
    ('10.1002/jmri.24863', AF, 'geen uitkomsten: MRI-diagnostiek', None),
    ('10.1097/corr.0000000000003122', AF, 'geen uitkomsten: CT-dichtheidsmeting', None),
    ('10.1016/j.surneu.2003.10.029', AF, 'geen uitkomsten: technische notitie', None),
    ('10.1097/rct.0000000000001588', AF, 'geen uitkomsten: CT-volumetrie van cement', None),
    ('10.1097/brs.0b013e3181bc39c6', AF, 'geen uitkomsten: navigatietechniek', None),
    ('10.1097/brs.0000000000000100', AF, 'geen uitkomsten: stralingsreductie met robot', None),
    ('10.1016/s8756-3282(99)00140-4', AF, 'geen uitkomsten: pathologie', None),
    ('10.1007/s00402-010-1083-6', AF, 'zwak bewijs: overzicht van indicaties', None),
    ('10.1111/j.1442-2050.2007.00645.x', AF, 'geen uitkomsten: epidemiologie van fracturen bij slokdarmkanker', None),
]
for s, b, r, k in ARCHIEF:
    zet(s, b, r, 'archief', kaart=k)

NIEUW = [
    ('10.1186/s12885-026-16053-8', AF, 'buiten IR: protocol over radiotherapievolume, geen cementaugmentatie', None),
    ('10.1186/s12891-026-09630-2', AF, 'buiten IR: MWA tijdens open separatiechirurgie', None),
    ('10.1016/j.jvir.2026.108060', WO, 'abstract ontbreekt (congresabstract kyfoplastiek met RFA)', K),
    ('10.1177/21925682261497980', AF, 'geen oncologie: maligne fracturen uitgesloten', None),
    ('10.1007/s00586-026-10116-x', AF, 'buiten IR: separatiechirurgie met vertebroplastiek en 125I, eenarmig', None),
    ('10.1016/j.neuchi.2026.101907', AF, 'zwak bewijs: narratieve review vanuit de neurochirurgie', K),
    ('10.1016/j.inpm.2026.100830', AF, 'case report: serie van drie patiënten', None),
    ('10.1007/s00402-026-06359-4', AF, 'zwak bewijs: in-vitro kadaverstudie', None),
    ('10.3390/reports9040372', AF, 'case report: serie van drie patiënten', None),
    ('pmid:43063385', AF, 'case report', None),
    ('10.1007/s00586-026-10406-4', AF, 'zwak bewijs: eindige-elementenmodel', None),
    ('10.1007/s40615-026-03179-5', AF, 'geen oncologie: osteoporotische fracturen, kanker uitgesloten', None),
    ('10.4103/jcvjs.jcvjs_132_26', AF, 'geen oncologie: osteoporotische fracturen', None),
    ('10.31616/asj.2026.0108', AF, 'geen oncologie: narratieve review osteoporotische fracturen', None),
    ('10.1111/papr.70182', AF, 'zwak bewijs: gemengde, overwegend niet-oncologische populatie (878); RFA met cement alleen bij tumoren, dus het lagere risico op aangrenzende fracturen is verstoord door de indicatie', K),
    ('10.1155/cro/7259158', AF, 'case report', None),
    ('10.14444/8873', AF, 'zwak bewijs: kleine serie (21), overwegend osteoporotisch, met open fixatie', None),
    ('10.1186/s13018-026-07180-w', AF, 'geen oncologie: antibioticaprofylaxe bij vertebroplastiek in een gemengde populatie', None),
    ('10.1007/s12551-025-01369-9', AF, 'geen uitkomsten: materiaalreview botcement', None),
    ('10.3390/jcm15218400', AF, 'zwak bewijs: pilot met 11 patiënten, surrogaateindpunt (circulerende tumorcellen)', K),
    ('10.21037/acr-2025-292', AF, 'case report', None),
    ('10.13107/jocr.2026.v16.i09.8064', AF, 'case report', None),
    ('10.1177/10849785261461404', AF, 'zwak bewijs: retrospectief, ongecorrigeerd, techniekvariant (gebogen naald) bij een niet-representatieve groep die allen radionuclidetherapie kreeg', K),
    ('10.13107/jocr.2026.v16.i05.7248', AF, 'case report', None),
    ('pmid:42066269', AF, 'case report', None),
    ('10.1016/j.wneu.2026.124801', AF, 'brief aan de redactie, geen eigen data', None),
]
for s, b, r, k in NIEUW:
    zet(s, b, r, 'nieuw', kaart=k)

KANDIDATEN = [
    ('10.1148/radiol.2381040841', AF, 'zwak bewijs: niet-vergelijkende serie (117), complicaties gedekt door de systematische reviews op de pagina (Chew 2011, Correia 2026)', K),
    ('10.3171/spi.2003.98.1.0021', AF, 'historisch (2003) en klein (56), gedekt door de reviews op de pagina', K),
    ('10.1200/jco.2002.09.097', WO, 'abstract ontbreekt', K),
    ('10.1148/radiology.200.2.8685351', AF, 'historisch (1996) en klein (37)', K),
    ('10.1148/radiology.199.1.8633152', AF, 'historisch (1996) en klein (37); vroege mijlpaal, inhoudelijk gedekt door latere reviews', K),
    ('10.1080/02841850600570425', WO, 'abstract ontbreekt', K),
]
for s, b, r, k in KANDIDATEN:
    zet(s, b, r, 'kandidaten', kaart=k)
schrijf('pipeline/gezien.json', G)

# ---------- 6. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('0defa3f293', "De getallen van results[0] komen niet uit Kobayashi et al. maar uit de eerder in dezelfde regel genoemde bronnen en staan letterlijk in hun abstract: 3426, 7.48, 3.00, 7.05, 2.96, 74.68, 17.73, 66.02 en 34.73 bij Sorensen et al. (Spine J 2019, pubmed 30822527, data/bronnen/abstracts.json), 115 bij Markmiller et al. (Eur Spine J 2015, 10.1007/s00586-014-3751-7)."),
    ('5750a9ce12', "3,41% komt uit Correia et al. (J Bone Oncol 2026, 10.1016/j.jbo.2026.100802), in dezelfde regel genoemd: 'the weighted rate of symptomatic complications was 3.41%'; niet uit Chew et al."),
    ('1e69f46daf', "306 patiënten en 741 niveaus stonden niet in het abstract van Bouza et al. en zijn uit de samenvatting gehaald (vindplaats in de volledige tekst niet nagegaan); n=306 blijft voorlopig in het bewijskrachtveld."),
    ('ad21b337d4', "'bijna 70%' (afgeleid en naar boven afgerond) is uit de samenvatting gehaald; 67 staat als woord in het abstract van Hu et al. (10.1055/s-0042-1758121): 'Sixty-seven participants were enrolled'."),
    ('40dcae0e5a', "Beide getallen staan als woorden in het abstract van Chew et al. (10.1016/j.crad.2010.09.011): 'Thirty relevant studies were identified' en 'Nine hundred and eighty-seven patients'."),
    ('bcdd86ceec', "SPINAL (BMC Cancer 2026) is een protocol over het bestralingsvolume bij palliatieve radiotherapie, zonder cementaugmentatie; in gezien.json afgewezen (buiten IR)."),
    ('24f5814f8f', "belasting.json vertebroplastiek: verdoving 'lokaal' (Chew et al., 'Most studies report performing the procedure under local anaesthetic') en herstel 'binnen enkele dagen' (Kobayashi et al., 'Median time to response was 1 day'). Opname blijft leeg: de bronnen op de pagina lopen uiteen (gemiddeld 1,6 dagen bij zes of meer niveaus, Moulin et al.; 7,2 dagen in Duitsland, Markmiller et al.); herhaalbaarheid heeft geen bron op de pagina."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 7. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['verdoving'].get('waarde'):
    bk['verdoving'] = {"waarde": "lokaal",
                       "toelichting": "\"Most studies report performing the procedure under local anaesthetic and continuous fluoroscopic screening\" (Chew et al., Clin Radiol 2011, 30 studies)",
                       "bron": "https://doi.org/10.1016/j.crad.2010.09.011"}
if not bk['herstel'].get('waarde'):
    bk['herstel'] = {"waarde": "binnen enkele dagen",
                     "toelichting": "\"Median time to response was 1 day (mean 2.4)\"; \"immediate onset of action\" (Kobayashi et al., Ann Oncol 2009, 33 patiënten)",
                     "bron": "https://doi.org/10.1093/annonc/mdp242"}
schrijf('pipeline/belasting.json', B)

# ---------- 8. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, bewijs in [
    (WIN, "Patients who underwent single or 2 level kyphoplasty for pathological VCFs between 2015 and 2020"),
    (STR, "included patients with cancer who underwent percutaneous VA with or without spine RFA for pathologic spine compression fractures"),
    (BAE, "Three hundred forty-two patients who underwent VP for painful MCF from solid cancer were included."),
]:
    u = norm(u)
    if u not in P['pubs']:
        P['pubs'][u] = {"geen": True, "bewijs": [bewijs], "door": door}
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 9. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(WIN), [], "eenarmig cohort kyfoplastiek; schroeffixatie is de uitkomst (falen), geen vergelijkingsarm"),
    (norm(STR), [], "cementaugmentatie met of zonder RFA; RFA alleen als factor voor lekkage, geen vergelijking van uitkomsten tussen behandelingen"),
    (norm(BAE), [], "kyfoplastiek tegen vertebroplastiek binnen één cohort, ongecorrigeerd; twee augmentatietechnieken, geen vergelijking tussen behandelingen"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
