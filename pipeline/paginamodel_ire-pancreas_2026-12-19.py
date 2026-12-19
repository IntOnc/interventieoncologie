#!/usr/bin/env python3
"""Inhaalslag paginamodel: ire-pancreas (2026-12-19, werker 3). Alle stappen plus nieuwe opzet (lay 2).
Herhaalbaar: zet velden op een vaste waarde. Getallen komen letterlijk uit de abstracts in
data/bronnen/abstracts.json en data/archief/screening/JJJJ.json (Martin 2012, IMPALA, Frigerio, Holland,
Shen, Woeste, He). He et al. (Front Oncol 2020) is nagelezen op de PMC-pagina (PMC6987260).
Richtlijnen nagelezen: ESMO 2023 (volledige tekst, pre-proof), richtlijn Pancreascarcinoom module
lokaal gevorderd (richtlijnendatabase, 2019), NICE IPG579/HTG437. NCCN was niet te openen."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'ire-pancreas'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', (u or '').lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U = {
    'crossfire': 'https://doi.org/10.1016/s2468-1253(24)00017-7',
    'panfire2': 'https://pubs.rsna.org/doi/abs/10.1148/radiol.2019191109',
    'panfire': 'https://pubs.rsna.org/doi/abs/10.1148/radiol.2016152835',
    'he': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6987260/',
    'martin15': 'https://doi.org/10.1097/SLA.0000000000001441',
    'kluger': 'https://doi.org/10.1245/s10434-015-5034-x',
    'impala': 'https://doi.org/10.1245/s10434-017-5900-9',
    'martin12': 'https://doi.org/10.1245/s10434-012-2736-1',
    'hajibandeh': 'https://doi.org/10.1016/j.jss.2026.08.030',
    'woeste': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8793779/',
    'shen': 'https://www.mdpi.com/2072-6694/14/22/5677',
    'azevedo': 'https://pubmed.ncbi.nlm.nih.gov/42425450/',
    'mariussi': 'https://doi.org/10.31744/einstein_journal/2026RW1656',
    'sugumar': 'https://doi.org/10.1016/j.hpb.2021.12.014',
    'bhatia': 'https://doi.org/10.1055/s-0045-1801889',
    'stephens': 'https://doi.org/10.1016/j.surg.2023.08.042',
    'flak': 'https://doi.org/10.1016/j.pan.2021.04.011',
    'frigerio': 'https://doi.org/10.1016/j.pan.2021.06.005',
    'holland': 'https://doi.org/10.1016/j.hpb.2018.12.004',
}
ESMO_OUD = 'https://www.esmo.org/guidelines/guidelines-by-topic/esmo-clinical-practice-guidelines-gastrointestinal-cancers'
ESMO = 'https://www.esmo.org/guidelines/gastrointestinal-cancers/pancreatic-cancer'
NCCN = 'https://www.nccn.org/guidelines/category_1'
NLR = ('https://richtlijnendatabase.nl/richtlijn/pancreascarcinoom/palliatieve_zorg_bij_pancreascarcinoom/'
       'behandeling_van_lokaal_gevorderd_pancreascarcinoom.html')
NICE = ('https://www.nice.org.uk/guidance/htg437/resources/'
        'irreversible-electroporation-for-treating-pancreatic-cancer-pdf-1809594177544645')


def rij(t, sleutel):
    for lst in ('core', 'latest'):
        for r in t[lst]:
            if sl(r[2]) == sl(U[sleutel]):
                return r
    raise KeyError(sleutel)


def zet_auteur(sleutel, aut):
    for t in (nl, en):
        r = rij(t, sleutel)
        while len(r) < 6:
            r.append(None)
        r[5] = aut


def zet_bewijs(sleutel, b):
    for t in (nl, en):
        r = rij(t, sleutel)
        while len(r) < 7:
            r.append(None)
        r[6] = dict(b)


# ---------- literatuur: eerste auteurs (Crossref, PMC) en vage samenvattingen aangevuld uit het abstract ----------
zet_auteur('he', 'He et al.')
zet_auteur('woeste', 'Woeste et al.')
zet_auteur('shen', 'Shen et al.')
zet_auteur('mariussi', 'Mariussi et al.')
zet_auteur('bhatia', 'Bhatia et al.')
zet_auteur('frigerio', 'Frigerio et al.')
zet_bewijs('he', {"d": "retro", "n": 3515, "mc": 1, "cmp": 1, "t": "C"})
zet_bewijs('woeste', {"d": "retro", "n": 187, "mc": 1, "cmp": 0, "t": "C"})
zet_bewijs('shen', {"d": "retro", "n": 210, "mc": 0, "cmp": 1, "t": "C"})

rij(nl, 'panfire')[3] = (
    '<b>Opzet:</b> prospectieve fase I/II-studie (Scheffer et al., januari 2014 tot juni 2015) bij 25 patiënten met '
    'lokaal gevorderd pancreascarcinoom tot 5 cm, behandeld met percutane CT-geleide IRE; patiënten met een metalen '
    'galwegstent (Wallstent), epilepsie of ventriculaire ritmestoornissen werden uitgesloten. <b>Resultaten:</b> mediane '
    'tumordiameter 4,0 cm; mediane tijd tot lokale progressie 12 maanden, mediane overleving 11 maanden vanaf IRE en '
    '17 maanden vanaf diagnose; 12 minder ernstige en 11 majeure complicaties bij 10 patiënten, geen sterfte binnen 90 '
    'dagen. <b>Betekenis:</b> de eerste prospectieve onderbouwing van percutane IRE in het pancreas; klein en zonder '
    'controlegroep.')
rij(en, 'panfire')[3] = (
    '<b>Design:</b> prospective phase I/II study (Scheffer et al., January 2014 to June 2015) in 25 patients with '
    'locally advanced pancreatic cancer up to 5 cm, treated with percutaneous CT-guided IRE; patients with a metallic '
    'biliary stent (Wallstent), epilepsy or ventricular arrhythmias were excluded. <b>Results:</b> median tumour '
    'diameter 4.0 cm; median time to local progression 12 months, median survival 11 months from IRE and 17 months '
    'from diagnosis; 12 minor and 11 major complications in 10 patients, no deaths within 90 days. '
    '<b>Significance:</b> the first prospective foundation for percutaneous IRE in the pancreas; small and without a '
    'control group.')
rij(nl, 'woeste')[3] = (
    '<b>Opzet:</b> analyse van een prospectief bijgehouden multi-institutionele database (juli 2015 tot mei 2019) van '
    '187 patiënten met lokaal gevorderd pancreascarcinoom die na inductiechemotherapie open IRE kregen. '
    '<b>Resultaten:</b> mediane progressievrije overleving 21,7 maanden en mediane overleving vanaf diagnose 25,5 '
    'maanden. Leeftijd tot 61 jaar (HR 0,41) en geen eerdere radiotherapie (HR 0,49) voorspelden een langere '
    'overleving; een afwijkend CA 19-9 bij de ingreep een kortere (HR 2,46). <b>Kanttekening:</b> geen controlegroep; '
    'selectie op ziekte die niet progressief was onder inductiechemotherapie.')
rij(en, 'woeste')[3] = (
    '<b>Design:</b> analysis of a prospectively maintained multi-institutional database (July 2015 to May 2019) of '
    '187 patients with locally advanced pancreatic cancer treated with open IRE after induction chemotherapy. '
    '<b>Results:</b> median progression-free survival 21.7 months and median survival from diagnosis 25.5 months. Age '
    'up to 61 years (HR 0.41) and no prior radiotherapy (HR 0.49) predicted longer survival; an abnormal CA 19-9 at '
    'surgery predicted shorter survival (HR 2.46). <b>Caveat:</b> no control group; selection on disease that did not '
    'progress during induction chemotherapy.')
rij(nl, 'shen')[3] = (
    '<b>Opzet:</b> retrospectieve eencentrische studie bij 210 patiënten: IRE bij lokaal gevorderd pancreascarcinoom '
    'tegenover palliatieve chirurgie en resectie met vaatreconstructie, met 1-op-1 propensity score matching. '
    '<b>Resultaten:</b> na matching waren majeure complicaties (Clavien-Dindo III tot V), buikbloeding en heringrepen '
    'na IRE vergelijkbaar met vaatresectie. Mediane overleving 13,0 maanden na IRE, korter dan na vaatresectie (15,0 '
    'maanden) en langer dan na palliatieve chirurgie (8,0 maanden) (p<0,05). <b>Kanttekening:</b> eencentrisch en '
    'retrospectief; de groepen verschillen in resectabiliteit.')
rij(en, 'shen')[3] = (
    '<b>Design:</b> retrospective single-centre study of 210 patients: IRE for locally advanced pancreatic cancer '
    'versus palliative surgery and resection with vascular reconstruction, with 1:1 propensity score matching. '
    '<b>Results:</b> after matching, major complications (Clavien-Dindo III to V), intra-abdominal haemorrhage and '
    're-intervention after IRE were similar to vascular resection. Median survival was 13.0 months after IRE, shorter '
    'than after vascular resection (15.0 months) and longer than after palliative surgery (8.0 months) (p<0.05). '
    '<b>Caveat:</b> single centre and retrospective; the groups differ in resectability.')

# ---------- richtlijnen ----------
for t, taal in ((nl, 'nl'), (en, 'en')):
    t['guides'] = [g for g in t['guides'] if g[2] not in (ESMO_OUD, ESMO, NLR, NICE)]
    if taal == 'nl':
        esmo = ['Pancreatic cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up',
                'ESMO / Annals of Oncology · 2023', ESMO,
                '<b>Bron:</b> de ESMO-richtlijn voor pancreascarcinoom (Conroy et al., Ann Oncol 2023). '
                '<b>Standpunt:</b> noemt IRE en andere ablatietechnieken niet; bij lokaal gevorderde ziekte deelname aan '
                'klinische studies waar mogelijk en combinatiechemotherapie met het oog op conversiechirurgie. '
                '<b>Betekenis:</b> IRE heeft in de Europese richtlijn geen plaats buiten studies.', 202308]
        nlr = ['Behandeling van lokaal gevorderd pancreascarcinoom', 'Richtlijnendatabase (NVvH) · 2019', NLR,
               '<b>Bron:</b> module van de Nederlandse richtlijn Pancreascarcinoom. <b>Standpunt:</b> verricht lokaal '
               'ablatieve therapieën na chemotherapie voor lokaal gevorderd pancreascarcinoom alleen in studieverband. '
               '<b>Betekenis:</b> in Nederland is IRE geen standaardbehandeling.', 201904]
        nice = ['Irreversible electroporation for treating pancreatic cancer', 'NICE · 2017', NICE,
                '<b>Bron:</b> NICE-richtlijn voor interventionele procedures (IPG579, sinds januari 2026 HTG437, inhoud '
                'ongewijzigd). <b>Standpunt:</b> bewijs onvoldoende in hoeveelheid en kwaliteit; alleen in '
                'onderzoeksverband. <b>Betekenis:</b> vraagt om gerandomiseerd onderzoek.', 201705]
    else:
        esmo = ['Pancreatic cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up',
                'ESMO / Annals of Oncology · 2023', ESMO,
                '<b>Source:</b> the ESMO guideline for pancreatic cancer (Conroy et al., Ann Oncol 2023). '
                '<b>Position:</b> does not mention IRE or other ablation techniques; for locally advanced disease, '
                'participation in clinical trials whenever possible and combination chemotherapy aiming at conversion '
                'surgery. <b>Significance:</b> IRE has no place in the European guideline outside trials.', 202308]
        nlr = ['Behandeling van lokaal gevorderd pancreascarcinoom', 'Richtlijnendatabase (NVvH) · 2019', NLR,
               '<b>Source:</b> module of the Dutch pancreatic cancer guideline. <b>Position:</b> perform local ablative '
               'therapies after chemotherapy for locally advanced pancreatic cancer only within trials. '
               '<b>Significance:</b> in the Netherlands IRE is not a standard treatment.', 201904]
        nice = ['Irreversible electroporation for treating pancreatic cancer', 'NICE · 2017', NICE,
                '<b>Source:</b> NICE interventional procedures guidance (IPG579, since January 2026 HTG437, content '
                'unchanged). <b>Position:</b> evidence inadequate in quantity and quality; only in the context of '
                'research. <b>Significance:</b> calls for randomised research.', 201705]
    t['guides'] = [esmo] + t['guides'] + [nlr, nice]

nl['gl_kort'] = {
    ESMO: 'Noemt IRE en andere ablatietechnieken niet. Bij lokaal gevorderde ziekte: waar mogelijk deelname aan klinische '
          'studies [III, A], combinatiechemotherapie tot 6 maanden met conversiechirurgie als doel [I, B] en elke 2 tot 3 '
          'maanden beoordeling van de resectabiliteit in het MDO [III, A].',
    NLR: 'Verricht lokaal ablatieve therapieën na chemotherapie voor lokaal gevorderd pancreascarcinoom alleen in '
         'studieverband. Geef systemische chemotherapie, bij WHO-status 0 of 1 bij voorkeur FOLFIRINOX, en overweeg '
         'resectie bij geselecteerde patiënten.',
    NICE: 'Bewijs voor veiligheid en werkzaamheid onvoldoende in hoeveelheid en kwaliteit: IRE alleen in '
          'onderzoeksverband. Verder onderzoek, bij voorkeur gerandomiseerd, naar lokale controle, overleving, pijn en '
          'kwaliteit van leven.',
}
en['gl_kort'] = {
    ESMO: 'Does not mention IRE or other ablation techniques. In locally advanced disease: participation in clinical '
          'trials whenever possible [III, A], combination chemotherapy for up to 6 months aiming at conversion surgery '
          '[I, B] and MDT reassessment of resectability every 2 to 3 months [III, A].',
    NLR: 'Perform local ablative therapies after chemotherapy for locally advanced pancreatic cancer only within trials. '
         'Give systemic chemotherapy, preferably FOLFIRINOX with WHO performance status 0 or 1, and consider resection '
         'in selected patients.',
    NICE: 'Evidence on safety and efficacy inadequate in quantity and quality: IRE only in the context of research. '
          'Further research, preferably randomised, on local tumour control, survival, pain control and quality of '
          'life.',
}

# ---------- kop ----------
nl['lay'] = en['lay'] = 2
nl['naam_kort'] = en['naam_kort'] = 'IRE'
nl['grade'] = ('Bewijs: één kleine gerandomiseerde fase 2-trial tegenover SBRT en een RCT met open RFA (beide ongunstig), '
               'prospectieve fase 2-studies en registers, en niet-gerandomiseerde vergelijkingen; geen gerandomiseerde studie tegenover '
               'chemotherapie alleen')
en['grade'] = ('Evidence: one small randomised phase 2 trial against SBRT and an RCT of open RFA (both unfavourable), '
               'prospective phase 2 studies and registries, and non-randomised comparisons; no randomised trial against chemotherapy alone')
nl['date'] = 'Herzien: 19 dec 2026 · v1.1'
en['date'] = 'Reviewed: 19 Dec 2026 · v1.1'

# ---------- kernboodschap ----------
nl['bl'] = (
    'IRE is een niet-thermale ablatie voor niet-resectabel, lokaal gevorderd pancreascarcinoom tot 5 cm na '
    'inductiechemotherapie, met een onbewezen meerwaarde en alleen in studieverband.\n\n'
    'In de gerandomiseerde fase 2-trial CROSSFIRE gaf IRE na FOLFIRINOX geen langere overleving dan SBRT (Timmer et al., '
    'Lancet Gastroenterol Hepatol 2024). In de prospectieve PANFIRE-2-studie was de mediane overleving 17 maanden vanaf '
    'diagnose, met complicaties bij 58% (Ruarus et al., Radiology 2019). Gecorrigeerde cohorten wijzen op winst bovenop '
    'chemotherapie, maar een gerandomiseerde vergelijking ontbreekt.')
en['bl'] = (
    'IRE is a non-thermal ablation for unresectable, locally advanced pancreatic cancer up to 5 cm after induction '
    'chemotherapy, with unproven added value and only within trials.\n\n'
    'In the randomised phase 2 CROSSFIRE trial, IRE after FOLFIRINOX did not give longer survival than SBRT (Timmer et '
    'al., Lancet Gastroenterol Hepatol 2024). In the prospective PANFIRE-2 study median survival was 17 months from '
    'diagnosis, with complications in 58% (Ruarus et al., Radiology 2019). Adjusted cohorts suggest a benefit on top of '
    'chemotherapy, but a randomised comparison is lacking.')

# ---------- positie ----------
pos = c['pos'][KID]
pos['nl']['g'] = ('Geen standaardbehandeling: de Nederlandse richtlijn (2019) en NICE (2017) beperken IRE tot '
                  'studieverband; ESMO (2023) noemt IRE niet.')
pos['en']['g'] = ('Not a standard treatment: the Dutch guideline (2019) and NICE (2017) restrict IRE to trials; ESMO '
                  '(2023) does not mention IRE.')
pos['nl']['l'] = ''
pos['en']['l'] = ''

# ---------- voordelen ----------
nl['sterk'] = {
    'punten': [
        '<b>Percutaan, zonder laparotomie</b>: in PANFIRE-2 en CROSSFIRE werd IRE CT-geleid via de huid uitgevoerd '
        '(Ruarus et al., Radiology 2019; Timmer et al., Lancet Gastroenterol Hepatol 2024).',
        '<b>Een lokale optie als resectie niet kan</b>: na propensity-matching waren majeure complicaties, buikbloeding '
        'en heringrepen na IRE vergelijkbaar met resectie met vaatreconstructie (Shen et al., Cancers 2022).',
        '<b class="kant">Kanttekening</b>: SBRT is niet-invasief en gaf in CROSSFIRE minder bijwerkingen van graad 3 '
        'tot 5 dan IRE (16% tegen 25%; p=0,35); na IRE verslechterde de kwaliteit van leven op korte en middellange '
        'termijn (Flak et al., Pancreatology 2021).',
    ],
    'bronnen': [
        {'t': 'PANFIRE-2 (Ruarus et al., Radiology 2019)', 'u': U['panfire2']},
        {'t': 'CROSSFIRE (Timmer et al., Lancet Gastroenterol Hepatol 2024)', 'u': U['crossfire']},
        {'t': 'Shen et al., Cancers 2022', 'u': U['shen']},
        {'t': 'Flak et al., Pancreatology 2021', 'u': U['flak']},
    ],
}
en['sterk'] = {
    'punten': [
        '<b>Percutaneous, without laparotomy</b>: in PANFIRE-2 and CROSSFIRE IRE was performed CT-guided through the '
        'skin (Ruarus et al., Radiology 2019; Timmer et al., Lancet Gastroenterol Hepatol 2024).',
        '<b>A local option when resection is not possible</b>: after propensity matching, major complications, '
        'intra-abdominal haemorrhage and re-intervention after IRE were similar to resection with vascular '
        'reconstruction (Shen et al., Cancers 2022).',
        '<b class="kant">Caveat</b>: SBRT is non-invasive and in CROSSFIRE gave fewer grade 3 to 5 adverse events than '
        'IRE (16% versus 25%; p=0.35); after IRE quality of life worsened in the short and medium term (Flak et al., '
        'Pancreatology 2021).',
    ],
    'bronnen': [
        {'t': 'PANFIRE-2 (Ruarus et al., Radiology 2019)', 'u': U['panfire2']},
        {'t': 'CROSSFIRE (Timmer et al., Lancet Gastroenterol Hepatol 2024)', 'u': U['crossfire']},
        {'t': 'Shen et al., Cancers 2022', 'u': U['shen']},
        {'t': 'Flak et al., Pancreatology 2021', 'u': U['flak']},
    ],
}

nl['nl_regel'] = ('<b>In Nederland</b> adviseert de <a href="' + NLR + '" target="_blank" rel="noopener">richtlijn '
                  'Pancreascarcinoom (2019)</a> lokaal ablatieve therapie na chemotherapie voor lokaal gevorderd '
                  'pancreascarcinoom alleen in studieverband te verrichten.')
en['nl_regel'] = ('<b>In the Netherlands</b> the <a href="' + NLR + '" target="_blank" rel="noopener">pancreatic cancer '
                  'guideline (2019)</a> advises performing local ablative therapy after chemotherapy for locally '
                  'advanced pancreatic cancer only within trials.')

# ---------- geschikt en minder geschikt ----------
nl['crit'] = [
    'Niet-resectabel, <b>lokaal gevorderd</b> pancreascarcinoom tot 5 cm, zonder metastasen op afstand (CROSSFIRE; '
    'Timmer et al., Lancet Gastroenterol Hepatol 2024).',
    'Geen progressie na <b>inductiechemotherapie</b>, in CROSSFIRE 3 tot 8 kuren FOLFIRINOX (Timmer et al., Lancet '
    'Gastroenterol Hepatol 2024).',
    'In studieverband, na bespreking in een pancreas-MDO (richtlijn Pancreascarcinoom 2019; NICE 2017; ESMO 2023).',
]
en['crit'] = [
    'Unresectable, <b>locally advanced</b> pancreatic cancer up to 5 cm, without distant metastases (CROSSFIRE; Timmer '
    'et al., Lancet Gastroenterol Hepatol 2024).',
    'No progression after <b>induction chemotherapy</b>, in CROSSFIRE 3 to 8 cycles of FOLFIRINOX (Timmer et al., '
    'Lancet Gastroenterol Hepatol 2024).',
    'Within trials, after discussion in a pancreatic MDT (Dutch pancreatic cancer guideline 2019; NICE 2017; ESMO 2023).',
]
nl['lim'] = [
    'Hooggedoseerde neoadjuvante radiotherapie, elektroden rond AMS, VMS en v. portae, of een galwegstent langer dan 6 '
    'maanden: meer ernstige bijwerkingen (HR 2,4, 1,9 en 1,7; Stephens et al., Surgery 2023).',
    'Metalen galwegstent, epilepsie of ventriculaire ritmestoornissen: uitgesloten in PANFIRE (Scheffer et al., '
    'Radiology 2016).',
    'Progressie onder inductiechemotherapie of metastasen op afstand: systemische therapie blijft de basis (richtlijn '
    'Pancreascarcinoom 2019).',
]
en['lim'] = [
    'High-dose neoadjuvant radiotherapy, electrodes bracketing the SMA, SMV and portal vein, or a biliary stent for more '
    'than 6 months: more severe adverse events (HR 2.4, 1.9 and 1.7; Stephens et al., Surgery 2023).',
    'Metallic biliary stent, epilepsy or ventricular arrhythmias: excluded in PANFIRE (Scheffer et al., Radiology '
    '2016).',
    'Progression during induction chemotherapy or distant metastases: systemic therapy remains the basis (Dutch '
    'pancreatic cancer guideline 2019).',
]

# ---------- resultaten (platte lijst, zes thema's; vergelijkingen staan in vgl_sam) ----------
nl['results'] = [
    '<b>Overleving</b>: mediaan <b>10 maanden</b> vanaf IRE en 17 maanden vanaf diagnose (PANFIRE-2; Ruarus et al., '
    'Radiology 2019); gepoold 16,3 maanden over 31 overwegend eenarmige studies (Hajibandeh et al., J Surg Res 2026).',
    '<b>Lokale controle</b>: lokale progressie bij <b>46%</b> na percutane IRE (PANFIRE-2; Ruarus et al., Radiology '
    '2019); 6% in een register van open IRE, alleen bij geslaagde ablatie (Holland et al., HPB 2019).',
    '<b>Recidief en salvage</b>: na een lokaal recidief na resectie mediaan <b>9 maanden</b> vanaf IRE (10 patiënten; '
    'PANFIRE-2); na progressie op chemotherapie 11,4 maanden (30 patiënten; Azevedo et al., J Vasc Interv Radiol 2026).',
    '<b>Complicaties</b>: bij <b>29 van 50</b> patiënten (58%), 21 majeure, 1 overlijden waarschijnlijk door IRE '
    '(PANFIRE-2); sterfte door percutane IRE 4 van 584 (0,68%) in een systematische review (Bhatia et al., J Clin Interv '
    'Radiol ISVIR 2025).',
    '<b>Risicofactoren</b>: meer ernstige bijwerkingen na hooggedoseerde neoadjuvante radiotherapie (HR <b>2,4</b>), bij '
    'elektroden rond AMS, VMS en v. portae (HR 1,9) en bij een galwegstent langer dan 6 maanden (HR 1,7) (Stephens et '
    'al., Surgery 2023).',
    '<b>Kwaliteit van leven</b>: algemene gezondheid, fysiek functioneren en pijninterferentie verslechterden op korte en '
    'middellange termijn (p<0,05), zonder positief langetermijneffect; 41 patiënten (Flak et al., Pancreatology 2021).',
]
en['results'] = [
    '<b>Survival</b>: median <b>10 months</b> from IRE and 17 months from diagnosis (PANFIRE-2; Ruarus et al., '
    'Radiology 2019); pooled 16.3 months across 31 mostly single-arm studies (Hajibandeh et al., J Surg Res 2026).',
    '<b>Local control</b>: local progression in <b>46%</b> after percutaneous IRE (PANFIRE-2; Ruarus et al., Radiology '
    '2019); 6% in a registry of open IRE, successful ablations only (Holland et al., HPB 2019).',
    '<b>Recurrence and salvage</b>: after local recurrence following resection a median of <b>9 months</b> from IRE '
    '(10 patients; PANFIRE-2); after progression on chemotherapy 11.4 months (30 patients; Azevedo et al., J Vasc Interv '
    'Radiol 2026).',
    '<b>Complications</b>: in <b>29 of 50</b> patients (58%), 21 major, 1 death probably due to IRE (PANFIRE-2); '
    'mortality from percutaneous IRE 4 of 584 (0.68%) in a systematic review (Bhatia et al., J Clin Interv Radiol ISVIR '
    '2025).',
    '<b>Risk factors</b>: more severe adverse events after high-dose neoadjuvant radiotherapy (HR <b>2.4</b>), with '
    'electrodes bracketing the SMA, SMV and portal vein (HR 1.9) and with a biliary stent for more than 6 months (HR 1.7) '
    '(Stephens et al., Surgery 2023).',
    '<b>Quality of life</b>: global health status, physical functioning and pain interference worsened in the short and '
    'medium term (p<0.05), without a positive long-term effect; 41 patients (Flak et al., Pancreatology 2021).',
]

# ---------- vergelijkingen: samenvatting per paar (hooguit 60 woorden) ----------
nl['vgl_sam'] = {
    'ablatie|radiotherapie': (
        'In de gerandomiseerde CROSSFIRE-trial was de mediane overleving na FOLFIRINOX 12,5 maanden na IRE tegen 16,1 '
        'maanden na SBRT (HR 1,39; p=0,21), met graad 3 tot 5 bijwerkingen bij 25% tegen 16%. Ook open RFA als eerste '
        'behandeling gaf geen winst tegenover chemoradiotherapie: 14,2 tegen 18,1 maanden (p=0,639; Frigerio et al., '
        'Pancreatology 2021). Beide trials zijn klein.'),
    'ablatie+systemisch|systemisch': (
        'Niet gerandomiseerd. Gematchte cohorten wijzen op langere overleving met IRE: 16 tegen 8 maanden '
        '(He et al., Front Oncol 2020) en 20 tegen 13 maanden (Martin et al., Ann Surg Oncol 2012); een meta-analyse '
        'vond 6,97 maanden winst (Hajibandeh et al., J Surg Res 2026). IMPALA zag geen winst: '
        '16 tegen 15 maanden (Vogel et al., Ann Surg Oncol 2017).'),
    'ablatie|chirurgie': (
        'Dit berust op één studie. Na propensity-matching was de mediane overleving 13,0 maanden na IRE tegen 15,0 '
        'maanden na resectie met vaatreconstructie, bij vergelijkbare majeure complicaties (Shen et al., Cancers 2022).'),
}
en['vgl_sam'] = {
    'ablatie|radiotherapie': (
        'In the randomised CROSSFIRE trial, median survival after FOLFIRINOX was 12.5 months after IRE versus 16.1 '
        'months after SBRT (HR 1.39; p=0.21), with grade 3 to 5 adverse events in 25% versus 16%. Upfront open RFA also '
        'gave no benefit over chemoradiotherapy: 14.2 versus 18.1 months (p=0.639; Frigerio et al., Pancreatology 2021). '
        'Both trials are small.'),
    'ablatie+systemisch|systemisch': (
        'Not randomised. Matched cohorts suggest longer survival with IRE: 16 versus 8 months (He et '
        'al., Front Oncol 2020) and 20 versus 13 months (Martin et al., Ann Surg Oncol 2012); a meta-analysis found '
        '6.97 months gain (Hajibandeh et al., J Surg Res 2026). IMPALA saw no benefit: 16 '
        'versus 15 months (Vogel et al., Ann Surg Oncol 2017).'),
    'ablatie|chirurgie': (
        'This rests on one study. After propensity matching, median survival was 13.0 months after IRE versus 15.0 '
        'months after resection with vascular reconstruction, with similar major complications (Shen et al., Cancers '
        '2022).'),
}

# ---------- vergelijkingen: één regel per studie ----------
nl['vgl_res'] = {
    sl(U['crossfire']): 'Na FOLFIRINOX mediane overleving 12,5 maanden na IRE tegen 16,1 na SBRT (HR 1,39; p=0,21); '
                        'graad 3 tot 5 bijwerkingen 25% tegen 16%; vroegtijdig gestopt wegens futiliteit.',
    sl(U['frigerio']): 'Open RFA als eerste behandeling: mediane overleving 14,2 tegen 18,1 maanden na '
                       'chemoradiotherapie (p=0,639); 33% van de RFA-arm kreeg de ablatie niet.',
    sl(U['he']): 'SEER, propensity-gematcht: <span class="irplus">mediane overleving 16 tegen 8 maanden</span> met IRE '
                 'bovenop chemotherapie (HR 0,37; p<0,001); selectie blijft mogelijk.',
    sl(U['martin12']): 'Gematcht tegen chemoradiotherapie: <span class="irplus">overleving 20 tegen 13 maanden</span> '
                       '(p=0,03); IRE-groep geselecteerd op ten minste 4 maanden inductie zonder progressie.',
    sl(U['impala']): 'Prospectief, alle patiënten vanaf diagnose: mediane overleving 16 maanden na IRE tegen 15 zonder '
                     'resectie of IRE; na laparotomie majeure complicaties bij 44%.',
    sl(U['hajibandeh']): '31 overwegend eenarmige studies: overleving 6,97 maanden langer met IRE (95% BI 0,79 tot '
                         '13,15; p=0,03); lage tot matige zekerheid.',
    sl(U['shen']): 'Propensity-gematcht: mediane overleving 13,0 maanden na IRE tegen 15,0 na vaatresectie en 8,0 na '
                   'palliatieve chirurgie; majeure complicaties vergelijkbaar met vaatresectie.',
}
en['vgl_res'] = {
    sl(U['crossfire']): 'After FOLFIRINOX median survival 12.5 months after IRE versus 16.1 after SBRT (HR 1.39; '
                        'p=0.21); grade 3 to 5 adverse events 25% versus 16%; stopped early for futility.',
    sl(U['frigerio']): 'Upfront open RFA: median survival 14.2 versus 18.1 months after chemoradiotherapy (p=0.639); 33% '
                       'of the RFA arm did not receive ablation.',
    sl(U['he']): 'SEER, propensity matched: <span class="irplus">median survival 16 versus 8 months</span> with IRE on '
                 'top of chemotherapy (HR 0.37; p<0.001); selection remains possible.',
    sl(U['martin12']): 'Matched against chemoradiotherapy: <span class="irplus">survival 20 versus 13 months</span> '
                       '(p=0.03); IRE group selected after at least 4 months of induction without progression.',
    sl(U['impala']): 'Prospective, all patients from diagnosis: median survival 16 months after IRE versus 15 without '
                     'resection or IRE; major complications in 44% after laparotomy.',
    sl(U['hajibandeh']): '31 mostly single-arm studies: survival 6.97 months longer with IRE (95% CI 0.79 to 13.15; '
                         'p=0.03); low to moderate certainty.',
    sl(U['shen']): 'Propensity matched: median survival 13.0 months after IRE versus 15.0 after vascular resection and '
                   '8.0 after palliative surgery; major complications similar to vascular resection.',
}

# ---------- resultaten per groep ----------
GROEPEN = {
    'nl': [
        {'id': 'lapc', 'titel': 'Lokaal gevorderd, na inductiechemotherapie',
         'regels': [
             {'m': 'Mediane overleving vanaf IRE', 'g': '10 maanden',
              'b': '17 maanden vanaf diagnose; percutaan, prospectief, 50 patiënten (PANFIRE-2; Ruarus et al., '
                   'Radiology 2019)'},
             {'m': 'Lokale progressie', 'g': '46%',
              'b': '23 van 50 na percutane IRE (PANFIRE-2; Ruarus et al., Radiology 2019); 6% in een register van open '
                   'IRE, alleen bij geslaagde ablatie (Holland et al., HPB 2019)'},
             {'m': 'Gepoolde mediane overleving', 'g': '16,3 maanden',
              'b': '31 overwegend eenarmige studies, 1296 patiënten; chirurgische benadering 18,1, percutane 14,9 '
                   'maanden (Hajibandeh et al., J Surg Res 2026)'},
             {'m': 'Mediane overleving vanaf diagnose, open IRE', 'g': '30,7 maanden',
              'b': 'Register, 152 patiënten bij wie IRE slaagde; selectie kleurt de uitkomst gunstig (Holland et al., '
                   'HPB 2019)'},
         ],
         'vgl_sam': {
             'ablatie|radiotherapie': {
                 'k': 'Niet beter dan radiotherapie in twee kleine gerandomiseerde trials; na IRE meer ernstige '
                      'bijwerkingen dan na SBRT.',
                 'o': 'Na FOLFIRINOX mediaan 12,5 maanden na IRE tegen 16,1 na SBRT (HR 1,39; p=0,21), vroegtijdig '
                      'gestopt wegens futiliteit (CROSSFIRE; Timmer et al., Lancet Gastroenterol Hepatol 2024). Open RFA '
                      'als eerste behandeling: 14,2 tegen 18,1 maanden na chemoradiotherapie (p=0,639; Frigerio et al., '
                      'Pancreatology 2021).',
                 'p': 'Na open RFA 8 tegen 6 maanden (p=0,570); 33% van de RFA-arm kreeg de ablatie niet, vooral door '
                      'metastasen die tijdens de operatie werden gevonden (Frigerio et al., Pancreatology 2021).',
                 'b': 'Bijwerkingen graad 3 tot 5 bij 25% na IRE tegen 16% na SBRT (p=0,35); in elke arm 1 '
                      'behandelgerelateerd overlijden (Timmer et al., Lancet Gastroenterol Hepatol 2024).',
                 'n': 'Twee gerandomiseerde studies van 68 en 100 patiënten; CROSSFIRE was eencentrisch en te klein om '
                      'gelijkwaardigheid aan te tonen.',
             },
             'ablatie+systemisch|systemisch': {
                 'k': 'Gecorrigeerde cohorten wijzen op langere overleving met IRE bovenop chemotherapie; het '
                      'prospectieve IMPALA-cohort zag geen winst. Niet gerandomiseerd.',
                 'o': 'Propensity-gematcht 16 tegen 8 maanden (HR 0,37; p<0,001; He et al., Front Oncol 2020) en 20 '
                      'tegen 13 maanden tegen chemoradiotherapie (p=0,03; Martin et al., Ann Surg Oncol 2012). '
                      'Meta-analyse: 6,97 maanden langer (p=0,03; Hajibandeh et al., J Surg Res 2026). Daartegenover 16 '
                      'maanden na IRE tegen 15 zonder resectie of IRE (IMPALA; Vogel et al., Ann Surg Oncol 2017). Een '
                      'meta-analyse van losse series vond na 24 maanden 28% tegen 12%, maar de auteurs concluderen tot '
                      'een vergelijkbare overleving (Sugumar et al., HPB 2021).',
                 'b': 'Na laparotomie voor resectie of open IRE majeure complicaties bij 44% en 90-dagensterfte 11% '
                      '(IMPALA; Vogel et al., Ann Surg Oncol 2017).',
                 'n': 'Alleen niet-gerandomiseerde studies; selectie op ziekte die onder inductiechemotherapie niet '
                      'progressief is kan het verschil verklaren.',
             },
             'ablatie|chirurgie': {
                 'k': 'Kortere overleving dan na resectie met vaatreconstructie, bij vergelijkbare majeure '
                      'complicaties.',
                 'o': 'Mediaan 13,0 maanden na IRE tegen 15,0 na vaatresectie en 8,0 na palliatieve chirurgie (p<0,05; '
                      'Shen et al., Cancers 2022).',
                 'b': 'Majeure complicaties, buikbloeding en heringrepen vergelijkbaar met vaatresectie (Shen et al., '
                      'Cancers 2022).',
                 'n': 'Dit berust op één eencentrisch, retrospectief propensity-gematcht cohort.',
             },
         }},
        {'id': 'recidief', 'titel': 'Lokaal recidief en salvage',
         'regels': [
             {'m': 'Recidief na resectie: mediane overleving vanaf IRE', 'g': '9 maanden',
              'b': '16 maanden vanaf diagnose van het recidief; 10 patiënten (PANFIRE-2; Ruarus et al., Radiology 2019)'},
             {'m': 'Na progressie op chemotherapie: totale overleving', 'g': '11,4 maanden',
              'b': 'Retrospectief, 30 patiënten; ernstige bijwerkingen 12,1% (Azevedo et al., J Vasc Interv Radiol '
                   '2026)'},
         ]},
        {'id': 'alg', 'titel': 'Veiligheid en techniek',
         'regels': [
             {'m': 'Patiënten met een complicatie', 'g': '58%',
              'b': '29 van 50, 21 majeure complicaties; 1 overlijden waarschijnlijk door IRE (PANFIRE-2; Ruarus et al., '
                   'Radiology 2019)'},
             {'m': 'Sterfte door percutane IRE', 'g': '0,68%',
              'b': '4 van 584, systematische review (Bhatia et al., J Clin Interv Radiol ISVIR 2025); 90-dagensterfte '
                   '12% in een vroege eencentrische serie (Kluger et al., Ann Surg Oncol 2016)'},
             {'m': 'Bijwerkingen in een multi-institutioneel register', 'g': '25%',
              'b': '201 patiënten; 90-dagensterfte 2,4% (Stephens et al., Surgery 2023)'},
             {'m': 'Kwaliteit van leven en pijn', 'g': 'geen winst',
              'b': 'Verslechtering op korte en middellange termijn (p<0,05); 41 patiënten (Flak et al., Pancreatology '
                   '2021)'},
         ]},
    ],
    'en': [
        {'id': 'lapc', 'titel': 'Locally advanced, after induction chemotherapy',
         'regels': [
             {'m': 'Median survival from IRE', 'g': '10 months',
              'b': '17 months from diagnosis; percutaneous, prospective, 50 patients (PANFIRE-2; Ruarus et al., '
                   'Radiology 2019)'},
             {'m': 'Local progression', 'g': '46%',
              'b': '23 of 50 after percutaneous IRE (PANFIRE-2; Ruarus et al., Radiology 2019); 6% in a registry of '
                   'open IRE, successful ablations only (Holland et al., HPB 2019)'},
             {'m': 'Pooled median survival', 'g': '16.3 months',
              'b': '31 mostly single-arm studies, 1296 patients; surgical approach 18.1, percutaneous 14.9 months '
                   '(Hajibandeh et al., J Surg Res 2026)'},
             {'m': 'Median survival from diagnosis, open IRE', 'g': '30.7 months',
              'b': 'Registry, 152 patients with successful IRE; selection flatters the outcome (Holland et al., HPB '
                   '2019)'},
         ],
         'vgl_sam': {
             'ablatie|radiotherapie': {
                 'k': 'Not better than radiotherapy in two small randomised trials; more severe adverse events after IRE '
                      'than after SBRT.',
                 'o': 'After FOLFIRINOX median 12.5 months after IRE versus 16.1 after SBRT (HR 1.39; p=0.21), stopped '
                      'early for futility (CROSSFIRE; Timmer et al., Lancet Gastroenterol Hepatol 2024). Upfront open '
                      'RFA: 14.2 versus 18.1 months after chemoradiotherapy (p=0.639; Frigerio et al., Pancreatology '
                      '2021).',
                 'p': 'After open RFA 8 versus 6 months (p=0.570); 33% of the RFA arm did not receive ablation, mainly '
                      'because of metastases found at surgery (Frigerio et al., Pancreatology 2021).',
                 'b': 'Grade 3 to 5 adverse events in 25% after IRE versus 16% after SBRT (p=0.35); 1 treatment-related '
                      'death in each arm (Timmer et al., Lancet Gastroenterol Hepatol 2024).',
                 'n': 'Two randomised trials of 68 and 100 patients; CROSSFIRE was single-centre and too small to show '
                      'equivalence.',
             },
             'ablatie+systemisch|systemisch': {
                 'k': 'Adjusted cohorts suggest longer survival with IRE on top of chemotherapy; the prospective IMPALA '
                      'cohort saw no benefit. Not randomised.',
                 'o': 'Propensity matched 16 versus 8 months (HR 0.37; p<0.001; He et al., Front Oncol 2020) and 20 '
                      'versus 13 months against chemoradiotherapy (p=0.03; Martin et al., Ann Surg Oncol 2012). '
                      'Meta-analysis: 6.97 months longer (p=0.03; Hajibandeh et al., J Surg Res 2026). By contrast, 16 '
                      'months after IRE versus 15 without resection or IRE (IMPALA; Vogel et al., Ann Surg Oncol 2017). '
                      'A meta-analysis of separate series found 28% versus 12% at 24 months, but the authors conclude '
                      'that survival is similar (Sugumar et al., HPB 2021).',
                 'b': 'After laparotomy for resection or open IRE, major complications in 44% and 90-day mortality 11% '
                      '(IMPALA; Vogel et al., Ann Surg Oncol 2017).',
                 'n': 'Non-randomised studies only; selection of disease that does not progress during induction '
                      'chemotherapy may explain the difference.',
             },
             'ablatie|chirurgie': {
                 'k': 'Shorter survival than after resection with vascular reconstruction, with similar major '
                      'complications.',
                 'o': 'Median 13.0 months after IRE versus 15.0 after vascular resection and 8.0 after palliative '
                      'surgery (p<0.05; Shen et al., Cancers 2022).',
                 'b': 'Major complications, intra-abdominal haemorrhage and re-intervention similar to vascular '
                      'resection (Shen et al., Cancers 2022).',
                 'n': 'This rests on one single-centre, retrospective propensity matched cohort.',
             },
         }},
        {'id': 'recidief', 'titel': 'Local recurrence and salvage',
         'regels': [
             {'m': 'Recurrence after resection: median survival from IRE', 'g': '9 months',
              'b': '16 months from diagnosis of recurrence; 10 patients (PANFIRE-2; Ruarus et al., Radiology 2019)'},
             {'m': 'After progression on chemotherapy: overall survival', 'g': '11.4 months',
              'b': 'Retrospective, 30 patients; serious adverse events 12.1% (Azevedo et al., J Vasc Interv Radiol '
                   '2026)'},
         ]},
        {'id': 'alg', 'titel': 'Safety and technique',
         'regels': [
             {'m': 'Patients with a complication', 'g': '58%',
              'b': '29 of 50, 21 major complications; 1 death probably due to IRE (PANFIRE-2; Ruarus et al., Radiology '
                   '2019)'},
             {'m': 'Mortality from percutaneous IRE', 'g': '0.68%',
              'b': '4 of 584, systematic review (Bhatia et al., J Clin Interv Radiol ISVIR 2025); 90-day mortality 12% '
                   'in an early single-centre series (Kluger et al., Ann Surg Oncol 2016)'},
             {'m': 'Adverse events in a multi-institutional registry', 'g': '25%',
              'b': '201 patients; 90-day mortality 2.4% (Stephens et al., Surgery 2023)'},
             {'m': 'Quality of life and pain', 'g': 'no benefit',
              'b': 'Worsening in the short and medium term (p<0.05); 41 patients (Flak et al., Pancreatology 2021)'},
         ]},
    ],
}
nl['res_groepen'] = GROEPEN['nl']
en['res_groepen'] = GROEPEN['en']
POP = {sl(U[x]): 'lapc' for x in ('crossfire', 'frigerio', 'he', 'martin12', 'impala', 'hajibandeh', 'shen')}
nl['vgl_pop'] = dict(POP)
en['vgl_pop'] = dict(POP)
nl['res_noot'] = ('Het enige gerandomiseerde bewijs is klein en ongunstig voor ablatie; de gunstige vergelijkingen met '
                  'chemotherapie zijn niet gerandomiseerd en gevoelig voor selectie. Het DIRECT-register (NCT03899649) '
                  'vergelijkt IRE plus standaardzorg met standaardzorg alleen.')
en['res_noot'] = ('The only randomised evidence is small and unfavourable for ablation; the favourable comparisons with '
                  'chemotherapy are not randomised and prone to selection. The DIRECT registry (NCT03899649) compares '
                  'IRE plus standard care with standard care alone.')

# ---------- alternatieven: wanneer in beeld, zonder uitkomsten ----------
nl['alts'] = [
    ['Systemische chemotherapie', 'FOLFIRINOX of gemcitabine-nab-paclitaxel is de basisbehandeling bij lokaal gevorderd '
                                  'pancreascarcinoom; IRE komt pas na inductiechemotherapie in beeld.'],
    ['Stereotactische radiotherapie (SBRT)', 'Niet-invasieve lokale optie na inductiechemotherapie; de '
                                             'vergelijkingsarm in CROSSFIRE.'],
    ['Chirurgische resectie', 'Bij ziekte die na inductiechemotherapie resectabel wordt; de enige potentieel curatieve '
                              'optie.'],
    ['Ondersteunende IR', 'Galwegdrainage bij obstructie en plexus-coeliacus-neurolyse bij pijn.'],
]
en['alts'] = [
    ['Systemic chemotherapy', 'FOLFIRINOX or gemcitabine-nab-paclitaxel is the base treatment for locally advanced '
                              'pancreatic cancer; IRE only comes into view after induction chemotherapy.'],
    ['Stereotactic radiotherapy (SBRT)', 'Non-invasive local option after induction chemotherapy; the comparator '
                                         'arm in CROSSFIRE.'],
    ['Surgical resection', 'For disease that becomes resectable after induction chemotherapy; the only potentially '
                           'curative option.'],
    ['Supportive IR', 'Biliary drainage for obstruction and celiac plexus neurolysis for pain.'],
]

c['bijgewerkt'] = DATUM
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, reden in [
    (U['martin12'], ['ire+systemisch', 'systemisch'], 'IRE na inductiebehandeling tegenover chemotherapie en radiotherapie alleen, propensity-gematcht'),
    (U['impala'], ['ire+systemisch', 'systemisch'], 'IRE na inductiechemotherapie tegenover niet-progressieve ziekte zonder resectie of IRE'),
    (U['hajibandeh'], ['ire+systemisch', 'systemisch'], 'meta-analyse met vergelijking van IRE tegenover geen IRE'),
    (U['shen'], ['ire', 'chirurgie'], 'IRE tegenover resectie met vaatreconstructie en palliatieve chirurgie, propensity-gematcht'),
    (U['sugumar'], [], 'indirecte pooling van afzonderlijke series met en zonder IRE, geen studie die de vergelijking zelf maakt; staat in de tekst van de vergelijking'),
    (U['stephens'], [], 'controlegroep is pancreatectomie bij vroeg stadium, een andere populatie; geen vergelijking van behandelingen'),
    (U['mariussi'], [], 'immunotherapie bovenop IRE tegenover IRE alleen, geen vergelijking van IRE met een alternatief'),
]:
    vc['pubs'][sl(u)] = {"vs": vs, "reden": reden, "door": "paginamodel " + KID + " " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- paginamodel en nagelopen ----------
NOTITIES = (
    'Werker 3, 2026-12-19: alle stappen plus lay 2. Richtlijnen: ESMO 2023 (Conroy et al., Ann Oncol 2023) in de volledige '
    'tekst nagelezen: noemt IRE en ablatie niet; het oude standpunt (IRE in studieverband volgens ESMO) klopte niet en is '
    'vervangen, link naar de ESMO-pagina over pancreascarcinoom. Toegevoegd: Nederlandse module Behandeling van lokaal '
    'gevorderd pancreascarcinoom (2019, ablatie alleen in studieverband; volgende herziening was gepland voor 2024) en '
    'NICE IPG579/HTG437 (alleen in onderzoeksverband). NCCN niet te openen: geen gl_kort, standpunt ongewijzigd en niet '
    'geverifieerd. Vergelijkingen: CROSSFIRE en de RFA-trial (Frigerio) als ablatie tegen radiotherapie (beide '
    'ongunstig, zichtbaar); He, Martin 2012, IMPALA en Hajibandeh als IRE plus systemisch tegen systemisch (IMPALA en '
    'Sugumar ongunstig, zichtbaar); Shen (Cancers 2022) als IRE tegen chirurgie (kortere overleving dan vaatresectie). '
    'Sugumar, Stephens en Mariussi vastgelegd als geen directe vergelijking. Voordelencheck: alleen percutane uitvoering '
    '(eigenschap) en vergelijkbare majeure complicaties als vaatresectie (Shen) onderbouwd, zonder getallen; daarom geen '
    'sterk.kort. Niet te onderbouwen: opnameduur, kosten (geen kosten- of kosteneffectiviteitsstudie gevonden, archief en '
    'WebSearch), herstel, bloedverlies, tijd tot herstart chemotherapie, dagbehandeling. Kanttekening: CROSSFIRE meer '
    'graad 3 tot 5 bijwerkingen na IRE dan SBRT; kwaliteit van leven slechter (Flak). Mogelijke sleutelstudies voor een '
    'volgende ronde (in het archief, niet opgenomen): post-hoc vergelijking IRE plus FOLFIRINOX tegen FOLFIRINOX '
    '(JVIR 2020, 10.1016/j.jvir.2020.02.024), propensity-gematcht tegen chemotherapie (Pancreatology 2020, '
    '10.1016/j.pan.2020.02.009) en tegen radiotherapie (BMC Cancer 2019, 10.1186/s12885-019-5607-3), IRE tegen RFA '
    '(Cancer Med 2020, 10.1002/cam4.3119), IRE tegen resectie (HBPD Int 2026, 10.1016/j.hbpd.2026.05.003), eerste '
    'resultaten DIRECT (Cancers 2024, 10.3390/cancers16233894) en IRECAP (Eur Radiol 2024, 10.1007/s00330-024-10613-x). '
    'Ontbrekende auteur aangevuld: He, Woeste, Shen, Mariussi, Bhatia, Frigerio.')
pm = laad('pipeline/paginamodel.json')
for r in pm['paginas']:
    if r['id'] == KID:
        r.update(status='af', datum=DATUM, voordelen=True, opzet2=True, notities=NOTITIES)
sla('pipeline/paginamodel.json', pm)
nag = laad('pipeline/nagelopen.json')
nag[KID] = DATUM
sla('pipeline/nagelopen.json', nag)
print('klaar')
