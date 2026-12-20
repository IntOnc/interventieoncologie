#!/usr/bin/env python3
# Kaartenronde 2026-12-20 (werker 3), pagina histotripsie, plus vijf getal_herleiden-taken van andere kaarten.
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen:
# - Liu et al., Surgery 2026 (10.1016/j.surg.2026.110084): abstract in data/bronnen/nieuw.json.
# - Abi-Jaoudeh et al., AJR 2026 (10.2214/ajr.26.34627): abstract in data/bronnen/nieuw.json (overzicht, geen getallen).
# - Sears et al., JAMA Netw Open 2026: research letter zonder abstract; getallen bevestigd via ASCO Post en
#   News-Medical (zie taken-afgehandeld).
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-20'
K = 'histotripsie'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    with open(p, 'w', encoding='utf-8') as f:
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
    return u.rstrip('/')


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
LIU = 'https://doi.org/10.1016/j.surg.2026.110084'
AJR = 'https://doi.org/10.2214/ajr.26.34627'
nieuw = [
    (
        ["Histotripsy for neuroendocrine liver metastases: Early single-institution outcomes and safety",
         "Surgery · apr 2026", LIU,
         "<b>Opzet:</b> retrospectieve analyse in één centrum van de eerste 32 opeenvolgende patiënten in een neuro-endocriene praktijk die histotripsie van ten minste één levertumor kregen; 27 hadden een neuro-endocriene tumor, bij de meesten werd de leverziekte maar gedeeltelijk behandeld. <b>Resultaten:</b> alle 19 tumoren die volledig behandeld werden toonden een complete respons; gedeeltelijk behandelde tumoren bleven stabiel; majeure bijwerkingen waren acute nierschade bij 3 patiënten en 1 overlijden na de behandeling door ademhalingsproblemen bij onderliggend longlijden. <b>Conclusie:</b> tumorcontrole als de hele tumor wordt behandeld, maar tumorafbraak kan nierschade geven; de auteurs adviseren selectie op nierrisico, een beperkt behandelvolume per sessie en bewaking van urineproductie en urinekleur. <b>Kanttekening:</b> klein, retrospectief en zonder vergelijkingsgroep.",
         202604, "Liu et al.", {"d": "retro", "n": 32, "mc": 0, "cmp": 0, "t": "C"}],
        ["Histotripsy for neuroendocrine liver metastases: Early single-institution outcomes and safety",
         "Surgery · Apr 2026", LIU,
         "<b>Design:</b> single-centre retrospective analysis of the first 32 consecutive patients in a neuroendocrine practice who underwent histotripsy of at least one liver tumour; 27 had a neuroendocrine tumour, most with only partial treatment of their liver disease. <b>Results:</b> all 19 tumours treated with full-coverage intent showed a complete response; partially treated tumours remained stable; major adverse events were acute kidney injury in 3 patients and 1 death after treatment from respiratory distress in the setting of underlying respiratory compromise. <b>Conclusion:</b> tumour control when the whole tumour is treated, but tumour histolysis can cause kidney injury; the authors advise selecting patients on kidney injury risk, limiting treated volume per session and monitoring urine output and colour. <b>Caveat:</b> small, retrospective and without a comparison group.",
         202604, "Liu et al.", {"d": "retro", "n": 32, "mc": 0, "cmp": 0, "t": "C"}],
    ),
    (
        ["Histotripsy for Liver Tumor Ablation and Beyond: AJR Expert Panel Narrative Review",
         "American Journal of Roentgenology · jun 2026", AJR,
         "<b>Opzet:</b> narratief overzicht van een expertpanel van het American Journal of Roentgenology over histotripsie van levertumoren: preklinische basis, klinisch bewijs, techniek en patiëntselectie, mogelijke immunomodulatie en toepassingen buiten de lever. <b>Inhoud:</b> het klinische bewijs betreft technische prestaties, veiligheid en vroege respons (binnen 3 maanden) in kleine, sterk geselecteerde groepen; bewijs van het hoogste niveau met langetermijnuitkomsten ontbreekt, terwijl directe marketing aan patiënten de invoering heeft versneld. <b>Betekenis:</b> evenwichtig startpunt voor wie histotripsie wil invoeren of patiënten voorlicht.",
         202606, "Abi-Jaoudeh et al.", {"d": "review", "mr": 1, "t": "B"}],
        ["Histotripsy for Liver Tumor Ablation and Beyond: AJR Expert Panel Narrative Review",
         "American Journal of Roentgenology · Jun 2026", AJR,
         "<b>Design:</b> narrative review by an American Journal of Roentgenology expert panel on histotripsy of liver tumours: preclinical background, clinical evidence, technique and patient selection, potential immunomodulation and extrahepatic applications. <b>Content:</b> the clinical evidence concerns technical performance, safety and early response (within 3 months) in small, highly selected populations; level 1 evidence with long-term oncologic outcomes is lacking, while direct-to-patient marketing has accelerated adoption. <b>Meaning:</b> a balanced starting point for those introducing histotripsy or counselling patients.",
         202606, "Abi-Jaoudeh et al.", {"d": "review", "mr": 1, "t": "B"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)

# ---------- 2. Tekstwijzigingen ----------
def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == oud:
            lst[i] = nieuw_
            return True
        if s == nieuw_:
            return True
    print('NIET GEVONDEN:', oud[:80])
    return False

# (a) results: acute nierschade aangevuld met de neuro-endocriene serie
vervang_lijst(nl['results'],
    "Acute nierschade na <b>6,2%</b> van 146 procedures in vijf centra, waarvan twee patiënten overleden (SIR-graad 5) (Poe et al., J Vasc Interv Radiol 2026).",
    "Acute nierschade na <b>6,2%</b> van 146 procedures in vijf centra, waarvan twee patiënten overleden (SIR-graad 5) (Poe et al., J Vasc Interv Radiol 2026); in een serie met neuro-endocriene levermetastasen bij 3 van 32 patiënten (Liu et al., Surgery 2026).")
vervang_lijst(en['results'],
    "Acute kidney injury after <b>6.2%</b> of 146 procedures at five centres, with two deaths (SIR grade 5) (Poe et al., J Vasc Interv Radiol 2026).",
    "Acute kidney injury after <b>6.2%</b> of 146 procedures at five centres, with two deaths (SIR grade 5) (Poe et al., J Vasc Interv Radiol 2026); in a series of neuroendocrine liver metastases in 3 of 32 patients (Liu et al., Surgery 2026).")

# (b) res_groepen veiligheid: zelfde aanvulling in de regel acute nierschade
for taal, oud, nieuw_ in (
    (nl, "9 van 146 procedures in vijf centra, twee patiënten overleden (Poe et al., J Vasc Interv Radiol 2026)",
         "9 van 146 procedures in vijf centra, twee patiënten overleden (Poe et al., J Vasc Interv Radiol 2026); 3 van 32 patiënten met neuro-endocriene levermetastasen (Liu et al., Surgery 2026)"),
    (en, "9 of 146 procedures at five centres, two patients died (Poe et al., J Vasc Interv Radiol 2026)",
         "9 of 146 procedures at five centres, two patients died (Poe et al., J Vasc Interv Radiol 2026); 3 of 32 patients with neuroendocrine liver metastases (Liu et al., Surgery 2026)")):
    for g in taal['res_groepen']:
        for r in g.get('regels', []):
            if r.get('b') == oud:
                r['b'] = nieuw_

# (c) lim[0]: de beperking van behandelvolume per sessie ook door Liu et al. onderbouwd
vervang_lijst(nl['lim'],
    "Grotere tumoren en meerdere of overlappende behandelingen in één sessie: alleen in cohorten beschreven en geassocieerd met nierschade (Poe et al., J Vasc Interv Radiol 2026).",
    "Grotere tumoren en meerdere of overlappende behandelingen in één sessie: alleen in cohorten beschreven en geassocieerd met nierschade; auteurs adviseren het behandelvolume per sessie te beperken (Poe et al., J Vasc Interv Radiol 2026; Liu et al., Surgery 2026).")
vervang_lijst(en['lim'],
    "Larger tumours and multiple or overlapping treatments in one session: only described in cohorts and associated with kidney injury (Poe et al., J Vasc Interv Radiol 2026).",
    "Larger tumours and multiple or overlapping treatments in one session: only described in cohorts and associated with kidney injury; authors advise limiting treated volume per session (Poe et al., J Vasc Interv Radiol 2026; Liu et al., Surgery 2026).")

# (d) toon: crit[2] gaf de conclusie van de auteurs weer als oordeel van de site
vervang_lijst(nl['crit'],
    "Een voldoende lange levensverwachting: een 30-dagenmortaliteit van 11,1% in de Amerikaanse praktijk wijst op twijfelachtige selectie (Sears et al., JAMA Netw Open 2026).",
    "Een voldoende lange levensverwachting: bij een 30-dagenmortaliteit van 11,1% in de Amerikaanse praktijk zetten de auteurs vraagtekens bij de patiëntselectie (Sears et al., JAMA Netw Open 2026).")
vervang_lijst(en['crit'],
    "A sufficiently long life expectancy: a 30-day mortality of 11.1% in US practice points to questionable selection (Sears et al., JAMA Netw Open 2026).",
    "A sufficiently long life expectancy: with a 30-day mortality of 11.1% in US practice, the authors question patient selection (Sears et al., JAMA Netw Open 2026).")

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G}
def gz(doi, titel, besluit, reden, bron='nieuw', kaart=K, pmid=None):
    if doi.lower() in al:
        return
    e = {"doi": doi, "titel": titel, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron}
    if pmid:
        e["pmid"] = pmid
    G.append(e); al.add(doi.lower())

gz('10.1016/j.surg.2026.110084', 'Histotripsy for neuroendocrine liver metastases: Early single-institution outcomes and safety.', 'opgenomen', 'retrospectief, 32 patiënten; geverifieerd in abstract; ongunstig veiligheidssignaal (acute nierschade 3 van 32); latest')
gz('10.2214/ajr.26.34627', 'Histotripsy for Liver Tumor Ablation and Beyond: AJR Expert Panel Narrative Review', 'opgenomen', 'overzichtsartikel van expertpanel, evenwichtig; latest als review (mr); referenties niet nagelopen (OpenAlex onbereikbaar)')
gz('10.1007/s00270-026-04569-2', 'Acute Kidney Injury, Vascular Complications, and Deaths after Hepatic Malignancy Histotripsy: An Analysis of FDA MAUDE Database Reports', 'wacht_op_index', 'abstract ontbreekt; mogelijk tweede MAUDE-analyse naast Kundu et al. (Radiology 2026)')
gz('10.1016/j.hpb.2026.07.008', 'Histotripsy for liver malignancies: the imperative for disease-specific stratification and portal vein safety', 'wacht_op_index', 'abstract ontbreekt; waarschijnlijk commentaar')
gz('10.1245/s10434-026-20604-5', 'Histotripsy for Liver Tumors: Breakthrough or Hype?', 'wacht_op_index', 'abstract ontbreekt; waarschijnlijk commentaar bij Sears et al.')
gz('10.1080/02656736.2025.2603108', 'Vascular complications following histotripsy of hepatocellular carcinoma.', 'wacht_op_index', 'abstract ontbreekt; mogelijk de vasculaire serie uit Temperley et al.', bron='archief')
gz('10.1016/j.jvir.2025.06.002', 'Hyperprogression and Systemic Metastasis of Cholangiocarcinoma after Histotripsy Therapy.', 'wacht_op_index', 'abstract ontbreekt; titel wijst op casus', bron='archief')
gz('10.1016/j.jceh.2026.103699', 'Emerging Role of Histotripsy in the Management of Hepatic Malignancies: A Systematic Review.', 'afgewezen', 'geen getallen: systematische review zonder gepoolde uitkomsten in het abstract; kaart heeft al twee systematische reviews')
gz('10.1007/s12029-026-01632-6', 'Histotripsy for Liver Malignancies: A Systematic Review of the Existing Literature.', 'gezien_archief', 'derde systematische review (10 studies), alleen bereiken (technisch succes 68,8% tot 100%); dezelfde studies als Wehrle en Kimura op de kaart', bron='archief')
gz('10.2147/jhc.s630056', 'Histotripsy for Hepatocellular Carcinoma in Asia-Pacific: Current Evidence, Evidence Gaps, and Future Research Priorities', 'gezien_archief', 'gestructureerd narratief overzicht HCC; geen nieuwe primaire studies; overzichtsplaats gegeven aan AJR-expertpanel')
gz('10.1002/cncr.70547', 'Where does histotripsy fit into hepatocellular carcinoma care?', 'gezien_archief', 'narratief overzicht HCC zonder eigen data; AJR-expertpanel gekozen als overzicht')
gz('10.3390/cancers18182931', 'Histotripsy Outcomes for Primary and Metastatic Hepatic Disease', 'gezien_archief', 'narratief overzicht zonder eigen data')
gz('10.4292/wjgpt.126397', 'Histotripsy for selected gastrointestinal liver metastases: Current evidence, patient selection and responsible adoption.', 'gezien_archief', 'narratief overzicht zonder eigen data (taak noemde het ten onrechte meta-analyse)')
gz('10.1093/bjr/tqag047', 'Early adoption of image-guided histotripsy therapy in interventional oncology: challenges and opportunities in the United Kingdom', 'gezien_archief', 'narratief overzicht over invoering in de NHS, geen uitkomstdata')
gz('10.1148/radiol.254050', 'Histotripsy for Hepatocellular Carcinoma: From Bench to Bedside', 'afgewezen', 'zwak bewijs: narratief overzicht dat alleen de gunstige post-hoc-lokale controle (90%) noemt')
gz('10.1200/jco-26-00174', 'Histotripsy and the IDEAL Framework: A Clarion Call for the Responsible and Evidence-Based Application of New Technology', 'afgewezen', 'editorial zonder eigen data')
gz('10.21037/qims-2025-1137', 'Prospects for clinical translation of histotripsy in liver applications: a systematic review based on preclinical studies.', 'afgewezen', 'diermodel: systematische review van preklinische studies')
gz('10.1016/j.gassur.2024.05.038', 'Histotripsy - hype or hope? Review of innovation and future implications.', 'afgewezen', 'zwak bewijs: narratief overzicht', bron='archief')
gz('10.3390/jcm14186391', 'Surgery Without Scalpel: Histotripsy as a Non-Invasive and Non-Thermal Modality for Liver Tumor Ablation.', 'afgewezen', 'zwak bewijs: narratief overzicht', bron='archief')
gz('10.35772/ghm.2026.01110', 'First clinical implementation of histotripsy for liver tumors in Japan.', 'afgewezen', 'case report: twee patiënten')
gz('10.35772/ghm.2026.01117', 'Clinical research on emerging medical technologies in Japan: Implementation, evaluation, and evidence generation.', 'afgewezen', 'editorial')
gz('10.1097/js9.0000000000004070', 'First FDA approved experience with histotripsy for liver cancer management', 'afgewezen', 'zwak bewijs: retrospectief, 27 patiënten, korte follow-up; kaart heeft grotere series', bron='eigen')
for doi, t in [
    ('10.1016/j.jvir.2026.108147', 'Abstract No. 133 Insights from the FDA MAUDE Database on the Adverse Events Related to the Use of Histotripsy Device'),
    ('10.1016/j.jvir.2026.108369', 'Abstract No. 339 Radiomic Signal Changes Following Histotripsy Ablation of Metastatic Hepatic Lesions'),
    ('10.1016/j.jvir.2026.108468', 'Abstract No. 560 Longer-term Outcomes Post Histotripsy of Liver Tumors: Lessons Learned and Next Steps'),
    ('10.1016/j.jvir.2026.108149', 'Abstract No. 135 Hepatic Histotripsy of Central Tumors: Retrospective Analysis of the First 10 Cases for Safety'),
    ('10.1016/j.ijrobp.2026.06.891', 'A Prospective Pilot Trial of Multimodality Local Therapy Incorporating Histotripsy for Metastatic Pancreatic Ductal Adenocarcinoma'),
    ('10.1016/j.annonc.2026.08.2277', '1986P iFOCUS: A phase I study of immune checkpoint inhibition boosted by histotripsy in patients with metastatic solid tumours'),
    ('10.1016/j.annonc.2026.08.1183', '998eTiP ECHO-CRC: Evaluation of circulating immune response after histotripsy in colorectal cancer'),
]:
    gz(doi, t, 'afgewezen', 'congresabstract zonder abstracttekst of volledige publicatie')
gz('10.1016/j.jvir.2026.108716', 'Abstract No. LBA17 Histotripsy-induced acute kidney injury following liver tumor treatment: A preliminary report of 8 cases', 'afgewezen', 'dubbel: congresabstract van Poe et al. (J Vasc Interv Radiol 2026, 9 gevallen) op de kaart')
gz('10.1016/j.hpb.2026.04.028', 'LOCAL TUMOR CONTROL OF LIVER TUMORS AFTER HISTOTRIPSY: THE FIRST NATIONAL MULTI-CENTER STUDY', 'afgewezen', 'dubbel: congresabstract van Wehrle et al. (JCO Oncol Pract 2025) op de kaart')
for doi, t, r in [
    ('10.1093/noajnl/vdaf156', 'Applications of transcranial focused ultrasound for primary brain tumors.', 'buiten kaart: transcraniële gefocuste echografie bij hersentumoren, narratief overzicht'),
    ('10.1080/02656736.2026.2685123', 'Histotripsy for renal cell carcinoma: from animal studies to clinical application', 'buiten kaart: nier, narratief overzicht'),
    ('10.1177/17562872261485822', 'Histotripsy for Renal Tumours: A narrative review of preclinical and early clinical evidence.', 'buiten kaart: nier, narratief overzicht'),
    ('10.1007/s00270-025-04023-9', 'Early Clinical Histotripsy Treatment of Renal Cell Carcinoma.', 'buiten kaart: nier, vroege klinische ervaring'),
    ('10.1200/jco.2026.44.16_suppl.e13700', 'National trends and in-hospital outcomes of intracoronary imaging during percutaneous coronary intervention', 'geen oncologie IR'),
    ('10.1177/09287329261436641', 'The application of overlapping microwave ablation in liver tumor therapy: A review.', 'zwak bewijs: narratief overzicht microwave, geen histotripsie'),
    ('10.3174/ajnr.a9685', 'Transcranial Focused Ultrasound: Established and Emerging Applications in Neurosciences.', 'buiten kaart: neurologie'),
    ('10.1080/02688697.2026.2733175', 'Intracranial focused ultrasound and litt.', 'buiten kaart: neurochirurgie'),
]:
    gz(doi, t, 'afgewezen', r, kaart=None)
for doi, t in [
    ('10.1080/02656736.2026.2674957', 'Low-intensity histotripsy based on acoustically-responsive scaffolds for tumor mechanical destruction and immune response'),
    ('10.1245/s10434-026-20578-4', 'Ultrasound-Guided Histotripsy for Non-Invasive Treatment of Ex Vivo Soft Tissue Tumors: Preclinical Feasibility Study'),
    ('10.1245/s10434-026-20672-7', 'ASO Visual Abstract: Ultrasound-guided Histotripsy for Non-invasive Treatment of Ex Vivo Soft Tissue Tumors'),
    ('10.1038/s41598-026-48331-7', 'Histotripsy dose impacts tumor cellular damage and treatment outcomes in a preclinical model of hepatocellular carcinoma'),
    ('10.1038/s41598-026-62578-0', 'Histology-validated quantitative MRI assessment of non-thermal focused ultrasound ablation.'),
    ('10.1109/tuson.2026.3744410', 'Boiling Histotripsy with 1.1/3.3 MHz Dual-Frequency Inducing Long-Duration Anti-Tumor Immunity in Mice Breast Cancer.'),
    ('10.1088/2057-1976/aeb425', 'Low-duty-cycle pulsed ultrasound for ex vivo liver tissue ablation'),
    ('10.64898/2026.09.18.752667', 'Histotripsy-induced vascular remodeling in the tumor microenvironment enhances local and off-target intratumoral drug delivery'),
    ('10.1016/j.ultrasmedbio.2026.05.017', 'Boiling Histotripsy Ex Vivo in Human Liver Metastases of Various Origin.'),
    ('10.7150/thno.132091', 'Converting focused ultrasound-based boiling histotripsy into a systemic cancer vaccine using antigen-capturing microparticles'),
    ('10.1021/acsnanomed.6c00137', 'Engineered Mesoporous Silica Nanoparticles Enhance Tumor Tissue Destruction and Modulate Tumor-Associated Macrophages'),
    ('10.1002/jum.70560', 'In Vitro and in Vivo Characterization of a Miniature Histotripsy Platform Developed for Endoscopic or Laparoscopic Cancer Treatment'),
    ('10.1002/advs.76722', 'Immediate Growth Control in Response to Boiling Histotripsy is Prognostic for Intratumoral Immune Activation.'),
    ('10.21203/rs.3.rs-9717731/v1', 'A systematic comparison of cavitation regimes and histotripsy efficiency across pulse duration and repetition rate'),
    ('10.1016/j.acra.2026.05.010', 'Quantification of Histotripsy Dosage Using Machine Learning-Enhanced Ultrasound Imaging Analysis: Correlation with Histology'),
    ('10.1016/j.ultrasmedbio.2026.04.023', 'Toward Autonomous Histotripsy: Integrating Deep Learning Segmentation With Robotic Control for Glioblastoma.'),
    ('10.1038/s41598-026-42319-z', 'The first limb-sparing use of histotripsy for canine osteosarcoma.'),
    ('10.64898/2026.01.30.702878', 'Histotripsy-initiated immune response synergizes with chemotherapy in a neuroblastoma murine model.'),
    ('10.3389/fneur.2025.1727225', 'Preclinical studies of histotripsy for intracranial tumors.'),
    ('10.3389/fvets.2025.1652469', 'Assessment of histotripsy as a bone-sparing tumor ablation technique in ex vivo osteosarcoma tumor-affected limbs.'),
    ('10.3390/cancers18081249', 'Histotripsy-Initiated Immune Response Synergizes with Chemotherapy in a Neuroblastoma Murine Model'),
    ('10.3390/cancers18040622', 'First Report of Histotripsy-Induced Survival Benefit in Murine Glioblastomas'),
    ('10.3390/cancers18152432', 'Safe and Effective Histotripsy Ablation of Human Liver Tumors in a Genetically Modified Porcine Model'),
    ('10.3390/cancers18152511', 'Immunological and Clinical Outcomes Associated with Histotripsy Ablation in Spontaneously Occurring Canine Osteosarcoma'),
    ('10.3389/fonc.2026.1807753', 'Histotripsy treatment reduces tumor burden and extends survival in an orthotopic mouse model of osteosarcoma'),
]:
    gz(doi, t, 'afgewezen', 'diermodel of preklinisch (ex vivo, in vitro of techniek)', kaart=None)
for doi, t in [
    ('10.3389/fimmu.2026.1969957', 'Contrast enhanced ultrasound and tumor immunity in hepatocellular carcinoma.'),
    ('10.3389/fimmu.2026.1858144', 'Histotripsy in tumor therapy: advances in non-thermal mechanical ablation, immune modulation, and clinical translation.'),
    ('10.1097/md.0000000000049082', 'Research progress on the antitumor immune regulation mechanisms and combined treatment strategies of histotripsy: A review'),
    ('10.2147/ijn.s608052', 'Nanoplatforms-Enhanced High-Intensity Focused Ultrasound for Cancer Immunotherapy.'),
    ('10.1016/j.canlet.2026.218539', 'Biological effects of ultrasonic cavitation in cancer therapy: from physics to mechanobiology.'),
    ('10.1002/smo2.70098', 'Harnessing the nonthermal effects of ultrasound for cancer treatment: From mechanisms to applications.'),
    ('10.1109/mpuls.2025.3640860', 'Bubbling Tumors Into Oblivion.'),
    ('10.3390/cancers18152460', 'Beyond Ablation: A Review of Immune Responses Across Focused Ultrasound Modalities'),
    ('10.3390/cancers18040574', 'Focused Ultrasound in Pancreatic Ductal Adenocarcinoma: Mechanisms, Preclinical Evidence, and Emerging Clinical Applications'),
]:
    gz(doi, t, 'afgewezen', 'zwak bewijs: mechanistisch of preklinisch overzicht', kaart=None)
for doi, t in [
    ('10.1155/crom/4245816', 'Observed Immune Response Following Histotripsy in Metastatic Hepatocellular Carcinoma.'),
    ('10.1007/s00270-026-04643-9', 'Integrating Histotripsy into Chemoimmunotherapy for Oligometastatic Recurrent Extrahepatic Cholangiocarcinoma: Case Report'),
    ('10.3892/ol.2026.15451', 'High-intensity focused ultrasound in the multimodal treatment of colorectal cancer liver metastases: A case report.'),
    ('10.3389/fonc.2026.1782397', 'Histotripsy for multifocal breast cancer liver metastases with early complete metabolic response: a case report'),
    ('10.3389/fonc.2026.1740407', 'Complete response in unresectable HER2+ cholangiocarcinoma with histotripsy and systemic therapy followed by liver transplantation'),
    ('10.3389/fonc.2025.1721814', 'Histotripsy for portal vein tumor thrombus in a patient with hepatocellular carcinoma: a case report.'),
    ('10.3389/fonc.2026.1845584', 'Case Report: Sequential high-intensity focused ultrasound and focused ultrasound for cervical and vaginal low-grade squamous intraepithelial lesions'),
]:
    gz(doi, t, 'afgewezen', 'case report', kaart=None)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('c4b985464f', "94,1% staat letterlijk in het abstract van Wehrle et al., eClinicalMedicine 2026 (10.1016/j.eclinm.2026.103926): 'pooled technical success rate was 94.1%'; de regel noemt beide reviews, de taak koppelde het getal aan de HPB-review."),
    ('e40f281ab4', "Research letter zonder abstract (abstracts.json heeft alleen een zin). 972 patiënten, 69,8% metastasen, 1,2% acute nierschade en 30-dagenmortaliteit 11,1% staan letterlijk in het verslag van ASCO Post (aug 2026); 972 patiënten, 11% binnen 30 dagen overleden en bijna 70% metastasen bevestigd door News-Medical (sep 2026). Volledige tekst op jamanetwork.com niet opgehaald (toestemming niet verleend)."),
    ('1739955143', "Zelfde research letter als e40f281ab4: 972, 69,8%, 26,7% colorectaal, 12,4% pancreas, 1,2% acute nierschade en 11,1% 30-dagenmortaliteit letterlijk in ASCO Post (aug 2026); 972, 11% en bijna 70% bevestigd door News-Medical."),
    ('ddcff5faba', "'11' staat in het abstract uitgeschreven: 'Eleven tumors were targeted in the 8 patients'."),
    ('c21fd4b877', "43% komt uit Fintelmann et al., J Vasc Interv Radiol 2016 (PMID 26724964), abstract: 'HC occurred in 31 sessions (43%)' (data/archief/screening/2016.json); de regel noemt Welch et al. (Radiology 2011) alleen voor p=0,034, dat in dat abstract staat."),
    ('00977ec87c', "4,3% staat in het abstract van ICE3 (Fine et al., 10.1245/s10434-024-16181-0): 'the IBTR rate at 5 years was 4.3%'; 3,64% in het abstract van FROST (Holmes et al., 10.1245/s10434-025-18991-2): 'the 5-year ipsilateral breast tumor recurrence rate (IBTR) was 3.64% overall'. De taak koppelde de getallen aan de meta-analyse van Tan et al."),
    ('f8d69cf759', "95% en 44 maanden staan in het abstract van Ahmed et al., Cancers 2026 (10.3390/cancers18121997, PMID 42352529; data/archief/screening/2026.json): 'Primary and secondary technique efficacy were 95% (76/80) and 99% (79/80)' en 'Median OS was 44 months'. De taak koppelde de getallen aan Schullian et al. (CVIR 2021)."),
    ('f9900234ec', "92% staat in de volledige tekst van MOTION (Jennings et al., Radiol Imaging Cancer 2021), PMC8011449: 'the majority of participants achieved palliation (92% [59 of 64] of intention-to-treat participants)'."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
B['kaarten'][K] = {
    "opname": {"waarde": "1 nacht", "toelichting": "\"All patients were discharged within 36 h.\" (26 patiënten met levermetastasen)", "bron": "https://doi.org/10.1007/s00270-025-04183-8"},
    "verdoving": {"waarde": "narcose", "toelichting": "\"Treatments were performed under general anesthesia\"", "bron": "https://doi.org/10.1097/js9.0000000000003856"},
    "herstel": {"waarde": None, "toelichting": "", "bron": None},
    "herhaalbaar": {"waarde": "ja", "toelichting": "\"Two patients ... received repeat treatment between POD30 and POD90, both converted to complete response.\"", "bron": "https://doi.org/10.1200/op-25-00550"},
}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    ('doi.org/10.1080/02656736.2022.2112309', {"gmed": 1.4, "bewijs": ["with an average targeted tumor diameter of 1.4 cm"]}),
    ('doi.org/10.1097/sla.0000000000006720', {"geen": True}),
    ('doi.org/10.1016/j.eclinm.2026.103926', {"geen": True}),
    ('doi.org/10.1016/j.hpb.2026.06.015', {"geen": True}),
    ('doi.org/10.1001/jamanetworkopen.2026.27493', {"geen": True}),
    ('doi.org/10.1016/j.jvir.2026.108882', {"geen": True}),
    ('doi.org/10.1016/j.surg.2026.110084', {"geen": True}),
]:
    if u not in P['pubs']:
        v = dict(v); v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
if 'doi.org/10.1016/j.surg.2026.110084' not in V['pubs']:
    V['pubs']['doi.org/10.1016/j.surg.2026.110084'] = {"vs": [], "reden": "eenarmige serie histotripsie, geen vergelijkende arm", "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
