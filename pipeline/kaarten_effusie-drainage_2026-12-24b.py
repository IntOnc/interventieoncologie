#!/usr/bin/env python3
# Kaartenronde 2026-12-24 (tweede run), pagina effusie-drainage
# (getunnelde drainage bij maligne pleuravocht en ascites).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - TACTIC, Lancet Respir Med 2026 (10.1016/s2213-2600(25)00409-6): data/bronnen/abstracts.json.
#   Eerste auteur Dipper: bestandsnaam van de versie op de repository van de University of Central Lancashire
#   (knowledge.lancashire.ac.uk eprint 58481, "Dipper et al. VOR"), gevonden via WebSearch.
# - Gerandomiseerde vergelijking katheter tegen doxycyclinepleurodese, Cancer 1999
#   (10.1002/(sici)1097-0142(19991115)86:10<1992::aid-cncr16>3.0.co;2-m): data/bronnen/abstracts.json.
#   Eerste auteur niet op een record gelezen: zesde element en auteurslijst weggelaten.
# - Thornton et al., J Vasc Interv Radiol 2010 (10.1016/j.jvir.2010.01.021): data/archief/screening/2010.json.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'effusie-drainage'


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
    print('NIET GEVONDEN:', str(oud)[:80])
    return False


def vervang_veld(obj, sleutel, oud, nieuw_):
    if obj.get(sleutel) == nieuw_:
        return True
    if obj.get(sleutel) == oud:
        obj[sleutel] = nieuw_
        return True
    print('NIET GEVONDEN:', sleutel, str(oud)[:80])
    return False


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicaties ----------
TACTIC = 'https://doi.org/10.1016/S2213-2600(25)00409-6'
PUTNAM = 'https://doi.org/10.1002/(SICI)1097-0142(19991115)86:10<1992::AID-CNCR16>3.0.CO;2-M'
THORNTON = 'https://doi.org/10.1016/j.jvir.2010.01.021'

