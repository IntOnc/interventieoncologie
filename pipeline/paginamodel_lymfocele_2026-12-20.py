#!/usr/bin/env python3
"""Inhaalslag paginamodel: lymfocele (2026-12-20). Herhaalbaar: zet velden op een vaste waarde.

Behoudt de met Kenneth gezette lay 2-opbouw (19-12-2026) en vult aan of corrigeert.
Getallen: abstracts in data/bronnen/abstracts.json; complicatiecijfers van Moussa et al.
uit de volledige tekst (PMC10679622 en dirjournal.org, beide nagelezen op 2026-12-20).
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-20'
KID = 'lymfocele'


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

U_ALAGO = 'https://doi.org/10.1007/s00270-012-0375-3'
U_KASH = 'https://doi.org/10.1186/s42155-022-00332-z'
U_LIPPI = 'https://link.springer.com/article/10.1007/s00270-026-04371-0'
U_MOUSSA = 'https://doi.org/10.4274/dir.2023.232135'
U_RIDOUANI = 'https://doi.org/10.1097/ju.0000000000005342'
U_MALEUX = 'https://doi.org/10.1016/j.diii.2023.05.003'

A = 'Alago et al., Cardiovasc Intervent Radiol 2013'
L = 'Lippi et al., Cardiovasc Intervent Radiol 2026'
KA = 'Kashiwagi et al., CVIR Endovasc 2022'
MO = 'Moussa et al., Diagn Interv Radiol 2023'
R = 'Ridouani et al., J Urol 2026'
MA = 'Maleux et al., Diagn Interv Imaging 2023'


def rij(taal, url):
    for lijst in ('core', 'latest'):
        for r in taal[lijst]:
            if sl(r[2]) == sl(url):
                return r
    raise KeyError(url)


# ---------- kop ----------
nl['grade'] = ("Bewijs: retrospectieve series, één prospectieve studie in één centrum en één meta-analyse van "
               "niet-vergelijkende studies; geen gerandomiseerde studies en geen vergelijking met chirurgie.")
en['grade'] = ("Evidence: retrospective series, one single-centre prospective study and one meta-analysis of "
               "non-comparative studies; no randomised trials and no comparison with surgery.")
nl['date'] = 'Herzien: 20 dec 2026 · v2.1'
en['date'] = 'Reviewed: 20 Dec 2026 · v2.1'

# ---------- kernboodschap (toon afgezwakt, 97% als ethanolgroep binnen de meta-analyse) ----------
nl['bl'] = ("Een symptomatische lymfocele na lymfeklierdissectie is meestal percutaan te behandelen, zonder heroperatie.\n\n"
            f"In een meta-analyse van 16 niet-vergelijkende studies gaf sclerotherapie met ethanol klinisch succes bij 97% ({L}). "
            f"Blijft de lymfocele produceren, dan liet lymfangiografie het lek zien bij 96% en was embolisatie bij 84% succesvol "
            f"(prospectief, één centrum; {R}). Het bewijs komt uit series zonder gerandomiseerde vergelijking en zonder vergelijking met chirurgie.")
en['bl'] = ("A symptomatic lymphocele after lymph node dissection can usually be treated percutaneously, without reoperation.\n\n"
            f"In a meta-analysis of 16 non-comparative studies, ethanol sclerotherapy gave clinical success in 97% ({L}). "
            f"If the lymphocele keeps producing, lymphangiography showed the leak in 96% and embolisation succeeded in 84% "
            f"(prospective, single centre; {R}). The evidence comes from series without randomised comparison and without comparison with surgery.")

# ---------- resultaten (plat, themaregels) ----------
nl['results'] = [
    f"<b>Drainage</b>: klinisch succes 97% met drainage alleen (46 van 64 patiënten) en 100% bij de 18 met aanvullende povidonjood-sclerotherapie bij productie boven 50 mL per dag; drain gemiddeld 16 tegen 29 dagen ({A}).",
    f"<b>Sclerotherapie</b>: met ethanol klinisch succes 97,4% en recidief 6,7% (meta-analyse van 16 niet-vergelijkende studies, 335 lymfoceles; {L}); met OK-432 klinisch succes 93% (15 van 16), zonder recidief na gemiddeld 17 maanden ({KA}).",
    f"<b>Lymfangiografie en embolisatie</b>: lek zichtbaar bij 96% (43 van 45 lymfoceles) en klinisch succes van embolisatie 84% (prospectief, één centrum; {R}); bij een therapieresistente lymfocele of chyleuze ascites klinisch succes bij 30 van 34 patiënten na gemiddeld 1,4 sessies ({MA}).",
    f"<b>Embolisatie of sclerotherapie</b>: klinisch succes na één procedure 83% tegen 47% en drain mediaan na 6 tegen 13 dagen eruit; niet gerandomiseerd, de operateur koos de behandeling ({MO}).",
    f"<b>Veiligheid</b>: milde complicaties na sclerotherapie 12,2% ({L}); één dunnedarmfistel na OK-432 (1 van 16; {KA}); na embolisatie lichte tot matige complicaties bij 26% tegen 11% na sclerotherapie, niet significant, geen ernstige ({MO}).",
]
en['results'] = [
    f"<b>Drainage</b>: clinical success 97% with drainage alone (46 of 64 patients) and 100% in the 18 with added povidone-iodine sclerotherapy for output above 50 mL per day; drain a mean of 16 versus 29 days ({A}).",
    f"<b>Sclerotherapy</b>: with ethanol clinical success 97.4% and recurrence 6.7% (meta-analysis of 16 non-comparative studies, 335 lymphoceles; {L}); with OK-432 clinical success 93% (15 of 16), no recurrence at a mean 17 months ({KA}).",
    f"<b>Lymphangiography and embolisation</b>: leak visible in 96% (43 of 45 lymphoceles) and clinical success of embolisation 84% (prospective, single centre; {R}); for a refractory lymphocele or chylous ascites clinical success in 30 of 34 patients after a mean 1.4 sessions ({MA}).",
    f"<b>Embolisation or sclerotherapy</b>: clinical success after one procedure 83% versus 47% and drain removed after a median 6 versus 13 days; non-randomised, the operator chose the treatment ({MO}).",
    f"<b>Safety</b>: minor complications after sclerotherapy 12.2% ({L}); one small-bowel fistula after OK-432 (1 of 16; {KA}); after embolisation mild to moderate complications in 26% versus 11% after sclerotherapy, not significant, none major ({MO}).",
]

# ---------- res_groepen ----------
G = {
    'nl': {
        'scl': [
            {"m": "Klinisch succes met drainage alleen", "g": "97%",
             "b": f"46 van 64 patiënten kregen alleen drainage; 100% bij 18 met povidonjood-sclerotherapie ({A})"},
            {"m": "Sclerotherapie met ethanol: klinisch succes", "g": "97%",
             "b": f"Recidief 6,7%; meta-analyse van 16 studies, 335 lymfoceles ({L})"},
            {"m": "Sclerotherapie met OK-432: klinisch succes", "g": "93%",
             "b": f"15 van 16 patiënten; geen recidief na gemiddeld 17 maanden ({KA})"},
            {"m": "Gemiddelde drainduur", "g": "16 tegen 29 dagen",
             "b": f"Drainage alleen tegen drainage met sclerotherapie, die alleen bij productie boven 50 mL per dag werd gegeven ({A})"},
        ],
        'alg': [
            {"m": "Milde complicaties na sclerotherapie", "g": "12%",
             "b": f"Meta-analyse ({L})"},
            {"m": "Ernstige complicatie na OK-432", "g": "1 van 16",
             "b": f"Dunnedarmfistel ({KA})"},
            {"m": "Lichte tot matige complicaties na embolisatie", "g": "26%",
             "b": f"Tegen 11% na sclerotherapie, niet significant; geen ernstige; tijdelijk beenoedeem bij 3 patiënten ({MO})"},
        ],
    },
    'en': {
        'scl': [
            {"m": "Clinical success with drainage alone", "g": "97%",
             "b": f"46 of 64 patients had drainage alone; 100% in 18 with povidone-iodine sclerotherapy ({A})"},
            {"m": "Ethanol sclerotherapy: clinical success", "g": "97%",
             "b": f"Recurrence 6.7%; meta-analysis of 16 studies, 335 lymphoceles ({L})"},
            {"m": "OK-432 sclerotherapy: clinical success", "g": "93%",
             "b": f"15 of 16 patients; no recurrence at a mean 17 months ({KA})"},
            {"m": "Mean drain duration", "g": "16 versus 29 days",
             "b": f"Drainage alone versus drainage with sclerotherapy, given only for output above 50 mL per day ({A})"},
        ],
        'alg': [
            {"m": "Mild complications after sclerotherapy", "g": "12%",
             "b": f"Meta-analysis ({L})"},
            {"m": "Serious complication after OK-432", "g": "1 of 16",
             "b": f"Small-bowel fistula ({KA})"},
            {"m": "Mild to moderate complications after embolisation", "g": "26%",
             "b": f"Versus 11% after sclerotherapy, not significant; none major; transient leg oedema in 3 patients ({MO})"},
        ],
    },
}
for taal, d in (('nl', nl), ('en', en)):
    for grp in d['res_groepen']:
        if grp['id'] in G[taal]:
            grp['regels'] = G[taal][grp['id']]

# ---------- vergelijkende studie: vgl_res en koppeling (geen vgl_sam: ongecorrigeerd, zie redactiegids dun bewijs) ----------
nl['vgl_res'] = {sl(U_MOUSSA): "Klinisch succes na één procedure <span class=\"irplus\">83% tegen 47%</span>, drain mediaan na 6 tegen 13 dagen eruit; lichte tot matige complicaties 26% tegen 11% (niet significant), geen ernstige."}
en['vgl_res'] = {sl(U_MOUSSA): "Clinical success after one procedure <span class=\"irplus\">83% versus 47%</span>, drain removed after a median 6 versus 13 days; mild to moderate complications 26% versus 11% (not significant), none major."}
nl['vgl_pop'] = {sl(U_MOUSSA): 'emb'}
en['vgl_pop'] = {sl(U_MOUSSA): 'emb'}

# ---------- Kracht van IR ----------
nl['sterk']['punten'] = [
    f"<b>Heroperatie meestal vermeden</b>: van 34 patiënten met een therapieresistente lymfocele of chyleuze ascites hadden er na lymfangiografie 30 klinisch succes; 4 werden alsnog geopereerd ({MA}).",
    f"<b>Drain sneller eruit na embolisatie</b>: mediaan na 6 dagen, tegen 13 dagen na sclerotherapie; de operateur koos de behandeling ({MO}).",
    f"<b class=\"kant\">Kanttekening</b>: na embolisatie vaker lichte tot matige complicaties dan na sclerotherapie (26% tegen 11%, niet significant), waaronder tijdelijk beenoedeem bij 3 patiënten; ernstige complicaties in geen van beide groepen ({MO}).",
]
en['sterk']['punten'] = [
    f"<b>Reoperation usually avoided</b>: of 34 patients with a refractory lymphocele or chylous ascites, 30 had clinical success after lymphangiography; 4 went on to surgery ({MA}).",
    f"<b>Drain removed sooner after embolisation</b>: at a median of 6 days versus 13 days after sclerotherapy; the operator chose the treatment ({MO}).",
    f"<b class=\"kant\">Caveat</b>: mild to moderate complications were more frequent after embolisation than after sclerotherapy (26% versus 11%, not significant), including transient leg oedema in 3 patients; no major complications in either group ({MO}).",
]

# ---------- alternatieven (in lay 2 verborgen; geen uitkomsten van deze behandeling, geen onbronde oordelen) ----------
nl['alts'] = [
    ["Afwachtend beleid", "Kleine, asymptomatische lymfoceles kunnen spontaan verdwijnen en hoeven niet behandeld."],
    ["Lymfangiografie met embolisatie", "Lipiodol via een lymfeklier in de lies (intranodaal) of, klassiek, via een lymfevat op de voet (pedaal), zo nodig met embolisatie van het lekkende lymfevat. Een optie als de lymfocele blijft produceren ondanks drainage, en een alternatief voor sclerotherapie; de uitkomsten staan bij de resultaten."],
    ["Chirurgische marsupialisatie", "Laparoscopische fenestratie of marsupialisatie bij een therapieresistente of recidiverende lymfocele, als percutane behandeling niet slaagt."],
]
en['alts'] = [
    ["Watchful waiting", "Small, asymptomatic lymphoceles can resolve spontaneously and need no treatment."],
    ["Lymphangiography with embolization", "Lipiodol through an inguinal lymph node (intranodal) or, classically, a lymphatic vessel in the foot (pedal), with embolization of the leaking lymphatic vessel if needed. An option when the lymphocele keeps producing despite drainage, and an alternative to sclerotherapy; the outcomes are given under results."],
    ["Surgical marsupialization", "Laparoscopic fenestration or marsupialization for a refractory or recurrent lymphocele, when percutaneous treatment fails."],
]

# ---------- literatuur: complicaties Moussa aanvullen, bewijskracht ----------
mo_nl, mo_en = rij(nl, U_MOUSSA), rij(en, U_MOUSSA)
mo_nl[3] = ("<b>Opzet:</b> retrospectieve vergelijking in één centrum, 46 patiënten (49 lymfoceles) na oncologische chirurgie met een percutane drain; "
            "17 kregen sclerotherapie, 29 lymfangiografie via een lymfeklier in de lies met embolisatie. De operateur koos de behandeling. "
            "<b>Resultaten:</b> klinisch succes na één procedure 83% na embolisatie tegen 47% na sclerotherapie (p=0,011); drain mediaan na 6 tegen 13 dagen verwijderd (p=0,018); "
            "lichte tot matige complicaties 26% na embolisatie tegen 11% na sclerotherapie (p=0,11), waaronder tijdelijk beenoedeem bij 3 patiënten na embolisatie; geen ernstige complicaties in beide groepen. "
            "<b>Conclusie:</b> embolisatie lijkt sneller effectief dan sclerotherapie; een prospectieve vergelijking ontbreekt.")
mo_en[3] = ("<b>Design:</b> single-centre retrospective comparison, 46 patients (49 lymphoceles) after oncological surgery with a percutaneous drain; "
            "17 had sclerotherapy, 29 intranodal lymphangiography through an inguinal node with embolization. The operator chose the treatment. "
            "<b>Results:</b> clinical success after one procedure 83% after embolization versus 47% after sclerotherapy (p=0.011); drain removed after a median of 6 versus 13 days (p=0.018); "
            "mild to moderate adverse events 26% after embolization versus 11% after sclerotherapy (p=0.11), including transient leg oedema in 3 patients after embolization; no major adverse events in either group. "
            "<b>Conclusion:</b> embolization appears to work faster than sclerotherapy; a prospective comparison is lacking.")


def klasse(tijdschrift):
    for kl in ('A', 'B'):
        if tijdschrift in c['tijdschriften'][kl]:
            return kl
    return 'C'


BK = {
    U_MOUSSA: {"d": "retro", "n": 46, "mc": 0, "cmp": 1, "t": klasse('Diagnostic and Interventional Radiology')},
    U_MALEUX: {"d": "retro", "n": 34, "mc": 0, "cmp": 0, "t": klasse('Diagnostic and Interventional Imaging')},
}
for taal in (nl, en):
    for u, b in BK.items():
        r = rij(taal, u)
        while len(r) < 6:
            r.append(None)
        if len(r) == 6:
            r.append(b)
        else:
            r[6] = b

c['afkortingen'].setdefault('CVIR Endovascular', 'CVIR Endovasc')
c['bijgewerkt'] = DATUM
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
vc['pubs'][sl(U_MOUSSA)] = {"vs": ["lymfembolisatie", "drainage"],
                            "reden": "lymfatische embolisatie tegenover sclerotherapie via de percutane drain (automatisch ten onrechte drainage+chirurgie); ongecorrigeerd, daarom op de pagina als resultaatregel en zonder vgl_sam",
                            "door": "paginamodel " + DATUM}
vc['pubs'][sl(U_ALAGO)] = {"vs": [],
                           "reden": "drainage met of zonder sclerotherapie, sclerotherapie alleen bij hoge productie: geselecteerde groepen, geen vergelijking tussen behandelingen",
                           "door": "paginamodel " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- vastleggen ----------
OUD = "Nieuwe opzet handmatig met Kenneth gezet (19-12-2026) als proef voor een pagina met dun bewijs; overige stappen van de inhaalslag nog doen."
NIEUW = (
    " Inhaalslag 20-12-2026 (werker, lay 2-opbouw van Kenneth behouden). "
    "Richtlijnen: guides is leeg; geen richtlijn of CIRSE/SIR-standaard over percutane behandeling van lymfoceles gevonden (WebSearch), dus geen gl_kort en geen nl_regel. "
    "Wel gezien: narratieve review Korean J Radiol 2023 (10.3348/kjr.2022.0689): drainage volstaat meestal, sclerotherapie bij snel hervullen, embolisatie bij falen van sclerotherapie; niet opgenomen. "
    "Vergelijkingen: Moussa et al. (DIR 2023) stond automatisch als drainage+chirurgie tegen drainage; vastgelegd als lymfembolisatie tegen drainage (sclerotherapie), ongecorrigeerd, daarom geen vgl_sam (redactiegids dun bewijs) maar resultaatregel, plus vgl_res en vgl_pop (emb). Alago vastgelegd als geen vergelijking (selectie op productie). "
    "Ongunstig zichtbaar gemaakt: Moussa volledige tekst (PMC10679622 en dirjournal.org) gaf na embolisatie lichte tot matige complicaties 26,4% tegen 10,7% na sclerotherapie (p=0,11) en beenoedeem bij 3 patiënten; stond niet op de pagina (alleen 'geen ernstige complicaties'). Nu in Veiligheid, results, literatuursamenvatting en als Kanttekening in Kracht van IR. "
    "Correcties: kernboodschap 'bijna altijd' afgezwakt tot 'meestal'; 97% is de ethanolgroep binnen de meta-analyse van niet-vergelijkende studies (Lippi); regel Alago: 97% gold voor 46 van 64 patiënten met drainage alleen; ongebronde resultaatregel 'sclerotherapie verkort doorgaans de drainageduur' geschrapt (Alago: drain langer met sclerotherapie, door selectie); uitkomsten en ongebronde oordelen uit alts (verborgen in lay 2) gehaald; bewijskracht toegevoegd bij Moussa en Maleux. "
    "Voordelencheck: onderbouwd zijn heroperatie meestal vermeden (Maleux 30 van 34, gemengd lymfocele en chyleuze ascites) en drain sneller eruit na embolisatie (Moussa); kanttekening Moussa (meer lichte complicaties). "
    "Niet te onderbouwen met vergelijkende getallen: opnameduur, verdoving (lokaal of sedatie), herstel, dagbehandeling, tijd tot adjuvante behandeling, kosten (archief en WebSearch: geen kostenstudie; de systematische review over lymfocele na niertransplantatie, PubMed 21849931, is geen oncologie). Er is geen studie die percutane behandeling vergelijkt met laparoscopische fenestratie bij oncologische patiënten. "
    "Ridouani: aantal geëmboliseerde patiënten en follow-up niet in het abstract. Maleux: 14 van 34 hadden alleen een lymfocele. "
    "Mogelijk ontbrekende sleutelstudies (archief, niet in gezien.json gezet zodat de kaartenronde ze ziet): Comparative Analysis of Minimally Invasive Therapeutic Strategies for Post-Surgical Pelvic and Retroperitoneal Lymphoceles (J Clin Med 2026, 10.3390/jcm15041346; sclerotherapie met of zonder lymfembolisatie, 55 lymfoceles, kortere drainduur met embolisatie, multivariaat); Factors Associated With Escalation After Percutaneous Catheter Drainage of Pelvic and Inguinal Lymphoceles (J Med Imaging Radiat Oncol 2026, 10.1111/1754-9485.70221; 40 van 61 met drainage alleen); Percutaneous transcatheter ethanol sclerotherapy (CVIR 2007, 10.1007/s00270-006-0180-y; 46 van 50 met ethanol tegen 7 van 10 met drainage); Lymphatic embolization after radical cystectomy (PLoS One 2024, 10.1371/journal.pone.0305240; 62,2% succes, ongunstiger); Lymphangiography and lymphatic embolization for post-surgical abdominal leaks (Abdom Radiol 2026, 10.1007/s00261-026-05751-3, staat al in gezien); CVIR 2019 lymfangiografie na prostatectomie (10.1007/s00270-019-02209-6, geen abstract).")
pm = laad('pipeline/paginamodel.json')
for x in pm['paginas']:
    if x['id'] == KID:
        x.update({'status': 'af', 'datum': DATUM, 'notities': OUD + NIEUW, 'voordelen': True, 'opzet2': True})
sla('pipeline/paginamodel.json', pm)
ng = laad('pipeline/nagelopen.json'); ng[KID] = DATUM; sla('pipeline/nagelopen.json', ng)
print('ok')
