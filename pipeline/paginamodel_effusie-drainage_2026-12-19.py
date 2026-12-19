#!/usr/bin/env python3
"""Inhaalslag paginamodel: effusie-drainage (2026-12-19, werker 4). Herhaalbaar: zet velden op een vaste waarde.

Alle stappen (1 t/m 7) en stap 5 (lay 2). Getallen nagelezen in data/bronnen/abstracts.json of op de
artikelpagina (JAMA AMPLE via PMC, TIME2 via Oxford-repository en volledige tekst, Wang via Springer,
Iyer via Duke, ASAP via Duke/Augusta, Petzold via MDPI/PMC, Robson via PMC, Mosalanejad via PMC,
Machnik via SAGE, Qu via Springer, Penz via Oxford-repository en UCL-manuscript; richtlijnen BTS via
Thorax, ATS/STS/STR via thoracic.org-pdf, ERS/EACTS via OUP).
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'effusie-drainage'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d):
    with open(P(p), 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

# ---------- URL's ----------
U_BTS = 'https://www.brit-thoracic.org.uk/quality-improvement/guidelines/'
U_ATS = 'https://academic.oup.com/ajrccm/article-lookup/doi/10.1164/rccm.201807-1415ST'
U_ERS = 'https://academic.oup.com/ejcts/article/55/1/116/5060018'
U_AMPLE = 'https://jamanetwork.com/journals/jama/fullarticle/2664042'
U_TIME2 = 'https://jamanetwork.com/journals/jama/fullarticle/1167518'
U_WANG = 'https://link.springer.com/article/10.1186/s12957-020-01940-6'
U_KNIGHT = 'https://link.springer.com/article/10.1007/s00270-017-1872-1'
U_IPCPLUS = 'https://doi.org/10.1056/NEJMoa1716883'
U_AMPLE2 = 'https://doi.org/10.1016/S2213-2600(18)30288-1'
U_IYER = 'https://doi.org/10.1513/AnnalsATS.201807-495OC'
U_ASAP = 'https://doi.org/10.1164/rccm.201607-1404OC'
U_KHAM = 'https://doi.org/10.1097/LBR.0000000000001108'
U_PETZ = 'https://www.mdpi.com/2072-6694/13/12/2926'
U_MACH = 'https://journals.sagepub.com/doi/10.1177/17562848241310183'
U_MOSA = 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12973668/'
U_ROBS = 'https://doi.org/10.1017/S1478951519000051'
U_PENZ = 'https://doi.org/10.1378/chest.13-2481'
U_QU = 'https://doi.org/10.1007/s00270-015-1258-1'

# ---------- literatuur: twee geciteerde studies toevoegen (stap 3b en stap 6) ----------
PENZ_NL = ["Comparing cost of indwelling pleural catheter vs talc pleurodesis for malignant pleural effusion",
           "Chest · 2014", U_PENZ,
           "<b>Opzet:</b> kostenanalyse binnen de gerandomiseerde TIME2-trial (getunnelde pleurakatheter tegen thoraxdrain met talkpleurodese), met de kosten van de behandeling, de opname en de drainage daarna. <b>Resultaten:</b> gemiddelde kosten 4993 tegen 4581 dollar per patiënt (verschil 401 dollar; 95% BI -1387 tot 2261, niet significant); kosten van de doorlopende drainage 1011 tegen 57 dollar (p=0,001); bij een overleving korter dan 14 weken was de katheter goedkoper (verschil -1719 dollar; 95% BI -3376 tot -85). <b>Conclusie:</b> over de hele groep geen kostenverschil; de katheter is goedkoper bij een korte levensverwachting, talk bij een langere, door de kosten van langdurig draineren.",
           201410, "Penz et al.", {"d": "rct", "n": 106, "cmp": 1, "t": "B"}]
PENZ_EN = ["Comparing cost of indwelling pleural catheter vs talc pleurodesis for malignant pleural effusion",
           "Chest · 2014", U_PENZ,
           "<b>Design:</b> cost analysis within the randomised TIME2 trial (indwelling pleural catheter versus chest tube with talc pleurodesis), covering the cost of the procedure, the hospital stay and subsequent drainage. <b>Results:</b> mean cost 4993 versus 4581 dollars per patient (difference 401 dollars; 95% CI -1387 to 2261, not significant); cost of ongoing drainage 1011 versus 57 dollars (p=0.001); with survival shorter than 14 weeks the catheter was cheaper (difference -1719 dollars; 95% CI -3376 to -85). <b>Conclusion:</b> no cost difference across the whole group; the catheter is cheaper with a short life expectancy, talc with a longer one, because of the cost of long-term drainage.",
           201410, "Penz et al.", {"d": "rct", "n": 106, "cmp": 1, "t": "B"}]
QU_NL = ["The Impact of Tunneled Catheters for Ascites and Peritoneal Carcinomatosis on Patient Rehospitalizations",
         "Cardiovascular and Interventional Radiology · 2016", U_QU,
         "<b>Opzet:</b> serie van 84 patiënten met maligne ascites die in een periode van 3 jaar een getunnelde katheter kregen; ziekenhuisgebruik voor en na plaatsing vergeleken, complicaties volgens CTCAE v3.0. <b>Resultaten:</b> bloeding bij 1 patiënt (1%) en lokale cellulitis bij 4 (5%), beide graad 2; verlengde opname van 7 tot 10 dagen bij 3 patiënten (4%); na plaatsing 1,4 opnames per maand minder (p&lt;0,001), 4,2 ziekenhuisdagen per maand minder (p=0,003) en 0,9 spoedbezoeken per maand minder (p=0,002); geschatte besparing op ziekenhuiskosten 9535 dollar per maand (p&lt;0,001). <b>Betekenis:</b> een voor-na-vergelijking zonder controlegroep; de auteurs noemen de behandeling kosteneffectief, maar een deel van het verschil kan door het verloop van de ziekte komen.",
         201601, "Qu et al.", {"d": "serie", "n": 84, "cmp": 0, "t": "B"}]
QU_EN = ["The Impact of Tunneled Catheters for Ascites and Peritoneal Carcinomatosis on Patient Rehospitalizations",
         "Cardiovascular and Interventional Radiology · 2016", U_QU,
         "<b>Design:</b> series of 84 patients with malignant ascites who received a tunnelled catheter over a 3-year period; hospital use compared before and after placement, complications graded by CTCAE v3.0. <b>Results:</b> bleeding in 1 patient (1%) and local cellulitis in 4 (5%), both grade 2; prolonged stay of 7 to 10 days in 3 patients (4%); after placement 1.4 fewer admissions per month (p&lt;0.001), 4.2 fewer hospital days per month (p=0.003) and 0.9 fewer emergency visits per month (p=0.002); estimated inpatient cost savings 9535 dollars per month (p&lt;0.001). <b>Significance:</b> a before-and-after comparison without a control group; the authors call the treatment cost-effective, but part of the difference may reflect the course of the disease.",
         201601, "Qu et al.", {"d": "serie", "n": 84, "cmp": 0, "t": "B"}]
for taal, rijen in (('nl', [PENZ_NL, QU_NL]), ('en', [PENZ_EN, QU_EN])):
    core = k[taal]['core']
    for rij in rijen:
        alle = {sl(r[2]) for r in core + k[taal]['latest']}
        if sl(rij[2]) not in alle:
            core.append(rij)
        else:
            for i, r in enumerate(core):
                if sl(r[2]) == sl(rij[2]):
                    core[i] = rij

# eerste auteurs aanvullen (nagelezen bij de bron) en bewijskracht corrigeren
AUT = {U_TIME2: "Davies et al.", U_AMPLE: "Thomas et al.", U_IYER: "Iyer et al.", U_ASAP: "Wahidi et al.",
       U_PETZ: "Petzold et al.", U_MOSA: "Mosalanejad et al."}
for taal in ('nl', 'en'):
    for lijst in ('core', 'latest'):
        for r in k[taal][lijst]:
            if r[2] in AUT:
                while len(r) < 7:
                    r.append(None)
                r[5] = AUT[r[2]]
            if r[2] == U_MOSA:
                # was ten onrechte "rct": prospectief, niet-gerandomiseerd cohort met twee armen
                r[6] = {"d": "prosp", "n": 101, "mc": 0, "cmp": 1, "t": "C"}
            if r[2] == U_WANG and isinstance(r[6], dict):
                r[6]['d'] = 'meta_rct'  # meta-analyse van vier RCT's
            if r[2] == U_PETZ:
                # het artikel meet het aandeel dagen in het ziekenhuis, niet een opnamepercentage
                r[3] = r[3].replace("opnamepercentage daalde van 27,1% voor naar 11,3% na plaatsing",
                                    "aandeel dagen in het ziekenhuis daalde van 27,1% voor naar 11,3% na plaatsing")
                r[3] = r[3].replace("admission rate fell from 27.1% before to 11.3% after placement",
                                    "share of days spent in hospital fell from 27.1% before to 11.3% after placement")

# auteurslijsten (top-level), alleen wat op het record gelezen is
c.setdefault('auteurs', {})
c['auteurs'][sl(U_PENZ)] = ["Penz ED", "Mishra EK", "Davies HE", "Manns BJ", "Miller RF", "Rahman NM"]
c['auteurs'][sl(U_TIME2)] = ["Davies HE", "Mishra EK", "Kahan BC", "Wrightson JM", "Stanton AE", "Guhan A", "Davies CW",
                             "Grayez J", "Harrison R", "Prasad A", "Crosthwaite N", "Lee G", "Davies RJ", "Miller RF", "Rahman NM"]
c['auteurs'][sl(U_AMPLE)] = ["Thomas R", "Fysh ETH", "Smith NA", "Lee P", "Kwan BCH", "Yap E", "Horwood FC", "Piccolo F",
                             "Lam DCL", "Garske LA", "Shrestha R", "Kosky C", "Read CA", "Murray K", "Lee YCG"]
c['auteurs'][sl(U_IYER)] = ["Iyer NP", "Reddy CB", "Wahidi MM", "Lewis SZ", "Diekemper RL", "Feller-Kopman D", "Gould MK", "Balekian AA"]
c['auteurs'][sl(U_PETZ)] = ["Petzold G", "Bremer SCB", "Heuschert FC", "Treiber H", "Ellenrieder V", "Kunsch S", "Neesse A"]
c['auteurs'][sl(U_MOSA)] = ["Mosalanejad S", "Amini H", "Abtahi H", "Khoshnam Rad N", "Roostaei G", "Kazemizadeh H"]

# ---------- kop ----------
nl['grade'] = "Bewijs: bij maligne pleuravocht twee gerandomiseerde trials en twee meta-analyses van RCT's tegenover talkpleurodese, en drie RCT's over de manier van draineren; bij maligne ascites alleen cohorten, zonder gerandomiseerde vergelijking."
en['grade'] = "Evidence: in malignant pleural effusion two randomised trials and two meta-analyses of RCTs against talc pleurodesis, and three RCTs on how to drain; in malignant ascites only cohorts, without a randomised comparison."
nl['date'] = "Herzien: 19 dec 2026 · v2.0"
en['date'] = "Reviewed: 19 Dec 2026 · v2.0"
nl['lay'] = 2
en['lay'] = 2
nl['naam_kort'] = "Getunnelde katheter"
en['naam_kort'] = "Tunnelled catheter"

# ---------- kernboodschap ----------
nl['bl'] = ("Een getunnelde katheter laat patiënten met maligne pleuravocht of ascites thuis draineren, in plaats van herhaald in het ziekenhuis te worden gepuncteerd.\n\n"
            "Bij pleuravocht gaf de katheter in twee gerandomiseerde trials dezelfde verlichting van kortademigheid als talkpleurodese (TIME2; Davies et al., JAMA 2012; AMPLE; Thomas et al., JAMA 2017). Pleurodese trad wel minder vaak op: 56,4% tegen 88,0% (Wang et al., World J Surg Oncol 2020). "
            "Bij een niet-expandeerbare long is de katheter de voorkeursoptie (BTS 2023). Bij maligne ascites rust het bewijs op cohorten zonder gerandomiseerde vergelijking.")
en['bl'] = ("A tunnelled catheter lets patients with malignant pleural effusion or ascites drain at home, instead of undergoing repeated taps in hospital.\n\n"
            "In pleural effusion, two randomised trials showed the same relief of breathlessness as talc pleurodesis (TIME2; Davies et al., JAMA 2012; AMPLE; Thomas et al., JAMA 2017). Pleurodesis was, however, less frequent: 56.4% versus 88.0% (Wang et al., World J Surg Oncol 2020). "
            "With non-expandable lung the catheter is the preferred option (BTS 2023). In malignant ascites the evidence rests on cohorts without a randomised comparison.")

# ---------- positie ----------
c['pos'][KID] = {
    'nl': {'g': "Bij maligne pleuravocht met expandeerbare long een van twee eerstelijnsopties naast pleurodese, als gedeelde keuze (BTS 2023, ATS/STS/STR 2018); bij niet-expandeerbare long, mislukte pleurodese of gelokuleerde effusie de voorkeur. Voor maligne ascites geen richtlijn op deze pagina.", 'l': '', 'v': ''},
    'en': {'g': "In malignant pleural effusion with expandable lung one of two first-line options alongside pleurodesis, as a shared choice (BTS 2023, ATS/STS/STR 2018); with non-expandable lung, failed pleurodesis or loculated effusion the preferred option. No guideline on this page covers malignant ascites.", 'l': '', 'v': ''}}

# ---------- richtlijnen: gl_kort (stap 1) ----------
nl['gl_kort'] = {
    U_BTS: "Bied patiënten zonder bekende niet-expandeerbare long een keuze tussen getunnelde pleurakatheter en pleurodese (conditioneel). Bij meer dan 25% niet-expandeerbare long wijst het bewijs naar de katheter in plaats van talk. Is verwijderen van de katheter belangrijk, draineer dan dagelijks of geef talk via de katheter (conditioneel); voor symptoomcontrole alleen is dagelijks draineren niet nodig (sterk). Bespreek vooraf de psychologische belasting van een semi-permanente drain.",
    U_ATS: "Bij expandeerbare long en kortademigheid: getunnelde katheter of chemische pleurodese als eerste definitieve behandeling (conditioneel, lage zekerheid). Bij niet-expandeerbare long, mislukte pleurodese of gelokuleerde effusie de katheter boven pleurodese (conditioneel, zeer lage zekerheid). Geen drainage bij pleuravocht zonder klachten; bij een katheterinfectie de katheter alleen verwijderen als de infectie niet verbetert.",
    U_ERS: "Doet uitdrukkelijk geen aanbevelingen voor de praktijk. Vat samen dat katheter en talkpleurodese de klachten even goed verlichten, de katheter met kortere opname maar meer bijwerkingen; bij een niet-expandeerbare long lijkt de katheter een effectieve optie, op beperkt bewijs."}
en['gl_kort'] = {
    U_BTS: "Offer patients without known non-expandable lung a choice between indwelling pleural catheter and pleurodesis (conditional). With more than 25% non-expandable lung the evidence favours the catheter over talc. If catheter removal matters, drain daily or instil talc through the catheter (conditional); daily drainage is not needed for symptom control alone (strong). Discuss the psychological burden of a semi-permanent drain beforehand.",
    U_ATS: "With expandable lung and breathlessness: indwelling catheter or chemical pleurodesis as first definitive treatment (conditional, low certainty). With non-expandable lung, failed pleurodesis or loculated effusion the catheter over pleurodesis (conditional, very low certainty). No drainage for asymptomatic effusion; for catheter infection, remove the catheter only if the infection does not improve.",
    U_ERS: "Explicitly makes no recommendations for practice. Summarises that catheter and talc pleurodesis relieve symptoms equally, the catheter with a shorter hospital stay but more adverse events; with non-expandable lung the catheter appears an effective option, on limited evidence."}

# ---------- geschikt en minder geschikt ----------
nl['crit'] = [
    "Symptomatisch <b>maligne pleuravocht met expandeerbare long</b>: katheter of pleurodese als gedeelde keuze (BTS 2023; ATS/STS/STR 2018).",
    "<b>Niet-expandeerbare long</b> (radiologisch meer dan 25%), mislukte pleurodese of gelokuleerde effusie: voorkeur voor de katheter (BTS 2023; ATS/STS/STR 2018).",
    "Refractaire, symptomatische <b>maligne ascites</b> (Knight et al., Cardiovasc Intervent Radiol 2018)."]
en['crit'] = [
    "Symptomatic <b>malignant pleural effusion with expandable lung</b>: catheter or pleurodesis as a shared choice (BTS 2023; ATS/STS/STR 2018).",
    "<b>Non-expandable lung</b> (radiologically more than 25%), failed pleurodesis or loculated effusion: catheter preferred (BTS 2023; ATS/STS/STR 2018).",
    "Refractory, symptomatic <b>malignant ascites</b> (Knight et al., Cardiovasc Intervent Radiol 2018)."]
nl['lim'] = [
    "Wie van de drain af wil: pleurodese lukt vaker met talk (88,0% tegen 56,4%; Wang et al., World J Surg Oncol 2020); anders dagelijks draineren of talk via de katheter (BTS 2023).",
    "Pleuravocht zonder klachten: geen drainage (ATS/STS/STR 2018).",
    "Maligne ascites met een zeer korte levensverwachting: mediaan 18,5 dagen tussen plaatsing en overlijden (Knight et al., Cardiovasc Intervent Radiol 2018)."]
en['lim'] = [
    "Patients who want to be rid of the drain: pleurodesis succeeds more often with talc (88.0% versus 56.4%; Wang et al., World J Surg Oncol 2020); otherwise daily drainage or talc through the catheter (BTS 2023).",
    "Asymptomatic pleural effusion: no drainage (ATS/STS/STR 2018).",
    "Malignant ascites with a very short life expectancy: median 18.5 days from placement to death (Knight et al., Cardiovasc Intervent Radiol 2018)."]

# ---------- alternatieven: wanneer, zonder uitkomsten van deze behandeling ----------
nl['alts'] = [
    ["Talkpleurodese", "Als pleurodese het doel is en de long expandeert; vraagt een opname (mediaan 4 dagen in TIME2)."],
    ["Talk via de getunnelde katheter", "Als de patiënt de katheter na pleurodese kwijt wil en de long expandeert (BTS 2023)."],
    ["Herhaalde puncties", "Bij een zeer korte levensverwachting, of als de patiënt geen katheter wil."],
    ["Thoracoscopie met pleurodese", "Bij diagnostische onzekerheid of gelokuleerde effusie, met de mogelijkheid van een gerichte biopsie in dezelfde sessie."],
    ["Systemische therapie", "Behandeling van de onderliggende ziekte; volgens de ERS/EACTS-verklaring is er geen bewijs dat die drainage kan vervangen."]]
en['alts'] = [
    ["Talc pleurodesis", "When pleurodesis is the aim and the lung expands; requires a hospital stay (median 4 days in TIME2)."],
    ["Talc through the tunnelled catheter", "When the patient wants the catheter out after pleurodesis and the lung expands (BTS 2023)."],
    ["Repeated taps", "With a very short life expectancy, or when the patient does not want a catheter."],
    ["Thoracoscopy with pleurodesis", "For diagnostic uncertainty or loculated effusion, with the option of a targeted biopsy in the same session."],
    ["Systemic therapy", "Treatment of the underlying disease; according to the ERS/EACTS statement there is no evidence that it can replace drainage."]]

# ---------- resultaten: zes themaregels (platte lijst) ----------
nl['results'] = [
    "<b>Pleurodese via de katheter</b>: met dagelijks draineren bij 47% tegen 24% bij om de dag (ASAP; Wahidi et al., Am J Respir Crit Care Med 2017) en 37,2% tegen 11,4% bij symptoomgestuurd draineren (AMPLE-2; Muruganandan et al., Lancet Respir Med 2018); met talk via de katheter 43% tegen 23% op dag 35 (IPC-PLUS; Bhatnagar et al., N Engl J Med 2018).",
    "<b>Poliklinische combinatie</b>: thoracoscopische talkpoudrage met een katheter in dezelfde sessie gaf pleurodese bij 84% na 6 maanden, en 88% ging dezelfde dag naar huis (retrospectief, 100 patiënten; Khamooshi et al., J Bronchology Interv Pulmonol 2026).",
    "<b>Ascites, technisch succes</b>: 100% bij 137, 51 en 49 patiënten (Knight et al., Cardiovasc Intervent Radiol 2018; Petzold et al., Cancers 2021; Machnik et al., Ther Adv Gastroenterol 2025) en 98% met een Tenckhoff-katheter (Robson et al., Palliat Support Care 2019).",
    "<b>Ascites, ziekenhuisgebruik</b>: na plaatsing 4,2 ziekenhuisdagen en 1,4 opnames per maand minder dan ervoor (84 patiënten; Qu et al., Cardiovasc Intervent Radiol 2016); het aandeel dagen in het ziekenhuis daalde van 27,1% naar 11,3% (Petzold et al., Cancers 2021).",
    "<b>Ascites, klachten</b>: na 30 dagen minder buikklachten, kortademigheid en vermoeidheid, en 85,7% voelde zich beter (51 patiënten; Petzold et al., Cancers 2021); globale kwaliteit van leven beter na 1 week (p=0,03) bij een mediane overleving van 38 dagen (Robson et al., Palliat Support Care 2019).",
    "<b>Veiligheid bij ascites</b>: katheterinfectie bij 6,6% en één kathetergerelateerd overlijden (0,8%) (Knight et al., Cardiovasc Intervent Radiol 2018); infectie bij 36,4% na een tweede of derde katheter tegen 2,2% na de eerste (Machnik et al., Ther Adv Gastroenterol 2025); kathetercomplicaties bij 24 van 45 patiënten (Robson et al., Palliat Support Care 2019)."]
en['results'] = [
    "<b>Pleurodesis through the catheter</b>: with daily drainage in 47% versus 24% with every other day (ASAP; Wahidi et al., Am J Respir Crit Care Med 2017) and 37.2% versus 11.4% with symptom-guided drainage (AMPLE-2; Muruganandan et al., Lancet Respir Med 2018); with talc through the catheter 43% versus 23% at day 35 (IPC-PLUS; Bhatnagar et al., N Engl J Med 2018).",
    "<b>Outpatient combination</b>: thoracoscopic talc poudrage with a catheter in the same session gave pleurodesis in 84% at 6 months, and 88% went home the same day (retrospective, 100 patients; Khamooshi et al., J Bronchology Interv Pulmonol 2026).",
    "<b>Ascites, technical success</b>: 100% in 137, 51 and 49 patients (Knight et al., Cardiovasc Intervent Radiol 2018; Petzold et al., Cancers 2021; Machnik et al., Ther Adv Gastroenterol 2025) and 98% with a Tenckhoff catheter (Robson et al., Palliat Support Care 2019).",
    "<b>Ascites, hospital use</b>: after placement 4.2 fewer hospital days and 1.4 fewer admissions per month than before (84 patients; Qu et al., Cardiovasc Intervent Radiol 2016); the share of days in hospital fell from 27.1% to 11.3% (Petzold et al., Cancers 2021).",
    "<b>Ascites, symptoms</b>: at 30 days less abdominal discomfort, breathlessness and fatigue, and 85.7% felt better (51 patients; Petzold et al., Cancers 2021); global quality of life better at 1 week (p=0.03) with a median survival of 38 days (Robson et al., Palliat Support Care 2019).",
    "<b>Safety in ascites</b>: catheter infection in 6.6% and one catheter-related death (0.8%) (Knight et al., Cardiovasc Intervent Radiol 2018); infection in 36.4% after a second or third catheter versus 2.2% after the first (Machnik et al., Ther Adv Gastroenterol 2025); catheter complications in 24 of 45 patients (Robson et al., Palliat Support Care 2019)."]

# ---------- Kracht van IR (stap 3, 3b, 3c) ----------
nl['sterk'] = {
    "punten": [
        "<b>Meestal geen opname</b>: initiële opname mediaan 0 tegen 4 dagen na talkpleurodese (TIME2; Davies et al., JAMA 2012); effusie-gerelateerde opname 1 tegen 4 dagen (AMPLE; Thomas et al., JAMA 2017).",
        "<b>Minder nieuwe ingrepen</b>: een nieuwe pleurale drainage bij 4,1% tegen 22,5% na talk (AMPLE; Thomas et al., JAMA 2017). Bij ascites 4,2 ziekenhuisdagen per maand minder dan voor plaatsing (niet gerandomiseerd; Qu et al., Cardiovasc Intervent Radiol 2016).",
        "<b class=\"kant\">Kanttekening</b>: meer bijwerkingen dan na talk (40% tegen 13%; Davies et al., JAMA 2012). De kosten waren in de Britse TIME2-trial gelijk; alleen bij een overleving korter dan 14 weken was de katheter ruim een derde goedkoper (Penz et al., Chest 2014)."],
    "bronnen": [
        {"t": "TIME2 (Davies et al., JAMA 2012)", "u": U_TIME2},
        {"t": "AMPLE (Thomas et al., JAMA 2017)", "u": U_AMPLE},
        {"t": "Qu et al., Cardiovasc Intervent Radiol 2016 (ziekenhuisgebruik bij ascites)", "u": U_QU},
        {"t": "Penz et al., Chest 2014 (kosten in TIME2)", "u": U_PENZ}],
    "kort": [
        ["Meestal geen opname", "0 tegen 4 dagen initiële opname na talkpleurodese"],
        ["Minder nieuwe ingrepen", "4,1% tegen 22,5% na talk"],
        ["Goedkoper bij korte levensverwachting", "ruim een derde lager dan talk bij overleving korter dan 14 weken"]]}
en['sterk'] = {
    "punten": [
        "<b>Usually no admission</b>: initial hospital stay median 0 versus 4 days after talc pleurodesis (TIME2; Davies et al., JAMA 2012); effusion-related stay 1 versus 4 days (AMPLE; Thomas et al., JAMA 2017).",
        "<b>Fewer further procedures</b>: further pleural drainage in 4.1% versus 22.5% after talc (AMPLE; Thomas et al., JAMA 2017). In ascites 4.2 fewer hospital days per month than before placement (non-randomised; Qu et al., Cardiovasc Intervent Radiol 2016).",
        "<b class=\"kant\">Caveat</b>: more adverse events than after talc (40% versus 13%; Davies et al., JAMA 2012). Costs were equal in the British TIME2 trial; only with survival shorter than 14 weeks was the catheter more than a third cheaper (Penz et al., Chest 2014)."],
    "bronnen": [
        {"t": "TIME2 (Davies et al., JAMA 2012)", "u": U_TIME2},
        {"t": "AMPLE (Thomas et al., JAMA 2017)", "u": U_AMPLE},
        {"t": "Qu et al., Cardiovasc Intervent Radiol 2016 (hospital use in ascites)", "u": U_QU},
        {"t": "Penz et al., Chest 2014 (costs in TIME2)", "u": U_PENZ}],
    "kort": [
        ["Usually no admission", "0 versus 4 days initial stay after talc pleurodesis"],
        ["Fewer further procedures", "4.1% versus 22.5% after talc"],
        ["Cheaper with short life expectancy", "more than a third lower than talc with survival under 14 weeks"]]}

# ---------- vergelijking: katheter tegen talkpleurodese (stap 2) ----------
VGL_NL = {
    "k": "Dezelfde verlichting van kortademigheid als talkpleurodese in twee RCT's, met <span class=\"irplus\">minder dagen in het ziekenhuis en minder nieuwe ingrepen</span>, maar minder vaak pleurodese en meer bijwerkingen.",
    "o": "Geen verschil in mortaliteit na 3 en 12 maanden (RR 0,80 en 1,03; Wang et al., World J Surg Oncol 2020) en geen verschil in overleving in vijf RCT's (Iyer et al., Ann Am Thorac Soc 2019). Een niet-gerandomiseerd cohort vond 13,3% tegen 62,1% overleving na 12 maanden, maar na correctie voor performance status niet meer (HR 0,78; p=0,45; Mosalanejad et al., Eur J Med Res 2026).",
    "f": "Kortademigheid na 42 dagen 24,7 tegen 24,4 mm (p=0,96) en na 6 maanden 14,0 mm minder met de katheter (p=0,01) (TIME2; Davies et al., JAMA 2012); geen verschil in kortademigheid of kwaliteit van leven in AMPLE (Thomas et al., JAMA 2017).",
    "h": "Pleurodese bij 56,4% tegen 88,0% (RR 1,56 in het voordeel van talk; Wang et al., World J Surg Oncol 2020). <span class=\"irplus\">Een nieuwe pleurale ingreep juist minder vaak</span>: 4,1% tegen 22,5% (Thomas et al., JAMA 2017); RR 0,32 over vijf RCT's (Iyer et al., Ann Am Thorac Soc 2019).",
    "b": "<span class=\"irplus\">Initiële opname mediaan 0 tegen 4 dagen</span> (Davies et al., JAMA 2012), effusie-gerelateerde opname 1 tegen 4 dagen (Thomas et al., JAMA 2017). Bijwerkingen 40% tegen 13% en pleurale infectie bij 7 van 52 tegen 1 van 54 (Davies et al., JAMA 2012); cellulitis RR 0,14 en verstopping RR 0,11 in het voordeel van talk (Wang et al., World J Surg Oncol 2020). Kosten gelijk, lager bij overleving korter dan 14 weken (Penz et al., Chest 2014).",
    "n": "Open-label RCT's en twee meta-analyses daarvan. Bij een niet-expandeerbare long is talkpleurodese geen optie, dus die patiënten vallen buiten deze vergelijking (Wang et al., World J Surg Oncol 2020)."}
VGL_EN = {
    "k": "The same relief of breathlessness as talc pleurodesis in two RCTs, with <span class=\"irplus\">fewer days in hospital and fewer further procedures</span>, but less frequent pleurodesis and more adverse events.",
    "o": "No difference in mortality at 3 and 12 months (RR 0.80 and 1.03; Wang et al., World J Surg Oncol 2020) and no difference in survival in five RCTs (Iyer et al., Ann Am Thorac Soc 2019). A non-randomised cohort found 13.3% versus 62.1% survival at 12 months, but not after adjustment for performance status (HR 0.78; p=0.45; Mosalanejad et al., Eur J Med Res 2026).",
    "f": "Breathlessness at 42 days 24.7 versus 24.4 mm (p=0.96) and at 6 months 14.0 mm lower with the catheter (p=0.01) (TIME2; Davies et al., JAMA 2012); no difference in breathlessness or quality of life in AMPLE (Thomas et al., JAMA 2017).",
    "h": "Pleurodesis in 56.4% versus 88.0% (RR 1.56 favouring talc; Wang et al., World J Surg Oncol 2020). <span class=\"irplus\">A further pleural procedure was needed less often</span>: 4.1% versus 22.5% (Thomas et al., JAMA 2017); RR 0.32 across five RCTs (Iyer et al., Ann Am Thorac Soc 2019).",
    "b": "<span class=\"irplus\">Initial hospital stay median 0 versus 4 days</span> (Davies et al., JAMA 2012), effusion-related stay 1 versus 4 days (Thomas et al., JAMA 2017). Adverse events 40% versus 13% and pleural infection in 7 of 52 versus 1 of 54 (Davies et al., JAMA 2012); cellulitis RR 0.14 and blockage RR 0.11 favouring talc (Wang et al., World J Surg Oncol 2020). Costs equal, lower with survival shorter than 14 weeks (Penz et al., Chest 2014).",
    "n": "Open-label RCTs and two meta-analyses of them. With non-expandable lung talc pleurodesis is not an option, so those patients fall outside this comparison (Wang et al., World J Surg Oncol 2020)."}
SLEUTEL = "pleurakatheter|pleurodese"

nl['res_groepen'] = [
    {"id": "pleura", "titel": "Maligne pleuravocht",
     "regels": [
         {"m": "Spontane pleurodese met dagelijks draineren", "g": "47%", "b": "Tegen 24% bij om de dag (ASAP; Wahidi et al., Am J Respir Crit Care Med 2017); 37,2% tegen 11,4% bij symptoomgestuurd draineren (AMPLE-2; Muruganandan et al., Lancet Respir Med 2018)"},
         {"m": "Pleurodese met talk via de katheter, dag 35", "g": "43%", "b": "Tegen 23% met placebo, zonder meer verstoppingen (IPC-PLUS; Bhatnagar et al., N Engl J Med 2018)"},
         {"m": "Thoracoscopische talkpoudrage met katheter: pleurodese na 6 maanden", "g": "84%", "b": "88% dezelfde dag naar huis; retrospectief, 100 patiënten (Khamooshi et al., J Bronchology Interv Pulmonol 2026)"}],
     "vgl_sam": {SLEUTEL: VGL_NL}},
    {"id": "ascites", "titel": "Maligne ascites",
     "regels": [
         {"m": "Technisch succes", "g": "100%", "b": "137 patiënten (Knight et al., Cardiovasc Intervent Radiol 2018); ook 100% bij 51 (Petzold et al., Cancers 2021) en 49 patiënten (Machnik et al., Ther Adv Gastroenterol 2025)"},
         {"m": "Ziekenhuisdagen per maand na plaatsing", "g": "4,2 minder", "b": "Opnames 1,4 per maand minder; voor tegen na plaatsing, 84 patiënten (Qu et al., Cardiovasc Intervent Radiol 2016)"},
         {"m": "Voelt zich beter na 30 dagen", "g": "85,7%", "b": "Minder buikklachten, kortademigheid en vermoeidheid; prospectief, 51 patiënten (Petzold et al., Cancers 2021)"},
         {"m": "Globale kwaliteit van leven na 1 week", "g": "beter (p=0,03)", "b": "Prospectief, 50 patiënten, mediane overleving 38 dagen (Robson et al., Palliat Support Care 2019)"}],
     "vgl_sam": {}},
    {"id": "alg", "titel": "Veiligheid",
     "regels": [
         {"m": "Katheterinfectie bij ascites", "g": "6,6%", "b": "9 van 137; één kathetergerelateerd overlijden (0,8%) (Knight et al., Cardiovasc Intervent Radiol 2018)"},
         {"m": "Infectie na een tweede of derde katheter", "g": "36,4%", "b": "Tegen 2,2% na de eerste (Machnik et al., Ther Adv Gastroenterol 2025)"},
         {"m": "Kathetercomplicaties bij ascites", "g": "24 van 45", "b": "38 complicaties, ernst niet vermeld (Robson et al., Palliat Support Care 2019)"}],
     "vgl_sam": {}}]
en['res_groepen'] = [
    {"id": "pleura", "titel": "Malignant pleural effusion",
     "regels": [
         {"m": "Spontaneous pleurodesis with daily drainage", "g": "47%", "b": "Versus 24% with every other day (ASAP; Wahidi et al., Am J Respir Crit Care Med 2017); 37.2% versus 11.4% with symptom-guided drainage (AMPLE-2; Muruganandan et al., Lancet Respir Med 2018)"},
         {"m": "Pleurodesis with talc through the catheter, day 35", "g": "43%", "b": "Versus 23% with placebo, without more blockages (IPC-PLUS; Bhatnagar et al., N Engl J Med 2018)"},
         {"m": "Thoracoscopic talc poudrage with catheter: pleurodesis at 6 months", "g": "84%", "b": "88% home the same day; retrospective, 100 patients (Khamooshi et al., J Bronchology Interv Pulmonol 2026)"}],
     "vgl_sam": {SLEUTEL: VGL_EN}},
    {"id": "ascites", "titel": "Malignant ascites",
     "regels": [
         {"m": "Technical success", "g": "100%", "b": "137 patients (Knight et al., Cardiovasc Intervent Radiol 2018); also 100% in 51 (Petzold et al., Cancers 2021) and 49 patients (Machnik et al., Ther Adv Gastroenterol 2025)"},
         {"m": "Hospital days per month after placement", "g": "4.2 fewer", "b": "1.4 fewer admissions per month; before versus after placement, 84 patients (Qu et al., Cardiovasc Intervent Radiol 2016)"},
         {"m": "Feels better at 30 days", "g": "85.7%", "b": "Less abdominal discomfort, breathlessness and fatigue; prospective, 51 patients (Petzold et al., Cancers 2021)"},
         {"m": "Global quality of life at 1 week", "g": "better (p=0.03)", "b": "Prospective, 50 patients, median survival 38 days (Robson et al., Palliat Support Care 2019)"}],
     "vgl_sam": {}},
    {"id": "alg", "titel": "Safety",
     "regels": [
         {"m": "Catheter infection in ascites", "g": "6.6%", "b": "9 of 137; one catheter-related death (0.8%) (Knight et al., Cardiovasc Intervent Radiol 2018)"},
         {"m": "Infection after a second or third catheter", "g": "36.4%", "b": "Versus 2.2% after the first (Machnik et al., Ther Adv Gastroenterol 2025)"},
         {"m": "Catheter complications in ascites", "g": "24 of 45", "b": "38 complications, severity not reported (Robson et al., Palliat Support Care 2019)"}],
     "vgl_sam": {}}]

VGL_STUDIES = [U_TIME2, U_AMPLE, U_WANG, U_IYER, U_MOSA, U_PENZ]
nl['vgl_pop'] = {sl(u): 'pleura' for u in VGL_STUDIES}
en['vgl_pop'] = dict(nl['vgl_pop'])
nl['vgl_res'] = {
    sl(U_TIME2): "Kortademigheid na 42 dagen gelijk (24,7 tegen 24,4 mm; p=0,96); <span class=\"irplus\">initiële opname 0 tegen 4 dagen</span>; bijwerkingen 40% tegen 13% (p=0,002).",
    sl(U_AMPLE): "<span class=\"irplus\">Effusie-gerelateerde opname 1 tegen 4 dagen</span> (p&lt;0,001), totale opname 10 tegen 12 dagen (p=0,03); nieuwe drainage 4,1% tegen 22,5%; kortademigheid gelijk.",
    sl(U_WANG): "Pleurodese 56,4% tegen 88,0% (RR 1,56 voor talk); cellulitis en verstopping vaker met de katheter; <span class=\"irplus\">minder nieuwe ingrepen</span> (RR 3,24 na talk); mortaliteit gelijk.",
    sl(U_IYER): "Geen verschil in overleving of kortademigheid; <span class=\"irplus\">herhaalde pleurale ingrepen minder vaak</span> (RR 0,32); cellulitis vaker met de katheter (RR 5,83).",
    sl(U_MOSA): "Opname 1 tegen 7 dagen; pleurodese 25,4% tegen 100%; 12-maandsoverleving 13,3% tegen 62,1%, na correctie voor ECOG niet verschillend (HR 0,78; p=0,45).",
    sl(U_PENZ): "Gemiddelde kosten niet verschillend (verschil 401 dollar, niet significant); drainagekosten hoger met de katheter; <span class=\"irplus\">goedkoper bij overleving korter dan 14 weken</span>."}
en['vgl_res'] = {
    sl(U_TIME2): "Breathlessness at 42 days equal (24.7 versus 24.4 mm; p=0.96); <span class=\"irplus\">initial stay 0 versus 4 days</span>; adverse events 40% versus 13% (p=0.002).",
    sl(U_AMPLE): "<span class=\"irplus\">Effusion-related stay 1 versus 4 days</span> (p&lt;0.001), total stay 10 versus 12 days (p=0.03); further drainage 4.1% versus 22.5%; breathlessness equal.",
    sl(U_WANG): "Pleurodesis 56.4% versus 88.0% (RR 1.56 for talc); cellulitis and blockage more frequent with the catheter; <span class=\"irplus\">fewer further procedures</span> (RR 3.24 after talc); mortality equal.",
    sl(U_IYER): "No difference in survival or breathlessness; <span class=\"irplus\">repeat pleural procedures less frequent</span> (RR 0.32); cellulitis more frequent with the catheter (RR 5.83).",
    sl(U_MOSA): "Stay 1 versus 7 days; pleurodesis 25.4% versus 100%; 12-month survival 13.3% versus 62.1%, not different after adjustment for ECOG (HR 0.78; p=0.45).",
    sl(U_PENZ): "Mean costs not different (difference 401 dollars, not significant); drainage costs higher with the catheter; <span class=\"irplus\">cheaper with survival shorter than 14 weeks</span>."}
nl['res_noot'] = "Bij pleuravocht steunt de vergelijking op open-label RCT's en meta-analyses daarvan; bij maligne ascites zijn er alleen cohorten en voor-na-vergelijkingen zonder controlegroep, bij patiënten met een zeer korte levensverwachting."
en['res_noot'] = "In pleural effusion the comparison rests on open-label RCTs and meta-analyses of them; in malignant ascites there are only cohorts and before-and-after comparisons without a control group, in patients with a very short life expectancy."
for d_ in (nl, en):
    d_.pop('vgl_sam', None)  # in lay 2 staat de samenvatting per groep
    d_.pop('nl_regel', None)  # geen Nederlandse richtlijn of vergoedingsstandpunt op de pagina

c['bijgewerkt'] = DATUM
sla('content.json', c)

# ---------- vergelijkingen: modaliteiten en handmatige vastlegging ----------
vp = P('pipeline', 'vergelijkingen.py')
src = open(vp, encoding='utf-8').read()
if "'pleurakatheter'" not in src:
    src = src.replace("    'biopsie': ('Beeldgeleide naaldbiopsie', 'Image-guided needle biopsy'),  # alleen via vergelijkingen-correcties, niet automatisch\n",
                      "    'biopsie': ('Beeldgeleide naaldbiopsie', 'Image-guided needle biopsy'),  # alleen via vergelijkingen-correcties, niet automatisch\n"
                      "    'pleurakatheter': ('Getunnelde pleurakatheter', 'Indwelling pleural catheter'),  # alleen via vergelijkingen-correcties\n"
                      "    'pleurodese': ('Talkpleurodese', 'Talc pleurodesis'),  # alleen via vergelijkingen-correcties\n")
    src = src.replace("'pleura', 'neurolyse', 'biopsie'}", "'pleura', 'neurolyse', 'biopsie', 'pleurakatheter'}")
    assert "'pleurakatheter'}" in src and "'pleurodese': (" in src
    open(vp, 'w', encoding='utf-8').write(src)

corr = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, reden in [
        (U_TIME2, ["pleurakatheter", "pleurodese"], "TIME2: getunnelde pleurakatheter tegen talkpleurodese"),
        (U_AMPLE, ["pleurakatheter", "pleurodese"], "AMPLE: getunnelde pleurakatheter tegen talkpleurodese"),
        (U_WANG, ["pleurakatheter", "pleurodese"], "meta-analyse van RCT's, katheter tegen talkpleurodese"),
        (U_IYER, ["pleurakatheter", "pleurodese"], "meta-analyse van RCT's, katheter tegen pleurodese"),
        (U_MOSA, ["pleurakatheter", "pleurodese"], "prospectief niet-gerandomiseerd cohort, katheter tegen talkpleurodese"),
        (U_PENZ, ["pleurakatheter", "pleurodese"], "kostenanalyse binnen TIME2, katheter tegen talkpleurodese"),
        (U_IPCPLUS, [], "talk of placebo via de katheter: regime binnen dezelfde behandeling"),
        (U_AMPLE2, [], "drainageschema binnen dezelfde behandeling"),
        (U_ASAP, [], "drainagefrequentie binnen dezelfde behandeling")]:
    corr['pubs'][sl(u)] = {"vs": vs, "reden": reden, "door": "handmatig " + DATUM + " (effusie-drainage)"}
sla('pipeline/vergelijkingen-correcties.json', corr)

# ---------- gezien ----------
g = laad('pipeline/gezien.json')
have = {(x.get('doi') or '').lower() for x in g}
for doi, titel, reden in [
        ("10.1378/chest.13-2481", "Comparing cost of indwelling pleural catheter vs talc pleurodesis for malignant pleural effusion", "kostenanalyse binnen TIME2; core, Kracht van IR (kanttekening) en vgl_res"),
        ("10.1007/s00270-015-1258-1", "The Impact of Tunneled Catheters for Ascites and Peritoneal Carcinomatosis on Patient Rehospitalizations", "al geciteerd op de pagina (CVIR 2016, 84 patiënten) maar ontbrak in de literatuur; core")]:
    if doi in have:
        continue
    g.append({"doi": doi, "titel": titel, "datum": DATUM, "kaart": KID, "besluit": "opgenomen", "reden": reden, "bron": "eigen"})
sla('pipeline/gezien.json', g)

# ---------- vastleggen ----------
NOTITIE = (
    "19-12-2026 werker 4: alle stappen en stap 5 (lay 2). "
    "Richtlijnen: BTS 2023 (Thorax), ATS/STS/STR 2018 (thoracic.org-pdf) en ERS/EACTS 2019 (OUP) geopend en nagelezen; gl_kort voor alle drie. Geen Nederlandse richtlijn op de pagina, dus geen nl_regel; voor maligne ascites geen richtlijn. "
    "Vergelijkingen: modaliteiten 'pleurakatheter' en 'pleurodese' toegevoegd aan pipeline/vergelijkingen.py (alleen label, geen automatische herkenning; 'pleura' omvatte beide armen) en zes studies handmatig vastgelegd als pleurakatheter|pleurodese (TIME2, AMPLE, Wang, Iyer, Mosalanejad, Penz); IPC-PLUS, AMPLE-2 en ASAP als regime binnen dezelfde behandeling. "
    "Correcties: Mosalanejad (Eur J Med Res 2026) stond als rct, is een prospectief niet-gerandomiseerd cohort; Petzold (Cancers 2021) mat het aandeel dagen in het ziekenhuis, geen opnamepercentage. Eerste auteurs aangevuld (Davies, Thomas, Iyer, Wahidi, Petzold, Mosalanejad). "
    "Toegevoegd omdat al geciteerd of voor de kosten: Qu et al., CVIR 2016 (84 patiënten, ziekenhuisgebruik bij ascites) en Penz et al., Chest 2014 (kosten binnen TIME2). "
    "Weggehaald omdat de bron niet op de pagina of in de repo staat: een vierde ascitescohort van 56 patiënten met 100% technisch succes, graad 3-peritonitis 7% en lokale infectie 4% 'in een ander cohort', een mediane overleving van 18 dagen naast de 18,5 van Knight. "
    "Voordelencheck: onderbouwd zijn opname (TIME2, AMPLE), nieuwe ingrepen (AMPLE, Iyer), ziekenhuisgebruik bij ascites (Qu, voor-na) en kosten (Penz: gelijk, alleen bij overleving korter dan 14 weken lager; kanttekening). "
    "Niet te onderbouwen met vergelijkende getallen: verdoving (lokaal tegen sedatie bij thoracoscopie), herstel en terugkeer naar dagelijks leven, tijd tot systemische therapie, dagbehandeling als vast gegeven (alleen 88% dezelfde dag naar huis bij Khamooshi, zonder vergelijking), kosten bij ascites tegenover herhaalde puncties (alleen congresabstracts JVIR 2014 en JVIR 2021 zonder abstracttekst; Qu noemt een besparing in dollars zonder basis voor een verhouding). "
    "Ontbrekende sleutelstudies om te beoordelen: TACTIC (Lancet Respir Med 2025, talkpoudrage met of zonder katheter; stond als niet in te zien in lim, daar weggehaald), Olfert et al. (Respirology 2017, kosteneffectiviteit katheter tegen talk), CVIR Oncology 2026 (Aspira-katheter bij ascites, 124 patiënten, doi 10.1007/s44343-026-00047-1, in het archief), AMPLE-3 (katheter tegen VATS-pleurodese).")
pm = laad('pipeline/paginamodel.json')
for x in pm['paginas']:
    if x['id'] == KID:
        x.update({'status': 'af', 'datum': DATUM, 'notities': NOTITIE, 'voordelen': True, 'opzet2': True})
sla('pipeline/paginamodel.json', pm)
ng = laad('pipeline/nagelopen.json'); ng[KID] = DATUM; sla('pipeline/nagelopen.json', ng)
print('ok')
