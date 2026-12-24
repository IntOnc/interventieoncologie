#!/usr/bin/env python3
# Kaartenronde 2026-12-24 (tweede run), pagina gastrostomie (radiologische gastrostomie bij kankerpatiënten).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo, data/archief/screening/JJJJ.json):
# - Strijbos et al., Endosc Int Open 2019 (10.1055/a-0953-1524): 760 ingrepen, 97,1% tegen 91,2%, 26,4% tegen 2,7%.
# - Sabir et al., JVIR 2014 (10.1016/j.jvir.2013.11.033): poliklinisch, 113 van 121 vroeg gevoed, mediaan 4 uur.
# - Currie et al., Diagn Interv Imaging 2018 (10.1016/j.diii.2018.04.005): 78% na eerder mislukte endoscopie (88 patiënten).
# - Litwin et al., Abdom Radiol 2021 (10.1007/s00261-021-03115-7): PTAG 95,5% (337 van 353), bij ascites 94,8% (182 van 192).
# - Nakama et al., Surgery 2024 (10.1016/j.surg.2023.09.035): 3684 PTEG, complicaties 1,3%.
# - O'Connor et al., J Palliat Med 2014 (data/bronnen/abstracts.json): "All except one patient had satisfactory gastrostomy function" (69).
import json, os, re

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'gastrostomie'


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


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties in core ----------
STR = 'https://doi.org/10.1055/a-0953-1524'
SAB = 'https://doi.org/10.1016/j.jvir.2013.11.033'
CUR = 'https://doi.org/10.1016/j.diii.2018.04.005'
LIT = 'https://doi.org/10.1007/s00261-021-03115-7'
NAK = 'https://doi.org/10.1016/j.surg.2023.09.035'
nieuw = [
    (
        ["Percutaneous endoscopic versus radiologic gastrostomy for enteral feeding: a retrospective analysis on outcomes and complications",
         "Endoscopy International Open · 2019", STR,
         "<b>Opzet:</b> retrospectieve analyse in één centrum van alle eerste endoscopische (januari 2008 tot april 2016) en radiologische gastrostomieën (januari 2010 tot april 2016) bij volwassenen: 760 ingrepen, 469 radiologisch en 291 endoscopisch; de meest voorkomende indicaties waren hoofd-halskanker, CVA en ALS. <b>Resultaten:</b> plaatsing geslaagd bij 97,1% radiologisch tegen 91,2% endoscopisch (p=0,001); proceduregerelateerde sterfte 0,4% tegen 1,7% (p=0,113); 30-daagse sterfte 5,1% tegen 10,7% (p=0,481 na multivariabele correctie); sondegerelateerde complicaties vaker na radiologische plaatsing, vroeg 26,4% tegen 2,7% en laat 31,5% tegen 8,6% (beide p≤0,001); majeure complicaties en infecties verschilden niet. <b>Betekenis:</b> een groot cohort met voor- en nadelen aan beide kanten: radiologische plaatsing slaagde vaker, endoscopische plaatsing gaf minder sondeproblemen en volgens de auteurs minder pijn. Niet gerandomiseerd en met verschillende indicaties per groep; de auteurs adviseren de keuze vooral te laten afhangen van lokale faciliteiten en expertise.",
         201901, "Strijbos et al.", {"d": "retro", "n": 760, "cmp": 1, "t": "C"}],
        ["Percutaneous endoscopic versus radiologic gastrostomy for enteral feeding: a retrospective analysis on outcomes and complications",
         "Endoscopy International Open · 2019", STR,
         "<b>Design:</b> single-centre retrospective analysis of all initial endoscopic (January 2008 to April 2016) and radiological gastrostomies (January 2010 to April 2016) in adults: 760 procedures, 469 radiological and 291 endoscopic; the most common indications were head and neck cancer, stroke and ALS. <b>Results:</b> successful placement in 97.1% radiological versus 91.2% endoscopic (p=0.001); procedure-related mortality 0.4% versus 1.7% (p=0.113); 30-day mortality 5.1% versus 10.7% (p=0.481 after multivariable adjustment); tube-related complications more frequent after radiological placement, early 26.4% versus 2.7% and late 31.5% versus 8.6% (both p≤0.001); major complications and infections did not differ. <b>Significance:</b> a large cohort with advantages and drawbacks on both sides: radiological placement succeeded more often, endoscopic placement gave fewer tube problems and, according to the authors, less pain. Non-randomised and with different indications per group; the authors advise basing the choice mainly on local facilities and expertise.",
         201901, "Strijbos et al.", {"d": "retro", "n": 760, "cmp": 1, "t": "C"}],
    ),
    (
        ["Early initiation of enteral feeding in cancer patients after outpatient percutaneous fluoroscopy-guided gastrostomy catheter placement",
         "Journal of Vascular and Interventional Radiology · 2014", SAB,
         "<b>Opzet:</b> 121 opeenvolgende kankerpatiënten (2008, één centrum) die poliklinisch een doorlichtingsgeleide gastrostomie voor voeding kregen; na een uur afzuigen werd ten minste 3 uur na plaatsing met voeden begonnen, met controle de volgende werkdag; uitkomsten tot 30 dagen uit het dossier. <b>Resultaten:</b> 98% (118 van 121) voldeed aan de criteria voor vroege voeding en 93% (113 van 121) werd vroeg gevoed; mediane tijd tot de eerste voeding 4 uur (interkwartielafstand 3,7 tot 4,4); bij 108 patiënten met follow-up minor complicaties 14% (15 van 108) en majeure complicaties 1% (1 van 108); geen complicaties door de vroege voeding. <b>Betekenis:</b> radiologische gastrostomie kan bij kankerpatiënten poliklinisch, met voeding dezelfde dag en volgens de auteurs zonder routinematige opname. Eén centrum, zonder vergelijkingsgroep.",
         201401, "Sabir et al.", {"d": "retro", "n": 121, "t": "B"}],
        ["Early initiation of enteral feeding in cancer patients after outpatient percutaneous fluoroscopy-guided gastrostomy catheter placement",
         "Journal of Vascular and Interventional Radiology · 2014", SAB,
         "<b>Design:</b> 121 consecutive cancer patients (2008, single centre) who had an outpatient fluoroscopy-guided gastrostomy for nutrition; after one hour of suction, feeding started at least 3 hours after placement, with follow-up the next business day; outcomes to 30 days from the medical records. <b>Results:</b> 98% (118 of 121) met the criteria for early feeding and 93% (113 of 121) were fed early; median time to first feeding 4 hours (interquartile range 3.7 to 4.4); among 108 patients with follow-up, minor complications 14% (15 of 108) and major complications 1% (1 of 108); no complications attributable to early feeding. <b>Significance:</b> radiological gastrostomy can be performed as an outpatient procedure in cancer patients, with feeding the same day and, according to the authors, without routine hospital admission. Single centre, without a comparison group.",
         201401, "Sabir et al.", {"d": "retro", "n": 121, "t": "B"}],
    ),
    (
        ["Push versus pull gastrostomy in cancer patients: A single center retrospective analysis of complications and technical success rates",
         "Diagnostic and Interventional Imaging · 2018", CUR,
         "<b>Opzet:</b> retrospectieve analyse in één centrum van 304 kankerpatiënten die werden verwezen voor een primaire gastrostomie, van wie 88 (29%) na een eerdere mislukte endoscopische poging; push- tegen pull-techniek, 189 voor voeding en 115 voor ontlasting. <b>Resultaten:</b> technisch succes 91%: 78% na een eerder mislukte endoscopie en 97% zonder de mislukkingen na eerdere endoscopie; minor complicaties binnen 30 dagen 17,2% na push tegen 7,5% na pull (p<0,05); majeure complicaties 5,3% tegen 5,6%; bij ontlasting gaf de pull-techniek minder minor en majeure complicaties; geen verschil naar ervaring van de operateur. <b>Betekenis:</b> de plaatsing lukt meestal ook als endoscopie eerder mislukte, maar minder vaak dan in een ongeselecteerde groep. Retrospectief en niet gerandomiseerd tussen de technieken.",
         201801, "Currie et al.", {"d": "retro", "n": 304, "cmp": 1, "t": "C"}],
        ["Push versus pull gastrostomy in cancer patients: A single center retrospective analysis of complications and technical success rates",
         "Diagnostic and Interventional Imaging · 2018", CUR,
         "<b>Design:</b> single-centre retrospective analysis of 304 cancer patients referred for primary gastrostomy, 88 (29%) of whom after a previous failed endoscopic attempt; push versus pull technique, 189 for feeding and 115 for decompression. <b>Results:</b> technical success 91%: 78% after previously failed endoscopy and 97% when excluding failures associated with prior endoscopy; minor complications within 30 days 17.2% after push versus 7.5% after pull (p<0.05); major complications 5.3% versus 5.6%; for decompression the pull technique gave fewer minor and major complications; no difference by operator experience. <b>Significance:</b> placement usually succeeds even after a failed endoscopy, but less often than in an unselected group. Retrospective and not randomised between techniques.",
         201801, "Currie et al.", {"d": "retro", "n": 304, "cmp": 1, "t": "C"}],
    ),
    (
        ["Safety and efficacy of percutaneous transabdominal and transesophageal decompression gastric catheters for palliation of malignant bowel obstruction",
         "Abdominal Radiology · 2021", LIT,
         "<b>Opzet:</b> retrospectieve analyse in één centrum (maart 2013 tot augustus 2018) van 385 patiënten met maligne darmobstructie bij wie een ontlastende maagkatheter werd geprobeerd: 394 pogingen, 353 transabdominaal (PTAG) en 41 transoesofageaal (PTEG), met een subgroep met ascites. <b>Resultaten:</b> technisch succes 95,5% (337 van 353) voor PTAG en 97,6% (40 van 41) voor PTEG; complicaties bij 13,9% van de patiënten na PTAG en 22,5% na PTEG (p=0,16); bij darmobstructie met ascites technisch succes 94,8% (182 van 192 patiënten) en complicaties bij 12,9% (17 van 132). <b>Betekenis:</b> de grootste serie radiologische ontlastingsgastrostomie op deze pagina, met een hoger technisch succes bij ascites dan de oudere serie van Shaw et al. Retrospectief; het abstract noemt geen symptoomuitkomsten.",
         202101, "Litwin et al.", {"d": "retro", "n": 385, "t": "C"}],
        ["Safety and efficacy of percutaneous transabdominal and transesophageal decompression gastric catheters for palliation of malignant bowel obstruction",
         "Abdominal Radiology · 2021", LIT,
         "<b>Design:</b> single-centre retrospective analysis (March 2013 to August 2018) of 385 patients with malignant bowel obstruction in whom a decompression gastric catheter was attempted: 394 attempts, 353 transabdominal (PTAG) and 41 transoesophageal (PTEG), with a subgroup with ascites. <b>Results:</b> technical success 95.5% (337 of 353) for PTAG and 97.6% (40 of 41) for PTEG; complications in 13.9% of patients after PTAG and 22.5% after PTEG (p=0.16); in bowel obstruction with ascites technical success 94.8% (182 of 192 patients) and complications in 12.9% (17 of 132). <b>Significance:</b> the largest series of radiological venting gastrostomy on this page, with higher technical success in ascites than the older series by Shaw et al. Retrospective; the abstract reports no symptom outcomes.",
         202101, "Litwin et al.", {"d": "retro", "n": 385, "t": "C"}],
    ),
    (
        ["Patient characteristics and procedural and safety outcomes of percutaneous transesophageal gastro-tubing: A nationwide database study in Japan",
         "Surgery · 2024", NAK,
         "<b>Opzet:</b> retrospectief cohort uit de landelijke Japanse opnamedatabase (Diagnosis Procedure Combination, april 2012 tot maart 2020) van alle patiënten met een percutane transoesofageale gastrostomie (PTEG): 3684 patiënten, 1455 voor ontlasting en 2193 voor voeding; in de ontlastingsgroep vaker kanker. <b>Resultaten:</b> complicaties bij 47 patiënten (1,3%); de meest gegeven behandeling na PTEG was een erytrocytentransfusie (3,9%), gevolgd door vroege vervanging van de sonde (3,3%); percutane drainage bij 4 en arteriële embolisatie bij 1 patiënt, geen chirurgie. <b>Betekenis:</b> de grootste dataset over de veiligheid van de transoesofageale route. Een administratieve database onderschat complicaties mogelijk, en er zijn geen klinische uitkomsten zoals symptoomverlichting.",
         202401, "Nakama et al.", {"d": "retro", "n": 3684, "mc": 1, "t": "C"}],
        ["Patient characteristics and procedural and safety outcomes of percutaneous transesophageal gastro-tubing: A nationwide database study in Japan",
         "Surgery · 2024", NAK,
         "<b>Design:</b> retrospective cohort from the Japanese nationwide inpatient database (Diagnosis Procedure Combination, April 2012 to March 2020) of all patients with percutaneous transoesophageal gastro-tubing (PTEG): 3684 patients, 1455 for decompression and 2193 for feeding; cancer was more frequent in the decompression group. <b>Results:</b> complications in 47 patients (1.3%); the most common treatment after PTEG was red blood cell transfusion (3.9%), followed by early tube replacement (3.3%); percutaneous drainage in 4 and transcatheter arterial embolisation in 1 patient, none required surgery. <b>Significance:</b> the largest dataset on the safety of the transoesophageal route. An administrative database may underestimate complications, and there are no clinical outcomes such as symptom relief.",
         202401, "Nakama et al.", {"d": "retro", "n": 3684, "mc": 1, "t": "C"}],
    ),
]
for rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl['core'].append(rn)
        en['core'].append(re_)

