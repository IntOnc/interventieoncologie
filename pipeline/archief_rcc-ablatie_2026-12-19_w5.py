#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 5: kaart rcc-ablatie (open niveau-A-items 2025, 2024 en de eerste van 2023).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# of data/bronnen/abstracts.json (volledige tekst was voor deze items niet in de repo).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'rcc-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


ANKER_LATEST = 'sciencedirect.com/science/article/abs/pii/s0090429525007460'

# ---------------------------------------------------------------- publicaties (allemaal in latest, na het anker)
PUBS = [
    dict(doi='10.1016/j.eururo.2023.07.012', sk=202301, auteur='Neves et al.',
         titel='Nephron Sparing Treatment (NEST) for Small Renal Masses: A Feasibility Cohort-embedded Randomised Controlled Trial Comparing Percutaneous Cryoablation and Robot-assisted Partial Nephrectomy',
         tijdschrift='European Urology', jaar=2023, score={'d': 'rct', 'n': 50, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> gerandomiseerde haalbaarheidstrial ingebed in een cohort: van 200 deelnemers werden er 50 gerandomiseerd tussen percutane cryoablatie en robotgeassisteerde partiële nefrectomie bij een kleine niertumor. <b>Resultaten:</b> in de cryoablatie-arm stemde 84% in (95% BI 64 tot 95%) en kreeg 76% (95% BI 55 tot 91%) werkelijk cryoablatie; in de controle-arm onderging 100% de operatie, waarvan 2 van 25 (8%) werden omgezet naar radicale nefrectomie. Retentie na 6 maanden 90%. Complicaties (Clavien-Dindo graad 1 tot 2) bij 12% na cryoablatie tegen 29% na de operatie; mediane opname 1 tegen 2 dagen (p=0,019); eGFR-verandering na 6 maanden -5,0 tegen -5,8 ml/min/1,73 m2. <b>Betekenis:</b> toont dat randomiseren tussen ablatie en partiële nefrectomie haalbaar is; met 50 patiënten en 6 maanden follow-up zegt de trial niets over lokale controle of overleving, en de verschillen in complicaties en opname zijn verkennend.',
         en='<b>Design:</b> cohort-embedded randomised feasibility trial: of 200 participants, 50 were randomised between percutaneous cryoablation and robot-assisted partial nephrectomy for a small renal mass. <b>Results:</b> in the cryoablation arm 84% consented (95% CI 64 to 95%) and 76% (95% CI 55 to 91%) actually received cryoablation; in the control arm 100% underwent surgery, of whom 2 of 25 (8%) were converted to radical nephrectomy. Retention at 6 months 90%. Complications (Clavien-Dindo grade 1 to 2) in 12% after cryoablation versus 29% after surgery; median hospital stay 1 versus 2 days (p=0.019); change in eGFR at 6 months -5.0 versus -5.8 ml/min/1.73 m2. <b>Meaning:</b> shows that randomisation between ablation and partial nephrectomy is feasible; with 50 patients and 6 months of follow-up the trial says nothing about local control or survival, and the differences in complications and stay are exploratory.',
         vgl_nl='Gerandomiseerd (50 patiënten, haalbaarheid): 76% van de cryoablatie-arm kreeg werkelijk cryoablatie; complicaties (Clavien-Dindo 1 tot 2) 12% tegen 29% en <span class="irplus">mediane opname 1 tegen 2 dagen (p=0,019)</span>; eGFR-verandering na 6 maanden -5,0 tegen -5,8 ml/min/1,73 m2. Geen oncologische eindpunten.',
         vgl_en='Randomised (50 patients, feasibility): 76% of the cryoablation arm actually received cryoablation; complications (Clavien-Dindo 1 to 2) 12% versus 29% and <span class="irplus">median stay 1 versus 2 days (p=0.019)</span>; change in eGFR at 6 months -5.0 versus -5.8 ml/min/1.73 m2. No oncological endpoints.',
         pop={'geen': True, 'door': DOOR}),
    dict(doi='10.3390/cancers16061175', sk=202401, auteur='Nowak et al.',
         titel='Clinical and Oncological Outcomes Following Percutaneous Cryoablation vs. Partial Nephrectomy for Clinical T1 Renal Tumours: Systematic Review and Meta-Analysis',
         tijdschrift='Cancers', jaar=2024, score={'d': 'meta', 'n': 6487, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 14 vergelijkende studies (6487 patiënten), uitsluitend percutane cryoablatie (1554) tegen partiële nefrectomie (4924) bij cT1-niertumoren. <b>Resultaten:</b> na cryoablatie minder complicaties, zowel in totaal als ernstig, en geen verschil in nierfunctie. De lokaal recidiefvrije overleving was over heel cT1 slechter na cryoablatie, maar in de subgroep cT1a niet; robotgeassisteerde partiële nefrectomie gaf een betere lokaal recidiefvrije overleving dan cryoablatie. Geen verschil in metastasevrije en kankerspecifieke overleving; de totale overleving was korter na cryoablatie. <b>Betekenis:</b> scheidt percutane van laparoscopische cryoablatie en wijst op gelijkwaardige lokale controle bij cT1a maar niet bij cT1b; de kortere totale overleving bij gelijke kankerspecifieke overleving weerspiegelt waarschijnlijk selectie in de gepoolde observationele studies. De effectmaten staan niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis of 14 comparative studies (6487 patients), restricted to percutaneous cryoablation (1554) versus partial nephrectomy (4924) for cT1 renal tumours. <b>Results:</b> fewer complications after cryoablation, both overall and major, and no difference in renal function. Local recurrence-free survival was worse after cryoablation across cT1, but not in the cT1a subgroup; robot-assisted partial nephrectomy gave better local recurrence-free survival than cryoablation. No difference in metastasis-free or cancer-specific survival; overall survival was shorter after cryoablation. <b>Meaning:</b> separates percutaneous from laparoscopic cryoablation and points to equivalent local control in cT1a but not in cT1b; shorter overall survival with equal cancer-specific survival probably reflects selection in the pooled observational studies. Effect sizes are not given in the abstract.',
         vgl_nl='Alleen percutane cryoablatie (14 studies, 6487 patiënten): <span class="irplus">minder complicaties, ook ernstige</span>, en gelijke nierfunctie, metastasevrije en kankerspecifieke overleving; slechtere lokaal recidiefvrije overleving bij cT1b maar niet bij cT1a, en een kortere totale overleving na cryoablatie.',
         vgl_en='Percutaneous cryoablation only (14 studies, 6487 patients): <span class="irplus">fewer complications, including major ones</span>, and equal renal function, metastasis-free and cancer-specific survival; worse local recurrence-free survival in cT1b but not in cT1a, and shorter overall survival after cryoablation.',
         pop={'gmax': 7.0, 'bewijs': ['Percutaneous Cryoablation vs. Partial Nephrectomy for Clinical T1 Renal Tumours'], 'door': DOOR}),
    dict(doi='10.1097/ju.0000000000004524', sk=202501, auteur='Pickersgill et al.',
         titel='Intermediate-Term Oncologic Outcomes of Partial Nephrectomy vs Cryoablation in Renal Tumors > 3 cm: A Propensity Score-Matched Analysis',
         tijdschrift='The Journal of Urology', jaar=2025, score={'d': 'retro', 'n': 170, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectief cohort (2006 tot 2016), 1:2 propensity-gematcht op leeftijd, BMI, Charlson-index, tumorgrootte en nefrometriescore: 57 patiënten met cryoablatie en 113 met partiële nefrectomie voor cT1/cT2N0M0-niertumoren groter dan 3 cm. <b>Resultaten:</b> mediane follow-up 3,8 en 4,5 jaar. 5-jaars ziektevrije overleving 75% na cryoablatie versus 94% na partiële nefrectomie (p<0,001); lokaal recidief 5,3% versus 1,8%; technisch falen bij 32% van de cryoablaties. Metastasevrije overleving 100% versus 96% (p=0,2) en kankerspecifieke overleving 100% versus 98% (p=0,4). <b>Betekenis:</b> boven 3 cm is de ziektevrije overleving na cryoablatie lager, met veel technisch falen dat een tweede ablatie vraagt; metastasering en kankerspecifieke sterfte verschilden niet, maar met 57 cryoablaties en een mediane follow-up onder 5 jaar is de studie te klein om een verschil uit te sluiten. Techniek uit 2006 tot 2016.',
         en='<b>Design:</b> retrospective cohort (2006 to 2016), 1:2 propensity-matched on age, BMI, Charlson index, tumour size and nephrometry score: 57 patients with cryoablation and 113 with partial nephrectomy for cT1/cT2N0M0 renal tumours larger than 3 cm. <b>Results:</b> median follow-up 3.8 and 4.5 years. 5-year disease-free survival 75% after cryoablation versus 94% after partial nephrectomy (p<0.001); local recurrence 5.3% versus 1.8%; technical failure in 32% of cryoablations. Metastasis-free survival 100% versus 96% (p=0.2) and cancer-specific survival 100% versus 98% (p=0.4). <b>Meaning:</b> above 3 cm, disease-free survival after cryoablation is lower, with frequent technical failure requiring a second ablation; metastasis and cancer-specific death did not differ, but with 57 cryoablations and a median follow-up under 5 years the study is too small to exclude a difference. Technique from 2006 to 2016.',
         vgl_nl='Tumoren groter dan 3 cm, 1:2 gematcht (57 cryoablatie, 113 partiële nefrectomie): 5-jaars ziektevrije overleving 75% versus 94% (p<0,001), lokaal recidief 5,3% versus 1,8% en technisch falen bij 32% van de cryoablaties; <span class="irplus">metastasevrije (100% versus 96%) en kankerspecifieke overleving (100% versus 98%) gelijk</span>.',
         vgl_en='Tumours larger than 3 cm, 1:2 matched (57 cryoablation, 113 partial nephrectomy): 5-year disease-free survival 75% versus 94% (p<0.001), local recurrence 5.3% versus 1.8% and technical failure in 32% of cryoablations; <span class="irplus">equal metastasis-free (100% versus 96%) and cancer-specific survival (100% versus 98%)</span>.',
         pop={'gmin': 3.0, 'bewijs': ['Patients treated with PN or CA for cT1/cT2, N0M0 renal masses > 3 cm between 2006 and 2016 were identified.'], 'door': DOOR}),
    dict(doi='10.1007/s00270-024-03695-z', sk=202401, auteur='Chlorogiannis et al.',
         titel='Percutaneous Microwave Ablation Versus Robot-Assisted Partial Nephrectomy for Stage I Renal Cell Carcinoma: A Propensity-Matched Cohort Study Focusing Upon Long-Term Follow-Up of Oncologic Outcomes',
         tijdschrift='CardioVascular and Interventional Radiology', jaar=2024, score={'d': 'retro', 'n': 142, 'mc': 0, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve, propensity-gematchte vergelijking uit de database van één instelling: CT-geleide percutane microwave-ablatie (71 patiënten) tegen robotgeassisteerde partiële nefrectomie (71) bij stadium I (T1a en T1b) niercelcarcinoom. <b>Resultaten:</b> geschatte 8-jaars totale overleving 98% (95% BI 95 tot 100%) na microwave-ablatie versus 100% na de operatie, recidiefvrije overleving 97% versus 98% en metastasevrije overleving 97% versus 98% (p=0,44, 0,67 en 0,67). <b>Betekenis:</b> wijst op een gelijke oncologische uitkomst van microwave-ablatie op lange termijn; de microwave-patiënten waren ook na matching ouder (gemiddeld 70 tegen 60 jaar), de aantallen zijn klein en de feitelijke follow-up per patiënt staat niet in het abstract.',
         en='<b>Design:</b> retrospective propensity-matched comparison from a single institutional database: CT-guided percutaneous microwave ablation (71 patients) versus robot-assisted partial nephrectomy (71) for stage I (T1a and T1b) renal cell carcinoma. <b>Results:</b> estimated 8-year overall survival 98% (95% CI 95 to 100%) after microwave ablation versus 100% after surgery, recurrence-free survival 97% versus 98% and metastasis-free survival 97% versus 98% (p=0.44, 0.67 and 0.67). <b>Meaning:</b> points to equal long-term oncological outcome of microwave ablation; microwave patients remained older after matching (mean 70 versus 60 years), numbers are small and actual follow-up per patient is not given in the abstract.',
         vgl_nl='Stadium I, 71 tegen 71 gematcht: <span class="irplus">8-jaars recidiefvrije overleving 97% versus 98% (p=0,67)</span>, metastasevrije overleving 97% versus 98% en totale overleving 98% versus 100% (p=0,44); de microwave-patiënten waren ook na matching ouder (70 tegen 60 jaar).',
         vgl_en='Stage I, 71 versus 71 matched: <span class="irplus">8-year recurrence-free survival 97% versus 98% (p=0.67)</span>, metastasis-free survival 97% versus 98% and overall survival 98% versus 100% (p=0.44); microwave patients remained older after matching (70 versus 60 years).',
         pop={'gmax': 7.0, 'bewijs': ['the treatment of stage 1 (T1a and T1b) renal cell carcinoma (RCC) patients'], 'door': DOOR}),
    dict(doi='10.1016/j.jvir.2024.06.013', sk=202401, auteur='Chlorogiannis et al.',
         titel='Impact of Percutaneous Cryoablation on Renal Function in Patients with Stage I Renal Cell Carcinoma: A Systematic Review and Meta-Analysis',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2024, score={'d': 'meta', 'n': 3202, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 38 cohortstudies (3202 deelnemers) naar de nierfunctie na percutane cryoablatie bij stadium I-niercelcarcinoom. <b>Resultaten:</b> gepoolde absolute eGFR-daling 3,06 ml/min/1,73 m2 (95% BI -4,12 tot -2,01). Bij T1b -5,19 ml/min/1,73 m2 (95% BI -11,1 tot 0,72) en bij een solitaire nier -3,27 ml/min/1,73 m2 (95% BI -6,79 tot 0,25), beide niet significant. <b>Betekenis:</b> de nierfunctie daalt na cryoablatie gemiddeld enkele ml/min, ook bij T1b en een solitaire nier, al zijn die subgroepen klein en de intervallen breed; deze meta-analyse vergelijkt niet met partiële nefrectomie, en heterogeniteit en duur van de follow-up staan niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis of 38 cohort studies (3202 participants) on renal function after percutaneous cryoablation for stage I renal cell carcinoma. <b>Results:</b> pooled absolute eGFR reduction 3.06 mL/min/1.73 m2 (95% CI -4.12 to -2.01). For T1b -5.19 mL/min/1.73 m2 (95% CI -11.1 to 0.72) and for a solitary kidney -3.27 mL/min/1.73 m2 (95% CI -6.79 to 0.25), both not significant. <b>Meaning:</b> renal function falls by a few mL/min on average after cryoablation, also in T1b and a solitary kidney, although these subgroups are small and the intervals wide; this meta-analysis does not compare with partial nephrectomy, and heterogeneity and duration of follow-up are not given in the abstract.',
         vgl_nl=None, vgl_en=None,
         pop={'gmax': 7.0, 'bewijs': ['Impact of Percutaneous Cryoablation on Renal Function in Patients with Stage I Renal Cell Carcinoma'], 'door': DOOR}),
]

# ---------------------------------------------------------------- tekstwijzigingen
# 1. vgl_sam ablatie|chirurgie: NEST als (kleine) gerandomiseerde vergelijking; Nowak (alleen percutane cryoablatie) bij cT1a/cT1b
VGL_SAM = {
    'nl': [
        ('Gerandomiseerde vergelijkingen met partiële nefrectomie ontbreken; meta-analyses van observationele studies tonen',
         'Grote gerandomiseerde vergelijkingen met partiële nefrectomie ontbreken; de haalbaarheidstrial NEST (50 gerandomiseerde patiënten, follow-up 6 maanden) toont dat randomiseren mogelijk is, maar heeft geen oncologische eindpunten (Neves et al., Eur Urol 2023). Meta-analyses van observationele studies tonen'),
        ('(Andrews et al., Eur Urol 2019). Bij cT1b',
         '(Andrews et al., Eur Urol 2019). Een meta-analyse van alleen percutane cryoablatie (14 studies, 6487 patiënten) vond hetzelfde patroon: geen slechtere lokaal recidiefvrije overleving bij cT1a, wel bij cT1b, en een kortere totale overleving na cryoablatie (Nowak et al., Cancers 2024). Bij cT1b'),
    ],
    'en': [
        ('Randomised comparisons with partial nephrectomy are lacking; meta-analyses of observational studies show',
         'Large randomised comparisons with partial nephrectomy are lacking; the NEST feasibility trial (50 randomised patients, 6 months of follow-up) shows that randomisation is possible but has no oncological endpoints (Neves et al., Eur Urol 2023). Meta-analyses of observational studies show'),
        ('(Andrews et al., Eur Urol 2019). In cT1b',
         '(Andrews et al., Eur Urol 2019). A meta-analysis restricted to percutaneous cryoablation (14 studies, 6487 patients) found the same pattern: no worse local recurrence-free survival in cT1a, but worse in cT1b, and shorter overall survival after cryoablation (Nowak et al., Cancers 2024). In cT1b'),
    ],
}

# 2. sterk punt 2 (opname): NEST als gerandomiseerde onderbouwing, relatief uitgedrukt
STERK = {
    'nl': ('<b>Kortere opname, zonder algehele anesthesie</b>: in een prospectief Deens cohort',
           '<b>Kortere opname, zonder algehele anesthesie</b>: in de gerandomiseerde haalbaarheidstrial NEST (50 patiënten) was de mediane opname na cryoablatie half zo lang als na robotgeassisteerde partiële nefrectomie (p=0,019; Neves et al., Eur Urol 2023). In een prospectief Deens cohort'),
    'en': ('<b>Shorter stay, without general anaesthesia</b>: in a prospective Danish cohort',
           '<b>Shorter stay, without general anaesthesia</b>: in the randomised NEST feasibility trial (50 patients), median hospital stay after cryoablation was half that after robot-assisted partial nephrectomy (p=0.019; Neves et al., Eur Urol 2023). In a prospective Danish cohort'),
}
STERK_BRON = {'t': 'Neves et al., Eur Urol 2023 (NEST, gerandomiseerd, opname)', 'u': 'https://doi.org/10.1016/j.eururo.2023.07.012'}
STERK_BRON_EN = {'t': 'Neves et al., Eur Urol 2023 (NEST, randomised, hospital stay)', 'u': 'https://doi.org/10.1016/j.eururo.2023.07.012'}

# 3. results: nieuwe regel nierfunctie na cryoablatie (na de microwave-meta-analyseregel)
RESULTS_NIEUW = (
    'Microwave-ablatie bij kwaadaardige niertumoren, meta-analyse van 27 studies',
    'Microwave ablation',
    'Nierfunctie na percutane cryoablatie bij stadium I, meta-analyse van 38 cohortstudies (3202 deelnemers): gemiddelde eGFR-daling <b>3,06</b> ml/min/1,73 m2 (95% BI -4,12 tot -2,01); bij T1b (-5,19) en bij een solitaire nier (-3,27) was de daling niet significant, met brede intervallen (Chlorogiannis et al., JVIR 2024).',
    'Renal function after percutaneous cryoablation for stage I, meta-analysis of 38 cohort studies (3202 participants): mean eGFR reduction <b>3.06</b> mL/min/1.73 m2 (95% CI -4.12 to -2.01); in T1b (-5.19) and in a solitary kidney (-3.27) the reduction was not significant, with wide intervals (Chlorogiannis et al., JVIR 2024).',
)

# ---------------------------------------------------------------- gezien.json: (doi, besluit, reden)
BESLUITEN = [
    # 2025
    ('10.1007/s00261-025-04992-y', 'gezien_archief', 'retrospectief, één centrum: cryoablatie T1 bij transplantatiepatiënten (19 laesies) tegen niet-getransplanteerden (141); lokaal recidief 5,3% versus 8,5%, geen verschil; te klein (n<30 in de transplantatiearm) en een niche, geen kaartwaardige nieuwe informatie'),
    ('10.3390/biomedicines13061296', 'gezien_archief', 'retrospectief, één centrum (RFA 2001 tot 2020): 3 tot 4 cm tegen <3 cm gematcht (114 met recidiefdata), geen significant verschil in lokaal recidief (p=0,15); relevant voor de EAU-grens van 3 cm voor RFA, maar klein, ondermachtig (afwezigheid van bewijs) en mogelijk overlappend met eerdere series uit hetzelfde centrum (AJR 2019, Cancers 2023, Eur Urol Open Sci 2023); lim-tekst niet gewijzigd'),
    ('10.1097/ju.0000000000004524', 'opgenomen', 'propensity-gematcht (57 cryoablatie, 113 PN) bij tumoren >3 cm: 5-jaars DFS 75% versus 94% (p<0,001), technisch falen 32%, gelijke MFS en CSS; belangrijke ongunstige uitkomst boven 3 cm'),
    ('10.1016/j.urology.2025.12.007', 'afgewezen', 'zwak bewijs: transplantatiepatiënten met RCC (81), ablatie-subgroep 23% (ongeveer 19 patiënten), uitkomst gaat over immunosuppressie, niet over de behandeling; geen getallen voor de ablatie-arm'),
    ('10.1016/j.urology.2025.07.065', 'gezien_archief', 'dubbel: staat al in latest (Stamper et al., Urology 2025, sciencedirect-link pii S0090429525007460)'),
    ('10.1080/15592294.2025.2456418', 'afgewezen', 'buiten IR: epigenetica van ccRCC in cellijnen ("genetic ablation" van METTL3), screening onjuist'),
    # 2024
    ('10.1097/md.0000000000040721', 'gezien_archief', 'SEER (15692, waarvan 300 RFA), IPTW: alleen totale en kankerspecifieke overleving per groottegroep, geen recidiefdata; abstract afgekapt (getallen voor 2 tot 3 cm en >3 cm ontbreken); ongunstige richting voor RFA boven 2 cm genoteerd; Talenfeld (Ann Intern Med 2018) en Chan (Int J Surg 2022) op de pagina laten populatiedata beter zien'),
    ('10.1007/s11701-024-02037-y', 'gezien_archief', 'dubbel: staat al in core (Li et al., J Robot Surg 2024, pubmed 39078530)'),
    ('10.3390/cancers16061175', 'opgenomen', 'meta-analyse alleen percutane cryoablatie tegen PN (14 studies, 6487): minder complicaties, LRFS niet slechter bij cT1a maar wel bij cT1b, kortere OS; scheidt percutaan van laparoscopisch'),
    ('10.1016/j.euo.2024.10.008', 'gezien_archief', 'meta-analyse active surveillance tegen chirurgie of ablatie (8 studies, 4947): gaat over AS, ablatie niet apart geanalyseerd; alts noemt AS al'),
    ('10.3348/kjr.2024.0462', 'gezien_archief', 'SEER, gematcht 1393 hitte-ablatie tegen 1393 cryoablatie bij T1a: gelijke kankerspecifieke overleving (HR 1,07), kortere OS na hitte-ablatie (HR 1,17) door hogere sterfte aan andere oorzaken, dus restconfounding; geen recidiefdata; modaliteitsvergelijking staat beter in Huang et al. (Lancet Oncol 2025) en de netwerk-meta-analyse (JVIR 2025)'),
    ('10.1016/j.acra.2024.08.007', 'gezien_archief', 'meta-analyse ablatie tegen PN (27 studies, 6030): geen verschil in CSS, OS, RFS; abstract afgekapt en overlappend met Chan et al. (Int J Surg 2022) en Li et al. (J Robot Surg 2024) op de pagina'),
    ('10.1016/j.jvir.2024.06.013', 'opgenomen', 'meta-analyse nierfunctie na percutane cryoablatie (38 studies, 3202): eGFR-daling 3,06; T1b en solitaire nier niet significant; onderbouwt nefronsparen, nieuwe resultaatregel'),
    ('10.1055/s-0044-1787163', 'gezien_archief', 'narratieve review (opzet ten onrechte als rct gescreend) over de moeilijkheid van gerandomiseerd bewijs, zonder eigen getallen; pagina heeft al een recent overzichtsartikel (Eur Radiol 2025); NEST zelf opgenomen'),
    ('10.1186/s12894-024-01406-x', 'gezien_archief', 'meta-analyse cryoablatie tegen PN bij solitaire nier (7 observationele studies), alleen p-waarden in het abstract; nierfunctie en complicaties staan beter onderbouwd in Wen et al. (Front Oncol 2023) en Chlorogiannis et al. (JVIR 2024)'),
    ('10.1186/s12885-024-12917-z', 'gezien_archief', 'meta-analyse cryoablatie tegen RAPN (10 studies, 2011): meer recidief (OR 7,83), minder complicaties; overlapt grotendeels met Li et al. (J Robot Surg 2024) en Nowak et al. (Cancers 2024), opgenomen'),
    ('10.1007/s11255-024-04102-9', 'gezien_archief', 'meta-analyse CEUS als follow-up na ablatie (12 studies): hoge sensitiviteit, meer fout-positieven na 6 weken; abstract deels afgekapt; follow-up-beeldvorming is geen kaartpunt; kandidaat als lim of crit ooit follow-upbeeldvorming noemt'),
    ('10.1016/j.clgc.2024.01.021', 'gezien_archief', 'Nederlands prospectief MDO-cohort (2651 casussen): bij cT1a na gedeelde besluitvorming (cryo)ablatie 32% en AS 30%; beschrijvend, geen uitkomsten van ablatie; relevant als Nederlandse context, niet voor het bewijsbeeld'),
    ('10.1111/bju.16528', 'gezien_archief', 'retrospectief, één centrum: MWA (373) tegen RFA (158), PSM; vaker complete ablatie met MWA (93,3% versus 86,7%), lokaal recidief niet verschillend (p=0,29 en 0,42), mediane follow-up 24 maanden; TRIFECTA is een samengesteld surrogaat; modaliteitsvergelijking staat beter in de netwerk-meta-analyse (JVIR 2025) en Huang et al. (Lancet Oncol 2025). Mogelijk overlap met andere publicaties uit hetzelfde centrum'),
    ('10.1016/j.ejso.2024.108578', 'afgewezen', 'buiten IR: review van partiële nefrectomie bij ouderen, ablatie alleen als mogelijke vergelijker'),
    ('10.3390/life14040450', 'gezien_archief', 'narratieve review over ablatietechnieken en recidiefbeleid zonder eigen getallen; pagina heeft al een recent overzichtsartikel (Eur Radiol 2025)'),
    ('10.1007/s00270-023-03634-4', 'gezien_archief', 'prospectief Europees register (EuRECA): cryoablatie bij solitaire nier, 70 van 222 patiënten geanalyseerd, eGFR-daling 6,2 (11,1%), geen dialyse; de subgroep solitaire nier staat nu via de meta-analyse van Chlorogiannis et al. (JVIR 2024, opgenomen) op de pagina; kandidaat voor crit/sterk bij een volgende herziening'),
    ('10.1016/j.urolonc.2024.09.012', 'gezien_archief', 'retrospectief, PSM (108 tegen 108) RAPN tegen cryoablatie bij cT1, één centrum Japan: geen verschil in RFS, MFS, OS, complicaties of nierfunctie; voegt niets toe aan Junker et al. (CVIR 2025) en de meta-analyses op de pagina'),
    ('10.1016/j.jvir.2023.12.510', 'afgewezen', 'dubbel: congresabstract (SIR 2024, Abstract No. 553) van de opgenomen meta-analyse JVIR 2024 (10.1016/j.jvir.2024.06.013), zonder tekst'),
    ('10.1016/j.jvir.2024.02.005', 'gezien_archief', 'retrospectief, één centrum: MWA (88) tegen cryoablatie (191) bij ≤4 cm, PSM zonder verschil in lokaal recidief of overleving; cryo-laesies groter en complexer; modaliteitsvergelijking staat beter in Huang et al. (Lancet Oncol 2025) en de netwerk-meta-analyse (JVIR 2025)'),
    ('10.23736/s2724-6051.24.05894-4', 'afgewezen', 'buiten IR: beleid bij bilaterale synchrone niertumoren (134), ablatie slechts in 4% in combinatie met chirurgie, geen ablatie-uitkomsten'),
    ('10.1007/s11912-024-01531-8', 'gezien_archief', 'narratieve review over ablatie bij T1b zonder eigen getallen; T1b-bewijs staat op de pagina via primaire studies (CVIR 2026, Andrews et al. 2019)'),
    ('10.1016/j.euo.2024.04.012', 'afgewezen', 'verkeerde populatie: endoscopische cryoablatie bij urotheelcarcinoom van de hogere urinewegen, geen niercelcarcinoom; 13 patiënten'),
    ('10.1089/end.2024.0061', 'afgewezen', 'verkeerde populatie: niersparende chirurgie (ureteroscopische laserablatie of segmentresectie) bij ureter-urotheelcarcinoom, geen percutane ablatie van niercelcarcinoom'),
    ('10.1007/s00270-024-03695-z', 'opgenomen', 'PSM (71 tegen 71) MWA tegen RAPN bij stadium I, 8-jaars RFS 97% versus 98%, OS 98% versus 100%; enige lange-termijnvergelijking van microwave met robotchirurgie op de pagina; leeftijdsverschil na matching (70 tegen 60) benoemd'),
    ('10.1186/s13244-024-01749-x', 'gezien_archief', 'NCDB, PSM cryoablatie tegen PN bij stadium IA papillair (HR 1,3) en chromofoob (HR 1,38) RCC: alleen totale overleving, geen recidiefdata; histologiespecifiek maar te grof; papillair RCC staat op de pagina via CVIR Oncology 2025'),
    ('10.1016/j.urolonc.2024.10.019', 'afgewezen', 'verkeerde populatie en zwak bewijs: ablatie van de primaire tumor bij gemetastaseerd RCC in SEER (82 patiënten), overleving weerspiegelt selectie; geen indicatie van deze pagina'),
    ('10.1016/j.jvir.2023.12.175', 'afgewezen', 'dubbel: congresabstract (SIR 2024, Abstract No. 142) van de opgenomen CVIR-studie 10.1007/s00270-024-03695-z, zonder tekst'),
    # 2023
    ('10.1016/j.eururo.2023.07.012', 'opgenomen', 'gerandomiseerde haalbaarheidstrial NEST (200 in cohort, 50 gerandomiseerd) cryoablatie tegen RPN: haalbaar, opname 1 tegen 2 dagen (p=0,019), geen oncologische eindpunten; nuanceert "gerandomiseerde vergelijkingen ontbreken" in vgl_sam'),
    ('10.3390/cancers15133455', 'afgewezen', 'verkeerde populatie: metastase-gerichte behandeling bij gemetastaseerd RCC, vooral SBRT (424 patiënten), slechts 4 kleine thermische-ablatiestudies; geen primaire tumor'),
    ('10.3389/fonc.2023.1202587', 'gezien_archief', 'dubbel: staat al in core (Wen et al., Front Oncol 2023, PMC10331136)'),
    ('10.3389/fonc.2023.1105877', 'afgewezen', 'zwak bewijs: meta-analyse RFA tegen PN (11 studies, 2958) met Jadad-score voor cohortstudies, overwegend Chinese databanken, implausibele conclusie (betere OS en RFS na RFA) zonder effectmaten in het abstract'),
    ('10.1089/end.2023.0342', 'gezien_archief', 'dubbel: staat al in latest en results (Wu et al., J Endourol 2023, pubmed 37819699)'),
    ('10.1007/s00330-023-09779-7', 'gezien_archief', 'RFA (111) tegen PN (180), twee centra, zonder correctie voor verschillen (RFA-patiënten ouder, vaker ASA ≥3 en solitaire nier) en zonder non-inferioriteitsmarge; mag volgens de regels niet als vergelijking op de pagina; gecorrigeerde studies staan er al'),
    ('10.23736/s2724-6051.22.05036-4', 'gezien_archief', 'netwerk-meta-analyse thermische ablatie tegen AS, indirect via PN (33 studies): hogere CSS en OS na ablatie, maar selectie (AS bij oudere, zwakkere patiënten) niet te scheiden van effect; geen kaartwaardige claim'),
]

# bestaande publicaties op rcc-ablatie zonder (handmatige) populatie, nagekeken in de abstracts
POP_BESTAAND = {
    'europeanurology.com/article/s0302-2838(19)30340-9/abstract': {'gmax': 7.0, 'bewijs': ['A total of 1798 patients with primary cT1N0M0 renal masses treated between 2000 and 2011 at Mayo Clinic were identified.']},
    'pubmed.ncbi.nlm.nih.gov/34958968': {'gmax': 7.0, 'bewijs': ['compare oncological outcomes in patients undergoing ablative therapies (AT) or partial nephrectomy (PN) for T1a or T1b SRM']},
    'link.springer.com/article/10.1007/s11701-024-02052-z': {'gmax': 7.0, 'bewijs': ['in patients diagnosed with cT1 renal tumors']},
    'pubmed.ncbi.nlm.nih.gov/39078530': {'gmax': 7.0, 'bewijs': ['among individuals diagnosed with cT1 renal tumors']},
    'pmc.ncbi.nlm.nih.gov/articles/pmc2704569': {'geen': True},
    'pmc.ncbi.nlm.nih.gov/articles/pmc10331136': {'geen': True},
    'doi.org/10.1016/j.jvir.2026.108782': {'gmax': 4.0, 'gmed': 2.1, 'bewijs': ['for cT1a RCCs were retrospectively reviewed', 'Median tumor size was 2.1 cm (interquartile range [IQR], 1.6-2.7 cm)']},
    'doi.org/10.1007/s11701-026-03442-1': {'geen': True},
    'sciencedirect.com/science/article/abs/pii/s0090429525007460': {'geen': True},
    'sciencedirect.com/science/article/abs/pii/s1051044318317822': {'gmax': 4.0, 'gmed': 2.4, 'bewijs': ['A total of 297 T1aN0M0 biopsy-proven RCCs measuring 1.2-3.9 cm', 'Mean tumor size was 2.4 cm']},
    'link.springer.com/article/10.1186/s13014-024-02413-w': {'gmed': 4.5, 'bewijs': ['tumor size of 4.5 cm (IQR 3.9-5.8)']},
    'doi.org/10.3390/diagnostics13193059': {'gmax': 7.0, 'bewijs': ['Eighty-two patients with 80 T1a tumors and 10 T1b tumors treated with thermal ablation from 2015 through 2020 were included.']},
    'link.springer.com/article/10.1007/s44343-026-00049-z': {'gmed': 2.83, 'bewijs': ['Mean tumour size was 2.83 cm (SD 1.39)']},
    'pubmed.ncbi.nlm.nih.gov/37819699': {'geen': True},
    'pubmed.ncbi.nlm.nih.gov/35842025': {'gmax': 7.0, 'bewijs': ['Patients treated for cT1 RCC between 2019 and 2021 were prospectively and consecutively enrolled.']},
    'doi.org/10.1007/s00330-022-09211-6': {'gmax': 4.0, 'bewijs': ['To perform a cost-effectiveness analysis of PN and PCA for patients with cT1a RCC.']},
    'link.springer.com/article/10.1007/s00270-026-04482-8': {'geen': True},
    'doi.org/10.1007/s00270-025-04224-2': {'gmax': 7.0, 'bewijs': ['following patients with RCC stage T1 treated with either PCA or RAPN']},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(2022, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, ((it.get('titel') or '').rstrip('.'), it.get('pmid')))
    return t


def vervang_eenmaal(tekst, oud, nieuw, wat):
    if nieuw in tekst:
        return tekst, False
    if tekst.count(oud) != 1:
        sys.exit(f'ANKER NIET EENDUIDIG: {wat}: {oud[:70]}')
    return tekst.replace(oud, nieuw), True


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    # publicaties
    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        key = norm(url)
        if key not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                lst = c[taal]['latest']
                rij = [p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']]
                idx = [i for i, r in enumerate(lst) if norm(r[2]) == ANKER_LATEST]
                if not idx:
                    sys.exit(f'ANKER NIET GEVONDEN: latest/{taal}: {ANKER_LATEST}')
                lst.insert(idx[0] + 1, rij)
            wijz.append(f"pub {p['doi']}")
        if p['vgl_nl']:
            for taal in ('nl', 'en'):
                vr = c[taal].setdefault('vgl_res', {})
                if key not in vr:
                    vr[key] = p['vgl_' + taal]

    # 1. vgl_sam
    for taal in ('nl', 'en'):
        s = c[taal]['vgl_sam']['ablatie|chirurgie']
        gewijzigd = False
        for oud, nieuw in VGL_SAM[taal]:
            s, g = vervang_eenmaal(s, oud, nieuw, f'vgl_sam/{taal}')
            gewijzigd = gewijzigd or g
        c[taal]['vgl_sam']['ablatie|chirurgie'] = s
        if gewijzigd:
            wijz.append(f'vgl_sam ablatie|chirurgie/{taal}')

    # 2. sterk
    for taal in ('nl', 'en'):
        pnt = c[taal]['sterk']['punten']
        oud, nieuw = STERK[taal]
        idx = [i for i, x in enumerate(pnt) if x.startswith(oud.split(':')[0])]
        if not idx:
            sys.exit(f'ANKER NIET GEVONDEN: sterk/{taal}')
        s, g = vervang_eenmaal(pnt[idx[0]], oud, nieuw, f'sterk/{taal}')
        pnt[idx[0]] = s
        bron = STERK_BRON if taal == 'nl' else STERK_BRON_EN
        br = c[taal]['sterk'].setdefault('bronnen', [])
        if not any(b.get('u') == bron['u'] for b in br):
            br.insert(0, bron)
        if g:
            wijz.append(f'sterk/{taal}')

    # 3. results
    anker_nl, anker_en, tnl, ten = RESULTS_NIEUW
    for taal, anker, tekst in (('nl', anker_nl, tnl), ('en', anker_en, ten)):
        lst = c[taal]['results']
        if tekst in lst:
            continue
        idx = [i for i, x in enumerate(lst) if x.startswith(anker)]
        if not idx:
            sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
        lst.insert(idx[0] + 1, tekst)
        wijz.append(f'results/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, besluit, reden in BESLUITEN:
        if doi.lower() in al:
            continue
        titel, pmid = titels.get(doi.lower(), ('', None))
        rec = {'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': KAART,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            rec['pmid'] = str(pmid)
        g.append(rec)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
