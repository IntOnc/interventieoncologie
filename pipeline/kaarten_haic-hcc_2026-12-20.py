#!/usr/bin/env python3
"""Kaartenronde 2026-12-20, werker 5: haic-hcc.

Herdraaibaar: elke stap zet een doelwaarde of voegt alleen toe als het nog ontbreekt.
Bronnen: letterlijke abstracts in data/bronnen/nieuw.json (Yoo et al., Radiology 2026;
Ouyang et al., Front Oncol 2026), registergegevens uit data/radar.json en
data/trials-detail.json, en volledige teksten/samenvattingen voor de taken (zie TAKEN).
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATUM = "2026-12-20"
KAART = "haic-hcc"


def laad(p):
    with open(os.path.join(ROOT, p), encoding="utf-8") as f:
        return json.load(f)


def bewaar(p, d):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


def norm(u):
    return re.sub(r"^https?://(www\.|dx\.)?", "", u.strip().lower()).rstrip("/")


# ---------------------------------------------------------------- content.json
d = laad("content.json")
c = d["cards"][KAART]
nl, en = c["nl"], c["en"]

OUY = "https://doi.org/10.3389/fonc.2026.1896692"
YOO = "https://doi.org/10.1148/radiol.253280"

rij_ouy_nl = [
    "Efficacy and safety of hepatic arterial infusion chemotherapy combined with tyrosine kinase inhibitors and PD-1 inhibitors for unresectable hepatocellular carcinoma: a meta-analysis",
    "Frontiers in Oncology · 2026", OUY,
    "<b>Opzet:</b> meta-analyse van 12 gerandomiseerde of vergelijkende cohortstudies met 2386 patiënten met niet-resectabel HCC: HAIC plus een TKI en een PD-1-remmer tegenover een TKI plus een PD-1-remmer. <b>Resultaten:</b> overleving HR 0,51 (95% BI 0,47 tot 0,56) en progressievrije overleving HR 0,59 (95% BI 0,51 tot 0,68) in het voordeel van de drievoudige combinatie; respons RR 1,97; graad 3 of hoger bijwerkingen vaker met HAIC erbij (RR 1,29; p=0,004). <b>Kanttekening:</b> het abstract noemt niet hoeveel studies gerandomiseerd waren en hoe groot de heterogeniteit was; een gepoolde schatting uit vooral niet-gerandomiseerde studies kan door selectie vertekend zijn.",
    202610, "Ouyang et al.", {"d": "meta", "n": 2386, "cmp": 1, "t": "C"}]
rij_ouy_en = [
    rij_ouy_nl[0], "Frontiers in Oncology · 2026", OUY,
    "<b>Design:</b> meta-analysis of 12 randomised or comparative cohort studies with 2386 patients with unresectable HCC: HAIC plus a TKI and a PD-1 inhibitor versus a TKI plus a PD-1 inhibitor. <b>Results:</b> overall survival HR 0.51 (95% CI 0.47 to 0.56) and progression-free survival HR 0.59 (95% CI 0.51 to 0.68) in favour of the triple combination; response RR 1.97; grade 3 or higher adverse events more frequent with HAIC added (RR 1.29; p=0.004). <b>Caveat:</b> the abstract does not state how many studies were randomised or how large the heterogeneity was; a pooled estimate from mainly non-randomised studies may be biased by selection.",
    202610, "Ouyang et al.", {"d": "meta", "n": 2386, "cmp": 1, "t": "C"}]
rij_yoo_nl = [
    "Comparison of Second-line Hepatic Arterial Infusion Chemotherapy and Tyrosine Kinase Inhibitors in Advanced Hepatocellular Carcinoma",
    "Radiology · 2026", YOO,
    "<b>Opzet:</b> multicentrische retrospectieve studie, 90 patiënten met gevorderd HCC na falen van atezolizumab-bevacizumab: tweedelijns HAIC met cisplatine en fluorouracil (51) tegenover een TKI (39), met weging voor verschillen tussen de groepen (IPTW). <b>Resultaten:</b> na weging progressievrije overleving 7,1 tegen 3,4 maanden (p&lt;0,001) en overleving 10,5 tegen 6,3 maanden, niet significant (p=0,32); respons 35% tegen 5% (p=0,002). <b>Kanttekening:</b> klein en niet gerandomiseerd; de HAIC-groep had vaker een tumorlast buiten de up-to-seven-criteria (88% tegen 64%), en het regime was cisplatine-fluorouracil, niet FOLFOX.",
    202608, "Yoo et al.", {"d": "retro", "n": 90, "mc": 1, "cmp": 1, "t": "A"}]
rij_yoo_en = [
    rij_yoo_nl[0], "Radiology · 2026", YOO,
    "<b>Design:</b> multicentre retrospective study, 90 patients with advanced HCC after failure of atezolizumab-bevacizumab: second-line HAIC with cisplatin and fluorouracil (51) versus a TKI (39), weighted for differences between groups (IPTW). <b>Results:</b> after weighting progression-free survival 7.1 versus 3.4 months (p&lt;0.001) and overall survival 10.5 versus 6.3 months, not significant (p=0.32); response 35% versus 5% (p=0.002). <b>Caveat:</b> small and non-randomised; the HAIC group more often had a tumour burden beyond the up-to-seven criteria (88% versus 64%), and the regimen was cisplatin-fluorouracil, not FOLFOX.",
    202608, "Yoo et al.", {"d": "retro", "n": 90, "mc": 1, "cmp": 1, "t": "A"}]


def heeft(lijst, url):
    return any(norm(r[2]) == norm(url) for r in lijst)


for rn, re_ in ((rij_ouy_nl, rij_ouy_en), (rij_yoo_nl, rij_yoo_en)):
    if not (heeft(nl["latest"], rn[2]) or heeft(nl["core"], rn[2])):
        nl["latest"].append(rn)
        en["latest"].append(re_)
# nieuwste eerst, in beide talen dezelfde volgorde
for taal in (nl, en):
    taal["latest"].sort(key=lambda r: -int(r[4]))

# Lopende studies (registergegevens uit data/radar.json en data/trials-detail.json, ClinicalTrials.gov)
ONG = [
    ("NCT06904170",
     ["ALICE: Durvalumab and Tremelimumab With or Without Hepatic Arterial Infusion of Chemotherapy in Hepatocellular Carcinoma",
      "ClinicalTrials.gov · NCT06904170 · interventiestudie",
      "https://clinicaltrials.gov/study/NCT06904170",
      "<b>Opzet:</b> gerandomiseerde fase 2/3-studie van UNICANCER in Frankrijk (196 patiënten, 11 centra) bij HCC met een hoge tumorlast: durvalumab plus tremelimumab met of zonder HAIC met gemcitabine en oxaliplatine (GEMOX); primair eindpunt respons in fase 2 en overleving in fase 3. <b>Doel:</b> de eerste westerse gerandomiseerde test van HAIC naast de huidige immuuntherapie. <b>Status:</b> werft (start november 2025), verwachte primaire einddatum september 2029, laatste registratie-update 3 februari 2026.",
      202602],
     ["ALICE: Durvalumab and Tremelimumab With or Without Hepatic Arterial Infusion of Chemotherapy in Hepatocellular Carcinoma",
      "ClinicalTrials.gov · NCT06904170 · interventional study",
      "https://clinicaltrials.gov/study/NCT06904170",
      "<b>Design:</b> randomised phase 2/3 trial by UNICANCER in France (196 patients, 11 centres) in HCC with a high tumour burden: durvalumab plus tremelimumab with or without HAIC with gemcitabine and oxaliplatin (GEMOX); primary endpoint response in phase 2 and overall survival in phase 3. <b>Aim:</b> the first Western randomised test of HAIC alongside current immunotherapy. <b>Status:</b> recruiting (started November 2025), expected primary completion September 2029, last registry update 3 February 2026.",
      202602]),
    ("NCT05198609",
     ["Camrelizumab, Apatinib Plus HAIC Versus Camrelizumab and Apatinib for HCC With Portal Vein Invasion: a Randomized Trial",
      "ClinicalTrials.gov · NCT05198609 · interventiestudie",
      "https://clinicaltrials.gov/study/NCT05198609",
      "<b>Opzet:</b> gerandomiseerde fase 3-studie van Sun Yat-sen University in China (214 patiënten) bij HCC met vena porta-invasie: camrelizumab en apatinib met of zonder FOLFOX-HAIC; primair eindpunt overleving. <b>Doel:</b> nagaan of HAIC bovenop immuuntherapie met een TKI de overleving verlengt. <b>Status:</b> werving gesloten, primaire einddatum volgens het register juli 2026, nog geen resultaten gepost; laatste registratie-update 21 januari 2026.",
      202601],
     ["Camrelizumab, Apatinib Plus HAIC Versus Camrelizumab and Apatinib for HCC With Portal Vein Invasion: a Randomized Trial",
      "ClinicalTrials.gov · NCT05198609 · interventional study",
      "https://clinicaltrials.gov/study/NCT05198609",
      "<b>Design:</b> randomised phase 3 trial by Sun Yat-sen University in China (214 patients) in HCC with portal vein invasion: camrelizumab and apatinib with or without FOLFOX-HAIC; primary endpoint overall survival. <b>Aim:</b> to test whether HAIC on top of immunotherapy with a TKI prolongs survival. <b>Status:</b> active, not recruiting, primary completion per the registry July 2026, no results posted yet; last registry update 21 January 2026.",
      202601]),
    ("NCT07996313",
     ["IMPACH: Immunotherapy Plus Anti-VEGF Therapy With or Without Hepatic Arterial Infusion Chemotherapy in Patients With Unresectable Hepatocellular Carcinoma Achieving Stable Disease After First-Line Therapy",
      "ClinicalTrials.gov · NCT07996313 · interventiestudie",
      "https://clinicaltrials.gov/study/NCT07996313",
      "<b>Opzet:</b> gerandomiseerde fase 3-studie van Shanghai Zhongshan Hospital in China (228 patiënten, 5 centra) bij niet-resectabel HCC met stabiele ziekte na eerstelijns immuuntherapie met anti-VEGF: voortzetten van die therapie met of zonder FOLFOX-HAIC; primair eindpunt overleving. <b>Doel:</b> nagaan of HAIC toegevoegd aan de huidige eerstelijnsbehandeling de overleving verlengt. <b>Status:</b> nog niet begonnen met werven, verwachte primaire einddatum juni 2031, laatste registratie-update 15 december 2026.",
      202612],
     ["IMPACH: Immunotherapy Plus Anti-VEGF Therapy With or Without Hepatic Arterial Infusion Chemotherapy in Patients With Unresectable Hepatocellular Carcinoma Achieving Stable Disease After First-Line Therapy",
      "ClinicalTrials.gov · NCT07996313 · interventional study",
      "https://clinicaltrials.gov/study/NCT07996313",
      "<b>Design:</b> randomised phase 3 trial by Shanghai Zhongshan Hospital in China (228 patients, 5 centres) in unresectable HCC with stable disease after first-line immunotherapy with anti-VEGF: continuing that therapy with or without FOLFOX-HAIC; primary endpoint overall survival. <b>Aim:</b> to test whether adding HAIC to current first-line treatment prolongs survival. <b>Status:</b> not yet recruiting, expected primary completion June 2031, last registry update 15 December 2026.",
      202612]),
    ("NCT07594340",
     ["BEST: HAIC vs. TACE Combined With Sintilimab and Bevacizumab for Intermediate HCC (Beyond Up-To-Seven)",
      "ClinicalTrials.gov · NCT07594340 · interventiestudie",
      "https://clinicaltrials.gov/study/NCT07594340",
      "<b>Opzet:</b> gerandomiseerde fase 3-studie in China (300 patiënten) bij intermediair HCC buiten de up-to-seven-criteria: FOLFOX-HAIC tegenover TACE, beide met sintilimab en bevacizumab; primair eindpunt progressievrije overleving. <b>Doel:</b> HAIC en TACE vergelijken naast immuuntherapie. <b>Status:</b> werft (start december 2026), verwachte primaire einddatum mei 2030, laatste registratie-update 16 december 2026.",
      202612],
     ["BEST: HAIC vs. TACE Combined With Sintilimab and Bevacizumab for Intermediate HCC (Beyond Up-To-Seven)",
      "ClinicalTrials.gov · NCT07594340 · interventional study",
      "https://clinicaltrials.gov/study/NCT07594340",
      "<b>Design:</b> randomised phase 3 trial in China (300 patients) in intermediate HCC beyond the up-to-seven criteria: FOLFOX-HAIC versus TACE, both with sintilimab and bevacizumab; primary endpoint progression-free survival. <b>Aim:</b> to compare HAIC and TACE alongside immunotherapy. <b>Status:</b> recruiting (started December 2026), expected primary completion May 2030, last registry update 16 December 2026.",
      202612]),
]
for nct, rn, re_ in ONG:
    if not any(nct in r[2] for r in nl["ongoing"]):
        nl["ongoing"].append(rn)
        en["ongoing"].append(re_)

# vgl_res: een regel per nieuwe studie
nl["vgl_res"][norm(OUY)] = "12 studies, 2386 patiënten, HAIC toegevoegd aan een TKI plus PD-1-remmer: <span class=\"irplus\">HR voor overleving 0,51</span> (95%-BI 0,47 tot 0,56); graad 3 of hoger bijwerkingen vaker (RR 1,29; p=0,004)."
en["vgl_res"][norm(OUY)] = "12 studies, 2386 patients, HAIC added to a TKI plus PD-1 inhibitor: <span class=\"irplus\">HR for survival 0.51</span> (95% CI 0.47 to 0.56); grade 3 or higher adverse events more frequent (RR 1.29; p=0.004)."
nl["vgl_res"][norm(YOO)] = "Na falen van atezolizumab-bevacizumab, gewogen: <span class=\"irplus\">progressievrije overleving 7,1 tegen 3,4 maanden</span> (p<0,001); overleving 10,5 tegen 6,3 maanden, niet significant (p=0,32)."
en["vgl_res"][norm(YOO)] = "After failure of atezolizumab-bevacizumab, weighted: <span class=\"irplus\">progression-free survival 7.1 versus 3.4 months</span> (p<0.001); overall survival 10.5 versus 6.3 months, not significant (p=0.32)."
for taal in (nl, en):
    taal.setdefault("vgl_pop", {})
nl["vgl_pop"][norm(OUY)] = "gev"
nl["vgl_pop"][norm(YOO)] = "gev"
if "vgl_pop" in en:
    en["vgl_pop"][norm(OUY)] = "gev"
    en["vgl_pop"][norm(YOO)] = "gev"

# Tekstwijziging 1: kernboodschap, laatste zin (beide talen)
nl["bl"] = nl["bl"].replace(
    "Met de huidige immuuntherapiecombinaties is HAIC niet vergeleken.",
    "Met de huidige immuuntherapiecombinaties is HAIC niet in een gerandomiseerde trial vergeleken.")
en["bl"] = en["bl"].replace(
    "HAIC has not been compared with current immunotherapy combinations.",
    "HAIC has not been compared with current immunotherapy combinations in a randomised trial.")

# Tekstwijziging 2 en 3: samenvatting per vergelijking (groep gevorderd HCC en de platte vgl_sam)
def groep(taal, gid):
    return [g for g in taal["res_groepen"] if g["id"] == gid][0]

gn, ge = groep(nl, "gev"), groep(en, "gev")
gn["vgl_sam"]["hai|systemisch"]["k"] = "Langere overleving dan sorafenib in FOHAIC-1, ook bij hoog risico; na immuuntherapie alleen een kleine, niet-gerandomiseerde vergelijking."
ge["vgl_sam"]["hai|systemisch"]["k"] = "Longer survival than sorafenib in FOHAIC-1, also at high risk; after immunotherapy only a small, non-randomised comparison."
gn["vgl_sam"]["hai|systemisch"]["o"] = "Mediaan 13,9 tegen 8,2 maanden (HR 0,408; p<0,001), in de hoogrisicogroep 10,8 tegen 5,7 maanden (Lyu et al., J Clin Oncol 2022). Meta-analyse van 26 studies (6456 patiënten): betere overleving met HAIC, behalve na falen van TACE (HR 1,32 in het voordeel van sorafenib; Si et al., Int J Surg 2025). Tweedelijns na atezolizumab-bevacizumab tegenover een TKI: 10,5 tegen 6,3 maanden, niet significant (p=0,32), wel langere progressievrije overleving (7,1 tegen 3,4 maanden; Yoo et al., Radiology 2026)."
ge["vgl_sam"]["hai|systemisch"]["o"] = "Median 13.9 versus 8.2 months (HR 0.408; p<0.001), in the high-risk group 10.8 versus 5.7 months (Lyu et al., J Clin Oncol 2022). Meta-analysis of 26 studies (6456 patients): better survival with HAIC, except after TACE failure (HR 1.32 in favour of sorafenib; Si et al., Int J Surg 2025). Second line after atezolizumab-bevacizumab versus a TKI: 10.5 versus 6.3 months, not significant (p=0.32), but longer progression-free survival (7.1 versus 3.4 months; Yoo et al., Radiology 2026)."
gn["vgl_sam"]["hai|systemisch"]["n"] = "Eén fase 3-RCT uit China met sorafenib als controle; na immuuntherapie één retrospectieve, gewogen studie (90 patiënten)."
ge["vgl_sam"]["hai|systemisch"]["n"] = "One phase 3 RCT from China with sorafenib as control; after immunotherapy one retrospective, weighted study (90 patients)."

gn["vgl_sam"]["hai+systemisch|systemisch"]["k"] = "Twee trials naar HAIC bovenop sorafenib spreken elkaar tegen: winst met FOLFOX bij vena porta-invasie, geen winst in de Japanse SILIUS-trial. Bovenop een TKI met PD-1-remmer alleen gepoolde, vooral niet-gerandomiseerde gegevens."
ge["vgl_sam"]["hai+systemisch|systemisch"]["k"] = "Two trials of HAIC on top of sorafenib disagree: benefit with FOLFOX in portal vein invasion, no benefit in the Japanese SILIUS trial. On top of a TKI with a PD-1 inhibitor only pooled, mainly non-randomised data."
gn["vgl_sam"]["hai+systemisch|systemisch"]["o"] = "Vena porta-invasie: mediaan 13,37 tegen 7,13 maanden (HR 0,35; p<0,001; He et al., JAMA Oncology 2019). SILIUS, cisplatine en fluorouracil via een geïmplanteerd poortsysteem: 11,8 tegen 11,5 maanden (HR 1,009; p=0,955; Kudo et al., Lancet Gastroenterol Hepatol 2018). Bovenop een TKI met PD-1-remmer: HR 0,51 (95%-BI 0,47 tot 0,56) in een meta-analyse van 12 studies (Ouyang et al., Front Oncol 2026)."
ge["vgl_sam"]["hai+systemisch|systemisch"]["o"] = "Portal vein invasion: median 13.37 versus 7.13 months (HR 0.35; p<0.001; He et al., JAMA Oncology 2019). SILIUS, cisplatin and fluorouracil via an implanted port system: 11.8 versus 11.5 months (HR 1.009; p=0.955; Kudo et al., Lancet Gastroenterol Hepatol 2018). On top of a TKI with a PD-1 inhibitor: HR 0.51 (95% CI 0.47 to 0.56) in a meta-analysis of 12 studies (Ouyang et al., Front Oncol 2026)."
gn["vgl_sam"]["hai+systemisch|systemisch"]["b"] = "Meer bloedbeeldtoxiciteit met HAIC erbij: graad 3 tot 4 neutropenie 9,68% tegen 2,48% (He et al., JAMA Oncology 2019); trombocytopenie 34% tegen 12% en neutropenie 17% tegen 1% (Kudo et al., Lancet Gastroenterol Hepatol 2018); graad 3 of hoger bijwerkingen vaker bovenop een TKI met PD-1-remmer (RR 1,29; Ouyang et al., Front Oncol 2026)."
ge["vgl_sam"]["hai+systemisch|systemisch"]["b"] = "More haematological toxicity with added HAIC: grade 3 to 4 neutropenia 9.68% versus 2.48% (He et al., JAMA Oncology 2019); thrombocytopenia 34% versus 12% and neutropenia 17% versus 1% (Kudo et al., Lancet Gastroenterol Hepatol 2018); grade 3 or higher adverse events more frequent on top of a TKI with a PD-1 inhibitor (RR 1.29; Ouyang et al., Front Oncol 2026)."
gn["vgl_sam"]["hai+systemisch|systemisch"]["n"] = "Twee RCT's met een verschillend regime en een verschillende patiëntgroep; de meta-analyse met immuuntherapie poolt ook cohortstudies."
ge["vgl_sam"]["hai+systemisch|systemisch"]["n"] = "Two RCTs with a different regimen and a different patient population; the meta-analysis with immunotherapy also pools cohort studies."

nl["vgl_sam"]["hai|systemisch"] = "Langere overleving dan sorafenib in FOHAIC-1 (13,9 tegen 8,2 maanden; HR 0,408); na falen van TACE deed sorafenib het in een meta-analyse beter (HR 1,32; Si et al.). Na atezolizumab-bevacizumab geen significant overlevingsverschil met een TKI (p=0,32; Yoo et al.)."
en["vgl_sam"]["hai|systemisch"] = "Longer survival than sorafenib in FOHAIC-1 (13.9 versus 8.2 months; HR 0.408); after TACE failure, sorafenib did better in a meta-analysis (HR 1.32; Si et al.). After atezolizumab-bevacizumab no significant survival difference versus a TKI (p=0.32; Yoo et al.)."
nl["vgl_sam"]["hai+systemisch|systemisch"] = "HAIC bovenop sorafenib verlengde de overleving bij vena porta-invasie (13,37 tegen 7,13 maanden; He et al.), maar niet in de Japanse SILIUS-trial (HR 1,009). Bovenop een TKI met PD-1-remmer HR 0,51 in een meta-analyse van vooral cohortstudies, met meer ernstige bijwerkingen (Ouyang et al.)."
en["vgl_sam"]["hai+systemisch|systemisch"] = "HAIC on top of sorafenib prolonged survival in portal vein invasion (13.37 versus 7.13 months; He et al.), but not in the Japanese SILIUS trial (HR 1.009). On top of a TKI with a PD-1 inhibitor HR 0.51 in a meta-analysis of mainly cohort studies, with more serious adverse events (Ouyang et al.)."

# Tekstwijziging 4: kanttekening in Voordelen van IR (ongunstig punt erbij)
nl["sterk"]["punten"][2] = "<b class=\"kant\">Kanttekening</b>: elke kuur vraagt een katheterisatie en een infusie van 24 uur, iedere drie weken (Li et al., J Clin Oncol 2022). Bovenop systemische therapie meer toxiciteit: trombocytopenie graad 3 tot 4 34% tegen 12% (SILIUS), ernstige bijwerkingen RR 1,29 (Ouyang et al.)."
en["sterk"]["punten"][2] = "<b class=\"kant\">Caveat</b>: each cycle requires catheterisation and a 24-hour infusion, every three weeks (Li et al., J Clin Oncol 2022). On top of systemic therapy more toxicity: grade 3 to 4 thrombocytopenia 34% versus 12% (SILIUS), serious adverse events RR 1.29 (Ouyang et al.)."
for taal, t in ((nl, "Ouyang et al., Front Oncol 2026 (HAIC bovenop TKI plus PD-1-remmer)"), (en, "Ouyang et al., Front Oncol 2026 (HAIC on top of TKI plus PD-1 inhibitor)")):
    if not any(b["u"] == OUY for b in taal["sterk"]["bronnen"]):
        taal["sterk"]["bronnen"].append({"t": t, "u": OUY})

d["bijgewerkt"] = DATUM
bewaar("content.json", d)

# ------------------------------------------------- vergelijkingen-correcties.json
vc = laad("pipeline/vergelijkingen-correcties.json")
vc["pubs"][norm(OUY)] = {"vs": ["hai+systemisch", "systemisch"], "reden": "meta-analyse: HAIC toegevoegd aan TKI plus PD-1-remmer tegenover TKI plus PD-1-remmer", "door": "kaartenronde haic-hcc " + DATUM}
vc["pubs"][norm(YOO)] = {"vs": ["hai", "systemisch"], "reden": "tweedelijns HAIC tegenover TKI na atezolizumab-bevacizumab, gewogen (IPTW)", "door": "kaartenronde haic-hcc " + DATUM}
bewaar("pipeline/vergelijkingen-correcties.json", vc)

# ---------------------------------------------------- populatie-correcties.json
pc = laad("pipeline/populatie-correcties.json")
door = "ronde " + DATUM
POP = {
    norm(OUY): {"geen": True},
    norm(YOO): {"geen": True},
    "doi.org/10.1001/jamaoncol.2019.0250": {"geen": True},
    "doi.org/10.1016/s2468-1253(18)30078-5": {"geen": True},
    "doi.org/10.1200/jco.22.01142": {"geen": True},
    "doi.org/10.1016/j.jncc.2026.04.002": {"geen": True},
    "doi.org/10.1080/17843286.2022.2076791": {"geen": True},
    "doi.org/10.1097/js9.0000000000001889": {"geen": True},
    "doi.org/10.1111/hepr.13633": {"geen": True},
}
for k, v in POP.items():
    if k not in pc["pubs"]:
        pc["pubs"][k] = dict(v, door=door)
bewaar("pipeline/populatie-correcties.json", pc)

# --------------------------------------------------------- taken-afgehandeld
TAKEN = [
    ("96f93be570", "FOHAIC-1 (Lyu et al., J Clin Oncol 2022): 132 in de sorafenibarm, PFS 7,8 tegen 4,3 maanden en graad 3-4 bijwerkingen 20,3% tegen 48,1% staan in de volledige tekst; nagelezen in ASCO Post (From the Journals, dec 2021) en MDedge (130/132, 20,3% tegen 48,1%)"),
    ("786dd04c4f", "SILIUS (Kudo et al., Lancet Gastroenterol Hepatol 2018): HR 1,009 en 11,8/11,5 maanden staan in het abstract (met middenpunt als decimaalteken); respons 36,3% tegen 17,5% staat in de volledige tekst (auteursversie op core.ac.uk, download 158354183) en als 36% tegen 18% in PMC6883462"),
    ("2976d681f4", "Adjuvante HAIC (Li et al., J Clin Oncol 2023): p=0,130 staat in het abstract (P = .130); 3-jaars DFS 41,1% tegen 22,6% staat in de volledige tekst (PMC10082249, Results) en in ASCO Post jan 2023"),
    ("9bf1f602d1", "bot-consolidatie results[0]: 99%, 82%, 24 uur, 96,5% en 143 komen uit het abstract van Dien et al., Eur Radiol 2024 (doi 10.1007/s00330-024-11193-6), dat in dezelfde regel wordt genoemd; de taak koppelde de regel ten onrechte aan Goker et al."),
    ("6303d778f6", "cca-arterieel results[0]: 39%, 22% en 22 maanden staan letterlijk in het abstract van MISPHEC (Edeline et al., JAMA Oncol 2020, PMID 31670746), dat in dezelfde regel wordt genoemd; niet in het CIRT-abstract"),
    ("dbeb16f8b9", "cca-biliair results[2]: 150 staat in het abstract als 'One hundred and fifty patients'; 42% = 49 (32,7%) met twee plus 14 (9,3%) met drie sessies uit hetzelfde abstract (Kong et al., Surg Endosc 2021)"),
    ("49185aa1ce", "conduit-enkelj results[0]: 91,8% (56/61), 89,8% (44/49) en 22 maanden staan letterlijk in het abstract van Alago et al., AJR 2008 (PMID 18941097), dat in dezelfde regel wordt genoemd; 94,7%, 26,6 maanden en 75% staan in het abstract van Tal et al. 2004"),
    ("1f833bb81b", "crc-ire results[1]: 74% (37 van 50) staat letterlijk in het abstract van COLDFIRE-2 (Meijerink et al., Radiology 2021), dat in dezelfde regel wordt genoemd; 94,8% staat in het abstract van van der Lei et al. 2026"),
]
ta = laad("pipeline/taken-afgehandeld.json")
bekend = {t["id"] for t in ta}
for tid, reden in TAKEN:
    if tid not in bekend:
        ta.append({"id": tid, "datum": DATUM, "reden": reden})
bewaar("pipeline/taken-afgehandeld.json", ta)

# ---------------------------------------------------------------- gezien.json
OPEN = {
    "10.1148/radiol.253280": ("opgenomen", "gewogen (IPTW) multicentrische vergelijking tweedelijns HAIC tegen TKI na atezolizumab-bevacizumab; latest, vgl hai|systemisch"),
    "10.3389/fonc.2026.1896692": ("opgenomen", "meta-analyse 12 studies HAIC+TKI+PD-1 tegen TKI+PD-1; latest met kanttekening (vooral cohorten, heterogeniteit niet in abstract)"),
    "10.1159/000551934": ("uitgesteld", "narratieve review (Liver Cancer 2026), kandidaat-overzichtsartikel; referenties niet na te lopen (OpenAlex onbereikbaar)"),
    "10.1055/a-2916-2183": ("uitgesteld", "narratieve review HAIP/PHAIC/PHP; referenties niet na te lopen (OpenAlex onbereikbaar)"),
    "10.3760/cma.j.cn112137-20260211-00457": ("uitgesteld", "Chinese richtlijn transarteriële interventies 2026 (CCI); alleen Engels abstract, aanbevelingen zelf niet gelezen"),
    "10.3760/cma.j.cn112137-20251211-03271": ("uitgesteld", "Chinese richtlijn HCC met PVTT 2026; alleen Engels abstract, aanbevelingen zelf niet gelezen"),
    "10.1200/jco.2026.44.16_suppl.4115": ("uitgesteld", "congresabstract, niet-vergelijkende gerandomiseerde fase 2 (72 patiënten); wacht op volledige publicatie"),
    "10.1200/jco.2026.44.16_suppl.e16253": ("uitgesteld", "congresabstract, PSM adjuvant TACE tegen HAIC; wacht op volledige publicatie"),
    "10.1016/j.annonc.2026.05.288": ("afgewezen", "congresabstract trial-in-progress ALICE; als lopende studie (NCT06904170) op de pagina gezet"),
    "10.21037/hbsn-2026-0706": ("afgewezen", "Chinese MDT-consensus die de CNLC-richtlijn 2024 volgt; die staat al op de pagina"),
    "10.2147/jhc.s615120": ("afgewezen", "zwak bewijs: eenarmig, 26 patiënten, neoadjuvant HAIC plus tislelizumab"),
    "10.3389/fonc.2026.1761615": ("afgewezen", "zwak bewijs: eenarmige interimanalyse, respons als eindpunt"),
    "10.2147/jhc.s606458": ("afgewezen", "zwak bewijs: retrospectief eenarmig cohort zonder vergelijking"),
}
# overige beoordeelde items: reden per categorie (index in de lijst van open items op 2026-12-20)
CAT = {
    "congres": ("afgewezen", "congresabstract (eenarmig of retrospectief), geen volledige publicatie"),
    "case": ("afgewezen", "case report"),
    "basis": ("afgewezen", "geen klinische uitkomst (basaal of dierexperimenteel)"),
    "prog": ("afgewezen", "prognostisch model of beeldvorming, geen behandeluitkomst"),
    "zwak": ("afgewezen", "zwak bewijs: retrospectieve of eenarmige combinatieserie zonder gecorrigeerde vergelijking"),
    "review": ("afgewezen", "narratieve review of commentaar"),
    "buiten": ("afgewezen", "buiten de pagina (geen HCC of geen HAIC)"),
}
IDX = {
    "congres": [6, 7, 33, 46, 47, 65, 66, 70, 72, 73, 77, 79, 80, 81, 82, 83, 86, 94, 102, 126, 127, 134, 135, 136, 140, 141, 150, 152, 154, 157, 159, 130],
    "case": [19, 20, 121, 151, 195, 196, 211, 220, 222, 223, 224, 225, 226, 227, 229, 230, 231, 232, 233, 235, 236, 237, 238, 239, 240, 241, 243, 244, 245, 87],
    "basis": [26, 37, 48, 49, 58, 148, 163, 167, 170, 176, 181, 184, 185, 187, 188, 190, 198, 199, 203],
    "prog": [18, 29, 41, 50, 51, 55, 61, 64, 84, 88, 89, 99, 101, 104, 106, 107, 108, 109, 115, 118, 122, 125, 129, 145, 164, 168, 169, 172, 186, 189, 192, 194, 197, 200, 202, 208, 213, 216, 217, 218, 242],
    "zwak": [12, 36, 43, 45, 53, 56, 63, 93, 103, 114, 123, 124, 162, 179, 183, 201, 204, 205, 206, 212, 219, 221],
    "review": [0, 3, 138, 143, 160, 209, 210, 214, 215],
    "buiten": [1, 60, 92],
}
gz = laad("pipeline/gezien.json")
gedaan = {(x.get("doi") or "").lower() for x in gz}
lijst = laad("data/bronnen/nieuw.json")["items"]
titels = {(x.get("doi") or "").lower(): x.get("titel") for x in lijst}
open_items = [x for x in lijst if KAART in (x.get("kaarten") or [])]
# de index verwijst naar de open lijst zoals die op 2026-12-20 werd gelezen (vastgelegd in w5_open.json); ter herhaalbaarheid op DOI
VAST = os.environ.get("W5_OPEN")
if VAST and os.path.exists(VAST):
    ref = json.load(open(VAST, encoding="utf-8"))
    for cat, idxs in IDX.items():
        for i in idxs:
            doi = ref[i]["doi"].lower()
            OPEN.setdefault(doi, CAT[cat])
            titels.setdefault(doi, ref[i]["titel"])
    json.dump({k: v for k, v in OPEN.items() if v}, open(os.path.join(ROOT, "pipeline", "kaarten_haic-hcc_2026-12-20_besluiten.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
else:
    p = os.path.join(ROOT, "pipeline", "kaarten_haic-hcc_2026-12-20_besluiten.json")
    if os.path.exists(p):
        for k, v in json.load(open(p, encoding="utf-8")).items():
            OPEN.setdefault(k, tuple(v))
for doi, bes in OPEN.items():
    if not bes or doi in gedaan:
        continue
    gz.append({"doi": doi, "titel": titels.get(doi) or "", "datum": DATUM, "kaart": KAART,
               "besluit": bes[0], "reden": bes[1], "bron": "nieuw"})
bewaar("pipeline/gezien.json", gz)
print("klaar")