# Samenvatting Páez-Carpio: '41 patiënten (91,1%)' staat niet in het abstract (taak 9b850f50a1); weghalen.
P = nl['latest'][[norm(r[2]) for r in nl['latest']].index('journals.sagepub.com/doi/10.1177/08465371261437627')]
P[3] = P[3].replace('; 41 patiënten (91,1%) konden weer orale intake hervatten', '')
P = en['latest'][[norm(r[2]) for r in en['latest']].index('journals.sagepub.com/doi/10.1177/08465371261437627')]
P[3] = P[3].replace('; 41 patients (91.1%) were able to resume oral intake', '')

# ---------- 2. Tekstwijzigingen (zes) ----------
# (1) cureren: vgl_res Hoffer onder 30 woorden
H = 'doi.org/10.1016/s1051-0443(99)70058-8'
vervang_veld(nl['vgl_res'], H,
    "Radiologische gastrojejunostomie tegen PEG: <span class=\"irplus\">toegang geslaagd bij 66 van 66 tegen 63 van 69</span> (p=0,014) en minder pneumonie, maar ingreep 53 tegen 24 minuten en meer sondeproblemen op lange termijn (17 tegen vier).",
    "Radiologische gastrojejunostomie tegen PEG: <span class=\"irplus\">toegang 66 van 66 tegen 63 van 69</span> (p=0,014), minder pneumonie; ingreep 53 tegen 24 minuten, meer late sondeproblemen (17 tegen vier).")
