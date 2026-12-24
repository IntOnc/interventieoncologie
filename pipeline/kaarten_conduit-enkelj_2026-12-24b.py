#!/usr/bin/env python3
# Kaartenronde 2026-12-24 (tweede run), pagina conduit-enkelj (enkel-J via het conduit bij
# uretero-enterale strictuur), plus getal_herleiden-taken 87daac2349 (bc-cryo), 7ec0d4349e
# (bot-consolidatie), 1082d39de2 (crc-ablatie), 48133e244a en 0f912965d6 (crc-ire).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - Maher et al., J Med Imaging Radiat Oncol 2008 (10.1111/j.1440-1673.2008.01953.x, PMID 18477118):
#   data/archief/screening/2008.json: "378 procedures were carried out in 25 patients",
#   "331 of 378 procedures (87 %) were carried out as outpatients",
#   "11 patients required hospital admission on 22 occasions for catheter-related complications".
# - Tapping et al., JVIR 2014 (PMID 24698196): data/bronnen/abstracts.json (p-waarden, 70 van 70).
# - van Son et al., World J Urol 2019; Ramadan et al., J Robot Surg 2025; Ajami et al., World J Urol 2025;
#   Oddens et al., Tijdschr Urol 2017: data/bronnen/abstracts.json (samenvattingen teruggebracht tot
#   wat in het abstract staat).
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'conduit-enkelj'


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
        if s == oud:
            lst[i] = nieuw_
            return True
        if s == nieuw_:
            return True
    print('NIET GEVONDEN:', str(oud)[:90])
    return False


def vervang_in_rij(rij, oud, nieuw_):
    """Vervang een fragment in de samenvatting (element 3) van een literatuurrij."""
    if oud not in rij[3] and (not nieuw_ or nieuw_ in rij[3]):
        return True
    if oud in rij[3]:
        rij[3] = rij[3].replace(oud, nieuw_)
        return True
    print('NIET GEVONDEN in', rij[0][:50], ':', oud[:70])
    return False


def rij(taal, titel_begin):
    for L in ('core', 'latest'):
        for r in taal[L]:
            if r[0].startswith(titel_begin):
                return r
    raise SystemExit('rij niet gevonden: ' + titel_begin)


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicatie in core (Maher et al. 2008) ----------
MAHER = 'https://doi.org/10.1111/j.1440-1673.2008.01953.x'
MT = ("Radiological management of patients with urinary obstruction following urinary diversion procedures: "
      "technical factors, complications, long-term management and outcome. Experience with 378 procedures")
maher_nl = [MT, "Journal of Medical Imaging and Radiation Oncology · 2008", MAHER,
            "<b>Opzet:</b> retrospectieve analyse van een interventiedatabase over 12 jaar: 378 procedures bij 25 patiënten met urinewegobstructie na urinedeviatie (17 ileumconduits, 6 sigmoïdconduits, 3 cutane ureterostomieën), bij 22 wegens maligniteit. Katheters (8 tot 10 Fr pigtail, 20 tot 45 cm) werden meestal antegraad via het nefrostomiekanaal geplaatst, daarna via de deviatie gewisseld; 20 patiënten hadden een unilaterale, 5 een bilaterale katheter. "
            "<b>Resultaten:</b> gemiddeld 15 ± 4 procedures per patiënt, inclusief wissels; 331 van 378 procedures (87%) werden poliklinisch uitgevoerd. Sinds plaatsing werden 11 patiënten 22 keer opgenomen voor kathetergerelateerde complicaties. "
            "<b>Conclusie:</b> de auteurs stellen dat ureterstricturen bij urinedeviatie met interventieradiologie goed te behandelen zijn. Kleine serie zonder vergelijkingsarm; de getallen tonen vooral hoe belastend de langdurige zorg is: frequente, maar meestal poliklinische wissels.",
            200801, "Maher et al.", {"d": "retro", "n": 25, "t": "C"}]
