#!/usr/bin/env python3
# Kaartenronde 2026-12-25 (zuinig), pagina hcc-tare (radio-embolisatie bij HCC).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
# Zet NIET 'bijgewerkt', nagelopen.json of status.json: dat doet de hoofdronde.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - Tran et al., Ann Surg 2026 (10.1097/sla.0000000000007221; data/bronnen/nieuw.json): 7398, 41,2% / 36,4% / 24,0%, aOR 1,89.
# - Sanai et al., Sci Rep 2026 (10.1038/s41598-026-54466-4; nieuw.json): 135/177, OR 2,20 voor TARE, 41,0 / 14,0 maanden.
# - Zamani et al., ESMO Gastrointest Oncol 2026 (10.1016/j.esmogo.2026.100309; nieuw.json): 171, 98% (163/166), 71% (118/166).
# - Kim et al., J Nucl Med 2022 (10.2967/jnumed.121.263147; data/archief/screening/2022.json): 557 (500/57), HR 0,98.
# - Kim et al., JVIR 2025 (10.1016/j.jvir.2025.08.028; screening/2025.json): 87,7% (50/57) tegen 89,2% (99/111).
# - Gabr et al., Eur J Nucl Med Mol Imaging 2021 (10.1007/s00259-020-04976-8; abstracts.json): 45, 67%, 24 van 28 (86%).
# - Vilgrain et al. (SARAH), Lancet Oncol 2017 (abstracts.json): samenvatting herschreven met getallen uit het abstract.
import json, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-25'
K = 'hcc-tare'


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


def vervang_in(obj, sleutel, oud, nieuw_):
    """Vervang een deelstring in obj[sleutel]; idempotent als de nieuwe tekst er al staat."""
    s = obj.get(sleutel) or ''
    if nieuw_ and nieuw_ in s and (oud not in s or oud in nieuw_):
        return True
    if oud in s:
        obj[sleutel] = s.replace(oud, nieuw_, 1)
        return True
    print('NIET GEVONDEN:', sleutel, str(oud)[:90])
    return False


def rij(taal, lijst, url):
    for r in taal[lijst]:
        if norm(r[2]) == norm(url):
            return r
    print('NIET GEVONDEN (rij):', lijst, url)
    return None