vervang_veld(en['vgl_res'], H,
    "Radiological gastrojejunostomy versus PEG: <span class=\"irplus\">access established in 66 of 66 versus 63 of 69</span> (p=0.014) and less pneumonia, but procedure 53 versus 24 minutes and more long-term tube problems (17 versus four).",
    "Radiological gastrojejunostomy versus PEG: <span class=\"irplus\">access in 66 of 66 versus 63 of 69</span> (p=0.014), less pneumonia; procedure 53 versus 24 minutes, more late tube problems (17 versus four).")

# (2) vgl_res en vgl_pop Strijbos et al. 2019 (vergelijking gastrostomie|endoscopisch)
SK = norm(STR)
nl['vgl_res'].setdefault(SK, "Eén centrum, 760 ingrepen: <span class=\"irplus\">plaatsing vaker geslaagd (97,1% tegen 91,2%)</span>, 30-daagse sterfte gelijk na correctie; vroege sondeproblemen 26,4% tegen 2,7%.")
en['vgl_res'].setdefault(SK, "Single centre, 760 procedures: <span class=\"irplus\">placement succeeded more often (97.1% versus 91.2%)</span>, 30-day mortality similar after adjustment; early tube problems 26.4% versus 2.7%.")
for taal in (nl, en):
    taal['vgl_pop'].setdefault(SK, 'voeding')