maher_en = [MT, "Journal of Medical Imaging and Radiation Oncology · 2008", MAHER,
            "<b>Design:</b> retrospective analysis of a 12-year interventional database: 378 procedures in 25 patients with urinary obstruction after urinary diversion (17 ileal conduits, 6 sigmoid colon conduits, 3 cutaneous ureterostomies), for malignancy in 22. Catheters (8 to 10 Fr pigtail, 20 to 45 cm) were mostly placed antegradely through the nephrostomy tract and subsequently exchanged through the diversion; 20 patients had a unilateral and 5 a bilateral catheter. "
            "<b>Results:</b> a mean of 15 ± 4 procedures per patient, including exchanges; 331 of 378 procedures (87%) were performed as outpatients. Since catheter placement, 11 patients were admitted on 22 occasions for catheter-related complications. "
            "<b>Conclusion:</b> the authors state that ureteric strictures in patients with urinary diversion can be successfully managed by interventional radiology. Small series without a comparison arm; the figures mainly show the burden of long-term care: frequent but mostly outpatient exchanges.",
            200801, "Maher et al.", {"d": "retro", "n": 25, "t": "C"}]
bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
if norm(MAHER) not in bestaand:
    nl['core'].append(maher_nl)
    en['core'].append(maher_en)

# ---------- 2. Samenvattingen terugbrengen tot wat in het abstract staat (taken getal_herleiden) ----------
# Tapping et al. (taak 6ff39374e6): p-waarden staan letterlijk in het abstract; "24 uur" en de aard van de
# complicaties niet (het abstract in de repo is op dat punt verminkt).
r_nl = rij(nl, 'Retrograde transileal conduit stent placement')
r_en = rij(en, 'Retrograde transileal conduit stent placement')
vervang_in_rij(r_nl, "complicaties bestonden uit twee onmiddellijke (sepsis en ureterletsel binnen 24 uur) en één vroege (sepsis, medicamenteus behandeld); ",
               "er traden twee onmiddellijke complicaties op; ")
vervang_in_rij(r_en, "complications comprised two immediate (sepsis and ureteric injury within 24 hours) and one early (sepsis, managed medically); ",
               "there were two immediate complications; ")
vervang_in_rij(r_nl, " De afzonderlijke p-waarden komen uit één bronlezing en zijn niet dubbel geverifieerd.", "")
vervang_in_rij(r_en, " The individual p-values come from a single source reading and are not doubly verified.", "")

# van Son et al. (taak 63ccc6cc6e): getallen per techniek en de HR staan niet in het abstract; Clavien 3, niet 3-4.
r_nl = rij(nl, 'Treating benign ureteroenteric strictures')
r_en = rij(en, 'Treating benign ureteroenteric strictures')
vervang_in_rij(r_nl, "per techniek was de Wallstent het beste met 42,2% tegen 36,4% voor ballondilatatie en 26,7% voor laservaporisatie; ", "")
vervang_in_rij(r_en, "by modality the Wallstent performed best at 42.2% against 36.4% for balloon dilatation and 26.7% for laser vaporisation; ", "")
vervang_in_rij(r_nl, "5% Clavien 1-2 en 3% Clavien 3-4 tegen", "5% Clavien 1-2 en 3% Clavien 3 tegen")
vervang_in_rij(r_en, "5% Clavien 1-2 and 3% Clavien 3-4 against", "5% Clavien 1-2 and 3% Clavien 3 against")
vervang_in_rij(r_nl, "; recidiefrisico lager na open chirurgie met HR 0,36 (95% BI 0,17-0,74; p=0,006)", "")
vervang_in_rij(r_en, "; recurrence risk lower after open surgery with HR 0.36 (95% CI 0.17-0.74; p=0.006)", "")

# Ramadan et al. (taak 3c6f9778e6): aantal studies, follow-up en betrouwbaarheidsintervallen staan niet in het abstract.
r_nl = rij(nl, 'Robotic-assisted ureteroenteric reimplantation')
r_en = rij(en, 'Robotic-assisted ureteroenteric reimplantation')
vervang_in_rij(r_nl, "dubbele meta-analyse van 9 studies met 277 patiënten", "dubbele meta-analyse met 277 patiënten")
vervang_in_rij(r_en, "dual meta-analysis of 9 studies with 277 patients", "dual meta-analysis with 277 patients")
vervang_in_rij(r_nl, "; mediane follow-up 16 tot 42,4 maanden.", ".")
vervang_in_rij(r_en, "; median follow-up 16 to 42.4 months.", ".")
vervang_in_rij(r_nl, " (gepoold 0,895; 95% BI 0,840-0,950)", "")
vervang_in_rij(r_en, " (pooled 0.895; 95% CI 0.840-0.950)", "")
vervang_in_rij(r_nl, "strictuurrecidief 7,1% (95% BI 0,032-0,110)", "strictuurrecidief 7,1%")
vervang_in_rij(r_en, "stricture recurrence 7.1% (95% CI 0.032-0.110)", "stricture recurrence 7.1%")

