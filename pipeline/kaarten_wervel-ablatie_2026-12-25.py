#!/usr/bin/env python3
# Kaartenronde 2026-12-25 (zuinig), pagina wervel-ablatie (percutane ablatie ± cementoplastie bij wervelmetastasen).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
# Zet NIET 'bijgewerkt', nagelopen.json of status.json (dat doet de hoofdronde).
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - Levy et al., JVIR 2020 (10.1016/j.jvir.2020.07.014; data/archief/screening/2020.json): OPuS One, 100 patiënten,
#   87 thoracolumbaal, 97% cementoplastiek, ergste pijn 8.2 -> 3.5 na 6 mo (n = 22), 4 AEs, 30 sterfgevallen.
# - Tomasian et al., AJR 2021 (10.2214/ajr.20.23494; screening/2021.json): 266 tumoren, 166 patiënten, complicaties 3.0%,
#   majeur 0.4%, minor 2.6%, lokale controle 78.9%.
# - Zuo et al., Eur J Radiol 2025 (10.1016/j.ejrad.2025.112017; screening/2025.json): 69 patiënten (23 PVP, 46 MWA+PVP),
#   lokale controle 78.26% tegen 91.30% per patiënt, milde lekkage 64.80% tegen 22.30%.
# - Liu et al., Int J Hyperthermia 2023 (10.1080/02656736.2023.2241687; screening/2023.json): 58 patiënten (30 PVP, 28 MWA+PVP),
#   LTP 33.00% tegen 7.14% (p = 0.02), lekkage 40.00% tegen 7.14% (p = 0.03), pijn langer na 24 weken (p = 0.03).
# - Jain et al., Skeletal Radiol 2020 (10.1007/s00256-020-03473-1; screening/2020.json): 63 patiënten, geen verschil in pijn of opioïden.
# - Kowalchuk et al., Pract Radiat Oncol 2022 (10.1016/j.prro.2021.12.012; screening/2022.json): Markov-model; RFA
#   "more costly and less effective", EBRT favored in 66%, SF-SBRT ICER $92,833.
# - Hafiani et al., Neurochirurgie 2026 (10.1016/j.neuchi.2026.101884; data/bronnen/nieuw.json): overzichtsartikel.
# - Hu et al. 2022, Orgera et al. 2013, Shaik et al. 2025: abstracts in data/bronnen/abstracts.json; rijen gelijk aan
#   die op de pagina vertebroplastiek.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-25'
K = 'wervel-ablatie'
DOOR = 'kaartenronde ' + DATUM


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
    """Vervang een zinsdeel binnen een tekstveld (idempotent)."""
    t = obj.get(sleutel) or ''
    if nieuw_ in t:
        return True
    if oud in t:
        obj[sleutel] = t.replace(oud, nieuw_)
        return True
    print('NIET GEVONDEN:', sleutel, oud[:90])
    return False


def vervang_rij(taal, url, oud, nieuw_):
    for L in ('core', 'latest'):
        for r in taal[L]:
            if norm(r[2]) == norm(url):
                if nieuw_ in r[3]:
                    return True
                if oud in r[3]:
                    r[3] = r[3].replace(oud, nieuw_)
                    return True
    print('NIET GEVONDEN (rij):', url, oud[:60])
    return False


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    print('NIET GEVONDEN: groep', gid)
    return {'regels': [], 'vgl_sam': {}}


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']
wijz = []

# ---------- 1. Nieuwe publicaties ----------
LEVY = 'https://doi.org/10.1016/j.jvir.2020.07.014'
TOM = 'https://doi.org/10.2214/ajr.20.23494'
ZUO = 'https://doi.org/10.1016/j.ejrad.2025.112017'
LIU = 'https://doi.org/10.1080/02656736.2023.2241687'
JAIN = 'https://doi.org/10.1007/s00256-020-03473-1'
KOW = 'https://doi.org/10.1016/j.prro.2021.12.012'
HAF = 'https://doi.org/10.1016/j.neuchi.2026.101884'
HU = 'https://doi.org/10.1055/s-0042-1758121'
ORG = 'https://link.springer.com/article/10.1007/s00270-013-0624-0'
SHA = 'https://doi.org/10.3390/healthcare13233101'

T_LEVY = "Radiofrequency Ablation for the Palliative Treatment of Bone Metastases: Outcomes from the Multicenter OsteoCool Tumor Ablation Post-Market Study (OPuS One Study) in 100 Patients"
T_TOM = "Complications of Percutaneous Radiofrequency Ablation of Spinal Osseous Metastases: An 8-Year Single-Center Experience"
T_ZUO = "Clinical benefits of CT-guided microwave ablation combined with percutaneous vertebroplasty for spinal metastases: Local tumor control and a multivariate analysis of bone cement leakage"
T_LIU = "PVP with or without microwave ablation for the treatment of painful spinal metastases from NSCLC: a retrospective case-control study"
T_JAIN = "Comparison of post-operative pain scores and opioid use between kyphoplasty and radiofrequency ablation (RFA) systems combined with cement augmentation"
T_KOW = "Cost-Effectiveness of Treatment Strategies for Spinal Metastases"
T_HAF = "Spine interventional oncology: An illustrated review of minimally invasive techniques"

