#!/usr/bin/env python3
# Kaartenronde 2026-12-24, pagina cca-arterieel (TARE/TACE bij iCCA), plus taak eee627b4ad (crc-ire).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (alle letterlijk in een abstract in de repo):
# - Ghodadra et al., JVIR 2019 (10.1016/j.jvir.2018.07.033): data/archief/screening/2019.json
# - Wang et al., Front Bioeng Biotechnol 2023 (10.3389/fbioe.2022.1112500): data/archief/gemist.json;
#   auteurslijst van het DOAJ-record (doaj.org/article/95e23bcae5e2421a8422189a0be4bb56)
# - Riby et al., Ann Surg Oncol 2020 (10.1245/s10434-020-08486-7): data/archief/screening/2020.json
# - Liu et al., Ann Palliat Med 2021 (10.21037/apm-20-1337): data/archief/screening/2021.json
# - Vogl et al., Cureus 2026 (10.7759/cureus.101629): data/bronnen/nieuw.json
# - Lam et al., Eur J Nucl Med Mol Imaging 2025 (10.1007/s00259-025-07229-8): data/bronnen/abstracts.json (overzicht, geen getallen)
import glob, json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'cca-arterieel'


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
    u = u.replace('link.springer.com/article/', 'doi.org/')
    return u.rstrip('/')


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties ----------
GHO = 'https://doi.org/10.1016/j.jvir.2018.07.033'
WAN = 'https://doi.org/10.3389/fbioe.2022.1112500'
RIB = 'https://doi.org/10.1245/s10434-020-08486-7'
LIU = 'https://doi.org/10.21037/apm-20-1337'
VOG = 'https://doi.org/10.7759/cureus.101629'
LAM = 'https://doi.org/10.1007/s00259-025-07229-8'