# Oddens et al. (taak d83ae91e46): het abstract noemt geen patiëntaantallen of termijnen.
r_nl = rij(nl, 'Case report. Endo-ureterale ballonkatheter')
r_en = rij(en, 'Case report. Endo-ureterale ballonkatheter')
ODD_NL = ("<b>Opzet:</b> casusbeschrijving bij een urinedeviatie volgens Bricker, met lekkage en stenose van de ileo-ureterale anastomose als postoperatieve complicaties. "
          "<b>Resultaten:</b> beide complicaties worden besproken, met als mogelijke oplossing een recent ontwikkelde dubbel-J-stent met geïntegreerde ballon; het abstract geeft geen aantallen of uitkomstcijfers. "
          "<b>Betekenis:</b> Nederlandstalige casuïstiek over deze complicaties, en een illustratie dat het bewijs op dit punt uit casusniveau bestaat.")
ODD_EN = ("<b>Design:</b> case report in a Bricker urinary diversion, with leakage and stenosis of the ileo-ureteral anastomosis as postoperative complications. "
          "<b>Results:</b> both complications are discussed, with a recently developed double-J stent with an integrated balloon as a possible solution; the abstract gives no numbers or outcome figures. "
          "<b>Significance:</b> Dutch-language case material on these complications, and an illustration that the evidence here sits at case level.")
if r_nl[3] != ODD_NL:
    r_nl[3] = ODD_NL
if r_en[3] != ODD_EN:
    r_en[3] = ODD_EN

# Ajami et al.: 30-daagse complicaties open 70,6% (abstract), niet 71%.
r_nl = rij(nl, 'A multicenter study of perioperative and functional outcomes')
r_en = rij(en, 'A multicenter study of perioperative and functional outcomes')
vervang_in_rij(r_nl, "(37% vs 71%, p=0,026)", "(37% vs 70,6%, p=0,026)")
vervang_in_rij(r_en, "(37% vs 71%, p=0.026)", "(37% vs 70.6%, p=0.026)")

# ---------- 3. Tekstwijzigingen op de kaart (vijf) ----------
# (1) toon: crit[2] "Voorkeur boven een blijvende nefrostomie" terwijl een vergelijking ontbreekt
vervang_lijst(nl['crit'],
    "Voorkeur boven een blijvende nefrostomie: het uiteinde komt uit in de stomazak, zonder externe flankzak; de patiënt houdt wel een katheter met periodieke wissels.",
    "Alternatief voor een blijvende nefrostomie: het uiteinde komt uit in de stomazak, zonder externe flankzak (CIRSE-standaard, Ryan et al. 2026); de patiënt houdt wel een katheter met periodieke wissels. Een vergelijkende studie ontbreekt.")
vervang_lijst(en['crit'],
    "Preferred over a permanent nephrostomy: the hub exits into the stoma bag, without an external flank bag; the patient does keep a catheter with periodic exchanges.",
    "An alternative to a permanent nephrostomy: the hub exits into the stoma bag, without an external flank bag (CIRSE standard, Ryan et al. 2026); the patient does keep a catheter with periodic exchanges. A comparative study is lacking.")


def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g
    raise SystemExit('groep niet gevonden: ' + gid)


# (2) res_groepen 'genezing': "meta-analyse van 9 studies" staat niet in het abstract van Ramadan et al.
for taal, oud, nieuw_ in (
        (nl, "Recidief 7,1%, Clavien 3 of hoger 9,5%; meta-analyse van 9 studies (Ramadan et al., J Robot Surg 2025)",
             "Recidief 7,1%, Clavien 3 of hoger 9,5%; meta-analyse, 277 patiënten (Ramadan et al., J Robot Surg 2025)"),
        (en, "Recurrence 7.1%, Clavien 3 or higher 9.5%; meta-analysis of 9 studies (Ramadan et al., J Robot Surg 2025)",
             "Recurrence 7.1%, Clavien 3 or higher 9.5%; meta-analysis, 277 patients (Ramadan et al., J Robot Surg 2025)")):
    ok = False
    for rg in groep(taal, 'genezing')['regels']:
        if rg['b'] in (oud, nieuw_):
            rg['b'] = nieuw_
            ok = True
    if not ok:
        print('NIET GEVONDEN: regel Ramadan')