nieuw_core = [
    (
        [T_LEVY, "Journal of Vascular and Interventional Radiology · 2020", LEVY,
         "<b>Opzet:</b> prospectieve multicentrische postmarketstudie (OPuS One) bij 100 patiënten met pijnlijke botmetastasen, 87 in de thoracolumbale wervelkolom en 13 in bekken of sacrum, behandeld met radiofrequente ablatie en gevolgd tot 6 maanden; primair eindpunt was de verandering van de ergste pijnscore na 3 maanden. <b>Resultaten:</b> alle ablaties technisch geslaagd, bij 97% gevolgd door cementoplastiek; de ergste pijnscore daalde van 8,2 bij aanvang naar 3,5 na 6 maanden (22 patiënten met een meting na 6 maanden; p<0,0001 op alle meetmomenten), met verbetering van gemiddelde pijn, pijninterferentie en kwaliteit van leven. Vier bijwerkingen, waarvan 2 met opname voor pneumonie en respiratoire insufficiëntie; alle 30 sterfgevallen werden toegeschreven aan de onderliggende ziekte. <b>Betekenis:</b> grootste prospectieve multicentrische serie van RFA met cement op deze pagina. Eenarmige postmarketstudie van één apparaat (OsteoCool), en na 6 maanden nog 22 patiënten in de analyse.",
         202001, "Levy et al.", {"d": "prosp", "n": 100, "mc": 1, "cmp": 0, "t": "B"}],
        [T_LEVY, "Journal of Vascular and Interventional Radiology · 2020", LEVY,
         "<b>Design:</b> prospective multicentre post-market study (OPuS One) of 100 patients with painful bone metastases, 87 in the thoracolumbar spine and 13 in the pelvis or sacrum, treated with radiofrequency ablation and followed up to 6 months; the primary endpoint was the change in worst pain score at 3 months. <b>Results:</b> all ablations were technically successful, 97% followed by cementoplasty; the worst pain score fell from 8.2 at baseline to 3.5 at 6 months (22 patients assessed at 6 months; p<0.0001 at all visits), with improvement in average pain, pain interference and quality of life. Four adverse events, 2 of them leading to hospitalisation for pneumonia and respiratory failure; all 30 deaths were attributed to the underlying malignancy. <b>Significance:</b> the largest prospective multicentre series of RFA with cement on this page. Single-arm post-market study of one device (OsteoCool), with only 22 patients in the analysis at 6 months.",
         202001, "Levy et al.", {"d": "prosp", "n": 100, "mc": 1, "cmp": 0, "t": "B"}],
    ),
]
nieuw_latest = [
    (
        [T_TOM, "American Journal of Roentgenology · 2021", TOM,
         "<b>Opzet:</b> retrospectieve eencentrumstudie (2012 tot 2019) van radiofrequente ablatie met vertebrale augmentatie bij 266 wervelmetastasen in 166 opeenvolgende patiënten; complicaties ingedeeld volgens CTCAE. <b>Resultaten:</b> totale complicatiekans 3,0% (8 van 266), majeur 0,4% (1 van 266: veneus myeluminfarct met beenzwakte en mictie- en erectiestoornissen) en minor 2,6% (onder meer 4 keer voorbijgaande radiculaire pijn); lokale controle 78,9%; significante pijnverlichting op alle meetmomenten tot 6 maanden (p<0,001). <b>Betekenis:</b> grootste veiligheidsserie van RFA met cement op deze pagina, uit een expertisecentrum. De follow-up voor lokale controle staat niet in het abstract.",
         202101, "Tomasian et al.", {"d": "retro", "n": 166, "mc": 0, "cmp": 0, "t": "B"}],
        [T_TOM, "American Journal of Roentgenology · 2021", TOM,
         "<b>Design:</b> retrospective single-centre study (2012 to 2019) of radiofrequency ablation with vertebral augmentation of 266 spinal metastases in 166 consecutive patients; complications graded by CTCAE. <b>Results:</b> total complication rate 3.0% (8 of 266), major 0.4% (1 of 266: spinal cord venous infarct with leg weakness and urinary and erectile dysfunction) and minor 2.6% (including 4 cases of transient radicular pain); local control 78.9%; significant pain relief at all time points up to 6 months (p<0.001). <b>Significance:</b> the largest safety series of RFA with cement on this page, from an expert centre. Follow-up for local control is not given in the abstract.",
         202101, "Tomasian et al.", {"d": "retro", "n": 166, "mc": 0, "cmp": 0, "t": "B"}],
    ),
    (
        [T_ZUO, "European Journal of Radiology · 2025", ZUO,
         "<b>Opzet:</b> retrospectieve vergelijking (2019 tot 2022) bij 69 patiënten met 104 wervelmetastasen: vertebroplastiek alleen (23 patiënten, 37 wervels) tegenover microgolfablatie plus vertebroplastiek (46 patiënten, 67 wervels), zonder correctie voor verschillen tussen de groepen. <b>Resultaten:</b> technisch succes 100% in beide groepen; pijn en functie verbeterden in beide groepen, na 24 weken scoorde de combinatie beter (p<0,05). Lokale controle na 24 weken per patiënt 91,30% (42 van 46) tegen 78,26% (18 van 23); milde cementlekkage bij 22,30% tegen 64,80% van de wervels, met microgolfablatie als onafhankelijk beschermende factor (OR ongeveer 0,2). <b>Betekenis:</b> wijst op betere lokale controle en minder cementlekkage na het toevoegen van ablatie. Klein en niet gerandomiseerd; selectie kan het verschil verklaren.",
         202501, "Zuo et al.", {"d": "retro", "n": 69, "cmp": 1, "t": "C"}],
        [T_ZUO, "European Journal of Radiology · 2025", ZUO,
         "<b>Design:</b> retrospective comparison (2019 to 2022) of 69 patients with 104 spinal metastases: vertebroplasty alone (23 patients, 37 vertebrae) versus microwave ablation plus vertebroplasty (46 patients, 67 vertebrae), without adjustment for differences between groups. <b>Results:</b> technical success 100% in both groups; pain and function improved in both groups, at 24 weeks the combination scored better (p<0.05). Local control at 24 weeks per patient 91.30% (42 of 46) versus 78.26% (18 of 23); mild cement leakage in 22.30% versus 64.80% of vertebrae, with microwave ablation as an independent protective factor (OR about 0.2). <b>Significance:</b> points to better local control and less cement leakage when ablation is added. Small and non-randomised; selection may explain the difference.",
         202501, "Zuo et al.", {"d": "retro", "n": 69, "cmp": 1, "t": "C"}],
    ),
    (
        [T_LIU, "International Journal of Hyperthermia · 2023", LIU,
         "<b>Opzet:</b> retrospectieve case-controlstudie (2014 tot 2021) bij 58 patiënten met pijnlijke wervelmetastasen van niet-kleincellig longcarcinoom (VAS minimaal 5): vertebroplastiek alleen (30) tegenover microgolfablatie plus vertebroplastiek (28). <b>Resultaten:</b> technisch succes 100% in beide groepen; pijnverlichting gelijk tot 12 weken, na 24 weken langer aanhoudend na de combinatie (p=0,03). Lokale tumorprogressie 7,14% tegen 33,00% (p=0,02) en cementlekkage 7,14% tegen 40,00% (p=0,03), beide in het voordeel van de combinatie; in multivariate analyse waren een diameter van hoogstens 3,0 cm en de combinatie beschermend tegen lokale progressie. <b>Betekenis:</b> wijst op minder lokale progressie en lekkage na het toevoegen van ablatie. Klein en niet gerandomiseerd.",
         202301, "Liu et al.", {"d": "retro", "n": 58, "cmp": 1, "t": "B"}],
        [T_LIU, "International Journal of Hyperthermia · 2023", LIU,
         "<b>Design:</b> retrospective case-control study (2014 to 2021) of 58 patients with painful spinal metastases from non-small cell lung cancer (VAS at least 5): vertebroplasty alone (30) versus microwave ablation plus vertebroplasty (28). <b>Results:</b> technical success 100% in both groups; pain relief similar up to 12 weeks, more sustained at 24 weeks after the combination (p=0.03). Local tumour progression 7.14% versus 33.00% (p=0.02) and cement leakage 7.14% versus 40.00% (p=0.03), both favouring the combination; in multivariate analysis a diameter of at most 3.0 cm and the combination protected against local progression. <b>Significance:</b> points to less local progression and leakage when ablation is added. Small and non-randomised.",
         202301, "Liu et al.", {"d": "retro", "n": 58, "cmp": 1, "t": "B"}],
    ),
    (
        [T_JAIN, "Skeletal Radiology · 2020", JAIN,
         "<b>Opzet:</b> retrospectieve dossierstudie (2011 tot 2017) bij 63 patiënten met een metastatische wervelinzakking thoracolumbaal: kyfoplastiek alleen tegenover twee RFA-systemen (OsteoCool en SpineSTAR) met cementaugmentatie. <b>Resultaten:</b> geen significant verschil in pijnscore direct na de ingreep en na 7 tot 14 dagen tussen de twee RFA-systemen, en evenmin tussen elk RFA-systeem en kyfoplastiek alleen; geen verschil in opioïdgebruik na 1 maand. <b>Betekenis:</b> ongunstig voor de meerwaarde van ablatie: bij een pathologische inzakking gaf RFA bovenop cement op korte termijn geen extra pijnwinst. Klein en retrospectief, zonder lokale controle als eindpunt.",
         202001, "Jain et al.", {"d": "retro", "n": 63, "cmp": 1, "t": "C"}],
        [T_JAIN, "Skeletal Radiology · 2020", JAIN,
         "<b>Design:</b> retrospective chart review (2011 to 2017) of 63 patients with a metastatic thoracolumbar vertebral compression fracture: kyphoplasty alone versus two RFA systems (OsteoCool and SpineSTAR) with cement augmentation. <b>Results:</b> no significant difference in pain score immediately after the procedure and at 7 to 14 days between the two RFA systems, nor between each RFA system and kyphoplasty alone; no difference in opioid use at 1 month. <b>Significance:</b> unfavourable for the added value of ablation: in a pathological fracture, RFA on top of cement gave no extra short-term pain benefit. Small and retrospective, without local control as an endpoint.",
         202001, "Jain et al.", {"d": "retro", "n": 63, "cmp": 1, "t": "C"}],
    ),
    (
        [T_KOW, "Practical Radiation Oncology · 2022", KOW,
         "<b>Opzet:</b> kosteneffectiviteitsanalyse met een Markov-model, met parameters uit prospectieve trials en Amerikaanse Medicare-vergoedingen (2020), voor pijnlijke wervelmetastasen: conventionele radiotherapie (8 Gy in één fractie), SBRT (24 Gy in 2 fracties of in één fractie) en radiofrequente ablatie. <b>Resultaten:</b> RFA was in dit model een duurdere en minder effectieve strategie; conventionele radiotherapie had de voorkeur in 66% van de probabilistische iteraties; SBRT met 24 Gy in één fractie was kosteneffectief tegenover conventionele radiotherapie (92.833 dollar per gewonnen QALY). <b>Betekenis:</b> ongunstig voor ablatie op kosten, maar een model en geen studie die de behandelingen zelf vergelijkt; de uitkomst hangt af van de aangenomen effectiviteit van RFA en van Amerikaanse vergoedingen.",
         202201, "Kowalchuk et al.", None],
        [T_KOW, "Practical Radiation Oncology · 2022", KOW,
         "<b>Design:</b> cost-effectiveness analysis with a Markov model, using parameters from prospective trials and US Medicare reimbursement (2020), for painful spinal metastases: conventional radiotherapy (8 Gy in one fraction), SBRT (24 Gy in 2 fractions or in one fraction) and radiofrequency ablation. <b>Results:</b> RFA was a more costly and less effective strategy in this model; conventional radiotherapy was favoured in 66% of probabilistic iterations; single-fraction SBRT of 24 Gy was cost-effective versus conventional radiotherapy (92,833 dollars per QALY gained). <b>Significance:</b> unfavourable for ablation on cost, but a model and not a study that compares the treatments itself; the result depends on the assumed effectiveness of RFA and on US reimbursement.",
         202201, "Kowalchuk et al.", None],
    ),
    (
        [T_HAF, "Neurochirurgie · 2026", HAF,
         "<b>Opzet:</b> geïllustreerd overzichtsartikel over minimaal invasieve technieken in de interventionele oncologie van de wervelkolom: beeldgeleide biopsie, cementoplastiek op moeilijke niveaus, percutane fixatie, preoperatieve embolisatie, thermische ablatie en elektrochemotherapie. <b>Inhoud:</b> bespreekt per techniek indicaties, technische principes, veiligheidsstrategieën en beperkingen, met nadruk op de nabijheid van ruggenmerg, zenuwwortels en radiculomedullaire arteriën en op lastige situaties zoals cervicale cementoplastiek en epidurale uitbreiding. <b>Betekenis:</b> praktisch overzicht voor interventieradiologen en het MDO; geen eigen data.",
         202609, "Hafiani et al.", {"d": "review"}],
        [T_HAF, "Neurochirurgie · 2026", HAF,
         "<b>Design:</b> illustrated review of minimally invasive techniques in spine interventional oncology: image-guided biopsy, cementoplasty at complex levels, percutaneous fixation, preoperative embolisation, thermal ablation and electrochemotherapy. <b>Content:</b> covers indications, technical principles, safety strategies and limitations per technique, with emphasis on the proximity of the spinal cord, nerve roots and radiculomedullary arteries and on challenging scenarios such as cervical cementoplasty and epidural extension. <b>Significance:</b> practical overview for interventional radiologists and the tumour board; no original data.",
         202609, "Hafiani et al.", {"d": "review"}],
    ),
]