def vervang_samenvatting(r, oud, nieuw_):
    if r is None:
        return
    if not nieuw_ and oud not in r[3]:
        return  # al verwijderd
    if nieuw_ and nieuw_ in r[3] and (oud not in r[3] or oud in nieuw_):
        return
    if oud in r[3]:
        r[3] = r[3].replace(oud, nieuw_, 1)
    else:
        print('NIET GEVONDEN (samenvatting):', r[2], oud[:70])


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    print('NIET GEVONDEN (groep):', gid)
    return None


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
TRAN = 'https://doi.org/10.1097/sla.0000000000007221'
SANAI = 'https://doi.org/10.1038/s41598-026-54466-4'
ZAMANI = 'https://doi.org/10.1016/j.esmogo.2026.100309'
KIMJ = 'https://doi.org/10.2967/jnumed.121.263147'
KIMHC = 'https://doi.org/10.1016/j.jvir.2025.08.028'
GABR = 'https://doi.org/10.1007/s00259-020-04976-8'
nieuw = [
    (
        ["Liver Transplantation for Hepatocellular Carcinoma: Prognostic Impact of Complete Pathologic Response and Influence of Treatment Modality-A US National Database Study",
         "Annals of Surgery · 2026", TRAN,
         "<b>Opzet:</b> retrospectieve analyse van de Amerikaanse UNOS-database (2012 tot 2024) bij 7398 ontvangers van een levertransplantatie voor HCC: complete pathologische respons (geen vitale tumor in het explantaat) per soort locoregionale voorbehandeling, multivariabel gecorrigeerd en met Fine-Gray-analyse. <b>Resultaten:</b> complete pathologische respons bij 2167 patiënten (29,3%), vaker na Y-90 (41,2%) en ablatie (36,4%) dan na TACE (24,0%; p<0,001); na correctie Y-90 aOR 1,89 (95% BI 1,46 tot 2,05) en ablatie aOR 1,23 (95% BI 1,08 tot 1,39). Beeldvorming overschatte de respons in 42,6% (κ=0,17). Complete respons ging samen met een betere 5-jaarsoverleving (86,6% tegen 77,4%) en recidiefvrije overleving (76,9% tegen 63,1%; p<0,001). <b>Kanttekening:</b> registeronderzoek zonder randomisatie; volledige necrose is een surrogaateindpunt en de keuze van de voorbehandeling kan door selectie zijn bepaald.",
         202610, "Tran et al.", {"d": "retro", "n": 7398, "mc": 1, "cmp": 1, "t": "A"}],
        ["Liver Transplantation for Hepatocellular Carcinoma: Prognostic Impact of Complete Pathologic Response and Influence of Treatment Modality-A US National Database Study",
         "Annals of Surgery · 2026", TRAN,
         "<b>Design:</b> retrospective analysis of the US UNOS database (2012 to 2024) of 7398 liver transplant recipients with HCC: complete pathologic response (no viable tumour on explant) by type of locoregional pretreatment, multivariable-adjusted and with Fine-Gray analysis. <b>Results:</b> complete pathologic response in 2167 patients (29.3%), more often after Y-90 (41.2%) and ablation (36.4%) than after TACE (24.0%; p<0.001); after adjustment Y-90 aOR 1.89 (95% CI 1.46 to 2.05) and ablation aOR 1.23 (95% CI 1.08 to 1.39). Imaging overestimated response in 42.6% (κ=0.17). Complete response was associated with better 5-year overall survival (86.6% versus 77.4%) and recurrence-free survival (76.9% versus 63.1%; p<0.001). <b>Caveat:</b> registry study without randomisation; complete necrosis is a surrogate endpoint and the choice of pretreatment may reflect selection.",
         202610, "Tran et al.", {"d": "retro", "n": 7398, "mc": 1, "cmp": 1, "t": "A"}],
    ),
    (
        ["Predictors and outcomes of hepatic decompensation following transarterial locoregional therapy in hepatocellular carcinoma",
         "Scientific Reports · 2026", SANAI,
         "<b>Opzet:</b> retrospectief cohort uit vier tertiaire centra met 312 patiënten met irresectabel HCC die TARE (135) of TACE (177) kregen, vooral BCLC B (54,5%); leverdecompensatie (ascites, varicesbloeding of encefalopathie) bij aanvang of binnen 6 maanden na de behandeling. <b>Resultaten:</b> decompensatie bij aanvang bij 36 (11,5%) en na de behandeling bij 48 patiënten (15,4%), met minder complete respons (10,9% tegen 31,4%; p=0,002); mediane overleving 41,0 maanden zonder decompensatie tegen 14,0 maanden bij decompensatie na de behandeling (HR 2,66). Onafhankelijke voorspellers van decompensatie na de behandeling (multivariabel gecorrigeerd): ALBI-score (OR 2,12), hepatitis C (OR 0,28) en behandeling met TARE (OR 2,20; 95% BI 1,11 tot 4,44; p=0,026). <b>Kanttekening:</b> niet gerandomiseerd en het abstract geeft geen decompensatiepercentages per behandeling; selectie kan meespelen. Volgens de auteurs bepaalt de leverreserve of de schade van de behandeling opweegt tegen de winst.",
         202605, "Sanai et al.", {"d": "retro", "n": 312, "mc": 1, "cmp": 1, "t": "C"}],
        ["Predictors and outcomes of hepatic decompensation following transarterial locoregional therapy in hepatocellular carcinoma",
         "Scientific Reports · 2026", SANAI,
         "<b>Design:</b> retrospective cohort from four tertiary centres of 312 patients with unresectable HCC treated with TARE (135) or TACE (177), mainly BCLC B (54.5%); hepatic decompensation (ascites, variceal bleeding or encephalopathy) at baseline or within 6 months after treatment. <b>Results:</b> decompensation at baseline in 36 (11.5%) and after treatment in 48 patients (15.4%), with fewer complete responses (10.9% versus 31.4%; p=0.002); median survival 41.0 months without decompensation versus 14.0 months with decompensation after treatment (HR 2.66). Independent predictors of decompensation after treatment (multivariable-adjusted): ALBI score (OR 2.12), hepatitis C (OR 0.28) and treatment with TARE (OR 2.20; 95% CI 1.11 to 4.44; p=0.026). <b>Caveat:</b> non-randomised and the abstract gives no decompensation rates per treatment; selection may play a role. According to the authors, hepatic reserve determines whether treatment-related injury outweighs the benefit.",
         202605, "Sanai et al.", {"d": "retro", "n": 312, "mc": 1, "cmp": 1, "t": "C"}],
    ),
    (
        ["Single-system outcomes after adopting yttrium-90 radioembolization with personalized dosimetry as the primary treatment approach for unresectable, solitary hepatocellular carcinoma",
         "ESMO Gastrointestinal Oncology · 2026", ZAMANI,
         "<b>Opzet:</b> cohort uit drie centra binnen één zorgsysteem (2018 tot 2024) waar Y-90 met gepersonaliseerde dosimetrie de eerste keus was bij solitair irresectabel HCC (BCLC A) groter dan 3 cm en een tweede keus onder 3 cm; ECOG 0 tot 1, Child-Pugh A5 tot B9; 171 patiënten. <b>Resultaten:</b> totale overleving na 1 en 3 jaar 94% en 73%, progressievrije overleving 89% en 61%. Na de eerste cyclus objectieve respons 98% (163 van 166) en complete respons van de doellaesie 71% (118 van 166); bij complete respons progressie na 3 jaar 21% tegen 62% bij onvolledige respons, en mediane tijd tot herbehandeling 48 maanden. <b>Kanttekening:</b> geen vergelijkingsgroep en respons is een surrogaateindpunt; het abstract noemt de opzet niet prospectief.",
         202602, "Zamani et al.", {"d": "retro", "n": 171, "mc": 1, "t": "C"}],
        ["Single-system outcomes after adopting yttrium-90 radioembolization with personalized dosimetry as the primary treatment approach for unresectable, solitary hepatocellular carcinoma",
         "ESMO Gastrointestinal Oncology · 2026", ZAMANI,
         "<b>Design:</b> cohort from three centres within one health system (2018 to 2024) where Y-90 with personalised dosimetry was the first choice for solitary unresectable HCC (BCLC A) larger than 3 cm and a secondary option below 3 cm; ECOG 0 to 1, Child-Pugh A5 to B9; 171 patients. <b>Results:</b> overall survival at 1 and 3 years 94% and 73%, progression-free survival 89% and 61%. After the first cycle objective response 98% (163 of 166) and target complete response 71% (118 of 166); with complete response, progression at 3 years 21% versus 62% with incomplete response, and median time to retreatment 48 months. <b>Caveat:</b> no comparison group and response is a surrogate endpoint; the abstract does not describe the design as prospective.",
         202602, "Zamani et al.", {"d": "retro", "n": 171, "mc": 1, "t": "C"}],
    ),
    (
        ["Long-Term Outcomes of Transarterial Radioembolization for Large Single Hepatocellular Carcinoma: A Comparison to Resection",
         "Journal of Nuclear Medicine · 2022", KIMJ,
         "<b>Opzet:</b> retrospectief cohort uit twee Koreaanse centra van 557 patiënten met een groot (5 cm of groter) solitair HCC zonder hoofdtakportatrombose of metastasen op afstand, primair behandeld met resectie (500) of TARE (57); vergelijking na inverse-probability-weging (IPTW). <b>Resultaten:</b> de TARE-groep was ouder (mediaan 69 tegen 60 jaar) en had grotere tumoren (mediaan 10,0 tegen 7,0 cm). Na weging geen verschil in totale overleving (HR 0,98; 95% BI 0,40 tot 2,43; p=0,97), tijd tot progressie (HR 1,10; p=0,80) of tijd tot intrahepatische progressie (HR 1,45; p=0,30); TARE was geen onafhankelijke risicofactor voor overleving (aHR 1,04). Kortere opnameduur en minder bijwerkingen na TARE. <b>Kanttekening:</b> kleine TARE-groep met brede betrouwbaarheidsintervallen; niet gerandomiseerd.",
         202201, "Kim et al.", {"d": "retro", "n": 557, "mc": 1, "cmp": 1, "t": "B"}],
        ["Long-Term Outcomes of Transarterial Radioembolization for Large Single Hepatocellular Carcinoma: A Comparison to Resection",
         "Journal of Nuclear Medicine · 2022", KIMJ,
         "<b>Design:</b> retrospective cohort from two Korean centres of 557 patients with a large (5 cm or larger) single HCC without major portal vein tumour thrombosis or distant metastasis, initially treated with resection (500) or TARE (57); comparison after inverse probability of treatment weighting (IPTW). <b>Results:</b> the TARE group was older (median 69 versus 60 years) and had larger tumours (median 10.0 versus 7.0 cm). After weighting no difference in overall survival (HR 0.98; 95% CI 0.40 to 2.43; p=0.97), time to progression (HR 1.10; p=0.80) or time to intrahepatic progression (HR 1.45; p=0.30); TARE was not an independent risk factor for survival (aHR 1.04). Shorter hospital stay and fewer adverse events after TARE. <b>Caveat:</b> small TARE group with wide confidence intervals; non-randomised.",
         202201, "Kim et al.", {"d": "retro", "n": 557, "mc": 1, "cmp": 1, "t": "B"}],
    ),
    (
        ["Same-Day versus Multiday Planning/Treatment Radioembolization with Yttrium-90 Resin Microspheres in Patients with Liver Cancer ≥5 cm",
         "Journal of Vascular and Interventional Radiology · 2025", KIMHC,
         "<b>Opzet:</b> retrospectieve studie in één centrum (januari 2022 tot december 2023) bij leverkanker van 5 cm of groter: 80 patiënten gepland voor planning en behandeling met harsmicrosferen op dezelfde dag tegen 120 met de gebruikelijke behandeling over meerdere dagen. <b>Resultaten:</b> 4 van 80 vielen af door een te hoge geschatte longdosis; 76 werden dezelfde dag behandeld (mediane tumorgrootte 8,3 cm), met een mediane tijd van 215 minuten van planningsangiografie tot afronding. Bij HCC objectieve respons 87,7% (50 van 57) tegen 89,2% (99 van 111; p=0,776); bijwerkingen van graad 3 of hoger 15,8% tegen 21,7% (p=0,312). <b>Kanttekening:</b> één centrum, niet gerandomiseerd en zonder correctie voor verschillen tussen de groepen.",
         202501, "Kim et al.", {"d": "retro", "n": 200, "mc": 0, "cmp": 1, "t": "B"}],
        ["Same-Day versus Multiday Planning/Treatment Radioembolization with Yttrium-90 Resin Microspheres in Patients with Liver Cancer ≥5 cm",
         "Journal of Vascular and Interventional Radiology · 2025", KIMHC,
         "<b>Design:</b> single-centre retrospective study (January 2022 to December 2023) in liver cancer of 5 cm or larger: 80 patients scheduled for same-day planning and treatment with resin microspheres versus 120 with conventional multiday radioembolization. <b>Results:</b> 4 of 80 were excluded because of a high estimated lung dose; 76 were treated the same day (median tumour size 8.3 cm), with a median time of 215 minutes from the start of planning angiography to completion. In HCC objective response 87.7% (50 of 57) versus 89.2% (99 of 111; p=0.776); grade 3 or higher adverse events 15.8% versus 21.7% (p=0.312). <b>Caveat:</b> single centre, non-randomised and without adjustment for differences between the groups.",
         202501, "Kim et al.", {"d": "retro", "n": 200, "mc": 0, "cmp": 1, "t": "B"}],
    ),
    (
        ["Correlation of Y90-absorbed radiation dose to pathological necrosis in hepatocellular carcinoma: confirmatory multicenter analysis in 45 explants",
         "European Journal of Nuclear Medicine and Molecular Imaging · 2021", GABR,
         "<b>Opzet:</b> retrospectieve multicentrische analyse (2014 tot 2017) van 45 patiënten met een onbehandeld solitair HCC tot 8 cm en Child-Pugh A, behandeld met radiation segmentectomy en daarna transplantatie (34) of resectie (11); necrose in het explantaat afgezet tegen de geabsorbeerde dosis in het geperfundeerde leverdeel (MIRD). <b>Resultaten:</b> mediane dosis 240 Gy (IQR 136 tot 387); complete pathologische necrose bij 30 (67%), uitgebreide necrose bij 10 (22%) en partiële bij 5 patiënten (11%), met significante dosisverschillen tussen deze groepen (p=0,001); bij een dosis boven 190 Gy complete necrose bij 24 van 28 (86%). De auteurs stellen een dosis boven 400 Gy voor als nieuwe streefdosis voor radiation segmentectomy. <b>Kanttekening:</b> klein en retrospectief, dosis berekend met MIRD en niet met voxeldosimetrie.",
         202101, "Gabr et al.", {"d": "retro", "n": 45, "mc": 1, "t": "B"}],
        ["Correlation of Y90-absorbed radiation dose to pathological necrosis in hepatocellular carcinoma: confirmatory multicenter analysis in 45 explants",
         "European Journal of Nuclear Medicine and Molecular Imaging · 2021", GABR,
         "<b>Design:</b> retrospective multicentre analysis (2014 to 2017) of 45 patients with treatment-naive solitary HCC up to 8 cm and Child-Pugh A, treated with radiation segmentectomy followed by transplantation (34) or resection (11); explant necrosis related to the absorbed perfused liver dose (MIRD). <b>Results:</b> median dose 240 Gy (IQR 136 to 387); complete pathologic necrosis in 30 (67%), extensive necrosis in 10 (22%) and partial necrosis in 5 patients (11%), with significant dose differences between these groups (p=0.001); with a dose above 190 Gy complete necrosis in 24 of 28 (86%). The authors propose a dose above 400 Gy as the new standard target dose for radiation segmentectomy. <b>Caveat:</b> small and retrospective, dose calculated with MIRD rather than voxel dosimetry.",
         202101, "Gabr et al.", {"d": "retro", "n": 45, "mc": 1, "t": "B"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)

# ---------- 2. Samenvattingen corrigeren (getallen alleen uit het abstract) ----------
SARAH = 'https://doi.org/10.1016/S1470-2045(17)30683-6'
for taal, oud, nieuw_ in [
    (nl,
     "<b>Opzet:</b> gerandomiseerde trial (SARAH, Vilgrain et al.) die Y-90-hars-radio-embolisatie vergelijkt met sorafenib bij lokaal gevorderd HCC, 459 patienten. <b>Resultaten:</b> de mediane totale overleving verschilde niet significant (8,0 maanden met TARE versus 9,9 maanden met sorafenib; p=0,18), maar TARE gaf minder ernstige (graad ≥3) bijwerkingen (40,7% versus 63,0%), een hogere tumorrespons (19,0% versus 11,6%; p=0,042) en een betere kwaliteit van leven. <b>Betekenis:</b> begrenst de rol van TARE bij gevorderd HCC.",
     "<b>Opzet:</b> multicentrische gerandomiseerde fase 3-trial (SARAH, Vilgrain et al., 25 Franse centra) van radio-embolisatie met Y-90-harsmicrosferen tegen sorafenib bij lokaal gevorderd HCC (BCLC C) of HCC na twee mislukte TACE-behandelingen; 459 patiënten (237 radio-embolisatie, 222 sorafenib), analyse volgens intention-to-treat. <b>Resultaten:</b> mediane totale overleving 8,0 maanden met radio-embolisatie tegen 9,9 maanden met sorafenib (HR 1,15; 95% BI 0,94 tot 1,41; p=0,18); 22% van de radio-embolisatiearm kreeg geen radio-embolisatie. Ernstige bijwerkingen bij 77% tegen 82%; behandelingsgerelateerde bijwerkingen van graad 3 of hoger minder vaak na radio-embolisatie, onder meer vermoeidheid (9% tegen 19%) en diarree (1% tegen 14%); 19 tegen 12 behandelingsgerelateerde sterfgevallen. <b>Betekenis:</b> begrenst de rol van TARE bij gevorderd HCC; volgens de auteurs kunnen kwaliteit van leven en verdraagzaamheid de keuze mede bepalen."),
    (en,
     "<b>Design:</b> randomised trial (SARAH, Vilgrain et al.) comparing Y-90 resin radioembolization with sorafenib in locally advanced HCC, 459 patients. <b>Results:</b> median overall survival did not differ significantly (8.0 months with TARE versus 9.9 months with sorafenib; p=0.18), but TARE caused fewer serious (grade ≥3) adverse events (40.7% versus 63.0%), a higher tumour response (19.0% versus 11.6%; p=0.042) and better quality of life. <b>Significance:</b> bounds the role of TARE in advanced HCC.",
     "<b>Design:</b> multicentre randomised phase 3 trial (SARAH, Vilgrain et al., 25 French centres) of radioembolization with Y-90 resin microspheres versus sorafenib in locally advanced HCC (BCLC C) or HCC after two unsuccessful rounds of TACE; 459 patients (237 radioembolization, 222 sorafenib), intention-to-treat analysis. <b>Results:</b> median overall survival 8.0 months with radioembolization versus 9.9 months with sorafenib (HR 1.15; 95% CI 0.94 to 1.41; p=0.18); 22% of the radioembolization arm did not receive radioembolization. Serious adverse events in 77% versus 82%; grade 3 or worse treatment-related adverse events less frequent after radioembolization, including fatigue (9% versus 19%) and diarrhoea (1% versus 14%); 19 versus 12 treatment-related deaths. <b>Significance:</b> bounds the role of TARE in advanced HCC; according to the authors, quality of life and tolerance may help guide the choice."),
]:
    r = rij(taal, 'core', SARAH)
    vervang_samenvatting(r, oud, nieuw_)
    if r is not None and r[6] == {"d": "rct", "t": "A", "n": 459}:
        r[6] = {"d": "rct3", "n": 459, "mc": 1, "cmp": 1, "t": "A"}  # abstract: phase 3, 25 centres

HELM = 'https://link.springer.com/article/10.1007/s44343-026-00035-5'
r = rij(nl, 'latest', HELM)
vervang_samenvatting(r, "die tussen 2015 en 2017 radio-embolisatie", "die tussen 2015 en 2020 radio-embolisatie")
vervang_samenvatting(r, "De mediane totale overleving in de palliatieve groep was 16,1 maanden (14,0 tot 18,3), terwijl de mediane overleving in de resectie- of ablatiegroep en in de groep met complete respons niet werd bereikt. ", "")
r = rij(en, 'latest', HELM)
vervang_samenvatting(r, "radioembolisation between 2015 and 2017.", "radioembolisation between 2015 and 2020.")
vervang_samenvatting(r, "Median overall survival in the palliative group was 16.1 months (14.0 to 18.3), whereas median survival was not reached in the resection or ablation group nor in the complete response group. ", "")

HEPAR = 'https://doi.org/10.2967/jnumed.122.263823'
vervang_samenvatting(rij(nl, 'latest', HEPAR),
    "31 patiënten (71% BCLC B, 29% BCLC C; 87% multifocaal): onaanvaardbare toxiciteit bij 3 van 31; klinische toxiciteit van graad 3 tot 5 bij hooguit 10%.",
    "31 patiënten (71% BCLC B, 29% BCLC C; meestal multifocaal; mediane diameter van de grootste tumor 56 mm): onaanvaardbare toxiciteit bij 3 van 31, met vier ernstige bijwerkingen, waaronder twee keer spontane bacteriële peritonitis met ascites en een cholecystitis met galfistel; overige bijwerkingen meestal graad 1.")
vervang_samenvatting(rij(en, 'latest', HEPAR),
    "31 patients (71% BCLC B, 29% BCLC C; 87% multifocal): unacceptable toxicity in 3 of 31; grade 3 to 5 clinical toxicity in no more than 10%.",
    "31 patients (71% BCLC B, 29% BCLC C; mostly multifocal; median diameter of the largest tumour 56 mm): unacceptable toxicity in 3 of 31, with four serious adverse events, including two cases of spontaneous bacterial peritonitis with ascites and one cholecystitis with biliary fistula; other adverse events mostly grade 1.")

PITTON = 'https://doi.org/10.1007/s00270-014-1012-0'
vervang_samenvatting(rij(en, 'latest', PITTON), "Seven patients died in each group;", "In each group 7 patients died;")

KIMH = 'https://pubmed.ncbi.nlm.nih.gov/41580092/'
vervang_samenvatting(rij(nl, 'latest', KIMH), "mei 2019 tot oktober 2024. <b>Resultaten:</b>",
                     "mei 2019 tot oktober 2024; vergelijking na inverse-probability-weging (IPTW) met correctie voor patiënt- en tumorkenmerken. <b>Resultaten:</b>")
vervang_samenvatting(rij(nl, 'latest', KIMH), "als bridging naar transplantatie geeft TARE meer complete necrose en minder waitlistuitval dan TACE.",
                     "als bridging naar transplantatie ging TARE samen met meer complete necrose en minder waitlistuitval dan TACE.")
vervang_samenvatting(rij(en, 'latest', KIMH), "May 2019 to October 2024. <b>Results:</b>",
                     "May 2019 to October 2024; comparison after inverse probability of treatment weighting (IPTW) adjusting for patient and tumour characteristics. <b>Results:</b>")
vervang_samenvatting(rij(en, 'latest', KIMH), "as bridging to transplantation, TARE yielded more complete necrosis and less waitlist dropout than TACE.",
                     "as bridging to transplantation, TARE was associated with more complete necrosis and less waitlist dropout than TACE.")

# ---------- 3. Tekstwijzigingen (vijf) ----------
# (1) cureren: vgl_res Pitton onder 30 woorden (omvang: vgl_res_woorden 33)
P = norm(PITTON)
vervang_veld(nl['vgl_res'], P,
    "Geen verschil in progressievrije overleving (180 tegen 216 dagen), tijd tot progressie (371 tegen 336 dagen) of overleving (592 tegen 788 dagen; p=0,9271); leverfalen als doodsoorzaak bij 4 van 12 patiënten na SIRT.",
    "Geen verschil in progressievrije overleving (180 tegen 216 dagen) of overleving (592 tegen 788 dagen; p=0,9271); leverfalen als doodsoorzaak bij 4 van 12 patiënten na SIRT.")
vervang_veld(en['vgl_res'], P,
    "No difference in progression-free survival (180 versus 216 days), time to progression (371 versus 336 days) or survival (592 versus 788 days; p=0.9271); liver failure as cause of death in 4 of 12 patients after SIRT.",
    "No difference in progression-free survival (180 versus 216 days) or survival (592 versus 788 days; p=0.9271); liver failure as cause of death in 4 of 12 patients after SIRT.")

# (2) vroeg, TARE tegen TACE: Tran et al. (Ann Surg 2026) bij de registeranalyses
gn, ge = groep(nl, 'vroeg'), groep(en, 'vroeg')
vs_n, vs_e = gn['vgl_sam']['tace|tare'], ge['vgl_sam']['tace|tare']
vervang_in(vs_n, 'k',
    "voor transplantatie in een gewogen register <span class=\"irplus\">minder uitval van de wachtlijst en vaker volledige necrose</span> dan na TACE,",
    "voor transplantatie <span class=\"irplus\">vaker volledige necrose</span> dan na TACE in twee gecorrigeerde registeranalyses en minder uitval van de wachtlijst in één,")
vervang_in(vs_e, 'k',
    "before transplantation, in a weighted registry, <span class=\"irplus\">less waitlist dropout and more often complete necrosis</span> than after TACE,",
    "before transplantation <span class=\"irplus\">more often complete necrosis</span> than after TACE in two adjusted registry analyses and less waitlist dropout in one,")
vervang_in(vs_n, 'l',
    "(Kim et al., J Hepatol 2026); complete pathologische necrose per tumor",
    "(Kim et al., J Hepatol 2026); complete pathologische respons 41,2% tegen 24,0% bij 7398 getransplanteerden (aOR 1,89; Tran et al., Ann Surg 2026); complete pathologische necrose per tumor")
vervang_in(vs_e, 'l',
    "(Kim et al., J Hepatol 2026); complete pathological necrosis per tumour",
    "(Kim et al., J Hepatol 2026); complete pathologic response 41.2% versus 24.0% in 7398 transplant recipients (aOR 1.89; Tran et al., Ann Surg 2026); complete pathological necrosis per tumour")
vervang_veld(vs_n, 'n',
    "Een gewogen registeranalyse en drie gematchte of gewogen studies uit één centrum, waarvan één alleen bij getransplanteerde patiënten; selectie kan meespelen.",
    "Twee gecorrigeerde analyses van het Amerikaanse transplantatieregister en drie gematchte of gewogen studies uit één centrum, waarvan één alleen bij getransplanteerde patiënten; niet gerandomiseerd, selectie kan meespelen.")
vervang_veld(vs_e, 'n',
    "A weighted registry analysis and three matched or weighted single-centre studies, one in transplanted patients only; selection may play a role.",
    "Two adjusted analyses of the US transplant registry and three matched or weighted single-centre studies, one in transplanted patients only; non-randomised, selection may play a role.")

# (3) vroeg, nieuwe vergelijking TARE tegen resectie (Kim et al., J Nucl Med 2022), chirurgie vooraan
CH_N = {"k": "Bij een groot solitair HCC (5 cm of groter) in één gewogen vergelijking <span class=\"irplus\">geen verschil in overleving tegenover resectie</span>; niet gerandomiseerd en met een kleine TARE-groep.",
        "o": "HR 0,98 (95% BI 0,40 tot 2,43; p=0,97) na inverse-probability-weging (Kim et al., J Nucl Med 2022).",
        "l": "Tijd tot progressie HR 1,10 en tijd tot intrahepatische progressie HR 1,45, beide niet verschillend (Kim et al., J Nucl Med 2022).",
        "b": "Kortere opnameduur en minder bijwerkingen na TARE; het abstract geeft hiervoor geen getallen (Kim et al., J Nucl Med 2022).",
        "n": "Eén retrospectieve studie uit twee Koreaanse centra, 57 TARE- tegen 500 resectiepatiënten; de TARE-groep was ouder en had grotere tumoren."}
CH_E = {"k": "In a large single HCC (5 cm or larger), one weighted comparison showed <span class=\"irplus\">no difference in survival versus resection</span>; non-randomised and with a small TARE group.",
        "o": "HR 0.98 (95% CI 0.40 to 2.43; p=0.97) after inverse probability weighting (Kim et al., J Nucl Med 2022).",
        "l": "Time to progression HR 1.10 and time to intrahepatic progression HR 1.45, both not different (Kim et al., J Nucl Med 2022).",
        "b": "Shorter hospital stay and fewer adverse events after TARE; the abstract gives no figures for these (Kim et al., J Nucl Med 2022).",
        "n": "A single retrospective study from two Korean centres, 57 TARE versus 500 resection patients; the TARE group was older and had larger tumours."}
for g, sam in ((gn, CH_N), (ge, CH_E)):
    if 'tare|chirurgie' not in g['vgl_sam']:
        g['vgl_sam'] = {'tare|chirurgie': sam, **g['vgl_sam']}

# (4) intermediair, TARE tegen TACE: leverdecompensatie als nadeel (Sanai et al., Sci Rep 2026)
vs_n = groep(nl, 'intermediair')['vgl_sam']['tace|tare']
vs_e = groep(en, 'intermediair')['vgl_sam']['tace|tare']
vervang_in(vs_n, 'b',
    "tumorprogressie bij 4 van 12 na DEB-TACE (Pitton et al., CVIR 2015);",
    "tumorprogressie bij 4 van 12 na DEB-TACE (Pitton et al., CVIR 2015); in een cohort uit vier centra was TARE een onafhankelijke voorspeller van leverdecompensatie binnen 6 maanden (OR 2,20; 312 patiënten; Sanai et al., Sci Rep 2026);")
vervang_in(vs_e, 'b',
    "tumour progression in 4 of 12 after DEB-TACE (Pitton et al., CVIR 2015);",
    "tumour progression in 4 of 12 after DEB-TACE (Pitton et al., CVIR 2015); in a four-centre cohort TARE was an independent predictor of hepatic decompensation within 6 months (OR 2.20; 312 patients; Sanai et al., Sci Rep 2026);")

# (5) lim[2]: planning en behandeling op één dag (Kim et al., JVIR 2025)
vervang_lijst(nl['lim'],
    "Vergt een voorbereidende MAA-scan en dosimetrie, meestal in een aparte sessie, en nucleaire geneeskunde ter plaatse (NL-richtlijn 2023).",
    "Vergt een voorbereidende MAA-scan en dosimetrie, meestal in een aparte sessie, en nucleaire geneeskunde ter plaatse (NL-richtlijn 2023); planning en behandeling op één dag gaven in een retrospectieve studie een vergelijkbare respons (87,7% tegen 89,2%; Kim et al., JVIR 2025).")
vervang_lijst(en['lim'],
    "Requires a preparatory MAA scan and dosimetry, usually in a separate session, and on-site nuclear medicine (Dutch guideline 2023).",
    "Requires a preparatory MAA scan and dosimetry, usually in a separate session, and on-site nuclear medicine (Dutch guideline 2023); same-day planning and treatment gave a similar response in a retrospective study (87.7% versus 89.2%; Kim et al., JVIR 2025).")

# (6) vroeg, uitkomstregel: eerste cyclus met gepersonaliseerde dosimetrie bij solitair HCC (Zamani et al. 2026)
RN = {"m": "Solitair HCC, eerste cyclus met gepersonaliseerde dosimetrie: complete respons van de doellaesie", "g": "71%",
      "b": "118 van 166; objectieve respons 98%, 3-jaarsoverleving 73%; 171 patiënten uit drie centra, zonder vergelijkingsgroep (Zamani et al., ESMO Gastrointest Oncol 2026)"}
RE = {"m": "Solitary HCC, first cycle with personalised dosimetry: target complete response", "g": "71%",
      "b": "118 of 166; objective response 98%, 3-year survival 73%; 171 patients from three centres, without a comparison group (Zamani et al., ESMO Gastrointest Oncol 2026)"}
for g, rr in ((gn, RN), (ge, RE)):
    if rr not in g['regels']:
        if len(g['regels']) < 4:
            g['regels'].append(rr)
        else:
            print('NIET TOEGEVOEGD: vroeg heeft al 4 regels')

# vgl_res en vgl_pop voor de nieuwe vergelijkende studies
VR = [
    (norm(TRAN), 'vroeg',
     "Registeranalyse, 7398 getransplanteerden: <span class=\"irplus\">complete pathologische respons 41,2% tegen 24,0%</span> na TACE (aOR 1,89); na ablatie 36,4%. Overleving per behandeling staat niet in het abstract.",
     "Registry analysis, 7398 transplant recipients: <span class=\"irplus\">complete pathologic response 41.2% versus 24.0%</span> after TACE (aOR 1.89); after ablation 36.4%. Survival by treatment is not in the abstract."),
    (norm(SANAI), 'intermediair',
     "Vier centra, 312 patiënten: TARE onafhankelijke voorspeller van leverdecompensatie binnen 6 maanden (OR 2,20; p=0,026); decompensatie ging samen met kortere overleving (14,0 tegen 41,0 maanden).",
     "Four centres, 312 patients: TARE an independent predictor of hepatic decompensation within 6 months (OR 2.20; p=0.026); decompensation was associated with shorter survival (14.0 versus 41.0 months)."),
    (norm(KIMJ), 'vroeg',
     "Gewogen (IPTW), groot solitair HCC: <span class=\"irplus\">overleving niet verschillend van resectie</span> (HR 0,98; 95% BI 0,40 tot 2,43); kortere opname en minder bijwerkingen. Kleine TARE-groep (57).",
     "Weighted (IPTW), large single HCC: <span class=\"irplus\">survival not different from resection</span> (HR 0.98; 95% CI 0.40 to 2.43); shorter stay and fewer adverse events. Small TARE group (57)."),
]
for u, gid, tn, te in VR:
    nl['vgl_res'].setdefault(u, tn)
    en['vgl_res'].setdefault(u, te)
    nl['vgl_pop'].setdefault(u, gid)
    en['vgl_pop'].setdefault(u, gid)

schrijf('content.json', d)

# ---------- 4. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}

# titels en pmid uit de bronbestanden (exacte titel)
TITEL, PMID = {}, {}
for it in laad('data/bronnen/nieuw.json')['items']:
    if it.get('doi'):
        TITEL[it['doi'].lower()] = it.get('titel')
        if it.get('pmid'):
            PMID[it['doi'].lower()] = str(it['pmid'])
for it in laad('data/kandidaten.json')['kandidaten']:
    if it.get('doi'):
        TITEL.setdefault(it['doi'].lower(), it.get('titel'))
import glob
for it in laad('data/archief/overzicht.json')['kaarten'][K]['kandidaten']:
    if it.get('doi') and it.get('titel'):
        TITEL.setdefault(it['doi'].lower(), it['titel'])
for f in sorted(glob.glob('data/archief/screening/*.json')):
    for it in laad(f)['items']:
        if it.get('doi'):
            if it.get('titel'):
                TITEL.setdefault(it['doi'].lower(), it['titel'])
            if it.get('pmid'):
                PMID.setdefault(it['doi'].lower(), str(it['pmid']))


def gz(doi, besluit, reden, bron, kaart=K, titel=None):
    doi = doi.lower()
    if doi in al:
        return
    t = titel or TITEL.get(doi)
    if not t:
        print('GEEN TITEL:', doi)
        return
    e = {"doi": doi}
    if PMID.get(doi):
        e["pmid"] = PMID[doi]
    e.update({"titel": t, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron})
    G.append(e)
    al.add(doi)


A, W, O, U, GA = 'afgewezen', 'wacht_op_index', 'opgenomen', 'uitgesteld', 'gezien_archief'
NIEUW = [
    # opgenomen
    ('10.1097/sla.0000000000007221', O, K, 'UNOS-register, 7398 getransplanteerden: complete pathologische respons na Y-90 41,2% tegen 24,0% na TACE (aOR 1,89); latest, vgl_sam vroeg en vgl_res. Ook ablatie (aOR 1,23) relevant voor hcc-ablatie'),
    ('10.1038/s41598-026-54466-4', O, K, 'vier centra, 312 patiënten (135 TARE, 177 TACE): TARE onafhankelijke voorspeller van leverdecompensatie (OR 2,20); ongunstig voor TARE; latest, vgl_sam intermediair en vgl_res'),
    ('10.1016/j.esmogo.2026.100309', O, K, '171 patiënten, solitair HCC, eerste cyclus met gepersonaliseerde dosimetrie: complete respons 71%, 3-jaarsoverleving 73%; latest en uitkomstregel vroeg'),
    # afgewezen of later
    ('10.1016/j.jvir.2026.109062', A, K, 'geen getallen: commentaar over trends bij transplantatiekandidaten, abstract zonder uitkomsten'),
    ('10.1016/j.jvir.2026.108571', A, K, 'geen klinische uitkomst: dosisheterogeniteit van holmiummicrosferen in geperfundeerde humane leverpreparaten'),
    ('10.2147/jhc.s647977', A, K, 'zorgproces (managementmodel rond SIRT), geen behandeluitkomst'),
    ('10.2214/ajr.26.35001', A, K, 'geen getallen: editorial zonder abstract'),
    ('10.1097/coc.0000000000001342', A, None, 'buiten IR: narratief overzicht SBRT'),
    ('10.1093/bjr/tqag155', A, K, 'narratief overzicht radiation segmentectomy; de pagina heeft al twee overzichten (maximaal drie)'),
    ('10.1177/10732748261520578', A, K, 'narratief overzicht dosimetrie en radiation segmentectomy'),
    ('10.21037/jgo-2026-0208', A, K, 'zwak bewijs: ongecorrigeerde vergelijking radiation segmentectomy met hars (20) tegen MWA (40), RS-groep grotere tumoren; complete respons 80,95% tegen 82,50%'),
    ('10.2478/raon-2026-0015', A, K, 'case series van 3 patiënten'),
    ('10.1007/s00259-026-07803-8', A, K, 'voorspellingsmodel (machine learning) voor REILD bij 138 patiënten, geen behandeluitkomst'),
    ('10.2147/jhc.s546213', A, K, 'kleine serie (7) fibrolamellair HCC'),
    ('10.1016/j.acra.2026.06.015', A, K, 'narratief overzicht beeldvorming na Y-90'),
    ('10.2147/nsa.s646342', A, None, 'preklinisch narratief overzicht nanotechnologie'),
    ('10.1007/s00259-025-07717-x', A, K, 'beeldvormingsbiomarker (FAPI-PET), 43 patiënten'),
    ('10.1007/s00270-026-04620-2', A, K, 'dosimetrietechniek (PET/CT tegen SPECT/CT), geen klinische uitkomst'),
    ('10.1007/s12029-026-01572-1', A, K, 'prognostische scores (ALBI, Okuda) na TARE, 86 patiënten uit één centrum'),
    ('10.1007/s00259-026-08027-6', A, K, 'planningstechniek (hybride SPECT/ceCT), geen klinische uitkomst'),
    ('10.1200/go-25-00526', A, None, 'buiten IR: epidemiologie en behandelpatronen HCC in Brazilië'),
    ('10.1097/mnm.0000000000002190', A, None, 'in vitro'),
    ('10.3389/fphar.2026.1770097', A, K, 'narratief overzicht immuunmodulatie door Y-90'),
    ('10.3390/medicina62010138', A, None, 'narratief overzicht leverfunctie bij HCC'),
    ('10.1158/2767-9764.crc-25-0627', A, None, 'in vitro (cellijnen)'),
    ('10.1016/j.jvir.2026.108086', W, K, 'congresabstract zonder abstracttekst in de bestanden (TARE met glasmicrosferen)'),
    ('10.1016/j.jvir.2026.108196', W, K, 'congresabstract COBRAS (radiation segmentectomy, multicentrisch) zonder tekst; volledige publicatie afwachten'),
    ('10.1007/s44343-026-00061-3', A, K, 'case report'),
    ('10.1136/jitc-2025-013736', A, K, 'translationeel (stroma-biomarkers bij SIRT met nivolumab), geen klinische uitkomst voor de pagina'),
    ('10.1007/s00261-026-05681-0', A, K, 'kleine serie (24) voorbehandelde patiënten, Y-90 met doelgerichte therapie'),
    ('10.1200/jco.2026.44.16_suppl.4169', A, K, 'zwak bewijs: congresabstract, eenarmige fase 1/2 (40) met nog niet beschikbare koolstofmicrosferen, follow-up 9,5 maanden; volledige publicatie afwachten'),
    ('10.1200/jco.2026.44.16_suppl.4144', A, K, 'congresabstract, 21 patiënten, retrospectief'),
    ('10.1200/jco.2026.44.16_suppl.4149', A, K, 'congresabstract, eenarmige fase 2 (30) SIRT gevolgd door lenvatinib en sintilimab'),
    ('10.2214/ajr.25.34301', A, K, 'geen getallen: point-counterpoint zonder abstract'),
    ('10.2214/ajr.25.34352', A, K, 'geen getallen: point-counterpoint zonder abstract'),
    ('10.21037/hbsn-2026-0716', A, K, 'editorial zonder abstract'),
    ('10.1186/s40644-026-01128-3', A, K, 'dosis en progressievrije overleving per laesie, retrospectief; geen nieuwe boodschap naast TARGET (Lam et al.) en Hermann et al.'),
    ('10.3390/curroncol33110672', A, None, 'buiten IR: overzicht radiotherapie met systemische therapie'),
    ('10.1186/s12876-026-05293-4', A, K, 'case series (10)'),
    ('10.1186/s12876-026-05243-0', A, K, 'kleine serie (23)'),
    ('10.3348/kjr.2026.1232', A, K, 'brief zonder eigen data'),
    ('10.3348/kjr.2026.1296', A, K, 'brief zonder eigen data'),
    ('10.1055/s-0046-1825760', A, K, 'zwak bewijs: retrospectief, één centrum, 68 patiënten; geen nieuwe boodschap naast PROACTIF en TARGET'),
    ('10.1007/s00259-026-08170-0', A, K, 'techniek (a. phrenica inferior), 78 patiënten, niet gerandomiseerd'),
    ('10.1007/s12029-026-01542-7', A, K, 'voorspellers van decompensatie na segmentale TARE, 102 patiënten uit één centrum; Sanai et al. 2026 (312, vier centra) opgenomen'),
    ('10.3348/kjr.2026.0364', A, K, 'kleine serie (37) whole-liver TARE in één sessie'),
    ('10.1007/s00259-026-08079-8', A, K, 'dosimetrische nevenanalyse van DOSISPHERE-01 (37), geen klinische uitkomst; de trial zelf staat op de pagina'),
    ('10.1007/s00259-026-07919-x', A, K, 'beeldvormingsbiomarker (FAPI-PET), 31 patiënten'),
    ('10.1007/s00261-026-05569-z', A, None, 'pictorial review LI-RADS'),
    ('10.1146/annurev-bioeng-110824-021423', A, None, 'overzicht stromingsmodellen, geen klinische uitkomst'),
    ('10.1016/j.ijpharm.2026.126590', A, None, 'diermodel'),
    ('10.1038/s41598-025-34619-7', A, K, 'dosimetrie bij hypovasculaire tumoren, primair en metastasen door elkaar, retrospectief'),
    ('10.1016/j.mtbio.2025.102597', A, None, 'diermodel'),
    ('10.1016/j.jvir.2026.108386', A, K, 'congresabstract, nevenanalyse van DOORwaY90 (de trial staat op de pagina)'),
    ('10.1016/j.jvir.2026.108388', W, K, 'congresabstract zonder tekst (onderdoseerd tumorvolume na radiation segmentectomy)'),
    ('10.1016/j.jvir.2026.108082', W, K, 'congresabstract zonder tekst (transplantatie na Y-90)'),
    ('10.1016/j.jvir.2026.108200', W, K, 'congresabstract zonder tekst (dosimetrie MAA tegen Y-90-PET)'),
    ('10.1016/j.jvir.2026.108204', W, K, 'congresabstract zonder tekst (glasmicrosferen bij grote tumoren)'),
    ('10.1016/j.jvir.2026.108390', A, K, 'dubbel: congresabstract van de studie van Villalobos et al. (CVIR 2026), die op de pagina staat'),
    ('10.1016/j.jvir.2026.108710', A, K, 'dubbel: congresabstract van DOORwaY90, dat op de pagina staat'),
    ('10.1007/s00259-026-08222-5', A, K, 'biomarker (DCP) voor responsbeoordeling, geen behandeluitkomst'),
    ('10.1055/a-2977-5000', A, K, 'narratief overzicht dosimetrie'),
    ('10.3389/fnume.2026.1997379', A, None, 'buiten IR: overzicht radiofarmaceutische therapie'),
    ('10.1016/j.jconrel.2026.115468', A, None, 'diermodel'),
    ('10.4329/wjr.121348', A, K, 'kleine serie (7), techniek (portale embolisatie voor shuntsluiting)'),
    ('10.21873/invivo.14367', A, K, 'narratief overzicht SIRT'),
    ('10.21037/qims-2025-1242', A, K, 'dosimetrie en REILD, retrospectief; geen nieuwe boodschap'),
    ('10.1093/radadv/umag007', A, K, 'techniek: modelstudie longshuntfractie'),
    ('10.1007/s00259-026-07792-8', A, K, 'beeldbiomarker (miltvolume), geen behandeluitkomst'),
    ('10.1016/j.mtbio.2026.102834', A, None, 'preklinisch'),
    ('10.1016/j.jhepr.2025.101636', A, K, 'zwak bewijs: kleine serie (38) ultraselectieve radiation segmentectomy; zelfde boodschap als RASER en LEGACY op de pagina'),
    ('10.1097/coc.0000000000001300', A, K, 'uitwendige radiotherapie na Y-90, kleine groep'),
    ('10.1007/s00261-026-05377-5', A, K, 'beeldvorming tegen pathologie, 25 patiënten'),
    ('10.1016/j.jvir.2026.108543', A, K, 'kleine gemengde serie (28, HCC en iCCA) radiation lobectomy'),
    ('10.1016/j.bioadv.2025.214695', A, None, 'preklinisch overzicht microsferen'),
    ('10.1039/d5mh01856k', A, None, 'diermodel'),
    ('10.3390/curroncol33110706', A, K, 'narratief overzicht extrahepatische arteriën'),
    ('10.3390/cancers18193129', A, K, 'studieprotocol zonder resultaten (RADIANT)'),
    ('10.1016/j.annonc.2026.08.1978', W, K, 'congresabstract tussenanalyse veiligheid ROWAN zonder tekst; de trial staat bij lopende studies'),
    ('10.1007/s12328-026-02438-6', A, None, 'case report'),
    ('10.1088/1361-6560/ae8ca0', A, None, 'modelstudie, geen klinische uitkomst'),
    ('10.1186/s12885-026-16345-z', A, K, 'radiomics-voorspelmodel, 57 patiënten'),
    ('10.1016/j.adro.2025.101984', A, K, 'uitwendige radiotherapie na TARE, 31 patiënten'),
    ('10.1088/2057-1976/ae4030', A, None, 'fantoomstudie'),
    ('10.1016/s0168-8278(26)01446-7', W, K, 'congresabstract zonder tekst (dosis-respons, GALAXY-90)'),
    ('10.21037/qims-2025-aw-2206', A, K, 'voorspellers van de longshuntfractie, geen behandeluitkomst'),
    ('10.3390/cancers18071089', A, K, 'narratief overzicht MRI na radiatiebehandeling'),
    ('10.1016/j.hpb.2026.04.063', W, K, 'congresabstract zonder tekst (pathologische respons na Y-90)'),
    ('10.1016/j.hpb.2026.08.756', W, K, 'congresabstract zonder tekst'),
    ('10.1016/j.hpb.2026.08.626', W, K, 'congresabstract zonder tekst'),
    ('10.1016/j.hpb.2026.08.893', W, K, 'congresabstract zonder tekst'),
    ('10.1016/j.hpb.2026.08.700', W, K, 'congresabstract zonder tekst'),
    ('10.1200/jco.2026.44.16_suppl.e14555', A, K, 'congresabstract, 50 patiënten radiation segmentectomy, retrospectief'),
    ('10.1200/jco.2026.44.19_suppl.155', A, K, 'congresabstract, 38 patiënten, techniek longshunt'),
    ('10.1016/j.annonc.2026.05.227', W, K, 'congresabstract zonder tekst (PROACTIF-subgroepen); de hoofdpublicatie staat op de pagina'),
    ('10.1016/j.annonc.2026.05.252', W, K, 'congresabstract zonder tekst (fase Ib durvalumab en tremelimumab na Y-90)'),
    ('10.1016/j.annonc.2026.08.1975', W, K, 'congresabstract zonder tekst (atezolizumab-bevacizumab tegen TARE, gematcht); volledige publicatie afwachten'),
    ('10.3390/cancers18162704', A, None, 'geen HCC: kleine serie (12) SDH-deficiënte GIST'),
    ('10.3390/diagnostics15243237', A, K, 'dosimetrie met ballonocclusie, 63 patiënten, geen klinische uitkomst'),
    ('10.3390/cancers18233820', A, K, 'narratief overzicht; de pagina heeft al twee overzichten'),
    ('10.3390/cancers18020225', A, K, 'kleine serie (25) bridging'),
    ('10.3390/cancers17243930', A, K, 'zorgpad Order-Map-Treat (185): tijd tot behandeling ongeveer 32 dagen korter, geen verschil in overleving; ongecorrigeerde voor-na-vergelijking'),
    ('10.1186/s40658-026-00959-0', A, K, 'dosimetrietechniek'),
    ('10.1093/omcr/omag171', A, None, 'case report'),
    ('10.3748/wjg.v32.i8.113861', A, None, 'case report'),
    ('10.1177/11795476261500959', A, None, 'case report'),
    ('10.1002/ccr3.72806', A, None, 'case report'),
]
for doi, besluit, kaart, reden in NIEUW:
    gz(doi, besluit, reden, 'nieuw', kaart=kaart)
# item zonder DOI in nieuw.json: de studie van Baek et al. staat al op de pagina (latest)
gz('10.1016/j.jvir.2026.109108', O, 'staat al op de pagina (Baek et al., JVIR 2026); item in nieuw.json zonder DOI', 'nieuw',
   titel='Transarterial Radioembolization for Hepatocellular Carcinoma beyond the Up-to-Seven Criteria: A Single-Center Retrospective Cohort Study')

KAND = [
    ('10.1007/s00259-020-04976-8', O, K, '45 explantaten na radiation segmentectomy: complete necrose 67%, boven 190 Gy 24 van 28; basis van de streefdosis boven 400 Gy; latest'),
    ('10.1007/s00330-025-11882-w', O, K, 'staat al op de pagina (Choi et al., Eur Radiol 2026)'),
    ('10.1007/s00259-025-07185-3', A, K, 'zwak bewijs: één centrum, 142 patiënten; PROACTIF en TARGET op de pagina zijn groter'),
    ('10.1007/s00259-025-07471-0', A, K, 'klein (28 patiënten), één centrum; Gabr et al. 2021 (45, multicentrisch) opgenomen'),
    ('10.1016/j.cgh.2013.04.028', A, K, 'zwak bewijs: niet gerandomiseerd en ongecorrigeerd, 56 patiënten (TARE bij verder gevorderde ziekte); pilot-RCT van Kolligs et al. op de pagina'),
    ('10.1016/j.jvir.2023.02.030', A, K, 'techniek: glas tegen hars bij ablatieve TARE (81), geen behandelvergelijking'),
    ('10.1007/s00270-020-02643-x', A, K, 'dubbel: tussenanalyse CIRT-FR met gemengde tumoren; de CIRT-analyse van Helmberger et al. staat op de pagina'),
    ('10.1002/hep.22747', A, K, 'historisch en klein (35 patiënten), radiologisch-pathologische correlatie'),
    ('10.3348/kjr.2025.0308', A, K, 'narratief overzicht dosimetrie; de pagina heeft al twee overzichten'),
    ('10.20517/2394-5079.2025.70', A, K, 'narratief overzicht combinatiebehandelingen'),
    ('10.1016/j.engmed.2026.100136', A, K, 'narratief overzicht embolisatiemicrosferen, grotendeels preklinisch'),
    ('10.1136/gutjnl-2017-315485', A, K, 'translationeel (immuunprofiel), geen klinische uitkomst'),
    ('10.1007/s12029-025-01351-4', A, K, 'narratief overzicht'),
    ('10.1007/s12325-016-0324-7', A, K, 'narratief overzicht (2016)'),
    ('10.1007/s00259-022-05956-w', A, K, 'consensus van een fabrikantgebonden commissie (TheraSphere Global DSC); abstract zonder concrete aanbevelingen'),
    ('10.1136/gutjnl-2026-339505', A, None, 'consensus over de opzet van klinische trials, geen klinische aanbeveling of uitkomsten'),
]
for doi, besluit, kaart, reden in KAND:
    gz(doi, besluit, reden, 'kandidaten', kaart=kaart)

ARCH = [
    ('10.2967/jnumed.121.263147', O, 'gewogen (IPTW) vergelijking met resectie bij groot solitair HCC, 557 patiënten (57 TARE): overleving HR 0,98; latest, nieuwe vergelijking tare|chirurgie'),
    ('10.1016/j.jvir.2025.08.028', O, 'planning en behandeling op één dag tegen meerdere dagen (200): respons 87,7% tegen 89,2%; latest en lim'),
    ('10.3390/cancers17132254', GA, 'ongunstig voor TARE maar ongecorrigeerd: vier centra, 279 patiënten, mediane overleving 22 tegen 37 maanden in het voordeel van TACE, TARE-groep met grotere tumoren (4,4 tegen 3,1 cm); waarschijnlijk dezelfde centra als Sanai et al. 2026 (opgenomen); Akinwande (propensity, ook ongunstig) op de pagina'),
    ('10.1016/j.jvir.2018.03.018', GA, 'beschrijvend: NCDB, 1222 TARE-patiënten, mediane overleving 13,3 maanden; geen vergelijking'),
    ('10.1002/cncr.24884', GA, 'historisch (2010): twee cohorten TACE (691) en Y-90 (99), gestratificeerd maar niet gecorrigeerd; nieuwere vergelijkingen op de pagina'),
    ('10.1016/j.crad.2024.01.014', GA, 'één centrum (110), na complete respons minder lokaal recidief na TARE (18% tegen 51,7%); TARE-groep ouder met grotere tumoren; zelfde richting als Padia en Biederman op de pagina'),
    ('10.1007/s00270-021-02777-6', GA, 'reuzen-HCC (107), kleine armen (17 TARE), retrospectief; vooral over ethanolablatie'),
    ('10.54724/lc.2023.e13', GA, 'één centrum, solitair groot HCC TACE tegen TARE; aantallen niet in het abstract; kortere opname na TARE (3,79 tegen 5,92 dagen)'),
    ('10.1007/s12029-020-00502-z', GA, 'SITAR: alleen univariate vergelijking SIRT tegen DEB-TACE, geen verschil; Gogna-meta-analyse op de pagina'),
    ('10.1186/s40001-022-00708-w', GA, 'bridging TARE (44) tegen TACE (87), één centrum: recidief en overleving gelijk; registeranalyses op de pagina zijn groter'),
    ('10.1097/hc9.0000000000000475', GA, 'downstaging na SIRT, 127 patiënten, één centrum: 39% gedownstaged; Sposito (240, vijf centra) op de pagina'),
    ('10.1002/hep.31318', GA, 'transplantatie na Y-90, 207 patiënten, één centrum: 5-jaarsoverleving 77%; geen vergelijking'),
    ('10.1007/s00270-024-03726-9', GA, 'techniek glas tegen hars (195), één centrum, geen verschil in overleving'),
    ('10.1016/j.jvir.2024.10.007', GA, 'techniek: TARE zonder longshuntmeting (100), één centrum'),
    ('10.2217/fon-2017-0566', GA, 'kostenanalyse met 19 TARE-patiënten, één centrum'),
    ('10.1016/j.jvir.2011.08.013', GA, 'klein (73), één centrum, geen verschil in overleving; nieuwere en grotere vergelijkingen op de pagina'),
    ('10.1097/mnm.0000000000000486', GA, 'klein (80), retrospectief, ongecorrigeerd'),
    ('10.1016/j.diii.2019.05.006', GA, 'klein (86, waarvan 23 SIRT), MELD-verloop; surrogaateindpunt'),
    ('10.1097/coc.0000000000001064', GA, 'SBRT (21) tegen Y-90 (63), ongecorrigeerd voor uitgangsverschillen, kosten alleen Medicare'),
    ('10.1002/hep.29480', GA, 'respons als voorspeller van overleving (landmark), geen behandelvergelijking'),
    ('10.2967/jnumed.121.262917', W, 'abstract ontbreekt in de bestanden (NCDB: TARE tegen systemische therapie bij macrovasculaire invasie); relevant voor gevorderd HCC'),
    ('10.1016/j.jvir.2016.12.776', W, 'abstract ontbreekt (SEER: radio-embolisatie tegen best supportive care)'),
]
for doi, besluit, reden in ARCH:
    gz(doi, besluit, reden, 'archief', kaart=K)
schrijf('pipeline/gezien.json', G)

# ---------- 5. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
TAKEN = [
    ('28f87c3ede', "88% komt uit LEGACY (Salem et al., Hepatology 2021; abstracts.json pmid:33739462): 'ORR (best response) was 88.3% (CI: 82.4-92.4)'. De resultaatregel noemt LEGACY bij naam; '24 van 29' staat letterlijk in het RASER-abstract ('24 (83%) of 29 patients'). De taak koppelde 88 aan RASER."),
    ('072508d9de', "36% komt uit DOSISPHERE-01 (Garin et al., 10.1016/S2468-1253(20)30290-9; abstracts.json): 'ten (36% [19-56]) of 28 patients'. HR 0,83 per 100 Gy staat letterlijk in het TARGET-abstract (Lam et al.): 'HR per 100 Gy increase = 0.83'."),
    ('a305c25f90', "Staat in het abstract van PROACTIF (abstracts.json) met middenpunt als decimaalteken: '21·8 months (M) [20·1-23·3]', '57·9%', '26·0 M with ≥200 Gy', '16·8 M', '106/989 (10·7%)'."),
    ('73a73b7a8d', "30,6% staat in het abstract van Tai et al. als 'objective response rate was 30·6% (95% CI 16·4-48·1)'; 58,08% en 16,17% staan letterlijk in het abstract van Mariussi et al. (10.1007/s10620-025-09139-z): 'ORR of 58.08%' en '16.17%' (bijwerkingen van graad 3 tot 4)."),
    ('82f01472d7', "Pitton et al. (latest[44]): het abstract schrijft 'Seven patients died in each group'; de Engelse samenvatting gebruikt nu het cijfer 7, zoals de Nederlandse."),
    ('82eacec49d', "SARAH (core[9]): 40,7% tegen 63,0%, 19,0% tegen 11,6% (p=0,042) en 'betere kwaliteit van leven' staan niet in het abstract; samenvatting in beide talen herschreven met getallen uit het abstract (237/222, HR 1,15, 77% tegen 82%, vermoeidheid 9% tegen 19%, diarree 1% tegen 14%, 19 tegen 12 sterfgevallen); abstract gebruikt middenpunt ('8·0', '9·9', 'p=0·18'). Volledige tekst niet opgehaald. Bewijskracht naar rct3 (fase 3, 25 centra)."),
    ('d4d93d2a1c', "Yu et al. (latest[1]): het abstract noteert p-waarden zonder voorloopnul: 'P = .484' en 'P = .141'."),
    ('600758b4bd', "Wessner et al. (latest[9]): het abstract noteert 'P = .01' en 'P = .03'."),
    ('b885379f9d', "PROACTIF (latest[11]): alle genoemde getallen staan in het abstract met middenpunt als decimaalteken ('13·3%/18·9%/57·9%/5·8%', '35·3%', '21·8', '20·1-23·3', '19·7 M', '30·7 M')."),
    ('899c5f72ee', "Helmberger et al. (latest[15]): 16,1 maanden (14,0 tot 18,3) staat niet in het abstract en is uit de samenvatting gehaald (beide talen); de periode is volgens het abstract 2015 tot 2020 (stond 2017). '14' kwam uit dat bereik. Volledige tekst niet opgehaald."),
    ('8e72f2236f', "HEPAR Primary (latest[33]): '31' staat als 'Thirty-one patients'; '87% multifocaal' en 'graad 3 tot 5 bij hooguit 10%' staan niet in het abstract en zijn vervangen door 'meestal multifocaal' ('mostly multifocal disease') en de ernstige bijwerkingen uit het abstract."),
    ('47d54f5af2', "Tai et al. (latest[36]): in het abstract met middenpunt en voluit: 'ten (28%)', '30·6% (95% CI 16·4-48·1)'."),
    ('17e022721f', "Mazzaferro et al. (latest[46]): het abstract schrijft 'intermediate (n.17) to advanced (n.35) HCC'."),
    ('8ecd7392e9', "belasting.json hcc-tare: opname 'dagbehandeling' ingevuld (Salem et al., Hepatology 2018, 10.1002/hep.29691: 'All treatments were outpatient'). Verdoving, herstel en herhaalbaar bewust leeg: geen abstract van een bron op de pagina noemt die letterlijk."),
    # nieuwe publicaties en kandidaten: besluit in gezien.json
    ('9cd40b86b0', "Narratief overzicht (Cancer Control 2026); afgewezen, in gezien.json."),
    ('bde956b934', "Preprint (Research Square), al afgewezen in gezien.json."),
    ('a891aa3d44', "Editorial zonder abstract (AJR 2026); afgewezen, in gezien.json."),
    ('18e67fe8d6', "Narratief overzicht SBRT; afgewezen (buiten IR), in gezien.json."),
    ('90ad9f829d', "Narratief overzicht radiation segmentectomy (Br J Radiol 2026); afgewezen, pagina heeft al twee overzichten."),
    ('58e13a59c3', "Retrospectieve, ongecorrigeerde vergelijking radiation segmentectomy (20) tegen MWA (40); afgewezen als zwak bewijs, in gezien.json."),
    ('e6de37124d', "Narratief overzicht locoregionale behandeling (Abdom Radiol); niet opgenomen op hcc-tare (pagina heeft al twee overzichten). Niet in gezien.json gezet: het overzicht gaat ook over TACE en ablatie, zodat hcc-tace en hcc-ablatie het zelf kunnen beoordelen."),
    ('5213fc3282', "Voorspellingsmodel REILD (machine learning); afgewezen, in gezien.json."),
    ('7123739b95', "Kleine serie fibrolamellair HCC (7); afgewezen, in gezien.json."),
    ('6092d58464', "Prognostische scores na TARE (86, één centrum); afgewezen, in gezien.json."),
    ('b04a4496e8', "Planningstechniek SPECT/ceCT; afgewezen, in gezien.json."),
    ('817d5f260a', "In vitro; afgewezen, in gezien.json."),
    ('36e8d73199', "Enquête over de praktijk in Noord-Amerika en Europa (Curr Oncol 2026), geen uitkomsten; staat al als afgewezen in gezien.json (2026-12-25)."),
    ('1c8a15af14', "Opgenomen in latest (Zamani et al., ESMO Gastrointest Oncol 2026) en als uitkomstregel in res_groepen vroeg."),
    ('855d109c56', "Narratief overzicht immuunmodulatie; afgewezen, in gezien.json."),
    ('0fd255a363', "Narratief overzicht leverfunctie; afgewezen, in gezien.json."),
    ('e6753859dd', "In vitro (cellijnen); afgewezen, in gezien.json."),
    ('bb17b8c747', "Congresabstract fase 1/2 (40) met koolstofmicrosferen, geen gerandomiseerde studie of meta-analyse; afgewezen, volledige publicatie afwachten."),
    ('bfb3c52508', "Narratief overzicht extrahepatische arteriën; afgewezen, in gezien.json."),
    ('a024030969', "Narratief overzicht dosimetrie (Korean J Radiol 2025); afgewezen, pagina heeft al twee overzichten."),
    ('133131bb65', "Consensus over de opzet van trials (Gut 2026), geen klinische aanbeveling; afgewezen, in gezien.json."),
    ('3a7e138c45', "Algemene primer interventieoncologie (CA Cancer J Clin 2025), al als gezien_archief in gezien.json; niet opgenomen op hcc-tare (pagina heeft al twee TARE-specifieke overzichten)."),
    ('044bc0384a', "Eén centrum, 142 patiënten; afgewezen als zwak bewijs, in gezien.json."),
    ('7646e52e8f', "Klein (28), één centrum; afgewezen, Gabr et al. 2021 opgenomen."),
    ('bb737964ff', "Staat al op de pagina (Choi et al., Eur Radiol 2026, latest); als opgenomen in gezien.json gezet."),
    ('5cb4b774d5', "Preklinisch overzicht hydrogels, al afgewezen in gezien.json."),
    ('fc59a7d831', "Narratief overzicht combinatiebehandelingen; afgewezen, in gezien.json."),
    ('b21cc190fc', "Narratief overzicht microsferen; afgewezen, in gezien.json."),
    ('00446192cd', "Opgenomen in latest (Gabr et al., Eur J Nucl Med Mol Imaging 2021)."),
    ('4ff679430a', "Internationale aanbevelingen voor gepersonaliseerde SIRT met harsmicrosferen: staat in gezien.json als uitgesteld (crc-tare); voor hcc-tare niet opgenomen, procedurele consensus zonder uitkomsten."),
    ('7e563b5d30', "Translationeel (immuunprofiel na Y-90); afgewezen, in gezien.json."),
    ('88f65c0a3d', "Prospectief maar niet gerandomiseerd en ongecorrigeerd (56 patiënten); afgewezen, de pilot-RCT van Kolligs et al. over kwaliteit van leven staat op de pagina."),
]
for i, r in TAKEN:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
        klaar.add(i)
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 6. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['opname'].get('waarde'):
    bk['opname'] = {"waarde": "dagbehandeling",
                    "toelichting": "\"All treatments were outpatient, with a median one treatment per patient\" bij 1000 patiënten (Salem et al., Hepatology 2018)",
                    "bron": "https://doi.org/10.1002/hep.29691"}
schrijf('pipeline/belasting.json', B)

# ---------- 7. populatie-correcties.json ----------
PC = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
POP = [
    (TRAN, {"geen": True, "bewijs": ["Among 7398 LT recipients"]}),
    (SANAI, {"geen": True, "bewijs": ["We analyzed patients treated with TARE (n=135) or TACE (n=177) at four tertiary centers."]}),
    (ZAMANI, {"nmax": 1, "bewijs": ["utilized 90Y as the primary option for BCLC-A solitary, unresectable HCC >3 cm and as a secondary option for HCC <3 cm"]}),
    (KIMJ, {"gmin": 5.0, "nmax": 1, "bewijs": ["initially treated with either resection (n = 500) or TARE (n = 57) for large (≥5 cm), single nodular HCC"]}),
    (KIMHC, {"gmin": 5.0, "bewijs": ["Patients with Liver Cancer ≥5 cm", "The remaining 76 patients (median tumor size, 8.3 cm)"]}),
    (GABR, {"gmax": 8.0, "nmax": 1, "bewijs": ["Inclusion criteria were treatment-naïve solitary HCC ≤ 8 cm and Child-Pugh A liver status"]}),
    ('https://doi.org/10.1097/hep.0000000000001801', {"geen": True, "bewijs": ["Consecutive patients with HCC and PVTT treated with TARE (2010-2023) at 5 Italian transplant centers were included."]}),
    (HELM, {"geen": True, "bewijs": ["This is a combined analysis of 615 HCC patients treated with TARE between 2015 and 2020."]}),
]
for u, v in POP:
    k = norm(u)
    if k not in PC['pubs']:
        PC['pubs'][k] = dict(v, door=door)
schrijf('pipeline/populatie-correcties.json', PC)

# ---------- 8. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(TRAN), ["tace", "tare"], "complete pathologische respons na Y-90 tegen TACE (en ablatie) in het UNOS-register, multivariabel gecorrigeerd"),
    (norm(SANAI), ["tace", "tare"], "leverdecompensatie na TARE tegen TACE, multivariabel; vier centra"),
    (norm(KIMJ), ["tare", "chirurgie"], "TARE tegen resectie bij groot solitair HCC, IPTW"),
    (norm(KIMHC), [], "techniekvariant binnen TARE (planning en behandeling op één dag tegen meerdere dagen)"),
    (norm(GABR), [], "dosis tegen necrose binnen radiation segmentectomy, geen behandelvergelijking"),
    (norm(ZAMANI), [], "eenarmig cohort"),
    ('doi.org/10.1016/j.jvir.2026.108926', ["tare", "tace+ablatie"], "radiation segmentectomy tegen TACE met microwave-ablatie, ongecorrigeerd; automatisch ten onrechte als TACE tegen chirurgie herkend"),
    ('doi.org/10.3390/cancers18132039', [], "yttrium-90 tegen holmium-166, techniekvergelijking binnen radio-embolisatie"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