# (3) res_groepen 'alg': poliklinische zorg en opnames (Maher et al. 2008)
for taal, regel in (
        (nl, {"m": "Poliklinisch uitgevoerd", "g": "87%",
              "b": "331 van 378 procedures bij 25 patiënten, inclusief wissels; 11 patiënten werden 22 keer opgenomen voor kathetercomplicaties (Maher et al., J Med Imaging Radiat Oncol 2008)"}),
        (en, {"m": "Performed as outpatient", "g": "87%",
              "b": "331 of 378 procedures in 25 patients, including exchanges; 11 patients were admitted on 22 occasions for catheter complications (Maher et al., J Med Imaging Radiat Oncol 2008)"})):
    rg = groep(taal, 'alg')['regels']
    if not any(x.get('m') == regel['m'] for x in rg):
        rg.append(regel)

# (4) sterk.punten[1]: herhaalbaar en meestal poliklinisch (voordelencheck: dagbehandeling)
vervang_lijst(nl['sterk']['punten'],
    "<b>Herhaalbaar via het conduit</b>: wisselen lukte technisch bij 70 van 70 procedures en primaire plaatsing bij 18 van 20, zonder nieuwe punctie van de nier (Tapping et al., JVIR 2014).",
    "<b>Herhaalbaar en meestal poliklinisch</b>: wissel via het conduit lukte bij 70 van 70 procedures, primaire plaatsing bij 18 van 20, zonder nieuwe nierpunctie (Tapping et al., JVIR 2014); 331 van 378 procedures (87%) poliklinisch (Maher et al., J Med Imaging Radiat Oncol 2008).")
vervang_lijst(en['sterk']['punten'],
    "<b>Repeatable through the conduit</b>: exchange was technically successful in 70 of 70 procedures and primary placement in 18 of 20, without a new renal puncture (Tapping et al., JVIR 2014).",
    "<b>Repeatable and mostly outpatient</b>: exchange through the conduit succeeded in 70 of 70 procedures, primary placement in 18 of 20, without a new renal puncture (Tapping et al., JVIR 2014); 331 of 378 procedures (87%) as outpatients (Maher et al., J Med Imaging Radiat Oncol 2008).")
for taal in (nl, en):
    br = taal['sterk']['bronnen']
    if not any(b['u'] == MAHER for b in br):
        br.append({"t": "Maher et al., J Med Imaging Radiat Oncol 2008", "u": MAHER})

# (5) sterk.kort: derde regel
for taal, regel in ((nl, ["Poliklinisch", "331 van 378 procedures (87%) zonder opname, ook de wissels"]),
                    (en, ["Outpatient", "331 of 378 procedures (87%) without admission, exchanges included"])):
    if regel not in taal['sterk']['kort']:
        taal['sterk']['kort'].append(regel)

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 4. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}


