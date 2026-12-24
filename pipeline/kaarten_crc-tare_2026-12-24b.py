#!/usr/bin/env python3
# Kaartenronde 2026-12-24 (tweede run), pagina crc-tare (radio-embolisatie bij colorectale levermetastasen).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - Seidensticker et al., Cardiovasc Intervent Radiol 2012 (10.1007/s00270-011-0234-7): data/archief/screening/2012.json.
# - Dhir et al., Ann Surg Oncol 2018 (10.1245/s10434-017-6265-9): data/archief/screening/2017.json en 2018.json.
#   Kosten $39,092 (Y90) tegen $29,479 (HAI): 39092/29479 = 1,326 -> "ruim 30% hoger", niet significant (p=0,296).
# - Hickey et al., J Nucl Med 2016 (10.2967/jnumed.115.166082): data/bronnen/abstracts.json.
# - Ho et al., J Vasc Interv Radiol 2026, DEBIR90Y (10.1016/j.jvir.2026.108960): data/bronnen/nieuw.json.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'crc-tare'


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


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
SEID = 'https://doi.org/10.1007/s00270-011-0234-7'
DHIR = 'https://doi.org/10.1245/s10434-017-6265-9'
HICK = 'https://doi.org/10.2967/jnumed.115.166082'
DEB = 'https://doi.org/10.1016/j.jvir.2026.108960'

T_SEID = "Matched-Pair Comparison of Radioembolization Plus Best Supportive Care Versus Best Supportive Care Alone for Chemotherapy Refractory Liver-Dominant Colorectal Metastases"
T_DHIR = "Effectiveness of Hepatic Artery Infusion (HAI) Versus Selective Internal Radiation Therapy (Y90) for Pretreated Isolated Unresectable Colorectal Liver Metastases (IU-CRCLM)"
T_HICK = "90Y Radioembolization of Colorectal Hepatic Metastases Using Glass Microspheres: Safety and Survival Outcomes from a 531-Patient Multicenter Study"
T_DEB = "Phase I Dose-Escalation Study Combining Irinotecan-Loaded Drug-Eluting Bead Chemoembolization with Yttrium-90 Glass Microsphere Radioembolization in Colorectal Liver Metastases (DEBIR90Y)"

