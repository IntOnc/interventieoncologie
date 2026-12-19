#!/usr/bin/env python3
# Archiefronde 2026-12-19, run 4, werker 3. Opdracht: kaart bc-cryo, daarna rcc-ablatie tot 40 items.
# bc-cryo had bij de start geen open niveau-A-items meer (alle 124 staan al in gezien.json), dus alles hieronder
# betreft rcc-ablatie: de eerste open niveau-A-items van 2022 tot 2018, nieuwste eerst.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (geen volledige teksten in data/archief/volledig/ voor deze items).
#
# Open gelaten (horen bij een andere kaart die ze ook als kandidaat heeft, niet in gezien.json gezet):
#   10.1016/s2468-1253(22)00339-9  START-FIT, TACE plus SBRT plus avelumab bij HCC (hcc-tace)
#   10.2147/cmar.s287473           review thermale ablatie papillair microcarcinoom schildklier (thyroid-ablatie)
#   10.1002/14651858.cd009058.pub3 Cochrane cryotherapie bij levermetastasen (hcc-ablatie)
#   10.1007/s11604-019-00843-1     ablatiemarge RFA bij HCC met SPIO-MRI (hcc-ablatie)
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'rcc-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


ANKER_LATEST = 'doi.org/10.1016/j.euros.2022.09.013'   # Junker 2022; nieuwe (oudere) rijen komen direct daarna

# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(doi='10.1016/j.euo.2020.02.001', sk=202001, auteur='Abu-Ghanem et al.', vs=['ablatie', 'chirurgie'],
         titel='Limitations of Available Studies Prevent Reliable Comparison Between Tumour Ablation and Partial Nephrectomy for Patients with Localised Renal Masses: A Systematic Review from the European Association of Urology Renal Cell Cancer Guideline Panel',
         tijdschrift='European Urology Oncology', jaar=2020,
         score={'d': 'meta', 'n': 16780, 'cmp': 1},
         nl='<b>Opzet:</b> protocolgestuurde systematische review van het EAU-richtlijnpanel niercelcarcinoom (PRISMA): alle vergelijkende studies van thermale ablatie tegen partiële nefrectomie bij T1N0M0-niertumoren, gepubliceerd van 2000 tot 2019, plus een AMSTAR-beoordeling van 11 eerdere systematische reviews. <b>Resultaten:</b> 26 niet-gerandomiseerde vergelijkende studies, alle met een hoog of onzeker risico op bias, overwegend retrospectief met slecht gematchte controles en korte follow-up; ablatie was in de beperkte gegevens veilig, maar de oncologische langetermijneffectiviteit tegenover partiële nefrectomie bleef onzeker. Op 2 na kregen alle eerdere reviews het oordeel kritiek laag. <b>Betekenis:</b> het panel concludeert dat ablatie voorzichtig als alternatief voor partiële nefrectomie kan worden overwogen, met zorgvuldige voorlichting over de onzekerheden; dit is de onderbouwing van de zwakke EAU-aanbeveling.',
         en='<b>Design:</b> protocol-driven systematic review by the EAU renal cell carcinoma guideline panel (PRISMA): all comparative studies of thermal ablation versus partial nephrectomy for T1N0M0 renal masses published from 2000 to 2019, plus an AMSTAR assessment of 11 earlier systematic reviews. <b>Results:</b> 26 non-randomised comparative studies, all at high or uncertain risk of bias, mostly retrospective with poorly matched controls and short follow-up; in the limited data ablation was safe, but its long-term oncological effectiveness compared with partial nephrectomy remained uncertain. All but 2 earlier reviews were rated critically low. <b>Meaning:</b> the panel concludes that ablation may be cautiously considered as an alternative to partial nephrectomy, with careful counselling about the uncertainties; this underpins the weak EAU recommendation.',
         vgl_nl='EAU-richtlijnpanel, 26 niet-gerandomiseerde vergelijkende studies (2000 tot 2019): alle met hoog of onzeker risico op bias; ablatie veilig, oncologische langetermijneffectiviteit tegenover partiële nefrectomie onzeker.',
         vgl_en='EAU guideline panel, 26 non-randomised comparative studies (2000 to 2019): all at high or uncertain risk of bias; ablation safe, long-term oncological effectiveness versus partial nephrectomy uncertain.',
         pop={'gmax': 7.0, 'bewijs': ['thermal ablation (TA) compared with partial nephrectomy (PN) for T1N0M0 renal masses'], 'door': DOOR}),
    dict(doi='10.1148/radiol.2020190919', sk=202001, auteur='Yu et al.', vs=['ablatie', 'chirurgie'],
         titel='Percutaneous Microwave Ablation versus Laparoscopic Partial Nephrectomy for cT1a Renal Cell Carcinoma: A Propensity-matched Cohort Study of 1955 Patients',
         tijdschrift='Radiology', jaar=2020,
         score={'d': 'retro', 'n': 1955, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> retrospectieve Chinese studie (2006 tot 2017) van 1955 patiënten met cT1a-niercelcarcinoom: 185 percutane microwave-ablaties (MWA) tegen 1770 laparoscopische partiële nefrectomieën, propensity-gematcht, met competing-risks-modellen; mediane follow-up 40,6 maanden. <b>Resultaten:</b> na matching geen verschil in lokale tumorprogressie (3,2% versus 0,5%, p=0,10), kankerspecifieke overleving (p=0,24) of metastasen op afstand (4,3% versus 4,3%), maar een slechtere totale overleving (HR 2,4; 95% BI 1,0 tot 5,7; p=0,049) en ziektevrije overleving (82,9% versus 91,4%, p=0,003) na MWA. MWA gaf een kleinere eGFR-daling bij ontslag (6,2% versus 16,4%), kortere opname (5,1 versus 6,9 dagen), lagere kosten (3150 versus 6045 dollar) en minder koorts (16,2% versus 73,0%; alle p<0,001). <b>Betekenis:</b> de MWA-patiënten waren vóór matching veel ouder (gemiddeld 63,2 tegen 50,9 jaar); de slechtere totale overleving kan deels selectie weerspiegelen. Eén expertcentrum.',
         en='<b>Design:</b> retrospective Chinese study (2006 to 2017) of 1955 patients with cT1a renal cell carcinoma: 185 percutaneous microwave ablations (MWA) versus 1770 laparoscopic partial nephrectomies, propensity-matched, with competing-risks models; median follow-up 40.6 months. <b>Results:</b> after matching no difference in local tumour progression (3.2% versus 0.5%, p=0.10), cancer-specific survival (p=0.24) or distant metastases (4.3% versus 4.3%), but worse overall survival (HR 2.4; 95% CI 1.0 to 5.7; p=0.049) and disease-free survival (82.9% versus 91.4%, p=0.003) after MWA. MWA gave a smaller eGFR decline at discharge (6.2% versus 16.4%), shorter stay (5.1 versus 6.9 days), lower cost (3150 versus 6045 dollars) and less fever (16.2% versus 73.0%; all p<0.001). <b>Meaning:</b> MWA patients were much older before matching (mean 63.2 versus 50.9 years); the worse overall survival may partly reflect selection. Single expert centre.',
         vgl_nl='cT1a, MWA tegen laparoscopische partiële nefrectomie (185 tegen 1770, gematcht): <span class="irplus">eGFR-daling 6,2% versus 16,4%</span>, geen verschil in lokale tumorprogressie (3,2% versus 0,5%, p=0,10) of kankerspecifieke overleving; ziektevrije overleving 82,9% versus 91,4% (p=0,003) en slechtere totale overleving (HR 2,4; p=0,049).',
         vgl_en='cT1a, MWA versus laparoscopic partial nephrectomy (185 versus 1770, matched): <span class="irplus">eGFR decline 6.2% versus 16.4%</span>, no difference in local tumour progression (3.2% versus 0.5%, p=0.10) or cancer-specific survival; disease-free survival 82.9% versus 91.4% (p=0.003) and worse overall survival (HR 2.4; p=0.049).',
         pop={'gmax': 4.0, 'bewijs': ['To compare the long-term results of percutaneous MWA and LPN in the treatment of cT1a RCC.'], 'door': DOOR}),
    dict(doi='10.1016/j.jvir.2019.11.009', sk=202001, auteur='Uhlig et al.', vs=['ablatie', 'radiotherapie'],
         titel='Stereotactic Body Radiotherapy for Stage I Renal Cell Carcinoma: National Treatment Trends and Outcomes Compared to Partial Nephrectomy and Thermal Ablation',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2020,
         score={'d': 'retro', 'n': 91965, 'mc': 1, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> Amerikaanse National Cancer Database (2004 tot 2015): histologisch bewezen niercelcarcinoom stadium I behandeld met SBRT (174), partiële nefrectomie (82.913), cryoablatie (5446) of RFA/microwave (3432); propensity-gematcht cohort van 636 patiënten; eindpunt totale overleving. <b>Resultaten:</b> na matching was de totale overleving na SBRT lager dan na cryoablatie (HR 0,40; 95% BI 0,26 tot 0,60) en na RFA/microwave (HR 0,46; 95% BI 0,31 tot 0,67), beide p<0,001. Tegenover partiële nefrectomie was er geen significant verschil voor cryoablatie (HR 1,35; p=0,258) of RFA/microwave (p=0,079). <b>Betekenis:</b> alleen totale overleving, zonder lokale controle of nierfunctie; de SBRT-groep was klein en behandeld vóór de huidige prospectieve schema\'s (FASTRACK II), dus het verschil kan selectie en tijdperk weerspiegelen.',
         en='<b>Design:</b> US National Cancer Database (2004 to 2015): histologically proven stage I renal cell carcinoma treated with SBRT (174), partial nephrectomy (82,913), cryoablation (5446) or RFA/microwave (3432); propensity-matched cohort of 636 patients; endpoint overall survival. <b>Results:</b> after matching, overall survival after SBRT was lower than after cryoablation (HR 0.40; 95% CI 0.26 to 0.60) and after RFA/microwave (HR 0.46; 95% CI 0.31 to 0.67), both p<0.001. Versus partial nephrectomy there was no significant difference for cryoablation (HR 1.35; p=0.258) or RFA/microwave (p=0.079). <b>Meaning:</b> overall survival only, without local control or renal function; the SBRT group was small and treated before the current prospective schedules (FASTRACK II), so the difference may reflect selection and era.',
         vgl_nl='Nationale database, gematcht (636 patiënten, 174 SBRT): <span class="irplus">betere totale overleving na cryoablatie (HR 0,40) en RFA/microwave (HR 0,46) dan na SBRT</span>; alleen totale overleving, SBRT uit 2004 tot 2015.',
         vgl_en='National database, matched (636 patients, 174 SBRT): <span class="irplus">better overall survival after cryoablation (HR 0.40) and RFA/microwave (HR 0.46) than after SBRT</span>; overall survival only, SBRT from 2004 to 2015.',
         pop={'gmax': 7.0, 'bewijs': ['histopathologically proven stage I RCC treated with PN, cryoablation, radiofrequency (RF) or microwave (MW) ablation, or SBRT'], 'door': DOOR}),
    dict(doi='10.1016/j.canep.2019.02.016', sk=201901, auteur='Liao et al.', vs=['ablatie', 'chirurgie'],
         titel='Partial nephrectomy vs cryoablation for T1a renal cell carcinoma: A comparison of survival benefit stratified by tumour size',
         tijdschrift='Cancer Epidemiology', jaar=2019,
         score={'d': 'retro', 'n': 18512, 'mc': 1, 'cmp': 1},
         nl='<b>Opzet:</b> SEER-database (2004 tot 2014): histologisch bewezen T1aN0M0-niercelcarcinoom behandeld met partiële nefrectomie (17.644) of cryoablatie (868), propensity-gematcht en uitgesplitst naar tumorgrootte (kleiner dan 2 cm, 2 tot 3 cm, 3 tot 4 cm). <b>Resultaten:</b> bij ≤2 cm geen verschil in kankerspecifieke sterfte (HR 1,41; p=0,65) of totale sterfte (HR 0,97; p=0,93). Bij 2 tot 3 cm gelijke kankerspecifieke sterfte (HR 1,64; p=0,28) maar hogere totale sterfte na cryoablatie (HR 2,05; p<0,001). Bij 3 tot 4 cm hogere kankerspecifieke sterfte (HR 3,76; 95% BI 1,62 tot 8,69; p=0,002) en totale sterfte (HR 2,17; p<0,001) na cryoablatie. <b>Betekenis:</b> wijst erop dat cryoablatie onder 2 cm gelijkwaardig is en boven 3 cm achterblijft; registergegevens zonder recidiefgegevens, en de hogere totale sterfte bij 2 tot 3 cm wijst op restconfounding.',
         en='<b>Design:</b> SEER database (2004 to 2014): histologically confirmed T1aN0M0 renal cell carcinoma treated with partial nephrectomy (17,644) or cryoablation (868), propensity-matched and stratified by tumour size (under 2 cm, 2 to 3 cm, 3 to 4 cm). <b>Results:</b> at ≤2 cm no difference in cancer-specific mortality (HR 1.41; p=0.65) or overall mortality (HR 0.97; p=0.93). At 2 to 3 cm similar cancer-specific mortality (HR 1.64; p=0.28) but higher overall mortality after cryoablation (HR 2.05; p<0.001). At 3 to 4 cm higher cancer-specific mortality (HR 3.76; 95% CI 1.62 to 8.69; p=0.002) and overall mortality (HR 2.17; p<0.001) after cryoablation. <b>Meaning:</b> suggests that cryoablation is equivalent below 2 cm and falls behind above 3 cm; registry data without recurrence data, and the higher overall mortality at 2 to 3 cm points to residual confounding.',
         vgl_nl='T1a per grootte, cryoablatie tegen partiële nefrectomie (gematcht): <span class="irplus">≤2 cm gelijke kankerspecifieke sterfte (HR 1,41; p=0,65)</span>; 3 tot 4 cm hogere kankerspecifieke sterfte na cryoablatie (HR 3,76; p=0,002).',
         vgl_en='T1a by size, cryoablation versus partial nephrectomy (matched): <span class="irplus">≤2 cm equal cancer-specific mortality (HR 1.41; p=0.65)</span>; 3 to 4 cm higher cancer-specific mortality after cryoablation (HR 3.76; p=0.002).',
         pop={'gmax': 4.0, 'bewijs': ['we identified histologically confirmed T1aN0M0 RCC treated with PN (n = 17644) or CA (n = 868)'], 'door': DOOR}),
    dict(doi='10.1097/ju.0000000000000460', sk=201901, auteur='Pecoraro et al.', vs=['ablatie', 'chirurgie'],
         titel='Cryoablation Predisposes to Higher Cancer Specific Mortality Relative to Partial Nephrectomy in Patients with Nonmetastatic pT1b Kidney Cancer',
         tijdschrift='The Journal of Urology', jaar=2019,
         score={'d': 'retro', 'n': 5763, 'mc': 1, 'cmp': 1},
         nl='<b>Opzet:</b> SEER-database (2004 tot 2015): 5763 patiënten met een niet-gemetastaseerd T1b-niercelcarcinoom, 242 met cryoablatie en 5521 met partiële nefrectomie, 1:2 propensity-gematcht, met competing-risks-analyse; mediane follow-up 38 maanden. <b>Resultaten:</b> de cryoablatiepatiënten waren ouder, met kleinere tumoren en vaker een niet-geclassificeerd type van lage of onbekende graad. Na matching was de 5-jaars kankerspecifieke sterfte 2,5 keer zo hoog na cryoablatie (p=0,03), bij vergelijkbare sterfte door andere oorzaken (HR 1,45; p=0,12). <b>Betekenis:</b> belangrijke ongunstige uitkomst bij T1b; registergegevens zonder recidief- of metastasegegevens. De auteurs zien het als contra-indicatie voor cryoablatie bij T1b buiten studieverband.',
         en='<b>Design:</b> SEER database (2004 to 2015): 5763 patients with non-metastatic T1b renal cell carcinoma, 242 with cryoablation and 5521 with partial nephrectomy, 1:2 propensity-matched, with competing-risks analysis; median follow-up 38 months. <b>Results:</b> cryoablation patients were older, with smaller tumours and more often unclassified histology of low or unknown grade. After matching, 5-year cancer-specific mortality was 2.5-fold higher after cryoablation (p=0.03), with similar other-cause mortality (HR 1.45; p=0.12). <b>Meaning:</b> important unfavourable finding in T1b; registry data without recurrence or metastasis data. The authors regard it as a contraindication to cryoablation in T1b outside trials.',
         vgl_nl='T1b, cryoablatie tegen partiële nefrectomie (242 tegen 5521, gematcht): 5-jaars kankerspecifieke sterfte 2,5 keer zo hoog na cryoablatie (p=0,03); sterfte door andere oorzaken gelijk (HR 1,45; p=0,12); geen recidiefgegevens.',
         vgl_en='T1b, cryoablation versus partial nephrectomy (242 versus 5521, matched): 5-year cancer-specific mortality 2.5-fold higher after cryoablation (p=0.03); other-cause mortality similar (HR 1.45; p=0.12); no recurrence data.',
         pop={'gmin': 4.0, 'gmax': 7.0, 'bewijs': ['we identified 5,763 patients with a T1b tumor treated with cryoablation or partial nephrectomy'], 'door': DOOR}),
    dict(doi='10.1016/j.jvir.2017.08.013', sk=201801, auteur='Rivero et al.', vs=['ablatie', 'chirurgie'],
         titel='Partial Nephrectomy versus Thermal Ablation for Clinical Stage T1 Renal Masses: Systematic Review and Meta-Analysis of More than 3,900 Patients',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2018,
         score={'d': 'meta', 'n': 3974, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> systematische review en meta-analyse (literatuur van 2000 tot 2016) van 15 studies met 3974 patiënten met een T1-niertumor: 1455 thermale ablaties (cryoablatie of RFA) tegen 2519 partiële nefrectomieën. <b>Resultaten:</b> hogere totale sterfte (HR 2,11; 95% BI 1,54 tot 2,87) en kankerspecifieke sterfte (HR 3,84; 95% BI 1,66 tot 8,88) na ablatie; geen significant verschil in lokaal recidief (HR 1,32; p=0,22) of metastasen (HR 1,83; p=0,23). Minder complicaties na ablatie (13% versus 17,6%; OR 0,49) en een kleinere eGFR-daling (4,47 versus 13,09 ml/min/1,73 m2). <b>Betekenis:</b> gepoolde observationele studies met oudere en ziekere ablatiepatiënten; de hogere sterfte kan selectie weerspiegelen. Recentere meta-analyses op deze pagina vonden geen verschil in kankerspecifieke overleving.',
         en='<b>Design:</b> systematic review and meta-analysis (literature from 2000 to 2016) of 15 studies with 3974 patients with a T1 renal mass: 1455 thermal ablations (cryoablation or RFA) versus 2519 partial nephrectomies. <b>Results:</b> higher all-cause mortality (HR 2.11; 95% CI 1.54 to 2.87) and cancer-specific mortality (HR 3.84; 95% CI 1.66 to 8.88) after ablation; no significant difference in local recurrence (HR 1.32; p=0.22) or metastases (HR 1.83; p=0.23). Fewer complications after ablation (13% versus 17.6%; OR 0.49) and a smaller eGFR decline (4.47 versus 13.09 ml/min/1.73 m2). <b>Meaning:</b> pooled observational studies with older and sicker ablation patients; the higher mortality may reflect selection. More recent meta-analyses on this page found no difference in cancer-specific survival.',
         vgl_nl='15 studies (3974 patiënten, tot 2016): hogere kankerspecifieke sterfte na ablatie (HR 3,84) en totale sterfte (HR 2,11); geen verschil in lokaal recidief (HR 1,32; p=0,22); <span class="irplus">minder complicaties (13% versus 17,6%)</span> en kleinere eGFR-daling.',
         vgl_en='15 studies (3974 patients, to 2016): higher cancer-specific mortality after ablation (HR 3.84) and all-cause mortality (HR 2.11); no difference in local recurrence (HR 1.32; p=0.22); <span class="irplus">fewer complications (13% versus 17.6%)</span> and smaller eGFR decline.',
         pop={'gmax': 7.0, 'bewijs': ['to compare percutaneous thermal ablation versus partial nephrectomy (PN) for stage T1 renal tumors'], 'door': DOOR}),
]

AFKORTINGEN = {
    'European Urology Oncology': 'Eur Urol Oncol',
    'Cancer Epidemiology': 'Cancer Epidemiol',
}

# ---------------------------------------------------------------- tekstwijzigingen (6)
# 1 tot 4: vgl_sam ablatie|chirurgie (EAU-review, Rivero, Yu, Pecoraro)
VGL_CHIR = {
    'nl': [
        ('heeft geen oncologische eindpunten (Neves et al., Eur Urol 2023).',
         'heeft geen oncologische eindpunten (Neves et al., Eur Urol 2023). Het EAU-richtlijnpanel beoordeelde alle 26 niet-gerandomiseerde vergelijkende studies (2000 tot 2019) als studies met een hoog of onzeker risico op bias en noemt de oncologische langetermijneffectiviteit tegenover partiële nefrectomie onzeker (Abu-Ghanem et al., Eur Urol Oncol 2020).'),
        ('in Zorzi et al. (2026).',
         'in Zorzi et al. (2026). Een oudere meta-analyse (15 studies, 3974 patiënten, literatuur tot 2016) vond wel een hogere kankerspecifieke sterfte na ablatie (HR 3,84) en totale sterfte (HR 2,11), zonder verschil in lokaal recidief (HR 1,32) en met minder complicaties (13% versus 17,6%) (Rivero et al., JVIR 2018).'),
        ('mediane follow-up van 2,0 jaar (Millan et al., J Urol 2022).',
         'mediane follow-up van 2,0 jaar (Millan et al., J Urol 2022). Voor microwave-ablatie gaf een propensity-gematcht Chinees cohort bij cT1a (185 MWA tegen 1770 laparoscopische partiële nefrectomieën, mediane follow-up 40,6 maanden) geen verschil in lokale tumorprogressie (3,2% versus 0,5%, p=0,10) of kankerspecifieke overleving, maar wel een lagere ziektevrije overleving (82,9% versus 91,4%, p=0,003) en totale overleving (HR 2,4; p=0,049) na MWA, bij patiënten die vóór matching gemiddeld 63,2 tegen 50,9 jaar oud waren (Yu et al., Radiology 2020).'),
        ('zonder recidiefgegevens (Tanas et al., CVIR 2026).',
         'zonder recidiefgegevens (Tanas et al., CVIR 2026). In SEER was de 5-jaars kankerspecifieke sterfte bij T1b na matching 2,5 keer zo hoog na cryoablatie als na partiële nefrectomie (242 tegen 5521 patiënten, p=0,03), eveneens zonder recidiefgegevens (Pecoraro et al., J Urol 2019).'),
    ],
    'en': [
        ('has no oncological endpoints (Neves et al., Eur Urol 2023).',
         'has no oncological endpoints (Neves et al., Eur Urol 2023). The EAU guideline panel rated all 26 non-randomised comparative studies (2000 to 2019) as being at high or uncertain risk of bias and considers the long-term oncological effectiveness compared with partial nephrectomy uncertain (Abu-Ghanem et al., Eur Urol Oncol 2020).'),
        ('in Zorzi et al. (2026).',
         'in Zorzi et al. (2026). An older meta-analysis (15 studies, 3974 patients, literature to 2016) did find higher cancer-specific mortality after ablation (HR 3.84) and all-cause mortality (HR 2.11), with no difference in local recurrence (HR 1.32) and fewer complications (13% versus 17.6%) (Rivero et al., JVIR 2018).'),
        ('median follow-up of 2.0 years (Millan et al., J Urol 2022).',
         'median follow-up of 2.0 years (Millan et al., J Urol 2022). For microwave ablation, a propensity-matched Chinese cohort in cT1a (185 MWA versus 1770 laparoscopic partial nephrectomies, median follow-up 40.6 months) showed no difference in local tumour progression (3.2% versus 0.5%, p=0.10) or cancer-specific survival, but lower disease-free survival (82.9% versus 91.4%, p=0.003) and overall survival (HR 2.4; p=0.049) after MWA, in patients whose mean age before matching was 63.2 versus 50.9 years (Yu et al., Radiology 2020).'),
        ('without recurrence data (Tanas et al., CVIR 2026).',
         'without recurrence data (Tanas et al., CVIR 2026). In SEER, 5-year cancer-specific mortality in T1b after matching was 2.5-fold higher after cryoablation than after partial nephrectomy (242 versus 5521 patients, p=0.03), likewise without recurrence data (Pecoraro et al., J Urol 2019).'),
    ],
}

# 5: vgl_sam ablatie|radiotherapie (Uhlig)
VGL_RT = {
    'nl': ('Er is geen gerandomiseerde vergelijking.',
           'Er is geen gerandomiseerde vergelijking. In de Amerikaanse National Cancer Database (2004 tot 2015, propensity-gematcht, 636 patiënten) was de totale overleving na cryoablatie (HR 0,40) en na RFA of microwave (HR 0,46) beter dan na SBRT; het ging om 174 SBRT-patiënten en alleen om totale overleving, zonder lokale controle (Uhlig et al., JVIR 2020).'),
    'en': ('There is no randomised comparison.',
           'There is no randomised comparison. In the US National Cancer Database (2004 to 2015, propensity-matched, 636 patients), overall survival after cryoablation (HR 0.40) and after RFA or microwave (HR 0.46) was better than after SBRT; this concerned 174 SBRT patients and overall survival only, without local control (Uhlig et al., JVIR 2020).'),
}

# 6: lim[0] (Liao)
LIM = {
    'nl': ('hitte-ablatie dan na cryoablatie (Sorce et al., J Urol 2022).',
           'hitte-ablatie dan na cryoablatie (Sorce et al., J Urol 2022). Ook na cryoablatie was de kankerspecifieke sterfte bij 3 tot 4 cm hoger dan na partiële nefrectomie (HR 3,76; p=0,002), bij ≤2 cm niet (HR 1,41; p=0,65) (Liao et al., Cancer Epidemiol 2019).'),
    'en': ('heat-based ablation than after cryoablation (Sorce et al., J Urol 2022).',
           'heat-based ablation than after cryoablation (Sorce et al., J Urol 2022). After cryoablation too, cancer-specific mortality at 3 to 4 cm was higher than after partial nephrectomy (HR 3.76; p=0.002), but not at ≤2 cm (HR 1.41; p=0.65) (Liao et al., Cancer Epidemiol 2019).'),
}

# ---------------------------------------------------------------- gezien.json
GA, AF, OP = 'gezien_archief', 'afgewezen', 'opgenomen'
BESLUITEN = [
    # 2021
    ('10.3390/diagnostics11050759', GA, 'PSM laparoscopische cryoablatie (78) tegen RAPN (86) bij T1 tot T2: kortere operatie en minder bloedverlies; laparoscopisch, geen percutane ablatie, abstract zonder oncologische getallen; percutane vergelijkingen staan beter op de pagina'),
    # 2020
    ('10.21037/tcr.2019.12.73', AF, 'buiten IR: chirurgische tumorenucleatie na laparoscopische MWA tegen laparoscopische partiële nefrectomie (RCT, 90 tegen 93); geen percutane ablatie'),
    ('10.1259/bjr.20200284', GA, 'narratieve review; de pagina heeft al een recenter overzicht (Eur Radiol 2025)'),
    ('10.1080/02656736.2020.1779356', GA, 'Chinese praktijkrichtlijn MWA bij niercelcarcinoom (2020), vooral techniek en standaardisatie; EAU, AUA, NCCN, de Nederlandse richtlijn en IRSA (2026) staan al in de richtlijnen'),
    ('10.1016/j.jvir.2019.11.009', OP, 'NCDB, PSM (636): OS na cryoablatie (HR 0,40) en RFA/MWA (HR 0,46) beter dan na SBRT, geen verschil met PN; enige gematchte vergelijking ablatie tegen SBRT op overleving; alleen OS, SBRT-groep klein (174) en uit 2004 tot 2015. Let op: het abstract geeft bij RF/MW tegen PN een HR (0,64) buiten het eigen interval (0,95 tot 2,55); die HR is niet overgenomen'),
    ('10.1016/j.euo.2020.02.001', OP, 'systematische review EAU-richtlijnpanel: 26 niet-gerandomiseerde vergelijkende studies, alle hoog of onzeker risico op bias; onderbouwing van de zwakke EAU-aanbeveling. Patiëntenaantal staat in het abstract als "167 80" (opgevat als 16780, alleen in de bewijskracht gebruikt)'),
    ('10.23736/s2724-6051.20.03785-6', GA, 'IPTW active surveillance (121) tegen primaire interventie (partiële nefrectomie of ablatie samen) bij 75-plussers: 5-jaars OS 70,0% versus 73,2% (p=0,308); ablatie niet apart, geen ablatie-uitkomst'),
    ('10.1016/j.rcl.2020.06.004', GA, 'narratieve review; de pagina heeft al een recenter overzicht (Eur Radiol 2025)'),
    ('10.1080/02656736.2020.1752944', GA, 'PSM 158 paren MWA tegen nefronsparende chirurgie bij T1a: AKI 17,72% versus 27,85% (p=0,032), behandeling geen onafhankelijke voorspeller (OR 0,598; p=0,178); abstract deels afgekapt; mogelijk zelfde cohort als 10.3389/fonc.2020.01408; AKI-voordeel staat al via Attawettayanon et al. (2023)'),
    ('10.23736/s0393-2249.20.03785-6', AF, 'dubbel: zelfde publicatie als 10.23736/s2724-6051.20.03785-6 (oude DOI-prefix van Minerva)'),
    ('10.1016/j.urolonc.2020.07.020', GA, 'retrospectief, één centrum, 10 patiënten met erfelijke of multifocale niertumoren (57 tumoren, 32 sessies): CSS 100% bij gemiddeld 7,5 jaar follow-up; te klein (n<30)'),
    ('10.1111/bju.15224', GA, 'prospectieve database, 113 MWA-procedures, mediane follow-up 12 maanden: Clavien-Dindo graad IIIb en IV elk 0,9%, 1 lokaal recidief (0,9%); korte follow-up; MWA-uitkomsten staan beter via Wu et al. (2023) en JVIR 2026'),
    ('10.1148/radiol.2020190919', OP, 'PSM MWA (185) tegen LPN (1770) bij cT1a, mediane follow-up 40,6 maanden: geen verschil in LTP of CSS, wel slechtere DFS (82,9% versus 91,4%) en OS (HR 2,4) na MWA, kleinere eGFR-daling; grootste vergelijking MWA tegen PN, ongunstige en gunstige uitkomsten; leeftijdsverschil vóór matching (63,2 tegen 50,9)'),
    ('10.1016/j.urolonc.2020.09.024', GA, 'PSM 90 tegen 90 percutane cryoablatie tegen LPN bij cT1: 5-jaars LRFS 90,2% versus 98,5% (p=0,36), eGFR-behoud 92,8% versus 88,5% (p=0,03); ongelijke follow-up (33 tegen 18 maanden); patroon staat al op de pagina (Millan, Yanagisawa)'),
    ('10.1007/s10147-020-01825-4', GA, 'prospectief, 33 patiënten, biopsie-bewezen ≤4 cm, mediane follow-up 60,1 maanden: geen lokale progressie, 5-jaars CSS 100%; klein; mogelijk zelfde cohort als 10.1016/j.jvir.2017.02.027 en 10.1007/s10147-022-02224-7; prospectieve langetermijnserie staat beter via Radiology 2020 (10 jaar)'),
    ('10.1002/cam4.3433', GA, 'SEER IPTW 4656 lokale ablatie tegen 33.499 PN bij T1N0M0: betere OS na PN (HR 1,56), gelijk bij 85-plussers en kleiner dan 2 cm; abstract deels afgekapt; populatiepatroon staat via Talenfeld et al. (2018) en Liao et al. (opgenomen)'),
    ('10.1016/j.adro.2020.01.002', GA, 'NCDB, SBRT (104) en ablatie elk alleen tegen observatie (ablatie HR 0,36), geen directe vergelijking ablatie tegen SBRT; Uhlig et al. (JVIR 2020, opgenomen) vergelijkt gematcht'),
    # 2019
    ('10.1186/s12894-019-0503-3', GA, 'meta-analyse 7 studies (5809): nefronsparende interventie (PN en ablatie samen) tegen active surveillance; ablatie niet apart'),
    ('10.21037/tau.2019.10.13', GA, 'systematische review RFA tegen PN (11 studies, 2397) zonder gepoolde getallen in het abstract; vervangen door recentere meta-analyses (Chan 2022, Yanagisawa 2022)'),
    ('10.1016/j.ejso.2019.05.010', GA, 'meta-analyse 20 studies (5011) cT1a: meer lokaal recidief (OR 1,88) en lagere OS (HR 1,53), minder complicaties (OR 0,76), CSS gelijk; zelfde patroon als de recentere meta-analyses op de pagina (Chan 2022, Wen 2023, Yanagisawa 2022)'),
    ('10.1080/2090598x.2019.1590516', AF, 'geen getallen: bibliometrische analyse van publicatietrends, geen patiëntuitkomsten'),
    ('10.7150/jca.28881', GA, 'meta-analyse 17 retrospectieve studies cryoablatie tegen PN bij T1 (screening noemde het ten onrechte een meta-analyse van RCT\'s): slechtere oncologische uitkomsten, minder complicaties, beter nierfunctiebehoud; vervangen door Nowak et al. (Cancers 2024, 14 studies, 6487)'),
    ('10.21037/jgo.2019.03.13', AF, 'verkeerde kaart: locoregionale therapie bij levermetastasen van pancreascarcinoom (28 patiënten, retrospectief, één centrum); zwak bewijs'),
    ('10.1016/j.urology.2019.09.024', GA, 'cT1b, 40 MWA tegen 74 PN en 211 RN zonder correctie (MWA-patiënten ouder, meer comorbiditeit): 5-jaars LRFS 94,5% versus 97,9% (p=0,34), opname 1 tegen 4 dagen; kleine MWA-arm; mogelijk zelfde cohort als 10.1016/j.urology.2019.08.022 en 10.1089/end.2020.1078; cT1b staat beter via Klein et al. en Tanas et al.'),
    ('10.1016/j.eururo.2019.04.026', GA, 'dubbel: staat al in core (Andrews et al., Eur Urol 2019, link via europeanurology.com)'),
    ('10.1016/j.canep.2019.02.016', OP, 'SEER PSM cryoablatie (868) tegen PN (17.644) bij T1a per grootte: ≤2 cm gelijke CSM (HR 1,41), 3 tot 4 cm hogere CSM (HR 3,76; p=0,002); onderbouwt de groottegrens ook voor cryoablatie; hogere OM bij 2 tot 3 cm wijst op restconfounding'),
    ('10.1097/ju.0000000000000460', OP, 'SEER PSM cryoablatie (242) tegen PN (5521) bij T1b: 5-jaars CSM 2,5 keer zo hoog (p=0,03); belangrijke ongunstige uitkomst bij T1b, zonder recidiefgegevens'),
    ('10.23736/s0393-2249.19.03496-9', GA, 'SEER PSM lokale ablatie tegen PN bij T1a: hogere 5-jaars CSM (HR 1,9), bij jonger dan 65 niet significant (HR 2,0; p=0,07); zelfde groep en database als Pecoraro et al. (opgenomen) en Sorce et al., overlappend'),
    ('10.1016/j.jvir.2019.01.029', GA, 'NCDB PSM cryoablatie (3936) tegen hitte-ablatie (2322) bij cT1a: langere OS na cryoablatie (HR 1,175; p=0,016), bij ≤2 cm geen verschil; alleen OS; modaliteitsvergelijking staat beter via Sorce et al. (J Urol 2022, CSM) en Huang et al. (Lancet Oncol 2025)'),
    ('10.1055/s-0039-1694714', GA, 'narratieve review; de pagina heeft al een recenter overzicht (Eur Radiol 2025)'),
    ('10.1097/mou.0000000000000559', GA, 'narratieve review (Curr Opin Urol); de pagina heeft al een recenter overzicht (Eur Radiol 2025)'),
    ('10.12998/wjcc.v7.i17.2487', GA, 'systematische review ablatie bij tumoren in een transplantatienier (28 studies, 92 patiënten, vooral casuïstiek); niche'),
    ('10.2147/rru.s174996', AF, 'buiten IR: review nierfunctie na partiële nefrectomie zonder afklemmen'),
    ('10.1016/j.clgc.2019.10.006', GA, 'IPTW, 102 patiënten cT1b, percutane ablatie tegen RAPN: gelijke nierfunctie, kortere LRFS na cryoablatie (HR 4,3; p=0,001); klein; mogelijk zelfde cohort als 10.1016/j.purol.2017.10.006; cT1b staat beter via Klein et al. (UroCCR 80)'),
    ('10.1016/j.ejrad.2019.108750', GA, 'prospectief, 39 patiënten: postablatiesyndroom na cryoablatie, koorts bij 100% (40/40), 94% van de symptomen verdwenen op dag 8; nuttig voor voorlichting maar klein, geen kaartpunt'),
    ('10.1016/j.urolonc.2018.12.016', GA, 'PSM 65 tegen 65 bij 75-plussers, RPN tegen cryoablatie: meer complicaties na RPN (31% versus 9%, p=0,007), hogere RFS na RPN (100% versus 83%, p=0,02), CSS gelijk; patroon staat al op de pagina'),
    ('10.1089/end.2019.0179', GA, 'SEER, ablatie bij T1a groter dan 30 mm tegen ≤30 mm: hogere 5-jaars CSM (HR 2,3); abstract deels afgekapt; groottegrens staat al via Sorce et al. en Liao et al. (opgenomen)'),
    ('10.1097/01.ju.0000578936.90526.de', AF, 'geen getallen: commentaar (Re:) op 10.1016/j.urolonc.2018.12.016, geen abstract'),
    # 2018
    ('10.1016/j.jvir.2017.08.013', OP, 'meta-analyse 15 studies (3974) ablatie tegen PN bij T1: hogere CSM (HR 3,84) en ACM (HR 2,11), geen verschil in LR, minder complicaties; ongunstige uitkomst die afwijkt van de recentere meta-analyses op de pagina, voor het evenwicht opgenomen'),
    ('10.1089/end.2017.0791', GA, 'meta-analyse laparoscopische (788) tegen percutane cryoablatie (687): minder incomplete ablatie na laparoscopie (p=0,0008), wel langere opname en meer Clavien III; laparoscopische route is op de pagina geen vergelijkingsarm'),
]


def vervang_eenmaal(tekst, oud, nieuw, wat):
    if nieuw in tekst:
        return tekst, False
    if tekst.count(oud) != 1:
        sys.exit(f'ANKER NIET EENDUIDIG: {wat}: {oud[:70]}')
    return tekst.replace(oud, nieuw), True


def tijdschriftklasse(d, naam):
    t = d.get('tijdschriften', {})
    for k in ('A', 'B'):
        if naam in t.get(k, []):
            return k
    return 'C'


def main():
    for p in PUBS:
        for taal in ('nl', 'en'):
            for veld in (p[taal], p['vgl_' + taal]):
                if '\u2013' in veld or '\u2014' in veld or '  ' in veld:
                    sys.exit('DASH OF DUBBELE SPATIE: ' + p['doi'])
    for _, _, reden in BESLUITEN:
        if '\u2013' in reden or '\u2014' in reden or '  ' in reden:
            sys.exit('DASH OF DUBBELE SPATIE: ' + reden)

    info = {}
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        info.setdefault((it.get('doi') or '').lower(), it)
    ontbreekt = [b[0] for b in BESLUITEN if b[0] not in info]
    if ontbreekt:
        sys.exit(f'NIET IN OVERZICHT: {ontbreekt}')

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    for p in reversed(PUBS):
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        key = norm(url)
        score = dict(p['score'])
        score.setdefault('t', tijdschriftklasse(d, p['tijdschrift']))
        if key not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                lst = c[taal]['latest']
                idx = [i for i, r in enumerate(lst) if norm(r[2]) == ANKER_LATEST]
                if not idx:
                    sys.exit(f'ANKER NIET GEVONDEN: latest/{taal}: {ANKER_LATEST}')
                lst.insert(idx[0] + 1, [p['titel'], venue, url, p[taal], p['sk'], p['auteur'], score])
            wijz.append(f"pub {p['doi']}")
        for taal in ('nl', 'en'):
            vr = c[taal].setdefault('vgl_res', {})
            if key not in vr:
                vr[key] = p['vgl_' + taal]

    ak = d.setdefault('afkortingen', {})
    for k, v in AFKORTINGEN.items():
        ak.setdefault(k, v)

    for taal in ('nl', 'en'):
        s = c[taal]['vgl_sam']['ablatie|chirurgie']
        for oud, nieuw in VGL_CHIR[taal]:
            s, g = vervang_eenmaal(s, oud, nieuw, f'vgl_sam chirurgie/{taal}')
            if g:
                wijz.append(f'vgl_sam ablatie|chirurgie/{taal}: {oud[:40]}')
        c[taal]['vgl_sam']['ablatie|chirurgie'] = s

        oud, nieuw = VGL_RT[taal]
        s, g = vervang_eenmaal(c[taal]['vgl_sam']['ablatie|radiotherapie'], oud, nieuw, f'vgl_sam rt/{taal}')
        c[taal]['vgl_sam']['ablatie|radiotherapie'] = s
        if g:
            wijz.append(f'vgl_sam ablatie|radiotherapie/{taal}')

        oud, nieuw = LIM[taal]
        s, g = vervang_eenmaal(c[taal]['lim'][0], oud, nieuw, f'lim/{taal}')
        c[taal]['lim'][0] = s
        if g:
            wijz.append(f'lim[0]/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # vergelijkingen-correcties
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']),
                              {'vs': p['vs'], 'reden': f"{p['vs'][0]} tegenover {p['vs'][1]}", 'door': DOOR})
    json.dump(vc, open('pipeline/vergelijkingen-correcties.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    alp = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for doi, besluit, reden in BESLUITEN:
        it = info[doi]
        if doi in al or (it.get('pmid') and str(it['pmid']) in alp):
            continue
        kaart = None if reden.startswith(('buiten IR', 'verkeerde kaart')) else KAART
        rec = {'doi': doi, 'titel': (it.get('titel') or '').rstrip('.'), 'datum': DATUM, 'kaart': kaart,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        g.append(rec)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    from collections import Counter
    print('besluiten:', len(BESLUITEN), dict(Counter(b[1] for b in BESLUITEN)), 'nieuw in gezien:', nieuw)
    print('wijzigingen:', len(wijz))
    for w in wijz:
        print(' ', w)


if __name__ == '__main__':
    main()