# Hu, Orgera en Shaik: zelfde rijen als op de pagina vertebroplastiek (abstracts geverifieerd in data/bronnen/abstracts.json)
vp = d['cards']['vertebroplastiek']
for url in (HU, ORG, SHA):
    paar = []
    for taal in ('nl', 'en'):
        rij = None
        for L in ('core', 'latest'):
            for r in vp[taal][L]:
                if norm(r[2]) == norm(url):
                    rij = json.loads(json.dumps(r))
        paar.append(rij)
    if paar[0] and paar[1]:
        nieuw_latest.append(tuple(paar))
    else:
        print('NIET GEVONDEN: rij op vertebroplastiek', url)

# Overal binnen de wervel-ablatie-pagina: Orgera-tijdschrift voluit
for rn, re_ in nieuw_latest:
    for r in (rn, re_):
        if r[1] == 'Cardiovasc Intervent Radiol · 2013':
            r[1] = 'CardioVascular and Interventional Radiology · 2013'


def voeg_toe(lijst, sleutel):
    for rn, re_ in lijst:
        bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
        if norm(rn[2]) not in bestaand:
            nl[sleutel].append(rn)
            en[sleutel].append(re_)
            wijz.append('opgenomen ' + rn[2])


voeg_toe(nieuw_core, 'core')
voeg_toe(nieuw_latest, 'latest')

# Samenvatting Wang et al. 2022: morfinegetallen (178,5; 43,9; 24 weken) en 'zonder zenuwletsel' staan niet in het
# abstract (taak 59dd4403b5); 'radioresistente' evenmin.
W = 'https://link.springer.com/article/10.1186/s12891-022-05999-y'
vervang_rij(nl, W, ' en het morfinegebruik van 178,5 naar 43,9 mg na 24 weken', ', met een significante daling van het dagelijkse morfinegebruik')
vervang_rij(nl, W, 'met asymptomatische cementlekkage in 27,8% en zonder zenuwletsel', 'met asymptomatische cementlekkage in 27,8% (32 van 115 laesies)')
vervang_rij(nl, W, 'een veilige en effectieve optie voor radioresistente, na bestraling recidiverende wervelmetastasen', 'een veilige en effectieve optie voor na bestraling recidiverende wervelmetastasen')
vervang_rij(en, W, ' and morphine use from 178.5 to 43.9 mg at 24 weeks', ', with a significant fall in daily morphine use')
vervang_rij(en, W, 'with asymptomatic cement leakage in 27.8% and no nerve injury', 'with asymptomatic cement leakage in 27.8% (32 of 115 lesions)')
vervang_rij(en, W, 'a safe and effective option for radioresistant, post-radiotherapy recurrent spinal metastases', 'a safe and effective option for spinal metastases recurring after radiotherapy')

# Samenvatting Kotecha et al. 2026: niet meer 'de enige gerandomiseerde trial op deze pagina'
KOT = 'https://doi.org/10.1093/neuonc/noaf231'
vervang_rij(nl, KOT, 'de enige gerandomiseerde trial op deze pagina vond', 'de enige gerandomiseerde trial op deze pagina naar ablatie bovenop radiotherapie vond')
vervang_rij(en, KOT, 'the only randomised trial on this page found', 'the only randomised trial on this page of ablation on top of radiotherapy found')