nieuw = [
    ('core',
     ["Yttrium-90 Radioembolization Is Cost Effective in Intrahepatic Cholangiocarcinoma: A SEER Medicare Population Study",
      "Journal of Vascular and Interventional Radiology · 2019", GHO,
      "<b>Opzet:</b> retrospectieve kosteneffectiviteitsanalyse in de Amerikaanse SEER-Medicare-database (1999 tot 2012) bij 585 patiënten met iCCA: 72 kregen chemotherapie met Y-90-radio-embolisatie en 513 alleen chemotherapie. <b>Resultaten:</b> mediane overleving 1043 dagen (95%-BI 894 tot 1244) met radio-embolisatie tegen 811 dagen (95%-BI 705 tot 925) met alleen chemotherapie (p=0,02); in de multivariabele analyse een HR voor progressie van 0,76 (95%-BI 0,59 tot 0,97; p=0,029). De incrementele kosteneffectiviteitsratio was 50.058,65 dollar per gewonnen levensjaar. <b>Kanttekening:</b> registerdata zonder matching of randomisatie; de combinatiegroep was iets jonger en selectie kan het verschil verklaren. De kosten gelden voor het Amerikaanse zorgsysteem.",
      201901, "Ghodadra et al.", {"d": "retro", "n": 585, "mc": 1, "cmp": 1, "t": "B"}],
     ["Yttrium-90 Radioembolization Is Cost Effective in Intrahepatic Cholangiocarcinoma: A SEER Medicare Population Study",
      "Journal of Vascular and Interventional Radiology · 2019", GHO,
      "<b>Design:</b> retrospective cost-effectiveness analysis in the US SEER-Medicare database (1999 to 2012) of 585 patients with iCCA: 72 received chemotherapy with Y-90 radioembolisation and 513 chemotherapy alone. <b>Results:</b> median survival 1043 days (95% CI 894 to 1244) with radioembolisation versus 811 days (95% CI 705 to 925) with chemotherapy alone (p=0.02); on multivariable analysis a hazard ratio for progression of 0.76 (95% CI 0.59 to 0.97; p=0.029). The incremental cost-effectiveness ratio was USD 50,058.65 per life-year gained. <b>Caveat:</b> registry data without matching or randomisation; the combination group was slightly younger and selection may explain the difference. Costs apply to the US health system.",
      201901, "Ghodadra et al.", {"d": "retro", "n": 585, "mc": 1, "cmp": 1, "t": "B"}]),
    ('core',
     ["DEB-TACE with irinotecan versus C-TACE for unresectable intrahepatic cholangiocarcinoma: a prospective clinical study",
      "Frontiers in Bioengineering and Biotechnology · 2023", WAN,
      "<b>Opzet:</b> prospectieve studie (ChiCTR1900022856) waarin volgens het abstract 40 patiënten met biopsiebewezen niet-resectabel iCCA werden gerandomiseerd tussen DEB-TACE met irinotecan (20) en cTACE met irinotecan (20); primaire eindpunten objectieve respons en progressievrije overleving volgens mRECIST. <b>Resultaten:</b> respons na 1 maand 70% tegen 20% (p=0,001) en na 3 maanden 50% tegen 15% (p=0,018); mediane progressievrije overleving 8,0 tegen 3,0 maanden (p=0,042); mediane overleving 11,5 tegen 9,0 maanden, niet significant (p=0,280). Transaminasestijging vaker na DEB-TACE (20 van 20 tegen 15 van 20; p=0,047). <b>Kanttekening:</b> klein (20 per arm), met mRECIST-respons als surrogaateindpunt; te klein voor een uitspraak over overleving.",
      202301, "Wang et al.", {"d": "rct", "n": 40, "cmp": 1, "t": "C"}],
     ["DEB-TACE with irinotecan versus C-TACE for unresectable intrahepatic cholangiocarcinoma: a prospective clinical study",
      "Frontiers in Bioengineering and Biotechnology · 2023", WAN,
      "<b>Design:</b> prospective study (ChiCTR1900022856) in which, according to the abstract, 40 patients with biopsy-proven unresectable iCCA were randomised to DEB-TACE with irinotecan (20) or cTACE with irinotecan (20); primary endpoints objective response and progression-free survival by mRECIST. <b>Results:</b> response at 1 month 70% versus 20% (p=0.001) and at 3 months 50% versus 15% (p=0.018); median progression-free survival 8.0 versus 3.0 months (p=0.042); median survival 11.5 versus 9.0 months, not significant (p=0.280). Transaminase elevation more frequent after DEB-TACE (20 of 20 versus 15 of 20; p=0.047). <b>Caveat:</b> small (20 per arm), with mRECIST response as surrogate endpoint; too small for a conclusion on survival.",
      202301, "Wang et al.", {"d": "rct", "n": 40, "cmp": 1, "t": "C"}]),
    ('core',
     ["Downstaging with Radioembolization or Chemotherapy for Initially Unresectable Intrahepatic Cholangiocarcinoma",
      "Annals of Surgical Oncology · 2020", RIB,
      "<b>Opzet:</b> retrospectieve eencentrische studie (1997 tot 2017) bij 169 gereseceerde iCCA-patiënten: 137 met directe resectie en 32 na downstaging van aanvankelijk niet-resectabele ziekte (13 met chemotherapie, 19 met SIRT plus chemotherapie). <b>Resultaten:</b> mediane overleving 32,3 maanden (95%-BI 23,9 tot 40,7) na directe resectie tegen 45,9 maanden (95%-BI 32,3 tot 59,4) na downstaging (p=0,54); in de multivariabele analyse ging SIRT als downstaging samen met langere overleving (HR 0,34; 95%-BI 0,14 tot 0,84; p=0,019). <b>Kanttekening:</b> kleine downstaginggroep en alleen patiënten die uiteindelijk geopereerd werden; het SIRT-effect is een hypothese. De auteurs adviseren patiënten na de voorbehandeling opnieuw met de chirurg te bespreken.",
      202001, "Riby et al.", {"d": "retro", "n": 169, "mc": 0, "cmp": 1, "t": "B"}],
     ["Downstaging with Radioembolization or Chemotherapy for Initially Unresectable Intrahepatic Cholangiocarcinoma",
      "Annals of Surgical Oncology · 2020", RIB,
      "<b>Design:</b> retrospective single-centre study (1997 to 2017) of 169 resected iCCA patients: 137 with upfront resection and 32 after downstaging of initially unresectable disease (13 with chemotherapy, 19 with SIRT plus chemotherapy). <b>Results:</b> median survival 32.3 months (95% CI 23.9 to 40.7) after upfront resection versus 45.9 months (95% CI 32.3 to 59.4) after downstaging (p=0.54); on multivariable analysis SIRT as downstaging was associated with longer survival (HR 0.34; 95% CI 0.14 to 0.84; p=0.019). <b>Caveat:</b> small downstaging group and only patients who eventually underwent surgery; the SIRT effect is a hypothesis. The authors advise rediscussing patients with the surgeon after pretreatment.",
      202001, "Riby et al.", {"d": "retro", "n": 169, "mc": 0, "cmp": 1, "t": "B"}]),
    ('core',
     ["Influence of postoperative adjuvant transarterial chemoembolization on the prognosis of early-stage intrahepatic cholangiocarcinoma: a single center study",
      "Annals of Palliative Medicine · 2021", LIU,
      "<b>Opzet:</b> retrospectieve eencentrische cohortstudie (Shanghai Eastern Hepatobiliary Surgery Hospital, 2012 tot 2016) bij 269 patiënten met iCCA in TNM-stadium I na R0-resectie: 35 met en 234 zonder adjuvante TACE. <b>Resultaten:</b> mediane overleving van alle patiënten 66,8 maanden; geen langere overleving met TACE (p=0,7070) en een hoger recidiefpercentage (p=0,0328); adjuvante TACE was een onafhankelijke voorspeller van kortere recidiefvrije overleving (HR 1,88; 95%-BI 1,21 tot 2,93). <b>Kanttekening:</b> niet gerandomiseerd en niet gematcht, met een kleine TACE-groep; een ongunstige uitkomst voor adjuvante TACE in vroeg stadium.",
      202101, "Liu et al.", {"d": "retro", "n": 269, "mc": 0, "cmp": 1, "t": "C"}],
     ["Influence of postoperative adjuvant transarterial chemoembolization on the prognosis of early-stage intrahepatic cholangiocarcinoma: a single center study",
      "Annals of Palliative Medicine · 2021", LIU,
      "<b>Design:</b> retrospective single-centre cohort study (Shanghai Eastern Hepatobiliary Surgery Hospital, 2012 to 2016) of 269 patients with TNM stage I iCCA after R0 resection: 35 with and 234 without adjuvant TACE. <b>Results:</b> median survival of all patients 66.8 months; no longer survival with TACE (p=0.7070) and a higher recurrence rate (p=0.0328); adjuvant TACE was an independent predictor of shorter recurrence-free survival (HR 1.88; 95% CI 1.21 to 2.93). <b>Caveat:</b> not randomised and not matched, with a small TACE group; an unfavourable result for adjuvant TACE in early-stage disease.",
      202101, "Liu et al.", {"d": "retro", "n": 269, "mc": 0, "cmp": 1, "t": "C"}]),
    ('latest',
     ["Long-Term Outcomes of Transarterial Chemoembolization for Intrahepatic Cholangiocarcinoma: Overall Survival and Tumor Response",
      "Cureus · jan 2026", VOG,
      "<b>Opzet:</b> retrospectieve studie bij 339 patiënten met inoperabel iCCA dat niet reageerde op systemische therapie, behandeld met TACE. <b>Resultaten:</b> mediane overleving 10 maanden (95%-BI 8,4 tot 11,6), overleving na 12 en 24 maanden 43,9% en 14,3%. Respons volgens RECIST was te beoordelen bij 203 patiënten: stabiele ziekte 84,73%, partiële respons 7,88%, complete respons 0,49% en progressie 6,9%; lokale tumorcontrole 93,1%. <b>Kanttekening:</b> retrospectief, zonder vergelijkingsgroep en met onvolledige RECIST-gegevens; de lokale tumorcontrole bestaat vooral uit stabiele ziekte.",
      202601, "Vogl et al.", {"d": "retro", "n": 339, "cmp": 0, "t": "C"}],
     ["Long-Term Outcomes of Transarterial Chemoembolization for Intrahepatic Cholangiocarcinoma: Overall Survival and Tumor Response",
      "Cureus · Jan 2026", VOG,
      "<b>Design:</b> retrospective study of 339 patients with inoperable iCCA not responding to systemic therapy, treated with TACE. <b>Results:</b> median survival 10 months (95% CI 8.4 to 11.6), survival at 12 and 24 months 43.9% and 14.3%. Response by RECIST could be assessed in 203 patients: stable disease 84.73%, partial response 7.88%, complete response 0.49% and progression 6.9%; local tumour control 93.1%. <b>Caveat:</b> retrospective, without a comparison group and with incomplete RECIST data; local tumour control consists mainly of stable disease.",
      202601, "Vogl et al.", {"d": "retro", "n": 339, "cmp": 0, "t": "C"}]),
    ('latest',
     ["Clinical and dosimetric considerations for yttrium-90 glass microspheres radioembolization of intrahepatic cholangiocarcinoma, metastatic colorectal carcinoma, and metastatic neuroendocrine carcinoma: recommendations from an international multidisciplinary working group",
      "European Journal of Nuclear Medicine and Molecular Imaging · 2025", LAM,
      "<b>Opzet:</b> consensusaanbevelingen (Delphi-methode) van de TheraSphere Global Steering Committee, een internationale multidisciplinaire werkgroep, over patiëntselectie en dosimetrie bij radio-embolisatie met Y-90-glasmicrosferen buiten HCC, waaronder iCCA. <b>Inhoud:</b> aanbevelingen voor radiatiesegmentectomie en radiatielobectomie en voor dosimetrie met meerdere compartimenten, met dosisdrempels die de werkgroep zelf voorlopig noemt. <b>Betekenis:</b> praktische leidraad voor de planning van radio-embolisatie bij iCCA; een expertconsensus rond één product, geen bewijs voor uitkomsten.",
      202501, "Lam et al.", {"d": "review", "t": "B"}],
     ["Clinical and dosimetric considerations for yttrium-90 glass microspheres radioembolization of intrahepatic cholangiocarcinoma, metastatic colorectal carcinoma, and metastatic neuroendocrine carcinoma: recommendations from an international multidisciplinary working group",
      "European Journal of Nuclear Medicine and Molecular Imaging · 2025", LAM,
      "<b>Design:</b> consensus recommendations (Delphi method) of the TheraSphere Global Steering Committee, an international multidisciplinary working group, on patient selection and dosimetry for radioembolisation with Y-90 glass microspheres outside HCC, including iCCA. <b>Content:</b> recommendations for radiation segmentectomy and radiation lobectomy and for multicompartment dosimetry, with dose thresholds the group itself calls preliminary. <b>Meaning:</b> a practical guide for planning radioembolisation in iCCA; an expert consensus around a single product, not evidence for outcomes.",
      202501, "Lam et al.", {"d": "review", "t": "B"}]),
]
for lijst, rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    titels = {r[0].lower().rstrip('.') for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand and rn[0].lower().rstrip('.') not in titels:
        nl[lijst].append(rn)
        en[lijst].append(re_)

# Lopende studie NCT05286814: registratie-update 16 oktober 2026 (data/bronnen/trials.json)
for taal, oud, nieuw_ in ((nl, 'laatste registratie-update 10 juli 2026.', 'laatste registratie-update 16 oktober 2026.'),
                          (en, 'last registry update 10 July 2026.', 'last registry update 16 October 2026.')):
    for r in taal['ongoing']:
        if 'NCT05286814' in r[2] and oud in r[3]:
            r[3] = r[3].replace(oud, nieuw_)
            r[4] = 202610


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


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    raise KeyError(gid)


# (1) results[3]: gerandomiseerde DEB-TACE tegen cTACE erbij
vervang_lijst(nl['results'],
    "<b>TACE en TARE</b>: mediane overleving 14,2 en 13,5 maanden in een indirecte meta-analyse van 31 studies (Mosconi et al., CVIR 2021); binnen TACE respons 51,2% na DEB-TACE tegen 29,4% na cTACE, zonder aangetoond overlevingsverschil (He et al., J Cancer Res Clin Oncol 2023).",
    "<b>TACE en TARE</b>: mediane overleving 14,2 en 13,5 maanden in een indirecte meta-analyse van 31 studies (Mosconi et al., CVIR 2021); binnen TACE respons 51,2% na DEB-TACE tegen 29,4% na cTACE, zonder aangetoond overlevingsverschil (He et al., J Cancer Res Clin Oncol 2023); gerandomiseerd (40 patiënten) progressievrije overleving 8,0 tegen 3,0 maanden na DEB-TACE (p=0,042) (Wang et al., Front Bioeng Biotechnol 2023).")
vervang_lijst(en['results'],
    "<b>TACE and TARE</b>: median survival 14.2 and 13.5 months in an indirect meta-analysis of 31 studies (Mosconi et al., CVIR 2021); within TACE response 51.2% after DEB-TACE versus 29.4% after cTACE, without a demonstrated survival difference (He et al., J Cancer Res Clin Oncol 2023).",
    "<b>TACE and TARE</b>: median survival 14.2 and 13.5 months in an indirect meta-analysis of 31 studies (Mosconi et al., CVIR 2021); within TACE response 51.2% after DEB-TACE versus 29.4% after cTACE, without a demonstrated survival difference (He et al., J Cancer Res Clin Oncol 2023); randomised (40 patients) progression-free survival 8.0 versus 3.0 months after DEB-TACE (p=0.042) (Wang et al., Front Bioeng Biotechnol 2023).")

# (2) res_groepen lokaal: regel DEB-TACE en cTACE
for taal, oud, nieuw_ in (
    (nl, "Geen aangetoond overlevingsverschil; gepoolde analyse, 23 cohorten, 1091 patiënten (He et al., J Cancer Res Clin Oncol 2023)",
         "Geen aangetoond overlevingsverschil; gepoolde analyse, 23 cohorten, 1091 patiënten (He et al., J Cancer Res Clin Oncol 2023); gerandomiseerd, 40 patiënten: progressievrije overleving 8,0 tegen 3,0 maanden (p=0,042), overleving niet verschillend (p=0,280) (Wang et al., Front Bioeng Biotechnol 2023)"),
    (en, "No demonstrated survival difference; pooled analysis, 23 cohorts, 1091 patients (He et al., J Cancer Res Clin Oncol 2023)",
         "No demonstrated survival difference; pooled analysis, 23 cohorts, 1091 patients (He et al., J Cancer Res Clin Oncol 2023); randomised, 40 patients: progression-free survival 8.0 versus 3.0 months (p=0.042), survival not different (p=0.280) (Wang et al., Front Bioeng Biotechnol 2023)")):
    for r in groep(taal, 'lokaal').get('regels', []):
        if r.get('b') == oud:
            r['b'] = nieuw_

# (3) res_groepen chemo: vgl_sam TARE plus systemisch tegen systemisch, Medicare-analyse erbij
VS1 = 'tare+systemisch|systemisch'
s_nl = groep(nl, 'chemo')['vgl_sam'][VS1]
s_en = groep(en, 'chemo')['vgl_sam'][VS1]
if 'Ghodadra' not in s_nl['o']:
    s_nl['k'] = "In twee niet-gerandomiseerde cohorten langere overleving met SIRT bovenop chemotherapie; in het gecorrigeerde Franse cohort ook langere progressievrije overleving en vaker resectie (18,7% tegen 8,8%)."
    s_nl['o'] = s_nl['o'] + " In Amerikaanse Medicare-data mediaan 1043 tegen 811 dagen (p=0,02) (Ghodadra et al., JVIR 2019)."
    s_nl['b'] = "De auteurs noemen de combinatie kosteneffectief op basis van Amerikaanse Medicare-vergoedingen (Ghodadra et al., JVIR 2019)."
    s_nl['n'] = "Twee retrospectieve studies: in het Franse cohort (277 patiënten) werden in de chemotherapiegroep patiënten met meer dan 50% leverbetrokkenheid of extrahepatische metastasen uitgesloten; de Medicare-analyse (585 patiënten, 72 met radio-embolisatie) is niet gematcht. Gerandomiseerde bevestiging ontbreekt."
if 'Ghodadra' not in s_en['o']:
    s_en['k'] = "In two non-randomised cohorts, longer survival with SIRT added to chemotherapy; in the adjusted French cohort also longer progression-free survival and more resections (18.7% versus 8.8%)."
    s_en['o'] = s_en['o'] + " In US Medicare data median 1043 versus 811 days (p=0.02) (Ghodadra et al., JVIR 2019)."
    s_en['b'] = "The authors call the combination cost-effective based on US Medicare reimbursement (Ghodadra et al., JVIR 2019)."
    s_en['n'] = "Two retrospective studies: in the French cohort (277 patients), patients with more than 50% liver involvement or extrahepatic metastases were excluded from the chemotherapy group; the Medicare analysis (585 patients, 72 with radioembolisation) is not matched. Randomised confirmation is lacking."
# zelfde paar in de platte vgl_sam (vier zinnen, hooguit 60 woorden)
nl['vgl_sam'][VS1] = "In het gecorrigeerde Franse cohort (277 patiënten) gaf SIRT bovenop eerstelijns chemotherapie langere progressievrije overleving (HR 0,54), na IPTW ook langere totale overleving (HR 0,70) (Adamus et al., JHEP Rep 2025); in Medicare-data mediaan 1043 tegen 811 dagen (p=0,02), zonder matching (Ghodadra et al., JVIR 2019). Niet gerandomiseerd."
en['vgl_sam'][VS1] = "In the adjusted French cohort (277 patients), SIRT added to first-line chemotherapy gave longer progression-free survival (HR 0.54), after IPTW also longer overall survival (HR 0.70) (Adamus et al., JHEP Rep 2025); in Medicare data median 1043 versus 811 days (p=0.02), without matching (Ghodadra et al., JVIR 2019). Not randomised."

# (4) res_groepen adj en platte vgl_sam: adjuvante TACE in stadium I
VS2 = 'tace+chirurgie|chirurgie'
a_nl = groep(nl, 'adj')['vgl_sam'][VS2]
a_en = groep(en, 'adj')['vgl_sam'][VS2]
if 'Ann Palliat Med' not in a_nl['o']:
    a_nl['k'] = "Tegenstrijdig: een meta-analyse wijst op langere overleving met adjuvante TACE, drie cohorten vonden geen overlevingswinst en twee een hoger recidiefrisico."
    a_nl['o'] = a_nl['o'].rstrip('.') + "; in stadium I geen verschil (p=0,7070) (Liu et al., Ann Palliat Med 2021)."
    a_nl['p'] = a_nl['p'].rstrip('.') + "; in stadium I kortere recidiefvrije overleving met TACE (HR 1,88; 95%-BI 1,21 tot 2,93) (Liu et al., Ann Palliat Med 2021)."
    a_nl['n'] = a_nl['n'].rstrip('.') + "; het stadium I-cohort (269 patiënten, 35 met TACE) is niet gematcht."
if 'Ann Palliat Med' not in a_en['o']:
    a_en['k'] = "Conflicting: a meta-analysis points to longer survival with adjuvant TACE, three cohorts found no survival benefit and two a higher recurrence risk."
    a_en['o'] = a_en['o'].rstrip('.') + "; in stage I no difference (p=0.7070) (Liu et al., Ann Palliat Med 2021)."
    a_en['p'] = a_en['p'].rstrip('.') + "; in stage I shorter recurrence-free survival with TACE (HR 1.88; 95% CI 1.21 to 2.93) (Liu et al., Ann Palliat Med 2021)."
    a_en['n'] = a_en['n'].rstrip('.') + "; the stage I cohort (269 patients, 35 with TACE) is not matched."
nl['vgl_sam'][VS2] = "Tegenstrijdig: een meta-analyse vond voor adjuvante TACE een HR voor overleving van 0,56 (Ke et al., PLoS One 2020), maar na matching was de 5-jaarsoverleving gelijk (38,4% tegen 36,0%; Li et al., Oncologist 2015) en in twee cohorten steeg het recidiefrisico (HR 1,53 en 1,88; Liu et al., J Hepatocell Carcinoma 2025; Liu et al., Ann Palliat Med 2021)."
en['vgl_sam'][VS2] = "Conflicting: a meta-analysis found an HR for survival of 0.56 for adjuvant TACE (Ke et al., PLoS One 2020), but after matching 5-year survival was similar (38.4% versus 36.0%; Li et al., Oncologist 2015) and in two cohorts recurrence risk rose (HR 1.53 and 1.88; Liu et al., J Hepatocell Carcinoma 2025; Liu et al., Ann Palliat Med 2021)."

# vgl_res en vgl_pop voor de twee nieuwe vergelijkende studies
for taal, k, tekst in (
    (nl, norm(GHO), "Mediane overleving 1043 tegen 811 dagen (p=0,02); volgens de auteurs kosteneffectief; registerdata zonder matching."),
    (en, norm(GHO), "Median survival 1043 versus 811 days (p=0.02); cost-effective according to the authors; registry data without matching."),
    (nl, norm(LIU), "Stadium I (35 met en 234 zonder TACE): geen langere overleving (p=0,7070); TACE onafhankelijk geassocieerd met kortere recidiefvrije overleving (HR 1,88; 95%-BI 1,21 tot 2,93)."),
    (en, norm(LIU), "Stage I (35 with and 234 without TACE): no longer survival (p=0.7070); TACE independently associated with shorter recurrence-free survival (HR 1.88; 95% CI 1.21 to 2.93).")):
    taal['vgl_res'].setdefault(k, tekst)
for taal in (nl, en):
    taal['vgl_pop'].setdefault(norm(GHO), 'chemo')
    taal['vgl_pop'].setdefault(norm(LIU), 'adj')

# auteurs en landen (alleen wat op het record gelezen is)
d.setdefault('auteurs', {})
d['auteurs'].setdefault(norm(VOG), ["Vogl TJ", "Hillebrand A", "Bielfeldt J", "Adwan H"])
d['auteurs'].setdefault(norm(WAN), ["Wang J", "Xue Y", "Liu R", "Wen Z", "Ma Z", "Yang X", "Yu L", "Yang B", "Xie H"])
d.setdefault('landen', {})
d['landen'].setdefault(norm(VOG), ["Duitsland"])

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 3. gezien.json ----------
titels = {}
for f in sorted(glob.glob('data/archief/screening/*.json')):
    for x in laad(f)['items']:
        if x.get('doi'):
            titels[x['doi'].lower()] = x.get('titel')
for x in laad('data/archief/gemist.json')['items']:
    if x.get('doi'):
        titels.setdefault(x['doi'].lower(), x.get('titel'))
for x in laad('data/bronnen/nieuw.json')['items']:
    if x.get('doi'):
        titels[x['doi'].lower()] = x.get('titel')
for x in laad('data/kandidaten.json')['kandidaten']:
    if x.get('doi'):
        titels.setdefault(x['doi'].lower(), x.get('titel'))

G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G}