nieuw = [
    ('latest',
     ["Medical thoracoscopy with talc poudrage and indwelling pleural catheter insertion versus medical thoracoscopy with talc poudrage alone for patients with symptomatic malignant pleural effusion (TACTIC): a randomised, controlled phase 3 trial",
      "The Lancet Respiratory Medicine · 2026", TACTIC,
      "<b>Opzet:</b> ongeblindeerde gerandomiseerde fase 3-trial in 11 Britse ziekenhuizen (TACTIC), 124 patiënten met maligne pleuravocht die thoracoscopische talkpoudrage kregen: met een getunnelde pleurakatheter in dezelfde sessie (62) of de gebruikelijke zorg met opname en een dikke thoraxdrain (62); co-primaire eindpunten ziekenhuistijd over 4 weken en kortademigheid. <b>Resultaten:</b> mediane ziekenhuistijd 1 tegen 2 dagen (p=0,26); kortademigheid 14,0 tegen 19,6 mm (p=0,26); minder nieuwe invasieve pleurale ingrepen na 12 weken, 2 van 60 (3%) tegen 19 van 56 (34%) (p<0,0001); bijwerkingen 74% tegen 71% (p=0,84), met 3 gerelateerde ernstige bijwerkingen, alle in de kathetergroep. <b>Conclusie:</b> de katheter naast poudrage verkortte de opname niet, maar voorkwam vaker een nieuwe ingreep; uitkomsten van 102 en 108 van de 124 patiënten beschikbaar.",
      202602, "Dipper et al.", {"d": "rct3", "n": 124, "mc": 1, "cmp": 1, "t": "C"}],
     ["Medical thoracoscopy with talc poudrage and indwelling pleural catheter insertion versus medical thoracoscopy with talc poudrage alone for patients with symptomatic malignant pleural effusion (TACTIC): a randomised, controlled phase 3 trial",
      "The Lancet Respiratory Medicine · 2026", TACTIC,
      "<b>Design:</b> unblinded randomised phase 3 trial in 11 UK hospitals (TACTIC), 124 patients with malignant pleural effusion undergoing thoracoscopic talc poudrage: with a same-session indwelling pleural catheter (62) or usual care with admission and a large-bore chest tube (62); co-primary outcomes time in hospital over 4 weeks and breathlessness. <b>Results:</b> median time in hospital 1 versus 2 days (p=0.26); breathlessness 14.0 versus 19.6 mm (p=0.26); fewer further invasive pleural procedures by 12 weeks, 2 of 60 (3%) versus 19 of 56 (34%) (p<0.0001); adverse events 74% versus 71% (p=0.84), with 3 related serious adverse events, all in the catheter group. <b>Conclusion:</b> adding the catheter to poudrage did not shorten hospital stay but more often prevented a further procedure; outcome data available for 102 and 108 of the 124 patients.",
      202602, "Dipper et al.", {"d": "rct3", "n": 124, "mc": 1, "cmp": 1, "t": "C"}]),
    ('core',
     ["A randomized comparison of indwelling pleural catheter and doxycycline pleurodesis in the management of malignant pleural effusions",
      "Cancer · 1999", PUTNAM,
      "<b>Opzet:</b> multi-institutionele gerandomiseerde trial (1994 tot 1997), 144 patiënten met recidiverend symptomatisch maligne pleuravocht, 2:1 gerandomiseerd tussen een getunnelde pleurakatheter en doxycyclinepleurodese via een thoraxdrain. <b>Resultaten:</b> mediane opnameduur 1,0 tegen 6,5 dagen; verbetering van kortademigheid en kwaliteit van leven vergelijkbaar; laat recidief of verstopping na aanvankelijk succes bij 12 van 91 (13%) met de katheter tegen 6 van 28 (21%) na doxycycline (p=0,446); spontane pleurodese bij 42 van 91 (46%) met de katheter, na mediaan 26,5 dagen. <b>Betekenis:</b> de eerste gerandomiseerde vergelijking en de basis voor poliklinische plaatsing; historisch (doxycycline in plaats van talk) en zonder p-waarde voor de opnameduur in het abstract.",
      199911, None, {"d": "rct", "n": 144, "mc": 1, "cmp": 1, "t": "C"}],
     ["A randomized comparison of indwelling pleural catheter and doxycycline pleurodesis in the management of malignant pleural effusions",
      "Cancer · 1999", PUTNAM,
      "<b>Design:</b> multi-institutional randomised trial (1994 to 1997), 144 patients with recurrent symptomatic malignant pleural effusion, randomised 2:1 to an indwelling pleural catheter or doxycycline pleurodesis via tube thoracostomy. <b>Results:</b> median hospital stay 1.0 versus 6.5 days; comparable improvement in breathlessness and quality of life; late recurrence or blockage after initial success in 12 of 91 (13%) with the catheter versus 6 of 28 (21%) after doxycycline (p=0.446); spontaneous pleurodesis in 42 of 91 (46%) with the catheter, after a median of 26.5 days. <b>Significance:</b> the first randomised comparison and the basis for outpatient placement; historical (doxycycline rather than talc) and without a p-value for hospital stay in the abstract.",
      199911, None, {"d": "rct", "n": 144, "mc": 1, "cmp": 1, "t": "C"}]),
    ('core',
     ["Tunneled pleural catheters for treatment of recurrent malignant pleural effusion following failed pleurodesis",
      "Journal of Vascular and Interventional Radiology · 2010", THORNTON,
      "<b>Opzet:</b> retrospectieve serie uit één centrum (2002 tot 2006): van 270 patiënten met een getunnelde pleurakatheter kregen er 63 (68 hemithoraces) de katheter na mislukte chemische pleurodese. <b>Resultaten:</b> minder kortademigheid bij 60 van 63 (95%); 57 van 63 (90%) gingen met de katheter naar huis na mediaan 3 dagen, 27 (43%) binnen 2 dagen; 21 van 68 katheters (31%) hadden fibrinolyse nodig bij een complexe collectie; 11 van 68 (16%) konden worden verwijderd; de overigen overleden met een werkende katheter na mediaan 58 dagen. <b>Betekenis:</b> onderbouwt de katheter na mislukte pleurodese, uit een IR-afdeling; geen vergelijkingsarm.",
      201003, "Thornton et al.", {"d": "retro", "n": 63, "mc": 0, "cmp": 0, "t": "B"}],
     ["Tunneled pleural catheters for treatment of recurrent malignant pleural effusion following failed pleurodesis",
      "Journal of Vascular and Interventional Radiology · 2010", THORNTON,
      "<b>Design:</b> retrospective single-centre series (2002 to 2006): of 270 patients with a tunnelled pleural catheter, 63 (68 hemithoraces) received it after failed chemical pleurodesis. <b>Results:</b> less breathlessness in 60 of 63 (95%); 57 of 63 (90%) went home with the catheter after a median of 3 days, 27 (43%) within 2 days; 21 of 68 catheters (31%) needed fibrinolytics for a complex collection; 11 of 68 (16%) could be removed; the others died with a functioning catheter after a median of 58 days. <b>Significance:</b> supports the catheter after failed pleurodesis, from an IR department; no comparison arm.",
      201003, "Thornton et al.", {"d": "retro", "n": 63, "mc": 0, "cmp": 0, "t": "B"}]),
]
for lijst, rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) not in bestaand:
        nl[lijst].append(rn)
        en[lijst].append(re_)