# ---------- 2. Tekstwijzigingen (zes) ----------
# (1) bl: 'de enige gerandomiseerde trial' klopt niet meer nu Hu 2022 en Orgera 2013 op de pagina staan
vervang_in(nl, 'bl',
           "De enige gerandomiseerde trial vond echter geen betere pijncontrole na 3 maanden wanneer RFA met cement aan conventionele radiotherapie werd toegevoegd (Kotecha et al., Neuro-Oncology 2026).",
           "Gerandomiseerde trials laten weinig extra pijnwinst zien. RFA met cement bovenop conventionele radiotherapie gaf na 3 maanden geen betere pijncontrole (Kotecha et al., Neuro-Oncology 2026). Ablatie toegevoegd aan cement gaf in twee kleine trials hooguit een half punt lagere pijnscore (Hu et al., J Neurol Surg A 2022; Orgera et al., Cardiovasc Intervent Radiol 2013).")
vervang_in(en, 'bl',
           "The only randomised trial, however, found no better pain control at 3 months when RFA with cement was added to conventional radiotherapy (Kotecha et al., Neuro-Oncology 2026).",
           "Randomised trials show little extra pain benefit. RFA with cement on top of conventional radiotherapy gave no better pain control at 3 months (Kotecha et al., Neuro-Oncology 2026). Ablation added to cement gave at most a half-point lower pain score in two small trials (Hu et al., J Neurol Surg A 2022; Orgera et al., Cardiovasc Intervent Radiol 2013).")

# (2) grade
vervang_veld(nl, 'grade',
             "Bewijs: meta-analyses van overwegend retrospectieve series en eenarmige prospectieve studies; één kleine gerandomiseerde fase 2-trial, ablatie met cement bovenop radiotherapie, zonder winst voor pijn; geen gerandomiseerde vergelijking met radiotherapie alleen, SBRT of chirurgie",
             "Bewijs: meta-analyses van overwegend retrospectieve series en eenarmige prospectieve studies; drie kleine gerandomiseerde trials, ablatie met cement bovenop radiotherapie of ablatie toegevoegd aan cement, met weinig of geen extra pijnwinst; geen gerandomiseerde vergelijking met radiotherapie alleen, SBRT of chirurgie")
vervang_veld(en, 'grade',
             "Evidence: meta-analyses of mostly retrospective series and single-arm prospective studies; one small randomised phase 2 trial, ablation with cement on top of radiotherapy, without benefit for pain; no randomised comparison with radiotherapy alone, SBRT or surgery",
             "Evidence: meta-analyses of mostly retrospective series and single-arm prospective studies; three small randomised trials, ablation with cement on top of radiotherapy or ablation added to cement, with little or no extra pain benefit; no randomised comparison with radiotherapy alone, SBRT or surgery")

# (3) res_noot
vervang_in(nl, 'res_noot', "De enige gerandomiseerde trial is klein en onderzocht ablatie bovenop radiotherapie, niet in plaats ervan.",
           "De drie gerandomiseerde trials zijn klein en onderzochten ablatie bovenop radiotherapie of cement, niet in plaats van radiotherapie.")
vervang_in(en, 'res_noot', "The only randomised trial is small and studied ablation on top of radiotherapy, not instead of it.",
           "The three randomised trials are small and studied ablation on top of radiotherapy or cement, not instead of radiotherapy.")

# (4) nieuwe vergelijking ablatie toegevoegd aan cement (sleutel zoals de site hem afleidt: cement+ablatie|cement)
PAAR = 'cement+ablatie|cement'
SAM_NL = {
    "k": "Ablatie toegevoegd aan cement gaf in twee kleine gerandomiseerde trials weinig of geen extra pijnwinst; niet-gerandomiseerde studies wijzen op minder lokale progressie en minder cementlekkage.",
    "f": "Pijnscore na microwave plus vertebroplastiek op 6 en 12 maanden een half punt lager (2,7 tegen 3,2 en 3,5 tegen 4,0; 67 patiënten, gerandomiseerd; Hu et al., J Neurol Surg A 2022); geen verschil na 6 weken bij multipel myeloom (VAS 2,0 tegen 2,3; 36 patiënten, gerandomiseerd; Orgera et al., Cardiovasc Intervent Radiol 2013). Ook een gematchte databasestudie (703 patiënten; Shaik et al., Healthcare 2025) en een vergelijking met kyfoplastiek (63 patiënten; Jain et al., Skeletal Radiol 2020) vonden geen extra pijnwinst.",
    "l": "Lokale tumorprogressie 7,14% tegen 33,00% (p=0,02; 58 patiënten; Liu et al., Int J Hyperthermia 2023) en lokale controle na 24 weken 91,30% tegen 78,26% (69 patiënten; Zuo et al., Eur J Radiol 2025), beide niet gerandomiseerd; in de gematchte databasestudie geen verschil in tumorrecidief (RR 0,989; Shaik et al., Healthcare 2025).",
    "b": "Minder cementlekkage na toevoegen van microwave: 7,14% tegen 40,00% (Liu et al., Int J Hyperthermia 2023) en 22,30% tegen 64,80% van de wervels (Zuo et al., Eur J Radiol 2025); de gerandomiseerde pilotstudie vond geen verschil in lekkage. Behandelkosten met microwave ruim 65% hoger (China; Hu et al., J Neurol Surg A 2022).",
    "n": "De twee trials zijn klein (67 en 36 patiënten) en meten vooral pijn; de gunstige uitkomsten voor lokale controle en lekkage komen uit kleine retrospectieve, ongecorrigeerde vergelijkingen, waarin selectie het verschil kan verklaren."
}
SAM_EN = {
    "k": "Ablation added to cement gave little or no extra pain benefit in two small randomised trials; non-randomised studies point to less local progression and less cement leakage.",
    "f": "Pain score after microwave plus vertebroplasty half a point lower at 6 and 12 months (2.7 versus 3.2 and 3.5 versus 4.0; 67 patients, randomised; Hu et al., J Neurol Surg A 2022); no difference at 6 weeks in multiple myeloma (VAS 2.0 versus 2.3; 36 patients, randomised; Orgera et al., Cardiovasc Intervent Radiol 2013). A matched database study (703 patients; Shaik et al., Healthcare 2025) and a comparison with kyphoplasty (63 patients; Jain et al., Skeletal Radiol 2020) also found no extra pain benefit.",
    "l": "Local tumour progression 7.14% versus 33.00% (p=0.02; 58 patients; Liu et al., Int J Hyperthermia 2023) and local control at 24 weeks 91.30% versus 78.26% (69 patients; Zuo et al., Eur J Radiol 2025), both non-randomised; in the matched database study no difference in tumour recurrence (RR 0.989; Shaik et al., Healthcare 2025).",
    "b": "Less cement leakage when microwave was added: 7.14% versus 40.00% (Liu et al., Int J Hyperthermia 2023) and 22.30% versus 64.80% of vertebrae (Zuo et al., Eur J Radiol 2025); the randomised pilot study found no difference in leakage. Treatment costs with microwave more than 65% higher (China; Hu et al., J Neurol Surg A 2022).",
    "n": "The two trials are small (67 and 36 patients) and mainly measure pain; the favourable results for local control and leakage come from small retrospective, unadjusted comparisons in which selection may explain the difference."
}
for taal, sam in ((nl, SAM_NL), (en, SAM_EN)):
    vs = groep(taal, 'pijn').setdefault('vgl_sam', {})
    if PAAR not in vs:
        vs[PAAR] = sam
        wijz.append('vgl_sam ' + PAAR)