def gz(doi, pmid, titel, besluit, reden, bron, kaart=K):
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
    ('10.1111/j.1440-1673.2008.01953.x', '18477118', 'Radiological management of patients with urinary obstruction following urinary diversion procedures: technical factors, complications, long-term management and outcome. Experience with 378 procedures.',
     'opgenomen', '378 procedures bij 25 patiënten met urinedeviatie, 87% poliklinisch, 11 patiënten 22 keer opgenomen; core, res_groepen alg, sterk en belasting.json (opname)'),
    ('10.1007/s11255-008-9349-4', '18320342', 'Ureterointestinal strictures following Bricker ileal conduit: management via a percutaneous approach.',
     'afgewezen', 'zwak bewijs: 14 patiënten, percutane dubbel-J met retrograde wissel (18 van 20 ureters); voegt niets toe aan Alago en Tapping'),
    ('10.1148/radiology.214.2.r00fe03358', '10671581', 'Percutaneous incision of stenotic uroenteric anastomoses with a cutting balloon catheter: long-term results.',
     'gezien_archief', 'historisch (2000), endo-urologische genezingspoging (cutting balloon), bij ileumconduits recidief 8 van 15; dit punt al gedekt door Schondorf, van Son, Lu en Gaya'),
    ('10.1089/end.2017.0271', '28723230', 'Retrograde Endourological Management of Upper Urinary Tract Abnormalities in Patients with Ileal Conduit Urinary Diversion: A Dual-Center Experience.',
     'wacht_op_index', 'abstract ontbreekt'),
    ('10.1159/000052459', '11275725', 'Antegrade percutaneous endoluminal treatment of non-malignant ureterointestinal anastomotic strictures following urinary diversion.',
     'wacht_op_index', 'abstract ontbreekt'),
    ('10.1007/s11701-023-01766-w', '38197975', 'Comparative study between the use of double J ureteric stents vs bander ureteric stents during robotic-assisted radical cystectomy with intra corporeal ileal conduit urinary diversion.',
     'afgewezen', 'buiten IR: intraoperatieve ureterstents bij cystectomie, niet de behandeling van een strictuur'),
    ('10.1016/j.ygyno.2014.03.568', '24704344', 'Short-term outcomes after incontinent conduit for gynecologic cancer: comparison of ileal, sigmoid, and transverse colon.',
     'afgewezen', 'buiten IR: chirurgische conduitcomplicaties per darmsegment'),
    ('10.1089/cren.2019.0004', '32760803', 'Ureteroarterial Fistula in a Patient with an Ileal Conduit and Chronic Nephroureteral Catheter.',
     'afgewezen', 'case report'),
    ('10.1007/s00270-013-0572-8', '23443251', 'Safe removal of an encrusted nephrostomy tube using a vascular sheath: a technique revisited.',
     'afgewezen', 'case report: techniekbeschrijving, geen uitkomstmaten'),
    ('10.7759/cureus.39989', '37416044', 'Arterio-Ureteral Fistula: A Rare Elusive Cause of Significant Hematuria.',
     'afgewezen', 'case report'),
    ('10.1155/2022/8656233', '35754919', 'A Case of Traumatic Catheterisation leading to Rectal Perforation and Periprostatic Abscess.',
     'afgewezen', 'case report'),
]
NIEUW = [
    ('10.1186/s12894-026-02079-4', '41673662', 'Dwell time of percutaneous nephrostomies in pregnancy - what is the optimal exchange interval?',
     'afgewezen', 'geen oncologie: nefrostomie bij zwangerschap, vooral wegens steen'),
    ('10.14309/crj.0000000000002108', '42158907', 'Portal Hypertensive Enteropathy Presenting as Recurrent Large-Volume Urostomy Bleeding.',
     'afgewezen', 'case report'),
    ('10.1007/s00423-026-04034-1', '42128953', 'Advances in the treatment of postoperative anastomotic strictures in esophageal cancer a comparative analysis of the efficacy of different treatment methods.',
     'afgewezen', 'geen conduit: anastomosestricturen na oesofaguschirurgie'),
    ('10.1016/j.ejso.2026.111838', '42068694', 'Urological complications and renal function outcomes following total pelvic clearance: A five-year retrospective cohort study.',
     'afgewezen', 'geen getallen over de behandeling: incidentie van urologische complicaties na exenteratie, geen uitkomsten van stent of drainage'),
    ('10.1136/bcr-2025-266103', '41951266', 'Bleeding ileal conduit varices in a postoperative patient of urinary bladder carcinoma: percutaneous transhepatic variceal embolisation.',
     'afgewezen', 'case report'),
    ('10.1186/s12894-026-02204-3', '42215991', 'Massive bleeding from a Bricker ileal conduit during FOLFIRINOX therapy in noncirrhotic portal hypertension: suspected oxaliplatin-induced sinusoidal obstruction syndrome.',
     'afgewezen', 'case report'),
    ('10.1097/rc9.0000000000000343', '41938423', 'Primary Ewing Sarcoma of the urinary bladder in an adolescent: a case report of successful organ preservation with multimodal therapy.',
     'afgewezen', 'case report'),
    ('10.32604/cju.2025.067253', '41800519', 'Case report: minimally invasive management of two major complications of colonic perforation and pseudoaneurysm formation.',
     'afgewezen', 'case report'),
    ('10.1016/j.eucr.2026.103692', '43219736', 'Inflammatory myofibroblastic tumor-like bladder tumor requiring radical cystectomy: A case report.',
     'afgewezen', 'case report'),
    ('10.7759/cureus.117390', '42974215', 'Severe Renal Hemorrhage Following Nephrostomy Tube Removal: A Case Report.',
     'afgewezen', 'case report'),
    ('10.7759/cureus.109668', '42367536', 'Ileal Conduit Peristomal Varices Treated via Percutaneous Transhepatic Embolization: A Case Report.',
     'afgewezen', 'case report'),
]
# titels uit nieuw.json en de screening letterlijk overnemen waar beschikbaar
nieuw_titels = {}
_n = laad('data/bronnen/nieuw.json')
for x in (_n if isinstance(_n, list) else _n.get('items', [])):
    if x.get('doi'):
        nieuw_titels[x['doi'].lower()] = x.get('titel')