# auteurs: alleen wat op een record is gelezen (Thornton: eerste en laatste auteur in de archiefscreening
# zijn geen volledige lijst, dus niet opgeslagen).

# ---------- 2. Tekstwijzigingen (zes) ----------
# (1) grade: Cancer 1999 en TACTIC erbij
vervang_veld(nl, 'grade',
    "Bewijs: bij maligne pleuravocht twee gerandomiseerde trials en twee meta-analyses van RCT's tegenover talkpleurodese, en drie RCT's over de manier van draineren; bij maligne ascites alleen cohorten, zonder gerandomiseerde vergelijking.",
    "Bewijs: bij maligne pleuravocht twee gerandomiseerde trials en twee meta-analyses van RCT's tegenover talkpleurodese, een oudere RCT tegenover doxycyclinepleurodese, een RCT naast thoracoscopische talkpoudrage (TACTIC) en drie RCT's over de manier van draineren; bij maligne ascites alleen cohorten, zonder gerandomiseerde vergelijking.")
vervang_veld(en, 'grade',
    "Evidence: in malignant pleural effusion two randomised trials and two meta-analyses of RCTs against talc pleurodesis, and three RCTs on how to drain; in malignant ascites only cohorts, without a randomised comparison.",
    "Evidence: in malignant pleural effusion two randomised trials and two meta-analyses of RCTs against talc pleurodesis, an older RCT against doxycycline pleurodesis, an RCT alongside thoracoscopic talc poudrage (TACTIC) and three RCTs on how to drain; in malignant ascites only cohorts, without a randomised comparison.")

# (2) sterk.punten[1]: TACTIC
vervang_lijst(nl['sterk']['punten'],
    "<b>Minder nieuwe ingrepen</b>: een nieuwe pleurale drainage bij 4,1% tegen 22,5% na talk (AMPLE; Thomas et al., JAMA 2017). Bij ascites 4,2 ziekenhuisdagen per maand minder dan voor plaatsing (niet gerandomiseerd; Qu et al., Cardiovasc Intervent Radiol 2016).",
    "<b>Minder nieuwe ingrepen</b>: 4,1% tegen 22,5% na talk (AMPLE; Thomas et al., JAMA 2017), 3% tegen 34% naast talkpoudrage (TACTIC; Lancet Respir Med 2026). Bij ascites na plaatsing 4,2 ziekenhuisdagen per maand minder (niet gerandomiseerd; Qu et al., Cardiovasc Intervent Radiol 2016).")
vervang_lijst(en['sterk']['punten'],
    "<b>Fewer further procedures</b>: further pleural drainage in 4.1% versus 22.5% after talc (AMPLE; Thomas et al., JAMA 2017). In ascites 4.2 fewer hospital days per month than before placement (non-randomised; Qu et al., Cardiovasc Intervent Radiol 2016).",
    "<b>Fewer further procedures</b>: 4.1% versus 22.5% after talc (AMPLE; Thomas et al., JAMA 2017), 3% versus 34% alongside talc poudrage (TACTIC; Lancet Respir Med 2026). In ascites 4.2 fewer hospital days per month after placement (non-randomised; Qu et al., Cardiovasc Intervent Radiol 2016).")
