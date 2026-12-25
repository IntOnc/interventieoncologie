#!/usr/bin/env python3
# Kaartenronde 2026-12-25 (zuinig), pagina hcc-ablatie (thermale ablatie bij HCC).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
# Zet NIET 'bijgewerkt', nagelopen.json of status.json: dat doet de hoofdronde.
#
# Bronnen van nieuwe getallen (letterlijk in de abstracts in het repo):
# - Cheng et al., JAMA 2008 (10.1001/jama.299.14.1669; data/archief/screening/2008.json):
#   291 patiënten, mediane overleving 37/24/22 maanden, HR 1,88 en 1,87, respons 54% tegen 35% en 36%.
# - Livraghi et al., Hepatology 2008 (10.1002/hep.21933; screening 2008): 218 patiënten, 216 (97,2%), 0%, 1,8%, 68,5%.
# - Decraecker et al., J Liver Cancer 2026 (10.17998/jlc.2026.04.24; data/bronnen/nieuw.json):
#   10.810 patiënten, 90%/78% tegen 88%/80%, mediaan 56 tegen 75 maanden, 20 tegen 29 maanden, 27% tegen 39%.
# - Delvecchio et al., Surg Endosc 2024 en Conticchio et al., World J Gastroenterol 2021 (abstracts.json): opnameduur.
import json, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-25'
K = 'hcc-ablatie'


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


def vervang_in(obj, sleutel, oud, nieuw_, label=''):
    """Vervang een deelstring in obj[sleutel]; idempotent."""
    t = obj[sleutel]
    if oud in t:
        obj[sleutel] = t.replace(oud, nieuw_)
        return True
    if nieuw_ and nieuw_ in t:
        return True
    print('NIET GEVONDEN:', label, str(oud)[:90])
    return False