VGL_RES = {
    norm(HU): ("Pijnscore op 6 en 12 maanden 2,7 tegen 3,2 en 3,5 tegen 4,0 na microwave plus vertebroplastiek tegen vertebroplastiek alleen (p<0,01); tot 3 maanden geen verschil; lekkage gelijk, kosten hoger.",
               "Pain score at 6 and 12 months 2.7 versus 3.2 and 3.5 versus 4.0 after microwave plus vertebroplasty versus vertebroplasty alone (p<0.01); no difference up to 3 months; leakage similar, costs higher."),
    norm(ORG): ("Geen verschil in pijn: VAS na 6 weken 2,0 met RFA plus vertebroplastiek tegen 2,3 met vertebroplastiek alleen; technisch succes 100% in beide groepen.",
                "No difference in pain: VAS at 6 weeks 2.0 with RFA plus vertebroplasty versus 2.3 with vertebroplasty alone; technical success 100% in both groups."),
    norm(SHA): ("Na matching geen verschil in sterfte na 1 jaar (RR 1,021), tumorrecidief (RR 0,989), neurologische complicaties (RR 1,052) of opioïdgebruik (RR 0,986).",
                "After matching no difference in 1-year mortality (RR 1.021), tumour recurrence (RR 0.989), neurological complications (RR 1.052) or opioid use (RR 0.986)."),
    norm(LIU): ("Lokale tumorprogressie <span class=\"irplus\">7,14% tegen 33,00%</span> (p=0,02) en cementlekkage 7,14% tegen 40,00% (p=0,03) na microwave plus vertebroplastiek; pijn gelijk tot 12 weken.",
                "Local tumour progression <span class=\"irplus\">7.14% versus 33.00%</span> (p=0.02) and cement leakage 7.14% versus 40.00% (p=0.03) after microwave plus vertebroplasty; pain similar up to 12 weeks."),
    norm(ZUO): ("Lokale controle na 24 weken 91,30% tegen 78,26% per patiënt en milde cementlekkage 22,30% tegen 64,80% per wervel na microwave plus vertebroplastiek; ongecorrigeerd.",
                "Local control at 24 weeks 91.30% versus 78.26% per patient and mild cement leakage 22.30% versus 64.80% per vertebra after microwave plus vertebroplasty; unadjusted."),
    norm(JAIN): ("Geen verschil in pijnscore na 7 tot 14 dagen of in opioïdgebruik na 1 maand tussen RFA met cement (twee systemen) en kyfoplastiek alleen.",
                 "No difference in pain score at 7 to 14 days or in opioid use at 1 month between RFA with cement (two systems) and kyphoplasty alone."),
}
for k, (tn, te) in VGL_RES.items():
    nl['vgl_res'].setdefault(k, tn)
    en['vgl_res'].setdefault(k, te)
    for taal in (nl, en):
        taal['vgl_pop'].setdefault(k, 'pijn')

# (5) res_groepen pijn: Bagla-regel aangevuld met OPuS One (Levy et al. 2020)
vervang_lijst(groep(nl, 'pijn')['regels'],
              {"m": "Pijnscore na RFA, prospectief multicentrisch", "g": "5,9 → 2,1", "b": "50 patiënten in 8 Amerikaanse centra, cement bij 96% van de niveaus (Bagla et al., Cardiovasc Intervent Radiol 2016)"},
              {"m": "Pijnscore na RFA, prospectief multicentrisch", "g": "5,9 → 2,1", "b": "50 patiënten in 8 Amerikaanse centra, cement bij 96% van de niveaus (Bagla et al., Cardiovasc Intervent Radiol 2016); ergste pijn van 8,2 naar 3,5 na 6 maanden bij 100 patiënten, van wie 22 met een meting na 6 maanden (Levy et al., J Vasc Interv Radiol 2020)"})
vervang_lijst(groep(en, 'pijn')['regels'],
              {"m": "Pain score after RFA, prospective multicentre", "g": "5.9 → 2.1", "b": "50 patients at 8 US centres, cement at 96% of levels (Bagla et al., Cardiovasc Intervent Radiol 2016)"},
              {"m": "Pain score after RFA, prospective multicentre", "g": "5.9 → 2.1", "b": "50 patients at 8 US centres, cement at 96% of levels (Bagla et al., Cardiovasc Intervent Radiol 2016); worst pain from 8.2 to 3.5 at 6 months in 100 patients, 22 of whom were assessed at 6 months (Levy et al., J Vasc Interv Radiol 2020)"})

# (6) res_groepen alg: complicaties na RFA met cement, met de grootste veiligheidsserie (Tomasian et al. 2021)
vervang_lijst(groep(nl, 'alg')['regels'],
              {"m": "Complicaties na RFA met cement", "g": "1%", "b": "Gepoold, vooral voorbijgaande radiculaire pijn en asymptomatische cementlekkage (Chen et al., N Am Spine Soc J 2024)"},
              {"m": "Complicaties na RFA met cement", "g": "1% tot 3,0%", "b": "Gepoold 1%, vooral voorbijgaande radiculaire pijn en asymptomatische cementlekkage (Chen et al., N Am Spine Soc J 2024); 3,0% en majeur 0,4% bij 266 tumoren in één centrum (Tomasian et al., AJR 2021)"})
vervang_lijst(groep(en, 'alg')['regels'],
              {"m": "Complications after RFA with cement", "g": "1%", "b": "Pooled, mainly transient radicular pain and asymptomatic cement leakage (Chen et al., N Am Spine Soc J 2024)"},
              {"m": "Complications after RFA with cement", "g": "1% to 3.0%", "b": "Pooled 1%, mainly transient radicular pain and asymptomatic cement leakage (Chen et al., N Am Spine Soc J 2024); 3.0% and major 0.4% in 266 tumours at a single centre (Tomasian et al., AJR 2021)"})

schrijf('content.json', d)

# ---------- 3. vergelijkingen-correcties.json ----------
VC = laad('pipeline/vergelijkingen-correcties.json')
for url, vs, reden in [
    (ZUO, ["cement+mwa", "cement"], "microgolfablatie plus vertebroplastiek tegen vertebroplastiek alleen, retrospectief ongecorrigeerd"),
    (LIU, ["cement+mwa", "cement"], "microgolfablatie plus vertebroplastiek tegen vertebroplastiek alleen bij NSCLC, retrospectief case-control"),
    (JAIN, ["cement+rfa", "cement"], "twee RFA-systemen met cement tegen kyfoplastiek alleen, retrospectief"),
    (LEVY, [], "eenarmig prospectief multicentrisch register (OPuS One)"),
    (TOM, [], "eenarmige veiligheidsserie RFA met augmentatie"),
    (KOW, [], "kosteneffectiviteitsmodel, geen studie die de behandelingen zelf vergelijkt"),
    (HAF, [], "overzichtsartikel"),
]:
    k = norm(url)
    if k not in VC['pubs']:
        VC['pubs'][k] = {"vs": vs, "reden": reden, "door": DOOR}
schrijf('pipeline/vergelijkingen-correcties.json', VC)

