#!/usr/bin/env python3
# Kaartenronde 2026-12-24, pagina bot-ablatie, plus twee getal_herleiden-taken op conduit-enkelj (ac5dff2e1c, e71b9fec06).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen:
# - Lindquester et al., J Vasc Interv Radiol 2025 (10.1016/j.jvir.2025.01.045): abstract in data/archief/screening/2025.json.
# - Cazzato et al., Radiology 2020 (10.1148/radiol.2020191905): abstract in data/archief/screening/2020.json.
# - Auloge et al., Radiology 2019 (10.1148/radiol.2019181262): abstract in data/archief/screening/2019.json.
# - Gardner et al., J Bone Joint Surg Am 2017 (10.2106/jbjs.16.01182): abstract in data/archief/screening/2017.json.
# - Dux et al., Eur Radiol 2026 (10.1007/s00330-026-13035-z): abstract in data/bronnen/nieuw.json (overzicht, geen getallen).
# - MOTION (Jennings et al., Radiol Imaging Cancer 2021), volledige tekst (auteursversie op escholarship.org):
#   alleen gebruikt voor taken-afgehandeld en belasting.json, niet voor nieuwe kaarttekst.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'bot-ablatie'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    # schrijf terug zoals het bestand al geschreven is (indent=1, met of zonder slot-newline)
    with open(p, 'rb') as f:
        f.seek(0, 2)
        nl_eind = False
        if f.tell() > 0:
            f.seek(-1, 2)
            nl_eind = f.read(1) == b'\n'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        if nl_eind:
            f.write('\n')


def norm(u):
    u = u.lower().strip()
    for p in ('https://', 'http://'):
        if u.startswith(p):
            u = u[len(p):]
    for p in ('www.', 'dx.'):
        if u.startswith(p):
            u = u[len(p):]
    u = u.replace('link.springer.com/article/', 'doi.org/')
    return u.rstrip('/')


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

LIN = 'https://doi.org/10.1016/j.jvir.2025.01.045'
CAZ = 'https://doi.org/10.1148/radiol.2020191905'
AUL = 'https://doi.org/10.1148/radiol.2019181262'
GAR = 'https://doi.org/10.2106/jbjs.16.01182'
DUX = 'https://doi.org/10.1007/s00330-026-13035-z'