for taal in (nl, en):
    br = taal['sterk']['bronnen']
    if not any(b['u'] == TACTIC for b in br):
        br.append({"t": "TACTIC (Dipper et al., Lancet Respir Med 2026)", "u": TACTIC})


# (3) vgl_sam pleurakatheter|pleurodese: k, f, h en b met Cancer 1999 en TACTIC
def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g


vs_nl = groep(nl, 'pleura')['vgl_sam']['pleurakatheter|pleurodese']
vs_en = groep(en, 'pleura')['vgl_sam']['pleurakatheter|pleurodese']
vervang_veld(vs_nl, 'k',
    "Dezelfde verlichting van kortademigheid als talkpleurodese in twee RCT's, met <span class=\"irplus\">minder dagen in het ziekenhuis en minder nieuwe ingrepen</span>, maar minder vaak pleurodese en meer bijwerkingen.",
    "Dezelfde verlichting van kortademigheid als pleurodese in drie RCT's, met <span class=\"irplus\">minder dagen in het ziekenhuis en minder nieuwe ingrepen</span>, maar minder vaak pleurodese en meer bijwerkingen; naast thoracoscopische talkpoudrage verkortte de katheter de opname niet (TACTIC).")
vervang_veld(vs_en, 'k',
    "The same relief of breathlessness as talc pleurodesis in two RCTs, with <span class=\"irplus\">fewer days in hospital and fewer further procedures</span>, but less frequent pleurodesis and more adverse events.",
    "The same relief of breathlessness as pleurodesis in three RCTs, with <span class=\"irplus\">fewer days in hospital and fewer further procedures</span>, but less frequent pleurodesis and more adverse events; alongside thoracoscopic talc poudrage the catheter did not shorten hospital stay (TACTIC).")
vervang_veld(vs_nl, 'f',
    "Kortademigheid na 42 dagen 24,7 tegen 24,4 mm (p=0,96) en na 6 maanden 14,0 mm minder met de katheter (p=0,01) (TIME2; Davies et al., JAMA 2012); geen verschil in kortademigheid of kwaliteit van leven in AMPLE (Thomas et al., JAMA 2017).",
    "Kortademigheid na 42 dagen 24,7 tegen 24,4 mm (p=0,96) en na 6 maanden 14,0 mm minder met de katheter (p=0,01) (TIME2; Davies et al., JAMA 2012); geen verschil in kortademigheid of kwaliteit van leven in AMPLE (Thomas et al., JAMA 2017) en tegen doxycyclinepleurodese (Cancer 1999); naast poudrage 14,0 tegen 19,6 mm (p=0,26; TACTIC).")
vervang_veld(vs_en, 'f',
    "Breathlessness at 42 days 24.7 versus 24.4 mm (p=0.96) and at 6 months 14.0 mm lower with the catheter (p=0.01) (TIME2; Davies et al., JAMA 2012); no difference in breathlessness or quality of life in AMPLE (Thomas et al., JAMA 2017).",
    "Breathlessness at 42 days 24.7 versus 24.4 mm (p=0.96) and at 6 months 14.0 mm lower with the catheter (p=0.01) (TIME2; Davies et al., JAMA 2012); no difference in breathlessness or quality of life in AMPLE (Thomas et al., JAMA 2017) and against doxycycline pleurodesis (Cancer 1999); alongside poudrage 14.0 versus 19.6 mm (p=0.26; TACTIC).")