nieuw = [
    (
        [T_SEID, "CardioVascular and Interventional Radiology · 2012", SEID,
         "<b>Opzet:</b> retrospectieve vergelijking van gematchte paren uit Duitsland: 29 patiënten met chemorefractaire, leverdominante colorectale levermetastasen die radio-embolisatie plus best supportive care kregen, gematcht met 29 patiënten uit een cohort van meer dan 500 met alleen best supportive care (op eerdere behandeling, tumorlast, alkalische fosfatase en CEA). <b>Resultaten:</b> mediane overleving 8,3 tegen 3,5 maanden (HR 0,3; 95% BI 0,16 tot 0,55; p&lt;0,001). Na radio-embolisatie vermoeidheid graad 1 tot 2 bij 69%, maag-darmulcus graad 2 bij 3 patiënten (10,3%) en drie keer leverziekte door radio-embolisatie graad 3. <b>Betekenis:</b> wijst op langere overleving dan met alleen ondersteunende zorg, maar klein, niet gerandomiseerd en gevoelig voor selectie.",
         201201, "Seidensticker et al.", {"d": "retro", "n": 58, "cmp": 1, "t": "B"}],
        [T_SEID, "CardioVascular and Interventional Radiology · 2012", SEID,
         "<b>Design:</b> retrospective matched-pair comparison from Germany: 29 patients with chemorefractory, liver-dominant colorectal liver metastases who received radioembolisation plus best supportive care, matched with 29 patients from a cohort of more than 500 who received best supportive care alone (on prior treatment, tumour burden, alkaline phosphatase and CEA). <b>Results:</b> median survival 8.3 versus 3.5 months (HR 0.3; 95% CI 0.16 to 0.55; p&lt;0.001). After radioembolisation grade 1 to 2 fatigue in 69%, grade 2 gastrointestinal ulceration in 3 patients (10.3%) and three cases of grade 3 radioembolisation-induced liver disease. <b>Significance:</b> suggests longer survival than with supportive care alone, but small, non-randomised and open to selection bias.",
         201201, "Seidensticker et al.", {"d": "retro", "n": 58, "cmp": 1, "t": "B"}],
    ),
    (
        [T_DHIR, "Annals of Surgical Oncology · 2018", DHIR,
         "<b>Opzet:</b> retrospectieve vergelijking uit één Amerikaans centrum van HAI-pompchemotherapie (48 patiënten) en radio-embolisatie (49 patiënten), elk met moderne systemische chemotherapie als tweedelijnsbehandeling bij voorbehandelde, geïsoleerde niet-resectabele colorectale levermetastasen; groepen vergelijkbaar in leeftijd, tumorlast, CEA en chemotherapie; overleving gerekend vanaf de diagnose. <b>Resultaten:</b> mediane overleving met radio-embolisatie 16,3 tegen 31,2 maanden met HAI (p&lt;0,001); in multivariate analyse HR 0,465 voor HAI. Mediane kosten 39.092 tegen 29.479 dollar (p=0,296). <b>Betekenis:</b> ongunstig voor radio-embolisatie tegenover HAI, maar niet gerandomiseerd, klein en uit één centrum; restconfounding blijft mogelijk.",
         201801, "Dhir et al.", {"d": "retro", "n": 97, "cmp": 1, "t": "B"}],
        [T_DHIR, "Annals of Surgical Oncology · 2018", DHIR,
         "<b>Design:</b> retrospective single-centre US comparison of HAI pump chemotherapy (48 patients) and radioembolisation (49 patients), each with modern systemic chemotherapy as second-line treatment for pretreated, isolated unresectable colorectal liver metastases; groups similar in age, tumour burden, CEA and chemotherapy; survival counted from diagnosis. <b>Results:</b> median survival with radioembolisation 16.3 versus 31.2 months with HAI (p&lt;0.001); on multivariable analysis HR 0.465 for HAI. Median cost 39,092 versus 29,479 dollars (p=0.296). <b>Significance:</b> unfavourable for radioembolisation against HAI, but non-randomised, small and from one centre; residual confounding remains possible.",
         201801, "Dhir et al.", {"d": "retro", "n": 97, "cmp": 1, "t": "B"}],
    ),
    (
        [T_HICK, "Journal of Nuclear Medicine · 2016", HICK,
         "<b>Opzet:</b> retrospectieve multicentrische studie (8 centra) van 531 patiënten met colorectale levermetastasen, behandeld met radio-embolisatie met glasmicrosferen. <b>Resultaten:</b> mediane overleving vanaf de eerste behandeling 10,6 maanden (95% BI 8,8 tot 12,4). Meest voorkomend waren vermoeidheid (55%), buikpijn (34%) en misselijkheid (19%); hyperbilirubinemie graad 3 of 4 bij 13%. Betere overleving bij goede performancestatus, tumorlast tot 25%, geen extrahepatische ziekte, albumine boven 3 g/dl en hooguit twee eerdere chemotherapeutica. <b>Betekenis:</b> de grootste reeks met glasmicrosferen bij deze indicatie; eenarmig, dus de overleving weerspiegelt vooral de selectie.",
         201601, "Hickey et al.", {"d": "retro", "n": 531, "mc": 1, "cmp": 0, "t": "B"}],
        [T_HICK, "Journal of Nuclear Medicine · 2016", HICK,
         "<b>Design:</b> retrospective multicentre study (8 centres) of 531 patients with colorectal liver metastases treated with glass microsphere radioembolisation. <b>Results:</b> median survival from first treatment 10.6 months (95% CI 8.8 to 12.4). Most common were fatigue (55%), abdominal pain (34%) and nausea (19%); grade 3 or 4 hyperbilirubinaemia in 13%. Better survival with good performance status, tumour burden up to 25%, no extrahepatic disease, albumin above 3 g/dL and no more than two prior chemotherapeutic agents. <b>Significance:</b> the largest glass microsphere series in this indication; single-arm, so survival mainly reflects selection.",
         201601, "Hickey et al.", {"d": "retro", "n": 531, "mc": 1, "cmp": 0, "t": "B"}],
    ),
    (
        [T_DEB, "Journal of Vascular and Interventional Radiology · jul 2026", DEB,
         "<b>Opzet:</b> prospectieve fase 1-dosisescalatiestudie (3+3) bij 12 patiënten met bilobaire, niet-resectabele, leverdominante colorectale levermetastasen met progressie na de eerste lijn: bilobaire radio-embolisatie met glasmicrosferen (60, 80 en 100 Gy op gezond leverweefsel), gevolgd door chemo-embolisatie met irinotecan-beads (DEBIRI). <b>Resultaten:</b> één dosisbeperkende toxiciteit bij 80 Gy (mogelijk behandelingsgerelateerd fataal leverfalen) en twee bij 100 Gy (waarschijnlijk en mogelijk behandelingsgerelateerd fataal leverfalen); maximaal verdraagbare dosis 80 Gy. Objectieve respons 9% (RECIST) en 18% (PERCIST), CEA-respons 42%. <b>Betekenis:</b> de combinatie gaf aanzienlijke toxiciteit met beperkte respons; klein en zonder vergelijking.",
         202607, "Ho et al.", {"d": "prosp", "n": 12, "cmp": 0, "t": "B"}],
        [T_DEB, "Journal of Vascular and Interventional Radiology · Jul 2026", DEB,
         "<b>Design:</b> prospective phase 1 dose-escalation study (3+3) in 12 patients with bilobar, unresectable, liver-dominant colorectal liver metastases progressing after first-line therapy: bilobar glass microsphere radioembolisation (60, 80 and 100 Gy to normal liver), followed by chemoembolisation with irinotecan-loaded beads (DEBIRI). <b>Results:</b> one dose-limiting toxicity at 80 Gy (possible treatment-related fatal liver failure) and two at 100 Gy (probable and possible treatment-related fatal liver failure); maximum tolerated dose 80 Gy. Objective response 9% (RECIST) and 18% (PERCIST), CEA response 42%. <b>Significance:</b> the combination caused considerable toxicity with limited response; small and without a comparator.",
         202607, "Ho et al.", {"d": "prosp", "n": 12, "cmp": 0, "t": "B"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)

if 'doi.org/10.1016/j.jvir.2026.108960' not in d['landen']:
    d['landen']['doi.org/10.1016/j.jvir.2026.108960'] = ["Nederland", "Verenigde Staten"]


# ---------- 2. Tekstwijzigingen ----------
def vervang_veld(obj, sleutel, oud, nieuw_):
    if obj.get(sleutel) == nieuw_:
        return True
    if obj.get(sleutel) == oud:
        obj[sleutel] = nieuw_
        return True
    print('NIET GEVONDEN:', sleutel, str(oud)[:80])
    return False


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g


# (1) res_groepen 'tweede', vgl_sam tare|hai: tweede studie (Dhir et al.) erbij
for taal, wijz in (
    (nl, [
        ('k', "Na één of twee eerdere chemotherapielijnen hogere sterfte dan met HAI-pompchemotherapie; na drie tot vier lijnen geen verschil.",
              "In twee niet-gerandomiseerde vergelijkingen kortere overleving met TARE dan met HAI-pompchemotherapie na één of twee eerdere lijnen; na drie tot vier lijnen geen verschil."),
        ('o', "HR 1,46 (95% BI 1,02 tot 2,08) na één lijn en HR 1,96 (95% BI 1,32 tot 2,89) na twee lijnen, in het nadeel van TARE; na drie tot vier lijnen HR 0,88 (95% BI 0,57 tot 1,35) (Saadat et al., Ann Surg 2025).",
              "HR 1,46 (95% BI 1,02 tot 2,08) na één lijn en HR 1,96 (95% BI 1,32 tot 2,89) na twee lijnen, in het nadeel van TARE; na drie tot vier lijnen HR 0,88 (95% BI 0,57 tot 1,35) (Saadat et al., Ann Surg 2025). In de tweede lijn 16,3 tegen 31,2 maanden vanaf de diagnose (p<0,001; 97 patiënten; Dhir et al., Ann Surg Oncol 2018)."),
        ('b', "Met HAI in de eerdere lijnen vaker conversie naar resectie; na drie tot vier lijnen conversie naar chirurgie bij 4% in beide groepen (Saadat et al., Ann Surg 2025).",
              "Met HAI in de eerdere lijnen vaker conversie naar resectie; na drie tot vier lijnen conversie naar chirurgie bij 4% in beide groepen (Saadat et al., Ann Surg 2025). Kosten in één Amerikaans centrum ruim 30% hoger met TARE, niet significant (p=0,296; Dhir et al., Ann Surg Oncol 2018)."),
        ('n', "Dit berust op één studie: retrospectief en propensity-gematcht, met HAI uit één centrum en TARE uit vijf andere; centrumeffect en restconfounding zijn niet uit te sluiten.",
              "Twee retrospectieve studies: Saadat et al. propensity-gematcht, met HAI uit één centrum en TARE uit vijf andere; Dhir et al. uit één centrum, met multivariate correctie. Centrumeffect en restconfounding zijn niet uit te sluiten."),
    ]),
    (en, [
        ('k', "After one or two prior lines of chemotherapy, higher mortality than with HAI pump chemotherapy; no difference after three to four lines.",
              "In two non-randomised comparisons, shorter survival with TARE than with HAI pump chemotherapy after one or two prior lines; no difference after three to four lines."),
        ('o', "HR 1.46 (95% CI 1.02 to 2.08) after one line and HR 1.96 (95% CI 1.32 to 2.89) after two lines, against TARE; after three to four lines HR 0.88 (95% CI 0.57 to 1.35) (Saadat et al., Ann Surg 2025).",
              "HR 1.46 (95% CI 1.02 to 2.08) after one line and HR 1.96 (95% CI 1.32 to 2.89) after two lines, against TARE; after three to four lines HR 0.88 (95% CI 0.57 to 1.35) (Saadat et al., Ann Surg 2025). In second line 16.3 versus 31.2 months from diagnosis (p<0.001; 97 patients; Dhir et al., Ann Surg Oncol 2018)."),
        ('b', "More conversion to resection with HAI in the earlier lines; after three to four lines conversion to surgery in 4% in both groups (Saadat et al., Ann Surg 2025).",
              "More conversion to resection with HAI in the earlier lines; after three to four lines conversion to surgery in 4% in both groups (Saadat et al., Ann Surg 2025). Costs at one US centre more than 30% higher with TARE, not significant (p=0.296; Dhir et al., Ann Surg Oncol 2018)."),
        ('n', "This rests on one study: retrospective and propensity-matched, with HAI from one centre and TARE from five others; centre effects and residual confounding cannot be excluded.",
              "Two retrospective studies: Saadat et al. propensity-matched, with HAI from one centre and TARE from five others; Dhir et al. from one centre, with multivariable adjustment. Centre effects and residual confounding cannot be excluded."),
    ])):
    vs = groep(taal, 'tweede')['vgl_sam']['tare|hai']
    for sl, oud, nieuw_ in wijz:
        vervang_veld(vs, sl, oud, nieuw_)

# (2) vgl_sam (paginabreed) tare|hai
vervang_veld(nl['vgl_sam'], 'tare|hai',
    "Dit berust op één studie: in een gematcht retrospectief cohort hogere sterfte met TARE dan met HAI-pompchemotherapie na één of twee lijnen (HR 1,46 en 1,96), geen verschil na drie tot vier lijnen (HR 0,88; Saadat et al., Ann Surg 2025).",
    "Twee retrospectieve studies, beide in het nadeel van TARE: in een gematcht cohort hogere sterfte dan met HAI-pompchemotherapie na één of twee lijnen (HR 1,46 en 1,96), geen verschil na drie tot vier lijnen (HR 0,88; Saadat et al., Ann Surg 2025); in de tweede lijn 16,3 tegen 31,2 maanden (p<0,001; Dhir et al., Ann Surg Oncol 2018).")
vervang_veld(en['vgl_sam'], 'tare|hai',
    "This rests on one study: in a matched retrospective cohort, higher mortality with TARE than with HAI pump chemotherapy after one or two lines (HR 1.46 and 1.96), no difference after three to four lines (HR 0.88; Saadat et al., Ann Surg 2025).",
    "Two retrospective studies, both unfavourable for TARE: in a matched cohort higher mortality than with HAI pump chemotherapy after one or two lines (HR 1.46 and 1.96), no difference after three to four lines (HR 0.88; Saadat et al., Ann Surg 2025); in second line 16.3 versus 31.2 months (p<0.001; Dhir et al., Ann Surg Oncol 2018).")

# (3) res_groepen 'salvage': nieuwe vergelijking TARE tegen alleen ondersteunende zorg (Seidensticker et al.)
for taal, sam in (
    (nl, {"k": "In een kleine gematchte vergelijking langere overleving met TARE dan met alleen ondersteunende zorg; niet gerandomiseerd.",
          "o": "8,3 tegen 3,5 maanden (HR 0,3; 95% BI 0,16 tot 0,55; p<0,001); 29 tegen 29 patiënten (Seidensticker et al., Cardiovasc Intervent Radiol 2012).",
          "b": "Na TARE maag-darmulcus graad 2 bij 3 van 29 patiënten en leverziekte door radio-embolisatie graad 3 bij 3 (Seidensticker et al., Cardiovasc Intervent Radiol 2012).",
          "n": "Dit berust op één retrospectieve studie (58 patiënten), gematcht op eerdere behandeling, tumorlast, alkalische fosfatase en CEA; selectie is niet uit te sluiten. Tegenover 5-FU was in de enige RCT geen overlevingswinst aangetoond (Hendlisz et al., J Clin Oncol 2010)."}),
    (en, {"k": "In a small matched comparison, longer survival with TARE than with supportive care alone; non-randomised.",
          "o": "8.3 versus 3.5 months (HR 0.3; 95% CI 0.16 to 0.55; p<0.001); 29 versus 29 patients (Seidensticker et al., Cardiovasc Intervent Radiol 2012).",
          "b": "After TARE grade 2 gastrointestinal ulceration in 3 of 29 patients and grade 3 radioembolisation-induced liver disease in 3 (Seidensticker et al., Cardiovasc Intervent Radiol 2012).",
          "n": "This rests on one retrospective study (58 patients), matched on prior treatment, tumour burden, alkaline phosphatase and CEA; selection bias cannot be excluded. Against 5-FU the only RCT showed no proven survival benefit (Hendlisz et al., J Clin Oncol 2010)."})):
    groep(taal, 'salvage')['vgl_sam'].setdefault('tare|conservatief', sam)

# (4) res_noot: salvage-bewijs bevat nu ook een gematchte vergelijking
vervang_veld(nl, 'res_noot',
    "De fase 3-trials gaven TARE samen met chemotherapie en zonder gepersonaliseerde dosimetrie (EANM-richtlijn 2022; Lam et al., Eur J Nucl Med Mol Imaging 2026). Voor de salvage-indicatie is er alleen een kleine RCT tegenover 5-FU en verder eenarmige cohorten.",
    "De fase 3-trials gaven TARE samen met chemotherapie en zonder gepersonaliseerde dosimetrie (EANM-richtlijn 2022; Lam et al., Eur J Nucl Med Mol Imaging 2026). Voor de salvage-indicatie is er alleen een kleine RCT tegenover 5-FU, een kleine gematchte vergelijking met ondersteunende zorg en verder eenarmige cohorten.")
vervang_veld(en, 'res_noot',
    "The phase 3 trials gave TARE together with chemotherapy and without personalised dosimetry (EANM guideline 2022; Lam et al., Eur J Nucl Med Mol Imaging 2026). For the salvage indication there is only a small RCT against 5-FU and otherwise single-arm cohorts.",
    "The phase 3 trials gave TARE together with chemotherapy and without personalised dosimetry (EANM guideline 2022; Lam et al., Eur J Nucl Med Mol Imaging 2026). For the salvage indication there is only a small RCT against 5-FU, a small matched comparison with best supportive care and otherwise single-arm cohorts.")

# (5) vgl_res en vgl_pop voor de twee nieuwe vergelijkende studies
KS, KD = norm(SEID), norm(DHIR)
nl['vgl_res'].setdefault(KS, "Gematchte paren, 29 tegen 29 patiënten: <span class=\"irplus\">overleving 8,3 tegen 3,5 maanden</span> (HR 0,3; p<0,001); niet gerandomiseerd.")
en['vgl_res'].setdefault(KS, "Matched pairs, 29 versus 29 patients: <span class=\"irplus\">survival 8.3 versus 3.5 months</span> (HR 0.3; p<0.001); non-randomised.")
nl['vgl_res'].setdefault(KD, "Tweede lijn, 49 tegen 48 patiënten: overleving 16,3 tegen 31,2 maanden, in het voordeel van HAI (p<0,001); kosten niet significant verschillend (p=0,296).")
en['vgl_res'].setdefault(KD, "Second line, 49 versus 48 patients: survival 16.3 versus 31.2 months, in favour of HAI (p<0.001); costs not significantly different (p=0.296).")
for taal in (nl, en):
    taal['vgl_pop'].setdefault(KS, 'salvage')
    taal['vgl_pop'].setdefault(KD, 'tweede')

# (6) toon: samenvatting van de Nederlandse richtlijn in guides, "duidelijk" tot wat de richtlijn zegt
RL = 'https://richtlijnendatabase.nl/richtlijn/colorectaal_carcinoom_crc/gemetastaseerd_colorectaalcarcinoom_crc/locoregionale_behandeling_levermetastasen.html'
for taal, oud, nieuw_ in (
    (nl, "<b>Betekenis:</b> de nationale referentie, met radio-embolisatie duidelijk als tweede- of latere lijn.",
         "<b>Betekenis:</b> de nationale referentie; radio-embolisatie komt in beeld als resectie en thermale ablatie niet mogelijk zijn, en als salvage."),
    (en, "<b>Significance:</b> the national reference, placing radioembolisation clearly as second line or later.",
         "<b>Significance:</b> the national reference; radioembolisation comes into view when resection and thermal ablation are not possible, and as salvage.")):
    for r in taal['guides']:
        if r[2] == RL:
            if oud in r[3]:
                r[3] = r[3].replace(oud, nieuw_)
            elif nieuw_ not in r[3]:
                print('NIET GEVONDEN: guides', oud[:60])

d['bijgewerkt'] = DATUM
schrijf('content.json', d)


# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}


# exacte titel uit de bronbestanden (screening, kandidaten, nieuw) gaat voor de titel in dit script
import glob
TITELS = {}
for f in sorted(glob.glob('data/archief/screening/*.json')):
    for it in laad(f).get('items', []):
        if it.get('doi') and it.get('titel'):
            TITELS.setdefault(it['doi'].lower(), it['titel'])
for it in laad('data/kandidaten.json').get('kandidaten', []):
    if it.get('doi') and it.get('titel'):
        TITELS[it['doi'].lower()] = it['titel']
for it in laad('data/bronnen/nieuw.json').get('items', []):
    if it.get('doi') and it.get('titel'):
        TITELS[it['doi'].lower()] = it['titel']


def gz(doi, titel, besluit, reden, bron, kaart=K, pmid=None):
    if doi:
        titel = TITELS.get(doi.lower(), titel)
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


OPG = [
    ('10.1007/s00270-011-0234-7', '21800231', T_SEID,
     'gematchte vergelijking TARE plus best supportive care tegen alleen best supportive care (29 tegen 29): overleving 8,3 tegen 3,5 maanden (HR 0,3); latest, vgl_res, vgl_sam salvage en res_noot', 'kandidaten'),
    ('10.1245/s10434-017-6265-9', '29181682', T_DHIR,
     'vergelijking HAI tegen TARE in de tweede lijn (48 tegen 49), ongunstig voor TARE: 16,3 tegen 31,2 maanden (p<0,001); latest, vgl_res en vgl_sam tare|hai', 'archief'),
    ('10.2967/jnumed.115.166082', '26635340', T_HICK,
     'grootste multicentrische reeks met glasmicrosferen (531): mediane overleving 10,6 maanden, hyperbilirubinemie graad 3 of 4 bij 13%; latest', 'kandidaten'),
    ('10.1016/j.jvir.2026.108960', '42462844', T_DEB,
     'fase 1 TARE plus DEBIRI (12 patiënten, Nederlands-Amerikaans): drie keer fataal leverfalen als dosisbeperkende toxiciteit, respons 9 tot 18%; latest, ongunstige veiligheidsbevinding', 'nieuw'),
]
for doi, pmid, titel, reden, bron in OPG:
    gz(doi, titel, 'opgenomen', reden, bron, pmid=pmid)

KANDIDATEN = [
    ('10.1007/s00259-020-05163-5', None, 'International recommendations for personalised selective internal radiation therapy of primary and metastatic liver diseases with yttrium-90 resin microspheres', 'uitgesteld',
     'consensus resin-dosimetrie (minimale tumordosis 100 tot 120 Gy ook bij colorectale metastasen; gezonde lever tot 40 Gy); kandidaat voor guides en gl_kort naast de glas-aanbevelingen 2025, niet opgenomen wegens maximum van zes tekstwijzigingen'),
    ('10.1016/j.jvir.2010.10.029', None, 'Research Reporting Standards for Radioembolization of Hepatic Malignancies', 'afgewezen', 'rapportagestandaard zonder uitkomsten; geen abstract in de repo'),
    ('10.1002/cncr.23339', None, 'Liver disease induced by radioembolization of liver tumors: Description and possible risk factors', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.1016/j.ijrobp.2006.11.060', None, 'Recommendations for Radioembolization of Hepatic Malignancies Using Yttrium-90 Microsphere Brachytherapy: A Consensus Panel Report from the Radioembolization Brachytherapy Oncology Consortium', 'afgewezen', 'consensus uit 2007, achterhaald door de EANM-richtlijn 2022 en de dosimetrie-aanbevelingen 2025 op de pagina'),
    ('10.1097/01.rvi.0000233785.75257.9a', None, 'Radioembolization with 90Yttrium Microspheres: A State-of-the-Art Brachytherapy Treatment for Primary and Secondary Liver Malignancies', 'afgewezen', 'zwak bewijs: narratieve review uit 2006, achterhaald'),
    ('10.1016/j.clcc.2022.09.002', None, 'Prognostic Factors for Effectiveness Outcomes After Transarterial Radioembolization in Metastatic Colorectal Cancer: Results From the Multicentre Observational Study CIRT', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.2967/jnumed.120.255745', None, 'Dose-Response and Dose-Toxicity Relationships for Glass 90Y Radioembolization in Patients with Liver Metastases from Colorectal Cancer', 'wacht_op_index', 'abstract ontbreekt'),
]
for doi, pmid, titel, besluit, reden in KANDIDATEN:
    gz(doi, titel, besluit, reden, 'kandidaten', pmid=pmid)

NIEUW = [
    ('10.1016/j.livres.2025.12.002', '41970219', 'Screening the advantageous population for liver cancer undergoing yttrium-90 microsphere selective internal radiation therapy.', 'afgewezen', 'zwak bewijs: narratieve review over patiëntselectie, vooral HCC, geen eigen data'),
    ('10.3390/molecules31173030', '42738690', 'Advances in Transarterial Radionuclide Therapy for Hepatocellular Carcinoma and Other Liver Tumors: From Yttrium-90 Radioembolization to Emerging Radionuclides', 'afgewezen', 'zwak bewijs: narratieve review, vooral HCC en nieuwe radionucliden'),
    ('10.1016/j.annonc.2026.08.1010', None, '823P Phase II randomized study of FOLFOX6m plus monoclonal antibody (mAb) with or without transarterial chemo-embolization (TACE) with irinotecan-loaded microspheres (LifePearl) in liver-only metastatic colorectal cancer (mCRC): A GEMCAD study (GEMCAD-1802; NCT04595266)', 'wacht_op_index', 'abstract ontbreekt; DEBIRI-TACE, geen TARE: hoort niet bij deze pagina, bij volledige publicatie beoordelen voor een pagina over chemo-embolisatie bij colorectale levermetastasen'),
    ('10.1007/s00330-026-12943-4', '42848039', 'Transient flow modulation with rapid-resorbable gelatin microspheres during Yttrium-90 radioembolization for liver cancer: a preliminary clinical trial', 'afgewezen', 'techniekstudie (20 patiënten) met beeldvormingseindpunten, tumortype niet colorectaal gespecificeerd'),
    ('10.1088/1361-6560/aeabea', '42777770', 'Towards artificial intelligence based preoperative dosimetry for liver90Y selective internal radiation therapy.', 'afgewezen', 'fysica- en softwarestudie zonder klinische uitkomst'),
    ('10.3390/ijms27041686', '41751824', 'Can Cancer Cell Line In Vitro Radioembolization Model Help to Understand How Beta Radiation Affects Liver Tumor and Improve Treatment Results?', 'afgewezen', 'in-vitromodel, geen patiënten'),
    ('10.1210/jcemcr/luag060', '42022481', 'Yttrium-90 radioembolization treatment of metastatic thyroid carcinoma to the liver: a 3-case series.', 'afgewezen', 'case report (3 patiënten, schildkliercarcinoom)'),
    ('10.1007/s11604-026-01984-w', '41961375', 'Feasibility study of streamlining radioembolization with yttrium-90 resin microspheres without lung shunt fraction measurement for colorectal liver metastasis < 7 cm.', 'afgewezen', 'zwak bewijs: retrospectieve haalbaarheidsstudie, 32 patiënten, één centrum'),
    ('10.1016/j.jvir.2026.108392', None, 'Abstract No. 360 Streamlining Radioembolization with Yttrium-90 Resin Microspheres for Colorectal Liver Metastasis < 7 cm', 'afgewezen', 'dubbel: congresabstract van de volledige publicatie 10.1007/s11604-026-01984-w'),
    ('10.1097/mnm.0000000000002261', '42960427', 'Technetium-99m macroaggregated albumin scan before yttrium-90 radioembolization: what to look for and why it matters.', 'afgewezen', 'zwak bewijs: picturale narratieve review over de MAA-scan'),
    ('10.1016/j.bioactmat.2025.12.031', '41532009', 'Hydrogel-based tumor embolization and synergistic therapeutic strategies.', 'afgewezen', 'zwak bewijs: preklinische review over hydrogels'),
    ('10.1097/mnm.0000000000002148', '41913664', 'Radioembolization of colorectal liver metastases: comparative dose-response of resin and glass microspheres.', 'afgewezen', 'zwak bewijs: retrospectief, 56 patiënten, één centrum; dosis-respons al gedekt door Roosen, Dimopoulos en Topcuoglu op de pagina'),
    ('10.1200/jco.2026.44.2_suppl.tps276', None, 'METEORITE: A phase II study of Y-90, capecitabine, and atezolizumab in oligometastatic CRC (BrUOG430).', 'afgewezen', 'trial-in-progress-abstract zonder resultaten en zonder NCT-nummer in het abstract'),
    ('10.1177/10849785261466877', '42478239', 'Synergistic Mechanisms and Clinical Progress of Radionuclide Therapy Combined with Immune Checkpoint Inhibitors in Colorectal Cancer.', 'afgewezen', 'zwak bewijs: narratieve review'),
    ('10.1002/jlcr.70022', '41772932', 'Dosimetric Development of Yttrium-90 Resin Microspheres for Selective Internal Radiation Therapy: Current Status and Perspectives.', 'afgewezen', 'zwak bewijs: narratieve review over dosimetrie'),
    ('10.1055/a-2916-1336', None, 'The History and Evolution of 90Y Radioembolization and Dosimetry', 'afgewezen', 'zwak bewijs: historisch overzicht'),
    ('10.1016/j.esmogo.2025.100173', '41646259', 'Intra-arterial hepatic chemotherapy in metastatic colorectal cancer: differences between oxaliplatin-naive versus oxaliplatin-pretreated patients.', 'afgewezen', 'buiten deze pagina: HAI-oxaliplatine, geen TARE en geen vergelijking met TARE'),
    ('10.1200/jco.2026.44.16_suppl.e15617', None, 'TACE/HAIC combined with bevacizumab and tislelizumab as third-line therapy for colorectal cancer with unresectable liver metastases: A prospective, observational real-world study (TABTiC).', 'afgewezen', 'buiten deze pagina: TACE/HAIC, geen TARE; eenarmig congresabstract (20 patiënten)'),
    ('10.1200/jco.2026.44.16_suppl.e15531', None, 'HA131 (hepatic arterial infusion) in combination with systemic therapy (XELOX with or without bevacizumab) as first-line treatment in gastrointestinal cancer with liver metastases: A prospective study.', 'afgewezen', 'buiten deze pagina: HAI met liposomaal paclitaxel, fase 1-congresabstract'),
    ('10.1016/s0168-8278(26)01447-9', None, 'FRI-229 Application and evaluation of whole process management model for liver cancer patients undergone Yttrium-90 selective internal radiation therapy', 'afgewezen', 'zorgprocesmodel zonder klinische uitkomst van TARE; geen abstract'),
    ('10.1016/j.hpb.2026.08.539', None, 'Efficacy and Safety of Yttrium-90 SIRT for Colorectal Cancer Liver Metastases: A Single-center Retrospective Analysis', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.1016/j.hpb.2026.08.540', None, 'Efficacy and Safety of Yttrium-90 SIRT for Colorectal Cancer Liver Metastases: A Retrospective Analysis', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.1016/j.hpb.2026.08.541', None, 'Efficacy and Safety of Yttrium-90 Microsphere Selective Internal Radiation Therapy Combined with Fruquintinib as Second-line and Beyond Treatment', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.1016/j.hpb.2026.08.514', None, 'Real-world Efficacy of Yttrium-90 Selective Internal Radiation Therapy in Patients with Colorectal Liver Metastases', 'wacht_op_index', 'abstract ontbreekt'),
    ('10.1016/j.hpb.2026.08.542', None, 'Multimodal Conversion and Consolidation Therapy for Colorectal Cancer Liver Metastases Featuring Yttrium-90 SIRT: A Case Study', 'afgewezen', 'case report'),
    ('10.1016/j.hpb.2026.08.543', None, 'Yttrium-90 SIRT for Bulky Colorectal Cancer Liver Metastases: Achieving Significant Tumor Regression in a Heavily Pretreated Patient', 'afgewezen', 'case report'),
    ('10.21037/hbsn-2025-569', '41676769', 'Novel application of Yttrium-90 microsphere selective internal radiation therapy in hepatic metastases of primary fallopian tube carcinoma', 'afgewezen', 'case report, geen colorectale metastasen'),
    ('10.12659/ajcr.953655', '42981239', 'Resolution of Severe Jaundice Following Hepatic Artery Infusion of Bevacizumab and 5-Fluorouracil With Oral Regorafenib in Metastatic Colorectal Cancer', 'afgewezen', 'case report, HAI'),
    ('10.1016/j.ejmp.2026.105717', '41494332', 'Utility of respiratory motion correction and effects on dosimetry in imaging with integrated Y-90 PET/MRI after radioembolization of liver tumors', 'afgewezen', 'beeldvormingsfysica zonder klinische uitkomst'),
    ('10.1093/ajcp/aqag056', '42176341', 'Radiation injury to the lung caused by yttrium-90 resin microspheres (SIR-Spheres) diagnosed by transbronchial lung biopsy.', 'afgewezen', 'case report'),
    ('10.1136/jnis-2026-025330', '42230138', 'Yttrium-90 Radioembolization for Recurrent Meningioma: Rationale and Roadmap for Neurointerventional Translation.', 'afgewezen', 'buiten deze pagina: meningeoom, beschouwend artikel'),
    ('10.3390/curroncol33110715', '43082478', 'Safety Outcomes and Infectious Complications Following Yttrium-90 Radioembolization in Patients with Prior Biliary Interventions: A Comprehensive Review.', 'afgewezen', 'zwak bewijs: beschrijvende review (8 studies, 152 patiënten, gemengde tumoren), niet colorectaal-specifiek'),
    ('10.1186/s40658-026-00921-0', '43009669', 'Patient-specific modeling enables specific activity optimization to maximize tumor absorbed dose in transarterial radioembolization.', 'afgewezen', 'modelstudie zonder klinische uitkomst'),
    ('10.21037/qims-2025-1471', '41669476', 'Q.Liver software for the planning of treatment of liver cancer via transarterial radioembolization with yttrium-90 resin microspheres based on SPECT/CT', 'afgewezen', 'softwarestudie zonder klinische uitkomst'),
    ('10.1016/j.jvir.2026.108872', '42217824', 'Clinical Implementation of a Contour-Consistent Workflow for Activity Calculation and Post-Treatment SPECT/CT Dosimetry in Y-90 Glass Microsphere Radioembolization.', 'afgewezen', 'werkstroombeschrijving bij 5 casussen, geen klinische uitkomst'),
]
for doi, pmid, titel, besluit, reden in NIEUW:
    gz(doi, titel, besluit, reden, 'nieuw', pmid=pmid)

ARCHIEF = [
    ('10.21037/jgo.2017.03.10', '28890810', 'Updated survival outcomes and analysis of long-term survivors from the MORE study on safety and efficacy of radioembolization in patients with unresectable colorectal cancer liver metastases.', 'gezien_archief', 'eenarmig retrospectief salvagecohort (MORE, 606, mediane overleving 10,0 maanden); pagina heeft al prospectieve registers (RESIN, CtE) en de grotere glasreeks van Hickey; geen echte vergelijking'),
    ('10.21037/jgo.2017.01.03', '28280611', 'Baseline hemoglobin and liver function predict tolerability and overall survival of patients receiving radioembolization for chemorefractory metastatic colorectal cancer.', 'gezien_archief', 'prognostische subanalyse van het MORE-cohort'),
    ('10.1148/radiol.2016152100', '27440733', 'Hepatopulmonary Shunting: A Prognostic Indicator of Survival in Patients with Metastatic Colorectal Adenocarcinoma Treated with 90Y Radioembolization.', 'gezien_archief', 'prognostische subanalyse (longshunt) van het MORE-cohort'),
    ('10.3978/j.issn.2078-6891.2014.109', '25830033', 'Multicenter evaluation of the safety and efficacy of radioembolization in patients with unresectable colorectal liver metastases selected as candidates for (90)Y resin microspheres.', 'gezien_archief', 'eerste MORE-analyse, zelfde cohort als de update; abstract in de repo afgekapt (opnameduur onleesbaar)'),
    ('10.1016/j.clcc.2015.09.001', '26541321', 'Safety and Efficacy of Radioembolization in Elderly (≥ 70 Years) and Younger Patients With Unresectable Liver-Dominant Colorectal Cancer.', 'gezien_archief', 'leeftijdssubanalyse van het MORE-cohort: overleving 9,3 tegen 9,7 maanden (p=0,335); geen behandelvergelijking'),
    ('10.1111/hpb.12307', '25123597', 'Survival and tolerability of liver radioembolization: a comparison of elderly and younger patients with metastatic colorectal cancer.', 'gezien_archief', 'leeftijdsvergelijking binnen één TARE-cohort (107), geen behandelvergelijking'),
    ('10.1245/s10434-014-4164-x', '25323474', 'Is yttrium-90 radioembolization a viable treatment option for unresectable, chemorefractory colorectal cancer liver metastases? A large single-center experience of 302 patients.', 'gezien_archief', 'eenarmig salvagecohort uit één centrum (302, mediane overleving 10,5 maanden); zelfde centrum als Bester et al., al gedekt door grotere cohorten'),
    ('10.1016/j.jvir.2011.09.028', '22079516', 'Radioembolization versus standard care of hepatic metastases: comparative retrospective cohort study of survival outcomes and adverse events in salvage patients.', 'gezien_archief', 'vergelijking met standaardzorg bij gemengde primaire tumoren (339 tegen 51), niet colorectaal-specifiek en ongecorrigeerd; Seidensticker et al. (colorectaal, gematcht) opgenomen'),
    ('10.3111/13696998.2015.1047779', '25941769', 'Cost-effectiveness of selective internal radiation therapy using yttrium-90 resin microspheres in treating patients with inoperable colorectal liver metastases in the UK.', 'gezien_archief', 'Brits kostenmodel tegenover best supportive care (28.216 pond per QALY); kosteneffectiviteit bij salvage al gedekt door de review van Alonso et al. in sterk'),
    ('10.1007/s11864-017-0481-1', '28608276', 'A Comparison of Yttrium-90 Microsphere Radioembolization to Hepatic Arterial Infusional Chemotherapy for Patients with Chemo-refractory Hepatic Colorectal Metastases.', 'afgewezen', 'zwak bewijs: beschouwend overzicht zonder eigen data, ondanks de titel geen vergelijkende studie'),
    ('10.3390/diagnostics15070796', '40218146', 'Health Outcomes and Resource Consumption Analysis of Radioembolization with Y90 Glass Microspheres (TARE-Y90) Versus Transarterial Chemoembolization with Irinotecan (DEBIRI) in Patients with Liver Metastases from Colorectal Cancer in Spain.', 'uitgesteld', 'vergelijkende studie TARE tegen DEBIRI (46 tegen 56; respons 24% tegen 52%, overleving 11,3 tegen 15,8 maanden, niet significant); niet opgenomen wegens het maximum van zes tekstwijzigingen (nieuwe vergelijking tare|tace vraagt een vgl_sam); volgende ronde beoordelen, correctie voor verschillen nagaan'),
    ('10.21037/jgo.2017.03.15', '28890809', 'A single institute retrospective trial of concurrent chemotherapy with SIR-Spheres® versus SIR-Spheres® alone in chemotherapy-resistant colorectal cancer liver metastases.', 'afgewezen', 'zwak bewijs: retrospectief, 27 patiënten, groepen verschillen in aantal eerdere lijnen'),
    ('10.1016/j.clcc.2020.06.008', '32768271', 'Efficacy and Tolerability of Selective Internal Radiotherapy With Yttrium-90 as Consolidation Treatment After Chemotherapy in Metastatic Colorectal Cancer.', 'gezien_archief', 'retrospectief consolidatiecohort (68), vergelijking binnen TARE naar behandellijn; per lijn al gedekt door het RESIN-register'),
    ('10.1097/coc.0b013e3182546c50', '22643569', 'Yttrium-90 microsphere-selective internal radiation therapy with chemotherapy (chemo-SIRT) for colorectal cancer liver metastases: an in vivo double-arm-controlled phase II trial.', 'afgewezen', 'zwak bewijs: 20 patiënten, vergelijking tussen leverkwabben met metabool surrogaateindpunt'),
    ('10.21037/jgo.2016.03.09', '27563442', 'Administered activity and outcomes of glass versus resin (90)Y microsphere radioembolization in patients with colorectal liver metastases.', 'afgewezen', 'zwak bewijs: 28 patiënten, activiteitsberekening, geen gecorrigeerde uitkomstvergelijking'),
    ('10.1016/j.clcc.2015.02.002', '25795047', 'Outcomes of Therasphere Radioembolization for Colorectal Metastases.', 'gezien_archief', 'eenarmig cohort (68); glasreeks van Hickey (531) opgenomen'),
    ('10.1016/j.jvir.2008.05.013', '18656012', 'Hepatic yttrium-90 radioembolization of chemotherapy-refractory colorectal cancer liver metastases.', 'gezien_archief', 'historisch eenarmig cohort (41)'),
    ('10.1186/s12885-016-2549-x', '27439702', 'Y90 Radioembolization in chemo-refractory metastastic, liver dominant colorectal cancer patients: outcome assessment applying a predictive scoring system.', 'gezien_archief', 'prognostische score in een eenarmig cohort (106)'),
    ('10.2214/ajr.20.25315', '33594907', 'Yttrium-90 Hepatic Radioembolization for Advanced Chemorefractory Metastatic Colorectal Cancer: Survival Outcomes Based on Right- Versus Left-Sided Primary Tumor Location.', 'gezien_archief', 'subgroep naar zijde primaire tumor in een eenarmig cohort (99); zijdigheid al gedekt door de gerandomiseerde subanalyse van Gibbs et al.'),
    ('10.1159/000512744', '33142291', 'Efficacy of 90Y-Radioembolization in Metastatic Colorectal Cancer Depending on the Primary Tumor Side.', 'gezien_archief', 'subgroep naar zijde primaire tumor in een eenarmig cohort (73); al gedekt door Gibbs et al.'),
    ('10.3389/fonc.2023.1073311', '37035190', 'Multimodality liver directed treatment for colorectal liver metastasis: Array of complementary options can improve outcomes - A single centre experience from India.', 'afgewezen', 'gemengde leverdirecte behandelingen, TARE bij slechts 7 patiënten en niet apart vergeleken'),
    ('10.1007/s00330-019-06289-3', '31209620', 'Baseline 3D-ADC outperforms 2D-ADC in predicting response to treatment in patients with colorectal liver metastases.', 'gezien_archief', 'beeldvormingsbiomarker, geen behandeluitkomst of vergelijking'),
    ('10.21873/invivo.13827', '39740889', 'Lesion Volume Divided by ADC Measures Is an Independent Prognostic Marker in Colorectal Liver Metastasis Treated by Y90-Radioembolization.', 'gezien_archief', 'beeldvormingsbiomarker, geen behandeluitkomst of vergelijking'),
    ('10.1097/rlu.0000000000000915', '26222534', '90Y Radioembolization Lung Shunt Fraction in Primary and Metastatic Liver Cancer as a Biomarker for Survival.', 'gezien_archief', 'prognostische biomarker in een gemengd cohort'),
    ('10.1007/s00261-016-0875-8', '27600383', 'Connecting cancer biology and clinical outcomes to imaging in KRAS mutant and wild-type colorectal cancer liver tumors following selective internal radiation therapy with yttrium-90.', 'gezien_archief', 'beeldvorming en KRAS-status als prognostische factor, geen behandelvergelijking'),
    ('10.2967/jnumed.125.269519', '40404391', 'Transarterial Radioembolization in the TACOME Trial: Dosimetric Analysis and Clinical Features in Predicting Response and Survival.', 'gezien_archief', 'dosimetrische subanalyse; dosis-respons al gedekt door Roosen, Dimopoulos en Topcuoglu'),
    ('10.5152/dir.2022.20775', '35548900', 'Can pretreatment hepatic artery perfusion scintigraphy in patients with liver malignancies predict the treatment response of 90Y-microsphere radioembolization?', 'gezien_archief', 'voorspellende beeldvorming in een gemengd cohort'),
    ('10.1245/s10434-014-4050-6', '25190128', 'Neutrophil-lymphocyte ratio is a simple and novel biomarker for prediction of survival after radioembolization for metastatic colorectal cancer.', 'gezien_archief', 'prognostische biomarker, geen behandelvergelijking'),
    ('10.1007/s00330-015-3658-7', '25721320', 'Nomogram including pretherapeutic parameters for prediction of survival after SIRT of hepatic metastases from colorectal cancer.', 'gezien_archief', 'prognostisch nomogram, geen behandelvergelijking'),
    ('10.3390/cancers14010072', '35008236', 'Combining Transarterial Radioembolization (TARE) and CT-Guided High-Dose-Rate Interstitial Brachytherapy (CT-HDRBT): A Retrospective Analysis of Advanced Primary and Secondary Liver Tumours.', 'afgewezen', 'gemengde levertumoren, combinatie met brachytherapie zonder colorectaal-specifieke vergelijking'),
    ('10.1055/s-0037-1609046', None, 'Tumor Vascularity Does Not Predict Response to Yttrium-90 Radioembolization for Hepatic Metastases from Colorectal Cancer', 'gezien_archief', 'beeldvormingsbiomarker, 37 patiënten'),
    ('10.1007/s00270-010-9951-6', '20700593', 'Embolization of hepatic arterial branches to simplify hepatic blood flow before yttrium 90 radioembolization: a useful technique in the presence of challenging anatomy.', 'gezien_archief', 'techniekstudie (32), geen colorectale uitkomsten'),
    ('10.1007/s00259-012-2149-1', '22644713', 'The role of early ¹⁸F-FDG PET/CT in prediction of progression-free survival after ⁹⁰Y radioembolization: comparison with RECIST and tumour density criteria.', 'gezien_archief', 'responsbeoordeling met beeldvorming, 25 patiënten'),
    ('10.1007/s12149-025-02094-9', '40833652', 'Safety of repeated trans-arterial radioembolization with multi-compartment dosimetry.', 'gezien_archief', 'herhaalde TARE bij 24 patiënten met gemengde tumoren; te klein en niet colorectaal-specifiek voor de herhaalbaarheid in belasting.json'),
    ('10.2967/jnumed.115.169987', '26912438', 'Pharmacokinetics of 99mTc-MAA- and 99mTc-HSA-Microspheres Used in Preradioembolization Dosimetry: Influence on the Liver-Lung Shunt.', 'afgewezen', 'farmacokinetiek van de mappingdeeltjes, geen klinische uitkomst'),
    ('10.18632/oncotarget.25992', '30197760', 'Genomic mutations and histopathologic biomarkers in Y90 radioembolization for chemorefractory colorectal liver metastases.', 'gezien_archief', 'biomarkerstudie, 23 patiënten'),
    ('10.1186/s13550-017-0292-1', None, 'Clinical and imaging-based prognostic factors in radioembolisation of liver metastases from colorectal cancer: a retrospective exploratory analysis', 'gezien_archief', 'prognostische factoren, 22 patiënten (via sneeuwbal)'),
    ('10.1007/s00270-024-03870-2', '39406871', 'Systemic Immunological Changes After Yttrium-90 Radioembolization: A Pilot Prospective Observational Study-Clinical Insights Into Systemic Effects of Local Radiation.', 'gezien_archief', 'immunologische pilot, 15 patiënten, geen klinische uitkomst'),
    ('10.1016/j.jvir.2024.04.010', '38670528', 'Histopathologic Changes after Yttrium-90 Radioembolization of Colorectal Liver Metastases: A Pilot Feasibility Study.', 'gezien_archief', 'histologische pilot, 12 patiënten'),
    ('10.1016/j.ejso.2007.02.021', '17433608', 'Clinical and imaging experience with yttrium-90 microspheres in the management of unresectable liver tumours.', 'gezien_archief', 'historische kleine reeks, gemengde tumoren'),
    ('10.1007/s00259-026-08051-6', '42400624', 'AI-based tumor and organ volumetry predicts early progression after Y-90 radioembolization in liver-dominant metastatic colorectal cancer.', 'gezien_archief', 'AI-volumetrie als voorspeller, geen behandelvergelijking'),
    ('10.1186/s40658-025-00794-9', '40890332', 'Optimizing dosimetry in Y-90 microsphere radioembolization: GPU-accelerated Monte Carlo simulation versus conventional methods.', 'afgewezen', 'dosimetriesimulatie zonder klinische uitkomst'),
    ('10.1055/a-2738-2390', '41344374', 'Primary Tumor Localization is Associated with Progression-free Survival and Overall Survival after Selective-Internal-Radiotherapy in Patients with Colorectal Liver Metastases', 'gezien_archief', 'subgroep naar zijde primaire tumor in een eenarmig cohort; al gedekt door Gibbs et al.'),
    ('10.1016/j.jvir.2023.08.031', '37640105', 'Predictive Partition Dosimetry and Outcomes after Yttrium-90 Resin Microsphere Radioembolization of Colorectal Cancer Metastases', 'gezien_archief', 'dosimetrie en uitkomst; dosis-respons al gedekt op de pagina'),
    ('10.1007/s00423-022-02474-z', '35229168', 'Pure laparoscopic major liver resection after yttrium90 radioembolization: a case-matched series analysis of feasibility and safety', 'gezien_archief', 'chirurgische haalbaarheid na TARE (case-matched), kleine reeks; mogelijk voor een volgende ronde over radiatielobectomie'),
    ('10.1007/s00270-021-03002-0', '34796373', 'Evaluating the Effectiveness of Yttrium-90 Glass Microspheres in the Treatment of Hepatocellular Carcinoma, Intrahepatic Cholangiocarcinoma, and Metastatic Colorectal Cancer in Patients with Contraindications to Surgery: A Health Technology Assessment', 'gezien_archief', 'gemengde populatie, colorectaal niet apart vergeleken'),
    ('10.1007/s00330-018-5976-z', '30689036', 'Fat-free muscle area measured by magnetic resonance imaging predicts overall survival of patients undergoing radioembolization of colorectal cancer liver metastases', 'gezien_archief', 'prognostische beeldvormingsmarker'),
    ('10.1007/s00270-018-1985-1', '29766239', '90Y Resin Microspheres Radioembolization for Colon Cancer Liver Metastases Using Full-Strength Contrast Material', 'gezien_archief', 'techniekvariant (contrastmiddel), geen klinische vergelijking'),
    ('10.1007/s00432-017-2395-5', '28317063', 'Prognostic value of pretreatment diffusion-weighted magnetic resonance imaging for outcome prediction of colorectal cancer liver metastases undergoing 90Y-microsphere radioembolization', 'gezien_archief', 'prognostische beeldvormingsmarker'),
    ('10.1097/rlu.0000000000000991', '26447380', 'Standardized Added Metabolic Activity Predicts Survival After Intra-arterial Resin-Based 90Y Radioembolization Therapy in Patients With Hepatic Metastases From Colorectal Cancer', 'gezien_archief', 'prognostische PET-marker'),
    ('10.1002/jso.24141', '27060707', 'Comparison of tumor response assessment methods in patients with metastatic colorectal cancer after locoregional therapy', 'gezien_archief', 'vergelijking van responscriteria, geen behandelvergelijking'),
    ('10.1097/coc.0b013e318277d610', '23275270', 'Patterns of failure in colorectal patients with liver metastases after yttrium-90 radioembolization', 'gezien_archief', 'patroon van falen in een eenarmig cohort'),
    ('10.1016/j.clcc.2011.12.002', '22277350', 'Yttrium-90 radioembolization as salvage therapy for colorectal cancer with liver metastases', 'gezien_archief', 'eenarmig salvagecohort, al gedekt door grotere cohorten'),
    ('10.1155/2011/571261', '22312513', 'Yttrium-90 radioembolization for colorectal cancer liver metastases: a single institution experience', 'gezien_archief', 'eenarmig cohort uit één centrum'),
    ('10.1016/j.jvir.2010.04.013', '20598575', 'Safety of yttrium-90 microsphere radioembolization in patients with biliary obstruction', 'gezien_archief', 'gemengde tumoren, veiligheid bij galwegobstructie, niet colorectaal-specifiek'),
    ('10.1371/journal.pone.0137587', '26335790', 'Radioembolization with Y-90 Glass Microspheres: Do We Really Need SPECT-CT to Identify Extrahepatic Shunts?', 'gezien_archief', 'mappingtechniek in een vooral HCC-cohort'),
    ('10.1016/j.jvir.2024.07.006', '39009301', 'Outcomes Analysis of Yttrium-90 Radioembolization for Tumors Other Than Metastatic Colorectal Cancer from the Radiation-Emitting SIR-Spheres in Non-Resectable (RESiN) Registry', 'afgewezen', 'buiten deze pagina: juist niet-colorectale tumoren'),
    ('10.1111/bju.12008', '23452166', 'Ureteroscopic management of upper tract urothelial carcinoma (UTUC) in patients with Lynch Syndrome (hereditary nonpolyposis colorectal cancer syndrome)', 'afgewezen', 'buiten deze pagina: ureteroscopie bij urotheelcarcinoom, door de screening verkeerd aan deze pagina gekoppeld'),
]
for doi, pmid, titel, besluit, reden in ARCHIEF:
    gz(doi, titel, besluit, reden, 'archief', pmid=pmid)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('db12d614b3', "9% staat letterlijk in het abstract van CIRT (Maleux et al., Cardiovasc Intervent Radiol 2023, 10.1007/s00270-023-03391-4): 'Grade 3 or higher AEs were reported in 92/1027 (9%) patients'. De regel noemt Maleux voor dit getal; de taak koppelde het aan de EPOCH-post-hoc-analyse (24%, ook letterlijk: 'TEAEs ≥ grade 3 in 44/186 (24%)')."),
    ('64eba0f134', "40 tot 60 Gy staat letterlijk in het abstract van Roosen et al. (Eur J Nucl Med Mol Imaging 2021, 10.1007/s00259-021-05340-0): 'colorectal cancer metastases (CRC, 40-60 Gy)'. De regel noemt Roosen; de taak koppelde het aan Topcuoglu et al."),
    ('90b4f3713a', "0,810 en 0,264 staan in het abstract van Gibbs et al. (Clin Colorectal Cancer 2018) als 'P = .810' en 'P = .264'; alleen de schrijfwijze verschilt."),
    ('be67c0167f', "In het abstract van Topcuoglu et al. (10.1007/s00259-026-07933-z): 'p = .107 and p = .663', 'p = .943' en 'seventy-eight patients'; alleen de schrijfwijze verschilt."),
    ('100d063f45', "Staat al in guides van crc-tare (dosimetrie-aanbevelingen 2025) met gl_kort; geen kandidaat voor de literatuurlijst."),
    ('ffdd76c684', "Staat al in guides van crc-tare (EANM-richtlijn 2022) met gl_kort; geen kandidaat voor de literatuurlijst."),
    ('1d2a50044a', "Opgenomen in latest van crc-tare (Hickey et al., J Nucl Med 2016)."),
    ('5ae0c5f02b', "Beoordeeld en afgewezen in gezien.json: narratieve review, vooral HCC, geen eigen data."),
    ('9a4499e010', "In gezien.json als wacht_op_index: congresabstract zonder abstracttekst in de repo; DEBIRI-TACE, geen TARE, dus niet voor deze pagina."),
    ('0e6b262c10', "Beoordeeld en afgewezen in gezien.json: picturale narratieve review over de MAA-scan."),
    ('cb86f6685e', "Beoordeeld en afgewezen in gezien.json: case report (3 patiënten)."),
    ('846c99689d', "Beoordeeld en afgewezen in gezien.json: kleine retrospectieve haalbaarheidsstudie (32 patiënten)."),
    ('1e28bcfe45', "Beoordeeld en afgewezen in gezien.json: preklinische review over hydrogels."),
    ('7578ef64cb', "Belastingprofiel crc-tare bewust leeg gelaten: geen abstract van een bron op de pagina noemt letterlijk opnameduur, verdoving, herstel of herhaalbaarheid (alle abstracts in data/bronnen/abstracts.json en het archief doorzocht). De EANM-richtlijn op Springer kon niet worden opgehaald (WebFetch geweigerd). Kandidaatbronnen voor een volgende ronde: Sato et al. (Radiology 2008, 'All patients were treated on an outpatient basis', gemengde populatie) en Kennedy et al. (MORE, abstract in de repo afgekapt bij de opnameduur)."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    (norm(SEID), {"geen": True}),
    (norm(DHIR), {"geen": True}),
    (norm(HICK), {"geen": True}),
    (norm(DEB), {"geen": True}),
    ('doi.org/10.1007/s00270-013-0579-1', {"geen": True}),
]:
    if u not in P['pubs']:
        v = dict(v); v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 6. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(SEID), ["tare", "conservatief"], "TARE plus best supportive care tegenover alleen best supportive care, gematchte paren (retrospectief)"),
    (norm(DHIR), ["tare", "hai"], "HAI-pompchemotherapie tegenover TARE, beide met systemische chemotherapie in de tweede lijn; retrospectief, multivariate correctie"),
    ('doi.org/10.1200/jco.2010.28.5643', ["tare+systemisch", "systemisch"], "Hendlisz et al.: 5-FU met of zonder radio-embolisatie bij chemorefractaire ziekte, gerandomiseerd (nagelopen)"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