# (3) crit[2]: technisch succes bij ascites als bereik (Litwin et al. 2021 ligt hoger dan Shaw et al. 2013)
vervang_lijst(nl['crit'],
    "<b>Ascites</b> is geen absolute contra-indicatie als die vooraf wordt gedraineerd; het primaire technisch succes was dan 72% (Shaw et al., Ann Surg Oncol 2013). Zonder venster door de buikwand: de transoesofageale route (Páez-Carpio et al., Can Assoc Radiol J 2026).",
    "<b>Ascites</b> is geen absolute contra-indicatie als die vooraf wordt gedraineerd; het technisch succes was dan 72% tot 94,8% (Shaw et al., Ann Surg Oncol 2013; Litwin et al., Abdom Radiol 2021). Zonder venster door de buikwand: de transoesofageale route (Páez-Carpio et al., Can Assoc Radiol J 2026).")
vervang_lijst(en['crit'],
    "<b>Ascites</b> is not an absolute contraindication if drained beforehand; primary technical success was then 72% (Shaw et al., Ann Surg Oncol 2013). Without a window through the abdominal wall: the transoesophageal route (Páez-Carpio et al., Can Assoc Radiol J 2026).",
    "<b>Ascites</b> is not an absolute contraindication if drained beforehand; technical success was then 72% to 94.8% (Shaw et al., Ann Surg Oncol 2013; Litwin et al., Abdom Radiol 2021). Without a window through the abdominal wall: the transoesophageal route (Páez-Carpio et al., Can Assoc Radiol J 2026).")


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g

# (4) res_groepen ontlasting, regel ascites
vervang_lijst(groep(nl, 'ontlasting')['regels'],
    {"m": "Primair technisch succes bij ascites", "g": "72%", "b": "Secundair 77,4%; 84,6% van de mislukkingen door onvoldoende maagdistensie (Shaw et al., Ann Surg Oncol 2013)"},
    {"m": "Technisch succes bij ascites", "g": "72% tot 94,8%", "b": "Primair 72% van 93 ingrepen, mislukking vooral door onvoldoende maagdistensie (Shaw et al., Ann Surg Oncol 2013); 182 van 192 patiënten in een latere serie (Litwin et al., Abdom Radiol 2021)"})
vervang_lijst(groep(en, 'ontlasting')['regels'],
    {"m": "Primary technical success with ascites", "g": "72%", "b": "Secondary 77.4%; 84.6% of failures due to inadequate gastric distension (Shaw et al., Ann Surg Oncol 2013)"},
    {"m": "Technical success with ascites", "g": "72% to 94.8%", "b": "Primary 72% of 93 procedures, failure mainly due to inadequate gastric distension (Shaw et al., Ann Surg Oncol 2013); 182 of 192 patients in a later series (Litwin et al., Abdom Radiol 2021)"})

# (5) sterk.punten[0] en kort[0]: na mislukte endoscopie, met de grotere serie van Currie et al.
vervang_lijst(nl['sterk']['punten'],
    "<b>Mogelijk als endoscopie niet lukt</b>: CT-geleide plaatsing slaagde bij ovariumcarcinoom bij 76% na een mislukte endoscopische poging (Canaz et al., Cancers 2023).",
    "<b>Mogelijk als endoscopie niet lukt</b>: plaatsing slaagde bij 78% van 88 kankerpatiënten na een mislukte endoscopische poging (Currie et al., Diagn Interv Imaging 2018) en bij 76% bij ovariumcarcinoom (Canaz et al., Cancers 2023).")
vervang_lijst(en['sterk']['punten'],
    "<b>Possible when endoscopy fails</b>: CT-guided placement in ovarian cancer succeeded in 76% after a failed endoscopic attempt (Canaz et al., Cancers 2023).",
    "<b>Possible when endoscopy fails</b>: placement succeeded in 78% of 88 cancer patients after a failed endoscopic attempt (Currie et al., Diagn Interv Imaging 2018) and in 76% in ovarian cancer (Canaz et al., Cancers 2023).")
vervang_lijst(nl['sterk']['kort'], ["Als endoscopie niet lukt", "76% geslaagd na een mislukte endoscopische poging"],
              ["Als endoscopie niet lukt", "76% tot 78% geslaagd na een mislukte endoscopische poging"])
vervang_lijst(en['sterk']['kort'], ["When endoscopy fails", "76% successful after a failed endoscopic attempt"],
              ["When endoscopy fails", "76% to 78% successful after a failed endoscopic attempt"])
for taal in (nl, en):
    br = taal['sterk']['bronnen']
    if not any(b['u'] == CUR for b in br):
        br.insert(0, {"t": "Currie et al., Diagn Interv Imaging 2018", "u": CUR})

# (6) results[3]: ascites, met Litwin et al. en de juiste bron voor 68 van 69 (O'Connor et al.)
vervang_lijst(nl['results'],
    "<b>Ascites</b>: primair technisch succes 72% en secundair 77,4%, complicaties 13,9% (majeur 9,7%) en mediane overleving 28,5 dagen (Shaw et al., Ann Surg Oncol 2013); na drainage van volumineuze ascites functioneerde de sonde bij 68 van 69 patiënten (J Palliat Med 2014).",
    "<b>Ascites</b>: primair technisch succes 72% en secundair 77,4%, complicaties 13,9% (majeur 9,7%) en mediane overleving 28,5 dagen (Shaw et al., Ann Surg Oncol 2013); later <b>94,8%</b> (182 van 192; Litwin et al., Abdom Radiol 2021); na drainage van volumineuze ascites functioneerde de sonde bij 68 van 69 patiënten (O'Connor et al., J Palliat Med 2014).")