vervang_veld(vs_nl, 'h',
    "Pleurodese bij 56,4% tegen 88,0% (RR 1,56 in het voordeel van talk; Wang et al., World J Surg Oncol 2020). <span class=\"irplus\">Een nieuwe pleurale ingreep juist minder vaak</span>: 4,1% tegen 22,5% (Thomas et al., JAMA 2017); RR 0,32 over vijf RCT's (Iyer et al., Ann Am Thorac Soc 2019).",
    "Pleurodese bij 56,4% tegen 88,0% (RR 1,56 in het voordeel van talk; Wang et al., World J Surg Oncol 2020). <span class=\"irplus\">Een nieuwe pleurale ingreep juist minder vaak</span>: 4,1% tegen 22,5% (Thomas et al., JAMA 2017); RR 0,32 over vijf RCT's (Iyer et al., Ann Am Thorac Soc 2019); naast poudrage 3% tegen 34% (p<0,0001; TACTIC).")
vervang_veld(vs_en, 'h',
    "Pleurodesis in 56.4% versus 88.0% (RR 1.56 favouring talc; Wang et al., World J Surg Oncol 2020). <span class=\"irplus\">A further pleural procedure was needed less often</span>: 4.1% versus 22.5% (Thomas et al., JAMA 2017); RR 0.32 across five RCTs (Iyer et al., Ann Am Thorac Soc 2019).",
    "Pleurodesis in 56.4% versus 88.0% (RR 1.56 favouring talc; Wang et al., World J Surg Oncol 2020). <span class=\"irplus\">A further pleural procedure was needed less often</span>: 4.1% versus 22.5% (Thomas et al., JAMA 2017); RR 0.32 across five RCTs (Iyer et al., Ann Am Thorac Soc 2019); alongside poudrage 3% versus 34% (p<0.0001; TACTIC).")
vervang_veld(vs_nl, 'b',
    "<span class=\"irplus\">Initiële opname mediaan 0 tegen 4 dagen</span> (Davies et al., JAMA 2012), effusie-gerelateerde opname 1 tegen 4 dagen (Thomas et al., JAMA 2017). Bijwerkingen 40% tegen 13% en pleurale infectie bij 7 van 52 tegen 1 van 54 (Davies et al., JAMA 2012); cellulitis RR 0,14 en verstopping RR 0,11 in het voordeel van talk (Wang et al., World J Surg Oncol 2020). Kosten gelijk, lager bij overleving korter dan 14 weken (Penz et al., Chest 2014).",
    "<span class=\"irplus\">Initiële opname mediaan 0 tegen 4 dagen</span> (Davies et al., JAMA 2012), effusie-gerelateerde opname 1 tegen 4 dagen (Thomas et al., JAMA 2017), 1,0 tegen 6,5 dagen tegen doxycycline (Cancer 1999); naast poudrage geen verschil, 1 tegen 2 dagen (p=0,26; TACTIC). Bijwerkingen 40% tegen 13% en pleurale infectie bij 7 van 52 tegen 1 van 54 (Davies et al., JAMA 2012); cellulitis RR 0,14 en verstopping RR 0,11 in het voordeel van talk (Wang et al., World J Surg Oncol 2020); in TACTIC 3 gerelateerde ernstige bijwerkingen, alle in de kathetergroep. Kosten gelijk, lager bij overleving korter dan 14 weken (Penz et al., Chest 2014).")
vervang_veld(vs_en, 'b',
    "<span class=\"irplus\">Initial hospital stay median 0 versus 4 days</span> (Davies et al., JAMA 2012), effusion-related stay 1 versus 4 days (Thomas et al., JAMA 2017). Adverse events 40% versus 13% and pleural infection in 7 of 52 versus 1 of 54 (Davies et al., JAMA 2012); cellulitis RR 0.14 and blockage RR 0.11 favouring talc (Wang et al., World J Surg Oncol 2020). Costs equal, lower with survival shorter than 14 weeks (Penz et al., Chest 2014).",
    "<span class=\"irplus\">Initial hospital stay median 0 versus 4 days</span> (Davies et al., JAMA 2012), effusion-related stay 1 versus 4 days (Thomas et al., JAMA 2017), 1.0 versus 6.5 days against doxycycline (Cancer 1999); alongside poudrage no difference, 1 versus 2 days (p=0.26; TACTIC). Adverse events 40% versus 13% and pleural infection in 7 of 52 versus 1 of 54 (Davies et al., JAMA 2012); cellulitis RR 0.14 and blockage RR 0.11 favouring talc (Wang et al., World J Surg Oncol 2020); in TACTIC 3 related serious adverse events, all in the catheter group. Costs equal, lower with survival shorter than 14 weeks (Penz et al., Chest 2014).")

