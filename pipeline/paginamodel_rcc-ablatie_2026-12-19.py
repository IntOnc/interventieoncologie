#!/usr/bin/env python3
"""Inhaalslag paginamodel: rcc-ablatie (2026-12-19). Herhaalbaar: zet velden op een vaste waarde."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'rcc-ablatie'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d, compact=False):
    with open(P(p), 'w', encoding='utf-8') as f:
        if compact:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

# ---------- nieuwe publicaties (kosten, verdoving en dagbehandeling; stap 3b) ----------
NIEUW = [
    (["Comparison of health economics in robot-assisted partial nephrectomy and CT-guided cryoablation for the management of T1 renal cell carcinoma: an analysis of a prospective Danish cohort",
      "CardioVascular and Interventional Radiology · 2025", "https://doi.org/10.1007/s00270-025-04224-2",
      "<b>Opzet:</b> prospectieve gegevens uit twee Deense universitaire ziekenhuizen (juni 2019 tot februari 2021) van patiënten met T1-niercelcarcinoom, behandeld met percutane cryoablatie of robotgeassisteerde partiële nefrectomie; propensity-matching en een Markov-model voor kosten en QALY's. <b>Resultaten:</b> geen significant verschil in lokaal recidief (HR 0,80; 95% BI 0,34 tot 1,85; p=0,72), metastasen (HR 2,09; p=0,19) of Clavien-Dindo III of hoger (5,5% versus 2,5%; p=0,325); gemiddelde opname 1,13 versus 1,90 dagen (p<0,001). Vrijwel gelijke QALY's, met een netto monetair voordeel van 9045 euro voor cryoablatie bij een drempel van 40.000 euro per QALY. <b>Kanttekening:</b> modelstudie op een klein cohort; het aantal patiënten staat niet in het abstract.",
      202510, "Junker et al.", None],
     ["Comparison of health economics in robot-assisted partial nephrectomy and CT-guided cryoablation for the management of T1 renal cell carcinoma: an analysis of a prospective Danish cohort",
      "CardioVascular and Interventional Radiology · 2025", "https://doi.org/10.1007/s00270-025-04224-2",
      "<b>Design:</b> prospective data from two Danish university hospitals (June 2019 to February 2021) on patients with T1 renal cell carcinoma treated with percutaneous cryoablation or robot-assisted partial nephrectomy; propensity matching and a Markov model for costs and QALYs. <b>Results:</b> no significant difference in local recurrence (HR 0.80; 95% CI 0.34 to 1.85; p=0.72), metastases (HR 2.09; p=0.19) or Clavien-Dindo III or higher (5.5% versus 2.5%; p=0.325); mean hospital stay 1.13 versus 1.90 days (p<0.001). Nearly identical QALYs, with a net monetary benefit of 9045 euros for cryoablation at a threshold of 40,000 euros per QALY. <b>Caveat:</b> model study based on a small cohort; the number of patients is not given in the abstract.",
      202510, "Junker et al.", None]),
    (["Percutaneous cryoablation versus robot-assisted partial nephrectomy for small renal cell carcinoma: a retrospective cost analysis at Japanese single-institution",
      "International Journal of Clinical Oncology · 2025", "https://doi.org/10.1007/s10147-025-02783-5",
      "<b>Opzet:</b> retrospectieve kostenanalyse in één Japans centrum (december 2017 tot mei 2022) van 212 percutane cryoablaties (155 met arteriële embolisatie vooraf) tegen 119 robotgeassisteerde partiële nefrectomieën bij cT1a-niercelcarcinoom. <b>Resultaten:</b> de cryoablatiepatiënten waren ouder en zieker; cryoablatie gaf een kortere ingreep, kortere opname en minder ernstige complicaties. Ongecorrigeerd waren de totale kosten iets lager (1.123.000 versus 1.155.000 yen), maar na correctie waren de totale kosten 114.000 yen hoger en de opbrengst-kostenbalans 358.000 yen slechter; de incrementele kosteneffectiviteit was gunstiger voor cryoablatie. <b>Kanttekening:</b> kosten en vergoeding binnen het Japanse systeem; veel embolisaties vooraf.",
      202506, "Uka et al.", {"d": "retro", "n": 331, "mc": 0, "cmp": 1, "t": "C"}],
     ["Percutaneous cryoablation versus robot-assisted partial nephrectomy for small renal cell carcinoma: a retrospective cost analysis at Japanese single-institution",
      "International Journal of Clinical Oncology · 2025", "https://doi.org/10.1007/s10147-025-02783-5",
      "<b>Design:</b> retrospective cost analysis at one Japanese centre (December 2017 to May 2022) of 212 percutaneous cryoablations (155 with prior arterial embolisation) versus 119 robot-assisted partial nephrectomies for cT1a renal cell carcinoma. <b>Results:</b> cryoablation patients were older and sicker; cryoablation gave a shorter procedure, shorter stay and fewer major complications. Unadjusted total costs were slightly lower (1,123,000 versus 1,155,000 yen), but after adjustment total costs were 114,000 yen higher and the income-expenditure balance 358,000 yen worse; the incremental cost-effectiveness ratio favoured cryoablation. <b>Caveat:</b> costs and reimbursement within the Japanese system; many prior embolisations.",
      202506, "Uka et al.", {"d": "retro", "n": 331, "mc": 0, "cmp": 1, "t": "C"}]),
    (["SABR Versus Radiofrequency Ablation and Cryoablation for Primary Renal Cell Carcinoma: An Economic Evaluation of the FASTRACK II Trial",
      "International Journal of Radiation Oncology Biology Physics · 2025", "https://doi.org/10.1016/j.ijrobp.2025.05.089",
      "<b>Opzet:</b> kosteneffectiviteitsanalyse vanuit het Australische publieke zorgstelsel (Markov-model, 10 jaar), met kosten en kwaliteit van leven van de Australische deelnemers aan FASTRACK II (SABR) en literatuurschattingen voor RFA en cryoablatie bij inoperabel niercelcarcinoom. <b>Resultaten:</b> de kwaliteit van leven daalde na SABR en bleef iets onder het uitgangsniveau (vermoeidheid, kortademigheid). SABR was effectiever en goedkoper dan RFA en cryoablatie, ook in alle deterministische gevoeligheidsanalyses; in 10% van de probabilistische simulaties was SABR duurder dan RFA. <b>Kanttekening:</b> de ablatie-arm komt uit de literatuur, niet uit een vergelijkende studie.",
      202507, "Vargas et al.", None],
     ["SABR Versus Radiofrequency Ablation and Cryoablation for Primary Renal Cell Carcinoma: An Economic Evaluation of the FASTRACK II Trial",
      "International Journal of Radiation Oncology Biology Physics · 2025", "https://doi.org/10.1016/j.ijrobp.2025.05.089",
      "<b>Design:</b> cost-effectiveness analysis from the Australian public health care perspective (Markov model, 10 years), using costs and quality of life of the Australian FASTRACK II participants (SABR) and literature estimates for RFA and cryoablation in inoperable renal cell carcinoma. <b>Results:</b> quality of life declined after SABR and stayed slightly below baseline (fatigue, dyspnoea). SABR was more effective and less costly than RFA and cryoablation, also in all deterministic sensitivity analyses; in 10% of probabilistic iterations SABR cost more than RFA. <b>Caveat:</b> the ablation arm comes from the literature, not from a comparative study.",
      202507, "Vargas et al.", None]),
    (["Percutaneous Microwave Ablation of Small (<4 cm) Renal Masses Performed under Moderate Sedation",
      "Journal of Vascular and Interventional Radiology · 2025", "https://doi.org/10.1016/j.jvir.2025.03.024",
      "<b>Opzet:</b> retrospectieve studie in één centrum (2016 tot 2023) van 66 patiënten met 72 kleine niermassa's (gemiddeld 2,2 cm) die CT-geleide microwave-ablatie kregen, uitsluitend onder matige sedatie. <b>Resultaten:</b> technisch succes 100% en alle patiënten gingen dezelfde dag naar huis; 9,7% had na de ingreep pijnstilling nodig. Bij een mediane follow-up van 3,1 jaar progressievrije overleving 88,1% en totale overleving 91,9% op 3 jaar, kankerspecifieke overleving 100%; 2 milde complicaties (2,8%) en 3 recidieven (4,2%). <b>Kanttekening:</b> één centrum, geen vergelijkingsarm.",
      202504, "Fisher et al.", {"d": "retro", "n": 66, "mc": 0, "cmp": 0, "t": "B"}],
     ["Percutaneous Microwave Ablation of Small (<4 cm) Renal Masses Performed under Moderate Sedation",
      "Journal of Vascular and Interventional Radiology · 2025", "https://doi.org/10.1016/j.jvir.2025.03.024",
      "<b>Design:</b> retrospective single-centre study (2016 to 2023) of 66 patients with 72 small renal masses (mean 2.2 cm) treated with CT-guided microwave ablation exclusively under moderate sedation. <b>Results:</b> technical success 100% and all patients were discharged the same day; 9.7% needed post-procedural analgesia. At a median follow-up of 3.1 years, progression-free survival 88.1% and overall survival 91.9% at 3 years, cancer-specific survival 100%; 2 mild adverse events (2.8%) and 3 recurrences (4.2%). <b>Caveat:</b> single centre, no comparison arm.",
      202504, "Fisher et al.", {"d": "retro", "n": 66, "mc": 0, "cmp": 0, "t": "B"}]),
]
for rnl, ren in reversed(NIEUW):
    bestaand = {sl(r[2]) for l in ('core', 'latest') for r in nl[l]}
    if sl(rnl[2]) in bestaand:
        continue
    nl['latest'].insert(0, rnl)
    en['latest'].insert(0, ren)

for t in (nl, en):
    for r in t['latest']:
        if sl(r[2]) == 'doi.org/10.1007/s00270-025-04224-2':
            r[6] = None
# ---------- auteursveld en samenvatting corrigeren ----------
for t in (nl, en):
    for r in t['core']:
        if 'S0302-2838(19)30340-9' in r[2]:
            r[5] = 'Andrews et al.'
    for r in t['latest']:
        if sl(r[2]) == 'link.springer.com/article/10.1186/s13014-024-02413-w':
            if t is nl:
                r[3] = ("<b>Opzet:</b> retrospectief cohort uit één instituut van 78 opeenvolgende patiënten met gelokaliseerd primair niercelcarcinoom, behandeld met SABR tussen 2012 en 2020 (mediane leeftijd 77,8 jaar, mediane tumorgrootte 4,5 cm), met een mediane follow-up van 42,2 maanden en nierfunctie als uitkomst. "
                        "<b>Resultaten:</b> 55% had bij aanvang al CKD-stadium 3. CKD-stadium 4 tot 5 ontstond bij 1 van 35 (2,8%) met uitgangsstadium 1 tot 2, 7 van 27 (25,9%) met stadium 3a en 11 van 16 (68,8%) met stadium 3b; de kans op vrij blijven van stadium 4 tot 5 was 89,6% na 1 en 65% na 5 jaar. "
                        "<b>Betekenis:</b> maakt het nierfunctieverlies na SABR kwantificeerbaar, sterk afhankelijk van de uitgangsnierfunctie.")
            else:
                r[3] = ("<b>Design:</b> single-institution retrospective cohort of 78 consecutive patients with localised primary renal cell carcinoma treated with SABR between 2012 and 2020 (median age 77.8 years, median tumour size 4.5 cm), median follow-up 42.2 months, with kidney function as the outcome. "
                        "<b>Results:</b> 55% already had CKD stage 3 at baseline. CKD stage 4 to 5 developed in 1 of 35 (2.8%) with baseline stage 1 to 2, 7 of 27 (25.9%) with stage 3a and 11 of 16 (68.8%) with stage 3b; freedom from stage 4 to 5 was 89.6% at 1 and 65% at 5 years. "
                        "<b>Significance:</b> quantifies kidney-function loss after SABR, strongly dependent on baseline kidney function.")

# ---------- kernboodschap ----------
nl['bl'] = ("Percutane thermale ablatie (cryoablatie, RFA of microwave) is een nefronsparende behandeling voor kleine niertumoren (cT1a, ≤4 cm), vooral bij ouderen, comorbiditeit, een solitaire nier of chronische nierschade. "
            "Meta-analyses van vergelijkende, overwegend observationele studies tonen een kankerspecifieke overleving gelijk aan die na partiële nefrectomie (Chan et al., Int J Surg 2022; Wen et al., Front Oncol 2023).\n\n"
            "De keerzijde is meer lokaal recidief dan na partiële nefrectomie, waarvoor soms een tweede ablatie nodig is. Bij cT1b is het bewijs dunner en minder gunstig, en gerandomiseerde vergelijkingen ontbreken.")
en['bl'] = ("Percutaneous thermal ablation (cryoablation, RFA or microwave) is a nephron-sparing treatment for small renal tumours (cT1a, ≤4 cm), mainly in elderly or comorbid patients, a solitary kidney or chronic kidney disease. "
            "Meta-analyses of comparative, mostly observational studies show cancer-specific survival equal to that after partial nephrectomy (Chan et al., Int J Surg 2022; Wen et al., Front Oncol 2023).\n\n"
            "The trade-off is more local recurrence than after partial nephrectomy, sometimes requiring a second ablation. In cT1b the evidence is thinner and less favourable, and randomised comparisons are lacking.")

# ---------- Kracht van IR ----------
nl['sterk'] = {"punten": [
    "<b>Minder complicaties dan nefrectomie</b>: bij 66-plussers met T1a (4310 patiënten) kreeg 6% binnen 30 dagen een niet-urologische complicatie na ablatie, tegen 29% na partiële en 30% na radicale nefrectomie (Talenfeld et al., Ann Intern Med 2018). In de gepoolde analyse van 17 vergelijkende studies waren complicaties minder vaak dan na minimaal invasieve partiële nefrectomie (OR 0,54; Li et al., J Robot Surg 2024).",
    "<b>Kortere opname, zonder algehele anesthesie</b>: in een prospectief Deens cohort was de opname na cryoablatie ongeveer 40% korter dan na robotgeassisteerde partiële nefrectomie (Junker et al., CVIR 2025). In een Chinees gematcht cohort gebeurde RFA bij 93,2% onder lokale verdoving, tegen 0% van de robotoperaties (Yang et al., Cancers 2026), en na microwave-ablatie onder alleen sedatie gingen alle 66 patiënten dezelfde dag naar huis (Fisher et al., JVIR 2025).",
    "<b>Nierfunctiebehoud en lagere kosten</b>: kleinere eGFR-daling dan na partiële nefrectomie (7,42 ml/min; Chan et al., Int J Surg 2022) en minder nieuwe chronische nierschade (OR 0,33; Wen et al., Front Oncol 2023). In het Deense cohort was cryoablatie kosteneffectiever dan robotchirurgie bij vrijwel gelijke QALY's, en in het Chinese cohort waren de ziekenhuiskosten na RFA ruim 40% lager (Yang et al., Cancers 2026).",
    "<b class=\"kant\">Kanttekening</b>: na ablatie is vaker een herbehandeling nodig; 7% kreeg binnen een jaar een tweede ablatie (Talenfeld et al., Ann Intern Med 2018). De kostenwinst geldt niet overal: in een Japans centrum waren de gecorrigeerde kosten van cryoablatie hoger dan van robotchirurgie (Uka et al., Int J Clin Oncol 2025), en in een Australische economische evaluatie van FASTRACK II was stereotactische radiotherapie bij inoperabele patiënten effectiever en goedkoper dan RFA en cryoablatie (Vargas et al., 2025)."],
    "bronnen": [
        {"t": "Talenfeld et al., Ann Intern Med 2018 (complicaties, herbehandeling)", "u": "https://www.acpjournals.org/doi/10.7326/M17-0585"},
        {"t": "Li et al., J Robot Surg 2024 (gepoolde analyse, 17 studies)", "u": "https://link.springer.com/article/10.1007/s11701-024-02052-z"},
        {"t": "Junker et al., CVIR 2025 (opname en kosten, Denemarken)", "u": "https://doi.org/10.1007/s00270-025-04224-2"},
        {"t": "Yang et al., Cancers 2026 (lokale verdoving, kosten)", "u": "https://doi.org/10.3390/cancers18233827"},
        {"t": "Fisher et al., JVIR 2025 (sedatie, dagbehandeling)", "u": "https://doi.org/10.1016/j.jvir.2025.03.024"},
        {"t": "Chan et al., Int J Surg 2022 (nierfunctie)", "u": "https://pubmed.ncbi.nlm.nih.gov/34958968/"},
        {"t": "Wen et al., Front Oncol 2023 (chronische nierschade)", "u": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10331136/"},
        {"t": "Uka et al., Int J Clin Oncol 2025 (kosten, Japan)", "u": "https://doi.org/10.1007/s10147-025-02783-5"},
        {"t": "Vargas et al., Int J Radiat Oncol Biol Phys 2025 (SABR tegen ablatie, kosten)", "u": "https://doi.org/10.1016/j.ijrobp.2025.05.089"}]}
en['sterk'] = {"punten": [
    "<b>Fewer complications than nephrectomy</b>: in patients aged 66 and over with T1a (4310 patients), 6% had a non-urologic complication within 30 days after ablation, versus 29% after partial and 30% after radical nephrectomy (Talenfeld et al., Ann Intern Med 2018). In the pooled analysis of 17 comparative studies, complications were less frequent than after minimally invasive partial nephrectomy (OR 0.54; Li et al., J Robot Surg 2024).",
    "<b>Shorter stay, without general anaesthesia</b>: in a prospective Danish cohort, hospital stay after cryoablation was about 40% shorter than after robot-assisted partial nephrectomy (Junker et al., CVIR 2025). In a Chinese matched cohort, RFA was performed under local anaesthesia in 93.2%, versus 0% of robotic operations (Yang et al., Cancers 2026), and after microwave ablation under sedation alone all 66 patients went home the same day (Fisher et al., JVIR 2025).",
    "<b>Kidney function preserved and lower costs</b>: smaller eGFR decline than after partial nephrectomy (7.42 mL/min; Chan et al., Int J Surg 2022) and less new-onset chronic kidney disease (OR 0.33; Wen et al., Front Oncol 2023). In the Danish cohort cryoablation was more cost-effective than robotic surgery at nearly identical QALYs, and in the Chinese cohort hospital costs after RFA were over 40% lower (Yang et al., Cancers 2026).",
    "<b class=\"kant\">Caveat</b>: retreatment is needed more often after ablation; 7% had a second ablation within one year (Talenfeld et al., Ann Intern Med 2018). The cost advantage does not hold everywhere: at a Japanese centre adjusted costs of cryoablation were higher than of robotic surgery (Uka et al., Int J Clin Oncol 2025), and in an Australian economic evaluation of FASTRACK II stereotactic radiotherapy was more effective and less costly than RFA and cryoablation in inoperable patients (Vargas et al., 2025)."],
    "bronnen": [
        {"t": "Talenfeld et al., Ann Intern Med 2018 (complications, retreatment)", "u": "https://www.acpjournals.org/doi/10.7326/M17-0585"},
        {"t": "Li et al., J Robot Surg 2024 (pooled analysis, 17 studies)", "u": "https://link.springer.com/article/10.1007/s11701-024-02052-z"},
        {"t": "Junker et al., CVIR 2025 (stay and costs, Denmark)", "u": "https://doi.org/10.1007/s00270-025-04224-2"},
        {"t": "Yang et al., Cancers 2026 (local anaesthesia, costs)", "u": "https://doi.org/10.3390/cancers18233827"},
        {"t": "Fisher et al., JVIR 2025 (sedation, same-day discharge)", "u": "https://doi.org/10.1016/j.jvir.2025.03.024"},
        {"t": "Chan et al., Int J Surg 2022 (kidney function)", "u": "https://pubmed.ncbi.nlm.nih.gov/34958968/"},
        {"t": "Wen et al., Front Oncol 2023 (chronic kidney disease)", "u": "https://pmc.ncbi.nlm.nih.gov/articles/PMC10331136/"},
        {"t": "Uka et al., Int J Clin Oncol 2025 (costs, Japan)", "u": "https://doi.org/10.1007/s10147-025-02783-5"},
        {"t": "Vargas et al., Int J Radiat Oncol Biol Phys 2025 (SABR versus ablation, costs)", "u": "https://doi.org/10.1016/j.ijrobp.2025.05.089"}]}

# ---------- richtlijnen (gl_kort); de bronpagina's waren deze run niet te openen ----------
EAU = 'https://uroweb.org/guidelines/renal-cell-carcinoma'
AUA = 'https://www.auanet.org/guidelines-and-quality/guidelines/renal-mass-and-localized-renal-cancer-evaluation-management-and-follow-up'
NCCN = 'https://www.nccn.org/guidelines/category_1'
IRSA = 'https://doi.org/10.1111/1754-9485.70148'
nl['gl_kort'] = {
    EAU: "Bied tumorablatie of stereotactische radiotherapie aan bij cT1-tumoren met een behandelindicatie bij patiënten die niet operabel zijn (zwakke aanbeveling); bij operabele patiënten blijft partiële nefrectomie de standaard. Bied RFA niet routinematig aan boven 3 cm en cryoablatie niet boven 4 cm. Een percutane biopsie vóór, en niet gelijktijdig met, de ablatie is een sterke aanbeveling.",
    NCCN: "Ablatie is een optie bij stadium I-niertumoren bij patiënten die geen chirurgie ondergaan.",
    AUA: "Thermale ablatie is een optie bij cT1a-massa's; bespreek vooraf het hogere risico op lokaal recidief en de rol van een biopsie.",
    IRSA: "Beeldgeleide thermale ablatie (RFA, cryoablatie of microwave) is een primaire behandeling voor de kleine niermassa tot 4 cm (T1a), met kankerspecifieke overleving op lange termijn gelijk aan resectie (niveau A), en de voorkeursbehandeling bij T1a (niveau B); bij T1b te overwegen (niveau B). Biopsie vóór of tijdens de ablatie, geen routinematige embolisatie vooraf (niveau B) en een ablatiemarge van 5 tot 10 mm.",
}
en['gl_kort'] = {
    EAU: "Offer tumour ablation or stereotactic radiotherapy for cT1 tumours with an indication for treatment in patients unfit for surgery (weak recommendation); in operable patients partial nephrectomy remains the standard. Do not routinely offer RFA above 3 cm or cryoablation above 4 cm. A percutaneous biopsy before, and not concomitant with, ablation is a strong recommendation.",
    NCCN: "Ablation is an option for stage I renal tumours in patients who do not undergo surgery.",
    AUA: "Thermal ablation is an option for cT1a masses; discuss the higher risk of local recurrence and the role of biopsy beforehand.",
    IRSA: "Image-guided thermal ablation (RFA, cryoablation or microwave) is a primary treatment for the small renal mass up to 4 cm (T1a), with long-term cancer-specific survival equal to resection (level A), and the preferred treatment for T1a (level B); it may be considered for T1b (level B). Biopsy before or during ablation, no routine prior embolisation (level B) and an ablation margin of 5 to 10 mm.",
}

# ---------- positie ----------
pos = c['pos'][KID]
pos['nl']['g'] = "EAU 2026 zet tumorablatie en stereotactische radiotherapie naast elkaar bij cT1-tumoren bij patiënten die niet operabel zijn (zwakke aanbeveling); partiële nefrectomie blijft de standaard bij operabele patiënten."
pos['en']['g'] = "EAU 2026 places tumour ablation and stereotactic radiotherapy side by side for cT1 tumours in patients unfit for surgery (weak recommendation); partial nephrectomy remains the standard in operable patients."
pos['nl']['l'] = ""
pos['en']['l'] = ""
for t in ('nl', 'en'):
    pos[t]['v'] = pos[t]['v'].replace('Uhlig et al.', 'Talenfeld et al.')
pos['nl']['v'] = pos['nl']['v'].replace("maar kost meer nierfunctie: mediane eGFR-daling 14 ml/min/1,73 m2 en CKD-stadium 4-5 bij 24% (Ali et al., Radiat Oncol 2024)",
                                        "maar CKD-stadium 4 tot 5 ontstond bij 19 van 78 patiënten, vooral bij een verminderde uitgangsnierfunctie (Ali et al., Radiat Oncol 2024)")
pos['en']['v'] = pos['en']['v'].replace("but costs more kidney function: median eGFR decline 14 mL/min/1.73 m2 and CKD stage 4-5 in 24% (Ali et al., Radiat Oncol 2024)",
                                        "but CKD stage 4 to 5 developed in 19 of 78 patients, mainly with reduced baseline kidney function (Ali et al., Radiat Oncol 2024)")

# ---------- wanneer geschikt / beperkingen ----------
nl['crit'] = [
    "Kleine niertumor <b>cT1a (≤4 cm)</b>, met het sterkste bewijs; exofytische, goed bereikbare laesies zijn het meest geschikt.",
    "Vooral bij <b>oudere of comorbide</b> patiënten, een solitaire nier, bilaterale tumoren of chronische nierschade, waar nefronsparen belangrijk is.",
    "<b>Percutane biopsie vooraf</b> (niet gelijktijdig) voor histologische diagnose; dat voorkomt behandeling van benigne laesies.",
    "Beoordeling in een uro-oncologisch MDO, met partiële nefrectomie, active surveillance en stereotactische radiotherapie als alternatieven.",
]
en['crit'] = [
    "Small renal tumour <b>cT1a (≤4 cm)</b>, with the strongest evidence; exophytic, easily accessible lesions are most suitable.",
    "Mainly for <b>elderly or comorbid</b> patients, a solitary kidney, bilateral tumours or chronic kidney disease, where nephron-sparing matters.",
    "<b>Percutaneous biopsy beforehand</b> (not concomitant) for histological diagnosis; this avoids treating benign lesions.",
    "Assessment in a uro-oncology MDT, with partial nephrectomy, active surveillance and stereotactic radiotherapy as alternatives.",
]
nl['lim'] = [
    "Bij tumoren groter dan 3 cm (RFA) of 4 cm (cryoablatie) neemt het recidiefrisico toe; ablatie wordt daar niet routinematig aanbevolen.",
    "Centrale, hilaire of endofytische tumoren geven meer risico op complicaties (verzamelsysteem, urineleider); voor zulke tumoren is IRE een mogelijkheid (REWIRED, CVIR Oncology 2026).",
    "Het hogere lokale recidief vraagt langdurige beeldvormende controle na de ablatie (Zorzi et al., J Robot Surg 2026).",
]
en['lim'] = [
    "For tumours larger than 3 cm (RFA) or 4 cm (cryoablation), recurrence risk rises; ablation is not routinely recommended there.",
    "Central, hilar or endophytic tumours carry more risk of complications (collecting system, ureter); for such tumours IRE is a possibility (REWIRED, CVIR Oncology 2026).",
    "The higher local recurrence rate requires long-term imaging surveillance after ablation (Zorzi et al., J Robot Surg 2026).",
]

# ---------- overige resultaten: wat al bij een vergelijking staat eruit ----------
nl['results'] = [
    "Stereotactische radiotherapie als enkelvoudige behandeling: SABR gaf <b>100%</b> vrijheid van lokale progressie op 36, 60 en 84 maanden, zonder lokale recidieven of sterfte aan niercelcarcinoom, met graad 3-bijwerkingen bij <b>10%</b> en geen graad 4 of 5 (71 patiënten, overwegend T1b of groter, mediane follow-up 62 maanden; FASTRACK II langetermijnanalyse, Lancet Oncol 2026).",
    "Nierfunctie na SABR: CKD-stadium 4 tot 5 bij <b>19 van 78</b> patiënten, sterk afhankelijk van de uitgangsnierfunctie: <b>2,8%</b> bij CKD-stadium 1 tot 2 tegen <b>68,8%</b> bij stadium 3b (retrospectief, één centrum; Ali et al., Radiat Oncol 2024).",
    "Marge bij cryoablatie (cT1a, 575 biopsie-bewezen tumoren, minimaal 12 maanden follow-up): lokaal falen bij <b>3,0%</b>; de minimale ijsbolmarge was <b>0,4 versus 7,1 mm</b> bij falen tegen lokale controle (p<0,001) en een marge onder 5 mm voorspelde falen met sensitiviteit <b>88,2%</b> en specificiteit <b>94,1%</b>. Alle falen binnen de ablatiezone trad op bij een marge onder 5 mm (retrospectief, gematchte analyse; Borgbjerg et al., JVIR 2026).",
    "Microwave-ablatie bij kwaadaardige niertumoren, meta-analyse van 27 studies (1584 patiënten): technische effectiviteit <b>96,2%</b>, lokaal recidief <b>3,2%</b>, ernstige complicaties <b>1,0%</b>; bij T1b (208 tumoren) technische effectiviteit <b>85,2%</b> en lokaal recidief <b>4,2%</b> (Wu et al., J Endourol 2023).",
    "Antibioticaprofylaxe bij percutane thermale ablatie van T1a-niercelcarcinoom (895 patienten, vijf centra, IPTW): infecties <b>1,8% versus 3,7%</b> zonder profylaxe (p<0,05), ernstige infecties <b>0,4% versus 1,1%</b> (niet significant), maar met profylaxe langere opname (5,1 versus 3,4 dagen) en meer acute nierschade (<b>10,1% versus 5,5%</b>). De auteurs achten routinematige profylaxe niet nodig (retrospectief; Cai et al., Int J Surg 2025).",
]
en['results'] = [
    "Stereotactic radiotherapy as single treatment: SABR gave <b>100%</b> freedom from local progression at 36, 60 and 84 months, with no local recurrences or renal cell carcinoma deaths, grade 3 adverse events in <b>10%</b> and no grade 4 or 5 (71 patients, predominantly T1b or larger, median follow-up 62 months; FASTRACK II long-term analysis, Lancet Oncol 2026).",
    "Kidney function after SABR: CKD stage 4 to 5 in <b>19 of 78</b> patients, strongly dependent on baseline kidney function: <b>2.8%</b> with CKD stage 1 to 2 versus <b>68.8%</b> with stage 3b (retrospective, single centre; Ali et al., Radiat Oncol 2024).",
    "Margin in cryoablation (cT1a, 575 biopsy-proven tumours, at least 12 months of follow-up): local failure in <b>3.0%</b>; the minimal iceball margin was <b>0.4 versus 7.1 mm</b> in failure versus local control (p<0.001) and a margin below 5 mm predicted failure with sensitivity <b>88.2%</b> and specificity <b>94.1%</b>. All in-zone failures occurred with a margin below 5 mm (retrospective, matched analysis; Borgbjerg et al., JVIR 2026).",
    "Microwave ablation of malignant renal tumours, meta-analysis of 27 studies (1584 patients): technical efficacy <b>96.2%</b>, local recurrence <b>3.2%</b>, major complications <b>1.0%</b>; in T1b (208 tumours) technical efficacy <b>85.2%</b> and local recurrence <b>4.2%</b> (Wu et al., J Endourol 2023).",
    "Antibiotic prophylaxis in percutaneous thermal ablation of T1a renal cell carcinoma (895 patients, five centres, IPTW): infections <b>1.8% versus 3.7%</b> without prophylaxis (p<0.05), severe infections <b>0.4% versus 1.1%</b> (not significant), but with prophylaxis longer stay (5.1 versus 3.4 days) and more acute kidney injury (<b>10.1% versus 5.5%</b>). The authors consider routine prophylaxis unnecessary (retrospective; Cai et al., Int J Surg 2025).",
]

# ---------- alternatieven ----------
for t, tekst in ((nl, "Door EAU naast ablatie gezet bij cT1 en niet-operabel (zelfde zwakke aanbeveling). Komt vooral in beeld bij grotere of centrale tumoren en bij wie geen ingreep wil of kan; nadeel is nierfunctieverlies bij een al verminderde nierfunctie (Ali et al., Radiat Oncol 2024)."),
                 (en, "Placed alongside ablation by EAU for cT1 unfit for surgery (same weak recommendation). Mainly considered for larger or central tumours and when no procedure is wanted or possible; a drawback is kidney-function loss when baseline function is already reduced (Ali et al., Radiat Oncol 2024).")):
    for a in t['alts']:
        if 'SABR' in a[0]:
            a[1] = tekst
nl['alts'][0][1] = "Chirurgische, nefronsparende standaardbehandeling voor cT1-tumoren bij operabele patiënten, met de sterkste langetermijn-oncologische data en minder lokaal recidief; invasiever dan ablatie."
en['alts'][0][1] = "Surgical, nephron-sparing standard treatment for cT1 tumours in operable patients, with the strongest long-term oncologic data and less local recurrence; more invasive than ablation."

# ---------- samenvatting per vergelijking ----------
nl['vgl_sam'] = {
    "ablatie|chirurgie": "Gerandomiseerde vergelijkingen met partiële nefrectomie ontbreken; meta-analyses van observationele studies tonen een gelijke kankerspecifieke overleving, maar steeds meer lokaal recidief na ablatie: OR 3,81 in de gepoolde analyse van 17 studies (Li et al., J Robot Surg 2024), OR 2,96 bij Wen et al. en ook bij complexe tumoren in Zorzi et al. (2026). Chan et al. vonden bij T1a een slechtere totale overleving na ablatie (HR 1,64), bij gelijke kankerspecifieke overleving en met ablatiepatiënten die gemiddeld 5,7 jaar ouder waren, wat op selectie wijst. Bij cT1a gaf het Mayo-cohort geen significant verschil in lokaal recidief, metastasen of overlijden aan niercelcarcinoom (Andrews et al., Eur Urol 2019). Bij cT1b is het beeld minder gunstig: 5-jaars kankerspecifieke overleving 91% na cryoablatie tegen 98% na partiële nefrectomie (Andrews et al.) en in de National Cancer Database een lagere totale overleving na ablatie (59% versus 75%), zonder recidiefgegevens (Tanas et al., CVIR 2026).",
    "ablatie|radiotherapie": "Er is geen gerandomiseerde vergelijking. In een gewogen retrospectieve vergelijking (69 RFA, 54 SABR) was de 3-jaars vrijheid van lokaal recidief 91,6% na RFA versus 98,8% na SABR (p=0,733), bij gelijke ziektevrije overleving en jaarlijkse eGFR-daling; de SABR-patiënten waren ouder, met grotere tumoren (Yoo et al., 2026). Een Australische economische evaluatie van FASTRACK II vond SABR bij inoperabele patiënten effectiever en goedkoper dan RFA en cryoablatie, met de ablatiegegevens uit de literatuur (Vargas et al., 2025). Een meta-analyse over alle ablatieve technieken en SBRT vond voor elke techniek een hoge lokale controle (Huang et al., Lancet Oncol 2025); directe vergelijkingen blijven schaars.",
}
en['vgl_sam'] = {
    "ablatie|chirurgie": "Randomised comparisons with partial nephrectomy are lacking; meta-analyses of observational studies show equal cancer-specific survival but consistently more local recurrence after ablation: OR 3.81 in the pooled analysis of 17 studies (Li et al., J Robot Surg 2024), OR 2.96 in Wen et al. and also in complex tumours in Zorzi et al. (2026). Chan et al. found worse overall survival after ablation in T1a (HR 1.64), with equal cancer-specific survival and ablation patients on average 5.7 years older, pointing to selection. In cT1a the Mayo cohort showed no significant difference in local recurrence, metastases or death from renal cell carcinoma (Andrews et al., Eur Urol 2019). In cT1b the picture is less favourable: 5-year cancer-specific survival 91% after cryoablation versus 98% after partial nephrectomy (Andrews et al.) and, in the National Cancer Database, lower overall survival after ablation (59% versus 75%), without recurrence data (Tanas et al., CVIR 2026).",
    "ablatie|radiotherapie": "There is no randomised comparison. In a weighted retrospective comparison (69 RFA, 54 SABR), 3-year freedom from local recurrence was 91.6% after RFA versus 98.8% after SABR (p=0.733), with equal disease-free survival and annual eGFR decline; SABR patients were older, with larger tumours (Yoo et al., 2026). An Australian economic evaluation of FASTRACK II found SABR more effective and less costly than RFA and cryoablation in inoperable patients, with ablation data taken from the literature (Vargas et al., 2025). A meta-analysis across all ablative techniques and SBRT found high local control for each technique (Huang et al., Lancet Oncol 2025); direct comparisons remain scarce.",
}

# ---------- één regel per vergelijkende studie ----------
IR = '<span class="irplus">'
VNL = {
    "europeanurology.com/article/s0302-2838(19)30340-9/abstract": "cT1a (1422 patiënten): geen significant verschil in lokaal recidief (HR 1,49 voor RFA en 1,88 voor cryoablatie), metastasen of overlijden aan niercelcarcinoom tegenover partiële nefrectomie; " + IR + "5-jaars kankerspecifieke overleving 96% na RFA en 100% na cryoablatie tegen 99%</span>. cT1b: 91% na cryoablatie tegen 98% na partiële nefrectomie.",
    "pubmed.ncbi.nlm.nih.gov/34958968": "T1a: slechtere totale overleving na ablatie (HR 1,64; 95% BI 1,39-1,95), bij gelijke kankerspecifieke en lokaal recidiefvrije overleving; " + IR + "minder complicaties (RR 0,72)</span> en een kleinere eGFR-daling (7,42 ml/min). Ablatiepatiënten waren gemiddeld 5,7 jaar ouder.",
    "acpjournals.org/doi/10.7326/m17-0585": IR + "Niet-urologische complicaties binnen 30 dagen 6% tegen 29% (partiële) en 30% (radicale nefrectomie)</span>; 5-jaars kankerspecifieke overleving 95% tegen 98% en 96% tegen 95%. Totale overleving 77% tegen 86% tegenover partiële nefrectomie, mogelijk door selectie; nierinsufficiëntie tussen dag 31 en 365 bij 11% tegen 9% en 18%.",
    "link.springer.com/article/10.1007/s11701-024-02052-z": IR + "Opname 2,13 dagen korter</span>, minder complicaties (OR 0,54) en een ongeveer 110 minuten kortere ingreep; meer lokaal recidief (OR 3,81; p<0,00001). Geen verschil in overleving, ernstige complicaties of eGFR-daling.",
    "pubs.rsna.org/doi/abs/10.1148/radiol.2020192325": "Prospectief cryoablatiecohort (134 patiënten) tegen gematchte cohorten uit de National Cancer Database: " + IR + "ziektespecifieke overleving 94% op 5 en 10 jaar, gelijk aan chirurgie</span>; de betere totale overleving na cryoablatie kan door selectie komen.",
    "pubmed.ncbi.nlm.nih.gov/39078530": "Tegen robotgeassisteerde partiële nefrectomie: " + IR + "opname 2,03 dagen korter</span> en minder complicaties (OR 0,61), maar meer lokaal recidief (OR 3,20; 95% BI 1,91-5,35); geen verschil in overleving of eGFR-daling.",
    "pmc.ncbi.nlm.nih.gov/articles/pmc10331136": "Kortere opname (2,37 dagen), " + IR + "minder nieuwe chronische nierschade (OR 0,33)</span> en minder transfusies (OR 0,17); meer lokaal recidief na ablatie (OR 2,96) maar meer afstandsmetastasen na partiële nefrectomie (OR 2,81); geen verschil in overleving.",
    "doi.org/10.1007/s11701-026-03442-1": "Meer lokaal recidief na ablatie (logRR 0,97; 95% BI 0,65-1,28), ook bij intermediaire tot hoge complexiteit (logRR 1,09); primair technisch falen bij ongeveer 10,9%. Geen verschil in ernstige complicaties, eGFR, metastasen, kankerspecifieke of totale overleving.",
    "sciencedirect.com/science/article/abs/pii/s0090429525007460": IR + "Opname 0,4 (cryoablatie) en 0,3 dagen (hitte-ablatie) tegen 1,2 dagen</span>; de auteurs concluderen tot een vergelijkbare 10-jaarsoverleving en metastasering, met minder procedurele morbiditeit maar meer herinterventies na ablatie.",
    "pubmed.ncbi.nlm.nih.gov/35842025": "Complicaties binnen 90 dagen 23% na beide (p=0,98); ernstige complicaties 10% na cryoablatie tegen 3% na partiële nefrectomie (p=0,15); heropname 11% tegen 14% (p=0,48).",
    "link.springer.com/article/10.1007/s00270-026-04482-8": "Cysteuze tumoren: " + IR + "opname 1 tegen 3 dagen en minder complicaties (4,5% tegen 19,3%)</span>; ernstige complicaties 2,3% tegen 3,4% (p=0,593); lokaal recidiefvrije overleving 89,7% tegen 94,2% (p=0,289).",
    "doi.org/10.1007/s00270-026-04712-z": "T1b: 5-jaars totale overleving 59% na ablatie tegen 75% na partiële nefrectomie (HR 0,779; p<0,001); tegen radicale nefrectomie 64% tegen 76%, na correctie niet significant (p=0,073). Gelijke 30- en 90-daagse mortaliteit, opname 1 tegen 3 tot 4 dagen; geen recidiefgegevens.",
    "doi.org/10.1016/j.jvir.2025.05.032": "Netwerk-meta-analyse, T1a: geen verschil in 5-jaars recidiefvrije overleving tussen open partiële nefrectomie en percutane RFA (p=0,655) of cryoablatie (p=0,369); percutane microwave gaf minder lokaal recidief (p=0,033). T1b: geen verschil in recidiefvrije overleving, lokaal recidief of complicaties.",
    "doi.org/10.3390/cancers18233827": "Geen verschil in recidiefvrije, lokaal recidiefvrije (p=0,0521) of metastasevrije overleving of nierfunctie; " + IR + "93,2% onder lokale verdoving en opname 2 tegen 6 dagen</span>, lagere ziekenhuiskosten; complicaties gelijk (p=0,513).",
    "doi.org/10.1007/s00270-025-04224-2": "Geen verschil in lokaal recidief (HR 0,80; p=0,72), metastasen of ernstige complicaties (5,5% tegen 2,5%; p=0,325); " + IR + "opname 1,13 tegen 1,90 dagen</span> en kosteneffectiever bij vrijwel gelijke QALY's.",
    "doi.org/10.1007/s10147-025-02783-5": "Kortere opname en minder ernstige complicaties na cryoablatie, maar na correctie hogere totale kosten en een slechtere opbrengst-kostenbalans dan robotchirurgie; de incrementele kosteneffectiviteit was gunstiger voor cryoablatie.",
    "doi.org/10.1016/j.ctro.2026.101193": "3-jaars vrijheid van lokaal recidief 91,6% na RFA versus 98,8% na SABR (p=0,733), ziektevrije overleving 79,3% versus 78,5% (p=0,965), jaarlijkse eGFR-daling 1,3 versus 2,1 ml/min/1,73 m2 (p=0,364); de SABR-patiënten waren ouder, met grotere tumoren.",
    "doi.org/10.1016/j.ijrobp.2025.05.089": "Modelstudie: SABR effectiever en goedkoper dan RFA en cryoablatie (in 10% van de simulaties duurder dan RFA); de kwaliteit van leven daalde eerst na SABR. De ablatiegegevens komen uit de literatuur.",
}
VEN = {
    "europeanurology.com/article/s0302-2838(19)30340-9/abstract": "cT1a (1422 patients): no significant difference in local recurrence (HR 1.49 for RFA and 1.88 for cryoablation), metastases or death from renal cell carcinoma versus partial nephrectomy; " + IR + "5-year cancer-specific survival 96% after RFA and 100% after cryoablation versus 99%</span>. cT1b: 91% after cryoablation versus 98% after partial nephrectomy.",
    "pubmed.ncbi.nlm.nih.gov/34958968": "T1a: worse overall survival after ablation (HR 1.64; 95% CI 1.39-1.95), with equal cancer-specific and local recurrence-free survival; " + IR + "fewer complications (RR 0.72)</span> and a smaller eGFR decline (7.42 mL/min). Ablation patients were on average 5.7 years older.",
    "acpjournals.org/doi/10.7326/m17-0585": IR + "Non-urologic complications within 30 days 6% versus 29% (partial) and 30% (radical nephrectomy)</span>; 5-year cancer-specific survival 95% versus 98% and 96% versus 95%. Overall survival 77% versus 86% against partial nephrectomy, possibly due to selection; renal insufficiency between day 31 and 365 in 11% versus 9% and 18%.",
    "link.springer.com/article/10.1007/s11701-024-02052-z": IR + "Hospital stay 2.13 days shorter</span>, fewer complications (OR 0.54) and an about 110 minutes shorter procedure; more local recurrence (OR 3.81; p<0.00001). No difference in survival, major complications or eGFR decline.",
    "pubs.rsna.org/doi/abs/10.1148/radiol.2020192325": "Prospective cryoablation cohort (134 patients) versus matched National Cancer Database cohorts: " + IR + "disease-specific survival 94% at 5 and 10 years, similar to surgery</span>; the better overall survival after cryoablation may reflect selection.",
    "pubmed.ncbi.nlm.nih.gov/39078530": "Versus robot-assisted partial nephrectomy: " + IR + "hospital stay 2.03 days shorter</span> and fewer complications (OR 0.61), but more local recurrence (OR 3.20; 95% CI 1.91-5.35); no difference in survival or eGFR decline.",
    "pmc.ncbi.nlm.nih.gov/articles/pmc10331136": "Shorter stay (2.37 days), " + IR + "less new-onset chronic kidney disease (OR 0.33)</span> and fewer transfusions (OR 0.17); more local recurrence after ablation (OR 2.96) but more distant metastases after partial nephrectomy (OR 2.81); no difference in survival.",
    "doi.org/10.1007/s11701-026-03442-1": "More local recurrence after ablation (logRR 0.97; 95% CI 0.65-1.28), also in intermediate to high complexity (logRR 1.09); primary technical failure in about 10.9%. No difference in major complications, eGFR, metastases, cancer-specific or overall survival.",
    "sciencedirect.com/science/article/abs/pii/s0090429525007460": IR + "Hospital stay 0.4 (cryoablation) and 0.3 days (heat-based ablation) versus 1.2 days</span>; the authors conclude comparable 10-year survival and metastasis rates, with lower procedural morbidity but more reinterventions after ablation.",
    "pubmed.ncbi.nlm.nih.gov/35842025": "Complications within 90 days 23% after both (p=0.98); major complications 10% after cryoablation versus 3% after partial nephrectomy (p=0.15); readmission 11% versus 14% (p=0.48).",
    "link.springer.com/article/10.1007/s00270-026-04482-8": "Cystic tumours: " + IR + "stay 1 versus 3 days and fewer complications (4.5% versus 19.3%)</span>; major complications 2.3% versus 3.4% (p=0.593); local recurrence-free survival 89.7% versus 94.2% (p=0.289).",
    "doi.org/10.1007/s00270-026-04712-z": "T1b: 5-year overall survival 59% after ablation versus 75% after partial nephrectomy (HR 0.779; p<0.001); versus radical nephrectomy 64% versus 76%, not significant after adjustment (p=0.073). Similar 30- and 90-day mortality, stay 1 versus 3 to 4 days; no recurrence data.",
    "doi.org/10.1016/j.jvir.2025.05.032": "Network meta-analysis, T1a: no difference in 5-year recurrence-free survival between open partial nephrectomy and percutaneous RFA (p=0.655) or cryoablation (p=0.369); percutaneous microwave gave less local recurrence (p=0.033). T1b: no difference in recurrence-free survival, local recurrence or complications.",
    "doi.org/10.3390/cancers18233827": "No difference in recurrence-free, local recurrence-free (p=0.0521) or metastasis-free survival or kidney function; " + IR + "93.2% under local anaesthesia and stay 2 versus 6 days</span>, lower hospital costs; complications similar (p=0.513).",
    "doi.org/10.1007/s00270-025-04224-2": "No difference in local recurrence (HR 0.80; p=0.72), metastases or major complications (5.5% versus 2.5%; p=0.325); " + IR + "stay 1.13 versus 1.90 days</span> and more cost-effective at nearly identical QALYs.",
    "doi.org/10.1007/s10147-025-02783-5": "Shorter stay and fewer major complications after cryoablation, but after adjustment higher total costs and a worse income-expenditure balance than robotic surgery; the incremental cost-effectiveness ratio favoured cryoablation.",
    "doi.org/10.1016/j.ctro.2026.101193": "3-year freedom from local recurrence 91.6% after RFA versus 98.8% after SABR (p=0.733), disease-free survival 79.3% versus 78.5% (p=0.965), annual eGFR decline 1.3 versus 2.1 mL/min/1.73 m2 (p=0.364); SABR patients were older, with larger tumours.",
    "doi.org/10.1016/j.ijrobp.2025.05.089": "Model study: SABR more effective and less costly than RFA and cryoablation (more costly than RFA in 10% of iterations); quality of life initially declined after SABR. Ablation data come from the literature.",
}
nl['vgl_res'] = VNL
en['vgl_res'] = VEN

nl['date'] = 'Herzien: 19 dec 2026 · v1.1'
en['date'] = 'Reviewed: 19 Dec 2026 · v1.1'
c['bijgewerkt'] = DATUM
if 'International Journal of Radiation Oncology Biology Physics' not in c['afkortingen']:
    c['afkortingen']['International Journal of Radiation Oncology Biology Physics'] = 'Int J Radiat Oncol Biol Phys'
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for key, vs, reden in [
    ("europeanurology.com/article/s0302-2838(19)30340-9/abstract", ["ablatie", "chirurgie"], "RFA en cryoablatie tegenover partiële nefrectomie, propensity-gecorrigeerd"),
    ("doi.org/10.1016/j.jvir.2025.05.032", ["ablatie", "chirurgie"], "netwerk-meta-analyse ablatievormen tegenover partiële nefrectomie, geen combinatie"),
    ("doi.org/10.1007/s00270-025-04224-2", ["ablatie", "chirurgie"], "cryoablatie tegenover robotgeassisteerde partiële nefrectomie, kosten"),
    ("doi.org/10.1007/s10147-025-02783-5", ["ablatie", "chirurgie"], "cryoablatie tegenover robotgeassisteerde partiële nefrectomie, kosten"),
    ("doi.org/10.1016/j.ijrobp.2025.05.089", ["ablatie", "radiotherapie"], "economische evaluatie SABR tegenover RFA en cryoablatie"),
    ("doi.org/10.1016/j.jvir.2025.03.024", [], "serie microwave-ablatie onder sedatie, geen vergelijkingsarm"),
]:
    vc['pubs'][key] = {"vs": vs, "reden": reden, "door": "paginamodel " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- populatie ----------
pc = laad('pipeline/populatie-correcties.json')
pc['pubs']['doi.org/10.1016/j.jvir.2025.03.024'] = {"gmax": 4.0, "gmed": 2.2, "bewijs": ["small renal masses (<4 cm)", "mean size of 2.2 cm"], "door": "ronde " + DATUM}
pc['pubs']['doi.org/10.1007/s10147-025-02783-5'] = {"gmax": 4.0, "bewijs": ["clinical T1a renal cell carcinoma"], "door": "ronde " + DATUM}
sla('pipeline/populatie-correcties.json', pc)

# ---------- gezien ----------
g = laad('pipeline/gezien.json')
bekend = {x.get('doi') for x in g}
for doi, titel, besluit, reden in [
    ("10.1007/s00270-025-04224-2", "Comparison of health economics in robot-assisted partial nephrectomy and CT-guided cryoablation for the management of T1 renal cell carcinoma: an analysis of a prospective Danish cohort.", "opgenomen", "kosten en opname cryoablatie tegen robotchirurgie (paginamodel, Kracht van IR)"),
    ("10.1007/s10147-025-02783-5", "Percutaneous cryoablation versus robot-assisted partial nephrectomy for small renal cell carcinoma: a retrospective cost analysis at Japanese single-institution.", "opgenomen", "ongunstige kostenvergelijking, kanttekening Kracht van IR"),
    ("10.1016/j.ijrobp.2025.05.089", "SABR Versus Radiofrequency Ablation and Cryoablation for Primary Renal Cell Carcinoma: An Economic Evaluation of the FASTRACK II Trial.", "opgenomen", "economische evaluatie ongunstig voor ablatie, kanttekening"),
    ("10.1016/j.jvir.2025.03.024", "Percutaneous Microwave Ablation of Small (<4 cm) Renal Masses Performed under Moderate Sedation.", "opgenomen", "sedatie en dagbehandeling, Kracht van IR"),
    ("10.1007/s00270-020-02732-x", "Percutaneous Cryoablation versus Robot-Assisted Partial Nephrectomy of Renal T1A Tumors: a Single-Center Retrospective Cost-Effectiveness Analysis.", "uitgesteld", "kostenstudie, ongecorrigeerd; Deense en Japanse studie gekozen als sterkere bronnen"),
    ("10.1007/s11255-024-04238-8", "Robot-assisted partial nephrectomy vs. percutaneous cryoablation for T1a renal tumors: a single-center retrospective analysis of outcomes and costs.", "uitgesteld", "kostenstudie, klein en ongecorrigeerd; mogelijk later voor Kracht van IR"),
]:
    if doi in bekend:
        continue
    g.append({"doi": doi, "titel": titel, "datum": DATUM, "kaart": KID, "besluit": besluit, "reden": reden, "bron": "archief"})
sla('pipeline/gezien.json', g)

# ---------- taken afgehandeld ----------
ta = laad('pipeline/taken-afgehandeld.json')
ids = {x['id'] for x in ta}
for tid, reden in [
    ("8059bb42af", "resultaatregel Ali et al. herschreven met getallen uit het abstract (19 van 78; 2,8% en 68,8%); mediane eGFR-daling 14 weggehaald"),
    ("4851775dc5", "samenvatting Ali et al. herschreven naar de getallen in het abstract"),
]:
    if tid not in ids:
        ta.append({"id": tid, "datum": DATUM, "reden": reden})
sla('pipeline/taken-afgehandeld.json', ta)

# ---------- paginamodel en nagelopen ----------
pm = laad('pipeline/paginamodel.json')
for p in pm['paginas']:
    if p['id'] == KID:
        p['status'] = 'af'
        p['datum'] = DATUM
        p['voordelen'] = True
        p['notities'] = (
            "Richtlijnen: geen enkele richtlijnpagina was in deze run te openen (EAU, AUA, NCCN, IRSA en Richtlijnendatabase gaven een toestemmingsfout bij ophalen). "
            "gl_kort voor EAU, AUA, NCCN en IRSA steunt op de bestaande, concrete standpunten in guides; de Nederlandse module (behandeling niertumoren ≤4 cm) heeft een te algemeen standpunt en kreeg geen gl_kort: aanbevelingen nalezen en datum bijwerken. "
            "EAU-datum in guides (202501) staat bij de titel 2026 Update: controleren. "
            "Huang et al., Lancet Oncol 2025: abstract niet in de repo en de Lancet-pagina niet te openen; de getallen in de samenvatting (lokale controle per techniek) zijn niet geverifieerd en niet in nieuwe tekst gebruikt. "
            "Kernboodschap: de zin over cryoablatie beter dan RFA (meta-analyse Cancer 2008) is weggehaald: oud bewijs, abstract niet in de repo, en niet in lijn met recentere vergelijkingen; neutrale formulering. "
            "Auteursvelden gecorrigeerd: Eur Urol 2019 is Andrews et al. (stond Cadeddu); tekstverwijzingen 'Uhlig et al., Ann Intern Med 2018' vervangen door Talenfeld et al. "
            "Voordelencheck: onderbouwd zijn complicaties (Talenfeld; Li 17 studies), opname (Junker et al., CVIR 2025, Denemarken; Yang et al.), lokale verdoving (Yang) en sedatie met ontslag dezelfde dag (Fisher et al., JVIR 2025, geen vergelijkingsarm), nierfunctie (Chan; Wen), kosten (Junker; Yang). "
            "Kanttekening: meer herbehandeling (7% binnen een jaar, Talenfeld), hogere gecorrigeerde kosten in Japan (Uka et al.) en SABR goedkoper en effectiever in de Australische FASTRACK II-evaluatie (Vargas et al.). "
            "Niet te onderbouwen met vergelijkende getallen: herstel en terugkeer naar dagelijks leven, tijd tot systemische therapie, weefseldiagnose in dezelfde sessie (EAU raadt biopsie vooraf aan). "
            "Mogelijk ontbrekende sleutelstudies: RADSTER (gerandomiseerde haalbaarheidsstudie SBRT tegen RFA, Urology 2025, doi 10.1016/j.urology.2025.02.053, abstract ontbreekt in de repo); kostenstudies Garcia et al. CVIR 2021 en Iossa et al. Int Urol Nephrol 2024 (uitgesteld). "
            "WebSearch niet gebruikt; kostenonderzoek via de archiefscreening.")
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
st = laad('pipeline/status.json')
st.setdefault('rondes', {})['paginamodel'] = {"datum": DATUM, "geslaagd": True, "venster_van": DATUM, "venster_tot": DATUM, "bekeken": 30, "opgenomen": 4, "tekstwijzigingen": 12,
    "toelichting": "Inhaalslag paginamodel, run 3 van 19 december (kaartenronde): rcc-ablatie herzien. Kernboodschap ingekort (geen getallen, cryoablatie-boven-RFA-zin weg), Kracht van IR herschreven met complicaties, opname, verdoving, nierfunctie en kosten en een kanttekening (herbehandeling, hogere kosten in Japan, SABR goedkoper in FASTRACK II-evaluatie); gl_kort voor EAU, AUA, NCCN en IRSA; vgl_sam voor ablatie tegen chirurgie en tegen radiotherapie en vgl_res voor 18 studies; resultaten, crit en lim ontdubbeld; auteursvelden Andrews en Talenfeld rechtgezet; 4 publicaties opgenomen (Junker CVIR 2025, Uka IJCO 2025, Vargas IJROBP 2025, Fisher JVIR 2025). Richtlijnpagina's en Lancet-pagina niet te openen (toestemmingsfout bij ophalen); Nederlandse module zonder gl_kort. Volgende open pagina: hcc-tare. Bronbestanden van 2026-12-18 (verslag.json)."}
json.dump(st, open(P('pipeline/status.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=2); open(P('pipeline/status.json'), 'a').write('\n')
print('klaar')