def gz(doi, besluit, reden, bron='archief', kaart=K):
    doi = doi.lower()
    if doi in al:
        return
    G.append({"doi": doi, "titel": titels.get(doi) or '', "datum": DATUM, "kaart": kaart,
              "besluit": besluit, "reden": reden, "bron": bron})
    al.add(doi)


# opgenomen
gz('10.1016/j.jvir.2018.07.033', 'opgenomen', 'SEER-Medicare, 585 patiënten, chemotherapie met TARE tegen chemotherapie alleen; overleving en kosteneffectiviteit; geverifieerd in abstract; core')
gz('10.3389/fbioe.2022.1112500', 'opgenomen', 'gerandomiseerd (40 patiënten) volgens abstract, screening noemde prosp n=20; DEB-TACE tegen cTACE; geverifieerd; core', bron='archief')
gz('10.1245/s10434-020-08486-7', 'opgenomen', 'downstaging met SIRT of chemotherapie tegen directe resectie, 169 patiënten; geverifieerd; core')
gz('10.21037/apm-20-1337', 'opgenomen', 'adjuvante TACE stadium I, 269 patiënten, ongunstig (HR 1,88 recidief); geverifieerd; core')
gz('10.7759/cureus.101629', 'opgenomen', 'grootste TACE-serie na systemische therapie (339); geverifieerd; latest', bron='nieuw')
gz('10.1007/s00259-025-07229-8', 'opgenomen', 'consensus dosimetrie glas-Y-90 bij iCCA als overzichtsartikel; latest; staat ook op crc-tare', bron='kandidaten')