vervang_lijst(en['results'],
    "<b>Ascites</b>: primary technical success 72% and secondary 77.4%, complications 13.9% (major 9.7%) and median survival 28.5 days (Shaw et al., Ann Surg Oncol 2013); after drainage of voluminous ascites the tube functioned in 68 of 69 patients (J Palliat Med 2014).",
    "<b>Ascites</b>: primary technical success 72% and secondary 77.4%, complications 13.9% (major 9.7%) and median survival 28.5 days (Shaw et al., Ann Surg Oncol 2013); later <b>94.8%</b> (182 of 192; Litwin et al., Abdom Radiol 2021); after drainage of voluminous ascites the tube functioned in 68 of 69 patients (O'Connor et al., J Palliat Med 2014).")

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


ARCHIEF = [
    ('10.1055/a-0953-1524', '31673622', 'Percutaneous endoscopic versus radiologic gastrostomy for enteral feeding: a retrospective analysis on outcomes and complications.', K, 'opgenomen', 'retrospectief, 760 ingrepen (469 radiologisch, 291 endoscopisch): plaatsing geslaagd 97,1% tegen 91,2%, 30-daagse sterfte gelijk na correctie, sondeproblemen vroeg 26,4% tegen 2,7%; core en vgl_res'),
    ('10.1016/j.jvir.2013.11.033', '24674218', 'Early initiation of enteral feeding in cancer patients after outpatient percutaneous fluoroscopy-guided gastrostomy catheter placement.', K, 'opgenomen', '121 kankerpatiënten poliklinisch, 113 van 121 vroeg gevoed (mediaan 4 uur), majeur 1%; core en belasting (opname)'),
    ('10.1016/j.diii.2018.04.005', '29716845', 'Push versus pull gastrostomy in cancer patients: A single center retrospective analysis of complications and technical success rates.', K, 'opgenomen', '304 kankerpatiënten, technisch succes 78% na eerder mislukte endoscopie (88), push meer minor complicaties (17,2% tegen 7,5%); core en sterk'),
    ('10.1007/s00261-021-03115-7', '33999283', 'Safety and efficacy of percutaneous transabdominal and transesophageal decompression gastric catheters for palliation of malignant bowel obstruction.', K, 'opgenomen', 'grootste serie ontlasting (385): PTAG 95,5%, bij ascites 94,8%, hoger dan Shaw 2013 (72%); core, crit, results en res_groepen'),
    ('10.1016/j.surg.2023.09.035', '37945482', 'Patient characteristics and procedural and safety outcomes of percutaneous transesophageal gastro-tubing: A nationwide database study in Japan.', K, 'opgenomen', 'landelijke Japanse database, 3684 PTEG, complicaties 1,3%; core'),
    ('10.1016/j.clnesp.2017.10.014', '29460789', 'Percutaneous endoscopic gastrostomy (PEG) versus radiologically inserted gastrostomy (RIG): A comparison of outcomes at an Australian teaching hospital.', K, 'gezien_archief', 'retrospectief ongecorrigeerd (52 RIG, 85 PEG): sonde-uitval 26,5% tegen 2,4%, 1-jaarssterfte 46,2% tegen 16,7% (geen verschil na 30 dagen, selectie); ongunstig voor RIG, zelfde boodschap als Strijbos 2018 en 2019 op de pagina'),
    ('10.1007/s00464-018-6339-1', '30132209', 'Complications of percutaneous endoscopic and radiologic gastrostomy tube insertion: a KASID (Korean Association for the Study of Intestinal Diseases) study.', K, 'gezien_archief', 'retrospectief multicentrisch (94 PRG, 324 PEG): minor 19,1% tegen 16,4%, majeur 14,9% tegen 12,3%, geen verschil; indicaties verschillen; pagina heeft grotere vergelijkingen'),
    ('10.1111/1754-9485.12932', '31402568', 'Outcomes of radiologically inserted gastrostomy versus percutaneous endoscopic gastrostomy.', K, 'gezien_archief', 'retrospectief (95 RIG, 307 PEG, 84% hoofd-halskanker): RIG 5,4 keer vaker gedisloceerd, minder minor complicaties; geen percentages per arm in het abstract'),
    ('10.25259/ajir_21_2021', None, 'Is percutaneous radiologic gastrostomy safer than percutaneous endoscopic gastrostomy?', K, 'gezien_archief', 'retrospectief (519 PRG, 270 PEG): majeure bijwerkingen gelijk (p=0,938); geen percentages per arm in het abstract'),
    ('10.2214/ajr.169.6.9393163', '9393163', 'Percutaneous radiologic and endoscopic gastrostomy: a 3-year institutional analysis of procedure performance.', K, 'gezien_archief', 'historisch (1997), 68 PRG tegen 114 PEG: succes 100% tegen 95%, vaker zonder sedatie (25% tegen 0%); oud tijdperk, nieuwere vergelijkingen op de pagina'),
    ('10.1001/archsurg.133.10.1076', '9790204', 'Outcomes of surgical, percutaneous endoscopic, and percutaneous radiologic gastrostomies.', K, 'gezien_archief', 'historisch en klein (82, waarvan 44 PRG): geen verschil in complicaties, sondefunctie na 1 jaar lager na PRG (niet significant)'),
    ('10.1017/s0022215106000661', '16772054', 'Percutaneous endoscopic, radiological and surgical gastrostomy tubes: a comparison study in head and neck cancer patients.', K, 'gezien_archief', 'klein (28 RIG, 40 PEG, 10 chirurgisch) bij hoofd-halskanker, ongunstig voor RIG (2 tegen 0 sterfgevallen, geen p-waarden); te klein, zelfde richting als Kohli en Clinical Otolaryngology 2009 op de pagina'),
    ('10.1046/j.1445-2197.2003.t01-1-02695.x', None, 'Comparison of the use of endoscopic and radiologic gastrostomy in a single head and neck cancer unit', K, 'gezien_archief', 'klein (18 PRG, 56 PEG): complicaties 44% tegen 11% (p=0,004), auteurs noemen selectiebias; ongunstig voor PRG maar te klein, zelfde richting als Silas 2005 op de pagina'),
    ('10.1093/jjco/hyt069', '23698854', 'Percutaneous radiologic gastrostomy in patients with malignant pharyngoesophageal obstruction.', K, 'gezien_archief', 'serie 105 PRG bij faryngo-oesofageale obstructie, succes 100%, ernstige complicaties 2,9%; Tessier (269) op de pagina is groter'),
    ('10.1007/s00270-015-1170-8', '26148649', 'CT-Guided Percutaneous Radiologic Gastrostomy for Patients with Head and Neck Cancer: A Retrospective Evaluation in 177 Patients.', K, 'gezien_archief', 'CT-geleide PRG bij 177 hoofd-halspatiënten: succes 97,7%, majeur 4,0%; ondersteunt de pagina, geen nieuwe boodschap naast Tessier'),
    ('10.1148/radiol.15141327', '25775194', 'Radiologically Guided Placement of Mushroom-retained Gastrostomy Catheters: Long-term Outcomes of Use in 300 Patients at a Single Center.', K, 'gezien_archief', 'pull-type radiologische gastrostomie bij 300 patiënten, minderheid oncologisch (98 van 300): succes 98,4%, majeur 3,7%; techniekserie'),
    ('10.1136/spcare-2022-003895', '36104161', 'Venting percutaneous radiologic gastrostomy in malignant bowel obstruction: safety and effectiveness in a comprehensive cancer centre.', K, 'gezien_archief', 'prospectief maar klein (21): verlichting bij 95,2%, geen majeure complicaties, mediane overleving 13 dagen; Thampy en Litwin op de pagina zijn groter'),
    ('10.1016/j.jvir.2021.04.019', '33957245', 'Percutaneous Gastrostomy Compared with Esophageal Stent Placement for the Treatment of Esophageal Cancer with Dysphagia.', K, 'gezien_archief', 'retrospectief ongecorrigeerd (66 gastrostomie, 47 stent): minder pijn en dislocatie na gastrostomie; route niet vermeld, Song 2020 (propensity, 568) op de pagina beantwoordt dezelfde vraag'),
    ('10.1016/j.acra.2024.03.008', '38521613', 'Interdisciplinary Approach to Expedited Outpatient Gastrostomy Tube Placement in Head and Neck Cancer Patients: A Single Center Retrospective Study.', K, 'gezien_archief', 'zorgpad poliklinische plaatsing (90 tegen 52): 11,1 dagen sneller en lagere charges; geen vergelijking met een andere behandeling, alleen Amerikaanse charges'),
    ('10.1002/ueg2.12467', '37948117', 'To push or to pull? A clinical audit on the efficacy and safety of the pull and push percutaneous endoscopic gastrostomy techniques in oncological patients.', K, 'gezien_archief', 'twee endoscopische technieken (994 patiënten), geen radiologische arm; Teich (RCT) op de pagina'),
    ('10.1007/s11604-025-01770-0', '40156741', 'Investigation of tube replacement cases of percutaneous transesophageal gastro-tubing in cancer patients.', K, 'gezien_archief', 'beschrijvend: 56 van 236 PTEG-patiënten kregen een vervanging, vooral door disfunctie; geen nieuwe uitkomst naast Páez-Carpio en Nakama'),
]
for doi, pmid, titel, kaart, besluit, reden in ARCHIEF:
    gz(doi, titel, besluit, reden, 'archief', kaart=kaart, pmid=pmid)

