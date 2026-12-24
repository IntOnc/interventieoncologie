#!/usr/bin/env python3
# Kaartenronde 2026-12-24, pagina bot-consolidatie, plus drie getal_herleiden-taken van crc-ablatie.
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Let op: bot-consolidatie staat niet in data/archief/overzicht.json. De archiefkandidaten zijn gezocht in
# data/archief/screening/JJJJ.json (titels over cement, schroeven, osteosynthese en consolidatie buiten de
# wervelkolom) en in de uitgestelde items in pipeline/gezien.json die eerdere rondes naar deze pagina verwezen.
#
# Bronnen van getallen (alle letterlijk in een abstract in de repo):
# - Felicia et al., Diagn Interv Imaging 2026 (10.1016/j.diii.2026.12.003): data/bronnen/nieuw.json
# - Hirase et al., J Am Acad Orthop Surg 2024 (10.5435/jaaos-d-23-00969): data/archief/screening/2024.json
# - Park et al., Skeletal Radiol 2025 (10.1007/s00256-025-05015-z): data/archief/screening/2025.json
# - Deschamps et al., J Vasc Interv Radiol 2012 (10.1016/j.jvir.2012.06.027): data/archief/screening/2012.json
# - Kim et al., JBJS Open Access 2017 (10.2106/jbjs.oa.16.00018): data/archief/screening/2017.json
# - Hesler et al., Eur J Radiol 2019 (10.1016/j.ejrad.2019.108694): data/archief/screening/2019.json
# - Jiang et al., CVIR 2023 (p=0,234 revisies): data/bronnen/abstracts.json
# - Lu et al., Cancer Med 2025 (crc-ablatie, bronvermelding): data/bronnen/abstracts.json
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'bot-consolidatie'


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
    u = u.rstrip('/')
    return u.replace('link.springer.com/article/', 'doi.org/')


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
FEL = 'https://doi.org/10.1016/j.diii.2026.12.003'
HIR = 'https://doi.org/10.5435/jaaos-d-23-00969'
PAR = 'https://doi.org/10.1007/s00256-025-05015-z'
DES = 'https://doi.org/10.1016/j.jvir.2012.06.027'
KIM = 'https://doi.org/10.2106/jbjs.oa.16.00018'
HES = 'https://doi.org/10.1016/j.ejrad.2019.108694'