# ---------- 4. populatie-correcties.json ----------
PC = laad('pipeline/populatie-correcties.json')
for url, bewijs in [
    (LEVY, "One hundred patients (mean age, 64.6 y) underwent RF ablation for metastatic bone disease"),
    (TOM, "radiofrequency ablation combined with vertebral augmentation performed on 266 tumors in 166 consecutive patients"),
    (ZUO, "A retrospective analysis was conducted on 69 patients with 104 vertebral metastases"),
    (LIU, "58 NSCLC patients with refractory painful spinal metastases (visual analog scale score ≥ 5)"),
    (JAIN, "Inclusion criteria for this study comprised patients greater than 18 years old having metastatic vertebral compression fracture involving the thoracolumbar spine"),
    (KOW, "A Markov state transition model was constructed. Key model parameters were derived from prospective clinical trial data."),
]:
    k = norm(url)
    if k not in PC['pubs']:
        PC['pubs'][k] = {"geen": True, "bewijs": [bewijs], "door": "ronde " + DATUM}
schrijf('pipeline/populatie-correcties.json', PC)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['verdoving'].get('waarde'):
    bk['verdoving'] = {"waarde": "narcose",
                       "toelichting": "\"with the patient under general anesthesia\" bij 69 patiënten (Khan et al., AJNR 2018); de andere bronnen op de pagina noemen de verdoving niet in het abstract.",
                       "bron": "https://www.ajnr.org/content/39/7/1376"}
schrijf('pipeline/belasting.json', B)

# ---------- 6. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}


def gz(doi, pmid, titel, kaart, besluit, reden, bron):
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


NIEUW = [
    ('10.1016/j.neuchi.2026.101884', '42785703', 'Spine interventional oncology: An illustrated review of minimally invasive techniques.', K, 'opgenomen', 'recent overzichtsartikel (Frankrijk) over IR-technieken in de wervelkolom, citeert 10 publicaties van de site; latest als overzicht, geen getallen op de pagina'),
    ('10.1186/s12891-026-09630-2', '41731426', 'Evaluation of the therapeutic efficacy of precise microwave ablation combined with spinal tumor separation surgery for managing spinal metastases.', K, 'afgewezen', 'buiten IR: intraoperatieve microwave tijdens open separatiechirurgie (34 tegen 49), retrospectief ongecorrigeerd; minder bloedverlies (957 tegen 1483 ml), complicaties gelijk'),
    ('10.1007/s00586-026-09842-z', '41746345', 'Finite element validation and short-term clinical outcomes of robot-assisted percutaneous microwave ablation plus cement augmentation and sacroiliac screw fixation for upper sacral (S1–S2) metastases', K, 'wacht_op_index', 'abstract ontbreekt'),
    ('10.13107/jocr.2026.v16.i12.8570', '43144037', 'Changing Gears in Spine Surgery: From Open and Minimally Invasive to Navigation, Endoscopy and Robotic Fusion (AI Aided ROeLIF)- The Imperative to Adapt.', None, 'afgewezen', 'buiten IR: narratief overzicht wervelkolomchirurgie, geen oncologie'),
    ('10.1016/j.inpm.2026.100830', '42999649', 'Concurrent basivertebral nerve radiofrequency ablation and vertebral augmentation as part of a multimodal palliative plan for pathological vertebral compression fracture from spine tumor: A case series of three patients.', K, 'afgewezen', 'case report: serie van 3 patiënten'),
    ('10.1007/s00402-026-06359-4', '42283904', 'Extravertebral temperature exposure during spinal radiofrequency ablation: an experimental surrogate assessment of neural injury risk.', K, 'afgewezen', 'kadaverstudie (in vitro, 4 lumbale wervelkolommen), geen patiëntuitkomsten'),
    ('10.1007/s10238-026-02129-z', '41973089', 'Exploring the applicability, combined strategies, and challenges of ablation in hematology based on its characteristics and immunomodulatory mechanisms.', None, 'afgewezen', 'zwak bewijs: narratief overzicht ablatie bij hematologische ziekten, niet wervelspecifiek'),
    ('10.1016/j.radonc.2026.111867', '43068712', 'Beyond CBCT: real-time motion management in spine and non-spine bone SBRT using stereoscopic X-rays and surface guidance.', None, 'afgewezen', 'buiten IR: positioneringstechniek bij SBRT'),
    ('10.1007/s40615-026-03179-5', '42766106', 'Racial and Insurance Disparities in Percutaneous Vertebral Augmentation and Postoperative Healthcare Utilization for Osteoporotic Vertebral Fractures: A National Inpatient Sample Analysis.', None, 'afgewezen', 'geen oncologie: osteoporotische fracturen, patiënten met kanker uitgesloten'),
    ('10.3390/jcm15218400', '43030543', 'Perioperative Dynamics of Tumor Cells into the Circulatory System During Vertebral Cement Augmentation in Metastatic Spinal Disease-A Prospective Pilot Study.', 'vertebroplastiek', 'afgewezen', 'zwak bewijs: pilot bij 11 patiënten, circulerende tumorcel-mRNA als surrogaat, hypothesevormend'),
    ('10.13107/jocr.2026.v16.i09.8064', '42713395', 'Combined Ultrasound- and Fluoroscopy-guided Percutaneous Cementoplasty and Ablation for a C2 Pathologic Fracture: A Case Report.', K, 'afgewezen', 'case report'),
]
NT = {(x.get('doi') or '').lower(): x.get('titel') for x in laad('data/bronnen/nieuw.json')['items']}
for doi, pmid, titel, kaart, besluit, reden in NIEUW:
    gz(doi, pmid, NT.get(doi.lower()) or titel, kaart, besluit, reden, 'nieuw')

KAND = [
    ('10.3174/ajnr.a4521', None, 'Spine Cryoablation: Pain Palliation and Local Tumor Control for Vertebral Metastases', K, 'wacht_op_index', 'abstract ontbreekt in de bestanden (retrospectieve serie spinale cryoablatie, 7 koppelingen)'),
    ('10.1007/s11060-015-1813-2', None, 'Radiofrequency ablation and vertebral augmentation for palliation of painful spinal metastases', K, 'wacht_op_index', 'abstract ontbreekt in de bestanden (8 koppelingen)'),
    ('10.1016/j.jvir.2014.06.007', None, 'Microwave Thermal Ablation of Spinal Metastatic Bone Tumors', K, 'wacht_op_index', 'abstract ontbreekt in de bestanden (retrospectieve serie, 17 patiënten volgens screening)'),
    ('10.1007/s00270-015-1151-y', None, 'Combined Microwave Ablation and Cementoplasty in Patients with Painful Bone Metastases at High Risk of Fracture', K, 'wacht_op_index', 'abstract ontbreekt in de bestanden'),
    ('10.1016/j.jvir.2010.04.007', None, 'Microwave Tumor Ablation: Mechanism of Action, Clinical Results, and Devices', None, 'afgewezen', 'zwak bewijs: algemeen overzicht microwave-techniek (2010), niet wervelspecifiek'),
    ('10.2214/ajr.17.18205', None, 'Percutaneous Thermal Ablation of Spinal Metastases: Recent Advances and Review', K, 'afgewezen', 'overzichtsartikel uit 2017 zonder eigen data; recenter overzicht (Hafiani et al., Neurochirurgie 2026) opgenomen'),
]
for doi, pmid, titel, kaart, besluit, reden in KAND:
    gz(doi, pmid, titel, kaart, besluit, reden, 'kandidaten')