# nieuw.json
for doi, b, r in [
    ('10.3390/cancers18142283', 'gezien_archief', 'narratief overzicht IR bij primaire levertumoren, geen eigen data'),
    ('10.1200/jco.2026.44.16_suppl.2600', 'afgewezen', 'buiten kaart: HAIC met immuuntherapie, eenarmig congresabstract (31 patiënten)'),
    ('10.1111/jgh.70357', 'gezien_archief', 'breed narratief overzicht iCCA, geen nieuwe primaire studies'),
    ('10.15403/jgld-6761', 'gezien_archief', 'narratief overzicht conversietherapie, geen eigen data'),
    ('10.3389/fsurg.2026.1835187', 'afgewezen', 'case report: drie patiënten, intraoperatieve IRE'),
    ('10.1007/s12029-026-01398-x', 'gezien_archief', 'narratief overzicht TARE bij iCCA; getallen uit primaire studies die al op de pagina staan (CIRT, MISPHEC); referenties niet nagelopen (OpenAlex niet geprobeerd)'),
    ('10.1016/j.jhepr.2026.101830', 'afgewezen', 'zwak bewijs: zes patiënten, levertransplantatie na SIRT en chemotherapie'),
    ('10.1200/jco.2026.44.16_suppl.e16185', 'uitgesteld', 'congresabstract, gematcht 31 tegen 31, gemengde locoregionale therapie (14 SIRT, 14 radiotherapie); wacht op volledige publicatie'),
    ('10.1111/1754-9485.70107', 'afgewezen', 'zwak bewijs: prognostische factor (hemoglobine) in een bestaand cohort van 136'),
    ('10.1007/s00259-026-08301-7', 'afgewezen', 'zwak bewijs: dosimetrie, 32 patiënten, eencentrisch'),
    ('10.1001/jamasurg.2026.4971', 'gezien_archief', 'narratief overzicht iCCA in JAMA Surgery, geen eigen data'),
    ('10.5582/ddt.2026.01007', 'afgewezen', 'geen getallen in abstract'),
    ('10.1186/s12885-026-15884-9', 'afgewezen', 'zwak bewijs: ongecorrigeerd, onwaarschijnlijke getallen (1-jaarsoverleving 0% na cTACE bij mediaan 11 maanden, HR 0,072)'),
    ('10.1016/j.jvir.2026.108278', 'afgewezen', 'dubbel: congresabstract van de hemoglobinestudie (J Med Imaging Radiat Oncol 2026)'),
    ('10.1200/jco.2026.44.16_suppl.4164', 'afgewezen', 'zwak bewijs: congresabstract, eenarmig, 20 patiënten'),
    ('10.1200/jco.2026.44.16_suppl.e16169', 'afgewezen', 'buiten kaart: HAIC, eenarmig congresabstract (17 patiënten)'),
    ('10.1200/jco.2026.44.19_suppl.108', 'afgewezen', 'buiten kaart: HAIC, congresabstract (10 patiënten)'),
    ('10.1007/s00262-026-04517-6', 'afgewezen', 'zwak bewijs: gemengde locoregionale therapie (radiotherapie, HAIC, TACE), effect niet toe te wijzen aan TACE'),
    ('10.1007/s00259-026-07996-y', 'afgewezen', 'zwak bewijs: histopathologie, 20 patiënten'),
    ('10.2174/0113816128441565260128083741', 'gezien_archief', 'narratief overzicht neoadjuvante strategieën'),
    ('10.3348/kjr.2025.1558', 'afgewezen', 'zwak bewijs: technische haalbaarheid zonder longshuntmeting, 23 patiënten'),
    ('10.1016/j.suronc.2026.102505', 'afgewezen', 'case report'),
    ('10.1158/0008-5472.can-25-5082', 'afgewezen', 'geen IR: basaal onderzoek'),
    ('10.1245/s10434-026-19540-1', 'afgewezen', 'buiten IR: registerstudie naar bespreking in expertcentra, niet specifiek voor TARE of TACE'),
    ('10.3892/ol.2026.15899', 'afgewezen', 'case report'),
    ('10.1093/oncolo/oyag409', 'afgewezen', 'case report'),
    ('10.3389/fonc.2026.1935499', 'afgewezen', 'case report'),
    ('10.3389/fonc.2026.1860896', 'afgewezen', 'case report'),
    ('10.3389/fonc.2026.1722347', 'afgewezen', 'case report'),
]:
    gz(doi, b, r, bron='nieuw')

