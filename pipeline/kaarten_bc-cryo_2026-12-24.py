#!/usr/bin/env python3
# Kaartenronde 2026-12-24, pagina bc-cryo (cryoablatie van vroeg mammacarcinoom),
# plus getal_herleiden-taken c0b59a933a (adrenal-ablatie) en 76c429b661 (cca-biliair) en belasting_invullen bc-cryo.
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - Khan et al., Ann Surg Oncol 2022 (10.1245/s10434-022-12570-5): data/archief/screening/2022.json.
#   Kosten $2221.70 versus $16,896.50 -> 1 - 2221.70/16896.50 = 86,9%, afgerond naar beneden "ruim 85%".
# - Garrett et al., Radiographics 2026 (10.1148/rg.260039): data/bronnen/nieuw.json (overzicht, geen getallen).
# - Pusceddu et al., BioMed Res Int 2017: data/bronnen/abstracts.json (herhaalbaarheid, belasting.json).
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'bc-cryo'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    # schrijf terug zoals het bestand al geschreven is (met of zonder slotregel)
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

ARCHIEF = [
    ('10.1148/ryai.250600', '41949457', 'Clinic-aligned Dual Distillation of Video and Image Foundation Models for Automated Breast Cancer US Diagnosis.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1002/mco2.70826', '42404588', 'Development and Validation of a Pathomics Model for Prognosis Prediction in Neoadjuvant Therapy-Treated Breast Cancer: A Retrospective, Multicenter Study.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1055/a-2742-1683', '42361811', 'Serial Ultrasound Findings After Microwave Ablation for Benign Breast Lesions.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.1177/15568253261457852', '42261723', 'Breastfeeding Outcomes After Radiofrequency Ablation and Surgical Excision of Fibroadenomas Compared to Natural History: A Retrospective Cohort Study.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.1016/j.crad.2026.107499', '42981980', 'Ultrasound-guided microwave ablation for biopsy-proven breast fibroadenomas ≤3 cm: clinical, imaging, and safety outcomes at 12-month follow-up.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.3390/jimaging12010041', '41590926', 'Calibrated Transformer Fusion for Dual-View Low-Energy CESM Classification.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1245/s10434-026-19402-w', '41913021', 'ASO Visual Abstract: Prospective Phase II Multicenter Trial of Ablation after Breast Lumpectomy Added To Extend (ABLATE) Intraoperative Margins for the Sole Local Treatment of Breast Cancer.', None, 'afgewezen', 'visual abstract zonder abstracttekst; intraoperatieve ablatie na lumpectomie, geen percutane cryoablatie'),
    ('10.3390/jimaging12080381', '42645979', 'Domain Generalization of Histopathology Foundation Models in Multicenter, Multi-Scanner Cohorts: A Comparative Benchmark.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.3390/diagnostics16183020', '42793805', 'Decoupling Structural and Vascular Biomarkers in Contrast-Enhanced Mammography: A Methodological Synthesis and Perspective.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1002/cnr2.70320', '40879194', 'Catheter Ablation for Atrial Fibrillation in Breast Cancer Survivors: An Exploratory Observational Study Using the French Nationwide Health Care Database Sample.', None, 'afgewezen', 'geen oncologie IR: catheterablatie bij atriumfibrilleren'),
    ('10.3390/biomedicines13122987', '41463000', 'Cryotherapy as a Surgical De-Escalation Strategy in Breast Cancer: Techniques, Complications, and Oncological Outcomes.', 'bc-cryo', 'gezien_archief', 'state-of-the-art review met systematische zoektocht (31 studies, 1357 patienten), alleen bereiken (lokaal recidief 0 tot 68,8%), geen gepoolde schatting; Tan et al. (meta-analyse) staat op de pagina'),
    ('10.1186/s12957-025-03697-2', '39910416', 'Evaluating the risk of underdiagnosis of invasive breast cancer in needle biopsy-diagnosed ductal carcinoma in situ eligible for radiofrequency ablation.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1177/15330338251391894', '41124357', 'Comparative Analysis of Clinical Efficacy of High-Intensity Focused Ultrasound Ablation and Radiofrequency Ablation in Patients with Benign Breast Tumors.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.1148/radiol.243386', '40828038', 'Percutaneous Thermal Ablation for Early-Stage Breast Cancer: An Open-Label, Randomized, Phase II Trial to Select the Preferred Technique for Evaluating Thermal Ablation as a Surgical Alternative.', 'bc-cryo', 'wacht_op_index', 'abstract ontbreekt in de bestanden (Nederlandse gerandomiseerde fase 2 pick-the-winner RFA, microwave en cryoablatie); belangrijk voor modaliteitskeuze, beoordelen zodra het abstract er is; cosmetiekpublicatie (EJSO 2025) al gezien'),
    ('10.14740/wjon1909', '39328333', 'Cryotherapy in the Treatment of Early-Stage Breast Cancer.', 'bc-cryo', 'afgewezen', 'zwak bewijs: narratief overzicht zonder eigen data'),
    ('10.1007/s13224-024-02019-y', '40390977', 'Ovarian/Tubal Pathology in Premenopausal Women with Breast Cancer: A Prospective Study.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1186/s41747-024-00515-4', '39436590', "Ultrasound-guided cryoablation of early breast cancer: safety, technical efficacy, patients' satisfaction, and outcome prediction with MRI/CEM: a pilot case-control study.", 'bc-cryo', 'afgewezen', 'zwak bewijs: pilot met 10 cryoablaties en 10 chirurgische controles, treat-and-resect (complete ablatie 9 van 10); FIRST en Z1072 op de pagina zijn groter'),
    ('10.3760/cma.j.cn112139-20230723-00024', '38310386', '[Current status of local treatment for multifocal / multicentric breast cancer].', None, 'afgewezen', 'zwak bewijs: Chinees narratief overzicht over multifocale ziekte'),
    ('10.1186/s13244-024-01645-4', '38499835', 'MR-guided percutaneous microwave coagulation of small breast tumors.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1093/bjr/tqae131', '39073890', 'Acceptance and results of cryoablation for the treatment of early breast cancer in non-surgical patients.', 'bc-cryo', 'gezien_archief', 'retrospectief, 39 tumoren bij niet-chirurgische patienten (mediaan 88 jaar), complete necrose 81,3%; zelfde vraag op de pagina met Ward (112), Jean (60) en Chang (20, prospectief); waarschijnlijk zelfde Spaanse cohort als Radiologia 2026'),
    ('10.1016/j.clbc.2023.01.007', '36805386', 'Prospective Clinical Trial on Expanding Indications for Cryosurgery for Early Breast Cancers.', 'bc-cryo', 'gezien_archief', 'prospectief treat-and-resect bij uitgebreide indicatie (15 patienten): resttumor 46,7%, aan de rand van de ijsbal; ongunstig maar te klein, bevestigt lim (DCIS en grootte) dat al op FIRST, Z1072 en Roca Navarro rust'),
    ('10.1111/jog.15550', '36642419', 'Comparison of ultrasound-guided microwave ablation and ultrasound-guided vacuum-assisted excision for treating breast lesions of uncertain malignant potential (B3 lesions): A retrospective study.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.31662/jmaj.2023-0047', '37941717', 'Patients Offer Radiofrequency Ablation Therapy for Early Breast Cancer as Local Therapy (PO-RAFAELO) Study under the Patient-proposed Health Services.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1002/advs.202200033', '35403824', 'Landscape of the Peripheral Immune Response Induced by Local Microwave Ablation in Patients with Breast Cancer.', None, 'afgewezen', 'geen kaart: immuunrespons na microwave-ablatie, geen klinische uitkomst'),
    ('10.1007/s10549-021-06408-z', '34714450', 'Current advances in immune checkpoint inhibitor combinations with radiation therapy or cryotherapy for breast cancer.', 'bc-cryo', 'afgewezen', 'zwak bewijs: narratief overzicht zonder eigen data'),
    ('10.1136/ijgc-2020-001966', '33273020', 'Surgical ovarian suppression for adjuvant treatment in hormone receptor positive breast cancer in premenopausal patients.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1186/s40644-020-00325-y', '32678029', 'Fluorodeoxyglucose positron emission tomography/computed tomography findings after percutaneous cryoablation of early breast cancer.', 'bc-cryo', 'gezien_archief', 'beeldvorming (PET/CT) na cryoablatie bij 193 patienten, geen oncologische uitkomst'),
    ('10.15698/cst2020.08.229', '32743346', 'Regulation of immune checkpoint blockade efficacy in breast cancer by FIP200: A canonical-autophagy-independent function.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1007/s10147-019-01423-z', '30859355', 'RFA experiences, indications and clinical outcomes.', None, 'afgewezen', 'zwak bewijs: narratief overzicht RFA'),
    ('10.1016/j.clbc.2018.04.005', '29747931', 'Efficacy of Different Leuprolide Administration Schedules in Premenopausal Breast Cancer: A Retrospective Review.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s00268-017-4187-0', '28819769', 'Disparities in Breast Cancer: Private Patients Have Better Outcomes Than Public Patients.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    (None, '29684228', 'Point: LHRH Agonists vs Ovarian Ablation for Suppression of Ovarian Function in Premenopausal Breast Cancer Patients. Starting With Reversible OFS Using LHRH Agonists Is Preferred for Most Patients.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s40261-017-0571-7', '28895089', 'Bilateral Salpingo-Oophorectomy Versus GnRH Analogue in the Adjuvant Treatment of Premenopausal Breast Cancer Patients: Cost-Effectiveness Evaluation of Breast Cancer Outcome, Ovarian Cancer Prevention and Treatment.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1016/j.clbc.2017.09.007', '29079443', 'Radiofrequency Ablation of Breast Cancer: A Retrospective Study.', None, 'afgewezen', 'geen kaart: RFA mammacarcinoom (386 patienten, 10 centra, 5-jaars IBTR-vrij 97% tot 87% naar grootte); mogelijke kaart thermale ablatie mamma'),
    ('10.21037/jtd.2017.09.132', '29268548', 'Ultrasound-guided percutaneous microwave ablation for benign breast lesions: evaluated by contrast-enhanced ultrasound combined with magnetic resonance imaging.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.6004/jnccn.2017.0136', '28784863', 'Costs and Benefits of Extended Endocrine Strategies for Premenopausal Breast Cancer.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1016/j.jamcollsurg.2017.07.538', None, 'Radiofrequency Ablation for Early-Stage Breast Cancer: Results from Five Years of Follow-Up in a Prospective Multicenter Study', None, 'afgewezen', 'geen kaart: RFA mammacarcinoom, congresabstract zonder abstracttekst'),
    ('10.1016/j.jval.2016.10.013', '28292493', 'Patient Preferences for Minimally Invasive and Open Locoregional Treatment for Early-Stage Breast Cancer.', None, 'afgewezen', 'geen klinische uitkomst: voorkeuren voor hypothetische scenario s (RFA, HIFU, radiotherapie), geen cryoablatie'),
    ('10.1007/s00270-015-1181-5', '26183466', 'Single-Centre Experience with Percutaneous Cryoablation of Breast Cancer in 23 Consecutive Non-surgical Patients.', 'bc-cryo', 'gezien_archief', 'prospectieve eencentrumserie, 23 niet-chirurgische patienten (mediaan 85 jaar), 78,3% alleen lokale verdoving, 5 recidieven; korte follow-up, pagina heeft grotere en nieuwere series (Chang, Ward, Jean)'),
    ('10.1016/j.clbc.2014.02.002', '24703804', 'Breast-conservative surgery followed by radiofrequency ablation of margins decreases the need for a second surgical procedure for close or positive margins.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1016/j.ejrad.2014.06.015', '25043496', 'Image and pathological changes after microwave ablation of breast cancer: a pilot study.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1007/s00268-012-1820-9', '23052813', 'Image and pathological changes after radiofrequency ablation of invasive breast cancer: a pilot study of nonsurgical therapy of early breast cancer.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1159/000355707', '24415989', 'Subclinical Breast Cancer: Minimally Invasive Approaches. Our Experience with Percutaneous Radiofrequency Ablation vs. Cryotherapy.', 'bc-cryo', 'afgewezen', 'zwak bewijs: retrospectief RFA tegen cryoablatie (40 tegen 40) treat-and-resect zonder cijfers per arm (complete necrose 93,8% samen); voorkeur voor cryo rust op pijnbeleving, niet op uitkomst'),
    ('10.1111/cbdd.12244', '24118702', 'Ablation of breast cancer cells using trastuzumab-functionalized multi-walled carbon nanotubes and trastuzumab-diphtheria toxin conjugate.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.2214/ajr.10.5581', '22358027', 'Analysis by MRI of residual tumor after radiofrequency ablation for early stage breast cancer.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1245/s10434-012-2476-2', '22911363', 'Long-term results of excision followed by radiofrequency ablation as the sole means of local therapy for breast cancer.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1111/j.1471-0528.2011.03011.x', '21624035', 'Outcomes following hysterectomy or endometrial ablation for heavy menstrual bleeding: retrospective analysis of hospital episode statistics in Scotland.', None, 'afgewezen', 'geen oncologie IR: gynaecologie'),
    ('10.1016/j.ijgo.2010.12.013', '21457974', 'Laparoscopic salpingo-oophorectomy for ovarian ablation in women with hormone-sensitive breast cancer.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s00423-011-0823-6', '21779830', 'The versatility of the pedicled vertical rectus abdominis myocutaneous flap in oncologic patients.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1158/0008-5472.sabcs10-s1-5', None, 'Abstract S1-5: Interaction between Goserelin and Tamoxifen in a Controlled Clinical Trial of Adjuvant Endocrine Therapy in Premenopausal Breast Cancer.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s12282-010-0197-6', '20204556', 'Pilot study of radiofrequency ablation therapy without surgical excision for T1 breast cancer: evaluation with MRI and vacuum-assisted core needle biopsy and safety management.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1007/s12282-010-0215-8', '20683787', 'Histopathological effect of radiofrequency ablation therapy for primary breast cancer, with special reference to changes in cancer cells and stromal structure and a comparison with enzyme histochemistry.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    (None, '20944155', 'The evolving role of radiofrequency ablation therapy of breast lesions.', None, 'afgewezen', 'zwak bewijs: narratief overzicht RFA'),
    ('10.1016/j.jvir.2009.06.029', '19800542', 'Cryotherapy for breast cancer: a feasibility study without excision.', 'bc-cryo', 'gezien_archief', 'historisch (2009): haalbaarheid zonder excisie, 11 patienten, 22 haarden; mijlpaal maar te klein en achterhaald door ICE3 en FROST'),
    ('10.1002/ijc.24266', '19267401', 'Overexpression of WWP1 is associated with the estrogen receptor and insulin-like growth factor receptor 1 in breast carcinoma.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1080/02841860802001475', '18465339', 'DBCG trial 89B comparing adjuvant CMF and ovarian ablation: similar outcome for eligible but non-enrolled and randomized breast cancer patients.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s00270-004-0232-0', '17593431', 'Rationale for a "male lumpectomy," a prostate cancer targeted approach using cryoablation: results in 21 patients with at least 2 years of follow-up.', None, 'afgewezen', 'buiten kaart: focale cryoablatie van prostaatcarcinoom'),
    ('10.1245/s10434-008-9875-4', '18363072', 'Radiofrequency ablation of invasive breast carcinomas: a phase II trial.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1245/s10434-008-0026-8', '18709415', 'Radiofrequency thermal ablation of breast cancer local recurrence: a phase II clinical trial.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    (None, '17912176', '[Endometrial ablation versus hysterectomy in women treated with tamoxifen].', None, 'afgewezen', 'geen oncologie IR: gynaecologie'),
    ('10.1245/s10434-006-9315-2', '17508251', 'A phase II trial of image-guided radiofrequency ablation of small invasive breast carcinomas: use of saline-cooled tip electrode.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    (None, '17966771', '[Breast abnormalities: a retrospective study of 208 patients].', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s00268-007-9278-x', '17957404', 'Minimally invasive ablative therapies for invasive breast carcinomas: an overview of current literature.', None, 'afgewezen', 'zwak bewijs: narratief overzicht (2007)'),
    ('10.1016/j.ejrad.2005.06.003', '16005593', 'Doppler US with perfusion software and contrast medium injection in the early evaluation of radiofrequency in breast cancer recurrences: a prospective phase II study.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1016/j.amjsurg.2005.06.033', '16164941', 'Interim results from the FibroAdenoma Cryoablation Treatment Registry.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    ('10.1148/radiol.2333031734', '15567802', 'Small (< 2.0-cm) breast cancers: mammographic and US findings at US-guided cryoablation--initial experience.', 'bc-cryo', 'gezien_archief', 'historisch (2004): beeldvorming bij cryoablatie, 9 patienten treat-and-resect; te klein'),
    ('10.1245/aso.2004.03.059', '14761916', 'Focused microwave phased array thermotherapy for ablation of early-stage breast cancer: results of thermal dose escalation.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1245/aso.2004.08.003', '15123465', 'Cryoablation of early-stage breast cancer: work-in-progress report of a multi-institutional trial.', 'bc-cryo', 'gezien_archief', 'historisch (2004) multi-institutionele pilot (29 patienten, 27 behandeld): grondslag van de grens ≤1,5 cm en <25% DCIS die via Z1072 en ICE3 al op de pagina staat; abstract in archief afgekapt rond het percentage'),
    (None, '15540687', 'Magnetic resonance-guided percutaneous cryosurgery of breast carcinoma: technique and early clinical results.', 'bc-cryo', 'gezien_archief', 'historisch (2004): MR-geleide cryochirurgie voor mastectomie, 25 patienten, totale ablatie 13 van 25; techniek achterhaald'),
    ('10.1016/j.ejon.2004.09.005', '15590318', 'Evolution of breast cancer treatments: current options and quality-of-life considerations.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1080/0265673021000017073', '12519708', 'Clinical pilot studies on pre-operative hyperthermic tumour ablation for advanced breast carcinoma using an 8 MHz radiofrequency heating device.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    ('10.1016/s0002-9610(02)01010-3', '12433600', 'Office-based ultrasound-guided cryoablation of breast fibroadenomas.', None, 'afgewezen', 'geen oncologie: ablatie van goedaardige borstafwijkingen'),
    (None, '12661371', '[Complications of axillary dissection in breast carcinoma ].', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1054/brst.2002.0451', '14965706', 'Adjuvant ovarian ablation vs CMF chemotherapy in premenopausal breast cancer patients: trial update and impact of immunohistochemical assessment of ER status.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1007/s00330-002-1511-2', '12439583', 'Cryotherapy of breast cancer under ultrasound guidance: initial results and limitations.', 'bc-cryo', 'gezien_archief', 'historisch (2002): 15 patienten treat-and-resect, onvolledige necrose boven 23 mm; achterhaald'),
    ('10.1016/s0959-8049(01)00375-6', '11818196', 'Chemotherapy versus hormonal adjuvant treatment in premenopausal patients with breast cancer.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    (None, '12476637', '[Hormone replacement therapy in breast cancer survivors: the Israeli Society for Clinical Oncology and Radiotherapy policy letter].', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1038/sj.neo.7900170', '11571634', 'Differential utilization and localization of ErbB receptor tyrosine kinases in skin compared to normal and malignant keratinocytes.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1002/1097-0142(20011015)92:8<2036::aid-cncr1542>3.0.co;2-w', '11596017', 'Radiofrequency ablation in patients with primary breast carcinoma: a pilot study in 26 patients.', None, 'afgewezen', 'geen kaart: thermale ablatie (RFA, microwave of HIFU) van mammacarcinoom, geen cryoablatie'),
    (None, '10774294', '[Trends in incidence and treatment of ductal carcinoma in situ of the breast in southeast Netherlands].', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1001/archsurg.135.11.1345', '11074894', 'Stereotactically guided laser therapy of occult breast tumors: work-in-progress report.', None, 'afgewezen', 'geen kaart: lasertherapie, 10 patienten'),
    ('10.1097/00006534-200007000-00012', '10883613', 'Factors affecting outcome in free-tissue transfer in the elderly.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    ('10.1016/s1068-607x(98)00053-5', '10838298', 'A randomized prospective study of the use of endometrial ablation for prevention of recurrent endometrial polyps in breast cancer patients receiving tamoxifen.', None, 'afgewezen', 'geen oncologie IR: gynaecologie'),
    (None, '10063591', '[Oncoplastic variations in surgical treatment of pT2 breast carcinoma].', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    (None, '9194283', 'Prophylactic laparoscopic ovarian ablation for premenopausal breast cancer: medical and economic efficacy.', None, 'afgewezen', 'buiten IR: geen beeldgeleide behandeling (diagnostiek, systemische of chirurgische behandeling)'),
    (None, '8674072', 'Mutant p53-induced immortalization of primary human mammary epithelial cells.', None, 'afgewezen', 'diermodel of preklinisch'),
]
NIEUW = [
    ('10.1148/rg.260039', '43084432', 'Role of Cryoablation in Breast Cancer: Current Evidence, Clinical Applications, and Future Directions.', 'bc-cryo', 'opgenomen', 'overzichtsartikel (Radiographics 2026) over techniek, bewijs en bijzondere groepen; derde overzicht op de pagina naast Plastira (CVIR 2026) en Ward (AJR 2019), geen eigen getallen; referenties niet via OpenAlex nagelopen'),
    ('10.1016/j.clbc.2026.10.015', '43056840', 'Exploratory Evaluation of Radiology Report Embeddings and Mammographic Radiomics for Post-Cryoablation Biopsy and Biopsy-Proven Ipsilateral Breast Tumor Recurrence.', 'bc-cryo', 'afgewezen', 'zwak bewijs: retrospectieve proof-of-concept radiomics bij 40 patienten, geen discriminatie voor recidief (AUC 0,42 tot 0,53)'),
    ('10.1093/jbi/wbag023', '42497034', 'Cryoablation of Axillary Lymph Node Metastases for the Curative and Palliative Treatment of Breast Cancer.', 'bc-cryo', 'afgewezen', 'zwak bewijs: narratief overzicht over cryoablatie van okselkliermetastasen, geen eigen data'),
    ('10.1093/jbi/wbaf050', '41558639', 'Postcryoablation Breast Imaging Algorithms, Findings, and Standardized Reporting.', 'bc-cryo', 'afgewezen', 'zwak bewijs: narratief overzicht beeldvorming na cryoablatie; maximaal drie overzichten op de pagina'),
    ('10.1007/s00270-025-04306-1', '41413730', 'Cryoablation for Low-Risk Small Breast Cancer: When Less Is More for Patients and Payers', 'bc-cryo', 'afgewezen', 'editorial zonder abstract (bij de kostenanalyse van Wu et al. op de pagina)'),
    ('10.1093/jbi/wbaf038', '41558655', 'Imaging Findings and Proposed Imaging Follow-up After Cryoablation for Treatment of Breast Cancer.', 'bc-cryo', 'afgewezen', 'zwak bewijs: narratief overzicht en voorstel voor follow-upbeeldvorming (3 tot 6 maanden, daarna elke 6 of 12 maanden); expertopinie'),
    ('10.1093/jbi/wbaf055', '41558654', 'Applying BI-RADS After Breast Cryoablation: New Categories Are Needed.', 'bc-cryo', 'afgewezen', 'commentaar zonder eigen data'),
    ('10.3390/biomedicines13122987', '41463000', 'Cryotherapy as a Surgical De-Escalation Strategy in Breast Cancer: Techniques, Complications, and Oncological Outcomes.', 'bc-cryo', 'gezien_archief', 'state-of-the-art review met systematische zoektocht (31 studies, 1357 patienten), alleen bereiken (lokaal recidief 0 tot 68,8%), geen gepoolde schatting; Tan et al. (meta-analyse) staat op de pagina'),
    ('10.7759/cureus.114521', '42733520', 'HydroMark Clip-Guided Cryoablation of a <3-mm Breast Cancer at the Lower Limit of Sonographic Conspicuity in a High-Risk Surgical Patient.', None, 'afgewezen', 'case report'),
    ('10.4274/dir.2026.264036', '42734038', 'Comparing clinicopathological factors and quantitative background parenchymal enhancement to predict pathological complete response after neoadjuvant chemotherapy in breast cancer', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1245/s10434-026-20187-1', '42472751', 'The Role of Locoregional Treatment in Non-Progressive De Novo Metastatic Breast Cancer under Systemic Treatment: A Randomized Controlled Trial (LTMBC)', 'bc-cryo', 'afgewezen', 'buiten IR: RCT naar chirurgische locoregionale behandeling bij de novo gemetastaseerd mammacarcinoom (250 patienten), geen overlevingswinst (p=0,6); relevante context voor lokale behandeling bij metastasen, geen cryoablatie'),
    ('10.1097/ms9.0000000000005275', '42433815', 'Tolerability of breast radiotherapy following cryoablation in the local management or palliation of breast cancer: a case series.', 'bc-cryo', 'afgewezen', 'zwak bewijs: casusreeks van 9 patienten (radiotherapie na cryoablatie)'),
    ('10.1016/j.rxeng.2026.501688', '42120149', 'Imaging findings after cryoablation of breast cancer.', 'bc-cryo', 'afgewezen', 'geen getallen: beschrijvende beeldvormingsstudie (63 tumoren) zonder uitkomstpercentages'),
    ('10.1016/j.crad.2025.107191', '41423394', 'Ultrasound-guided cryoablation for breast cancer ineligible for or refused surgery: a single-center experience.', 'bc-cryo', 'afgewezen', 'zwak bewijs: retrospectief, 17 patienten, respons volgens mRECIST; pagina heeft grotere series bij niet-operabelen'),
    ('10.4274/dir.2026.263639', '41635204', 'Ultrasound-guided microwave ablation for breast tumors: current status and future perspectives', None, 'afgewezen', 'geen kaart: narratief overzicht microwave-ablatie van borsttumoren'),
    ('10.1016/j.crad.2026.107499', '42981980', 'Ultrasound-guided microwave ablation for biopsy-proven breast fibroadenomas ≤3 cm: clinical, imaging, and safety outcomes at 12-month follow-up.', None, 'afgewezen', 'geen oncologie: microwave-ablatie van fibroadenomen'),
    ('10.1245/s10434-026-19144-9', '41661482', 'ASO Author Reflections: Breast Cancer Cryoablation—A Targeted, Patient-Centered Approach Surgeons Should Embrace', 'bc-cryo', 'afgewezen', 'commentaar (author reflections) zonder abstract'),
    ('10.1007/s12013-026-02127-8', '42599649', 'A Three-Dimensional Hyaluronic Acid-Based Scaffold Model for Electroporation-Enhanced Resveratrol Therapy in Triple-Negative Breast Cancer.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1080/15384047.2026.2683942', '42247481', 'The tumor microenvironment in triple negative breast cancer and a strategy to improve responses to immunotherapy using cryoablation and immunostimulants.', None, 'afgewezen', 'zwak bewijs: mechanistisch overzicht (cryoablatie en immunotherapie bij TNBC)'),
    ('10.1186/s41747-025-00655-1', '41428121', 'Immunomodulatory effect of ultrasound-guided cryoablation in early breast cancer: pilot study on blood and surgical samples.', 'bc-cryo', 'afgewezen', 'geen klinische uitkomst: immunologische pilot bij 10 patienten (treat-and-resect)'),
    ('10.1016/j.jvir.2026.108310', None, 'Abstract No. 284 Population-Level Eligibility for Minimally Invasive Breast Tumor Cryoablation in the United States: SEER 2016 to 2022 and Historical Treatment Patterns', None, 'afgewezen', 'congresabstract zonder abstracttekst of volledige publicatie'),
    ('10.4274/dir.2026.263742', '41742722', 'Peritumoral-to-tumoral apparent diffusion coefficient ratio as a marker of tumor microenvironment activity across breast cancer molecular subtypes', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.4274/dir.2026.263947', '43018236', 'Ultrasound-guided marker placement and blue dye staining for sentinel lymph node biopsy in early-stage breast cancer', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1016/j.ejso.2026.111881', '42335799', 'National United Kingdom study of the management of breast cancer locoregional recurrence (MARECA) study: Analysis of disease presentation and patient management', None, 'afgewezen', 'buiten IR: landelijke Britse studie naar behandeling van locoregionaal recidief, geen cryoablatie'),
    ('10.4274/dir.2026.263832', '42053114', 'Contrast-enhanced mammography and breast magnetic resonance imaging in invasive lobular carcinoma: a comparative analysis of morphological features and enhancement kinetics', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.4274/dir.2026.264219', '42773809', 'Factors associated with histologic upgrade following surgical excision of breast papillomas: a retrospective multicenter study.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1093/jjco/hyag098', '42381281', 'De-escalation of breast surgery for early stage breast cancer.', None, 'afgewezen', 'zwak bewijs: narratief overzicht chirurgische de-escalatie'),
    ('10.1016/j.regg.2026.101759', '41713358', '[Individualized oncogeriatric management: cryoablation in an 88-year-old woman with triple-negative breast cancer].', None, 'afgewezen', 'case report'),
    ('10.1200/jco.2026.44.16_suppl.e12510', None, 'Impact of preoperative breast MRI on locoregional staging and management in early breast cancer.', None, 'afgewezen', 'congresabstract zonder abstracttekst of volledige publicatie'),
    ('10.1016/j.ejso.2025.110613', None, 'Vacuum-assisted excision (VAE) in lesions of uncertain potential of malignancy (B3) found on percutaneous breast biopsy – an initial patients series.', None, 'afgewezen', 'geen oncologie: vacuumexcisie van B3-laesies, zonder abstract'),
    ('10.1016/j.ijrobp.2026.06.265', None, 'Validation of a Multi-Omic Biosignature in a Multi-Institutional Cohort to Predict Locoregional Recurrence Risk and Differential RT Effect in Early-Stage Invasive Breast Cancer', None, 'afgewezen', 'congresabstract zonder abstracttekst of volledige publicatie'),
    ('10.1016/j.ijrobp.2026.06.1477', None, 'Impact of Endocrine Therapy Adherence on Locoregional Recurrence following Accelerated Partial Breast Irradiation for Early-Stage Breast Cancer', None, 'afgewezen', 'congresabstract zonder abstracttekst of volledige publicatie'),
    ('10.1158/2767-9764.crc-26-0476', '43138427', 'Anti-HER2 CAR-NK cells show superior cytotoxicity compared with trastuzumab-activated NK cells in HER2-low breast cancer.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.22074/cellj.2026.2082106.1990', '43065323', 'Development of a targeted exosome mediated plasmid delivery platform for HER2 expressing breast cancer cells.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1186/s13256-026-06513-x', '43065046', 'Cryoablation in male patients with breast cancer: a case report.', None, 'afgewezen', 'case report'),
    ('10.1002/wjs.70668', '42986269', 'Initial Localization Is Associated With Margin Status but Not Re-Excision Outcomes in Breast Conservation Surgery: A Single-Center Cohort Analysis.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1016/j.semdp.2026.151060', '42950373', 'A comprehensive review on the pathologic evaluation of breast cancer after neoadjuvant systemic therapy.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1093/jbi/wbag019', '42479170', 'Institutional Review of BI-RADS 5 and BI-RADS 4C Lesions Over 5 Years Following Surgical Excision: Analysis of Radiology-Pathology Correlation.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.47162/rjme.67.1.07', '42402738', 'Clinicopathological and immunohistochemical profile of breast lesions diagnosed by core needle biopsy: a retrospective study from Sf. Ioan Hospital, Bucharest, Romania.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1186/s12893-026-03967-0', '42351085', 'Ultrasonography-guided single-port transaxillary endoscopic excision for breast fibroadenoma: a retrospective comparative study of technical feasibility and early outcomes.', None, 'afgewezen', 'geen oncologie: endoscopische excisie van fibroadenoom'),
    ('10.1016/j.radcr.2026.05.032', '42305374', 'Primary apocrine carcinoma of the breast incidentally detected on CT angiography: Imaging-pathology correlation in a rare histologic subtype.', None, 'afgewezen', 'case report'),
    ('10.1007/s10549-026-07990-w', '42257745', 'Risk of malignancy after diagnosis of radial sclerosing lesion without atypia.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1186/s12880-026-02383-3', '42168900', 'U-CBAMNet: an attention-guided deep learning model for accurate and explainable prediction of HER2 expression from breast ultrasound cine videos.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1002/wjs.70426', '42148712', 'Management of Radial Scars and Complex Sclerosing Lesions of the Breast: To Excise or Not to Excise?', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.70352/scrj.cr.26-0153', '42148455', 'A Case of Abscess Formation after Radiofrequency Ablation for Early Breast Cancer.', None, 'afgewezen', 'case report'),
    ('10.34133/research.1136', '41919095', 'Multimodal Deep Learning with Routine Clinical Data for Recurrence Risk Stratification in HR+/HER2- Early Breast Cancer.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1021/acs.molpharmaceut.6c00017', '41818444', 'An Estrogen Receptor α-Targeted NIR-II Probe for Breast Tumor Imaging and Image-Guided Surgery.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1016/j.crad.2025.107203', '41529311', 'Optimising patient selection and surveillance in minimally invasive breast tumour cryoablation.', 'bc-cryo', 'wacht_op_index', 'abstract ontbreekt (selectie en follow-up bij cryoablatie)'),
    ('10.1038/s41598-025-33157-6', '41436599', 'Improvement of DCIS resection using intraoperative imaging with ICG-p28.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1245/s10434-025-18886-2', '41413278', 'Bracketed Lumpectomy: A Comparison of Radiofrequency Identification Tag Localization to Wire Localization.', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.1200/jco.2026.44.16_suppl.e12537', None, 'Second locoregional recurrence (LRR) in hormone receptor (HR)+/HER2- breast cancer (BC).', None, 'afgewezen', 'congresabstract, geen cryoablatie'),
    ('10.3389/fonc.2026.1900725', '42666925', 'Cryoablation combined with immunotherapy: new strategies and progress in the treatment of tumors', None, 'afgewezen', 'zwak bewijs: narratief overzicht cryoablatie en immunotherapie, vooral long'),
    ('10.3390/cancers18010064', '41514576', 'Ten-Year Follow-Up of Mammography and Ultrasonography for Detection of Locoregional Breast Cancer Recurrence in Asian Female Patients', None, 'afgewezen', 'buiten IR: diagnostiek, pathologie of chirurgie zonder beeldgeleide behandeling'),
    ('10.3389/fmed.2026.1841765', '42305961', 'Case Report: A rare triad of neoplasms: navigating synchronous accessory breast cancer, papillary thyroid carcinoma, and inflammatory nasal papilloma.', None, 'afgewezen', 'case report'),
    ('10.32604/or.2026.067876', '42238014', 'Orbital Metastases of Breast Cancer: Case Report and Review of the Literature.', None, 'afgewezen', 'case report'),
    ('10.1093/omcr/omag036', '41988437', 'Feasibility of delayed post-radiofrequency ablation biopsy in a pulmonary nodule metastatic from breast carcinoma: a case report.', None, 'afgewezen', 'case report'),
    ('10.1097/md.0000000000047830', '41760005', 'Occult metastasis of hormone receptor-positive breast cancer to the ovary: A case report and literature review.', None, 'afgewezen', 'case report'),
]

d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
KHAN = 'https://doi.org/10.1245/s10434-022-12570-5'
RG = 'https://doi.org/10.1148/rg.260039'
nieuw = [
    (
        ["The Role of Cryoablation in Breast Cancer Beyond the Oncologic Control: COST and Breast-Q Patient-Reported Outcomes",
         "Annals of Surgical Oncology · 2022", KHAN,
         "<b>Opzet:</b> niet-gerandomiseerde vergelijking van cryoablatie en resectie bij vrouwen met een vroeg, laag-risico invasief ductaal carcinoom ≤1,5 cm: van 34 geschikte patiënten kozen er 14 (41,1%) voor cryoablatie en 20 (58,8%) voor resectie; adjuvante behandeling volgens het MDO. Directe en indirecte kosten werden bijgehouden; financiële toxiciteit (COST) en welzijn (BREAST-Q) gemeten na 6 maanden. <b>Resultaten:</b> mediane follow-up 35,0 maanden na cryoablatie en 25 maanden na resectie (p=0,6479). Gemiddelde zorgkosten $2221,70 versus $16.896,50 (p<0,0001); mediane score voor financieel welzijn 38,0 versus 10 (p<0,0001). Psychosociaal welzijn gelijk; na cryoablatie hogere scores voor fysiek (100 versus 89; p=0,0141), seksueel (100 versus 91; p=0,0079) en cosmetisch welzijn (100 versus 88; p=0,0171). <b>Kanttekening:</b> klein, de patiënt koos zelf de behandeling en er is niet gecorrigeerd voor verschillen tussen de groepen; geen oncologische uitkomsten.",
         202209, "Khan et al.", {"n": 34, "cmp": 1, "t": "B"}],
        ["The Role of Cryoablation in Breast Cancer Beyond the Oncologic Control: COST and Breast-Q Patient-Reported Outcomes",
         "Annals of Surgical Oncology · 2022", KHAN,
         "<b>Design:</b> non-randomised comparison of cryoablation and resection in women with early-stage, low-risk invasive ductal carcinoma ≤1.5 cm: of 34 eligible patients, 14 (41.1%) chose cryoablation and 20 (58.8%) resection; adjuvant treatment as recommended by the tumour board. Direct and indirect costs were tracked; financial toxicity (COST) and well-being (BREAST-Q) were measured at 6 months. <b>Results:</b> median follow-up 35.0 months after cryoablation and 25 months after resection (p=0.6479). Mean cost of care $2221.70 versus $16,896.50 (p<0.0001); median financial well-being score 38.0 versus 10 (p<0.0001). Psychosocial well-being similar; after cryoablation higher scores for physical (100 versus 89; p=0.0141), sexual (100 versus 91; p=0.0079) and cosmetic well-being (100 versus 88; p=0.0171). <b>Caveat:</b> small, patients chose their own treatment and there was no adjustment for differences between the groups; no oncological outcomes.",
         202209, "Khan et al.", {"n": 34, "cmp": 1, "t": "B"}],
    ),
    (
        ["Role of Cryoablation in Breast Cancer: Current Evidence, Clinical Applications, and Future Directions",
         "Radiographics · nov 2026", RG,
         "<b>Opzet:</b> educatief overzichtsartikel in Radiographics over de technische principes van cryoablatie van mammacarcinoom, de uitkomsten van de belangrijkste studies en de plaats bij bijzondere groepen, zoals oudere patiënten en patiënten die chirurgie weigeren. <b>Conclusie:</b> volgens de auteurs steunt toenemend bewijs een gunstige lokale controle bij oudere vrouwen met een vroeg, laag-risico mammacarcinoom; lopende trials onderzoeken dat verder, en ook of cryoablatie een immunologisch effect heeft dat combinatie met checkpointremmers of vaccins zou rechtvaardigen. <b>Betekenis:</b> bruikbaar recent overzicht voor radiologen die cryoablatie willen invoeren; geen eigen data, de cijfers staan in de primaire studies op deze pagina (ICE3, FROST, Z1072).",
         202611, "Garrett et al.", {"d": "review", "t": "C"}],
        ["Role of Cryoablation in Breast Cancer: Current Evidence, Clinical Applications, and Future Directions",
         "Radiographics · Nov 2026", RG,
         "<b>Design:</b> educational review in Radiographics of the technical principles of breast cancer cryoablation, the outcomes of key studies and its role in special populations, such as elderly patients and those declining surgery. <b>Conclusion:</b> according to the authors, growing evidence supports favourable local control in older women with low-risk, early-stage breast cancer; ongoing trials are investigating this further, and whether cryoablation has an immunological effect that would justify combination with checkpoint inhibitors or vaccines. <b>Meaning:</b> a useful recent overview for radiologists introducing cryoablation; no own data, the figures are in the primary studies on this page (ICE3, FROST, Z1072).",
         202611, "Garrett et al.", {"d": "review", "t": "C"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)

if 'doi.org/10.1148/rg.260039' not in d['auteurs']:
    d['auteurs']['doi.org/10.1148/rg.260039'] = ["Garrett HV", "Lee MV", "Doherty CM", "Bennett DL"]
if 'doi.org/10.1148/rg.260039' not in d['landen']:
    d['landen']['doi.org/10.1148/rg.260039'] = ["Verenigde Staten"]

# ---------- 2. Tekstwijzigingen ----------
def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == oud:
            lst[i] = nieuw_
            return True
        if s == nieuw_:
            return True
    print('NIET GEVONDEN:', str(oud)[:80])
    return False


def vervang_veld(obj, sleutel, oud, nieuw_):
    if obj.get(sleutel) == nieuw_:
        return True
    if obj.get(sleutel) == oud:
        obj[sleutel] = nieuw_
        return True
    print('NIET GEVONDEN:', sleutel, str(oud)[:80])
    return False

# (1) sterk.punten[1]: werkelijke kosten uit Khan et al. naast het kostenmodel
vervang_lijst(nl['sterk']['punten'],
    "<b>Tevredener en goedkoper dan borstsparende chirurgie</b>: BREAST-Q-tevredenheid 71,0 tegen 56,3 in een gematcht Japans cohort (Matsumoto et al., Gland Surg 2025); in een Amerikaans kostenmodel lagere kosten bij 0,01 tot 0,09 QALY meer (Wu et al., Cardiovasc Intervent Radiol 2025).",
    "<b>Tevredener en goedkoper dan borstsparende chirurgie</b>: BREAST-Q-tevredenheid 71,0 tegen 56,3 (gematcht cohort; Matsumoto et al., Gland Surg 2025); zorgkosten ruim 85% lager in één Amerikaans centrum (34 patiënten, niet gerandomiseerd; Khan et al., Ann Surg Oncol 2022).")
vervang_lijst(en['sterk']['punten'],
    "<b>More satisfied and cheaper than breast-conserving surgery</b>: BREAST-Q satisfaction 71.0 versus 56.3 in a matched Japanese cohort (Matsumoto et al., Gland Surg 2025); in a US cost model lower costs with 0.01 to 0.09 QALY more (Wu et al., Cardiovasc Intervent Radiol 2025).",
    "<b>More satisfied and cheaper than breast-conserving surgery</b>: BREAST-Q satisfaction 71.0 versus 56.3 (matched cohort; Matsumoto et al., Gland Surg 2025); cost of care more than 85% lower at one US centre (34 patients, non-randomised; Khan et al., Ann Surg Oncol 2022).")
for taal in (nl, en):
    br = taal['sterk']['bronnen']
    if not any(b['u'] == KHAN for b in br):
        br.append({"t": "Khan et al., Ann Surg Oncol 2022", "u": KHAN})

# (2) sterk.kort[2]
for taal, oud, nieuw_ in (
    (nl, ["Lagere kosten", "goedkoper dan borstsparende chirurgie bij 0,01 tot 0,09 QALY meer (Amerikaans model)"],
         ["Lagere kosten", "zorgkosten ruim 85% lager dan resectie in één Amerikaans centrum; ook lager in een kostenmodel"]),
    (en, ["Lower cost", "cheaper than breast-conserving surgery with 0.01 to 0.09 QALY more (US model)"],
         ["Lower cost", "cost of care more than 85% lower than resection at one US centre; also lower in a cost model"])):
    vervang_lijst(taal['sterk']['kort'], oud, nieuw_)

# (3) en (4) vgl_sam ablatie|chirurgie in groep 'zonder': b (belasting en kosten) en n (noot)
def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
vs_nl = groep(nl, 'zonder')['vgl_sam']['ablatie|chirurgie']
vs_en = groep(en, 'zonder')['vgl_sam']['ablatie|chirurgie']
vervang_veld(vs_nl, 'b',
    "In een Amerikaans model (horizon 5 jaar) lagere kosten bij 0,01 tot 0,09 QALY meer; chirurgie werd gunstiger als de 5-jaars kankeroverleving na cryoablatie onder 90,0% zou liggen (Wu et al., Cardiovasc Intervent Radiol 2025).",
    "In één Amerikaans centrum ruim 85% lagere zorgkosten dan na resectie (Khan et al., Ann Surg Oncol 2022). In een Amerikaans model (horizon 5 jaar) lagere kosten bij 0,01 tot 0,09 QALY meer; chirurgie werd gunstiger als de 5-jaars kankeroverleving na cryoablatie onder 90,0% zou liggen (Wu et al., Cardiovasc Intervent Radiol 2025).")
vervang_veld(vs_en, 'b',
    "In a US model (5-year horizon) lower costs with 0.01 to 0.09 QALY more; surgery became favourable if 5-year cancer survival after cryoablation fell below 90.0% (Wu et al., Cardiovasc Intervent Radiol 2025).",
    "At one US centre cost of care was more than 85% lower than after resection (Khan et al., Ann Surg Oncol 2022). In a US model (5-year horizon) lower costs with 0.01 to 0.09 QALY more; surgery became favourable if 5-year cancer survival after cryoablation fell below 90.0% (Wu et al., Cardiovasc Intervent Radiol 2025).")
vervang_veld(vs_nl, 'n',
    "Na chirurgie kreeg 26,8% chemotherapie, na cryoablatie niemand: de groepen verschillen. Het model leunt op de eenarmige ICE3-uitkomsten. De gerandomiseerde COOL-IT-trial loopt.",
    "Na chirurgie kreeg 26,8% chemotherapie, na cryoablatie niemand: de groepen verschillen. Bij Khan et al. kozen 14 tegen 20 patiënten zelf, zonder correctie. Het model leunt op de eenarmige ICE3-uitkomsten. De gerandomiseerde COOL-IT-trial loopt.")
vervang_veld(vs_en, 'n',
    "After surgery 26.8% received chemotherapy, after cryoablation none: the groups differ. The model relies on the single-arm ICE3 outcomes. The randomised COOL-IT trial is ongoing.",
    "After surgery 26.8% received chemotherapy, after cryoablation none: the groups differ. In Khan et al. 14 versus 20 patients chose their own treatment, without adjustment. The model relies on the single-arm ICE3 outcomes. The randomised COOL-IT trial is ongoing.")

# (5) toon: results[5] "het best" tot wat de studie laat zien
vervang_lijst(nl['results'],
    "<b>Veiligheid en beeldvorming</b>: geen ernstige apparaatgerelateerde bijwerkingen in ICE3 en geen ernstige bijwerkingen in FROST; lichte complicaties bij <b>6,3%</b> (Ward et al., AJR 2024). MRI sluit restziekte het best uit (negatief voorspellende waarde 93,0%, echografie 9,3%; Sanvido et al., Breast Cancer Res 2026).",
    "<b>Veiligheid en beeldvorming</b>: geen ernstige apparaatgerelateerde bijwerkingen in ICE3 en geen ernstige bijwerkingen in FROST; lichte complicaties bij <b>6,3%</b> (Ward et al., AJR 2024). MRI sloot restziekte beter uit dan echografie en mammografie (negatief voorspellende waarde 93,0%, echografie 9,3%; Sanvido et al., Breast Cancer Res 2026).")
vervang_lijst(en['results'],
    "<b>Safety and imaging</b>: no serious device-related adverse events in ICE3 and no serious adverse events in FROST; minor complications in <b>6.3%</b> (Ward et al., AJR 2024). MRI best excludes residual disease (negative predictive value 93.0%, ultrasound 9.3%; Sanvido et al., Breast Cancer Res 2026).",
    "<b>Safety and imaging</b>: no serious device-related adverse events in ICE3 and no serious adverse events in FROST; minor complications in <b>6.3%</b> (Ward et al., AJR 2024). MRI excluded residual disease better than ultrasound and mammography (negative predictive value 93.0%, ultrasound 9.3%; Sanvido et al., Breast Cancer Res 2026).")

# (6) vgl_res en vgl_pop voor Khan et al.
KK = 'doi.org/10.1245/s10434-022-12570-5'
nl['vgl_res'].setdefault(KK, "Niet gerandomiseerd, 14 tegen 20 patiënten: <span class=\"irplus\">ruim 85% lagere zorgkosten</span> (p<0,0001) en hogere BREAST-Q-scores voor fysiek, seksueel en cosmetisch welzijn; psychosociaal welzijn gelijk.")
en['vgl_res'].setdefault(KK, "Non-randomised, 14 versus 20 patients: <span class=\"irplus\">cost of care more than 85% lower</span> (p<0.0001) and higher BREAST-Q scores for physical, sexual and cosmetic well-being; psychosocial well-being similar.")
for taal in (nl, en):
    taal['vgl_pop'].setdefault(KK, 'zonder')

d['bijgewerkt'] = DATUM
schrijf('content.json', d)


# ---------- 3. gezien.json ----------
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

# kandidaten (sneeuwbal)
gz('10.1245/s10434-022-12570-5', 'The Role of Cryoablation in Breast Cancer Beyond the Oncologic Control: COST and Breast-Q Patient-Reported Outcomes.', 'opgenomen',
   'niet-gerandomiseerde vergelijking cryoablatie tegen resectie (14 tegen 20, zelfgekozen, ongecorrigeerd): kosten $2221,70 tegen $16.896,50, betere fysieke, seksuele en cosmetische BREAST-Q-scores; latest, vgl_res, vgl_sam en sterk bijgewerkt',
   'kandidaten', pmid='36171531')
gz('10.1007/s12032-016-0848-3', 'Percutaneous image-guided cryoablation: current applications and results in the oncologic field.', 'afgewezen',
   'zwak bewijs: narratief overzicht over cryoablatie in de oncologie, geen eigen data', 'kandidaten', kaart=None, pmid='27837451')

for doi, pmid, titel, kaart, besluit, reden in NIEUW:
    gz(doi, titel, besluit, reden, 'nieuw', kaart=kaart, pmid=pmid)
for doi, pmid, titel, kaart, besluit, reden in ARCHIEF:
    gz(doi, titel, besluit, reden, 'archief', kaart=kaart, pmid=pmid)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('baa85415d6', "97,9% staat letterlijk in het abstract van FIRST (Sanvido et al., Breast Cancer Res 2026, 10.1186/s13058-026-02302-y; data/bronnen/abstracts.json): 'the invasive complete ablation rate was 97.9%'. De regel noemt FIRST voor dit getal; de taak koppelde het aan Z1072 (Simmons et al.)."),
    ('534eaf0efa', "1 van 38 en 4 van 22 staan letterlijk in het abstract van Roca Navarro et al. (Breast Cancer Res Treat 2024, 10.1007/s10549-024-07325-7): 'RIC in only one of 38 patients with pure IDC and in 4 of 22 mixed IDC/DCIS cases'. De regel noemt die studie; de taak koppelde de getallen aan Nori Cucchiari et al."),
    ('5b61cdd27b', "18,2% staat letterlijk in het abstract van Ward et al. (AJR 2024, 10.2214/AJR.24.31392): 'the cumulative incidence of IBTR was 5.3%, 12.2%, and 18.2% at 1, 2, and 3 years'. De regel noemt Ward voor dit getal; de taak koppelde het aan Jean et al. (JVIR 2025, 10%)."),
    ('8530cb2f39', "6,3% staat letterlijk in het abstract van Ward et al. (AJR 2024, 10.2214/AJR.24.31392): 'seven of 112 (6.3%) patients had a minor AE'. De regel noemt Ward voor dit getal; de taak koppelde het aan FIRST."),
    ('c0b59a933a', "16,1% staat letterlijk in het abstract van de meta-analyse van Pan et al. (J Vasc Interv Radiol 2021, 10.1016/j.jvir.2020.12.010, PMID 33518369; data/archief/screening/2021.json): 'The overall rate of severe adverse events after ablation (CTCAE grade 3 or higher) was 16.1%'. De regel noemt Pan et al.; de taak koppelde het getal aan Aoun et al. (Abdom Radiol 2021), wiens 5,0% wel in diens abstract staat."),
    ('76c429b661', "100% staat letterlijk in het abstract van Sahoo et al. (Abdom Radiol 2025, 10.1007/s00261-025-05140-2): 'Technical success ... was achieved in all cases (100%)'. De regel noemt Sahoo voor dit getal; ook Robson et al. (Ann Surg Oncol 2010) meldt 'technically successful ... in all patients'."),
    ('2b03c882d5', "belasting.json bc-cryo aangevuld met herhaalbaar 'ja' (Pusceddu et al., BioMed Res Int 2017: recidieven 'treated with redo cryoablation'); opname en verdoving stonden er al. Herstel bewust leeg: geen bron op de pagina noemt een hersteltermijn (alleen 'faster recovery times' in het overzicht van Plastira et al., zonder getal)."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['herhaalbaar'].get('waarde'):
    bk['herhaalbaar'] = {"waarde": "ja",
                         "toelichting": "\"5 patients with tumors > 3 cm required a redo cryoablation\" en \"7 patients (20%) experienced local recurrences that were treated with redo cryoablation\" (Pusceddu et al., BioMed Res Int 2017)",
                         "bron": "https://doi.org/10.1155/2017/3839012"}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    ('doi.org/10.1245/s10434-022-12570-5', {"gmax": 1.5, "bewijs": ["Women with early-stage, low-risk infiltrating ductal carcinomas ≤ 1.5 cm underwent cryoablation or resection"]}),
    ('doi.org/10.1148/rg.260039', {"geen": True}),
]:
    if u not in P['pubs']:
        v = dict(v); v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    ('doi.org/10.1245/s10434-022-12570-5', ["cryo", "chirurgie"], "cryoablatie tegen resectie (borstsparende chirurgie), niet gerandomiseerd en niet gecorrigeerd: patiënten kozen zelf"),
    ('doi.org/10.21037/gs-24-394', ["cryo", "chirurgie"], "cryoablatie tegen borstsparende therapie, propensity-gematcht (nagelopen)"),
    ('doi.org/10.1007/s00270-025-04269-3', ["cryo", "chirurgie"], "kosteneffectiviteitsmodel cryoablatie tegen borstsparende chirurgie, geen eigen patiënten; uitkomsten uit ICE3 tegenover een meta-analyse van chirurgische trials (nagelopen)"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