nieuw = [
    (
        ["Safety of image-guided percutaneous osteosynthesis: A six-year cohort study",
         "Diagnostic and Interventional Imaging · dec 2026", FEL,
         "<b>Opzet:</b> multicentrisch retrospectief cohort van opeenvolgende CT- of cone-beam-CT-geleide percutane osteosyntheses (2020 tot 2025) bij traumatische, insufficiëntie- en oncologische botlaesies: 630 patiënten, 662 ingrepen en 1018 schroeven, 88,1% in het bekken; complicaties volgens de aangepaste CIRSE-indeling. <b>Resultaten:</b> minstens één complicatie na 9,8% van de ingrepen en een majeure complicatie (graad 3 of hoger) na 3,5%; blijvende restschade na 0,9%, geen infecties. Tijdens de ingreep vooral cementlekkage zonder klachten, later vooral schroefmigratie. Het complicatierisico verschilde per schroeftraject (gecorrigeerd p<0,001), niet per indicatie (p=0,335). <b>Kanttekening:</b> retrospectief; het aandeel oncologische patiënten staat niet in het abstract, en een deel van de auteurs schreef ook de bekkenserie van Dien et al. (Eur Radiol 2024).",
         202612, "Felicia et al.", {"d": "retro", "n": 630, "mc": 1, "cmp": 0, "t": "C"}],
        ["Safety of image-guided percutaneous osteosynthesis: A six-year cohort study",
         "Diagnostic and Interventional Imaging · Dec 2026", FEL,
         "<b>Design:</b> multicentre retrospective cohort of consecutive CT- or cone-beam CT-guided percutaneous osteosyntheses (2020 to 2025) for traumatic, insufficiency and oncologic bone lesions: 630 patients, 662 interventions and 1018 screws, 88.1% in the pelvis; complications graded with the modified CIRSE classification. <b>Results:</b> at least one complication after 9.8% of interventions and a major complication (grade 3 or higher) after 3.5%; persistent sequelae after 0.9%, no infections. Intraprocedural events were mostly asymptomatic cement leakage, delayed events mostly screw migration. Complication rates differed by screw trajectory (adjusted p<0.001), not by indication (p=0.335). <b>Caveat:</b> retrospective; the share of oncology patients is not given in the abstract, and some authors also wrote the pelvic series of Dien et al. (Eur Radiol 2024).",
         202612, "Felicia et al.", {"d": "retro", "n": 630, "mc": 1, "cmp": 0, "t": "C"}],
    ),
    (
        ["Percutaneous Cementation for Improvement of Pain and Function for Osteolytic Pelvic Metastasis: A Systematic Review",
         "Journal of the American Academy of Orthopaedic Surgeons · 2024", HIR,
         "<b>Opzet:</b> geregistreerde systematische review (PROSPERO, PRISMA) van 14 studies van niveau I tot IV met 579 patiënten en 631 bekkenmetastasen; cement alleen bij 76,2%, aanvullende ablatie bij 13,3% en schroeffixatie bij 18,5%; gemiddelde follow-up 0,7 tot 26,4 maanden. <b>Resultaten:</b> alle 12 studies met pijn- of functiescores (430 patiënten) meldden een klinisch duidelijke verbetering op korte termijn. Meest voorkomende complicatie was lokale cementlekkage (162 van 631 laesies, 25,7%), daarna voorbijgaande lokale pijn (25 van 579 patiënten, 4,3%); geen majeure complicaties gemeld; 7 patiënten (1,2%) kregen een heringreep wegens aanhoudende klachten. <b>Kanttekening:</b> geen gepoolde effectmaat; vooral retrospectieve series met korte follow-up.",
         202401, "Hirase et al.", {"d": "meta", "n": 579, "cmp": 0, "t": "C"}],
        ["Percutaneous Cementation for Improvement of Pain and Function for Osteolytic Pelvic Metastasis: A Systematic Review",
         "Journal of the American Academy of Orthopaedic Surgeons · 2024", HIR,
         "<b>Design:</b> registered systematic review (PROSPERO, PRISMA) of 14 level I to IV studies with 579 patients and 631 pelvic metastases; cement alone in 76.2%, supplemental ablation in 13.3% and screw fixation in 18.5%; mean follow-up 0.7 to 26.4 months. <b>Results:</b> all 12 studies reporting pain or functional scores (430 patients) found clinically notable improvement at short-term follow-up. The most common complication was local cement leakage (162 of 631 lesions, 25.7%), followed by transient local pain (25 of 579 patients, 4.3%); no major complications were reported; 7 patients (1.2%) underwent re-intervention for persistent symptoms. <b>Caveat:</b> no pooled effect estimate; mostly retrospective series with short follow-up.",
         202401, "Hirase et al.", {"d": "meta", "n": 579, "cmp": 0, "t": "C"}],
    ),
    (
        ["Mechanisms and protective factors of pulmonary cement embolism associated with percutaneous cementoplasty for bone metastasis in the pelvis: A retro-prospective study",
         "Skeletal Radiology · 2025", PAR,
         "<b>Opzet:</b> analyse in één centrum van 208 patiënten met cementoplastiek van bekkenmetastasen (2008 tot 2024), van wie 158 met CT voor en na de ingreep; van 2021 tot 2023 werd een extra ontlastingsnaald gebruikt om de druk in het bot onder 10 kPa te houden. <b>Resultaten:</b> longcementembolie bij 20 patiënten (12,7%). Hypervasculaire primaire tumoren (hepatocellulair carcinoom en schildkliercarcinoom) gaven vaker embolie (p=0,05) en voorafgaande radiotherapie beschermde (p=0,02); de druk in het bot hing er niet mee samen. <b>Conclusie:</b> de auteurs adviseren extra voorzichtigheid bij hypervasculaire tumoren en waar mogelijk eerst radiotherapie. <b>Kanttekening:</b> retrospectief; zelfde eerste auteur en overlappende periode als Park et al. (Ann Surg Oncol 2021), dus waarschijnlijk deels dezelfde patiënten.",
         202501, "Park et al.", {"d": "retro", "n": 158, "cmp": 0, "t": "C"}],
        ["Mechanisms and protective factors of pulmonary cement embolism associated with percutaneous cementoplasty for bone metastasis in the pelvis: A retro-prospective study",
         "Skeletal Radiology · 2025", PAR,
         "<b>Design:</b> single-centre analysis of 208 patients with cementoplasty of pelvic metastases (2008 to 2024), of whom 158 had CT before and after the procedure; from 2021 to 2023 an additional decompression needle kept intraosseous pressure below 10 kPa. <b>Results:</b> pulmonary cement embolism in 20 patients (12.7%). Hypervascular primary cancers (hepatocellular carcinoma and thyroid cancer) were associated with embolism (p=0.05) and prior radiotherapy was protective (p=0.02); intraosseous pressure was not associated. <b>Conclusion:</b> the authors advise extra caution with hypervascular tumours and, where feasible, radiotherapy first. <b>Caveat:</b> retrospective; same first author and overlapping period as Park et al. (Ann Surg Oncol 2021), so probably partly the same patients.",
         202501, "Park et al.", {"d": "retro", "n": 158, "cmp": 0, "t": "C"}],
    ),
    (
        ["Cementoplasty of metastases of the proximal femur: is it a safe palliative option?",
         "Journal of Vascular and Interventional Radiology · 2012", DES,
         "<b>Opzet:</b> retrospectieve serie in één centrum van alle 21 opeenvolgende patiënten met een metastase in het proximale femur en een hoog fractuurrisico die cementoplastiek kregen (2003 tot 2010). <b>Resultaten:</b> fractuur binnen een jaar bij 40,6% (zeven fracturen). Het risico was hoger bij corticale aantasting over meer dan 30 mm (7 van 11 tegen 0 van 10; p=0,0005) en na een eerdere fractuur van de trochanter minor (3 van 3 tegen 4 van 18; p=0,0009). <b>Conclusie:</b> de auteurs achten cement alleen in het proximale femur alleen verantwoord bij corticale aantasting onder 30 mm en zonder eerdere fractuur van de trochanter minor. <b>Kanttekening:</b> klein en retrospectief, maar een van de weinige series die het falen van cement alleen in het femur laat zien.",
         201201, "Deschamps et al.", {"d": "retro", "n": 21, "cmp": 0, "t": "B"}],
        ["Cementoplasty of metastases of the proximal femur: is it a safe palliative option?",
         "Journal of Vascular and Interventional Radiology · 2012", DES,
         "<b>Design:</b> single-centre retrospective series of all 21 consecutive patients with a proximal femoral metastasis at high fracture risk treated with cementoplasty (2003 to 2010). <b>Results:</b> 1-year pathologic fracture rate 40.6% (seven fractures). Risk was higher with cortical involvement over 30 mm (7 of 11 versus 0 of 10; p=0.0005) and after a previous fracture of the lesser trochanter (3 of 3 versus 4 of 18; p=0.0009). <b>Conclusion:</b> the authors consider cement alone in the proximal femur acceptable only with cortical involvement below 30 mm and no previous lesser trochanter fracture. <b>Caveat:</b> small and retrospective, but one of the few series showing failure of cement alone in the femur.",
         201201, "Deschamps et al.", {"d": "retro", "n": 21, "cmp": 0, "t": "B"}],
    ),
    (
        ["Percutaneous Palliative Surgery for Femoral Neck Metastasis Using Hollow Perforated Screw Fixation and Bone Cement",
         "JBJS Open Access · 2017", KIM,
         "<b>Opzet:</b> serie van 87 patiënten (95 locaties) met een metastase in de femurhals, behandeld met percutane fixatie met holle, geperforeerde schroeven en cementinjectie (gemiddeld 19,8 ml); gemiddelde follow-up 10,1 maanden. <b>Resultaten:</b> bij 86,2% lokale of spinale anesthesie; gemiddelde operatieduur 35,9 minuten en bloedverlies 97,0 ml. Pijnscore van 6,8 naar 2,8 na 1 week en 2,9 na 6 weken (p<0,001); na 6 weken liep 80,8% (63 van 78). Majeure lokale complicaties (cementlekkage in het heupgewricht, falen van de fixatie) bij 10,5% (10 van 95 locaties); geen cementembolie op afstand. <b>Kanttekening:</b> niet-vergelijkende serie met een eigen schroefontwerp, uitgevoerd door orthopeden.",
         201701, "Kim et al.", {"d": "serie", "n": 87, "cmp": 0, "t": "C"}],
        ["Percutaneous Palliative Surgery for Femoral Neck Metastasis Using Hollow Perforated Screw Fixation and Bone Cement",
         "JBJS Open Access · 2017", KIM,
         "<b>Design:</b> series of 87 patients (95 sites) with femoral neck metastasis treated with percutaneous hollow perforated screw fixation and cement injection (mean 19.8 mL); mean follow-up 10.1 months. <b>Results:</b> local or spinal anaesthesia in 86.2%; mean operative time 35.9 minutes and blood loss 97.0 mL. Pain score from 6.8 to 2.8 at 1 week and 2.9 at 6 weeks (p<0.001); at 6 weeks 80.8% (63 of 78) could walk. Major local complications (cement leakage into the hip joint, fixation failure) in 10.5% (10 of 95 sites); no distant cement embolism. <b>Caveat:</b> non-comparative series with an in-house screw design, performed by orthopaedic surgeons.",
         201701, "Kim et al.", {"d": "serie", "n": 87, "cmp": 0, "t": "C"}],
    ),
    (
        ["Assessment of risk factors for occurrence or worsening of acetabular fracture following percutaneous cementoplasty of acetabulum malignancies",
         "European Journal of Radiology · 2019", HES,
         "<b>Opzet:</b> analyse in één kankercentrum van alle 140 cementoplastieken van het acetabulum bij 129 patiënten met een acetabulummetastase (2008 tot 2015); eindpunt het ontstaan of verergeren van een acetabulumfractuur op CT. <b>Resultaten:</b> 12,9% had al een gewrichtsfractuur; cementlekkage in het gewricht na 8,6%, vaker bij een bestaande gewrichtsfractuur (p=0,009). Bij 18 van de 111 patiënten met beeldvorming (16,2%) ontstond of verergerde een fractuur; alleen het (ook gedeeltelijk) vullen van alle aangedane delen van het acetabulum voorspelde fractuurvrije overleving (HR 3,8; p=0,031). <b>Kanttekening:</b> retrospectief en cement zonder schroeven; wijst erop dat onvolledige vulling een deel van het falen van cement alleen in het acetabulum verklaart.",
         201901, "Hesler et al.", {"d": "retro", "n": 129, "cmp": 0, "t": "C"}],
        ["Assessment of risk factors for occurrence or worsening of acetabular fracture following percutaneous cementoplasty of acetabulum malignancies",
         "European Journal of Radiology · 2019", HES,
         "<b>Design:</b> single cancer-centre analysis of all 140 acetabular cementoplasties in 129 patients with acetabular metastasis (2008 to 2015); endpoint occurrence or worsening of acetabular fracture on CT. <b>Results:</b> 12.9% had an articular fracture at baseline; intra-articular cement leakage after 8.6%, associated with a pre-existing articular fracture (p=0.009). Of 111 patients with imaging follow-up, 18 (16.2%) had a new or worsening fracture; only cement filling (even partial) of all involved acetabular locations predicted fracture-free survival (HR 3.8; p=0.031). <b>Caveat:</b> retrospective and cement without screws; suggests that incomplete filling explains part of the failure of cement alone in the acetabulum.",
         201901, "Hesler et al.", {"d": "retro", "n": 129, "cmp": 0, "t": "C"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)


# ---------- 2. Tekstwijzigingen (zes) ----------
def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == oud:
            lst[i] = nieuw_
            return True
        if s == nieuw_:
            return True
    print('NIET GEVONDEN:', oud[:80])
    return False


def vervang_in(s, oud, nieuw_):
    if nieuw_ in s:
        return s
    if oud not in s:
        print('NIET GEVONDEN:', oud[:80])
        return s
    return s.replace(oud, nieuw_)


# (a) crit[2]: falen van cement alleen in het proximale femur onderbouwd met Deschamps et al.
vervang_lijst(nl['crit'],
    "Cement alleen bij drukbelasting (acetabulumdak, sacrum); bij buig- en torsiekrachten, zoals in de femurhals, schroeven erbij, omdat cement daar onvoldoende weerstand biedt (Cazzato et al., Cardiovasc Intervent Radiol 2015; Tian et al., Cardiovasc Intervent Radiol 2015).",
    "Cement alleen bij drukbelasting (acetabulumdak, sacrum); bij buig- en torsiekrachten, zoals in de femurhals, schroeven erbij, omdat cement daar onvoldoende weerstand biedt: na cement alleen in het proximale femur een fractuur bij 7 van 11 patiënten met corticale aantasting over meer dan 30 mm (Cazzato et al., Cardiovasc Intervent Radiol 2015; Tian et al., Cardiovasc Intervent Radiol 2015; Deschamps et al., J Vasc Interv Radiol 2012).")
vervang_lijst(en['crit'],
    "Cement alone under compressive load (acetabular roof, sacrum); under bending and torsional forces, such as in the femoral neck, add screws, because cement offers insufficient resistance there (Cazzato et al., Cardiovasc Intervent Radiol 2015; Tian et al., Cardiovasc Intervent Radiol 2015).",
    "Cement alone under compressive load (acetabular roof, sacrum); under bending and torsional forces, such as in the femoral neck, add screws, because cement offers insufficient resistance there: after cement alone in the proximal femur, fracture in 7 of 11 patients with cortical involvement over 30 mm (Cazzato et al., Cardiovasc Intervent Radiol 2015; Tian et al., Cardiovasc Intervent Radiol 2015; Deschamps et al., J Vasc Interv Radiol 2012).")

# (b) results[5] Veiligheid: grootste veiligheidscohort van percutane osteosynthese erbij
vervang_lijst(nl['results'],
    "<b>Veiligheid</b>: complicaties bij 2,8% na schroeffixatie van het bekken (Goker et al., J Bone Joint Surg Am 2025); na cement in het bekken longcementembolie bij 11% en botcementimplantatiesyndroom bij 10%, allen zonder klachten (Park et al., Ann Surg Oncol 2021); cementlekkage buiten het bot bij 27,78%, zonder klinische gevolgen (Liu et al., Cardiovasc Intervent Radiol 2019).",
    "<b>Veiligheid</b>: majeure complicaties na 3,5% van 662 percutane osteosyntheses, 88,1% in het bekken en ook buiten de oncologie (multicentrisch; Felicia et al., Diagn Interv Imaging 2026); complicaties bij 2,8% na schroeffixatie van het bekken (Goker et al., J Bone Joint Surg Am 2025); na cement in het bekken longcementembolie bij 11% en botcementimplantatiesyndroom bij 10%, allen zonder klachten (Park et al., Ann Surg Oncol 2021); cementlekkage buiten het bot bij 27,78%, zonder klinische gevolgen (Liu et al., Cardiovasc Intervent Radiol 2019).")
vervang_lijst(en['results'],
    "<b>Safety</b>: complications in 2.8% after pelvic screw fixation (Goker et al., J Bone Joint Surg Am 2025); after pelvic cement, pulmonary cement embolism in 11% and bone cement implantation syndrome in 10%, all asymptomatic (Park et al., Ann Surg Oncol 2021); extraosseous cement leakage in 27.78%, without clinical consequences (Liu et al., Cardiovasc Intervent Radiol 2019).",
    "<b>Safety</b>: major complications after 3.5% of 662 percutaneous osteosyntheses, 88.1% in the pelvis and including non-oncological indications (multicentre; Felicia et al., Diagn Interv Imaging 2026); complications in 2.8% after pelvic screw fixation (Goker et al., J Bone Joint Surg Am 2025); after pelvic cement, pulmonary cement embolism in 11% and bone cement implantation syndrome in 10%, all asymptomatic (Park et al., Ann Surg Oncol 2021); extraosseous cement leakage in 27.78%, without clinical consequences (Liu et al., Cardiovasc Intervent Radiol 2019).")

# (c) res_groepen veiligheid: regel late infectie samengevoegd met het grote veiligheidscohort
for taal, m_oud, nieuw_r in (
    (nl, "Late infectie", {"m": "Majeure complicaties na percutane osteosynthese", "g": "3,5%",
                           "b": "662 ingrepen, multicentrisch en ook niet-oncologisch, geen infecties (Felicia et al., Diagn Interv Imaging 2026); in een bekkenserie late infectie bij 3 van 138 (Dien et al., Eur Radiol 2024)"}),
    (en, "Late infection", {"m": "Major complications after percutaneous osteosynthesis", "g": "3.5%",
                            "b": "662 procedures, multicentre and including non-oncological indications, no infections (Felicia et al., Diagn Interv Imaging 2026); late infection in 3 of 138 in a pelvic series (Dien et al., Eur Radiol 2024)"})):
    for g in taal['res_groepen']:
        if g.get('id') != 'alg':
            continue
        for i, r in enumerate(g['regels']):
            if r.get('m') == m_oud:
                g['regels'][i] = nieuw_r

# (d) toon, lim[1]: het verschil in revisies (16% tegen 5%) was niet significant (p=0,234)
vervang_lijst(nl['lim'],
    "Langdurige belastbaarheid nodig: na percutane fixatie van de femurhals vaker een revisie dan na een intramedullaire pen (16% tegen 5%; Jiang et al., Cardiovasc Intervent Radiol 2023).",
    "Langdurige belastbaarheid nodig: na percutane fixatie van de femurhals een revisie bij 16% tegen 5% na een intramedullaire pen, een niet-significant verschil (p=0,234; Jiang et al., Cardiovasc Intervent Radiol 2023).")
vervang_lijst(en['lim'],
    "Long-term weight-bearing needed: revision more often after percutaneous fixation of the femoral neck than after an intramedullary nail (16% versus 5%; Jiang et al., Cardiovasc Intervent Radiol 2023).",
    "Long-term weight-bearing needed: after percutaneous fixation of the femoral neck revision in 16% versus 5% after an intramedullary nail, a non-significant difference (p=0.234; Jiang et al., Cardiovasc Intervent Radiol 2023).")

# (e) toon, sterk.punten[2]: zelfde nuance in de kanttekening
nl['sterk']['punten'][2] = vervang_in(nl['sterk']['punten'][2],
    "na percutane fixatie van de femurhals vaker een revisie dan na een pen (16% tegen 5%; Jiang",
    "na percutane fixatie van de femurhals een revisie bij 16% tegen 5% na een pen (niet significant, p=0,234; Jiang")
en['sterk']['punten'][2] = vervang_in(en['sterk']['punten'][2],
    "percutaneous femoral neck fixation needed revision more often than a nail (16% versus 5%; Jiang",
    "percutaneous femoral neck fixation needed revision in 16% versus 5% after a nail (not significant, p=0.234; Jiang")

# (f) toon, vgl_sam femur (k en h): revisies niet significant vaker
for taal, k_oud, k_nieuw, h_oud, h_nieuw in (
    (nl,
     "dan na een intramedullaire pen, maar vaker een revisie. Eén kleine",
     "dan na een intramedullaire pen; revisies kwamen vaker voor, maar niet significant. Eén kleine",
     "0% na hemiartroplastiek (Jiang",
     "0% na hemiartroplastiek; AORIF tegen pen niet significant (p=0,234; Jiang"),
    (en,
     "than after an intramedullary nail, but more revisions. One small",
     "than after an intramedullary nail; revisions were more frequent, but not significantly. One small",
     "0% after hemiarthroplasty (Jiang",
     "0% after hemiarthroplasty; AORIF versus nail not significant (p=0.234; Jiang")):
    for g in taal['res_groepen']:
        if g.get('id') == 'femur':
            v = g['vgl_sam']['cement|chirurgie']
            v['k'] = vervang_in(v['k'], k_oud, k_nieuw)
            v['h'] = vervang_in(v['h'], h_oud, h_nieuw)

# ---------- 2b. crc-ablatie: bronvermelding bij de Lu-studie in results[2] (taak c8bcb22ec3) ----------
cc = d['cards']['crc-ablatie']
# Coordinator: korte vorm "Lu 2025", zodat crc-ablatie binnen de omvanggrens van 900 woorden blijft.
for _t, _a, _b in (('nl', "restweefsel (p=0,009", "). Een gematcht"), ('en', "residual tumour (p=0.009", "). A matched")):
    _r = cc[_t]['results'][2]
    _r = _r.replace(_a + "; Lu et al., Cancer Med 2025" + _b, _a + _b)
    if _a + "; Lu 2025" + _b not in _r:
        _r = vervang_in(_r, _a + _b, _a + "; Lu 2025" + _b)
    cc[_t]['results'][2] = _r

# ---------- 2c. afkorting tijdschrift ----------
d.setdefault('afkortingen', {})
if 'Journal of the American Academy of Orthopaedic Surgeons' not in d['afkortingen']:
    d['afkortingen']['Journal of the American Academy of Orthopaedic Surgeons'] = 'J Am Acad Orthop Surg'

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
index = {}
for x in G:
    if x.get('doi'):
        index[x['doi'].lower()] = x
    elif x.get('pmid'):
        index['pmid:' + str(x['pmid'])] = x


def gz(doi, titel, besluit, reden, bron='archief', kaart=K, pmid=None):
    sleutel = doi.lower() if doi else 'pmid:' + str(pmid)
    oud = index.get(sleutel)
    if oud is not None:
        # alleen eerder uitgestelde items van deze pagina opnieuw beslissen
        if oud.get('besluit') == 'uitgesteld' and oud.get('datum') != DATUM:
            oud.update({"datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden})
        return
    e = {}
    if doi:
        e["doi"] = doi
    if pmid:
        e["pmid"] = pmid
    e.update({"titel": titel, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron})
    G.append(e)
    index[sleutel] = e


# opgenomen
gz('10.1016/j.diii.2026.12.003', 'Safety of image-guided percutaneous osteosynthesis: A six-year cohort study.', 'opgenomen', 'grootste veiligheidscohort percutane osteosynthese (630 patiënten, 662 ingrepen, multicentrisch, gemengde indicaties); majeure complicaties 3,5%; latest, results en veiligheidsregel', bron='nieuw')
gz('10.5435/jaaos-d-23-00969', 'Percutaneous Cementation for Improvement of Pain and Function for Osteolytic Pelvic Metastasis: A Systematic Review.', 'opgenomen', 'systematische review cementoplastiek bekken, 14 studies, 579 patiënten; geen gepoolde effectmaat; latest')
gz('10.1007/s00256-025-05015-z', 'Mechanisms and protective factors of pulmonary cement embolism associated with percutaneous cementoplasty for bone metastasis in the pelvis: A retro-prospective study.', 'opgenomen', 'longcementembolie 12,7% van 158, vaker bij hypervasculaire tumoren; retrospectief, waarschijnlijk deels overlap met Park 2021; latest')
gz('10.1016/j.jvir.2012.06.027', 'Cementoplasty of metastases of the proximal femur: is it a safe palliative option?', 'opgenomen', 'ongunstig voor cement alleen in het femur: fractuur binnen een jaar 40,6%, 7 van 11 bij corticale aantasting >30 mm; klein (21); latest en crit[2]')
gz('10.2106/jbjs.oa.16.00018', 'Percutaneous Palliative Surgery for Femoral Neck Metastasis Using Hollow Perforated Screw Fixation and Bone Cement.', 'opgenomen', 'grootste serie femurhals (87 patiënten), majeure lokale complicaties 10,5%; screening noemde opzet onbekend, abstract is een niet-vergelijkende serie; latest')
gz('10.1016/j.ejrad.2019.108694', 'Assessment of risk factors for occurrence or worsening of acetabular fracture following percutaneous cementoplasty of acetabulum malignancies.', 'opgenomen', 'acetabulumcementoplastiek 129 patiënten: nieuwe of verergerde fractuur 16,2%, volledige vulling voorspellend (HR 3,8); latest')
# uitgesteld
gz('10.3390/cancers18172804', 'Outcomes of Percutaneous Stabilization for Pelvic Metastatic Bone Disease: A Systematic Review and Meta-Analysis.', 'uitgesteld', 'sterkste kandidaat (meta-analyse 25 studies: pijn -5,0 punten, complicaties 8%, heringrepen 4%), maar het totale aantal patiënten staat niet in het abstract en de volledige tekst kon niet worden opgehaald; zonder n geen bewijskracht-element')
gz('10.1007/s00330-025-11478-4', 'ESR Essentials: percutaneous bone consolidation-practice recommendations by the European Society of Musculoskeletal Radiology.', 'uitgesteld', 'praktijkaanbevelingen ESSR 2025, kandidaat voor guides; de aanbevelingen zelf niet ingezien (volledige tekst achter inlog), dus geen gl_kort mogelijk')
# gezien_archief
gz('10.1016/j.diii.2019.07.005', 'Percutaneous extra-spinal cementoplasty in patients with cancer: A systematic review of procedural details and clinical outcomes.', 'gezien_archief', 'systematische review techniek (30 artikelen, 652 patiënten) zonder gepoolde uitkomst; Hirase (bekken) en Cazzato (lange pijpbeenderen) op de pagina dekken de uitkomsten')
gz('10.1007/s00330-015-3971-1', 'Percutaneous osteosynthesis in the pelvis in cancer patients.', 'gezien_archief', 'vroege serie percutane osteosynthese (64 patiënten, femurfractuur 5,7%); opgevolgd door grotere FICS-series op de pagina (Roux 2018, Dassa 2020, Dien 2024)', bron='kandidaten')
gz(None, 'Clinical benefits of femoroplasty: a nonsurgical alternative for the management of femoral metastases.', 'gezien_archief', 'femoroplastiek zonder fixatie bij 80 patiënten, alleen pijn op 7 en 30 dagen, geen fractuurcijfers; geen vergelijking', pmid='24850104')
gz('10.1007/s00330-016-4347-x', 'Comparison of percutaneous long bone cementoplasty with or without embedding a cement-filled catheter for painful long bone metastases with impending fracture.', 'gezien_archief', 'techniekvariant (36 patiënten, cementgevulde katheter), niet gerandomiseerd; Tian en Kitridis op de pagina dekken cement met of zonder versterking')
gz('10.1016/j.jvir.2019.11.029', 'Minimally Invasive Image-Guided Ablation, Osteoplasty, Reinforcement, and Internal Fixation (AORIF) for Osteolytic Lesions in the Pelvis and Periarticular Regions of Weight-Bearing Bones.', 'gezien_archief', 'eerste AORIF-serie (23 patiënten); grotere serie van dezelfde techniek (Dussik, Radiology 2023) op de pagina')
gz('10.3390/jcm12144613', 'Bone Mass Changes Following Percutaneous Radiofrequency Ablation, Osteoplasty, Reinforcement, and Internal Fixation of Periacetabular Osteolytic Metastases.', 'gezien_archief', 'beeldvormingsuitkomst (HU) bij 21 van 70 AORIF-patiënten; geen klinische uitkomst')
gz('10.1007/s00520-020-05783-5', 'Combination therapy with percutaneous osteoplasty and transcatheter arterial chemoembolization for the treatment of pelvic bone metastases: preliminary report.', 'gezien_archief', 'osteoplastiek met of zonder TACE (50 tegen 50), geen verschil in pijn; TACE bij botmetastasen geen standaardzorg, niet gecorrigeerd')
gz('10.3389/fonc.2025.1673676', '125I seed brachytherapy with cement augmentation versus cement alone for acetabular metastases: a comparative study.', 'gezien_archief', '125I-zaadjes plus cement tegen cement (30 tegen 34), retrospectief; buiten de gangbare zorg in Nederland')
gz('10.1016/j.diii.2022.01.002', 'Percutaneous screw fixation of pelvic bone metastases using cone-beam computed tomography navigation.', 'gezien_archief', 'techniekvraag (navigatie, 35 patiënten), geen nieuwe klinische uitkomst')
gz('10.1007/s00270-020-02715-y', 'Cement Plug Fragmentation Following Percutaneous Cementoplasty of the Bony Pelvis: Is it a Frequent Finding in Clinical Practice?', 'gezien_archief', 'fragmentatie van de cementplug 2% van 98 ingrepen, gemengd maligne en insufficiëntie')
gz('10.1007/s00330-014-3357-9', 'Percutaneous long bone cementoplasty of the limbs: experience with fifty-one non-surgical patients.', 'gezien_archief', 'eencentrumserie lange pijpbeenderen (51 patiënten, fractuur 9,1%); systematische review van Cazzato (2015) op de pagina dekt dit')
gz('10.1007/s00256-019-3156-0', 'Cementoplasty of pelvic bone metastases: systematic assessment of lesion filling and other factors that could affect the clinical outcomes.', 'gezien_archief', '40 patiënten, vulling niet gecorreleerd met pijn; Hesler (129) op de pagina beantwoordt de vraag naar vulling beter')
gz('10.1016/j.ejso.2013.12.015', 'Percutaneous femoroplasty for the treatment of proximal femoral metastases.', 'gezien_archief', 'femoroplastiek zonder fixatie, 21 patiënten; geen fracturen in 6 tot 12 maanden, klein')
gz('10.1302/0301-620x.98b5.35312', 'Closed intramedullary nailing with percutaneous cement augmentation for long bone metastases.', 'gezien_archief', 'chirurgische penfixatie met en zonder cement (43 tegen 27); orthopedische techniek, geen percutane consolidatie als zelfstandige behandeling')
gz('10.1007/s00264-026-06970-5', 'The effectiveness and safety of tripod-enhanced percutaneous reconstruction combined with local tumour inactivation for periacetabular metastases: a long-term follow-up study.', 'gezien_archief', 'retrospectief, 31 patiënten, één centrum; grotere periacetabulaire series op de pagina', bron='nieuw')
gz('10.1055/a-2725-0345', 'Image-guided Percutaneous Osteosynthesis: Beyond the Limits.', 'gezien_archief', 'narratief techniekoverzicht zonder eigen data; geen aanbevelingen van een vereniging', bron='nieuw')
gz('10.1016/j.rcl.2026.05.005', 'Minimally Invasive Percutaneous Interventions in Management of Bone Tumors.', 'gezien_archief', 'narratief overzicht zonder eigen data', bron='nieuw')
# afgewezen
gz('10.1016/j.jbspin.2026.106076', 'Interventional radiology in bone metastases: Current concepts and perspectives.', 'afgewezen', 'zwak bewijs: breed narratief overzicht zonder eigen data', bron='kandidaten')
gz('10.3174/ajnr.a1574', 'Percutaneous cement augmentations of malignant lesions of the sacrum and pelvis.', 'afgewezen', 'zwak bewijs: 12 patiënten, alleen kwalitatieve pijnuitkomst')
gz('10.1186/s13018-017-0514-2', 'Percutaneous internal fixation with Y-STRUT® device to prevent both osteoporotic and pathological hip fractures: a prospective pilot study.', 'afgewezen', 'zwak bewijs: 16 femurhalzen, waarvan 12 oncologisch')
gz('10.1007/s00270-022-03186-z', 'Combination of Percutaneous Screw Fixation and Cementoplasty for Lytic Bone Metastases: Feasibility, Safety and Clinical Outcomes.', 'afgewezen', 'zwak bewijs: 11 patiënten')
gz('10.7507/1002-1892.202211038', '[Percutaneous hollow screw internal fixation combined with cementoplasty in treatment of periacetabular metastasis].', 'afgewezen', 'zwak bewijs: 16 patiënten')
gz('10.1245/s10434-024-16627-5', 'Comparison of Percutaneous Techniques for Stabilization of Osteolytic Lesions of the Periacetabular Region Due to Metastatic Bone Disease.', 'afgewezen', 'zwak bewijs: narratief overzicht ondanks "comparison" in de titel; screening noemde het ten onrechte prospectief')
gz('10.2106/jbjs.24.00908', 'A Comprehensive Analysis of Percutaneous Screw Fixation for Metastatic Lesion of the Pelvis: Outcomes of 107 Cases.', 'afgewezen', 'dubbel: Goker et al. staat op de pagina met de PubMed-link 39977531')
gz('10.2106/jbjs.st.22.00034', 'A Surgical Technique Guide for Percutaneous Screw Fixation for Metastatic Pelvic Lesions.', 'afgewezen', 'geen getallen: techniekgids')
gz('10.1007/s00330-022-08742-2', 'Reinforced cementoplasty for pelvic tumour lesions and pelvic traumatic fractures: preliminary experience.', 'afgewezen', 'zwak bewijs: 22 patiënten, gemengd tumor en trauma')
gz('10.1302/0301-620x.91b8.21892', 'The treatment of metastasis to the femoral neck using percutaneous hollow perforated screws with cement augmentation.', 'afgewezen', 'zwak bewijs: 11 patiënten zonder getallen; grotere serie van dezelfde techniek (Kim 2017) opgenomen')
gz('10.1016/j.suronc.2014.03.006', 'Palliative percutaneous stabilization of lower extremity for bone metastasis using flexible nails and bone cement.', 'afgewezen', 'zwak bewijs: 15 patiënten')
gz('10.1016/j.suronc.2015.05.003', 'Minimally invasive surgery for femoral neck fractures using bone cement infusible hollow-perforated screw in high-risk patients with advanced cancer.', 'afgewezen', 'zwak bewijs: 12 patiënten')
gz('10.1097/md.0000000000017029', 'Improving functional outcome and quality of life for patients with metastatic lesion of acetabulum undergoing cement augmentation.', 'afgewezen', 'zwak bewijs: 15 patiënten')
gz('10.3390/curroncol33040217', 'Ablation-First Balloon-Assisted Acetabuloplasty for Painful Acetabular Metastases: Clinical Outcomes and Mechanical Rationale.', 'afgewezen', 'zwak bewijs: 16 patiënten, korte follow-up', bron='nieuw')
gz('10.1002/jor.24945', 'Pelvis weight-bearing ability after minimally invasive stabilizations for periacetabular lesion.', 'afgewezen', 'fantoomstudie: biomechanisch op kunststof hemibekkens (wel steun voor schroeven met cement bij Harrington III)')
gz('10.1016/j.msec.2018.10.028', 'Gold is for the mistress, silver for the maid: Enhanced mechanical properties, osteoinduction and antibacterial activity due to iron doping of tricalcium phosphate bone cements.', 'afgewezen', 'diermodel of materiaalonderzoek')
gz('10.1039/c9tb00246d', 'Tricalcium silicate/graphene oxide bone cement with photothermal properties for tumor ablation.', 'afgewezen', 'diermodel of materiaalonderzoek')
gz(None, 'Percutaneous Sacroplasty for Non-neoplastic Osteoporotic Sacral Insufficiency Fractures.', 'afgewezen', 'geen oncologie', pmid='28158156')
gz('10.5137/1019-5149.jtn.49543-25.2', 'Patterns of Pedicle Wall Violations Following Thoracolumbar Stabilization in Osteoporotic and Non-Osteoporotic Patients.', 'afgewezen', 'geen oncologie: pedikelschroeven, vooral niet-oncologisch', kaart=None)
gz('10.1007/s00701-026-06778-7', 'Percutaneous modified iliac screw fixation: technique and clinical experience.', 'afgewezen', 'zwak bewijs: 10 patiënten, sacropelviene fixatie bij wervelchirurgie', bron='nieuw')
for doi, t in [
    ('10.1007/s00132-019-03708-7', 'Percutaneous osteoplasty for the management of a pubic bone metastasis.'),
    ('10.1007/s13691-024-00731-0', 'Mini-open periacetabular cementoplasty for periacetabular bone metastasis: a report of two cases.'),
    ('10.3747/co.2007.95', 'Percutaneous cementoplasty of lytic metastasis in left acetabulum.'),
    ('10.2106/jbjs.cc.25.00562', 'Ablation, Osteoplasty, Reinforcement, and Internal Fixation Allows for Subsequent Hip Arthroplasty Reconstruction'),
]:
    gz(doi, t, 'afgewezen', 'case report')
for doi, t in [
    ('10.1016/j.tvir.2022.100803', 'Percutaneous osteoplasty in long bones: Current status and assessment of outcomes.'),
    ('10.1016/j.tvir.2024.100989', 'Extra axial bone ablation with augmentation.'),
    ('10.1055/s-0038-1669468', 'Image-Guided Bone Consolidation in Oncology.'),
    ('10.1055/s-0038-1673359', 'Percutaneous Fixation by Internal Cemented Screw for the Treatment of Unstable Osseous Disease in Cancer Patients.'),
    ('10.1055/s-0039-1693982', 'Minimally Invasive Stabilization Using Screws and Cement for Pelvic Metastases: Technical Considerations for the Pelvic "Screw and Glue" Technique.'),
    ('10.1615/critrevbiomedeng.2021037591', 'PMMA Bone Cement in Interventional Oncology.'),
    ('10.1016/j.bulcan.2016.12.009', '[Image-guided bone consolidation in oncology: Cementoplasty and percutaneous screw fixation].'),
    ('10.2106/jbjs.st.23.00070', 'Tripod Fixation of Periacetabular Metastatic Lesions Using the IlluminOss Device.'),
]:
    gz(doi, t, 'afgewezen', 'zwak bewijs: narratief overzicht of techniekbeschrijving zonder eigen uitkomsten')
for pmid, t in [
    ('33438929', 'Minimally Invasive Stabilization of Periacetabular Metastasis.'),
    ('35254784', 'Ablation, Osteoplasty, Reinforcement, and Internal Fixation as a New Alternative First-Line Management for Osteolytic Pelvic Metastases.'),
    ('35254785', 'Fluoroscopic Percutaneous Fixation of Periacetabular Metastatic Cancer: The Tripod Technique.'),
]:
    gz(None, t, 'afgewezen', 'zwak bewijs: narratief overzicht of techniekbeschrijving zonder eigen uitkomsten', pmid=pmid)
# wacht_op_index: relevante series zonder abstract in de bestanden
for doi, t in [
    ('10.1148/rycan.2021200137', 'Prophylactic Percutaneous Consolidation of Large Osteolytic Tumors of the Pelvic Ring Using Fixation by Internal Cemented Screws.'),
    ('10.1007/s00270-016-1389-z', 'Percutaneous Image-Guided Screw Fixation of Bone Lesions in Cancer Patients: Double-Centre Analysis of Outcomes including Local Evolution of the Treated Focus.'),
    ('10.2106/jbjs.21.00518', 'Percutaneous Screw Stabilization of Non-Periacetabular Pelvic Lesions Caused by Metastatic Cancer and Multiple Myeloma.'),
    ('10.2106/jbjs.20.00546', 'Minimally Invasive Stabilization with or without Ablation for Metastatic Periacetabular Tumors.'),
    ('10.1002/jso.27284', 'Minimally invasive management of pathologic fractures of the pelvis and sacrum: Tumor ablation and fracture stabilization.'),
    ('10.1007/s00256-025-05066-2', 'Image-guided percutaneous screw fixation in pathological fractures of the roof of the acetabulum.'),
]:
    gz(doi, t, 'wacht_op_index', 'abstract ontbreekt')
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('f87c1b01d8', "De getallen komen niet uit Dussik et al. maar uit de andere bronnen in dezelfde regel: 107 procedures, 6,1 naar 2,1 en 97,2% staan letterlijk in het abstract van Roux et al., Radiology 2018 (10.1148/radiol.2018181105); 178 patiënten en 6,1 naar 2,4 in het abstract van Park et al., Ann Surg Oncol 2021 (10.1245/s10434-021-10640-8)."),
    ('e2dad1b99d', "343 patiënten en p=0,41 staan in het abstract van Kitridis et al., Injury 2020 (10.1016/j.injury.2020.02.045); 40 patiënten en 89% tegen 57% in het abstract van Tian et al., CVIR 2015 (10.1007/s00270-015-1133-0). De taak koppelde de regel aan Cox et al."),
    ('4b2db4a96f', "10% (botcementimplantatiesyndroom) staat in het abstract van Park et al., Ann Surg Oncol 2021: 'bone cement implantation syndrome was observed in 11% and 10%'; 2,8% in het abstract van Goker et al., J Bone Joint Surg Am 2025 (PMID 39977531): 'Complications were observed in 3 cases (2.8%)'. De taak koppelde de regel aan Liu et al."),
    ('b321cf71d2', "14 en 17 staan uitgeschreven in het abstract van Dowd et al.: 'Seventeen open and 48 minimally invasive patients' en 'Fourteen open and 32 minimally invasive patients had minimum 3-month follow-up'."),
    ('aec1b36a65', "3,6 en 3,64 staan in het abstract van Chlorogiannis et al., Cancers 2023 (10.3390/cancers15245806): 'RR: 3.60' en 'RR: 3.64'; de regel noemt die meta-analyse, de taak koppelde de getallen aan de daarop volgende studie van Vasiniotis Kamarinos et al."),
    ('7a447d52ef', "2,2 en 5,9 staan letterlijk in het abstract van COVER-ALL (10.1016/S2468-1253(25)00024-X) met een Lancet-middenpunt als decimaalteken: 'mean minimal ablative margin of 2·2 mm (SD 2·8) in the control group and 5·9 mm (2·7)'; de automatische controle herkent het middenpunt niet."),
    ('c8bcb22ec3', "30 en 48 maanden komen uit Lu et al., Cancer Med 2025 (10.1002/cam4.70735), abstract: 'shorter in the residual tumor group (30 vs. 48 months, p = 0.009)'. De zin miste de bronvermelding; die is toegevoegd in results[2] (nl en en)."),
    ('c532d4eb50', "Beoordeeld: vroege serie percutane osteosynthese (64 patiënten, 2015); gezien_archief, opgevolgd door grotere series op de pagina."),
    ('452a394078', "Beoordeeld: narratief techniekoverzicht zonder eigen data; gezien_archief."),
    ('fe3e684015', "Opgenomen in latest (Felicia et al., Diagn Interv Imaging 2026), results[5] en de veiligheidsregel aangevuld."),
    ('b4c202b469', "Opname, verdoving en herstel waren al ingevuld met bron. Herhaalbaarheid: geen bron op de pagina die het letterlijk noemt (Hirase et al. meldt alleen heringrepen bij 1,2% wegens aanhoudende klachten); bewust leeg gelaten."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    ('doi.org/10.1016/j.diii.2026.12.003', {"geen": True, "bewijs": ["A total of 630 patients (362 women; median age, 69 years) underwent 662 interventions involving 1018 screws"]}),
    ('doi.org/10.5435/jaaos-d-23-00969', {"geen": True, "bewijs": ["Fourteen studies with 579 patients (278 men, 301 women) and 631 metastatic pelvic lesions were included in the study."]}),
    ('doi.org/10.1007/s00256-025-05015-z', {"geen": True, "bewijs": ["Data from 208 patients who underwent percutaneous cementoplasty for pelvic metastatic lesions between 2008 and 2024 were retrospectively analyzed."]}),
    ('doi.org/10.1016/j.jvir.2012.06.027', {"geen": True, "bewijs": ["all consecutive patients who underwent cementoplasty for metastases of the proximal femur who had a high risk for fracture (N = 21)"]}),
    ('doi.org/10.2106/jbjs.oa.16.00018', {"geen": True, "bewijs": ["The study included 87 patients"]}),
    ('doi.org/10.1016/j.ejrad.2019.108694', {"geen": True, "bewijs": ["All patients who underwent PCA in our comprehensive cancer center for an acetabular metastasis between January 2008 and December 2015 were included."]}),
    ('pubmed.ncbi.nlm.nih.gov/39977531', {"geen": True, "bewijs": ["The study included 103 consecutive patients"]}),
    ('doi.org/10.1007/s00270-015-1082-7', {"geen": True, "bewijs": ["13 matched the inclusion criteria covering 196 PLBC patients"]}),
    ('link.springer.com/article/10.1007/s00270-024-03746-5', {"geen": True, "bewijs": ["Nineteen procedures among 18 patients were carried out"]}),
    ('doi.org/10.1148/radiol.221401', {"geen": True, "bewijs": ["clinical data from 50 patients (mean age, 65 years ± 14 [SD]; 25 men, 25 women) with osteolytic periacetabular metastases or myeloma"]}),
    ('doi.org/10.3389/fonc.2025.1494377', {"geen": True, "bewijs": ["Thirty patients with sacral metastases who underwent sacroplasty with or without ablation and screw fixation"]}),
]:
    if u not in P['pubs']:
        v = dict(v)
        v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 6. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, r in [
    ('doi.org/10.1016/j.diii.2026.12.003', 'eenarmig veiligheidscohort, geen vergelijking tussen behandelingen'),
    ('doi.org/10.5435/jaaos-d-23-00969', 'systematische review van niet-vergelijkende series'),
    ('doi.org/10.1007/s00256-025-05015-z', 'risicofactoren binnen één behandelgroep, geen vergelijkende arm'),
    ('doi.org/10.1016/j.jvir.2012.06.027', 'risicofactoren binnen één behandelgroep, geen vergelijkende arm'),
    ('doi.org/10.2106/jbjs.oa.16.00018', 'eenarmige serie'),
    ('doi.org/10.1016/j.ejrad.2019.108694', 'risicofactoren binnen één behandelgroep, geen vergelijkende arm'),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": [], "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