# overige niveau B uit het archief: alleen endoscopische plaatsing, geen radiologische arm
O = laad('data/archief/overzicht.json')
for x in O['kaarten'][K]['kandidaten']:
    if x.get('niveau') != 'B':
        continue
    t = x['titel']
    if re.search(r'endoscopic gastrostomy|\bPEG\b', t, re.I) and not re.search(r'radiolog|fluoro|\bRIG\b|\bPRG\b|image|surgical|open gastrostomy|versus|vs\.?|compar', t, re.I):
        gz(x.get('doi'), t, 'afgewezen', 'buiten IR: alleen endoscopische gastrostomie, geen radiologische arm', 'archief', kaart=None, pmid=x.get('pmid'))

NIEUW = [
    ('10.4274/dir.2026.264164', '42834613', 'Fluoroscopy-guided colorectal stent placement for distal malignant colorectal obstruction: a retrospective single-center study', None, 'afgewezen', 'geen kaart: colorectale stent, kleine serie (19); geen gastrostomie'),
    ('10.1177/10507256261493011', '42847787', 'Locoregional Control and Toxicity of Neck Radiation with Field Reduction in Advanced Differentiated Thyroid Carcinoma: A Retrospective Cohort Study', None, 'afgewezen', 'buiten IR: radiotherapie bij schildkliercarcinoom, gastrostomie alleen als toxiciteitsmaat'),
    ('10.1200/jco.2026.44.16_suppl.e18130', None, 'Reactive versus prophylactic percutaneous endoscopic gastrostomy in patients with head and neck cancer: A multicenter real-world propensity score–matched analysis', K, 'afgewezen', 'zwak bewijs: congresabstract over timing van endoscopische gastrostomie, geen radiologische arm; Alqutub (meta-analyse) op de pagina'),
    ('10.14309/crj.0000000000002416', '43202210', 'Lumen-Apposing Metal Stent-Guided Percutaneous Endoscopic Colostomy as a Bridge to Surgery for Benign Large Bowel Obstruction.', None, 'afgewezen', 'case report, geen oncologie'),
    ('10.1016/j.ijrobp.2026.02.125', None, 'Dose De-Escalation to Elective Regions Decreases Gastrostomy Tube (PEG) Placement in Oropharyngeal Cancer (OPC)', None, 'afgewezen', 'buiten IR: radiotherapiedosis, gastrostomie als eindpunt'),
    ('10.1016/j.ijrobp.2026.06.2090', None, 'Clinical Predictors of Reactive Gastrostomy Tube Placement During Radiation Therapy for Locally Advanced Head and Neck Cancer', None, 'afgewezen', 'buiten IR: voorspellers van sondebehoefte tijdens radiotherapie'),
    ('10.1016/j.jpainsymman.2026.04.536', None, 'Supporting Comfort Feeds: Percutaneous Transesophageal Gastrostomy use in Gyn/Onc Malignant Bowel Obstructions', K, 'wacht_op_index', 'abstract ontbreekt (PTEG bij gynaecologisch-oncologische darmobstructie, waarschijnlijk congresabstract)'),
    ('10.20524/aog.2026.1114', '43075350', 'Percutaneous endoscopic gastrostomy in Greece: a nationwide assessment of current practice.', None, 'afgewezen', 'buiten IR: enquête over endoscopische praktijk'),
    ('10.1186/s12904-026-02435-z', '43026581', 'Percutaneous endoscopic gastrostomy for palliative oncology patients - a safety analysis in a retrospective cohort study.', K, 'afgewezen', 'buiten IR: alleen endoscopische plaatsing (146 palliatief tegen 1423), geen radiologische arm'),
    ('10.1016/j.vgie.2026.05.002', '42923296', 'Combined laparoscopic and endoscopic technique for safe percutaneous endoscopic gastrostomy in a patient with challenging abdominal anatomy.', None, 'afgewezen', 'case report'),
    ('10.1016/j.clnesp.2026.105071', '42665189', 'The frequency of emergency admissions for long term percutaneous endoscopic gastrostomy complications in england 2014-2021 and associated factors: A population-based cohort study.', None, 'afgewezen', 'buiten IR: alleen endoscopische plaatsing, voedingsteams'),
    ('10.1016/j.radcr.2026.07.045', '42602934', 'Percutaneous transesophageal gastric catheter removal and follow up: A case series.', K, 'afgewezen', 'case report: serie van 4 verwijderingen van PTEG'),
    ('10.4103/sjg.sjg_132_26', '42574193', 'Percutaneous endoscopic gastrostomy tubes: A premier clinical review.', None, 'afgewezen', 'zwak bewijs: narratief overzicht endoscopische gastrostomie'),
    ('10.14309/crj.0000000000002206', '42383216', 'Splenic Artery Hemorrhage as a Rare Delayed Complication of Percutaneous Endoscopic Gastrostomy.', None, 'afgewezen', 'case report'),
    ('10.1177/00031348261461282', '42287130', 'Percutaneous Endoscopic Pharyngostomy (PEP) Tube Placement for Gastrointestinal Diversion: A PEP in Your Palliative Step.', None, 'afgewezen', 'buiten IR: chirurgische faryngostomie, 10 patiënten'),
    ('10.1002/deo2.70259', '41704342', 'Abdominal Wall Abscess after Prophylactic Percutaneous Endoscopic Gastrostomy Placement in a Patient Undergoing Chemoradiotherapy for Laryngeal Cancer', None, 'afgewezen', 'case report'),
    ('10.1016/j.jds.2025.06.027', '41585127', 'Bacterial counts in saliva of patients with percutaneous endoscopic gastrostomy: Cross-sectional research.', None, 'afgewezen', 'geen oncologie IR: speekselbacteriën bij PEG'),
    ('10.1016/j.ejso.2025.110979', None, 'Surgical gastrostomies as an alternative to endoscopic placement in patients with end stage peritoneal surface malignancies – a 20 years’ experience', K, 'wacht_op_index', 'abstract ontbreekt; chirurgische gastrostomie bij peritoneale maligniteit, relevant voor alts'),
    ('10.21037/acr-2025-145', '41676173', 'Percutaneous endoscopic gastrostomy tube placement after sleeve gastrectomy: a case report.', None, 'afgewezen', 'case report'),
    ('10.7759/cureus.120050', '43225742', 'Severe Dysphagia Associated With Anterior Cervical Osteophytes in an Elderly Patient: A Case Report.', None, 'afgewezen', 'case report, geen oncologie'),
]
NT = {(x.get('doi') or '').lower(): x.get('titel') for x in laad('data/bronnen/nieuw.json')['items']}
for doi, pmid, titel, kaart, besluit, reden in NIEUW:
    titel = NT.get(doi.lower()) or titel  # exacte titel uit nieuw.json
    gz(doi, titel, besluit, reden, 'nieuw', kaart=kaart, pmid=pmid)