# (4) vgl_res en vgl_pop voor TACTIC en Cancer 1999
KT = norm(TACTIC)
KP = norm(PUTNAM)
nl['vgl_res'].setdefault(KT, "Katheter naast thoracoscopische talkpoudrage: ziekenhuistijd 1 tegen 2 dagen (p=0,26) en kortademigheid gelijk; <span class=\"irplus\">nieuwe pleurale ingreep 3% tegen 34%</span> (p<0,0001); 3 ernstige bijwerkingen, alle in de kathetergroep.")
en['vgl_res'].setdefault(KT, "Catheter alongside thoracoscopic talc poudrage: time in hospital 1 versus 2 days (p=0.26) and breathlessness similar; <span class=\"irplus\">further pleural procedure 3% versus 34%</span> (p<0.0001); 3 serious adverse events, all in the catheter group.")
nl['vgl_res'].setdefault(KP, "Tegen doxycyclinepleurodese: <span class=\"irplus\">opname mediaan 1,0 tegen 6,5 dagen</span>; kortademigheid en kwaliteit van leven vergelijkbaar; laat recidief of verstopping 13% tegen 21% (p=0,446).")
en['vgl_res'].setdefault(KP, "Against doxycycline pleurodesis: <span class=\"irplus\">hospital stay median 1.0 versus 6.5 days</span>; breathlessness and quality of life comparable; late recurrence or blockage 13% versus 21% (p=0.446).")
for taal in (nl, en):
    taal['vgl_pop'].setdefault(KT, 'pleura')
    taal['vgl_pop'].setdefault(KP, 'pleura')


# (5) toon: Petzold et al. is niet de enige prospectieve studie met patientgerapporteerde uitkomsten
# (Robson et al., Palliat Support Care 2019, staat ook op de pagina)
def rij(taal, url):
    for L in ('core', 'latest'):
        for r in taal[L]:
            if norm(r[2]) == norm(url):
                return r


for taal, oud, nieuw_ in (
    (nl, "<b>Betekenis:</b> de enige prospectieve studie met patiëntgerapporteerde symptoomuitkomsten bij maligne ascites.",
         "<b>Betekenis:</b> een van de weinige prospectieve studies met patiëntgerapporteerde symptoomuitkomsten bij maligne ascites, naast Robson et al. (2019); geen vergelijkingsarm."),
    (en, "<b>Significance:</b> the only prospective study with patient-reported symptom outcomes in malignant ascites.",
         "<b>Significance:</b> one of the few prospective studies with patient-reported symptom outcomes in malignant ascites, alongside Robson et al. (2019); no comparison arm.")):
    r = rij(taal, 'https://www.mdpi.com/2072-6694/13/12/2926')
    if r and oud in r[3]:
        r[3] = r[3].replace(oud, nieuw_)
    elif not (r and nieuw_ in r[3]):
        print('NIET GEVONDEN: Petzold betekenis')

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


# kandidaten (sneeuwbal)
gz('10.1016/s2213-2600(25)00409-6', 'Medical thoracoscopy with talc poudrage and indwelling pleural catheter insertion versus medical thoracoscopy with talc poudrage alone for patients with symptomatic malignant pleural effusion (TACTIC): a randomised, controlled phase 3 trial',
   'opgenomen', 'RCT fase 3 (124 patiënten): katheter naast poudrage, ziekenhuistijd 1 tegen 2 dagen (p=0,26, niet korter), nieuwe ingreep 3% tegen 34%; latest, vgl_sam, vgl_res en sterk', 'kandidaten', pmid='41763237')