# ---------- 1. Nieuwe publicaties in latest ----------
nieuw = [
    (
        ["Percutaneous Ablation versus Radiotherapy for Pain Related to Bone and Soft Tissue Malignancies: A Multipayor Database Analysis of Outcomes",
         "Journal of Vascular and Interventional Radiology · 2025", LIN,
         "<b>Opzet:</b> retrospectieve analyse van de Amerikaanse MarketScan-claimsdatabase (2009 tot 2022) van opnames wegens acute kankerpijn bij pijnlijke bot- of wekedelentumoren, behandeld met percutane palliatieve ablatie of uitwendige radiotherapie; gecorrigeerd met multivariabele modellen (demografie, comorbiditeit, regio en kalenderjaar) en gevoeligheidsanalyses met coarsened exact matching. <b>Resultaten:</b> van 19.793 opnames kregen 185 (0,9%) ablatie en 19.608 (99,1%) radiotherapie. Ablatie ging samen met een kortere opnameduur (-2,0 dagen; 95% BI -3,9 tot -0,03; p=0,046), een lagere ziekenhuissterfte (-3,4 procentpunt; 95% BI -5,6 tot -1,3; p=0,002) en minder heropnames binnen 30 dagen (-7,4 procentpunt; 95% BI -13,7 tot -1,2; p=0,019), zonder significant verschil in totale ziekenhuiskosten (p=0,11). <b>Kanttekening:</b> niet gerandomiseerd en met sterk ongelijke groepen, dus selectie (wie voor ablatie in aanmerking kwam) kan het verschil deels verklaren; bot en weke delen samen; alleen ziekenhuisuitkomsten, geen pijnrespons. <b>Betekenis:</b> de enige gecorrigeerde vergelijking met radiotherapie op opnameduur, heropname en kosten.",
         202501, "Lindquester et al.", {"d": "retro", "n": 19793, "mc": 1, "cmp": 1, "t": "B"}],
        ["Percutaneous Ablation versus Radiotherapy for Pain Related to Bone and Soft Tissue Malignancies: A Multipayor Database Analysis of Outcomes",
         "Journal of Vascular and Interventional Radiology · 2025", LIN,
         "<b>Design:</b> retrospective analysis of the US MarketScan claims database (2009 to 2022) of admissions for acute cancer-related pain from painful bone or soft tissue tumours, treated with percutaneous palliative ablation or external beam radiotherapy; adjusted with multivariable models (demographics, comorbidity, region and calendar year) and sensitivity analyses with coarsened exact matching. <b>Results:</b> of 19,793 admissions, 185 (0.9%) received ablation and 19,608 (99.1%) radiotherapy. Ablation was associated with a shorter length of stay (-2.0 days; 95% CI -3.9 to -0.03; p=0.046), lower in-hospital mortality (-3.4 percentage points; 95% CI -5.6 to -1.3; p=0.002) and fewer 30-day readmissions (-7.4 percentage points; 95% CI -13.7 to -1.2; p=0.019), with no significant difference in total hospitalisation costs (p=0.11). <b>Caveat:</b> not randomised and with highly unequal groups, so selection (who was considered for ablation) may partly explain the difference; bone and soft tissue combined; hospital outcomes only, no pain response. <b>Meaning:</b> the only adjusted comparison with radiotherapy on length of stay, readmission and cost.",
         202501, "Lindquester et al.", {"d": "retro", "n": 19793, "mc": 1, "cmp": 1, "t": "B"}],
    ),
    (
        ["Complications Following Percutaneous Image-guided Radiofrequency Ablation of Bone Tumors: A 10-year Dual-Center Experience",
         "Radiology · 2020", CAZ,
         "<b>Opzet:</b> retrospectieve studie in twee centra (januari 2008 tot april 2018) van opeenvolgende patiënten met RFA van primaire of metastatische bottumoren; 169 patiënten met 217 tumoren; complicaties volgens CTCAE. <b>Resultaten:</b> totale complicatiekans 30,0% (65 van 217; 95% BI 23,8 tot 36,0%); majeure complicaties 2,3% (5 van 217), het vaakst secundaire fractuur (1,8%); minor complicaties 27,7%, het vaakst directe pijn na de ingreep (18,0%). Risicofactoren voor complicaties waren een tumor groter dan 3 cm (aangepaste OR 2,4; p=0,03) en eerdere radiotherapie (aangepaste OR 3,8; p=0,02). <b>Kanttekening:</b> primaire en metastatische tumoren samen; pijnrespons en lokale controle niet gerapporteerd; overlap met De Marini et al. (Int J Hyperthermia 2020) uit hetzelfde centrum en tijdvak is waarschijnlijk.",
         202001, "Cazzato et al.", {"d": "retro", "n": 169, "mc": 1, "cmp": 0, "t": "A"}],
        ["Complications Following Percutaneous Image-guided Radiofrequency Ablation of Bone Tumors: A 10-year Dual-Center Experience",
         "Radiology · 2020", CAZ,
         "<b>Design:</b> retrospective dual-centre study (January 2008 to April 2018) of consecutive patients undergoing RFA of primary or metastatic bone tumours; 169 patients with 217 tumours; complications graded by CTCAE. <b>Results:</b> overall complication rate 30.0% (65 of 217; 95% CI 23.8 to 36.0%); major complications 2.3% (5 of 217), most often secondary fracture (1.8%); minor complications 27.7%, most often immediate post-procedural pain (18.0%). Risk factors for complications were tumour size above 3 cm (adjusted OR 2.4; p=0.03) and previous radiotherapy (adjusted OR 3.8; p=0.02). <b>Caveat:</b> primary and metastatic tumours combined; pain response and local control not reported; overlap with De Marini et al. (Int J Hyperthermia 2020) from the same centre and period is likely.",
         202001, "Cazzato et al.", {"d": "retro", "n": 169, "mc": 1, "cmp": 0, "t": "A"}],
    ),
    (
        ["Complications of Percutaneous Bone Tumor Cryoablation: A 10-year Experience",
         "Radiology · 2019", AUL,
         "<b>Opzet:</b> retrospectieve studie in één centrum (januari 2008 tot november 2017) van 239 opeenvolgende patiënten met cryoablatie van 320 primaire of metastatische bottumoren; complicaties volgens CTCAE en multivariabele analyse van risicofactoren. <b>Resultaten:</b> totale complicatiekans 9,1% (29 van 320); majeure complicaties 2,5% (8 van 320), het vaakst secundaire fractuur (1,2%, gemiddeld na 71 dagen); infectie, tumorzaaiing, bloeding en ernstige hypotensie elk bij 0,3%. Minor complicaties: pijn na de ingreep 2,2%, perifere neuropathie 0,9% en voorbijgaande paresthesie 0,9%. Majeure complicaties gingen samen met een leeftijd boven 70 jaar (OR 7,1; p=0,01) en meer dan drie cryonaalden (OR 23,6; p=0,01); alle complicaties ook met ECOG boven 2 (p=0,01) en cryoablatie van lange pijpbeenderen (OR 17,8; p=0,01). <b>Kanttekening:</b> één expertcentrum, primaire en metastatische tumoren samen, ook kinderen; overlap met De Marini et al. (Int J Hyperthermia 2020) uit hetzelfde centrum is waarschijnlijk.",
         201901, "Auloge et al.", {"d": "retro", "n": 239, "mc": 0, "cmp": 0, "t": "A"}],
        ["Complications of Percutaneous Bone Tumor Cryoablation: A 10-year Experience",
         "Radiology · 2019", AUL,
         "<b>Design:</b> single-centre retrospective study (January 2008 to November 2017) of 239 consecutive patients undergoing cryoablation of 320 primary or metastatic bone tumours; complications graded by CTCAE with multivariable analysis of risk factors. <b>Results:</b> overall complication rate 9.1% (29 of 320); major complications 2.5% (8 of 320), most often secondary fracture (1.2%, mean delay 71 days); infection, tumour seeding, bleeding and severe hypotension each in 0.3%. Minor complications: post-procedural pain 2.2%, peripheral neuropathy 0.9% and temporary paraesthesia 0.9%. Major complications were associated with age above 70 years (OR 7.1; p=0.01) and use of more than three cryoprobes (OR 23.6; p=0.01); all complications also with ECOG above 2 (p=0.01) and long-bone cryoablation (OR 17.8; p=0.01). <b>Caveat:</b> one expert centre, primary and metastatic tumours combined, children included; overlap with De Marini et al. (Int J Hyperthermia 2020) from the same centre is likely.",
         201901, "Auloge et al.", {"d": "retro", "n": 239, "mc": 0, "cmp": 0, "t": "A"}],
    ),
    (
        ["Cryoablation of Bone Metastases from Renal Cell Carcinoma for Local Tumor Control",
         "Journal of Bone and Joint Surgery · 2017", GAR,
         "<b>Opzet:</b> retrospectieve studie in één centrum (2007 tot 2014) van 40 patiënten met 50 botmetastasen van niercelcarcinoom, behandeld met cryoablatie gericht op volledige lokale controle (niet alleen palliatie); 68% in het bekken, gemiddelde grootte 3,4 cm, mediane follow-up 35 maanden. <b>Resultaten:</b> lokale tumorcontrole per laesie 82% (41 van 50); bij oligometastatische ziekte (hooguit 5 metastasen) 96% (24 van 25 patiënten) tegen 53,3% (8 van 15) bij meer dan 5 metastasen (p=0,001). Een groter verschil tussen ijsbal en laesie ging samen met minder recidief (2,2 tegen 1,35 cm; p=0,005). Drie graad 3-complicaties en één graad 4-complicatie. <b>Kanttekening:</b> klein, retrospectief, uit één centrum en alleen niercelcarcinoom; geen vergelijking met chirurgie of radiotherapie.",
         201701, "Gardner et al.", {"d": "retro", "n": 40, "mc": 0, "cmp": 0, "t": "C"}],
        ["Cryoablation of Bone Metastases from Renal Cell Carcinoma for Local Tumor Control",
         "Journal of Bone and Joint Surgery · 2017", GAR,
         "<b>Design:</b> single-centre retrospective study (2007 to 2014) of 40 patients with 50 bone metastases from renal cell carcinoma, treated with cryoablation aimed at complete local control (not palliation alone); 68% in the pelvis, mean size 3.4 cm, median follow-up 35 months. <b>Results:</b> local tumour control per lesion 82% (41 of 50); in oligometastatic disease (at most 5 metastases) 96% (24 of 25 patients) against 53.3% (8 of 15) with more than 5 metastases (p=0.001). A larger difference between ice ball and lesion was associated with less recurrence (2.2 against 1.35 cm; p=0.005). Three grade 3 complications and one grade 4 complication. <b>Caveat:</b> small, retrospective, single-centre and renal cell carcinoma only; no comparison with surgery or radiotherapy.",
         201701, "Gardner et al.", {"d": "retro", "n": 40, "mc": 0, "cmp": 0, "t": "C"}],
    ),
    (
        ["Evolving role of cryoablation and cryoneurolysis for interventional pain management",
         "European Radiology · nov 2026", DUX,
         "<b>Opzet:</b> narratief overzicht over cryotherapie in de pijnbehandeling: cryoablatie van benigne en maligne bottumoren (waaronder metastasen) en wekedelentumoren, met curatieve of palliatieve intentie, en cryoneurolyse van perifere zenuwen. <b>Inhoud:</b> de aanpak bij tumorpijn hangt af van de vraag of de laesie zelf te ableren is; het bewijs, vooral voor cryoneurolyse, berust grotendeels op series uit één centrum en retrospectieve studies, en gestandaardiseerde ablatieprotocollen ontbreken. <b>Betekenis:</b> recent overzicht voor wie cryoablatie of cryoneurolyse in een pijnzorgpad wil inbedden; geen eigen data.",
         202611, "Düx et al.", {"d": "review", "t": "B"}],
        ["Evolving role of cryoablation and cryoneurolysis for interventional pain management",
         "European Radiology · Nov 2026", DUX,
         "<b>Design:</b> narrative review of cryotherapy in pain management: cryoablation of benign and malignant bone tumours (including metastases) and soft tissue tumours, with curative or palliative intent, and cryoneurolysis of peripheral nerves. <b>Content:</b> the approach to tumour-related pain depends on whether the lesion itself can be ablated; the evidence, especially for cryoneurolysis, rests mostly on single-centre case series and retrospective studies, and standardised ablation protocols are lacking. <b>Meaning:</b> a recent overview for those embedding cryoablation or cryoneurolysis in a pain care pathway; no original data.",
         202611, "Düx et al.", {"d": "review", "t": "B"}],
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
        if s == nieuw_:
            return True
        if s == oud:
            lst[i] = nieuw_
            return True
    print('NIET GEVONDEN:', oud[:90])
    return False


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    raise KeyError(gid)


# (1) vgl_sam ablatie|radiotherapie: belasting (b) en bewijsnoot (n) aangevuld met de gecorrigeerde claimsanalyse
B_NL_OUD = "Cryoablatie onder sedatie met minimaal 24 uur opname; 80% van de 50 cryoablatiepatiënten had geen complicatie, onder de rest letsel van de sacrale plexus na ablatie in het sacrum."
B_NL_TOE = " In een Amerikaanse claimsdatabase van opnames wegens acute kankerpijn (185 opnames met ablatie tegen 19.608 met radiotherapie, gecorrigeerd) ging ablatie samen met een 2,0 dagen kortere opnameduur, 7,4 procentpunt minder heropnames binnen 30 dagen en 3,4 procentpunt lagere ziekenhuissterfte, zonder significant verschil in kosten (Lindquester et al., J Vasc Interv Radiol 2025)."
B_EN_OUD = "Cryoablation under sedation with at least 24 hours in hospital; 80% of the 50 cryoablation patients had no complication, the others including sacral plexus injury after ablation in the sacrum."
B_EN_TOE = " In a US claims database of admissions for acute cancer pain (185 admissions with ablation against 19,608 with radiotherapy, adjusted), ablation was associated with a 2.0-day shorter length of stay, 7.4 percentage points fewer 30-day readmissions and 3.4 percentage points lower in-hospital mortality, with no significant difference in cost (Lindquester et al., J Vasc Interv Radiol 2025)."
N_NL_OUD = "Dit berust op twee niet-gerandomiseerde studies met dezelfde eerste auteur en hetzelfde radiotherapieschema (20 Gy in 5 fracties): 25 patiënten per ablatiearm tegen 125 met radiotherapie, en 15 met RFA plus radiotherapie tegen 30 met radiotherapie alleen."
N_NL_TOE = " Een gecorrigeerde Amerikaanse claimsanalyse (bot en weke delen samen) mat alleen ziekenhuisuitkomsten, geen pijn; slechts 0,9% van de opnames kreeg ablatie."
N_EN_OUD = "This rests on two non-randomised studies with the same first author and the same radiotherapy schedule (20 Gy in 5 fractions): 25 patients per ablation arm against 125 with radiotherapy, and 15 with RFA plus radiotherapy against 30 with radiotherapy alone."
N_EN_TOE = " An adjusted US claims analysis (bone and soft tissue combined) measured hospital outcomes only, not pain; only 0.9% of admissions received ablation."
for taal, bo, bt, no, nt in ((nl, B_NL_OUD, B_NL_TOE, N_NL_OUD, N_NL_TOE), (en, B_EN_OUD, B_EN_TOE, N_EN_OUD, N_EN_TOE)):
    vs = groep(taal, 'pijn')['vgl_sam']['ablatie|radiotherapie']
    if vs.get('b') == bo:
        vs['b'] = bo + bt
    elif vs.get('b') != bo + bt:
        print('NIET GEVONDEN: vgl_sam b', taal['naam_kort'])
    if vs.get('n') == no:
        vs['n'] = no + nt
    elif vs.get('n') != no + nt:
        print('NIET GEVONDEN: vgl_sam n', taal['naam_kort'])

# (2) vgl_res en vgl_pop voor Lindquester et al.
SL = norm(LIN)
nl['vgl_res'].setdefault(SL, "Bij opname wegens acute kankerpijn <span class=\"irplus\">opnameduur 2,0 dagen korter</span> na ablatie dan na radiotherapie (p=0,046), heropname binnen 30 dagen 7,4 en ziekenhuissterfte 3,4 procentpunt lager; kosten niet significant verschillend (p=0,11).")
en['vgl_res'].setdefault(SL, "In admissions for acute cancer pain <span class=\"irplus\">length of stay 2.0 days shorter</span> after ablation than after radiotherapy (p=0.046), 30-day readmission 7.4 and in-hospital mortality 3.4 percentage points lower; costs not significantly different (p=0.11).")
for taal in (nl, en):
    taal.setdefault('vgl_pop', {}).setdefault(SL, 'pijn')

# (3) res_groepen alg: regel bijwerkingen per techniek vervangen door majeure complicaties uit de twee grote series, Yao blijft in de regel
YAO_NL = {"m": "Bijwerkingen na RFA, cryoablatie en microwave", "g": "4,9%, 9,6% en 48,9%", "b": "Beschrijvend, niet gepoold (Yao et al., J Vasc Interv Radiol 2024)"}
YAO_EN = {"m": "Adverse events after RFA, cryoablation and microwave", "g": "4.9%, 9.6% and 48.9%", "b": "Descriptive, not pooled (Yao et al., J Vasc Interv Radiol 2024)"}
MAJ_NL = {"m": "Majeure complicaties na RFA en cryoablatie", "g": "2,3% en 2,5%", "b": "217 en 320 bottumoren in expertcentra, vooral secundaire fractuur (Cazzato et al., Radiology 2020; Auloge et al., Radiology 2019); in een niet-gepoolde review bijwerkingen 4,9% na RFA, 9,6% na cryoablatie en 48,9% na microwave (Yao et al., J Vasc Interv Radiol 2024)"}
MAJ_EN = {"m": "Major complications after RFA and cryoablation", "g": "2.3% and 2.5%", "b": "217 and 320 bone tumours at expert centres, mostly secondary fracture (Cazzato et al., Radiology 2020; Auloge et al., Radiology 2019); in a non-pooled review adverse events 4.9% after RFA, 9.6% after cryoablation and 48.9% after microwave (Yao et al., J Vasc Interv Radiol 2024)"}
for taal, oud, nw in ((nl, YAO_NL, MAJ_NL), (en, YAO_EN, MAJ_EN)):
    regels = groep(taal, 'alg')['regels']
    if nw not in regels:
        if oud in regels:
            regels[regels.index(oud)] = nw
        else:
            print('NIET GEVONDEN: alg-regel Yao')

# (4) results[5] veiligheid aangevuld
vervang_lijst(nl['results'],
    "<b>Veiligheid</b>: ernstige bijwerkingen bij <b>4,6%</b> (3 van 65) in MOTION, waaronder één vrieswond die tot amputatie leidde; met thermoprotectie complicaties bij 4% na cryoablatie en 3,4% na RFA (364 ablaties; Stokes et al., CVIR Oncology 2025).",
    "<b>Veiligheid</b>: ernstige bijwerkingen bij <b>4,6%</b> (3 van 65) in MOTION, waaronder één vrieswond die tot amputatie leidde; met thermoprotectie complicaties bij 4% na cryoablatie en 3,4% na RFA (364 ablaties; Stokes et al., CVIR Oncology 2025); majeure complicaties 2,3% na RFA (217 tumoren) en 2,5% na cryoablatie (320 tumoren), vooral secundaire fractuur (Cazzato et al., Radiology 2020; Auloge et al., Radiology 2019).")
vervang_lijst(en['results'],
    "<b>Safety</b>: serious adverse events in <b>4.6%</b> (3 of 65) in MOTION, including one frostbite injury that led to amputation; with thermoprotection complications in 4% after cryoablation and 3.4% after RFA (364 ablations; Stokes et al., CVIR Oncology 2025).",
    "<b>Safety</b>: serious adverse events in <b>4.6%</b> (3 of 65) in MOTION, including one frostbite injury that led to amputation; with thermoprotection complications in 4% after cryoablation and 3.4% after RFA (364 ablations; Stokes et al., CVIR Oncology 2025); major complications 2.3% after RFA (217 tumours) and 2.5% after cryoablation (320 tumours), mostly secondary fracture (Cazzato et al., Radiology 2020; Auloge et al., Radiology 2019).")

# (5) res_groepen oligo: regel lokale controle bij oligometastasen van niercelcarcinoom
GAR_NL = {"m": "Lokale controle na cryoablatie, oligometastasen van niercelcarcinoom", "g": "96%", "b": "24 van 25 patiënten met hooguit 5 metastasen, tegen 53,3% bij meer dan 5; retrospectief, één centrum (Gardner et al., J Bone Joint Surg Am 2017)"}
GAR_EN = {"m": "Local control after cryoablation, oligometastatic renal cell carcinoma", "g": "96%", "b": "24 of 25 patients with at most 5 metastases, against 53.3% with more than 5; retrospective, single centre (Gardner et al., J Bone Joint Surg Am 2017)"}
for taal, r in ((nl, GAR_NL), (en, GAR_EN)):
    regels = groep(taal, 'oligo')['regels']
    if r not in regels:
        regels.insert(1, r)

# (6) results[4] lokale controle aangevuld
vervang_lijst(nl['results'],
    "<b>Lokale controle bij oligometastasen</b>: gepoold <b>65%</b> per laesie (95% BI 51 tot 78%; 17 eenarmige studies, I² 89,3%) na curatief bedoelde ablatie (Leporace et al., Radiol Med 2024).",
    "<b>Lokale controle bij oligometastasen</b>: gepoold <b>65%</b> per laesie (95% BI 51 tot 78%; 17 eenarmige studies, I² 89,3%) na curatief bedoelde ablatie (Leporace et al., Radiol Med 2024); na cryoablatie van botmetastasen van niercelcarcinoom 82% per laesie en 96% (24 van 25) bij hooguit 5 metastasen (40 patiënten, retrospectief; Gardner et al., J Bone Joint Surg Am 2017).")
vervang_lijst(en['results'],
    "<b>Local control in oligometastases</b>: pooled <b>65%</b> per lesion (95% CI 51 to 78%; 17 single-arm studies, I² 89.3%) after curative-intent ablation (Leporace et al., Radiol Med 2024).",
    "<b>Local control in oligometastases</b>: pooled <b>65%</b> per lesion (95% CI 51 to 78%; 17 single-arm studies, I² 89.3%) after curative-intent ablation (Leporace et al., Radiol Med 2024); after cryoablation of bone metastases from renal cell carcinoma 82% per lesion and 96% (24 of 25) with at most 5 metastases (40 patients, retrospective; Gardner et al., J Bone Joint Surg Am 2017).")

assert len(nl['latest']) == len(en['latest']) and len(nl['core']) == len(en['core'])
d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}


def gz(doi, titel, besluit, reden, bron='archief', kaart=K, pmid=None):
    if (doi and doi.lower() in al) or (not doi and pmid and str(pmid) in alp):
        return
    e = {"doi": doi, "titel": titel, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron}
    if pmid:
        e["pmid"] = str(pmid)
    G.append(e)
    if doi:
        al.add(doi.lower())
    if pmid:
        alp.add(str(pmid))

OFF = [
    ('10.1097/corr.0000000000003846', '41677220', 'Can We Develop a Web-based Nomogram That Could Predict the Risk of Local Recurrence After Treatment for Giant Cell Tumor of Bone of the Extremities by Curettage?', 'geen oncologie: benigne bottumor, chirurgische behandeling (curettage)'),
    ('10.62347/ysxp9139', '42491099', 'Efficacy of microwave in situ ablation combined with intralesional curettage for locally aggressive benign bone tumors based on MSTS scores, bone healing time, and recurrence rate', 'geen oncologie: benigne bottumor, chirurgische behandeling (curettage)'),
    ('10.1002/lio2.70516', '42559067', 'Comparing Fibula and Osteocutaneous Radial Forearm Free Flaps: A 20-Year Retrospective Review', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.3389/fonc.2026.1786525', '42094193', 'Robot-assisted radiofrequency ablation versus open resection for osteoid osteoma: an analysis of perioperative outcomes and a rare case of malignant transformation', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1007/s12029-026-01458-2', '42018054', 'Radiofrequency Ablation in the Treatment of Chronic Radiation Enteritis', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1177/20552076261501307', '43048364', 'MelaResNet-34: An enhanced transfer learning model for automated and accurate melanoma diagnosis', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.3390/jimaging12010041', '41590926', 'Calibrated Transformer Fusion for Dual-View Low-Energy CESM Classification', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.1088/1361-6560/aea5d1', '42722028', 'Cross-modal interactive fusion framework for preoperative histological grading of hepatocellular carcinoma', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.3389/fonc.2026.1888077', '42755730', 'Malignancy-Aware Dual-Task Heatmap Decoupling for thyroid ultrasound nodule detection and classification', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.3390/diagnostics16183020', '42793805', 'Decoupling Structural and Vascular Biomarkers in Contrast-Enhanced Mammography: A Methodological Synthesis and Perspective', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.3390/ijms272311047', '43176483', 'The Double-Edged Sword of FOXO1 in Skeletal Muscle: From Molecular Rheostat to Precision Therapeutics', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.3390/cancers18193136', '42882831', 'Multimodal Large Language Models for Prognostic Prediction in Cervical Cancer Treated with Definitive Chemoradiotherapy: An Exploratory Study of Systematic Multimodal Data Integration', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.1007/s00345-025-05997-4', '41099868', 'Systematic biopsies of the upper urinary tract: a tool to improve the diagnostic accuracy of ureteroscopy and characterization of upper tract urothelial cancer', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1039/d5bm00895f', '40977383', 'Microwave-triggered organic sensitizer for synergistic dynamic/thermal therapy of osteosarcoma', 'diermodel of preklinisch'),
    ('10.1016/j.jcot.2025.103185', '41089297', 'Cone beam computed tomography navigation reduces impact of poor prognostic factors in osteoid osteoma radiofrequency ablation', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1016/j.amjsurg.2025.116700', '41197203', 'Primary tumor surgery in patients with de novo stage IV breast cancer: Is there an optimal subgroup for locoregional therapy?', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1002/hed.28005', '39584376', 'The Impact of Preoperative Facial Nerve Weakness and Facial Nerve Outcomes in the Management of Patients With Parotid Metastases of Cutaneous Squamous Cell Carcinoma', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.3390/cancers16081460', '38672540', 'The Real-Life Impact of Primary Tumor Resection of Synchronous Metastatic Colorectal Cancer-From a Clinical Oncologic Point of View', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/j.jacr.2024.11.031', '39662714', 'National Utilization Trends of Inpatient Procedures for Symptomatic Uterine Fibroids and Adenomyosis: A 10-Year Analysis', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1002/ohn.928', '39101319', 'Risk Factors for Plate Infection, Exposure, and Removal in Mandibular Reconstruction', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1016/j.euros.2024.09.004', '39483519', 'Clinical Responses to Prostate-specific Membrane Antigen Radioguided Salvage Lymphadenectomy for Prostate Cancer Recurrence: Results from a Prospective Exploratory Trial', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.1002/jor.25775', '38146068', 'Does cryotherapy decrease the local recurrence rate in the treatment of an aneurysmal bone cyst? A comparative assessment', 'geen oncologie: benigne bottumor, chirurgische behandeling (curettage)'),
    ('10.3389/fonc.2024.1383247', '38764573', 'Microwave-assisted intralesional curettage combined with other adjuvant methods for treatment of Campanacci III giant cell tumor of bone in distal radius: a multicenter clinical study', 'geen oncologie: benigne bottumor, chirurgische behandeling (curettage)'),
    ('10.21037/apm-23-470', '38859594', 'Radiofrequency ablation of the hip: review', 'geen oncologie: RFA van gewrichtszenuwen bij chronische heuppijn'),
    ('10.1007/s12663-023-01880-0', '37041945', 'Bite Force Evaluation in Implant-Assisted Prosthetic Rehabilitation of Reconstructed Jaws Utilizing Vascularized Free Fibula Flap: A Retro-Prospective Cohort Study', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1001/jamaoto.2022.0684', '35476816', 'Perioperative Topical Antisepsis and Surgical Site Infection in Patients Undergoing Upper Aerodigestive Tract Reconstruction', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1002/micr.30893', '35553089', 'Plate-related complication and health-related quality of life after mandibular reconstruction by fibula flap with reconstruction plate or miniplate versus anterolateral thigh flap with reconstruction plate', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.3389/fsurg.2022.881852', '35586510', 'O-Arm-Navigated, Robot-Assisted Versus Conventional CT Guided Radiofrequency Ablation in Treatment of Osteoid Osteoma: A Retrospective Cohort Study', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1016/j.radonc.2022.01.038', '35121031', 'SMART ablation of lymphatic oligometastases in the pelvis and abdomen: Clinical and dosimetry outcomes', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.1016/j.joms.2022.07.140', '36007546', 'Mandibular Reconstruction Using Iliac Flap Based on Occlusion-Driven Workflow Transferred by Digital Surgical Guides', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1186/s12891-022-05244-6', '35337326', 'Comparison of arthroscopy versus percutaneous radiofrequency thermal ablation for the management of intra- and juxta-articular elbow osteoid osteoma: case series and a literature review', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.3389/fonc.2022.986123', '36249019', 'Radiation-induced sarcomas: A single referral cancer center experience and literature review', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1007/s00259-021-05229-y', '33619600', 'RADTHYR: an open-label, single-arm, prospective multicenter phase II trial of Radium-223 for the treatment of bone metastases from radioactive iodine refractory differentiated thyroid cancer', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.1016/j.ijrobp.2021.08.033', '34474109', 'Phase I Trial of Stereotactic MRI-Guided Online Adaptive Radiation Therapy (SMART) for the Treatment of Oligometastatic Ovarian Cancer', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.3390/jcm10174014', '34501462', 'Adverse Features of Rectourethral Fistula Requiring Extirpative Surgery and Permanent Dual Diversion: Our Experience and Recommendations', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.3390/curroncol28050282', '34449586', '18F-DCFPyL (PSMA) PET in the Management of Men with Biochemical Failure after Primary Therapy: Initial Clinical Experience of an Academic Cancer Center', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.3389/fonc.2021.718146', '34540688', 'Virtual Surgical Planning of Deep Circumflex Iliac Artery Flap for Midface Reconstruction', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1371/journal.pone.0248589', '33735214', 'Imaging-guided radiofrequency ablation of osteoid osteoma in typical and atypical sites: Long term follow up', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1148/radiol.2021211100', None, 'Osteoid Osteoma: Percutaneous CT-guided Cryoablation Is a Safe, Effective, and Durable Treatment Option in Adults', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1136/ijgc-2020-001466', '32487686', 'Use of ablation and ultrasonic aspiration at primary debulking surgery in advanced stage ovarian, fallopian tube, and primary peritoneal cancer', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.25259/ajir_10_2020', None, 'A retrospective comparison of percutaneous radiofrequency ablation of osteoid osteoma using three anesthesia modalities', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1016/j.bjoms.2020.08.118', '33143945', 'Operative tactics in floor of mouth and tongue cancer resection - the importance of imaging and planning', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1556/650.2020.31645', '32037868', '[Osteoid osteoma of the hand - Diagnostics and operative treatment]', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1186/s40902-020-00273-4', '32884927', 'Microvascular reconstruction for maxillofacial defects: a retrospective analysis of outcomes and complications in 121 consecutive cases', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1039/c9tb02383f', '31782474', 'A novel multifunctional carbon aerogel-coated platform for osteosarcoma therapy and enhanced bone regeneration', 'diermodel of preklinisch'),
    ('10.1055/s-0038-1677524', '30658351', 'Comparison of Outcomes in Oncoplastic Pelvic Reconstruction with VRAM versus Omental Flaps: A Large Cohort Analysis', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1177/1753193419885039', '31711343', 'Extended ray resection for sarcoma of the hand: long-term survival and functional results', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1089/thy.2018.0582', '31017051', 'Improved Survival After Multimodal Approach with 131I Treatment in Patients with Bone Metastases Secondary to Differentiated Thyroid Cancer', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.1155/2019/4376851', '31223617', 'Complications of Computer Tomography Assisted Radiofrequency Ablation in the Treatment of Osteoid Osteoma', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1186/s12891-019-2963-8', '31787079', '3D imaging and stealth navigation instead of CT guidance for radiofrequency ablation of osteoid osteomas: a series of 52 patients', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1016/j.clbc.2018.04.005', '29747931', 'Efficacy of Different Leuprolide Administration Schedules in Premenopausal Breast Cancer: A Retrospective Review', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.1097/dcr.0000000000000996', '29337773', 'Prognostic Factors for Locoregional Recurrence in Neuroendocrine Tumors of the Rectum', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/j.urolonc.2017.09.028', '29097087', 'Laser ablation as monotherapy for penile squamous cell carcinoma: A multi-center cohort analysis', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/j.bjoms.2016.11.324', '28216308', 'Craniofacial implants at a single centre 2005-2015: retrospective review of 451 implants', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.18553/jmcp.2016.22.5.573', '27123918', 'Analysis of Adherence, Persistence, and Surgery Among Endometriosis Patients Treated with Leuprolide Acetate Plus Norethindrone Acetate Add-Back Therapy', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1016/j.joms.2016.03.036', '27131029', 'Mandibular Access Osteotomy for Tumor Ablation: Could a More Tissue-Preserving Technique Affect Healing Outcome?', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1016/j.joms.2016.01.010', '26851316', 'Virtual Surgical Planning in Precise Maxillary Reconstruction With Vascularized Fibular Graft After Tumor Ablation', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1007/s00256-016-2389-4', '27105618', 'Acute myonecrosis on MRI: etiologies in an oncological cohort and assessment of interobserver variability', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/j.jcms.2015.01.006', '25701393', 'Is immediate bony microsurgical reconstruction after head and neck tumor ablation associated with a higher rate of local recurrence?', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1148/radiol.14131629', '24495266', 'Is pain duration associated with morphologic changes of osteoid osteomas at CT?', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1016/j.otsr.2014.02.001', '24679368', 'Percutaneous CT-guided radiofrequency thermocoagulation in the treatment of osteoid osteoma: a 87 patient series', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1002/micr.22212', '24318866', 'Free tissue transfers in head and neck reconstruction: complications, outcomes and strategies for management of flap failure: analysis of 2019 flaps in single institute', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.3928/01477447-20130426-19', '23672909', 'Treatment of osteoid osteoma with CT-guided percutaneous radiofrequency thermoablation', 'geen oncologie: osteoid osteoom of andere benigne bottumor'),
    ('10.1002/micr.22159', '23946213', 'Free fibular flap with periosteal excess for mandibular reconstruction', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1016/j.ejso.2012.08.024', '22985713', 'Amputation for extremity soft tissue sarcoma does not increase overall survival: a retrospective cohort study', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1002/hed.23060', '22791312', 'Intraoperative cone-beam CT for head and neck surgery: feasibility of clinical implementation using a prototype mobile C-arm', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1111/j.1471-0528.2011.03011.x', '21624035', 'Outcomes following hysterectomy or endometrial ablation for heavy menstrual bleeding: retrospective analysis of hospital episode statistics in Scotland', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1182/blood-2010-04-279349', '21030557', 'Ewing sarcoma gene Ews regulates hematopoietic stem cell senescence', 'diermodel of preklinisch'),
    ('10.1002/jso.21540', '20461769', 'Pelvis and extremity osteosarcoma with similar tumor volume have an equivalent survival', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1001/archoto.2010.166', '20956740', 'Thoracodorsal artery scapular tip autogenous transplant: vascularized bone with a long pedicle and flexible soft tissue', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.3928/01477447-20100924-29', '21053874', 'Treatment of metastatic bone lesions in the upper extremity: indications for surgery', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1097/aog.0b013e31818f5a8d', '19104365', 'Prediction of treatment outcomes after global endometrial ablation', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1002/lsm.20730', '19143020', 'A preliminary report about treatment of bisphosphonate related osteonecrosis of the jaw with Er:YAG laser ablation', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/j.tripleo.2008.12.018', '19201629', 'Evaluation of 15 mandibular reconstructions with Dumbach Titan Mesh-System and particulate cancellous bone and marrow harvested from bilateral posterior ilia', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.4314/nqjhm.v19i4.54528', '20836332', 'Indications for ablative surgery in extremity musculoskeletal tumours', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/j.gyobfe.2007.11.013', '18191601', '[Endometrial ablation using hydrothermablator: results of a French multicenter study]', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1002/hed.20744', '18213723', 'Evolution of a paradigm for free tissue transfer reconstruction of lateral temporal bone defects', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1677/erc-07-0120', '17914109', 'Bone metastases of differentiated thyroid cancer: impact of early 131I-based detection on outcome', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.2174/138161207780162962', '17311556', 'Emerging roles of cysteine cathepsins in disease and their potential as drug targets', 'diermodel of preklinisch'),
    ('10.1055/s-2007-965467', '18058668', '[Outcome assessment after reconstruction of complex defects of the forearm and hand with osteocutaneous free flaps]', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1088/0031-9155/51/4/004', '16467580', 'Towards patient specific thermal modelling of the prostate', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.1111/j.1600-0501.2004.01073.x', '15642035', 'Reconstruction of mandibular defects following tumor ablation by vertical distraction osteogenesis using intraosseous distraction devices', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1002/hed.20176', '15880417', 'Oral rehabilitation after treatment for head and neck malignancy', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1002/j.1939-4640.2004.tb02829.x', '15223847', 'Cryopreservation of sperm from adolescents and adults with malignancies', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1055/s-2004-828620', '15164309', 'Myomectomy and MRI-directed cryotherapy', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1109/tmi.2003.809078', '12774897', 'Slice-to-volume registration and its potential application to interventional MRI-guided radio-frequency thermal ablation of prostate cancer', 'buiten IR: beeldanalyse of model zonder klinische uitkomst van een ingreep'),
    ('10.1097/00006534-200204150-00012', '11932598', 'Soft-tissue flap coverage maximizes limb salvage after allograft bone extremity reconstruction', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.3171/jns.2002.97.supplement', '12507070', 'Gamma knife surgery for cancer pain-pituitary gland-stalk ablation: a multicenter prospective protocol since 2002', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1067/mob.2002.123826', '12066095', 'Interventional magnetic resonance imaging cryotherapy of uterine fibroid tumors: preliminary observation', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1006/gyno.2001.6313', '11520137', 'Procedures required to accomplish complete cytoreduction of ovarian cancer: is there a correlation with "biological aggressiveness" and survival?', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/s0090-4295(01)01168-2', '11489709', 'Addition of radiation therapy to androgen ablation improves outcome for subclinically node-positive prostate cancer', 'buiten IR: nucleaire geneeskunde, radiotherapie of systemische therapie'),
    ('10.1111/j.1346-8138.1998.tb02337.x', '9519602', 'Microscopically controlled surgical excision combined with ultrapulse CO2 vaporization in the management of a patient with the nevoid basal cell carcinoma syndrome', 'buiten kaart: geen oncologische interventieradiologie (titel en abstract)'),
    ('10.1016/s1068-607x(98)00143-7', '10838388', 'Prediction of endometrial ablation success by preoperative findings', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1016/s1074-3804(05)80089-1', '9348362', 'Clinical trial of the uterine thermal balloon for treatment of menorrhagia', 'geen oncologie: gynaecologische ablatie of benigne aandoening'),
    ('10.1016/s0002-9610(97)00152-9', '9374225', 'Long-term evaluation of bone mass in free fibula flap mandible reconstruction', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
    ('10.1055/s-2007-997618', '8962610', '[Reconstructive surgery in the head-neck area with regional and free tissue transfer]', 'buiten IR: chirurgische reconstructie of hoofd-halschirurgie'),
]

# opgenomen
gz('10.1016/j.jvir.2025.01.045', 'Percutaneous Ablation versus Radiotherapy for Pain Related to Bone and Soft Tissue Malignancies: A Multipayor Database Analysis of Outcomes', 'opgenomen', 'gecorrigeerde claimsanalyse ablatie tegen radiotherapie (185 tegen 19.608 opnames): opnameduur, heropname en ziekenhuissterfte lager na ablatie, kosten gelijk; geverifieerd in abstract; latest, vgl_sam en vgl_res', pmid='39892719')
gz('10.1148/radiol.2020191905', 'Complications Following Percutaneous Image-guided Radiofrequency Ablation of Bone Tumors: A 10-year Dual-Center Experience', 'opgenomen', 'grootste RFA-complicatieserie bij bottumoren (217 tumoren): majeure complicaties 2,3%, risicofactoren >3 cm en eerdere radiotherapie; overlap met De Marini (op de pagina) vermeld; latest', pmid='32343213')
gz('10.1148/radiol.2019181262', 'Complications of Percutaneous Bone Tumor Cryoablation: A 10-year Experience', 'opgenomen', 'grootste cryoablatie-complicatieserie bij bottumoren (320 tumoren): majeure complicaties 2,5%, risicofactoren leeftijd >70 en >3 cryonaalden; latest', bron='kandidaten', pmid='30806603')
gz('10.2106/jbjs.16.01182', 'Cryoablation of Bone Metastases from Renal Cell Carcinoma for Local Tumor Control', 'opgenomen', 'curatief bedoelde cryoablatie van botmetastasen niercelcarcinoom (40 patienten): lokale controle 82% per laesie, 96% bij oligometastasen; vult de dunne groep oligometastasen aan; latest', pmid='29135665')
gz('10.1007/s00330-026-13035-z', 'Evolving role of cryoablation and cryoneurolysis for interventional pain management', 'opgenomen', 'recent narratief overzicht (eerste overzicht op de pagina), benoemt de beperkingen van het bewijs; referenties niet nagelopen (OpenAlex niet geprobeerd na eerdere 403)', bron='nieuw', pmid='42995280')

# gezien_archief: relevant maar niet opgenomen
for x in [
    ('10.2214/ajr.10.6029', '21785102', "Palliation of painful metastatic disease involving bone with imaging-guided treatment: comparison of patients' immediate response to radiofrequency ablation and cryoablation", 'ongecorrigeerde retrospectieve vergelijking cryoablatie (36) tegen RFA (22): minder morfine en 2,5 dagen kortere opname na cryoablatie; sluit aan bij De Marini (gematcht, op de pagina); historisch (2011)'),
    ('10.1007/s00270-018-1944-x', '29675772', 'Phase I/II Study of Radiofrequency Ablation for Painful Bone Metastases: Japan Interventional Radiology in Oncology Study Group 0208', 'prospectief multicentrisch fase I/II, 33 patienten, respons 69,7% na 1 week; kleiner dan de prospectieve RFA-studies op de pagina (Goetz, Dupuy, OPuS One)'),
    ('10.1016/j.jvir.2016.07.026', '27745968', 'Percutaneous Image-Guided Cryoablation of Musculoskeletal Metastases: Pain Palliation and Local Tumor Control', 'retrospectief eencentrum (56 patienten, 92 metastasen): lokale controle 79% op 12 maanden, pijnwinst na 6 maanden niet meer significant; MOTION uit hetzelfde centrum dekt pijn prospectief'),
    ('10.1016/j.jvir.2012.10.019', '23265724', 'Percutaneous cryoablation of musculoskeletal oligometastatic disease for complete remission', 'retrospectief eencentrum (40 patienten): lokale controle in bot 68% tegen 97% in weke delen; klein, historisch; Leporace (meta-analyse) en Gardner gekozen'),
    ('10.1007/s00256-014-1939-x', '24972918', 'Image-guided cryoablation for the treatment of painful musculoskeletal metastatic disease: a single-center experience', 'retrospectief eencentrum (50 patienten), alleen p-waarden in het abstract; prospectieve data (MOTION, Callstrom) op de pagina'),
    ('10.1016/j.ejso.2015.06.005', '26136221', 'Over ten years of single-institution experience in percutaneous image-guided treatment of bone metastases from differentiated thyroid cancer', 'retrospectief, 25 patienten, overwegend cementoplastiek (77,5%); ablatie niet apart te beoordelen'),
    ('10.1016/j.acra.2020.09.026', '33158706', 'Simultaneous C-arm Computed Tomography-Guided Microwave Ablation and Cementoplasty in Patients with Painful Osteolytic Bone Metastases: A Single-center Experience', 'prospectief eencentrum, 30 patienten, microwave met cement; meta-analyse van Matsumoto (21 studies) dekt dit'),
    ('10.1016/j.tvir.2022.100804', '35248322', 'Bone ablations in peripheral skeleton: Rationale, techniques and evidence', 'narratief overzicht zonder getallen in het abstract; recenter overzicht (Dux et al., Eur Radiol 2026) gekozen'),
    ('10.1055/a-2744-8457', '41720112', 'Percutaneous Cryoablation for the Management of Bone and Soft Tissue Tumors', 'narratief overzicht zonder eigen data', 'kandidaten'),
    ('10.1016/j.canrad.2012.05.016', '22921977', '[Oligometastatic bone disease. Can limited metastatic bone disease be cured? Is there room for local ablative treatments?]', 'Franstalig narratief overzicht uit 2012'),
    ('10.1007/s00256-026-05127-0', '41545718', 'Image-guided percutaneous interventions for bone tumors around the knee', 'narratief overzicht, benigne en maligne rond de knie; geen eigen data', 'nieuw'),
    ('10.3390/curroncol33080488', '42645393', 'Interventional Radiology in the Treatment of Musculoskeletal Tumours', 'narratief overzicht, primair en metastatisch; geen eigen data', 'nieuw'),
    ('10.1016/j.rcl.2026.05.005', '42547154', 'Minimally Invasive Percutaneous Interventions in Management of Bone Tumors', 'narratief overzicht zonder eigen data', 'nieuw'),
    ('10.1186/s13244-026-02268-7', '41945277', 'Chinese expert consensus on magnetic resonance-guided focused ultrasound surgery for painful bone metastases', 'Chinese expertconsensus over MRgFUS (niet-invasief, geen percutane ablatie); geen richtlijn voor deze pagina', 'nieuw'),
]:
    doi, pmid, t, r = x[:4]
    gz(doi, t, 'gezien_archief', r, bron=(x[4] if len(x) > 4 else 'archief'), pmid=pmid)
for doi, pmid, t, r in [
    ('10.3322/caac.70051', '41368901', 'Interventional oncology: A primer for clinicians on the role of ablation and embolization for solid tumors', 'algemeen narratief overzicht interventieoncologie, niet specifiek voor bot'),
    ('10.1148/radiol.2353042205', '15845798', 'Image-guided tumor ablation: standardization of terminology and reporting criteria', 'terminologiestandaard voor ablatie, geen klinische studie; referentie voor alle ablatiepagina\'s'),
]:
    gz(doi, t, 'gezien_archief', r, bron='kandidaten', kaart=None, pmid=pmid)

# afgewezen: bot-ablatie, inhoudelijk
for doi, pmid, t, r, bron in [
    ('10.18632/oncotarget.11983', '27636995', 'Radiofrequency ablation versus 125I-seed brachytherapy for painful metastases involving the bone', 'zwak bewijs: ongecorrigeerde retrospectieve vergelijking met brachytherapie; het abstract noemt p=0,32 significant, dus de statistiek is niet te verifieren', 'archief'),
    ('10.1016/j.diii.2020.12.008', '33487588', 'Percutaneous thermal ablation of sacral metastases: Assessment of pain relief and local tumor control', 'zwak bewijs: 23 patienten, eencentrum, curatieve groep 7 patienten', 'archief'),
    ('10.21037/apm-21-2164', '34628898', 'Effect of palliative microwave ablation on metastatic osseous pain: a single-center retrospective study', 'zwak bewijs: 18 patienten, follow-up 14 dagen', 'archief'),
    ('10.3389/fsurg.2022.929044', '36171820', 'O-arm-guided percutaneous microwave ablation and cementoplasty for the treatment of pelvic acetabulum bone metastasis', 'zwak bewijs: 25 patienten, eencentrum; bekkenreeksen van Pellerin en Wang op de pagina', 'archief'),
    ('10.1016/j.cryobiol.2020.01.012', '31958427', 'Retrospective analysis of CT-guided percutaneous cryoablation for treatment of painful osteolytic bone metastasis', 'zwak bewijs: 26 patienten, eencentrum', 'archief'),
    ('10.1007/s00330-016-4528-7', '27553929', 'Prospective 1-year follow-up pilot study of CT-guided microwave ablation in the treatment of bone and soft-tissue malignant tumours', 'zwak bewijs: pilot met 16 tumoren', 'archief'),
    ('10.1016/j.jvir.2015.10.025', '26723527', 'Safety and Clinical Outcomes of Percutaneous Radiofrequency Ablation for Intermediate and Large Bone Tumors Using a Multiple-Electrode Switching System: A Phase II Clinical Study', 'zwak bewijs: 20 patienten, eencentrum', 'archief'),
    ('10.2214/ajr.06.0588', '17579176', 'MRI-guided percutaneous cryotherapy for soft-tissue and bone metastases: initial experience', 'zwak bewijs: 22 patienten, historisch (2007), open 0,5 T MRI', 'archief'),
    ('10.1148/radiol.2412051247', '17057075', 'Painful metastases involving bone: percutaneous image-guided cryoablation--prospective trial interim analysis', 'dubbel: tussenanalyse (14 patienten) van de multicentrische trial van Callstrom et al. (Cancer 2013) op de pagina', 'kandidaten'),
    ('10.1148/radiol.2241011613', '12091666', 'Painful metastases involving bone: feasibility of percutaneous CT- and US-guided radio-frequency ablation', 'zwak bewijs: haalbaarheidsstudie met 12 patienten (2002), opgevolgd door de multicentrische studie van Goetz et al. (J Clin Oncol 2004) op de pagina', 'kandidaten'),
    ('10.1007/s00270-004-0208-0', '16059766', 'Radiofrequency ablation therapy combined with cementoplasty for painful bone metastases: initial experience', 'zwak bewijs: 17 patienten, historisch (2005); meta-analyse Matsumoto op de pagina', 'kandidaten'),
    ('10.2196/86301', '41711392', 'Co-Ablation System for Pain Management in Bone Metastases: Retrospective Exploratory Study', 'zwak bewijs: 9 patienten', 'nieuw'),
    ('10.2214/ajr.16.17222', '28333548', 'Utility of PET/CT After Cryoablation for Early Identification of Local Tumor Progression in Osseous Metastatic Disease', 'geen klinische uitkomst: beeldvorming na cryoablatie', 'archief'),
    ('10.21037/qims-21-744', '35284251', 'A national dose analysis of guided tumor destruction: influence of sex, age, localization and destruction technique used', 'geen klinische uitkomst: stralingsdosis tijdens CT-geleide ablatie', 'archief'),
    ('10.1002/jso.27402', '37458332', 'Complications of cryoprobe cryoablation as a surgical adjuvant for the treatment of metastatic carcinoma to bone, benign bone tumors, and soft tissue tumors: A series of 148 patients', 'buiten IR: cryoablatie als adjuvans tijdens open chirurgie', 'archief'),
    ('10.1016/j.crad.2020.07.008', '32732094', 'Standard operating procedure of image-guided intervention during the COVID-19 pandemic: a combined tertiary musculoskeletal oncology centre experience', 'geen klinische uitkomst: werkwijze tijdens de COVID-19-pandemie', 'archief'),
    ('10.1016/j.jvir.2019.12.409', None, '3:45 PM Abstract No. 351 Safety and clinical outcomes of percutaneous cryoablation for musculoskeletal tumors: a phase II clinical study (UMIN 000009906)', 'congresabstract zonder abstracttekst of volledige publicatie', 'archief'),
    ('10.1016/j.rcl.2026.06.001', '42547155', 'Interventional Procedures in Soft Tissue Tumors', 'buiten kaart: narratief overzicht over weke delen', 'nieuw'),
    ('10.1186/s12957-026-04531-z', '42947096', 'Analysis of bone metastasis multidisciplinary team meeting activity in a university hospital: patient profiles, prognostic factors', 'geen uitkomst van een ingreep: beschrijving van MDO-besluiten en prognose', 'nieuw'),
    ('10.3390/reports9020172', '42347085', 'Locoregional Treatment of Bone Metastases in a Lung Cancer Patient: A Case Report Using Multiple Techniques: Electrochemotherapy, Cryoablation, and Cementoplasty', 'case report', 'nieuw'),
]:
    gz(doi, t, 'afgewezen', r, bron=bron, pmid=pmid)
for doi, pmid, t, r in [
    ('10.3390/ani16121823', '42353433', 'Percutaneous Cementoplasty as a Monotherapy in the Treatment of Appendicular Osteosarcoma in Ten Dogs', 'diermodel (honden)'),
    ('10.3390/biology15040364', '41744673', 'The Neuro-Bone Axis in Metastatic Progression: Innervation, Neuro-Immune-Osteoclast Crosstalk, and Therapeutic Opportunities', 'zwak bewijs: mechanistisch of preklinisch overzicht'),
    ('10.5435/jaaos-d-25-00055', '41649843', 'Saline Hydrodissection Does Not Markedly Alter Local Temperatures in Percutaneous Transpedicular Cryoablation', 'geen klinische uitkomst: temperatuurmeting tijdens cryoablatie, technisch experiment'),
    ('10.4103/jmu.jmu-d-24-00014', '42063923', 'Impact of Three-dimensional-printed Skull Inserts of Different Thickness on Magnetic Resonance-guided Focused Ultrasound Heating in a Head Phantom', 'fantoomstudie'),
    ('10.1109/tbme.2026.3681200', '41941814', 'Deep Learning Driven Evaluation of MR-guided Focused Ultrasound Ablation', 'diermodel (konijnen), beeldanalyse'),
]:
    gz(doi, t, 'afgewezen', r, bron='nieuw', kaart=None, pmid=pmid)

# wacht_op_index: abstract ontbreekt
for doi, pmid, t, r, bron in [
    ('10.1007/s00270-026-04625-x', '42754704', 'BOREALIS: Building the Prospective Evidence Base for Curative-Intent Cryoablation of Bone Metastases', 'abstract ontbreekt; waarschijnlijk commentaar bij het BOREALIS-protocol (lopende studie op de pagina)', 'archief'),
    ('10.1016/j.jvir.2012.10.009', '23200605', 'Treatment of bone metastases with microwave thermal ablation', 'abstract ontbreekt; microwave bij botmetastasen, mogelijk relevant voor techniekkeuze', 'kandidaten'),
    ('10.1007/s00330-014-3202-1', '24859596', 'Thermal ablation techniques: a curative treatment of bone metastases in selected patients?', 'abstract ontbreekt; curatief bedoelde ablatie, relevant voor de groep oligometastasen', 'kandidaten'),
    ('10.1080/02656736.2018.1508760', '30307346', 'Percutaneous image-guided ablation of bone metastases: local tumor control in oligometastatic patients', 'abstract ontbreekt; lokale controle bij oligometastasen, relevant voor de groep oligometastasen', 'kandidaten'),
    ('10.1016/j.annonc.2026.08.3342', None, '3087RO A new fast-acting treatment option for painful bone metastases: A confirmatory trial of palliative arterial embolization assessing immediate efficacy and safety (PALEM Trial)', 'abstract ontbreekt; congresabstract van een trial met palliatieve arteriele embolisatie; volledige publicatie afwachten', 'nieuw'),
]:
    gz(doi, t, 'wacht_op_index', r, bron=bron, pmid=pmid)

# afgewezen: archief niveau B zonder relatie met oncologische IR (gezien op titel en abstract)
for doi, pmid, t, r in OFF:
    gz(doi, t, 'afgewezen', r, bron='archief', kaart=None, pmid=pmid)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('524e9298f8', "48%, 49% en 54% staan letterlijk in het abstract van Yao et al., J Vasc Interv Radiol 2024 (10.1016/j.jvir.2024.05.011): 'Mean reductions in pain scores at final follow-up were 49% for radiofrequency (RF) ablation ... 54% for cryoablation (CA) ... 48% for microwave ablation (MWA)'. De regel noemt Yao; de taak koppelde de getallen aan Torabi et al."),
    ('9b89d49b61', "4,6% (3 van 65) komt uit MOTION (Jennings et al., Radiol Imaging Cancer 2021), niet uit Stokes et al.: abstract 'Serious adverse events occurred in three participants'; volledige tekst (auteursversie, escholarship.org/uc/item/385172q7): 'Three of 65 participants (4.6%) each had one serious adverse event that was a grade 3 or 4 event'."),
    ('8d5fd53dd9', "Getallen uit de samenvatting van MOTION staan in de volledige tekst (auteursversie, escholarship.org/uc/item/385172q7): tabel 2 'Rib 16', 'Ilium 13'; 'Possibly related adverse events occurred in 22% (14 of 65)'; 'Three of 65 participants (4.6%)'; '92% [59 of 64]'; 'maximum palliation by week 1 (33.9%; 20 of 59)'; 'median time to maximal pain relief ... of 39.0 days'; 'Recurrence of worst pain ... in 36 of 64 (56.3%)'; 'median time to recurrence was 36.0 days'."),
    ('faec1ec282', "25, 32 en 50 staan in het abstract van Zugaro et al. (10.3892/ol.2016.4108) uitgeschreven: 'Fifty patients', 'Twenty-five patients underwent CA', 'Thirty-two percent of patients treated by CA experienced a CR'."),
    ('ac5dff2e1c', "Kaart conduit-enkelj, results[3]: de getallen komen niet uit van Son et al. (de taak koppelde ze daaraan). 26%, 91%, 6% en 86% staan in het abstract van Schondorf et al., J Urol 2013 (PMID 23454401; data/bronnen/abstracts.json, pmid:23454401): 'The overall success rate was 26% (25 of 96 cases) ... vs 91% (32 of 35)' en 'strictures greater than 1 cm (3 of 52 cases or 6% vs 19 of 22 or 86%'. 18 en 46% staan in het abstract van Lu et al., Front Surg 2021 (PMID 33937315, PMC8079934): 'A total of 18 retrospective studies with 697 patients were included' en 'an overall success rate of 46%' (bevestigd op pubmed.gov en pmc.ncbi.nlm.nih.gov)."),
    ('e71b9fec06', "Kaart conduit-enkelj, results[5]: 91,7%, 7,1% en 9,5% komen uit Ramadan et al., J Robot Surg 2025 (10.1007/s11701-025-02502-2), niet uit Packiam et al. (de taak koppelde ze daaraan); abstract: 'RUER had 91.7% success rate and a 7.1% stricture recurrence rate' en 'Clavien-Dindo ≥3 complications ... 9.5%'."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
MOT = 'https://pubs.rsna.org/doi/full/10.1148/rycan.2021200101'
bk = B['kaarten'].setdefault(K, {})
if not (bk.get('opname') or {}).get('waarde'):
    bk['opname'] = {"waarde": "1 nacht", "toelichting": "MOTION, tabel 3: totale opnameduur mediaan 26,6 uur (\"Median 26.6 (19.4-45.8)\", in uren)", "bron": MOT}
if not (bk.get('verdoving') or {}).get('waarde'):
    bk['verdoving'] = {"waarde": "wisselend", "toelichting": "MOTION, tabel 3: \"General 39 (60)\", \"Conscious 25 (39)\", \"Local only 1 (1.5)\"", "bron": MOT}
for veld in ('herstel', 'herhaalbaar'):
    bk.setdefault(veld, {"waarde": None, "toelichting": "", "bron": None})
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    (norm(LIN), {"geen": True}),
    (norm(CAZ), {"geen": True}),
    (norm(AUL), {"geen": True}),
    (norm(GAR), {"gmed": 3.4, "bewijs": ["The mean tumor size was 3.4 ± 1.5 cm"]}),
    ('doi.org/10.1016/j.jvir.2026.109200', {"geen": True}),
]:
    if u not in P['pubs']:
        v = dict(v); v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, v in [
    (norm(LIN), {"vs": ["ablatie", "radiotherapie"], "reden": "percutane ablatie tegen uitwendige radiotherapie bij opname wegens kankerpijn, multivariabel gecorrigeerd en coarsened exact matching", "door": "ronde " + DATUM}),
    ('doi.org/10.1093/jnci/dju082', {"vs": ["hifu", "conservatief"], "reden": "MR-geleide gefocuste echografie tegen placebo (sham), gerandomiseerd; geen combinatie met radiotherapie (automatische herkenning gaf hifu+radiotherapie tegen hifu)", "door": "ronde " + DATUM}),
    (norm(CAZ), {"vs": [], "reden": "eenarmige complicatieserie RFA", "door": "ronde " + DATUM}),
    (norm(AUL), {"vs": [], "reden": "eenarmige complicatieserie cryoablatie", "door": "ronde " + DATUM}),
    (norm(GAR), {"vs": [], "reden": "eenarmig; oligometastatisch tegen uitgebreid is een subgroep, geen vergelijking tussen behandelingen", "door": "ronde " + DATUM}),
]:
    if u not in V['pubs']:
        V['pubs'][u] = v
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