for doi, pmid, titel, besluit, reden in ARCHIEF:
    gz(doi, pmid, titel, besluit, reden, 'archief')
for doi, pmid, titel, besluit, reden in NIEUW:
    gz(doi, pmid, nieuw_titels.get(doi.lower()) or titel, besluit, reden, 'nieuw')
schrijf('pipeline/gezien.json', G)

# ---------- 5. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('87daac2349', "6,3% staat letterlijk in het abstract van Ward et al. (AJR 2024, 10.2214/AJR.24.31392; data/bronnen/abstracts.json): 'seven of 112 (6.3%) patients had a minor AE'. De regel noemt Ward voor dit getal; de taak koppelde het aan FIRST (Sanvido et al.). Regel klopt, geen wijziging."),
    ('7ec0d4349e', "Alle getallen staan letterlijk in de abstracts van de studies die de regel noemt: 662, 88,1% en 3,5% in Felicia et al. (Diagn Interv Imaging 2026, 10.1016/j.diii.2026.12.003; data/bronnen/nieuw.json): '662 interventions ... 583/662 (88.1%) involved the pelvis ... a major complication after 23/662 (3.5%)'; 2,8% in Goker et al. (J Bone Joint Surg Am 2025, PMID 39977531): 'Complications were observed in 3 cases (2.8%)'; 11% en 10% in Park et al. (Ann Surg Oncol 2021, 10.1245/s10434-021-10640-8): 'observed in 11% and 10%'. De taak koppelde ze aan Liu et al. (CVIR 2019), wiens 27,78% wel in diens abstract staat. Geen wijziging."),
    ('1082d39de2', "30 en 48 maanden staan letterlijk in het abstract van Lu et al. (Cancer Med 2025, 10.1002/cam4.70735; data/bronnen/abstracts.json): 'shorter in the residual tumor group (30 vs. 48 months, p = 0.009)'. De regel noemt Lu 2025; de taak koppelde het aan Jiang et al. (Front Oncol 2020). Geen wijziging."),
    ('48133e244a', "2,7 jaar staat letterlijk in het abstract van COLDFIRE-2 (Meijerink et al., Radiology 2021, 10.1148/radiol.2021203089; data/bronnen/abstracts.json): 'Median overall survival from first IRE was 2.7 years (95% CI: 1.6, 3.8)'. De regel noemt Meijerink; de taak koppelde het aan van der Lei et al. (CVIR 2026). Geen wijziging."),
    ('0f912965d6', "40% en 62 procedures staan letterlijk in het abstract van COLDFIRE-2 (Meijerink et al., Radiology 2021): '34 adverse events in 25 of the 62 procedures (overall complication rate, 40%)'. De regel noemt Meijerink; de taak koppelde het aan van der Lei et al. (CVIR 2026). Geen wijziging."),
    ('6ff39374e6', "Tapping et al. (JVIR 2014): de p-waarden 0,012, 0,022, 0,023 en 0,032 staan letterlijk in het abstract ('P = .012' enz.). '24 uur' en de aard van de complicaties (sepsis, ureterletsel) staan niet in het abstract in de repo (daar verminkt); de samenvatting is teruggebracht tot 'twee onmiddellijke complicaties' en de oude kanttekening over niet-geverifieerde p-waarden is geschrapt. Volledige tekst niet opgehaald (WebFetch PubMed niet beantwoord)."),
    ('63ccc6cc6e', "van Son et al. (World J Urol 2019): de percentages per techniek (42,2/36,4/26,7) en de HR 0,36 (0,17-0,74) staan niet in het abstract en de volledige tekst is niet opgehaald; ze zijn uit de samenvatting gehaald. Clavien 3-4 gecorrigeerd naar 'Clavien 3' zoals in het abstract."),
    ('3c6f9778e6', "Ramadan et al. (J Robot Surg 2025): aantal studies (9), follow-up 16 tot 42,4 maanden en de betrouwbaarheidsintervallen staan niet in het abstract; uit de samenvatting en uit de resultaatregel in res_groepen ('meta-analyse, 277 patiënten') gehaald."),
    ('d83ae91e46', "Oddens et al. (Tijdschr Urol 2017): het abstract noemt geen patiëntaantallen of termijnen (12 dagen, 15 en 18 maanden, 8 bij 20 mm); samenvatting herschreven naar de inhoud van het abstract."),
    ('9074eafb73', "belasting.json conduit-enkelj ingevuld: opname 'dagbehandeling' (Maher et al., J Med Imaging Radiat Oncol 2008: '331 of 378 procedures (87 %) were carried out as outpatients') en herhaalbaar 'ja' (Tapping et al., JVIR 2014: '100% (70 of 70) for stent exchange'). Verdoving en herstel bewust leeg: geen bron op de pagina noemt ze voor de conduitroute."),
    ('ef188857bd', "Nieuwste publicatie blijft 202501: in nieuw.json, kandidaten.json en het archief geen nieuwere studie over trans-conduit drainage van een uretero-enterale strictuur (wel case reports en nefrostomiestudies voor urineweg-drainage); WebSearch leverde geen bruikbare sleutelstudie. Wel Maher et al. 2008 toegevoegd (archief). Kaart zonder beweging gemeld."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 6. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['opname'].get('waarde'):
    bk['opname'] = {"waarde": "dagbehandeling",
                    "toelichting": "\"331 of 378 procedures (87 %) were carried out as outpatients\", inclusief wissels (Maher et al., J Med Imaging Radiat Oncol 2008)",
                    "bron": MAHER}
if not bk['herhaalbaar'].get('waarde'):
    bk['herhaalbaar'] = {"waarde": "ja",
                         "toelichting": "\"Technical success was ... 100% (70 of 70) for stent exchange\" via het ileumconduit (Tapping et al., JVIR 2014)",
                         "bron": "https://pubmed.ncbi.nlm.nih.gov/24698196/"}
schrijf('pipeline/belasting.json', B)

# ---------- 7. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u, v in [
    ('doi.org/10.1111/j.1440-1673.2008.01953.x', {"geen": True, "bewijs": ["378 procedures were carried out in 25 patients"]}),
    ('link.springer.com/article/10.1007/s00345-023-04298-y', {"geen": True, "bewijs": ["96 individuals (122 renal units) who developed a benign UES"]}),
    ('pubmed.ncbi.nlm.nih.gov/15028433', {"geen": True, "bewijs": ["16 patients (18 renal units) with ureteroileal anastomotic stricture"]}),
    ('pubmed.ncbi.nlm.nih.gov/18941097', {"geen": True, "bewijs": ["Forty-nine patients with ureteral obstruction underwent image-guided placement of 61 antegrade nephrostomy or nephroureterostomy catheters"]}),
    ('pubmed.ncbi.nlm.nih.gov/24698196', {"geen": True, "bewijs": ["35 consecutive patients ... requiring primary (20 stents) and exchange (70 stents) retrograde ureteric stent insertion via the ileal conduit"]}),
    ('pubmed.ncbi.nlm.nih.gov/23454401', {"geen": True, "bewijs": ["74 patients (85 renal units) treated for unilateral or bilateral nonmalignant ureteroileal strictures"]}),
    ('pubmed.ncbi.nlm.nih.gov/35550302', {"geen": True, "bewijs": ["Nine patients (15 attempted drain placements) with ureteric obstruction following radical cystectomy and urostomy creation"]}),
    ('doi.org/10.1016/j.urolonc.2016.10.005', {"geen": True, "bewijs": ["124 consecutive patients with a total of 151 open ureteral reimplantations for postcystectomy ureteroenteric strictures"]}),
    ('doi.org/10.1007/s00345-024-05435-x', {"geen": True, "bewijs": ["80 patients, who underwent 82 ureteroenteric reimplantations (17 OUER vs 65 RUER)"]}),
    ('link.springer.com/article/10.1007/s11701-025-02502-2', {"geen": True, "bewijs": ["277 UES patients (244 RUER, 33 OUER)"]}),
    ('link.springer.com/article/10.1007/s00345-018-2475-4', {"geen": True, "bewijs": ["In 76 patients, 161 completed procedures were analyzed"]}),
]:
    if u not in P['pubs'] or P['pubs'][u].get('bron') == 'auto':
        v = dict(v); v['door'] = door
        P['pubs'][u] = v
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 8. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    ('link.springer.com/article/10.1007/s11701-025-02502-2', [], "robotgeassisteerde tegen open reïmplantatie: twee chirurgische technieken, niet de enkel-J; als resultaatregel getoond (conduit-enkelj)"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