gz('10.1002/(sici)1097-0142(19991115)86:10<1992::aid-cncr16>3.0.co;2-m', 'A randomized comparison of indwelling pleural catheter and doxycycline pleurodesis in the management of malignant pleural effusions',
   'opgenomen', 'eerste RCT (144 patiënten, 2:1) katheter tegen doxycyclinepleurodese: opname 1,0 tegen 6,5 dagen, klachten vergelijkbaar; historisch, core en vgl_sam', 'kandidaten', pmid='10570423')
# archief niveau B
gz('10.1016/j.jvir.2010.01.021', 'Tunneled pleural catheters for treatment of recurrent malignant pleural effusion following failed pleurodesis.',
   'opgenomen', 'retrospectieve IR-serie, 63 patiënten na mislukte pleurodese: minder kortademigheid bij 95%; core, onderbouwt crit', 'archief', pmid='20307992')
gz('10.1097/01.rvi.0000136828.42612.b4', 'Comparison of percutaneous management techniques for recurrent malignant ascites.',
   'afgewezen', 'geen getallen: abstract zonder aantallen of uitkomstcijfers (PleurX tegen paracentese bij ascites, 2004)', 'archief', pmid='15466800')
gz('10.1016/j.jvir.2008.09.002', 'Prospective Evaluation of the PleurX Catheter When Used to Treat Recurrent Ascites Associated with Malignancy',
   'wacht_op_index', 'abstract ontbreekt', 'archief')
gz('10.1016/j.jvir.2023.12.400', 'Abstract No. 353 Comparison of Repeat Thoracentesis and Indwelling Pleural Catheter for the Management of Malignant Pleural Effusions: A Retrospective Analysis of the MMIC-IV Database (2008-2019)',
   'wacht_op_index', 'abstract ontbreekt (congresabstract)', 'archief')
gz('10.21037/jtd.2018.05.57', 'A comparison between two types of indwelling pleural catheters for management of malignant pleural effusions.',
   'afgewezen', 'zwak bewijs: retrospectief, 27 patiënten, abstract inwendig tegenstrijdig over de groepsgrootte', 'archief', pmid='29997964')
gz('10.1016/j.ejso.2011.09.037', 'Preliminary results of a new small-bore percutaneous pleural catheter used for treatment of malignant pleural effusions in ECOG PS 3-4 patients.',
   'afgewezen', 'zwak bewijs: 7 patiënten, niet-getunnelde drain voor talkslurry', 'archief', pmid='21963043')
gz('10.5001/omj.2021.19', 'Percutaneous Ultrasound-guided Pigtail Catheter for Pleural Effusions: Efficacy and Safety.',
   'afgewezen', 'buiten kaart: niet-getunnelde pigtail bij pleuravocht van allerlei oorzaak, geen aparte maligne uitkomsten', 'archief', pmid='33898060')
gz('10.1097/md.0000000000034134', 'Clinical predictors and outcomes of non-expandable lung following percutaneous catheter drainage in lung cancer patients with malignant pleural effusion.',
   'afgewezen', 'buiten kaart: prognostische studie na niet-getunnelde drainage, geen uitkomst van de getunnelde katheter', 'archief', pmid='37390258')
# nieuw.json
gz('10.3390/jcm15145585', 'Contemporary Pleural Drainage in Adult Practice: Image-Guided Techniques, Procedural Safety, Training Standards, and Malignant Pleural Effusion Management',
   'afgewezen', 'zwak bewijs: narratieve review over pleurale drainage in het algemeen, geen eigen data; besproken trials staan op de pagina', 'nieuw', pmid='42513499')
gz('10.3390/arm94050071', 'Pleural and Thoracic Air-Leak Complications After Hematopoietic Cell Transplantation: Diagnosis and Procedural Management.',
   'afgewezen', 'zwak bewijs: narratieve review over pleurale complicaties na stamceltransplantatie, niet over maligne effusie', 'nieuw', pmid='42930049')