ARCHIEF = [
    ('10.1016/j.jvir.2020.07.014', '33129427', T_LEVY + '.', K, 'opgenomen', 'prospectief multicentrisch (OPuS One, 100 patiënten, 87 wervelkolom): ergste pijn 8,2 naar 3,5 na 6 maanden (n=22 op dat moment); core en res_groepen pijn'),
    ('10.2214/ajr.20.23494', '33787296', T_TOM + '.', K, 'opgenomen', 'grootste veiligheidsserie RFA met augmentatie (266 tumoren, 166 patiënten): complicaties 3,0%, majeur 0,4%, lokale controle 78,9%; latest en res_groepen veiligheid'),
    ('10.1016/j.ejrad.2025.112017', '40054036', T_ZUO + '.', K, 'opgenomen', 'vergelijking MWA plus vertebroplastiek tegen vertebroplastiek (46 tegen 23), ongecorrigeerd: lokale controle 91,30% tegen 78,26%, lekkage 22,30% tegen 64,80%; latest, vgl_res en nieuwe vgl_sam cement+ablatie|cement'),
    ('10.1080/02656736.2023.2241687', '37536672', T_LIU + '.', K, 'opgenomen', 'case-control MWA plus vertebroplastiek tegen vertebroplastiek bij NSCLC (28 tegen 30; screening noemde n=30): LTP 7,14% tegen 33,00% (p=0,02), lekkage 7,14% tegen 40,00%; latest, vgl_res en vgl_sam'),
    ('10.1007/s00256-020-03473-1', '32506225', T_JAIN + '.', K, 'opgenomen', 'ongunstig voor de meerwaarde van ablatie: RFA met cement tegen kyfoplastiek alleen (63) zonder verschil in pijn of opioïden; latest, vgl_res en vgl_sam'),
    ('10.1016/j.prro.2021.12.012', '35045365', T_KOW + '.', K, 'opgenomen', 'kosteneffectiviteitsmodel (Medicare): RFA duurder en minder effectief dan radiotherapie, EBRT favoriet in 66%; ongunstig voor ablatie op kosten; latest zonder bewijsscore (model)'),
    ('10.3174/ajnr.a7415', '35115308', 'Percutaneous CT-Guided Microwave Ablation Combined with Vertebral Augmentation for Treatment of Painful Spinal Metastases.', K, 'gezien_archief', 'staat al op de pagina (ajnr.org/content/43/3/501, Chen et al. 2022)'),
    ('10.3174/ajnr.a5680', '29794238', 'Efficacy and Safety of Percutaneous Microwave Ablation and Cementoplasty in the Treatment of Painful Spinal Metastases and Myeloma.', K, 'gezien_archief', 'staat al op de pagina (ajnr.org/content/39/7/1376, Khan et al. 2018)'),
    ('10.3174/ajnr.a4595', '26635286', 'Radiographic Local Control of Spinal Metastases with Percutaneous Radiofrequency Ablation and Vertebral Augmentation.', K, 'gezien_archief', 'retrospectief, 55 tumoren: lokale controle 89%, 74% en 70% na 3, 6 en 12 maanden; zelfde centrum als Tomasian 2021 (266 tumoren, 78,9%), dat is opgenomen'),
    ('10.1177/1049909118819460', '30541334', 'Radiofrequency Ablation and Radiation Therapy Improve Local Control in Spinal Metastases Compared to Radiofrequency Ablation Alone.', K, 'gezien_archief', 'retrospectief en klein (26 patiënten): lokaal falen 1 van 11 met RFA plus radiotherapie tegen 8 van 17 met RFA alleen (p=0,049), ongelijke histologie; te klein voor de pagina, signalering voor een vergelijking ablatie plus radiotherapie'),
    ('10.1016/j.ejrad.2019.108650', '31525680', 'Thermal-ablation of vertebral metastases prevents adverse events in patients with differentiated thyroid carcinoma.', K, 'gezien_archief', 'klein (28 patiënten, 41 metastasen): lokale controle 75,6% na 24 maanden, vertebrale events 7,3% tegen 36,8% bij onbehandelde nieuwe metastasen; interne, ongecorrigeerde vergelijking'),
    ('10.3171/2019.11.spine19808', '31952035', 'MRI-guided cryoablation for metastatic spine disease: intermediate-term clinical outcomes in 14 consecutive patients.', K, 'gezien_archief', 'klein (14 patiënten), MRI-geleide cryoablatie, geen complicaties'),
    ('10.1016/j.jvir.2021.03.523', '33771712', 'Computed Tomography‒Guided Microwave Ablation Combined with Osteoplasty for the Treatment of Bone Metastases: A Multicenter Clinical Study.', K, 'gezien_archief', 'retrospectief multicentrisch (147, 69,4% wervelkolom): VAS 6,4 naar 1,9 na 24 weken, majeur 4 van 147, lekkage 32,8%; zelfde boodschap als de microwave-series op de pagina'),
    ('10.1007/s00586-021-06858-5', '33961090', 'Radiofrequency ablation and balloon kyphoplasty for palliation of painful spinal metastases.', K, 'gezien_archief', 'retrospectief, 60 patiënten: VAS 7,2 naar 2,7; geen nieuwe boodschap naast Chen 2024'),
    ('10.1007/s00256-021-03788-7', '34247255', 'The combination of radiofrequency ablation and vertebroplasty shows advantages over single vertebroplasty in treating vertebral neoplastic lesions.', K, 'gezien_archief', 'klein (15 tegen 20) en het abstract mist de getallen per arm'),
    ('10.3174/ajnr.a7587', '35863777', 'Percutaneous Sacroplasty with or without Radiofrequency Ablation for Treatment of Painful Sacral Metastases.', K, 'gezien_archief', 'retrospectief (51 tegen 75), sacrum; het abstract mist de getallen per arm (alleen een afgekapte p-waarde)'),
    ('10.1148/rycan.240122', '40377420', 'Safety, Efficacy, and Adjacent-level Fracture Risk Following Vertebral Augmentation and Radiofrequency Ablation for the Treatment of Spine Metastases in Patients with Cancer.', K, 'gezien_archief', 'retrospectief (335 patiënten, 638 niveaus) augmentatie met of zonder RFA: pijnwinst 81%, complicaties graad 3 of hoger 0,6%; uitkomsten niet per arm in het abstract'),
    ('10.3390/jcm14092908', '40363941', 'Retrospective Analysis of Cement Extravasation Rates in Vertebroplasty, Kyphoplasty, and Bone Tumor Radiofrequency Ablation.', K, 'gezien_archief', 'ongunstig voor RFA: kyfoplastiek minder cementlekkage dan RFA met cement (OR 0,57); gemengde populatie met osteoporotische fracturen en RFA alleen bij tumor, dus sterk gestoord door indicatie'),
    ('10.1111/papr.70182', '42366910', 'Retrospective Assessment of Adjacent Fracture Risks in Vertebroplasty, Kyphoplasty, and Bone-Tumor Radiofrequency Ablation.', K, 'gezien_archief', 'gunstig voor RFA: minder aangrenzende fracturen dan kyfoplastiek (HR 0,54) en vertebroplastiek (HR 0,40); zelfde gemengde populatie en zelfde gestoorde vergelijking als Sheen 2025'),
    ('10.4103/jcrt.jcrt_1074_23', '38687923', 'Microwave ablation combined with percutaneous vertebroplasty for treating painful non-small cell lung cancer with spinal metastases under real-time temperature monitoring.', K, 'gezien_archief', 'retrospectief (71 patiënten): VAS 6,6 naar 1,3, lekkage 46,8%; zelfde boodschap als Wang 2022 op de pagina'),
    ('10.2147/jpr.s463266', '39224145', 'CT-Guided Microwave Ablation with Vertebral Augmentation for Spinal Metastases with Posterior Wall Defects.', K, 'gezien_archief', 'retrospectief (67 patiënten met defect in de achterwand): VAS 6,85 naar 1,71, voorbijgaand zenuwletsel bij 2; subgroep, geen nieuwe boodschap'),
    ('10.36076/ppj.2014/17/315', None, 'Treatment of Metastatic Spinal Lesions with a Navigational Bipolar Radiofrequency Ablation Device: A Multicenter Retrospective Study', K, 'gezien_archief', 'retrospectief multicentrisch (92 patiënten) zonder getallen voor pijn in het abstract; Bagla 2016 en Levy 2020 (prospectief) op de pagina'),
    ('10.36076/ppj.2015/18/573', None, 'Combined Ablation and Radiation Therapy of Spinal Metastases: A Novel Multimodality Treatment Approach', K, 'gezien_archief', 'retrospectief en klein (21 patiënten), ablatie gelijktijdig met radiotherapie, geen vergelijkingsarm'),
    ('10.1016/j.jvir.2007.09.016', '18295703', 'Radiofrequency ablation in combination with osteoplasty in the treatment of painful metastatic bone disease.', K, 'gezien_archief', 'historisch (2008) en klein (22 patiënten, gemengde botlocaties): VAS 8,5 naar 3,5 na 3 maanden'),
    ('10.1093/jjco/hyy090', '29931084', 'Palliative pain relief and safety of percutaneous radiofrequency ablation combined with cement injection for bone metastasis.', K, 'afgewezen', 'zwak bewijs: 16 patiënten, gemengde botlocaties'),
    ('10.1007/s00586-015-4057-0', '26206290', 'Comparison of the effect of two different bone-targeted radiofrequency ablation (RFA) systems alone and in combination with percutaneous vertebroplasty (PVP) on the biomechanical stability of the metastatic spine.', K, 'afgewezen', 'biomechanische laboratoriumstudie (gesimuleerde metastasen), geen patiëntuitkomsten'),
    ('10.1016/j.jvir.2014.12.061', None, 'Multicenter prospective clinical series evaluating targeted-radiofrequency ablation (t-RFA) in the treatment of painful spine metastases', K, 'afgewezen', 'dubbel: congresabstract van de studie van Bagla et al. (CVIR 2016) op de pagina'),
    ('10.1016/j.jvir.2016.12.644', None, 'Prospective, multicenter evaluation of targeted radiofrequency ablation (t-RFA) and vertebral augmentation (VA) prior to or following radiation therapy (RT) to treat painful metastatic vertebral body tumors (STARRT Study): Interim analysis', K, 'wacht_op_index', 'abstract ontbreekt (congresabstract, interimanalyse STARRT); volledige publicatie zoeken'),
    ('10.3791/67185', '39037226', 'Application of Separation Surgery Combined with Radiofrequency Ablation and Bone Cement Strengthening', None, 'afgewezen', 'buiten IR: open separatiechirurgie met intraoperatieve RFA'),
    ('10.1111/os.14063', '38644512', 'Clinical Analysis of Microwave Ablation Combined with Decompression and Pedicle Screw Fixation in the Treatment of Spinal Metastases', None, 'afgewezen', 'buiten IR: open decompressie en fixatie met intraoperatieve microwave'),
]
OV = {}
for x in laad('data/archief/overzicht.json')['kaarten'][K]['kandidaten']:
    if x.get('doi'):
        OV[x['doi'].lower()] = x.get('titel')