gz('10.1016/j.clon.2026.104096', 'Complications Post Gastrostomy Insertion in Patients with Head and Neck Cancer: A Systematic Review', 'wacht_op_index',
   'abstract ontbreekt in de bestanden (systematische review complicaties gastrostomie bij hoofd-halskanker, 4 koppelingen); beoordelen zodra het abstract er is', 'kandidaten')
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('644b114eef', "68 van 69 komt uit O'Connor et al. (J Palliat Med 2014, 10.1089/jpm.2013.0397; data/bronnen/abstracts.json): '69 patients' en 'All except one patient had satisfactory gastrostomy function'. De regel noemt nu O'Connor et al. bij naam; de taak koppelde het getal aan Shaw et al."),
    ('ec7029dc5c', "11,4 tegen 6,79 minuten, 20% tegen 31% en p=0,330 staan letterlijk in het abstract van Patel et al. (Cardiovasc Intervent Radiol 2021, 10.1007/s00270-021-02806-4): 'mean 11.4 ± 7.19 min ... (mean 6.79 ± 4.63 min', 'Six (20%) ... nine (31%) ... (p = 0.330)'. De regel noemt Patel voor deze getallen; de taak koppelde ze aan Bernstein et al."),
    ('7a2597ec31', "Geen gastrostomiepublicatie: radiotherapie met kleinere velden bij gedifferentieerd schildkliercarcinoom (Thyroid 2026), gastrostomie alleen als toxiciteitsmaat; in gezien.json afgewezen (buiten IR)."),
    ('c6f77717f9', "belasting.json gastrostomie: opname 'dagbehandeling' ingevuld (Sabir et al., JVIR 2014: poliklinische plaatsing, 'eliminated the need for routine hospital admission'); verdoving stond er al (sedatie, Bernstein 2015). Herstel en herhaalbaar bewust leeg: geen bron op de pagina noemt een hersteltermijn of herhaling van de ingreep letterlijk."),
    ('7c904b25bd', "De bron is Siu et al., Gastrointestinal Endoscopy 2020 (core[3], pubmed.ncbi.nlm.nih.gov/31926149); de getallen staan in het abstract met een voorloopnul-loze notatie: '.5% (95% CI, .4%-.7%)', '.56% ... pull', '.29% ... push'. Bewust zo gelaten."),
    ('a0035780e9', "Alle getallen staan in het abstract van Siu et al. (PMID 31926149) zonder voorloopnul: '.5% (95% CI, .4%-.7%)', '.56% (95% CI, .40%-.79%)', '.29% (95% CI, .15%-.55%)'."),
    ('0e29ca559d', "20 en 42 staan als woorden in het abstract van Mohamed Elfadil et al. (10.1002/jpen.2365): 'Forty-two patients were randomized', 'Twenty patients underwent RIG'."),
    ('44c765db18', "In het abstract van Bernstein et al. (10.1016/j.jvir.2015.07.012): 'Sixty patients were prospectively randomized', 'Fifty-six patients underwent the randomized procedure', 'P < .0001'."),
    ('7f4a0a9f51', "In het abstract van Hoffer et al. (10.1016/s1051-0443(99)70058-8): '(P = .014)' en '(P = .013)'; de samenvatting schrijft p=0,014 en p=0,013."),
    ('9b850f50a1', "100% = 'Technical success was achieved in all patients' bij 47 patiënten (abstract Páez-Carpio et al., 10.1177/08465371261437627). '41 patiënten (91,1%) hervatten orale intake' staat niet in het abstract en is uit de samenvatting gehaald (artikelpagina niet opgehaald)."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['opname'].get('waarde'):
    bk['opname'] = {"waarde": "dagbehandeling",
                    "toelichting": "\"outpatient placement of a PFG\" bij 121 kankerpatiënten; \"eliminated the need for routine hospital admission after the procedure\" (Sabir et al., JVIR 2014)",
                    "bron": SAB}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u in (STR, SAB, CUR, LIT, NAK):
    u = norm(u)
    if u not in P['pubs']:
        P['pubs'][u] = {"geen": True, "door": door}
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(STR), ["gastrostomie", "endoscopisch"], "radiologische tegenover endoscopische gastrostomie, retrospectief; sterfte multivariabel gecorrigeerd"),
    ('doi.org/10.1016/s1051-0443(99)70058-8', ["gastrostomie", "endoscopisch"], "RCT radiologische gastrojejunostomie tegenover endoscopische gastrostomie (ontbrak in vergelijkingen.json)"),
    ('doi.org/10.1007/s004050000311', ["gastrostomie", "conservatief"], "radiologische gastrostomie tegenover neusmaagsonde, niet gerandomiseerd; automatisch ten onrechte gastrostomie+radiotherapie"),
    (norm(CUR), [], "push- tegen pull-techniek, techniekvariant binnen gastrostomie"),
    (norm(LIT), [], "transabdominale tegen transoesofageale ontlastingskatheter, beide radiologisch; geen vergelijking tussen behandelingen"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