gz('10.3779/j.issn.1009-3419.2026.101.20', '[Mechanisms and Clinical Translation Advances of Physical Targeted Therapy for Malignant Pleural Effusion].',
   'afgewezen', 'buiten IR: Chinese narratieve review over fotodynamische, sonodynamische en hypertherme therapie bij maligne pleuravocht, geen drainage', 'nieuw', pmid='42896974')
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('a572fd6d03', "47 en 24 staan letterlijk in het abstract van ASAP (Wahidi et al., Am J Respir Crit Care Med 2017, 10.1164/rccm.201607-1404OC): '(47% vs. 24%, respectively; P = 0.003)'; 37,2 en 11,4 in het abstract van AMPLE-2 (10.1016/S2213-2600(18)30288-1): '16 [37·2%] of 43 vs five [11·4%] of 44'. De regel noemt beide studies; de taak koppelde de getallen aan IPC-PLUS."),
    ('067e25aa34', "37,2 en 11,4 staan letterlijk in het abstract van AMPLE-2 (data/bronnen/abstracts.json) met een middenpunt als decimaalteken: '16 [37·2%] of 43 vs five [11·4%] of 44, p=0·0049'."),
    ('3370ae3cb3', "88% staat in het abstract van Khamooshi et al. (10.1097/LBR.0000000000001108) in woorden: 'Eighty-eight percent of patients were discharged on the same day as the procedure'."),
    ('0a8a549645', "Beoordeeld voor effusie-drainage: retrospectief, 16 patiënten met gecombineerde echogeleide pleurabiopsie en katheterplaatsing (CHEST Pulm 2025); te klein voor de pagina. Stond al in gezien.json (afgewezen door de biopsie-ronde)."),
    ('8939dcf113', "Narratieve review zonder eigen data (J Clin Med 2026); afgewezen in gezien.json, de besproken trials staan al op de pagina."),
    ('21ab230c54', "TACTIC (Lancet Respir Med 2026) opgenomen in latest, vgl_sam, vgl_res en sterk; getallen uit het abstract in data/bronnen/abstracts.json."),
    ('32ca6a6978', "Gerandomiseerde vergelijking katheter tegen doxycyclinepleurodese (Cancer 1999) opgenomen in core en vgl_sam/vgl_res; getallen uit het abstract in data/bronnen/abstracts.json."),
    ('ba906e6b53', "belasting.json effusie-drainage: opname 'dagbehandeling' (Cancer 1999: 'can be placed and managed on an outpatient basis') en herhaalbaar 'ja' (Machnik et al.: 49 patiënten kregen 57 katheters, met meer late complicaties na vervanging). Verdoving en herstel bewust leeg: geen abstract op de pagina noemt het type verdoving of een hersteltermijn."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['opname'].get('waarde'):
    bk['opname'] = {"waarde": "dagbehandeling",
                    "toelichting": "\"the pleural catheter requires a shorter hospitalization and can be placed and managed on an outpatient basis\" (gerandomiseerde trial, Cancer 1999); mediane opname 1,0 dag",
                    "bron": PUTNAM}
if not bk['herhaalbaar'].get('waarde'):
    bk['herhaalbaar'] = {"waarde": "ja",
                         "toelichting": "\"49 patients with palliative disease receiving 57 tunneled peritoneal catheters\"; wel \"a higher risk for severe late complications ... with drainage replacement\" (Machnik et al., Ther Adv Gastroenterol 2025)",
                         "bron": "https://journals.sagepub.com/doi/10.1177/17562848241310183"}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u in (norm(TACTIC), norm(PUTNAM), norm(THORNTON), 'doi.org/10.1378/chest.13-2481',
          'doi.org/10.1007/s00270-015-1258-1', 'doi.org/10.1007/s44343-026-00047-1'):
    if u not in P['pubs']:
        P['pubs'][u] = {"geen": True, "door": door}
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    (norm(TACTIC), ["pleurakatheter", "pleurodese"], "TACTIC (RCT): thoracoscopische talkpoudrage met getunnelde katheter tegen poudrage met opname en dikke thoraxdrain"),
    (norm(PUTNAM), ["pleurakatheter", "pleurodese"], "RCT getunnelde pleurakatheter tegen doxycyclinepleurodese via thoraxdrain (niet talk)"),
    (norm(THORNTON), [], "eenarmige serie na mislukte pleurodese, geen vergelijking"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM + " (effusie-drainage)"}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