for doi, pmid, titel, kaart, besluit, reden in ARCHIEF:
    titel = OV.get((doi or '').lower()) or titel  # exacte titel uit het archief
    gz(doi, pmid, titel, kaart, besluit, reden, 'archief')
schrijf('pipeline/gezien.json', G)

# ---------- 7. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('ed9525379b', "4,82 komt uit de meta-analyse van Chen et al. (N Am Spine Soc J 2024, 10.1016/j.xnsj.2024.100317), die de regel ook noemt: 'pooled mean difference (MD) from baseline of 4.82 (95% CI, 4.48-5.16)' (abstract in data/archief/screening/2024.json). De taak koppelde het getal aan Bagla et al."),
    ('55af53954f', "5,03 komt uit Sagoo et al. (J Clin Neurosci 2021, 10.1016/j.jocn.2021.11.008), die de regel ook noemt: 'was 5.03 (95% confidence interval [CI]: 4.24 to 5.82) at a 1-month follow-up' (data/bronnen/abstracts.json). De taak koppelde het getal aan Cazzato et al."),
    ('3e372653ca', "22% (6 tot 12 maanden) en de grens van 12 maanden komen uit Chen et al. (N Am Spine Soc J 2024, 10.1016/j.xnsj.2024.100317): 'at mid-term FU (6-12 months) was 22% (95% CI, 0%-48%), and at long-term FU (>12 months) was 5%' (data/archief/screening/2024.json). De taak koppelde de getallen aan Cazzato et al."),
    ('dc3de935c7', "27,8% staat in Wang et al. (BMC Musculoskelet Disord 2022): 'Cement leakage was found in 27.8% (32/115) of lesions' (data/bronnen/abstracts.json); 30% in Chen et al. (AJNR 2022, 10.3174/ajnr.a7415): 'Asymptomatic cement leakage occurred in 42 (30%) treated vertebrae' (data/archief/screening/2022.json). De res_groepen-regel noemt beide bronnen; de taak koppelde de getallen aan Sagoo et al."),
    ('f591df505b', "Beide staan in het abstract van Kotecha et al. (10.1093/neuonc/noaf231) zonder voorloopnul: '(50% vs. 48%, P = .92)' en '(17% vs. 21%, P = .77)'."),
    ('59dd4403b5', "178,5 en 43,9 mg na 24 weken staan niet in het abstract van Wang et al. (alleen 'Significant reductions in daily morphine consumption'); uit de samenvatting gehaald en vervangen door de kwalitatieve bevinding uit het abstract (volledige tekst niet opgehaald). Ook 'zonder zenuwletsel' en 'radioresistente' weggehaald."),
    ('cf57b50eb6', "Alle getallen staan in het abstract van de SBRT-trial (Lancet Oncol 2021, PMID 34126044) met een middenpunt als decimaalteken: 'risk ratio 1·33, 95% CI 1·14-1·55; p=0·0002' en 'The median follow-up was 6·7 months'."),
    ('66249f1ef4', "Kandidaat (Medical Oncology 2016, 10.1007/s12032-016-0848-3) staat al in gezien.json; overzichtsartikel over cryoablatie in het algemeen, niet opnieuw beoordeeld."),
    ('25c58e955d', "belasting.json wervel-ablatie: verdoving 'narcose' ingevuld (Khan et al., AJNR 2018: 'with the patient under general anesthesia'). Opname, herstel en herhaalbaar bewust leeg: geen abstract van een bron op de pagina noemt opnameduur, hersteltermijn of herhaling van de ingreep letterlijk."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

for w in wijz:
    print('gedaan:', w)
print('klaar')