# archief niveau B
for doi, b, r in [
    ('10.1177/17562848251360114', 'gezien_archief', 'DEB-TACE met of zonder PTCD bij icterus, 209 patiënten, ongecorrigeerd; past eerder bij galwegdrainage'),
    ('10.1016/j.jvir.2023.05.026', 'gezien_archief', 'prospectief, 24 patiënten eerstelijns glas-Y-90; klein, meta-analyses op de pagina dekken dit'),
    ('10.1245/s10434-017-6110-1', 'gezien_archief', 'resectie tegen intra-arteriële therapie bij multifocaal iCCA (57 tegen 59), groepen zeer ongelijk en niet gematcht, IAT gemengd (41 TACE, 16 HAI-pomp, 2 TARE); te zwak als vergelijking'),
    ('10.1016/j.ejso.2013.03.010', 'afgewezen', 'geen getallen voor de TACE-groep in abstract'),
    ('10.7150/jca.67523', 'gezien_archief', 'DEB-TACE tegen cTACE retrospectief (89); gerandomiseerde studie van Wang et al. en de gepoolde analyse van He et al. op de pagina'),
    ('10.2217/hep-2017-0005', 'afgewezen', 'zwak bewijs: TACE tegen TARE, 40 patiënten, eencentrisch retrospectief'),
    ('10.1007/s00270-022-03183-2', 'gezien_archief', 'eenarmige serie, 136 patiënten; gedekt door meta-analyses op de pagina'),
    ('10.2967/jnumed.122.264598', 'gezien_archief', 'eenarmige multicentrische serie, 128 patiënten; gedekt door meta-analyses'),
    ('10.1007/s00270-020-02569-4', 'gezien_archief', 'eenarmige multicentrische serie, 81 patiënten; gedekt door meta-analyses'),
    ('10.1007/s00270-025-04262-w', 'gezien_archief', 'eenarmige eencentrische serie resin-Y-90, 72 patiënten'),
    ('10.1016/j.jvir.2018.04.001', 'gezien_archief', 'eenarmige serie glas-Y-90, 85 patiënten'),
    ('10.1007/s00259-019-04427-z', 'gezien_archief', 'dosimetrie partitiemodel tegen BSA (14,9 tegen 5,5 maanden), 58 patiënten; partitiemodel staat al op de pagina via CIRT'),
    ('10.1111/liv.12364', 'gezien_archief', 'adjuvante TACE na resectie, alleen p-waarden in abstract; zelfde boodschap als Liu et al. 2021 (opgenomen)'),
    ('10.1002/onco.13893', 'afgewezen', 'buiten kaart: gecombineerd HCC-CC, registerstudie zonder IR'),
    ('10.1097/meg.0b013e328364130f', 'afgewezen', 'geen IR: prognostische waarde van GGT'),
    ('10.1016/j.adro.2022.100948', 'afgewezen', 'zwak bewijs: gemengde primaire levertumoren, dosisescalatie, 15 patiënten'),
    ('10.1159/000500894', 'gezien_archief', 'real-world cholangiocarcinoom gemengd, locoregionale therapie niet apart'),
    ('10.21037/hbsn.2016.11.02', 'gezien_archief', 'narratief overzicht'),
    ('10.1016/j.jvir.2015.01.029', 'afgewezen', 'buiten kaart: techniekpilot antirefluxkatheter, negen patiënten'),
    ('10.1148/radiol.2018180450', 'afgewezen', 'beeldvorming als voorspeller, geen behandeluitkomst'),
    ('10.1259/bjr.20230079', 'afgewezen', 'zwak bewijs: 32 patiënten, TACE met lenvatinib met of zonder PD-1-remmer'),
    ('10.4254/wjh.v15.i12.1284', 'gezien_archief', 'narratief overzicht'),
    ('10.1177/15330338231155690', 'gezien_archief', 'eenarmige serie Bologna, 49 patiënten'),
    ('10.21037/jgo-23-210', 'afgewezen', 'zwak bewijs: dosisdrempel, 20 patiënten'),
    ('10.1016/j.jvir.2022.12.017', 'afgewezen', 'zwak bewijs: 13 patiënten'),
    ('10.1007/s00270-021-02834-0', 'gezien_archief', 'dosisresponsdrempels, 38 patiënten'),
    ('10.1038/s41598-021-88426-x', 'afgewezen', 'beeldvorming als voorspeller'),
    ('10.3390/jcm9010056', 'gezien_archief', 'prognostische factoren na TARE, 46 patiënten'),
    ('10.1016/j.nucmedbio.2018.01.001', 'afgewezen', 'zwak bewijs: dosimetrie, tien patiënten'),
    ('10.4274/dir.2024.242929', 'afgewezen', 'zwak bewijs: ontstekingsmarkers als voorspeller'),
    ('10.1155/2016/8732521', 'gezien_archief', 'gemengde lokale en locoregionale behandelingen, niet per techniek'),
    ('10.1097/rlu.0000000000000904', 'gezien_archief', 'SIRT met chemotherapie vergeleken met historische ABC-02-gegevens, geen eigen controlegroep'),
    ('10.21037/jgo.2016.11.08', 'gezien_archief', 'narratief overzicht SIR-Spheres'),
    ('10.1259/bjr.20160247', 'afgewezen', 'zwak bewijs: tien patiënten'),
    ('10.1155/2012/190708', 'gezien_archief', 'gemengd intra- en extrahepatisch, PDT of TACE met chemotherapie, ongecorrigeerd'),
    ('10.1016/j.jvir.2013.02.031', 'gezien_archief', 'eenarmige serie, 46 patiënten, historisch'),
    ('10.1002/cncr.23818', 'gezien_archief', 'pilot, 24 patiënten, opgevolgd door grotere serie'),
    ('10.1007/s00270-011-0142-x', 'gezien_archief', 'eenarmige serie, 33 patiënten, historisch'),
    ('10.2147/ott.s79316', 'gezien_archief', 'TACE bij galwegcarcinoom gemengd, 65 patiënten'),
    ('10.1007/s11605-007-0312-y', 'gezien_archief', 'kleine historische serie gemcitabine-TACE'),
    ('10.7150/jca.39410', 'gezien_archief', 'eenarmige DEB-TACE-serie, 88 patiënten'),
    ('10.1007/s00270-020-02577-4', 'afgewezen', 'commentaar zonder eigen data'),
    ('10.1177/15533506251317283', 'afgewezen', 'zwak bewijs: 15 patiënten'),
    ('10.1007/s00259-025-07641-0', 'afgewezen', 'zwak bewijs: histopathologie, 18 patiënten'),
    ('10.1007/s00330-025-11349-y', 'afgewezen', 'prognostische factor (sarcopenie), gemengde tumoren'),
    ('10.1007/s00259-024-07034-9', 'afgewezen', 'techniek: PET-dosimetrie, geen behandeluitkomst'),
    ('10.1200/jco.2013.31.15_suppl.e15141', 'afgewezen', 'congresabstract, responscriteria'),
    ('10.1148/radiol.12112142', 'afgewezen', 'beeldvorming als responsmaat, 29 patiënten'),
    ('10.1385/ijgc:37:1:27', 'afgewezen', 'case report: acht patiënten gecombineerd HCC-CC'),
    ('10.1089/cbr.2012.1455', 'afgewezen', 'buiten kaart: gemengde levermetastasen, negen cholangiocarcinomen'),
]:
    gz(doi, b, r)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('9c67b3db17', "51,2% en 29,4% horen niet bij Mosconi et al. maar bij He et al., J Cancer Res Clin Oncol 2023 (10.1007/s00432-022-04485-1), die de regel ook noemt; abstract: 'The pooled objective response rate (ORR) for c-TACE and DEB-TACE treating ICC was 29.4% ... and 51.2%'."),
    ('09a12f2905', "5,9% hoort niet bij MISPHEC maar bij Cocozza et al., CVIR 2024 (10.1007/s00270-024-03825-7), die de regel ook noemt; abstract: 'About 45.7% of patients experienced adverse events, but only 5.9% were severe'."),
    ('eee627b4ad', "77,5% hoort niet bij Nieuwenhuizen et al. (Curr Oncol Rep 2022) maar bij van der Lei et al., CVIR 2026 (10.1007/s00270-026-04617-x), die de regel ook noemt; abstract: 'Tumours ≤ 3cm demonstrated superior LTPFS ... with 1, 2 and 3-year LTPFS rates of 77.5%, 63.8%, and 60.3%'."),
    ('74769d5612', "Beoordeeld: eenarmig congresabstract over HAIC met immuuntherapie (31 patiënten), geen gerandomiseerde studie of meta-analyse; afgewezen in gezien.json."),
    ('bd99cef296', "Beoordeeld: breed narratief overzicht zonder nieuwe primaire studies; gezien_archief."),
    ('f47d7f6d18', "Beoordeeld en opgenomen in latest (Vogl et al., Cureus 2026, 339 patiënten)."),
    ('33a0dddb73', "Beoordeeld: narratief overzicht; getallen komen uit CIRT en MISPHEC die al op de pagina staan; gezien_archief."),
    ('109ad85df6', "Buiten deze pagina: adjuvante HAI-pomp bij colorectale levermetastasen (congresabstract zonder abstracttekst); niet in gezien.json gezet zodat de colorectale pagina's het kunnen oppakken."),
    ('a651d270e5', "Beoordeeld: retrospectief congresabstract, gematcht 31 tegen 31, gemengde locoregionale therapie; uitgesteld tot volledige publicatie."),
    ('ea02ac3d41', "Herhaalbaar staat ingevuld (Hyder et al., mediaan 2 sessies); voor opname, verdoving en herstel staat in geen enkel abstract op de pagina een letterlijke waarde. Volledige tekst van CIRT (Springer) ophalen werd niet toegestaan; velden bewust leeg gelaten."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json: alleen herhaalbaar, met tweede letterlijke bron in de toelichting ----------
B = laad('pipeline/belasting.json')
h = B['kaarten'][K]['herhaalbaar']
if h.get('waarde') == 'ja' and 'Park' not in h.get('toelichting', ''):
    h['toelichting'] = h['toelichting'] + " (Hyder et al.); TACE: \"The median number of sessions per patient was 2.5 (range 1-17 sessions) in the TACE group\" (Park et al., Clin Radiol 2011)"
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u in (GHO, WAN, RIB, LIU, VOG):
    k = norm(u)
    if k not in P['pubs']:
        P['pubs'][k] = {"geen": True, "door": door}
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, reden in (
    (GHO, ['tare+systemisch', 'systemisch'], 'chemotherapie met radio-embolisatie tegenover chemotherapie alleen (SEER-Medicare)'),
    (LIU, ['tace+chirurgie', 'chirurgie'], 'adjuvante TACE na R0-resectie tegenover resectie alleen, stadium I'),
    (WAN, [], 'DEB-TACE tegenover cTACE, techniek binnen dezelfde behandeling'),
    (RIB, [], 'resectie na downstaging tegenover directe resectie; andere populaties, geen vergelijking van IR-behandelingen'),
    (VOG, [], 'eenarmige TACE-serie'),
):
    k = norm(u)
    if k not in V['pubs']:
        V['pubs'][k] = {"vs": vs, "reden": reden, "door": "kaartenronde " + K + " " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