def rij(taal, url):
    for L in ('core', 'latest'):
        for r in taal[L]:
            if norm(r[2]) == norm(url):
                return r
    return None


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in latest ----------
CHENG = 'https://doi.org/10.1001/jama.299.14.1669'
LIVR = 'https://doi.org/10.1002/hep.21933'
DECR = 'https://doi.org/10.17998/jlc.2026.04.24'
nieuw = [
    (
        ["Chemoembolization combined with radiofrequency ablation for patients with hepatocellular carcinoma larger than 3 cm: a randomized controlled trial",
         "JAMA · 2008", CHENG,
         "<b>Opzet:</b> gerandomiseerde trial in één Chinees centrum (januari 2001 tot mei 2004) bij 291 opeenvolgende patiënten met HCC groter dan 3 cm: TACE plus RFA (96), TACE alleen (95) of RFA alleen (100); primair eindpunt overleving. <b>Resultaten:</b> na een mediane follow-up van 28,5 maanden mediane overleving 37 maanden na TACE plus RFA, 24 na TACE alleen en 22 na RFA alleen; betere overleving met de combinatie dan met RFA alleen (HR 1,88; 95% BI 1,34 tot 2,65; p<0,001) en dan met TACE alleen (HR 1,87; 95% BI 1,33 tot 2,63; p<0,001), ook bij een solitair HCC tegenover RFA alleen (HR 2,50; 95% BI 1,42 tot 4,42; p=0,001). Objectieve respons van ten minste 6 maanden 54% tegen 35% (TACE) en 36% (RFA). <b>Betekenis:</b> een vroege RCT die laat zien dat RFA alleen bij HCC boven 3 cm tekortschiet en dat TACE erbij de overleving verlengt. Wel één centrum en RFA-techniek uit 2001 tot 2004; het abstract noemt geen bovengrens voor de tumorgrootte en geen complicaties.",
         200804, "Cheng et al.", {"d": "rct", "n": 291, "cmp": 1, "t": "A"}],
        ["Chemoembolization combined with radiofrequency ablation for patients with hepatocellular carcinoma larger than 3 cm: a randomized controlled trial",
         "JAMA · 2008", CHENG,
         "<b>Design:</b> randomised trial at a single Chinese centre (January 2001 to May 2004) of 291 consecutive patients with HCC larger than 3 cm: TACE plus RFA (96), TACE alone (95) or RFA alone (100); primary end point survival. <b>Results:</b> after a median follow-up of 28.5 months, median survival was 37 months after TACE plus RFA, 24 after TACE alone and 22 after RFA alone; better survival with the combination than with RFA alone (HR 1.88; 95% CI 1.34 to 2.65; p<0.001) and than with TACE alone (HR 1.87; 95% CI 1.33 to 2.63; p<0.001), also for a solitary HCC against RFA alone (HR 2.50; 95% CI 1.42 to 4.42; p=0.001). Objective response sustained for at least 6 months 54% versus 35% (TACE) and 36% (RFA). <b>Significance:</b> an early RCT showing that RFA alone falls short for HCC above 3 cm and that adding TACE prolongs survival. However, a single centre and RFA technique from 2001 to 2004; the abstract gives no upper size limit and no complications.",
         200804, "Cheng et al.", {"d": "rct", "n": 291, "cmp": 1, "t": "A"}],
    ),
    (
        ["Sustained complete response and complications rates after radiofrequency ablation of very early hepatocellular carcinoma in cirrhosis: Is resection still the treatment of choice?",
         "Hepatology · 2008", LIVR,
         "<b>Opzet:</b> serie van 218 patiënten met cirrose en één HCC van 2,0 cm of kleiner (zeer vroeg stadium, T1) die RFA kregen; primaire eindpunten waren aanhoudende volledige lokale respons en het aantal complicaties, secundair de 5-jaarsoverleving bij de 100 patiënten van wie de tumor als mogelijk resectabel gold. <b>Resultaten:</b> na een mediane follow-up van 31 maanden aanhoudende volledige respons bij 216 patiënten (97,2%); bij de overige werd ethanolinjectie, chemo-embolisatie of resectie als redding gebruikt. Perioperatieve sterfte 0%, majeure complicaties 1,8% en 5-jaarsoverleving 68,5%. <b>Betekenis:</b> een mijlpaal voor ablatie als eerste keus bij een solitair HCC tot 2 cm; de auteurs concluderen dat RFA dan de behandeling van keuze kan zijn, ook als resectie mogelijk is. Zonder eigen vergelijkingsgroep: de vergelijking met resectie steunt op de literatuur, en de aantallen in het abstract tellen niet sluitend op.",
         200801, "Livraghi et al.", {"d": "serie", "n": 218, "t": "A"}],
        ["Sustained complete response and complications rates after radiofrequency ablation of very early hepatocellular carcinoma in cirrhosis: Is resection still the treatment of choice?",
         "Hepatology · 2008", LIVR,
         "<b>Design:</b> series of 218 patients with cirrhosis and a single HCC of 2.0 cm or smaller (very early stage, T1) treated with RFA; primary end points were sustained complete local response and the rate of complications, secondary end point 5-year survival in the 100 patients whose tumour was considered potentially operable. <b>Results:</b> after a median follow-up of 31 months, sustained complete response in 216 patients (97.2%); in the others ethanol injection, chemoembolisation or resection was used as salvage. Perioperative mortality 0%, major complications 1.8% and 5-year survival 68.5%. <b>Significance:</b> a milestone for ablation as first choice in a solitary HCC up to 2 cm; the authors conclude that RFA can then be the treatment of choice, even when resection is possible. Without its own comparison group: the comparison with resection rests on the literature, and the numbers in the abstract do not add up exactly.",
         200801, "Livraghi et al.", {"d": "serie", "n": 218, "t": "A"}],
    ),
    (
        ["Outcomes of early-stage hepatocellular carcinoma patients treated by resection or ablation: real-life data from the French Administrative Health Care database",
         "Journal of Liver Cancer · 2026", DECR,
         "<b>Opzet:</b> retrospectieve analyse van de Franse landelijke zorgdatabase (SNDS) van alle patiënten met percutane ablatie of resectie als eerste behandeling voor HCC (januari 2014 tot december 2021): 10.810 patiënten, 5488 met ablatie en 5322 met resectie; primair eindpunt totale overleving, secundair de volgende behandelingen. <b>Resultaten:</b> overleving na 1 en 2 jaar 90% en 78% na ablatie (mediaan 56 maanden; 95% BI 54 tot 58) en 88% en 80% na resectie (mediaan 75 maanden; 95% BI 72 tot 79); mediane tijd tot een volgende behandeling of overlijden 20 tegen 29 maanden; 27% na ablatie en 39% na resectie kreeg geen verdere behandeling. <b>Betekenis:</b> grote Europese praktijkgegevens met een gunstige overleving na beide behandelingen, volgens de auteurs ook door herhaalde behandeling bij recidief. Niet gecorrigeerd voor verschillen tussen de groepen (tumorgrootte, leverfunctie, leeftijd), dus geen vergelijking van de behandelingen zelf; een administratieve database geeft geen lokale controle of complicaties.",
         202605, "Decraecker et al.", {"d": "retro", "n": 10810, "mc": 1, "cmp": 1, "t": "B"}],
        ["Outcomes of early-stage hepatocellular carcinoma patients treated by resection or ablation: real-life data from the French Administrative Health Care database",
         "Journal of Liver Cancer · 2026", DECR,
         "<b>Design:</b> retrospective analysis of the French national health data system (SNDS) of all patients with percutaneous ablation or resection as first-line treatment for HCC (January 2014 to December 2021): 10,810 patients, 5488 with ablation and 5322 with resection; primary end point overall survival, secondary end points subsequent treatments. <b>Results:</b> survival at 1 and 2 years 90% and 78% after ablation (median 56 months; 95% CI 54 to 58) and 88% and 80% after resection (median 75 months; 95% CI 72 to 79); median time to next treatment or death 20 versus 29 months; 27% after ablation and 39% after resection received no further therapy. <b>Significance:</b> large European real-world data with favourable survival after both treatments, according to the authors also because of repeated treatment of recurrence. Not adjusted for differences between the groups (tumour size, liver function, age), so not a comparison of the treatments themselves; an administrative database gives no local control or complications.",
         202605, "Decraecker et al.", {"d": "retro", "n": 10810, "mc": 1, "cmp": 1, "t": "B"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['latest'].append(rn)
        en['latest'].append(re_)

# vgl_res en vgl_pop: Cheng (groot); vgl_pop voor drie vergelijkende studies zonder groep
CK = norm(CHENG)
nl['vgl_res'].setdefault(CK, "Groter dan 3 cm: <span class=\"irplus\">mediane overleving 37 maanden met TACE plus RFA tegen 22 met RFA alleen</span> (HR 1,88; p<0,001); één centrum, 2001 tot 2004.")
en['vgl_res'].setdefault(CK, "Larger than 3 cm: <span class=\"irplus\">median survival 37 months with TACE plus RFA versus 22 with RFA alone</span> (HR 1.88; p<0.001); single centre, 2001 to 2004.")
for taal in (nl, en):
    for u, g in ((CK, 'groot'), ('doi.org/10.1016/j.clinre.2025.102750', 'recidief'),
                 ('doi.org/10.3389/fonc.2026.1967337', 'klein'), ('doi.org/10.1111/jgh.12791', 'alg')):
        taal['vgl_pop'].setdefault(u, g)

# ---------- 2. Samenvattingen: getallen die niet letterlijk in het abstract staan, en NL/EN-verschillen ----------
# Peddu et al. (CVIR Oncology 2025): 3,6% majeur en 47 van 56 waren berekend
P_nl, P_en = rij(nl, 'https://doi.org/10.1007/s44343-025-00018-y'), rij(en, 'https://doi.org/10.1007/s44343-025-00018-y')
vervang_in(P_nl, 3, "een radiologisch complete respons werd bereikt na 47 van 56 procedures (83,9 procent)",
           "een radiologisch complete respons werd bereikt na 83,9 procent van de procedures", 'Peddu nl')
vervang_in(P_nl, 3, "Complicaties traden op bij 10,7 procent (6 van 56) met 3,6 procent majeur (Clavien-Dindo graad 3 of hoger).",
           "Complicaties traden op bij 10,7 procent (6 van 56), waarvan 2 graad IIIa (Clavien-Dindo).", 'Peddu nl')
vervang_in(P_en, 3, "radiological complete response was achieved after 47 of 56 procedures (83.9 percent)",
           "radiological complete response was achieved after 83.9 percent of procedures", 'Peddu en')
vervang_in(P_en, 3, "Complications occurred in 10.7 percent (6 of 56) with 3.6 percent major (Clavien-Dindo grade 3 or higher).",
           "Complications occurred in 10.7 percent (6 of 56), 2 of them grade IIIa (Clavien-Dindo).", 'Peddu en')

# Xi et al. (J Clin Oncol 2024): '19 sterfgevallen' was opgeteld uit 9 en 10
X_nl, X_en = rij(nl, 'https://doi.org/10.1200/JCO-24-01532'), rij(en, 'https://doi.org/10.1200/JCO-24-01532')
vervang_in(X_nl, 3, "met 19 sterfgevallen te weinig", "met 9 en 10 sterfgevallen te weinig", 'Xi nl')
vervang_in(X_en, 3, "with 19 deaths there are too few", "with 9 and 10 deaths there are too few", 'Xi en')

# Lee et al. (Ann Surg Treat Res 2018): getallen uit de volledige tekst die niet in het abstract staan
L_nl, L_en = rij(nl, 'https://doi.org/10.4174/astr.2018.94.2.74'), rij(en, 'https://doi.org/10.4174/astr.2018.94.2.74')
vervang_in(L_nl, 3, " Vroegtijdig gestopt: 68 patiënten gerandomiseerd, terwijl er minstens 217 nodig waren; 5 patiënten in de resectiearm trokken na randomisatie hun toestemming in.",
           " Vroegtijdig gestopt.", 'Lee nl 1')
vervang_in(L_nl, 3, "<b>Resultaten:</b> mediane follow-up 1948 dagen. 5-jaarsoverleving", "<b>Resultaten:</b> 5-jaarsoverleving", 'Lee nl 2')
vervang_in(L_nl, 3, "complicaties niet verschillend. Na recidief 103 vervolgbehandelingen bij 24 patiënten na RFA tegen 46 bij 15 na resectie. <b>Betekenis:</b>", "complicaties niet verschillend. <b>Betekenis:</b>", 'Lee nl 3')
vervang_in(L_nl, 3, "wel meer recidief en meer vervolgbehandelingen na RFA", "wel meer recidief na RFA", 'Lee nl 4')
vervang_in(L_en, 3, " Stopped early: 68 patients randomised, whereas at least 217 were needed; 5 patients in the resection arm withdrew consent after randomisation.",
           " Stopped early.", 'Lee en 1')
vervang_in(L_en, 3, "<b>Results:</b> median follow-up 1948 days. 5-year overall survival", "<b>Results:</b> 5-year overall survival", 'Lee en 2')
vervang_in(L_en, 3, "complications not different. After recurrence 103 subsequent treatments in 24 patients after RFA versus 46 in 15 after resection. <b>Meaning:</b>", "complications not different. <b>Meaning:</b>", 'Lee en 3')
vervang_in(L_en, 3, "but more recurrence and more subsequent treatments after RFA", "but more recurrence after RFA", 'Lee en 4')
for r in (L_nl, L_en):
    if r[6].get('n') == 68:
        r[6]['n'] = 63  # 29 plus 34 in het abstract

# NL/EN-verschil (taken bf5e064319 en 5881f63e98): getal in woorden
vervang_in(rij(nl, 'https://doi.org/10.1016/j.jvir.2025.107958'), 3, "lokale tumorprogressie na vijf jaar 28,6%", "lokale tumorprogressie na 5 jaar 28,6%", 'Kim JVIR nl')
vervang_in(rij(nl, 'https://doi.org/10.1016/j.acra.2025.03.013'), 3, "lokale tumorprogressie na twee jaar 8,8%", "lokale tumorprogressie na 2 jaar 8,8%", 'Wang Acad Radiol nl')

# ---------- 3. Tekstwijzigingen (vijf) ----------
# (1) crit[1]: uitkomstgetallen staan al bij de vergelijking (vgl_res Fan en Chu); cureren
vervang_lijst(nl['crit'],
    "Het verschil met resectie is het kleinst bij tumoren <b>≤2 cm</b> (Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026); een meta-analyse (HR 1,61; Fan et al., Medicine 2020) en een gewogen cohort (aHR 1,29; Chu et al., Liver Int 2019) vonden ook daar meer sterfte na RFA.",
    "Het verschil met resectie is het kleinst bij tumoren <b>≤2 cm</b> (Lin et al., Eur J Surg Oncol 2026), al vonden een meta-analyse en een gewogen cohort ook daar meer sterfte na RFA (Fan et al., Medicine 2020; Chu et al., Liver Int 2019).")
vervang_lijst(en['crit'],
    "The difference with resection is smallest for tumours <b>≤2 cm</b> (Lin et al., Eur J Surg Oncol 2026; Dai et al., Syst Rev 2026); a meta-analysis (HR 1.61; Fan et al., Medicine 2020) and a weighted cohort (aHR 1.29; Chu et al., Liver Int 2019) still found more deaths after RFA there.",
    "The difference with resection is smallest for tumours <b>≤2 cm</b> (Lin et al., Eur J Surg Oncol 2026), although a meta-analysis and a weighted cohort still found more deaths after RFA there (Fan et al., Medicine 2020; Chu et al., Liver Int 2019).")

# (2) crit[2]: selectie bij ouderen in één zin; de uitkomsten staan bij de vergelijking (vgl_res Kaibori, Kim)
vervang_lijst(nl['crit'],
    "Ablatie ligt meer voor de hand bij cirrose, portale hypertensie, beperkte leverfunctie of hogere leeftijd; bespreking in een MDO (NL-richtlijn 2024). Bij ouderen wezen gematchte cohorten meestal op langere overleving na resectie (HR 1,57; Kaibori et al., Ann Surg 2019), een Koreaans niet (Kim et al., Dig Dis Sci 2024).",
    "Ablatie ligt meer voor de hand bij cirrose, portale hypertensie, beperkte leverfunctie of hogere leeftijd (gematchte cohorten bij ouderen: meestal langere overleving na resectie; Kaibori et al., Ann Surg 2019); bespreking in een MDO (NL-richtlijn 2024).")
vervang_lijst(en['crit'],
    "Ablation is the more obvious choice with cirrhosis, portal hypertension, limited liver function or older age; discussion in a multidisciplinary team meeting (Dutch guideline 2024). In older patients matched cohorts mostly pointed to longer survival after resection (HR 1.57; Kaibori et al., Ann Surg 2019), a Korean one did not (Kim et al., Dig Dis Sci 2024).",
    "Ablation is the more obvious choice with cirrhosis, portal hypertension, limited liver function or older age (matched cohorts in older patients: mostly longer survival after resection; Kaibori et al., Ann Surg 2019); discussion in a multidisciplinary team meeting (Dutch guideline 2024).")

# (3) lim[1]: Kim et al. 2025 staat met getal al in results[1] (één feit, één plek)
vervang_lijst(nl['lim'],
    "Perivasculaire of subcapsulaire ligging: meer lokale tumorprogressie na RFA (Han et al., Eur Radiol 2023; Kim et al., J Vasc Interv Radiol 2025), perivasculair tot 3 cm kortere overleving dan na resectie (gematcht; Lee et al., J Hepatol 2018).",
    "Perivasculaire of subcapsulaire ligging: meer lokale tumorprogressie na RFA (Han et al., Eur Radiol 2023) en, perivasculair tot 3 cm, kortere overleving dan na resectie (gematcht; Lee et al., J Hepatol 2018).")
vervang_lijst(en['lim'],
    "Perivascular or subcapsular location: more local tumour progression after RFA (Han et al., Eur Radiol 2023; Kim et al., J Vasc Interv Radiol 2025), perivascular up to 3 cm shorter survival than after resection (matched; Lee et al., J Hepatol 2018).",
    "Perivascular or subcapsular location: more local tumour progression after RFA (Han et al., Eur Radiol 2023) and, perivascular up to 3 cm, shorter survival than after resection (matched; Lee et al., J Hepatol 2018).")

# (4) vgl_sam ablatie+tace|ablatie (samenvatting op paginaniveau): Cheng et al. erbij
vervang_veld(nl['vgl_sam'], 'ablatie+tace|ablatie',
    "TACE erbij verbeterde de overleving in RCT's bij tumoren tot 7 cm (Peng et al., J Clin Oncol 2013) en van 3 tot 5 cm (Zaitoun et al., Int J Hyperthermia 2021); bij HCC tot 3 cm is geen voordeel aangetoond (Li et al., Cancer Med 2021).",
    "TACE erbij verbeterde in RCT's de overleving boven 3 cm (Cheng et al., JAMA 2008; Zaitoun et al., Int J Hyperthermia 2021) en tot 7 cm (Peng et al., J Clin Oncol 2013); tot 3 cm geen aangetoond voordeel (Li et al., Cancer Med 2021).")
vervang_veld(en['vgl_sam'], 'ablatie+tace|ablatie',
    "Adding TACE improved survival in RCTs for tumours up to 7 cm (Peng et al., J Clin Oncol 2013) and of 3 to 5 cm (Zaitoun et al., Int J Hyperthermia 2021); no benefit has been shown for HCC up to 3 cm (Li et al., Cancer Med 2021).",
    "In RCTs adding TACE improved survival above 3 cm (Cheng et al., JAMA 2008; Zaitoun et al., Int J Hyperthermia 2021) and up to 7 cm (Peng et al., J Clin Oncol 2013); up to 3 cm no benefit has been shown (Li et al., Cancer Med 2021).")

# (5) res_groepen groot, vgl_sam ablatie+tace|ablatie: overleving en bewijsnoot met Cheng et al.
for taal, pre, oud_n, nieuw_n in (
        (nl, "Mediane overleving 37 tegen 22 maanden met RFA alleen bij HCC groter dan 3 cm (HR 1,88; p<0,001; Cheng et al., JAMA 2008); ",
         "Drie RCT's met verschillende populaties; Peng en Yi includeerden tumoren tot 7 cm, elk in één centrum.",
         "Vier RCT's met verschillende populaties; Peng en Yi includeerden tumoren tot 7 cm en Cheng tumoren groter dan 3 cm, elk in één centrum."),
        (en, "Median survival 37 versus 22 months with RFA alone for HCC larger than 3 cm (HR 1.88; p<0.001; Cheng et al., JAMA 2008); ",
         "Three RCTs with different populations; Peng and Yi included tumours up to 7 cm, each at a single centre.",
         "Four RCTs with different populations; Peng and Yi included tumours up to 7 cm and Cheng tumours larger than 3 cm, each at a single centre.")):
    v = groep(taal, 'groot')['vgl_sam']['ablatie+tace|ablatie']
    if not v['o'].startswith(pre):
        if v['o'].startswith('4-'):
            v['o'] = pre + v['o']
        else:
            print('NIET GEVONDEN: groot o', v['o'][:60])
    vervang_in(v, 'n', oud_n, nieuw_n, 'groot n')

for L in ('guides', 'core', 'latest', 'ongoing'):
    assert len(nl[L]) == len(en[L]), L
schrijf('content.json', d)

# ---------- 4. gezien.json ----------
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


OP = 'opgenomen'
AF = 'afgewezen'
GA = 'gezien_archief'
REDEN_OP = {
    '10.1001/jama.299.14.1669': "RCT (291) bij HCC groter dan 3 cm: mediane overleving 37 maanden met TACE plus RFA tegen 22 met RFA alleen (HR 1,88); latest, vgl_res en vgl_sam (groot)",
    '10.1002/hep.21933': "mijlpaal voor ablatie bij solitair HCC tot 2 cm (218): aanhoudende volledige respons 97,2%, majeure complicaties 1,8%, 5-jaarsoverleving 68,5%; latest",
    '10.17998/jlc.2026.04.24': "Franse landelijke database (10.810): overleving na 2 jaar 78% na ablatie en 80% na resectie, ongecorrigeerd; latest als Europese praktijkgegevens, niet als vergelijking",
}

# 4a. nieuw.json (alle open items voor deze kaart)
NIEUW = {
    '10.1080/08941939.2026.2657643': (AF, 'zwak bewijs: ingezonden brief', K),
    '10.14744/nci.2025.34101': (AF, 'zwak bewijs: serie uit één centrum, abstract zonder resultaten', K),
    '10.1200/jco.2026.44.2_suppl.547': (AF, 'dubbel: congresabstract van de meta-analyse van Bae et al. (Clin Mol Hepatol 2026) op de pagina', K),
    '10.1080/02656736.2026.2685850': (AF, 'diermodel en in vitro', K),
    '10.1016/s0168-8278(26)00298-9': (AF, 'dubbel: congresabstract van STEREO; de volledige publicatie (Jung et al., J Clin Oncol 2026) staat op de pagina', K),
    '10.1097/hep.0000000000001714': (AF, 'preklinisch onderzoek', K),
    '10.1159/000550105': (AF, 'prognostisch model voor overleving na recidief (824 patiënten, retrospectief), geen behandeluitkomst voor de pagina', K),
    '10.1016/j.jhepr.2026.101824': (AF, 'translationeel onderzoek (elastografie en neutrofielen), geen klinische uitkomst', K),
    '10.1016/j.iliver.2026.100272': (AF, 'buiten IR: overzicht conversietherapie en chirurgie', None),
    '10.1007/s12072-026-11050-2': (AF, 'regionale consensus (Taiwan) zonder concrete aanbevelingen in het abstract; pagina heeft BCLC, EASL, AASLD, de Nederlandse richtlijn en de internationale Delphi-consensus', K),
    '10.1136/gutjnl-2026-339505': (AF, 'buiten de vraag van de pagina: consensus over het ontwerp van trials met systemische therapie, geen abstract', K),
    '10.3390/cancers18193126': (AF, 'zwak bewijs: narratief overzicht adjuvante therapie', K),
    '10.21873/anticanres.18478': (AF, 'zwak bewijs: narratief overzicht laparoscopische behandeling', K),
    '10.1136/bmjopen-2025-111786': (AF, 'studieprotocol van een eenarmige fase 2-studie, geen resultaten', K),
    '10.1200/jco.2026.44.16_suppl.e16237': (AF, 'zwak bewijs: congresabstract van een netwerkmeta-analyse van RCT\'s en cohorten; effectiviteit volgens de auteurs sterk geconfoundeerd', K),
    '10.1097/hep.0000000000001746': (AF, 'overzicht van preklinische mechanismen', K),
    '10.1016/j.jhepr.2026.101954': (AF, 'follow-upschema op basis van een risicomodel, geen behandeluitkomst', K),
    '10.21037/hbsn-2026-0813': (AF, 'zwak bewijs: overzicht zonder abstract', K),
    '10.1016/j.acra.2026.09.028': (AF, 'bibliometrische analyse', K),
    '10.11152/mu-4632': (AF, 'radiomics-voorspelmodel, geen behandeluitkomst', K),
    '10.1016/j.bbrc.2026.154269': (AF, 'overzicht van nanotechnologie, preklinisch', K),
    '10.1016/j.esmogo.2025.100283': (AF, 'zwak bewijs: narratief overzicht lokale behandelingen', K),
    '10.1007/s12325-026-03562-y': (AF, 'kosten van recidief, geen vergelijking tussen behandelingen', K),
    '10.2147/jhc.s603375': (AF, 'zwak bewijs: retrospectief één centrum (78 tegen 167); no-touch RFA staat met een meta-analyse op de pagina (Kim et al., Eur Radiol 2022)', K),
    '10.2147/jhc.s603442': (AF, 'groeikinetiek van resttumor, geen behandeluitkomst', K),
    '10.2147/jhc.s541099': (AF, 'pathologie na resectie, geen ablatie-uitkomst', K),
    '10.1002/adma.75736': (AF, 'preklinisch onderzoek', K),
    '10.1016/j.canrad.2026.104884': (AF, 'buiten IR: radiotherapie zonder ablatiearm', None),
    '10.1016/j.suronc.2026.102605': (AF, 'buiten IR: resectie bij BCLC B', None),
    '10.1002/kjm2.70313': (AF, 'prognostisch model, geen behandeluitkomst', K),
    '10.1016/j.virusres.2026.199812': (AF, 'overzicht antivirale therapie', K),
    '10.1016/j.actbio.2026.07.023': (AF, 'preklinisch onderzoek', K),
    '10.1016/j.ymthe.2026.06.035': (AF, 'preklinisch onderzoek', K),
    '10.1159/000551705': (AF, 'toegang tot curatieve behandeling, geen behandeluitkomst', K),
    '10.17998/jlc.2026.04.24': (OP, REDEN_OP['10.17998/jlc.2026.04.24'], K),
    '10.1007/s00261-026-05519-9': (AF, 'zwak bewijs: techniekserie uit één centrum (118)', K),
    '10.1002/cam4.71812': (AF, 'surveillance met tumormarkers, geen behandeluitkomst', K),
    '10.21037/jgo-2025-639': (AF, 'naleving van BCLC, geen ablatie-uitkomst', K),
    '10.1109/jbhi.2026.3663682': (AF, 'beeldverwerkingsmethode, geen klinische uitkomst', K),
    '10.1148/rycan.250304': (AF, 'voorspelmodel voor agressief recidief, geen behandeluitkomst', K),
    '10.7759/cureus.111444': (AF, 'case report', K),
    '10.2147/jhc.s563631': (AF, 'buiten IR: TACE na resectie, nomogram', None),
    '10.2147/jhc.s587817': (AF, 'zwak bewijs: retrospectief één centrum zonder vergelijking (176 patiënten met Child-Pugh 7 of hoger); de pagina noemt Child-Pugh tot 7 als grens', K),
    '10.2147/jhc.s566609': (AF, 'zorgpaden, geen behandeluitkomst', K),
    '10.1002/cnr2.70697': (AF, 'buiten IR: resectie tegen TACE bij BCLC B', None),
    '10.1007/s00432-026-06453-5': (AF, 'zwak bewijs: retrospectief één centrum (63 tegen 192), no-touch RFA bij recidief', K),
    '10.1186/s12876-026-04894-3': (AF, 'prognostisch model, geen behandeluitkomst', K),
    '10.3390/cancers18203346': (AF, 'zwak bewijs: kleine serie (81) subcapsulaire RFA', K),
    '10.2147/jhc.s656013': (AF, 'case report', None),
    '10.3389/fonc.2026.1727692': (AF, 'zwak bewijs: retrospectief één centrum (118), geen vergelijking tussen behandelingen', K),
}
NT = {(x.get('doi') or '').lower(): x for x in laad('data/bronnen/nieuw.json')['items']}
for doi, (besluit, reden, kaart) in NIEUW.items():
    x = NT.get(doi.lower(), {})
    gz(doi, x.get('titel') or doi, besluit, reden, 'nieuw', kaart=kaart, pmid=x.get('pmid'))

# 4b. kandidaten.json (items die bij andere kaarten horen, zoals TACE, TARE en colorectale metastasen, zijn bewust niet beoordeeld)
KAND = {
    '10.1016/s2468-1253(24)00247-4': (AF, 'zwak bewijs: overzichtsartikel (Series), geen eigen getallen'),
    '10.1053/j.gastro.2025.03.047': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.3390/cancers17071100': (AF, 'zwak bewijs: overzichtsartikel histotripsie'),
    '10.1148/radiol.2442060826': (GA, 'RFA gecombineerd met ethanolinjectie: geen gangbare praktijk, historisch'),
    '10.1136/gut.2004.045203': (GA, 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    '10.1080/00365520701885481': (GA, 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    '10.1053/j.gastro.2005.04.009': (GA, 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    '10.1148/radiol.2281020718': (GA, 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    '10.1016/j.isci.2025.112175': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.1007/s00270-025-04111-w': (GA, 'techniek (CT-CT-fusie), gemengd HCC en colorectale metastasen, één centrum; de marge is op de pagina onderbouwd met RCT\'s en de Delphi-consensus'),
    '10.1097/sla.0b013e31818eec29': (GA, 'verouderde systematische review (2008); recentere meta-analyses op de pagina'),
    '10.3390/cancers17193251': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.4329/wjr.v17.i1.98618': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.1007/s44178-026-00244-1': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.1097/01.sla.0000143301.56154.95': (GA, 'RFA als overbrugging naar transplantatie met histologische respons, historisch'),
    '10.1016/j.jvir.2025.01.035': (GA, 'register microwave (615) bij primaire en secundaire levertumoren samen; geen HCC-specifieke uitkomst, veiligheid op de pagina met de meta-analyse van Doppelt et al.'),
    '10.1002/hep.21933': (OP, REDEN_OP['10.1002/hep.21933']),
    '10.1016/j.jhep.2012.09.020': (GA, 'grote serie RFA (1305) met prognostische factoren; zelfde boodschap als Rossi et al. (Hepatology 2010) op de pagina'),
    '10.1002/cncr.11168': (AF, 'historisch (2003), risicofactoren, geen abstract; nieuwere studies over marge op de pagina'),
    '10.1097/01.rvi.0000092666.72261.6b': (GA, 'invloed van grote vaten, historisch en gemengde tumoren; Kim et al. (JVIR 2025) op de pagina'),
    '10.1016/j.jhep.2012.11.009': (GA, 'Japanse landelijke survey (12.968): overleving na 5 jaar 71,1% na resectie en 61,1% na RFA, HR 0,84; selectie niet gerandomiseerd, de pagina heeft SURF en gecorrigeerde cohorten'),
    '10.1016/j.jvir.2010.04.007': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.1038/ajg.2011.425': (GA, 'serie van 10 jaar RFA (1170), historisch; Rossi et al. (Hepatology 2010) op de pagina'),
    '10.1002/hep.21164': (GA, 'RFA op risicovolle locaties, historisch; recentere studies over ligging op de pagina'),
    '10.1002/hep.23181': (GA, 'Westerse serie (235), historisch; Rossi et al. (Hepatology 2010) op de pagina'),
    '10.1007/s00270-020-02471-z': ('uitgesteld', 'CIRSE Standards of Practice thermale ablatie levertumoren staat op crc-ablatie; voor deze pagina eerst nalezen wat het document over HCC zegt (niet mogelijk zonder volledige tekst)'),
    '10.1634/theoncologist.2018-0337': (AF, 'zwak bewijs: overzichtsartikel zonder abstract'),
    '10.1016/j.jhep.2017.10.004': (AF, 'zwak bewijs: overzichtsartikel zonder abstract'),
    '10.1016/j.jhep.2016.07.010': (GA, 'no-touch multibipolaire tegen monopolaire RFA, gematcht (362, Frankrijk); het abstract mist de kernresultaten, multibipolaire RFA staat al op de pagina'),
    '10.1148/radiol.13130940': (GA, 'serie RFA (162), historisch'),
    '10.1007/s00330-019-06609-7': (GA, 'minimale ablatiemarge met beeldfusie (110); de marge is op de pagina onderbouwd met RCT\'s en de Delphi-consensus'),
    '10.1148/radiol.15141215': (GA, 'agressief intrasegmentaal recidief na RFA (539), risicofactoren'),
    '10.1148/radiol.2232010775': (GA, 'RFA tegen microwave, historisch; recentere RCT\'s (Vietti Violi et al. 2018; Sugimoto et al. 2024) op de pagina'),
    '10.2214/ajr.05.2079': (GA, 'risicofactoren voor lokale progressie, historisch; marge en ligging recenter onderbouwd op de pagina'),
    '10.1007/s00535-003-1181-0': (GA, 'risicofactoren voor lokale progressie, historisch; marge en ligging recenter onderbouwd op de pagina'),
    '10.1148/radiology.214.3.r00mr02761': (GA, 'RFA bij middelgrote en grote HCC, historisch (2000); RCT\'s bij grotere tumoren op de pagina'),
    '10.4254/wjh.v7.i8.1054': (AF, 'zwak bewijs: overzichtsartikel'),
    '10.2214/ajr.09.2954': (GA, 'minimale ablatiemarge (110 tumoren), historisch; marge recenter onderbouwd op de pagina'),
    '10.1148/radiol.2523081676': ('wacht_op_index', 'abstract ontbreekt (RFA plus TACE bij klein HCC, prospectief)'),
    '10.1148/radiol.2343040350': (GA, 'prospectieve intention-to-treat-serie (206): 5-jaarsoverleving 41%, lokale tumorprogressie na 5 jaar 10%; zelfde boodschap als de grotere serie van Rossi et al. (Hepatology 2010) op de pagina'),
    '10.1053/j.gastro.2004.09.003': (GA, 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    '10.1007/s003300000659': (GA, 'serie RFA (88), historisch'),
    '10.1097/00000658-200009000-00010': (GA, 'historische serie RFA bij cirrose (110)'),
    '10.1371/journal.pone.0076119': (GA, 'RFA tegen microwave, ongecorrigeerd en historisch; RCT\'s op de pagina'),
    '10.1007/s00330-012-2442-1': ('wacht_op_index', 'abstract ontbreekt (microwave tegen RFA, experimenteel en klinisch)'),
    '10.1007/s00534-009-0069-7': (GA, 'resectie tegen RFA binnen Milaan (278), historisch; SURF en meta-analyses van RCT\'s op de pagina'),
    '10.1245/s10434-008-0076-y': (GA, 'RFA tegen herhaalde resectie bij recidief (110), historisch; RCT (Xia et al., JAMA Oncol 2020) op de pagina'),
    '10.1002/cncr.20798': (GA, 'pathologie: afstand van microsatellieten bij klein HCC na resectie; achtergrond voor de marge, geen ablatie-uitkomst'),
    '10.1097/01.sla.0000048443.71734.bf': (AF, 'zwak bewijs: overzichtsartikel zonder abstract'),
    '10.1046/j.1365-2168.2002.02168.x': (AF, 'zwak bewijs: overzicht zonder abstract'),
    '10.1053/jhep.2001.24233': (GA, 'naaldkanaalmetastasen in een kleine fase 2-studie (2001); op de pagina gedekt door een grotere serie (Cancer Med 2020)'),
    '10.1148/radiol.13130753': (GA, 'perivasculair tegen niet-perivasculair (241); de grotere studie van Kim et al. (JVIR 2025) staat op de pagina'),
    '10.1038/ajg.2014.152': (GA, 'TACE tegen RFA bij HCC tot 2 cm (287), niet gecorrigeerd: overleving niet significant verschillend (p=0,079), langere tijd tot progressie na RFA; gematchte cohorten op de pagina'),
    '10.1186/s40880-017-0183-x': (GA, 'microwave tegen RFA bij zeer vroeg HCC (460), retrospectief; RCT\'s en meta-analyses op de pagina'),
    '10.1159/000544976': ('wacht_op_index', 'abstract ontbreekt; richtlijn van de Asian Conference on Tumor Ablation, beoordelen voor guides zodra de tekst er is'),
    '10.1016/j.jhep.2018.12.027': (GA, 'recidief buiten Milaan na RFA bij transplanteerbare patiënten (301); relevant voor de keuze transplantatie, geen nieuwe ablatie-uitkomst'),
    '10.1002/cncr.20892': (GA, 'serie van 1000 RFA-behandelingen, historisch'),
    '10.1002/hep.20465': (GA, 'initiële respons voorspelt overleving na percutane ablatie (282), historisch'),
    '10.1097/00000658-200204000-00004': (AF, 'zwak bewijs: overzichtsartikel'),
}
KT = {(x.get('doi') or '').lower(): x for x in laad('data/kandidaten.json')['kandidaten']}
for doi, (besluit, reden) in KAND.items():
    x = KT.get(doi.lower(), {})
    gz(doi, x.get('titel') or doi, besluit, reden, 'kandidaten')
# Kandidaat zonder DOI (PubMed 2006) = archiefitem pmid 16681964, hieronder beoordeeld.
gz(None, 'Surgical resection versus percutaneous thermal ablation for early-stage hepatocellular carcinoma: a randomized clinical trial',
   GA, 'kleine Chinese RCT (105) resectie tegen thermale ablatie: geen significant verschil in ziektevrije overleving (p=0,128); SURF en meta-analyses van RCT\'s op de pagina',
   'kandidaten', pmid='16681964')

# 4c. Archief niveau A (233 open items; alle beoordeeld; titel, opzet en n nagelopen, abstracts van de inhoudelijke kandidaten gelezen)
ARCHIEF = [
    (None, '23396738', 'Comparison of prognosis by viral etiology in patients with hepatocellular carcinoma after radiofrequency ablation.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    (None, '23459534', '[Radiofrequency ablation for hepatocellular carcinoma in elderly patients].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '22500387', '[Clinical study of Fuzheng Yiliu Recipe combined with microwave ablation on hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '22920326', 'Targeted therapy for liver cancer: updated review in 2012.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '22550844', 'Radiofrequency ablation alone versus radiofrequency ablation combined with chemoembolization in unresectable hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '23328379', '[Value of CIK in the treatment of TACE combined with RFA for HCC in long-term survival and prognostic analysis].', 'hcc-ablatie', 'gezien_archief', 'CIK-cellen na ablatie, klein of Chinees; de fase 3-trial (Lee et al., Gastroenterology 2015) staat op de pagina'),
    (None, '22985553', '[Propensity score matching-based therapeutic effect evaluation in patients with hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '22333458', '[Percutaneous radiofrequency ablation versus hepatic resection for small hepatocellular carcinoma: a meta analysis].', 'hcc-ablatie', 'gezien_archief', "verouderde Chinese meta-analyse (2011) resectie tegen RFA; recentere meta-analyses van RCT's op de pagina (Charbonneau et al., HPB 2024)"),
    (None, '21737654', 'Percutaneous radiofrequency ablation of hepatocellular carcinoma compared to percutaneous ethanol injection in treatment of cirrhotic patients: an Italian randomized controlled trial.', 'hcc-ablatie', 'gezien_archief', 'RCT RFA tegen PEI bij één HCC tot 3 cm (285 patiënten): geen significant verschil in overleving, tegen de meta-analyses in; RFA tegen PEI is op de pagina gedekt door de NIHR-netwerkmeta-analyse (Health Technol Assess 2023), die PEI slechter vond'),
    (None, '21756768', '[Comparison of safety and efficacy for transcatheter arterial chemoembolization alone and plus radiofrequency ablation in the treatment of single branch portal vein tumor thrombus of hepatocellular carcinoma and their prognosis factors].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '21944349', 'Hepatic arterial therapy as a bridge to ablation or transplant in the treatment of hepatocellular carcinoma.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '22094036', '[Transcatheter arterial chemoembolization plus percutaneous thermal ablation in large hepatocellular carcinoma: clinical observation of efficacy and predictors of prognostic factors].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1002/lt.22039', '20373461', 'Prediction of progression-free survival in patients presenting with hepatocellular carcinoma within the Milan criteria.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1111/j.1440-1746.2010.06306.x', '20796154', 'Effects of branched-chain amino acid-enriched nutrient for patients with hepatocellular carcinoma following radiofrequency ablation: a one-year prospective trial.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1002/jcu.20685', '20232404', 'Evaluation of local recurrence after treatment for hepatocellular carcinoma by contrast-enhanced ultrasonography using Sonazoid: comparison with dynamic computed tomography.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1007/s12072-010-9214-2', '21442053', 'Long-term interferon therapy after radiofrequency ablation is effective in treating patients with HCV-associated hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1038/ajg.2008.80', '19174803', 'Radiofrequency thermal ablation vs. percutaneous ethanol injection for small hepatocellular carcinoma in cirrhosis: meta-analysis of randomized controlled trials.', 'hcc-ablatie', 'gezien_archief', "meta-analyse van RCT's RFA tegen PEI (2009), betere overleving na RFA; dubbel met de recentere NIHR-netwerkmeta-analyse (Health Technol Assess 2023) op de pagina"),
    ('10.1186/1471-230x-9-31', '19432967', 'Meta-analysis of percutaneous radiofrequency ablation versus ethanol injection in hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', "meta-analyse van RCT's RFA tegen PEI (2009), betere overleving na RFA; dubbel met de recentere NIHR-netwerkmeta-analyse (Health Technol Assess 2023) op de pagina"),
    ('10.1002/ijc.24311', '19296539', 'Effects of interferon alpha treatment on recurrence and survival after complete resection or ablation of hepatocellular carcinoma: a meta-analysis of randomized controlled trials.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1002/hep.22648', '19065676', 'Systematic review of randomized trials for hepatocellular carcinoma treated with percutaneous ablation therapies.', 'hcc-ablatie', 'gezien_archief', "meta-analyse van RCT's RFA tegen PEI (2009), betere overleving na RFA; dubbel met de recentere NIHR-netwerkmeta-analyse (Health Technol Assess 2023) op de pagina"),
    ('10.1002/bjs.6731', '19672926', 'Systematic review and meta-analysis of interferon after curative treatment of hepatocellular carcinoma in patients with viral hepatitis.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1016/j.amjsurg.2009.01.016', '19520354', 'Hepatic resection versus radiofrequency ablation for hepatocellular carcinoma in cirrhotic individuals not candidates for liver transplantation: a Markov model decision analysis.', 'hcc-ablatie', 'gezien_archief', 'beslismodel resectie tegen RFA; kosteneffectiviteit al op de pagina (Cucchetti et al., J Hepatol 2013; JVIR 2026)'),
    ('10.1007/s00534-009-0244-x', '19890600', "Single HCC smaller than 2 cm: surgery or ablation: interventional oncologist's perspective.", 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1586/egh.09.7', '19351283', 'Percutaneous ablation for small hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.3748/wjg.15.2638', '19496195', 'Adjuvant percutaneous radiofrequency ablation of feeding artery of hepatocellular carcinoma before treatment.', 'hcc-ablatie', 'gezien_archief', 'techniekvariant (RFA van de voedende arterie), niet in gebruik'),
    ('10.1038/ncpgasthep1357', '19190599', 'Multimodal approaches to the treatment of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1007/s00534-009-0239-7', '19936598', "Single HCC smaller than 2 cm: surgery or ablation?: surgeon's perspective.", 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/j.ejso.2009.07.007', '19643561', 'A case-control study comparing percutaneous radiofrequency ablation alone or combined with transcatheter arterial chemoembolization for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', "case-control TACE plus RFA tegen RFA (120 tegen 120 gematcht): zelfde richting als de RCT's op de pagina, geen nieuwe boodschap"),
    ('10.1177/1076029609336857', '19833619', 'Clinical studies of laser ablation in treatment of primary liver carcinoma-associated portal vein tumor thrombus.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.3748/wjg.15.231', '19132775', 'Features of hepatocellular carcinoma in cases with autoimmune hepatitis and primary biliary cirrhosis.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.3748/wjg.15.5371', '19908350', 'Hepatocellular carcinoma and evidence-based surgery.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1007/s00535-008-2263-9', '19148806', 'Image-guided percutaneous ablation therapies for hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1159/000218347', '19546553', 'Local ablative therapies in HCC: percutaneous ethanol injection and radiofrequency ablation.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1007/s00534-009-0233-0', '20091187', 'Hepatocellular carcinoma: new options for image-guided ablation.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1159/000218350', '19546556', 'Image-guided interstitial high-dose-rate brachytherapy in hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.5732/cjc.009.10018', '19895746', 'Research advancement in local ablation therapy for liver cancer.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1097/sla.0b013e31818eec29', '19106671', 'The current role of radiofrequency ablation in the management of hepatocellular carcinoma: a systematic review.', 'hcc-ablatie', 'gezien_archief', 'verouderde systematische review; recentere meta-analyses op de pagina'),
    ('10.1007/s11605-009-0903-x', '19418103', 'Is liver resection justified in advanced hepatocellular carcinoma? Results of an observational study in 464 patients.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1007/s00534-009-0103-9', '19370304', 'Tolerance of radiofrequency ablation by patients of hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'tolerantie van RFA naar leverfunctie (310 patiënten, intolerantie 12,6%): historisch, geen nieuwe boodschap naast de huidige selectiecriteria'),
    ('10.1016/j.transproceed.2009.03.022', '19460539', 'Living donor liver transplantation for hepatocellular carcinoma: long-term results compared with deceased donor liver transplantation.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1007/s00261-009-9551-6', '19562414', 'Evaluation of posttreatment response of hepatocellular carcinoma: comparison of ultrasonography with second-generation ultrasound contrast agent and multidetector CT.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1148/radiol.2532082021', '19709992', 'Ethanol ablation of hepatocellular carcinoma Up to 5.0 cm by using a multipronged injection needle with high-dose strategy.', 'hcc-ablatie', 'gezien_archief', 'ethanolinjectie (PEI): historisch, geen gangbare behandeling meer'),
    ('10.1007/s11547-009-0436-0', '19756947', 'Contrast-enhanced ultrasonography (CEUS) immediately after percutaneous ablation of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1111/j.1443-1661.2009.00836.x', '19691779', 'Efficacy of laparoscopic radiofrequency ablation for hepatocellular carcinoma compared to percutaneous radiofrequency ablation with artificial ascites.', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    ('10.1002/cncr.24050', '19117042', 'Evaluation of tumor response after locoregional therapies in hepatocellular carcinoma: are response evaluation criteria in solid tumors reliable?', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    (None, '19779117', 'Single-step therapy -- feasibility and safety of simultaneous transarterial chemoembolization and radiofrequency ablation for hepatic malignancies.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '19530622', 'Efficacy of percutaneous radiofrequency ablation in the management of hepatocellular carcinoma with schistosomisis.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1136/gut.2008.164053', '19174415', 'Visceral fat accumulation is an independent risk factor for hepatocellular carcinoma recurrence after curative treatment in patients with suspected NASH.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1016/j.ejrad.2009.03.021', '19361941', 'Role of Sonazoid-enhanced three-dimensional ultrasonography in the evaluation of percutaneous radiofrequency ablation of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1111/j.1477-2574.2009.00044.x', '19718358', 'Prognostic determinants for survival after resection/ablation of a large hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1001/jama.299.14.1669', '18398079', 'Chemoembolization combined with radiofrequency ablation for patients with hepatocellular carcinoma larger than 3 cm: a randomized controlled trial.', 'hcc-ablatie', 'opgenomen', 'zie hieronder'),
    ('10.1002/hep.21933', '18008357', 'Sustained complete response and complications rates after radiofrequency ablation of very early hepatocellular carcinoma in cirrhosis: Is resection still the treatment of choice?', 'hcc-ablatie', 'opgenomen', 'zie hieronder'),
    (None, '18785506', '[A meta-analysis of radiofrequency ablation for early hepatocellular carcinoma].', 'hcc-ablatie', 'gezien_archief', 'verouderde Chinese meta-analyse (2008) van RFA; recentere meta-analyses op de pagina'),
    ('10.1080/00365520701885481', '18569991', 'Radiofrequency ablation versus ethanol injection for early hepatocellular carcinoma: A randomized controlled trial.', 'hcc-ablatie', 'gezien_archief', 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    ('10.1007/s12325-008-0079-x', '18670743', 'Clinical application of a combination therapy of lentinan, multi-electrode RFA and TACE in HCC.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.2214/ajr.07.2537', '18287411', 'Combined percutaneous radiofrequency ablation and ethanol injection for hepatocellular carcinoma in high-risk locations.', 'hcc-ablatie', 'gezien_archief', 'RFA gecombineerd met ethanolinjectie: geen gangbare praktijk, historisch'),
    ('10.1097/cji.0b013e31815a121b', '18157013', 'Minimally invasive treatment combined with cytokine-induced killer cells therapy lower the short-term recurrence rates of hepatocellular carcinomas.', 'hcc-ablatie', 'gezien_archief', 'CIK-cellen na ablatie, klein of Chinees; de fase 3-trial (Lee et al., Gastroenterology 2015) staat op de pagina'),
    ('10.1007/s12325-008-0113-z', '18972075', 'Systemic therapy of hepatocellular carcinoma: are we making progress?', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1159/000181865', '19092266', 'Hepatocellular carcinoma 2009 and beyond: from the surveillance to molecular targeted therapy.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1148/radiol.2463070390', '18195382', 'Complications of laser ablation for hepatocellular carcinoma: a multicenter study.', 'hcc-ablatie', 'gezien_archief', 'laserablatie: geen gangbare techniek voor HCC in Nederland; de RCT laser tegen RFA staat op de pagina'),
    ('10.1097/sla.0b013e31816a747a', '18362630', 'Changing paradigm in the management of hepatocellular carcinoma improves the survival benefit of early detection by screening.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '19094516', '[Therapeutic clinical effect of radiofrequency ablation for small hepatocellular carcinoma in cirrhotic patients: a meta-analysis].', 'hcc-ablatie', 'gezien_archief', 'verouderde Chinese meta-analyse (2008) van RFA; recentere meta-analyses op de pagina'),
    ('10.1016/j.jhep.2008.05.018', '18620773', 'Surgical resection vs. percutaneous ablation for hepatocellular carcinoma: a preliminary report of the Japanese nationwide survey.', 'hcc-ablatie', 'gezien_archief', "voorlopig rapport van de Japanse landelijke survey, later volledig gepubliceerd (J Hepatol 2013), ongecorrigeerd; pagina heeft RCT's en gecorrigeerde cohorten"),
    (None, '18795712', 'Recent evidence in the treatment of small hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/s0221-0363(08)73908-8', '18772782', '[Annoted analysis of the article: chemoembolization combined with radiofrequency ablation for patients with hepatocellular carcinoma larger than 3 cm. A randomized controlled trial].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: commentaar op een RCT (Cheng et al., JAMA 2008, opgenomen)'),
    (None, '18795605', '[Recent advances and controversies in surgical management of hepatocellular carcinoma of hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1111/j.1440-1746.2008.05341.x', '18466287', "Management and patient survival in hepatocellular carcinoma: does the physician's level of experience matter?", None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1016/j.dld.2007.12.021', '18294940', 'Seeding after radiofrequency ablation of hepatocellular carcinoma in patients with cirrhosis: a prospective study.', 'hcc-ablatie', 'gezien_archief', 'naaldkanaalmetastasen na RFA (0,9% tot 1,4%): op de pagina gedekt door een grotere serie met voorspelmodel (Cancer Med 2020)'),
    ('10.1080/13651820802247102', '18982145', 'Laparoscopic radiofrequency ablation of unresectable hepatocellular carcinoma: long-term follow-up.', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    ('10.1016/j.amjsurg.2007.08.073', '18558389', 'The evolving influence of laparoscopy and laparoscopic ultrasonography on patients with hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    (None, '19094752', '[Treatment of postoperative recurrence of hepatocellular carcinoma with radiofrequency ablation comparing with repeated surgical resection].', 'hcc-ablatie', 'gezien_archief', 'ablatie bij recidief na resectie: RCT (Xia et al., JAMA Oncol 2020) en meta-analyses op de pagina'),
    ('10.1016/j.jss.2008.09.029', '19540521', 'Liver function as assessed by breath tests in patients with hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1016/j.jvir.2007.08.038', '18192473', 'Transarterial ethanol ablation of hepatocellular carcinoma with lipiodol ethanol mixture: phase II study.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '18795619', '[Feasibility of improving radiofrequency ablation of hepatocellular carcinoma by percutaneously blocking tumor-feeding vessels].', 'hcc-ablatie', 'gezien_archief', 'techniekvariant (RFA van de voedende arterie), niet in gebruik'),
    ('10.1007/s11605-008-0710-9', '18825464', 'Percutaneous microwave ablation of liver cancer adjacent to the gastrointestinal tract.', 'hcc-ablatie', 'gezien_archief', 'microwave nabij het maag-darmkanaal, techniekserie'),
    ('10.3348/kjr.2008.9.1.29', '18253073', "Sonography guided percutaneous radiofrequency ablation of hepatocellular carcinoma: effect of cooperative training on the pretreatment assessment of the operation's feasibility.", 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.3748/wjg.14.1997', '18395898', 'Long-term outcome of percutaneous ethanol injection therapy for minimum-sized hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'ethanolinjectie (PEI): historisch, geen gangbare behandeling meer'),
    ('10.1148/radiol.2481071101', '18483229', 'Large (>or=5.0-cm) HCCs: multipolar RF ablation with three internally cooled bipolar electrodes--initial experience in 26 patients.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1111/j.1478-3231.2008.01875.x', '18803588', 'Ultrasound-guided treatments under low acoustic power contrast harmonic imaging for hepatocellular carcinomas undetected by B-mode ultrasonography.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1038/sj.bjc.6604282', '18349849', 'Prognostic factors and treatment effects for hepatocellular carcinoma in Child C cirrhosis.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '18210887', '[Intraoperative radiofrequency ablation and 125I therapy for preventing local recurrence in hepatocellular carcinoma after hepatectorny].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1148/radiol.2442060826', '17641378', 'Hepatocellular carcinoma treated with radiofrequency ablation with or without ethanol injection: a prospective randomized trial.', 'hcc-ablatie', 'gezien_archief', 'RFA gecombineerd met ethanolinjectie: geen gangbare praktijk, historisch'),
    ('10.1002/bjs.5674', '17318804', 'Randomized clinical trial of radiofrequency-assisted versus clamp-crushing liver resection.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.2214/ajr.05.1286', '17242259', 'Contrast harmonic sonography-guided radiofrequency ablation therapy versus B-mode sonography in hepatocellular carcinoma: prospective randomized controlled trial.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '17355800', '[Application of total intravenous anesthesia with remifentanyl and propofol to radiofrequency ablation].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1016/j.ejso.2007.02.006', '17434711', 'Radiofrequency ablation after transarterial embolization as therapy for patients with unresectable hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1111/j.1478-3231.2006.01434.x', '17355457', 'Randomized controlled trial for the efficacy of hepatic arterial occlusion during radiofrequency ablation for small hepatocellular carcinoma--direct ablative effects and a long-term outcome.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1111/j.1440-1746.2007.04844.x', '17376044', 'Preventive effects of vitamin K on recurrent disease in patients with hepatocellular carcinoma arising from hepatitis C viral infection.', 'hcc-ablatie', 'gezien_archief', 'vitamine K na curatieve behandeling, kleine RCT; de grote placebogecontroleerde RCT (Hepatology 2011) staat op de pagina'),
    ('10.1111/j.1872-034x.2007.00189.x', '17877487', 'Japanese experience in ablation therapies for hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '17530094', 'Local ablation therapy for hepatocellular carcinoma. From ethanol injection to radiofrequency ablation.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '17649645', '[Comparision of different interventional therapies for primary liver cancer].', 'hcc-ablatie', 'gezien_archief', 'Chinese ongecorrigeerde vergelijking van interventies'),
    ('10.1007/s10620-006-9618-y', '17342387', 'Characteristics and quality of randomized controlled trials in the treatment of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '17910314', 'Neoadjuvant therapy for hepatocellular carcinoma: is there an optimal approach?', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1245/s10434-007-9443-3', '17522942', 'An analysis of resection vs transplantation for early hepatocellular carcinoma: defining the optimal therapy at a single institution.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1001/archsurg.142.12.1136', '18086979', 'Comparison of percutaneous and surgical approaches for radiofrequency ablation of small and medium hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'percutane tegen chirurgische RFA, historisch'),
    ('10.1016/j.ultrasmedbio.2007.05.004', '17629608', 'Comparison of contrast enhanced ultrasound and contrast enhanced CT or MRI in monitoring percutaneous thermal ablation procedure in patients with hepatocellular carcinoma: a multi-center study in China.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1159/000111711', '18087186', 'Treatment of hepatocellular carcinoma using internally cooled electrodes. A prospective comparison of modified automated vs. manual pulsed radiofrequency algorithms.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1016/j.suronc.2007.08.002', '17869095', 'Risk factors of survival after percutaneous radiofrequency ablation of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1007/s11605-007-0276-y', '17874276', 'Analysis of recurrence pattern and its influence on survival outcome after radiofrequency ablation of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1016/s0221-0363(07)89927-6', '17878877', '[The impact of large vessel proximity on effectiveness of radiofrequency ablation of hepatocellular carcinoma: a controlled study].', 'hcc-ablatie', 'gezien_archief', 'ligging (grote vaten, subcapsulair), historisch; grotere en recentere studies op de pagina (Kim et al., JVIR 2025)'),
    ('10.1245/s10434-007-9366-z', '17406950', 'High serum vascular endothelial growth factor levels predict poor prognosis after radiofrequency ablation of hepatocellular carcinoma: importance of tumor biomarker in ablative therapies.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1007/s00270-007-9003-z', '17497071', 'Percutaneous radiofrequency ablation and transcatheter arterial chemoembolization for hypervascular hepatocellular carcinoma: rate and risk factors for local recurrence.', 'hcc-ablatie', 'gezien_archief', 'risicofactoren voor lokale progressie, historisch; marge en ligging recenter onderbouwd op de pagina'),
    ('10.1080/13651820701377091', '18345302', 'A multicentre controlled study of the InLine radiofrequency ablation device for liver transection.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1111/j.1872-034x.2007.00147.x', '17610501', 'Fucosylated fraction of alpha-fetoprotein, L3, as a useful prognostic factor in patients with hepatocellular carcinoma with special reference to low concentrations of serum alpha-fetoprotein.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1007/s10620-007-9844-y', '17510798', 'The benefit of the supplementation of perioperative branched-chain amino acids in patients with surgical management for hepatocellular carcinoma: a preliminary study.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.2214/ajr.05.2079', '17242258', 'Radiofrequency ablation of hepatocellular carcinoma: correlation between local tumor progression after ablation and ablative margin.', 'hcc-ablatie', 'gezien_archief', 'risicofactoren voor lokale progressie, historisch; marge en ligging recenter onderbouwd op de pagina'),
    ('10.1007/s12072-007-9020-7', '19669283', 'Safety and efficacy of lamivudine after radiofrequency ablation in patients with hepatitis B virus-related hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1016/j.transproceed.2006.10.029', '17275495', 'Multimodality therapy and liver transplantation in patients with cirrhosis and hepatocellular carcinoma: 6 years, single-center experience.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1016/j.ctrv.2006.08.002', '17045407', 'Treatment outcomes for hepatocellular carcinoma using chemoembolization in combination with other therapies.', 'hcc-ablatie', 'gezien_archief', 'verouderde meta-analyse van TACE-combinaties (2006); recentere meta-analyses op de pagina'),
    (None, '16681964', '[Surgical resection versus percutaneous thermal ablation for early-stage hepatocellular carcinoma: a randomized clinical trial].', 'hcc-ablatie', 'gezien_archief', "kleine Chinese RCT (105) resectie tegen thermale ablatie: geen significant verschil in ziektevrije overleving (p=0,128); SURF en meta-analyses van RCT's op de pagina"),
    (None, '17054858', '[Cytokine-induced killer cell fusion to lower recurrence of hepatocellular carcinoma after transcatheter arterial chemoembolization sequentially combined with radiofrequency ablation: a randomized trial].', 'hcc-ablatie', 'gezien_archief', 'CIK-cellen na ablatie, klein of Chinees; de fase 3-trial (Lee et al., Gastroenterology 2015) staat op de pagina'),
    ('10.1002/cncr.21667', '16400650', 'The effect of menatetrenone, a vitamin K2 analog, on disease recurrence and survival in patients with hepatocellular carcinoma after curative treatment: a pilot study.', 'hcc-ablatie', 'gezien_archief', 'vitamine K na curatieve behandeling, kleine RCT; de grote placebogecontroleerde RCT (Hepatology 2011) staat op de pagina'),
    (None, '16608035', 'Is intraoperative adjuvant therapy effective for satellite lesions in patients undergoing reduction surgery for advanced hepatocellular carcinoma?', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1038/sj.bjc.6603325', '16953241', 'Somatostatin receptor expression, tumour response, and quality of life in patients with advanced hepatocellular carcinoma treated with long-acting octreotide.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.3748/wjg.v12.i31.5060', '16937507', 'Comparison of therapeutic effectiveness of combined interventional therapy for 1126 cases of primary liver cancer.', 'hcc-ablatie', 'gezien_archief', 'Chinese ongecorrigeerde vergelijking van interventies'),
    ('10.1097/01.mcg.0000225675.14594.d6', '17063116', 'Surveillance program for early detection of hepatocellular carcinoma in Japan: results of specialized department of liver disease.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1097/01.sla.0000217921.28563.55', '16858190', 'Implication of frequent local ablation therapy for intrahepatic recurrence in prolonged survival of patients with hepatocellular carcinoma undergoing hepatic resection: an analysis of 610 patients over 16 years old.', 'hcc-ablatie', 'gezien_archief', 'ablatie bij recidief na resectie: RCT (Xia et al., JAMA Oncol 2020) en meta-analyses op de pagina'),
    ('10.1111/j.1365-2036.2006.02932.x', '16696801', 'Systematic review: evidence-based management of hepatocellular carcinoma--an updated analysis of randomized controlled trials.', 'hcc-ablatie', 'gezien_archief', 'verouderde systematische review; recentere meta-analyses op de pagina'),
    ('10.1007/s10354-006-0316-3', '16937043', 'Hepatocellular carcinoma--rising incidence, changing therapeutic strategies.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/j.critrevonc.2006.06.001', '16860993', 'Treatment of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1111/j.1365-2036.2006.03136.x', '17081166', 'Percutaneous radiofrequency thermal ablation for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'historische serie RFA; grotere serie met lange follow-up op de pagina (Rossi et al., Hepatology 2010)'),
    ('10.1148/radiol.2381041848', '16373776', 'Radiofrequency ablation for small hepatocellular carcinoma: prospective comparison of internally cooled electrode and expandable electrode.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1002/bjs.5267', '16470712', 'Efficacy and safety of radiofrequency ablation for perivascular hepatocellular carcinoma without hepatic inflow occlusion.', 'hcc-ablatie', 'gezien_archief', 'ligging (grote vaten, subcapsulair), historisch; grotere en recentere studies op de pagina (Kim et al., JVIR 2025)'),
    ('10.1016/j.transproceed.2006.10.069', '17175331', 'Cost analysis of tumor downsizing for hepatocellular carcinoma liver transplant candidates.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '17086861', 'Thermal ablation therapy for hepatocellular carcinoma: comparison between radiofrequency ablation and percutaneous microwave coagulation therapy.', 'hcc-ablatie', 'gezien_archief', "RFA tegen microwave, historisch; recentere RCT's (Vietti Violi et al. 2018; Sugimoto et al. 2024) op de pagina"),
    ('10.1016/j.jhep.2006.01.031', '16545480', 'Analysis of factors predicting survival in patients with hepatocellular carcinoma treated with percutaneous laser ablation.', 'hcc-ablatie', 'gezien_archief', 'laserablatie: geen gangbare techniek voor HCC in Nederland; de RCT laser tegen RFA staat op de pagina'),
    ('10.1007/s11136-006-9133-9', '17111232', 'Quality of life after radiofrequency ablation combined with transcatheter arterial chemoembolization for hepatocellular carcinoma: comparison with transcatheter arterial chemoembolization alone.', 'hcc-ablatie', 'gezien_archief', 'kwaliteit van leven, kleine studie; de prospectieve vergelijking van Huang et al. (BJS 2014) staat op de pagina'),
    ('10.3348/kjr.2006.7.3.187', '16969048', 'Long-term results of percutaneous ethanol injection for the treatment of hepatocellular carcinoma in Korea.', 'hcc-ablatie', 'gezien_archief', 'ethanolinjectie (PEI): historisch, geen gangbare behandeling meer'),
    ('10.1002/jcu.20217', '16615047', 'Flash-echo contrast sonography in the evaluation of response of small hepatocellular carcinoma to percutaneous ablation.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    (None, '16737619', '[Influence of microwave ablation and surgical resection of small primary hepatocellular carcinoma on hematogenous dissemination of tumor cells].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '15774210', '[Comparison of effects of percutaneous radiofrequency ablation and surgical resection on small hepatocellular carcinoma].', 'hcc-ablatie', 'gezien_archief', "Chinese RCT (112, één HCC tot 5 cm): geen verschil in overleving (p=0,7534); te klein naast SURF en de meta-analyses van RCT's op de pagina"),
    (None, '16142364', 'Clinical benefits of hepatocellular carcinoma surveillance: a single-center, hospital-based study.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1053/j.gastro.2005.04.009', '16012942', 'A randomized controlled trial of radiofrequency ablation with ethanol injection for small hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    (None, '16438875', '[Randomized clinical trial of percutaneous radiofrequency ablation plus absolute ethanol injection compared with radiofrequency ablation alone for small hepatocellular carcinoma].', 'hcc-ablatie', 'gezien_archief', 'RFA gecombineerd met ethanolinjectie: geen gangbare praktijk, historisch'),
    ('10.1007/bf02836465', '16150196', 'Clinical study on treatment of primary hepatocellular carcinoma by Shenqi mixture combined with microwave coagulation.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1016/j.cld.2004.12.002', '15831275', 'A critical appraisal of the literature on local ablative therapies for hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '16686066', '[Application of contrast-enhanced ultrasonography in selecting indication of radiofrequency ablation among hepatocellular carcinoma patients].', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1136/gut.2004.045203', '16009687', 'Randomised controlled trial comparing percutaneous radiofrequency thermal ablation, percutaneous ethanol injection, and percutaneous acetic acid injection to treat hepatocellular carcinoma of 3 cm or less.', 'hcc-ablatie', 'gezien_archief', 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    ('10.1016/s1542-3565(05)00713-5', '16234063', 'Prevention of hepatocellular carcinoma and its recurrence in chronic hepatitis C patients by interferon therapy.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1245/aso.2005.06.011', '15965731', 'Significant long-term survival after radiofrequency ablation of unresectable hepatocellular carcinoma in patients with cirrhosis.', 'hcc-ablatie', 'gezien_archief', 'historische serie RFA; grotere serie met lange follow-up op de pagina (Rossi et al., Hepatology 2010)'),
    ('10.1097/01.tp.0000187107.64215.7b', '16286885', 'Liver transplantation for hepatocellular carcinoma: is there evidence for expanding the selection criteria?', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '15949431', '[Evaluation of combined percutaneous radio-frequency ablation and percutaneous ethanol injection after transcatheter arterial chemoembolization for hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1016/j.bpg.2004.11.008', '15757809', 'Treatment of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.3748/wjg.v11.i47.7391', '16437707', 'Hepatocellular carcinoma: therapy and prevention.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.3748/wjg.v11.i29.4465', '16052673', 'Outcome of transarterial chemoembolization in patients with inoperable hepatocellular carcinoma eligible for radiofrequency ablation.', 'hcc-ablatie', 'gezien_archief', 'TACE bij voor RFA geschikte patiënten, zonder ablatiearm'),
    ('10.1007/s00261-004-0254-8', '16132439', 'Percutaneous image-guided radiofrequency ablation in the therapeutic management of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '15843751', '[Radiological intervention of hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/j.canrad.2005.09.017', '16236541', '[Non-surgical treatment of hepatocellular carcinoma. An overview].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1007/s00535-005-1566-3', '15830281', 'Updated treatment approach to hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1002/bjs.4986', '15892154', 'Risk of tumour seeding after percutaneous radiofrequency ablation for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'naaldkanaalmetastasen na RFA (0,9% tot 1,4%): op de pagina gedekt door een grotere serie met voorspelmodel (Cancer Med 2020)'),
    ('10.1016/j.hepres.2005.06.011', '16202647', 'Serum KL-6 as a novel tumor marker for hepatocellular carcinoma in hepatitis C virus infected patients.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1016/j.jhep.2005.03.033', '16005538', 'Percutaneous ethanol injection for small hepatocellular carcinoma: therapeutic efficacy based on 20-year observation.', 'hcc-ablatie', 'gezien_archief', 'ethanolinjectie (PEI): historisch, geen gangbare behandeling meer'),
    ('10.1148/radiol.2343040350', '15665226', 'Early-stage hepatocellular carcinoma in patients with cirrhosis: long-term results of percutaneous image-guided radiofrequency ablation.', 'hcc-ablatie', 'gezien_archief', 'prospectieve intention-to-treat-serie (206): 5-jaarsoverleving 41%, lokale tumorprogressie na 5 jaar 10%; zelfde boodschap als de grotere serie van Rossi et al. (Hepatology 2010) op de pagina'),
    ('10.1016/j.jhep.2004.11.042', '15868653', 'Treatment of hepatocellular carcinoma in compensated cirrhosis with radio-frequency thermal ablation (RFTA): a prospective study.', 'hcc-ablatie', 'gezien_archief', 'historische serie RFA; grotere serie met lange follow-up op de pagina (Rossi et al., Hepatology 2010)'),
    (None, '16004809', '[Quality of life of primary hepatocellular carcinoma patients after radiofrequency ablation].', 'hcc-ablatie', 'gezien_archief', 'kwaliteit van leven, kleine studie; de prospectieve vergelijking van Huang et al. (BJS 2014) staat op de pagina'),
    ('10.1016/j.gassur.2004.10.003', '15623446', 'Survival and recurrences after hepatic resection or radiofrequency for hepatocellular carcinoma in cirrhotic patients: a multivariate analysis.', 'hcc-ablatie', 'gezien_archief', 'resectie tegen RFA, klein en ongecorrigeerd, historisch'),
    ('10.1111/j.1440-1746.2005.03844.x', '15946134', 'Survival in hepatocellular carcinoma: impact of screening and etiology of liver disease.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1111/j.1440-1746.2005.03925.x', '16174073', 'Antiviral therapy after non-surgical tumor ablation in patients with hepatocellular carcinoma associated with hepatitis C virus.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    (None, '16201083', 'Intraoperative radiofrequency thermal ablation combined with portal vein infusion chemotherapy and transarterial chemoembolization for unresectable HCC.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1097/01.mcg.0000152746.72149.31', '15718869', 'Comparing the outcomes of radiofrequency ablation and surgery in patients with a single small hepatocellular carcinoma and well-preserved hepatic function.', 'hcc-ablatie', 'gezien_archief', 'resectie tegen RFA, klein en ongecorrigeerd, historisch'),
    ('10.1007/s00268-005-7829-6', '16240062', 'Long-term follow-up outcome of patients undergoing radiofrequency ablation for unresectable hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'historische serie RFA; grotere serie met lange follow-up op de pagina (Rossi et al., Hepatology 2010)'),
    ('10.1097/01.rvi.0000179796.92828.54', '16221905', 'Patient factors affecting thermal lesion size with an impedance-based radiofrequency ablation system.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1055/s-2005-921035', '16329021', 'Five-year survival of patients with hepatocellular carcinoma treated with laparoscopic microwave coagulation therapy.', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    ('10.1159/000082097', '15785092', 'Low-dose, long-term, intermittent interferon-alpha-2b therapy after radical treatment by radiofrequency ablation delays clinical recurrence in patients with hepatitis C virus-related hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1002/cncr.20880', '15672389', 'Long-term outcomes for patients with solitary hepatocellular carcinoma treated by laparoscopic microwave coagulation.', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    (None, '16315884', '[A new approach to local ablation therapy for hepatocellular carcinoma--hand-assisted laparoscopic radio-frequency ablation].', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    ('10.2214/ajr.184.5.01841657', '15855134', 'Sonography-guided percutaneous microwave ablation of high-grade dysplastic nodules in cirrhotic liver.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1053/j.gastro.2004.09.003', '15578509', 'Radiofrequency ablation improves prognosis compared with ethanol injection for hepatocellular carcinoma < or =4 cm.', 'hcc-ablatie', 'gezien_archief', 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    ('10.1002/14651858.cd003046.pub2', '15106188', 'Radiofrequency thermal ablation versus other interventions for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'Cochrane-review RFA tegen andere behandelingen (2002/2004): verouderd'),
    (None, '15525889', 'Treatment of large hepatocellular carcinoma: comparison between techniques and long term results.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1002/cncr.20004', '14716774', 'Prospective randomized controlled study of interferon-alpha in preventing hepatocellular carcinoma recurrence after medical ablation therapy for primary tumors.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1016/j.lab.2004.02.010', '15192648', 'Metal contents of liver parenchyma after percutaneous ethanol injection or radiofrequency ablation in patients with hepatocellular carcinoma before and after trientine hydrochloride therapy.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1007/s11938-004-0002-8', '15527709', 'Treatment of Hepatocellular Carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '15555343', '[Prospective randomized trial of RFA and chemotherapy for unresectable small hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1111/j.1478-3231.2004.0963.x', '15566514', 'Evaluation of transcatheter arterial embolization prior to percutaneous tumor ablation in patients with hepatocellular carcinoma: a randomized controlled trial.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1002/lt.20043', '14762847', 'Percutaneous ablation of hepatocellular carcinoma: state-of-the-art.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/s1470-2045(04)01567-0', '15337485', 'Radiofrequency ablation of liver tumours: systematic review.', 'hcc-ablatie', 'gezien_archief', 'verouderde systematische review; recentere meta-analyses op de pagina'),
    ('10.1053/j.gastro.2004.09.030', '15508080', 'Treatment of hepatocellular carcinoma by percutaneous tumor ablation methods: Ethanol injection therapy and radiofrequency ablation.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1245/aso.2004.08.018', '14993023', 'Radiofrequency ablation for subcapsular hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'ligging (grote vaten, subcapsulair), historisch; grotere en recentere studies op de pagina (Kim et al., JVIR 2025)'),
    (None, '15239260', 'Ultrasound-guided percutaneous boiling carboplatin injection (PBCI) for the treatment of small hepatocellular carcinoma: a preliminary study.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1155/2004/675972', '15497001', 'Survival and prognostic factors in patients with hepatocellular carcinoma treated by percutaneous ethanol injection: a 10-year experience.', 'hcc-ablatie', 'gezien_archief', 'ethanolinjectie (PEI): historisch, geen gangbare behandeling meer'),
    ('10.1001/archsurg.139.3.281', '15006885', 'Effectiveness of radiofrequency ablation for hepatocellular carcinomas larger than 3 cm in diameter.', 'hcc-ablatie', 'gezien_archief', "RFA boven 3 cm, kleine serie (2004); RCT's bij grotere tumoren op de pagina"),
    ('10.1148/radiol.2281020718', '12759473', 'Small hepatocellular carcinoma in cirrhosis: randomized comparison of radio-frequency thermal ablation versus percutaneous ethanol injection.', 'hcc-ablatie', 'gezien_archief', 'historische RCT RFA tegen PEI; gepoold in de meta-analyses van 2009 en de NIHR-netwerkmeta-analyse (2023) op de pagina'),
    ('10.1016/s0305-7372(02)00123-8', '12670452', 'Treatment of hepatocellular carcinoma: is there an optimal strategy?', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/s1055-3207(02)00089-3', '12735133', 'Hepatic artery embolization for hepatocellular carcinoma: technique, patient selection, and outcomes.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.7326/0003-4819-138-4-200302180-00008', '12585827', 'Interferon therapy after tumor ablation improves prognosis in patients with hepatocellular carcinoma associated with hepatitis C virus.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    ('10.1046/j.1365-2036.17.s2.21.x', '12786621', 'Review article: percutaneous treatment of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1016/s0959-8049(03)00553-7', '14522372', 'The emergent role of focal liver ablation techniques in the treatment of primary and secondary liver tumours.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1002/bjs.4091', '12594662', 'Interstitial ablative techniques for hepatic tumours.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1055/s-2003-44304', '14648380', 'Immunobiology and gene-based immunotherapy of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.2214/ajr.180.3.1800703', '12591679', 'Transcatheter arterial chemoembolization of hepatocellular carcinoma: usefulness of coded phase-inversion harmonic sonography.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    (None, '14571776', 'Incidence of bile leakage after three types of hepatic parenchymal transection.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1007/s00535-003-1181-0', '14614605', 'Risk factors for the local recurrence of hepatocellular carcinoma after a single session of percutaneous radiofrequency ablation.', 'hcc-ablatie', 'gezien_archief', 'risicofactoren voor lokale progressie, historisch; marge en ligging recenter onderbouwd op de pagina'),
    (None, '16767930', 'Radiofrequency thermal ablation (RFA) of liver tumors: percutaneous and open surgical approaches.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '12678998', '[Percutaneous hepatic puncture radio frequency ablation in the treatment of hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.2214/ajr.180.1.1800151', '12490494', 'Power rolloff during interactive radiofrequency ablation can enhance necrosis when treating hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1002/14651858.cd003046', '12137670', 'Radiofrequency thermal ablation versus other interventions for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'Cochrane-review RFA tegen andere behandelingen (2002/2004): verouderd'),
    ('10.1148/radiol.2232010775', '11997534', 'Small hepatocellular carcinoma: comparison of radio-frequency ablation and percutaneous microwave coagulation therapy.', 'hcc-ablatie', 'gezien_archief', "RFA tegen microwave, historisch; recentere RCT's (Vietti Violi et al. 2018; Sugimoto et al. 2024) op de pagina"),
    ('10.1159/000063808', '12239448', 'Stepwise hook extension technique for radiofrequency ablation therapy of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '12063948', 'Practical usefulness of bipolar scissors in hepatectomy.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1016/s1051-0443(07)61937-x', '11830625', 'Percutaneous microwave tumor coagulation for hepatocellular carcinomas with interruption of segmental hepatic blood flow.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1024/0369-8394.91.35.1387', '12233280', '[Nonsurgical therapy of hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '12101859', 'Recent research progress in hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1097/00000658-200204000-00004', '11923602', "Locoregional therapies for hepatocellular carcinoma: a critical review from the surgeon's perspective.", 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1034/j.1399-0012.16.s7.8.x', '12372045', 'Hepatocellular carcinoma: strategy for optimizing surgical resection, transplantation and palliation.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '12484024', '[Comparison of percutaneous microwave coagulation area under interruption of hepatic arterial blood flow with that under hepatic arterial and venous blood flow for hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '12515627', '[Ultrasound-guided percutaneous microwave coagulation therapy for primary hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.7863/jum.2002.21.4.391', '11934096', 'Assessment of therapeutic response in hepatocellular carcinoma treated with percutaneous radio frequency ablation: comparison of multiphase helical computed tomography and power Doppler ultrasonography with a microbubble contrast agent.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    (None, '11977643', '[Curative effect of percutaneous microwave coagulation therapy for hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1053/jlts.2002.36394', '12474157', 'Percutaneous radiofrequency thermal ablation of hepatocellular carcinoma: a safe and effective bridge to liver transplantation.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1148/radiol.2231010780', '11930075', 'Hepatic tumors treated with percutaneous radio-frequency ablation: CT and MR imaging follow-up.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1055/s-2001-15345', '11436578', 'Minimally invasive techniques for the treatment of liver tumors.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1002/1097-0142(20010201)91:3<561::aid-cncr1035>3.0.co;2-n', '11169939', 'Des-gamma-carboxy prothrombin as a useful predisposing factor for the development of portal venous invasion in patients with hepatocellular carcinoma: a prospective analysis of 227 patients.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1007/s005340170008', '11521181', 'Surgical treatment of recurrent hepatocellular carcinoma based on the mode of recurrence: repeat hepatic resection or ablation are good choices for patients with recurrent multicentric cancer.', 'hcc-ablatie', 'gezien_archief', 'ablatie bij recidief na resectie: RCT (Xia et al., JAMA Oncol 2020) en meta-analyses op de pagina'),
    ('10.1148/radiol.2213001501', '11719667', 'Laser thermal ablation in the treatment of small hepatocellular carcinoma: results in 74 patients.', 'hcc-ablatie', 'gezien_archief', 'laserablatie: geen gangbare techniek voor HCC in Nederland; de RCT laser tegen RFA staat op de pagina'),
    ('10.1007/s004640000242', '11285956', 'Radiofrequency interstitial thermal ablation of hepatocellular carcinoma in liver cirrhosis. Role of the laparoscopic approach.', 'hcc-ablatie', 'gezien_archief', 'laparoscopische ablatie, kleine serie; de pagina gaat over percutane ablatie'),
    ('10.1053/jhep.2000.9409', '10915728', 'Interferon beta prevents recurrence of hepatocellular carcinoma after complete resection or ablation of the primary tumor-A prospective randomized study of hepatitis C virus-related liver cancer.', 'hcc-ablatie', 'gezien_archief', 'adjuvante antivirale therapie (interferon of lamivudine) na curatieve behandeling: tijdperk vóór de huidige antivirale middelen, buiten de vraag van de pagina'),
    (None, '10902462', '[Hepatocellular carcinoma: percutaneous ethanol injection/transarterial chemoembolization/radiofrequency thermoablation].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1002/(sici)1097-0142(20000215)88:4<912::aid-cncr23>3.0.co;2-t', '10679662', 'The National Cancer Data Base Report on treatment patterns for hepatocellular carcinomas: improved survival of surgically resected patients, 1985-1996.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1097/00000658-200009000-00010', '10973388', 'Radiofrequency ablation of hepatocellular cancer in 110 patients with cirrhosis.', 'hcc-ablatie', 'gezien_archief', 'historische serie RFA; grotere serie met lange follow-up op de pagina (Rossi et al., Hepatology 2010)'),
    (None, '10791223', 'Treatment of solitary small hepatocellular carcinoma: consideration of hepatic functional reserve and mode of recurrence.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '10832524', 'Intraoperative and percutaneous radiofrequency thermal ablation in the treatment of hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    ('10.1007/s005340070045', '10982623', 'Microwave coagulation therapy for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'microgolfcoagulatie, historisch (1996, 2000)'),
    ('10.1053/bega.1999.0051', '10654923', 'Locoregional treatments for hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    ('10.1055/s-2007-1007121', '10518311', 'Local ablation therapy for hepatocellular carcinoma.', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: overzichtsartikel of opinie, door de screening als RCT of cohort aangemerkt'),
    (None, '10755012', '[Multiphasic spiral computed tomography in hepatocarcinoma. An evaluation following different percutaneous ablative procedures].', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1007/s10434-999-0178-1', '10082044', 'Soluble interleukin-2 receptor levels in hepatocellular cancer: a more sensitive marker than alfa fetoprotein.', 'hcc-ablatie', 'afgewezen', 'prognostische factor of biomarker, geen behandeluitkomst'),
    ('10.1097/00000658-199907000-00001', '10400029', 'Radiofrequency ablation of unresectable primary and metastatic hepatic malignancies: results in 123 patients.', 'hcc-ablatie', 'gezien_archief', 'historische serie RFA; grotere serie met lange follow-up op de pagina (Rossi et al., Hepatology 2010)'),
    ('10.2214/ajr.173.5.10541093', '10541093', 'Small hepatocellular carcinoma treated with percutaneous RF ablation: MR imaging follow-up.', 'hcc-ablatie', 'afgewezen', 'diagnostiek of responsbeoordeling met beeldvorming, geen behandeluitkomst'),
    ('10.1093/qjmed/91.12.821', '10024947', 'Tumour ablation and hepatic decompensation rates in multi-agent chemoembolization of hepatocellular carcinoma.', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    (None, '9382499', '[Microwave tissue coagulation therapy compared to hepatectomy for whole-liver multinodular hepatocellular carcinoma].', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: kleine of niet te controleren studie (vaak Chinees- of Japanstalig), techniekvariant of niet-gangbare combinatie'),
    (None, '9387331', '[A study of treatment modalities for nonresectable primary liver cancer].', None, 'afgewezen', 'buiten IR of buiten de vraag van de pagina (chirurgie, transplantatie, surveillance of TACE zonder ablatie)'),
    ('10.1053/gast.1996.v110.pm8613057', '8613057', 'Microwave coagulation therapy for hepatocellular carcinoma.', 'hcc-ablatie', 'gezien_archief', 'microgolfcoagulatie, historisch (1996, 2000)'),
]
for doi, pmid, titel, kaart, besluit, reden in ARCHIEF:
    if besluit == OP:
        reden = REDEN_OP[doi]
    gz(doi, titel, besluit, reden, 'archief', kaart=kaart, pmid=pmid)
schrijf('pipeline/gezien.json', G)

# ---------- 5. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('c3c7506ada', "28,6% en 12,9% staan letterlijk in het abstract van Kim et al., J Vasc Interv Radiol 2025 (10.1016/j.jvir.2025.107958), de bron van dat deel van results[1]: 'higher in the perivascular group (28.6%) than in the nonperivascular group (12.9%)'. De taak koppelde de regel aan Peddu et al."),
    ('6c6baf3770', "6% staat in het abstract van Kim et al., Eur Radiol 2022 (10.1007/s00330-022-08991-1), de bron van results[2]: 'The pooled overall rate of LTP after NtRFA was 6% (95% CI, 4-8%)'. De taak koppelde de regel aan de protonentrial."),
    ('7149c61c05', "58,1% staat in het abstract van Yan et al., J Vasc Interv Radiol 2022 (10.1016/j.jvir.2022.12.466), de bron van results[3]: 'The 1-, 3-, and 5-year OS rates were 95.3%, 79.1%, and 58.1%'. De taak koppelde de regel aan Shi et al., Radiology 2019."),
    ('bf5e064319', "NL latest (Kim et al., JVIR 2025) schreef 'na vijf jaar' in woorden; nu 'na 5 jaar', gelijk aan EN."),
    ('5881f63e98', "NL latest (Wang et al., Acad Radiol 2025) schreef 'na twee jaar' in woorden; nu 'na 2 jaar', gelijk aan EN."),
    ('583b6de75d', "belasting.json hcc-ablatie: opname '2-3 nachten' ingevuld (Delvecchio et al., Surg Endosc 2024: '6, 5 and 3 days' voor open, laparoscopische resectie en percutane ablatie; Conticchio et al., World J Gastroenterol 2021: '2 d vs 7 d'). Verdoving en herstel bewust leeg: geen abstract van een bron op de pagina noemt het type verdoving of een hersteltermijn letterlijk. Herhaalbaar stond er al."),
    ('080caf000e', "Alle vier staan in het abstract van Vietti Violi et al. (Lancet Gastroenterol Hepatol 2018, PMID 29503247) in middenpuntnotatie: 'risk ratio 1·62, 95% CI 0·66-3·94; p=0·27'."),
    ('5eba631b25', "In het abstract van STORM (PMID 26361969) in middenpuntnotatie: '33·3 months in the sorafenib group vs 33·7 months', '95% CI 0·780-1·134'."),
    ('a75e931624', "In het abstract van SURF (10.1200/JCO-24-02030): 'adjusted P = .84' en '(P = .77 and P = .08)'."),
    ('ec867ba016', "p-waarden in het abstract van Xi et al. (10.1200/JCO-24-01532): 'P = .014', 'P = .190', 'P = .830'. '19 sterfgevallen' was opgeteld uit 'Nine patients in the SBRT group and 10 in the RFA group died' en is in de samenvatting vervangen door '9 en 10 sterfgevallen'."),
    ('937aa7222e', "134 centra, 26 landen, 668 (334 en 334) en graad 3 of 4 bijwerkingen 41% tegen 13% staan in het abstract van de eerste IMbrave050-publicatie, die de samenvatting bij naam noemt (Qin et al., Lancet 2023, 10.1016/S0140-6736(23)01796-8; data/archief/screening/2023.json): 'recruited from 134 hospitals and medical centres in 26 countries', '668 patients', '(n=334)', '136 (41%) of 332 ... 44 (13%) of 330'."),
    ('920938eccc', "3,6% majeur was berekend; de samenvatting volgt nu het abstract van Peddu et al. ('10.7% (n = 6/56), 2 being graded Clavien-Dindo I, 2 grade II and 2 grade IIIa'). '47 van 56' is vervangen door '83,9 procent van de procedures' ('Radiologic complete response (CR) was achieved after 83.9% of procedures')."),
    ('5951bf2244', "In het abstract van Doppelt et al. (10.1148/radiol.251517): 'Forty-nine studies', '(3.21% vs 2.65%; P = .41)', '(2.94% vs 3.91%; P = .85)'."),
    ('c87162d82f', "In het abstract van Zhang et al. (10.1148/radiol.241096): 'P = .26', 'P = .78', 'P = .01'."),
    ('6188c3803d', "In het abstract van Patel et al. (10.1001/jamanetworkopen.2024.47995): 'Forty randomized clinical trials reporting on comparative outcomes of 11 576 total patients'."),
    ('fa92934bc6', "0,93, 0,18, 0,79 en 30 studies komen uit het abstract van Yuan et al., BJS Open 2022 (10.1093/bjsopen/zrac036; data/archief/screening/2022.json), dat de samenvatting bij naam noemt: 'Two randomized clinical trials and 28 observational studies', 'HR 0.79', 'HR 0.93, ... P = 0.18'."),
    ('f9a48eb6b3', "p-waarden in het abstract van Luo et al. (10.1111/liv.15169): 'P = .039', 'P = .309', 'P = .331', 'P = .735', 'P = .886'."),
    ('dafd72dc6b', "In het abstract van Yan et al. (10.1016/j.jvir.2022.12.466): 'P = .162' en 'P = .678'."),
    ('9f2a2a65ef', "In het abstract van Li et al. (10.1002/cam4.4350): 'Thirty-six studies', 'OR:1.90; 95%CI:1.46,2.46', 'OR:3.54; 95%CI:1.96,6.37'."),
    ('459367060d', "In het abstract van Xia et al. (10.1001/jamaoncol.2019.4477): 'P = .04', 'P = .09', 'P = .17'."),
    ('60d62bbfb9', "In het abstract (10.1016/j.jvir.2019.06.006): 'P = .01' en 'P = .022'."),
    ('940beb25a1', "In het abstract van Shi et al. (10.1148/radiol.2019181991): '(P = .74, P = .39, P = .73, respectively)'."),
    ('d8250d6953', "68 gerandomiseerd, minstens 217 benodigd, 1948 dagen follow-up en 103/24/46/15 vervolgbehandelingen staan niet in het abstract van Lee et al. (10.4174/astr.2018.94.2.74) en zijn uit de samenvatting gehaald; vindplaats in de volledige tekst niet nagegaan (niet opgehaald). n in de bewijskracht van 68 naar 63 (29 plus 34 uit het abstract)."),
    ('d755fc84ee', "Alle getallen staan in het abstract van Ng et al. (10.1002/bjs.10677) in middenpuntnotatie, bijvoorbeeld '94·5, 80·6, 66·5 and 47·6 per cent' en '(71·3 versus 81·7 per cent'."),
    ('dc7dff4f4b', "In het abstract van Liu et al. (10.1002/bjs.10061): 'Two hundred patients were enrolled', '97·0, 83·7 and 61·9 per cent', 'tumour size (HR 1·90'."),
    ('66df33ff5f', "In het abstract (10.1002/bjs.9960) in middenpuntnotatie: '87·6 versus 82·1 per cent and 59·0 versus 61·2 per cent', '60·6 versus 39·4 per cent and 37·5 versus 25·1 per cent'."),
    ('ad3275d6c4', "In het abstract (10.1148/radiol.15141483): 'P = .093' en 'P = .194'."),
    ('6f184151ba', "In het abstract van Wahl et al. (10.1200/jco.2015.61.4925): 'P = .14', 'P = .31', 'P = .025', 'P = .617'."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 6. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['opname'].get('waarde'):
    bk['opname'] = {"waarde": "2-3 nachten",
                    "toelichting": "\"The hospital stay was longer in OLR and LLR groups compared to the PTA group (6, 5 and 3 days, respectively, p < 0.05)\" (Delvecchio et al., Surg Endosc 2024); \"shorter length of stay (2 d vs 7 d, P = 0.001)\" na RFA tegen resectie in tien Europese centra (Conticchio et al., World J Gastroenterol 2021)",
                    "bron": "https://doi.org/10.1007/s00464-024-11269-w"}
schrijf('pipeline/belasting.json', B)

# ---------- 7. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    (norm(CHENG), {"gmin": 3.0, "bewijs": ["291 consecutive patients with hepatocellular carcinoma larger than 3 cm"]}),
    (norm(LIVR), {"gmax": 2.0, "nmax": 1, "bewijs": ["218 patients with single HCC <or= 2.0 cm (very early or T1 stage) underwent RFA"]}),
    (norm(DECR), {"geen": True}),
    ('doi.org/10.2147/jhc.s539656', {"gmin": 3.0, "gmax": 5.0, "nmax": 1, "bewijs": ["in Patients with Solitary 3-5 cm Hepatocellular Carcinoma"]}),
]:
    if u not in P['pubs']:
        v = dict(v)
        v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 8. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(CHENG), ["ablatie+tace", "ablatie"], "RCT TACE plus RFA tegen RFA alleen (en tegen TACE alleen) bij HCC groter dan 3 cm"),
    (norm(DECR), [], "ongecorrigeerde beschrijving van een ablatie- en een resectiegroep in een administratieve database; niet als vergelijking tonen"),
    ('doi.org/10.1007/s00330-020-07571-5', ["mwa", "rfa"], "microwave tegen RFA bij perivasculair HCC, gematcht; automatisch ten onrechte mwa+rfa tegen rfa"),
    ('doi.org/10.1016/j.clinre.2025.102750', ["ablatie", "chirurgie"], "RFA tegen herhaalde resectie bij recidief, gematcht; automatisch ten onrechte rfa+chirurgie tegen rfa"),
    ('doi.org/10.3389/fonc.2026.1967337', ["ablatie", "chirurgie"], "RFA tegen resectie bij ouderen (SEER), gematcht; automatisch ten onrechte rfa+chirurgie tegen rfa"),
    ('doi.org/10.1111/jgh.12791', ["laser", "rfa"], "RCT RFA tegen laserablatie; automatisch ten onrechte laser+rfa tegen rfa"),
    ('doi.org/10.1016/j.jhep.2012.05.007', ["ablatie", "chirurgie"], "RCT RFA tegen resectie (Feng et al.); automatisch ten onrechte rfa+chirurgie tegen rfa"),
    ('doi.org/10.1016/j.jhep.2013.03.009', ["ablatie", "chirurgie"], "RFA tegen resectie, Italiaans multicentrisch, gematcht; automatisch ten onrechte rfa+chirurgie tegen rfa"),
    ('doi.org/10.1097/sla.0b013e3181efc656', ["ablatie", "chirurgie"], "RCT RFA tegen resectie binnen Milaan (Huang et al.); automatisch ten onrechte rfa+chirurgie tegen rfa"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
