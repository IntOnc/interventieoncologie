#!/usr/bin/env python3
"""Verkenningsronde 2026-12-26. Herhaalbaar: elke stap is idempotent."""
import json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)
DATUM = "2026-12-26"


def load(p):
    with open(P(p), encoding="utf-8") as f:
        return json.load(f)


def save(p, d):
    with open(P(p), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


# 1. Nieuwe tijdschriften (groep B) ------------------------------------------
NIEUW_BLAD = [
    {"issn": "0033-8362", "naam": "La radiologia medica", "toegevoegd": DATUM,
     "reden": "Verkenning: 37 IR-oncologieartikelen in het archief van 2025 en 2026 (19 in 2026, waarvan 3 RCT of meta-analyse), o.a. TACE bij klein HCC en MWA van longcarcinoom; tijdschrift van de Italiaanse radiologievereniging (Springer)."},
    {"issn": "0009-9260", "naam": "Clinical Radiology", "toegevoegd": DATUM,
     "reden": "Verkenning: 34 IR-oncologieartikelen in het archief van 2025 en 2026 (15 in 2026), o.a. pleurabiopten, nefrostomie, cryoablatie van mammacarcinoom en de IO1-UK-inventarisatie; tijdschrift van het Royal College of Radiologists (Elsevier)."},
    {"issn": "1867-1071", "naam": "Japanese Journal of Radiology", "toegevoegd": DATUM,
     "reden": "Verkenning: 19 IR-oncologieartikelen in het archief van 2025 en 2026 (11 in 2026), o.a. cTACE, radio-embolisatie met dosimetrie en PVE; tijdschrift van de Japan Radiological Society (Springer)."},
]
b = load("pipeline/bronnen.json")
have = {j.get("issn") for g in ("groep_a", "groep_b", "mega") for j in b.get(g, [])}
for j in NIEUW_BLAD:
    if j["issn"] not in have:
        b["groep_b"].append(j)

# PubMed-zoekvraag: termen die echt een IR-techniek beschrijven
EXTRA = ['"hepatic arterial infusion"[tiab]', '"yttrium-90"[tiab]', '"thoracic duct"[tiab]',
         'lymphangiography[tiab]', 'chemosaturation[tiab]']
q = b["pubmed_zoekvraag"]
eerste = q.index(")")  # einde van het eerste (techniek)blok
toe = [t for t in EXTRA if t not in q]
if toe:
    q = q[:eerste] + " OR " + " OR ".join(toe) + q[eerste:]
    b["pubmed_zoekvraag"] = q
save("pipeline/bronnen.json", b)

# gemeenschappelijk.md bijhouden
gp = P("pipeline/rondes/gemeenschappelijk.md")
g = open(gp, encoding="utf-8").read()
regels = {
    "0033-8362": "    0033-8362 La radiologia medica (groep B, 2026-12-26): veel Italiaanse IR-oncologie (TACE, longablatie, schildklierablatie) die we alleen via PubMed vingen.",
    "0009-9260": "    0009-9260 Clinical Radiology (groep B, 2026-12-26): Britse IR-oncologie over biopsie, drainage, nefrostomie en ablatie, en de IO1-UK-dienstverlening.",
    "1867-1071": "    1867-1071 Japanese Journal of Radiology (groep B, 2026-12-26): Japanse studies over cTACE, radio-embolisatie en PVE.",
}
anker = "    0016-5107 Gastrointestinal Endoscopy"
pos = g.index(anker)
eind = g.index("\n", pos)
nieuw = "".join("\n" + r for k, r in regels.items() if k not in g)
if nieuw:
    g = g[:eind] + nieuw + g[eind:]
zin = "PubMed-zoekvraag op 2026-12-26 aangevuld met: hepatic arterial infusion, yttrium-90, thoracic duct, lymphangiography, chemosaturation."
if zin not in g:
    a = g.index("PubMed-zoekvraag op 2026-12-19 aangevuld")
    e = g.index("\n", a)
    g = g[:e] + "\n" + zin + g[e:]
open(gp, "w", encoding="utf-8").write(g)

# 2. verkenning.json -----------------------------------------------------------
v = load("pipeline/verkenning.json")


def zet(item):
    for x in v:
        if x.get("onderwerp") == item["onderwerp"]:
            eg = x.get("eerst_gezien")
            x.update(item)
            if eg:
                x["eerst_gezien"] = eg
            return
    item.setdefault("eerst_gezien", DATUM)
    v.append(item)


def herbekeken(onderwerp, extra):
    for x in v:
        if x.get("onderwerp") == onderwerp:
            x["bijgewerkt"] = DATUM
            if extra not in x.get("toelichting", ""):
                x["toelichting"] = (x.get("toelichting", "") + " " + extra).strip()


zet({"onderwerp": "Chemo-embolisatie met irinotecan (DEBIRI, irinotecan-TACE) bij colorectale levermetastasen",
     "orgaan": "LIVER", "techniek": "TACE", "status": "concept", "type": "onderwerp",
     "bewijs": [
         {"titel": "Intra-arterial Infusion of Irinotecan-loaded Drug-eluting Beads (DEBIRI) versus Intravenous Therapy (FOLFIRI) for Hepatic Metastases from Colorectal Cancer: Final Results of a Phase III Study", "doi": None, "pmid": "22493375", "opzet": "rct3", "n": 74},
         {"titel": "Randomized controlled trial of irinotecan drug-eluting beads with simultaneous FOLFOX and bevacizumab for patients with unresectable colorectal liver-limited metastasis", "doi": "10.1002/cncr.29534", "opzet": "rct", "n": 70},
         {"titel": "Transarterial chemoembolisation with irinotecan (irinotecan-TACE) as salvage or post-inductive therapy for colorectal cancer liver metastases: effectiveness results from the CIREL study", "doi": "10.1016/j.esmoop.2025.104292", "opzet": "prosp", "n": 152},
         {"titel": "Intra-arterial hepatic beads loaded with irinotecan (DEBIRI) with mFOLFOX6 in unresectable liver metastases from colorectal cancer: a Phase 2 study", "doi": "10.1038/s41416-020-0917-4", "opzet": "prosp", "n": 58}],
     "bijgewerkt": DATUM,
     "toelichting": "Terugkerend in gezien.json (17 afwijzingen 'geen kaart: DEBIRI' of irinotecan-TACE). Twee gerandomiseerde trials en een prospectief Europees CIRSE-register van 152 patienten; geen kaart dekt chemo-embolisatie bij colorectale levermetastasen (crc-tare is radio-embolisatie). Conceptpagina pipeline/conceptkaarten/crc-tace.json, niet live."})

zet({"onderwerp": "Bronchiale arteriele chemo-embolisatie (BACE) bij niet-kleincellig longcarcinoom",
     "orgaan": "LONG", "techniek": "TACE", "status": "signaal", "type": "wees", "bewijs": [],
     "bijgewerkt": DATUM,
     "toelichting": "19 afwijzingen 'geen kaart: bronchiale arteriele chemo-embolisatie' in gezien.json, vrijwel alle uit China, retrospectief en in combinatie met anlotinib of PD-1-remmers. Geen zelf geverifieerde RCT of meta-analyse; opnieuw bekijken bij een gerandomiseerde trial buiten China."})

zet({"onderwerp": "Thermale ablatie (RFA, MWA) van vroeg mammacarcinoom naast cryoablatie",
     "orgaan": "BREAST", "techniek": "RFA", "status": "signaal", "type": "opkomend", "pagina": "bc-cryo",
     "bewijs": [],
     "bijgewerkt": DATUM,
     "toelichting": "17 afwijzingen 'geen kaart: thermale ablatie van mammacarcinoom, geen cryoablatie'; vooral Japanse RFA-studies (RAFAELO, PO-RAFAELO) en kleine pilots. Eerst als alinea op bc-cryo overwegen (welke ablatievorm voor welke patient); geen eigen pagina zolang er geen gepubliceerde vergelijking of fase 3-uitkomst is."})

zet({"onderwerp": "Preoperatieve nierarterie-embolisatie voor nefrectomie",
     "orgaan": "KIDNEY", "techniek": "EMBO", "status": "afgewezen", "type": "wees", "bewijs": [],
     "bijgewerkt": DATUM,
     "toelichting": "Ondersteunende ingreep voor de chirurg zonder oncologische eindpunten; de bestaande meta-analyse meet bloedverlies in SMD en een oudere studie vond geen overlevingswinst. Hoort hooguit als zin bij tumorbloeding of rcc-ablatie, niet als eigen pagina."})

for naam, reden in [
    ("Weescluster BRACHY gynaecologisch", "Brachytherapie bij cervixcarcinoom is radiotherapie, geen IR; buiten scope."),
    ("Weescluster EMBO overig", "Mengcluster: juveniel nasofarynxangiofibroom, glomus caroticum-tumor, middle meningeal artery, myxoom. Grotendeels benigne hoofd-hals of neurointerventie; valt samen met het meningeoomsignaal onder de scopevraag neuro-IR aan Kenneth."),
    ("Weescluster ABL melanoom/huid", "Dermatologische ablatie (ziekte van Bowen, extramammaire Paget) en preklinische sonodynamische therapie; buiten IR."),
    ("Weescluster MWA overig", "Ruis: microgolfextractie in levensmiddelen- en plantchemie, geen ablatie."),
    ("Weescluster BIOP prostaat", "Transperineale en MRI-geleide prostaatbiopsie is urologische diagnostiek; TULSA-publicaties in dit cluster horen bij prostaat-ablatie (live)."),
]:
    zet({"onderwerp": naam, "status": "afgewezen", "type": "wees", "bewijs": [],
         "bijgewerkt": DATUM, "toelichting": reden})

herbekeken("EUS-geleide RFA van pancreastumoren (NET, insulinoom)",
           "2026-12-26: weescluster ABL pancreas (412 publicaties, 30 RCT of meta-analyse) bestaat nog steeds vooral uit EUS-RFA; blijft signaal.")
for x in v:
    if x.get("type") in ("splitsing", "opkomend") and x.get("bijgewerkt", "") < DATUM and x.get("status") != "concept":
        if any(k in x.get("onderwerp", "") for k in ("net-embolisatie", "hcc-tace", "cca-arterieel", "cca-biliair", "bc-lever")):
            x["bijgewerkt"] = DATUM
            if "2026-12-26" not in x.get("toelichting", ""):
                x["toelichting"] = x.get("toelichting", "") + " 2026-12-26 opnieuw bekeken in splitsing.json: aantallen vrijwel gelijk, oordeel ongewijzigd."
save("pipeline/verkenning.json", v)

# 3. Conceptkaart crc-tace -----------------------------------------------------
AR = "https://ar.iiarjournals.org/content/32/4/1387"
MARTIN = "https://pesquisa.bvsalud.org/sms/resource/pt/mdl-26149602"
CIREL = "https://rcastoragev2.blob.core.windows.net/fbc475102c23fcbf409567714365d7e8/main.PMC11872576.pdf"
CIREL22 = "https://pmc.ncbi.nlm.nih.gov/articles/PMC9604674"
FFCD = "https://pmc.ncbi.nlm.nih.gov/articles/PMC7435188"
T1 = "Intra-arterial Infusion of Irinotecan-loaded Drug-eluting Beads (DEBIRI) versus Intravenous Therapy (FOLFIRI) for Hepatic Metastases from Colorectal Cancer: Final Results of a Phase III Study"
T2 = "Randomized controlled trial of irinotecan drug-eluting beads with simultaneous FOLFOX and bevacizumab for patients with unresectable colorectal liver-limited metastasis"
T3 = "Transarterial chemoembolisation with irinotecan (irinotecan-TACE) as salvage or post-inductive therapy for colorectal cancer liver metastases: effectiveness results from the CIREL study"
T4 = "Safety, Feasibility and Technical Considerations from a Prospective, Observational Study-CIREL: Irinotecan-TACE for CRLM in 152 Patients"
T5 = "Intra-arterial hepatic beads loaded with irinotecan (DEBIRI) with mFOLFOX6 in unresectable liver metastases from colorectal cancer: a Phase 2 study"

kaart = {
    "status": "concept", "aangemaakt": DATUM, "bron": "verkenning",
    "nieuwe_taxonomie": {},
    "index": {"id": "crc-tace", "organ": "LIVER", "dis": ["CRC"], "tech": ["TACE"], "dot": "var(--grade-low)",
              "sub": {"nl": "chemo-embolisatie met irinotecan (DEBIRI) · leverbeperkt of leverdominant",
                      "en": "irinotecan chemoembolisation (DEBIRI) · liver-limited or liver-dominant"},
              "kw": {"nl": "tace chemo-embolisatie debiri irinotecan drug-eluting beads lifepearl colorectaal levermetastasen cirel salvage folfox folfiri",
                     "en": "tace chemoembolisation chemoembolization debiri irinotecan drug-eluting beads lifepearl colorectal liver metastases cirel salvage folfox folfiri"},
              "kort": {"nl": "TACE CRLM", "en": "TACE CRLM"}},
    "cards": {
        "nl": {
            "crumb": "Interventieoncologie · Lever",
            "title": "Chemo-embolisatie met irinotecan bij colorectale levermetastasen",
            "proc": "Behandeling: transarteriele chemo-embolisatie met irinotecan-beladen microsferen (DEBIRI, irinotecan-TACE)",
            "grade": "Bewijs: laag (twee kleine RCT's, een prospectief Europees register en fase 2-studies; geen fase 3-trial tegen de huidige systemische standaard)",
            "date": "Concept: 26 dec 2026 · v0.1",
            "bl": "Chemo-embolisatie met irinotecan (DEBIRI) is een arteriele leverbehandeling voor niet-resectabele, leverbeperkte of leverdominante colorectale levermetastasen, als salvage of naast systemische chemotherapie. Een kleine fase 3-trial gaf tegen FOLFIRI een mediane overleving van 22 versus 15 maanden (74 patienten).\n\nNaast FOLFOX met bevacizumab gaf DEBIRI in een RCT van 70 patienten meer respons na 2 maanden (78% versus 54%; p=0,02) en vaker downsizing naar resectie (35% versus 16%; p=0,05). Het Europese CIREL-register (152 patienten, 20 centra) beschrijft het gebruik in de praktijk.",
            "crit": [
                "<b>Niet-resectabele colorectale levermetastasen</b>, leverbeperkt of leverdominant, niet geschikt voor resectie of thermale ablatie.",
                "Als <b>salvage</b> na systemische lijnen, of na inductiechemotherapie als consolidatie (de twee indicaties in CIREL).",
                "Behouden leverfunctie en een open, toegankelijke arteriele aanvoer; bespreking in een MDO met de medisch oncoloog.",
                "Extrahepatische ziekte weegt mee: de overleving na een leverbehandeling hangt vooral af van de ziekte buiten de lever."],
            "results": [
                "DEBIRI tegen FOLFIRI (fase 3, 74 patienten, Fiorentini et al., Anticancer Research 2012): mediane overleving <b>22 versus 15 maanden</b> (95% BI 21 tot 23 versus 12 tot 18).",
                "FOLFOX met bevacizumab met of zonder DEBIRI (RCT, 70 patienten, Martin et al., Cancer 2015): respons na 2 maanden <b>78% versus 54%</b> (p=0,02), downsizing naar resectie <b>35% versus 16%</b> (p=0,05), mediane progressievrije overleving <b>15,3 versus 7,6 maanden</b>, graad 3 of 4 bijwerkingen <b>54% versus 46%</b>.",
                "CIREL (prospectief register, 152 patienten, 20 centra in 11 landen, Arnold et al., ESMO Open 2025): overleving per indicatie (salvage tegen consolidatie) nog niet in twee bronnen geverifieerd; zie open punten."],
            "lim": [
                "Beide RCT's zijn klein (74 en 70 patienten); de fase 3-trial vergeleek met FOLFIRI alleen, niet met de huidige combinaties met biologicals.",
                "In de RCT van Martin had de DEBIRI-arm bij aanvang vaker extrahepatische ziekte (56% versus 32%; p=0,02), wat de vergelijking kleurt.",
                "Geen gerandomiseerde vergelijking met radio-embolisatie, HAI-pomp of stereotactische radiotherapie.",
                "Microsferen en dosering verschillen tussen studies (DC Bead, LifePearl, grootte van de partikels), zodat resultaten niet zonder meer overdraagbaar zijn."],
            "alts": [
                ["Systemische chemotherapie", "Standaard bij niet-resectabele ziekte; DEBIRI komt erbij of erna, niet in plaats van."],
                ["Radio-embolisatie (TARE)", "Arteriele alternatief met meer gerandomiseerd bewijs, maar zonder overlevingswinst in fase 3-trials; zie crc-tare."],
                ["Resectie of thermale ablatie", "Eerste keus als de metastasen lokaal te behandelen zijn; zie crc-ablatie."],
                ["Hepatische arteriele infusie (HAI) met pomp", "Arteriele chemotherapie in gespecialiseerde centra; ander bewijs en andere logistiek."]],
            "guides": [],
            "core": [
                [T1, "Anticancer Research · 2012", AR,
                 "<b>Opzet:</b> multicentrische gerandomiseerde fase 3-trial bij 74 patienten met levermetastasen van colorectaal carcinoom: DEBIRI (36) tegen intraveneus FOLFIRI (38). <b>Resultaten:</b> mediane overleving 22 maanden (95% BI 21 tot 23) met DEBIRI tegen 15 maanden (95% BI 12 tot 18) met FOLFIRI. <b>Conclusie:</b> de auteurs vinden DEBIRI superieur voor overleving, progressievrije overleving en kwaliteit van leven. Kanttekening: kleine trial en een controle-arm zonder biologicals.",
                 201204, "Fiorentini et al.", {"d": "rct3", "n": 74, "mc": 1, "cmp": 1, "t": "C"}],
                [T2, "Cancer · 2015", MARTIN,
                 "<b>Opzet:</b> gerandomiseerde trial, intention-to-treat 70 patienten met niet-resectabele, leverbeperkte colorectale metastasen: mFOLFOX met bevacizumab met of zonder DEBIRI; primair eindpunt respons. <b>Resultaten:</b> respons na 2 maanden 78% versus 54% (p=0,02), downsizing naar resectie 35% versus 16% (p=0,05), mediane progressievrije overleving 15,3 versus 7,6 maanden; graad 3 of 4 bijwerkingen 54% versus 46%. <b>Conclusie:</b> veilig, met meer respons en langere progressievrije overleving. Kanttekening: de DEBIRI-arm had vaker extrahepatische ziekte (56% versus 32%; p=0,02).",
                 201510, "Martin et al.", {"d": "rct", "n": 70, "mc": 1, "cmp": 1, "t": "C"}]],
            "latest": [
                [T3, "ESMO Open · 2025", CIREL,
                 "<b>Opzet:</b> CIREL, prospectief observationeel register van CIRSE met 152 patienten uit 20 centra in 11 Europese landen, irinotecan-TACE als salvage of als consolidatie na inductiechemotherapie. <b>Resultaten:</b> overleving en progressievrije overleving per indicatie; getallen nog te bevestigen in het volledige artikel. <b>Conclusie:</b> de auteurs zien ruimte om irinotecan-TACE verder in systemische behandelpaden in te passen.",
                 202502, "Arnold et al.", {"d": "prosp", "n": 152, "mc": 1, "t": "C"}],
                [T4, "Journal of Clinical Medicine · 2022", CIREL22,
                 "<b>Opzet:</b> veiligheids- en techniekanalyse van het CIREL-register (152 patienten). <b>Resultaten:</b> bijwerkingen hingen samen met de leverbetrokkenheid, bilobaire ziekte en de grootte van de microsferen. <b>Conclusie:</b> LP-irinotecan-TACE werd goed verdragen, met een hoog aandeel voltooide behandelplannen.",
                 202210, "Helmberger et al.", {"d": "prosp", "n": 152, "mc": 1, "t": "C"}],
                [T5, "British Journal of Cancer · 2020", FFCD,
                 "<b>Opzet:</b> eenarmige multicentrische fase 2-studie (FFCD 1201) van DEBIRI met mFOLFOX6 als eerste lijn bij niet-resectabele levermetastasen, 58 patienten geincludeerd. <b>Resultaten:</b> nog te bevestigen in een tweede bron. <b>Conclusie:</b> eerstelijnscombinatie haalbaar; plaats naast systemische standaard onduidelijk.",
                 202006, "Pernot et al.", {"d": "prosp", "n": 58, "mc": 1, "t": "C"}]],
            "ongoing": [],
            "editorial": "Conceptpagina van de verkenningsronde, 26 dec 2026. Niet live; wacht op akkoord van Kenneth Hergaarden."},
        "en": {
            "crumb": "Interventional oncology · Liver",
            "title": "Irinotecan chemoembolisation for colorectal liver metastases",
            "proc": "Treatment: transarterial chemoembolisation with irinotecan-loaded microspheres (DEBIRI, irinotecan-TACE)",
            "grade": "Evidence: low (two small RCTs, a prospective European registry and phase 2 studies; no phase 3 trial against current systemic standard)",
            "date": "Draft: 26 Dec 2026 · v0.1",
            "bl": "Irinotecan chemoembolisation (DEBIRI) is an arterial liver treatment for unresectable, liver-limited or liver-dominant colorectal liver metastases, as salvage or alongside systemic chemotherapy. A small phase 3 trial gave a median survival of 22 versus 15 months against FOLFIRI (74 patients).\n\nAdded to FOLFOX with bevacizumab, DEBIRI gave more response at 2 months (78% versus 54%; p=0.02) and more downsizing to resection (35% versus 16%; p=0.05) in an RCT of 70 patients. The European CIREL registry (152 patients, 20 centres) describes real-world use.",
            "crit": [
                "<b>Unresectable colorectal liver metastases</b>, liver-limited or liver-dominant, not suitable for resection or thermal ablation.",
                "As <b>salvage</b> after systemic lines, or as consolidation after induction chemotherapy (the two indications in CIREL).",
                "Preserved liver function and patent, accessible arterial supply; discussion in an MDT with the medical oncologist.",
                "Extrahepatic disease matters: survival after a liver-directed treatment depends mainly on disease outside the liver."],
            "results": [
                "DEBIRI versus FOLFIRI (phase 3, 74 patients, Fiorentini et al., Anticancer Research 2012): median survival <b>22 versus 15 months</b> (95% CI 21 to 23 versus 12 to 18).",
                "FOLFOX with bevacizumab with or without DEBIRI (RCT, 70 patients, Martin et al., Cancer 2015): response at 2 months <b>78% versus 54%</b> (p=0.02), downsizing to resection <b>35% versus 16%</b> (p=0.05), median progression-free survival <b>15.3 versus 7.6 months</b>, grade 3 or 4 adverse events <b>54% versus 46%</b>.",
                "CIREL (prospective registry, 152 patients, 20 centres in 11 countries, Arnold et al., ESMO Open 2025): survival by indication (salvage versus consolidation) not yet verified in two sources; see open points."],
            "lim": [
                "Both RCTs are small (74 and 70 patients); the phase 3 trial compared with FOLFIRI alone, not with current combinations with biologicals.",
                "In the Martin RCT the DEBIRI arm more often had extrahepatic disease at baseline (56% versus 32%; p=0.02), which colours the comparison.",
                "No randomised comparison with radioembolisation, HAI pump or stereotactic radiotherapy.",
                "Microspheres and dosing differ between studies (DC Bead, LifePearl, particle size), so results do not transfer automatically."],
            "alts": [
                ["Systemic chemotherapy", "Standard in unresectable disease; DEBIRI is added to it or follows it, not a replacement."],
                ["Radioembolisation (TARE)", "Arterial alternative with more randomised evidence, but without survival benefit in phase 3 trials; see crc-tare."],
                ["Resection or thermal ablation", "First choice when metastases are locally treatable; see crc-ablatie."],
                ["Hepatic arterial infusion (HAI) pump", "Arterial chemotherapy in specialised centres; different evidence and logistics."]],
            "guides": [],
            "core": [
                [T1, "Anticancer Research · 2012", AR,
                 "<b>Design:</b> multicentre randomised phase 3 trial in 74 patients with colorectal liver metastases: DEBIRI (36) versus intravenous FOLFIRI (38). <b>Results:</b> median survival 22 months (95% CI 21 to 23) with DEBIRI versus 15 months (95% CI 12 to 18) with FOLFIRI. <b>Conclusion:</b> the authors find DEBIRI superior for survival, progression-free survival and quality of life. Caveat: small trial and a control arm without biologicals.",
                 201204, "Fiorentini et al.", {"d": "rct3", "n": 74, "mc": 1, "cmp": 1, "t": "C"}],
                [T2, "Cancer · 2015", MARTIN,
                 "<b>Design:</b> randomised trial, intention-to-treat 70 patients with unresectable, liver-limited colorectal metastases: mFOLFOX with bevacizumab with or without DEBIRI; primary endpoint response. <b>Results:</b> response at 2 months 78% versus 54% (p=0.02), downsizing to resection 35% versus 16% (p=0.05), median progression-free survival 15.3 versus 7.6 months; grade 3 or 4 adverse events 54% versus 46%. <b>Conclusion:</b> safe, with more response and longer progression-free survival. Caveat: the DEBIRI arm more often had extrahepatic disease (56% versus 32%; p=0.02).",
                 201510, "Martin et al.", {"d": "rct", "n": 70, "mc": 1, "cmp": 1, "t": "C"}]],
            "latest": [
                [T3, "ESMO Open · 2025", CIREL,
                 "<b>Design:</b> CIREL, prospective observational CIRSE registry of 152 patients from 20 centres in 11 European countries, irinotecan-TACE as salvage or as consolidation after induction chemotherapy. <b>Results:</b> survival and progression-free survival by indication; figures still to be confirmed in the full article. <b>Conclusion:</b> the authors see room to integrate irinotecan-TACE further into systemic treatment pathways.",
                 202502, "Arnold et al.", {"d": "prosp", "n": 152, "mc": 1, "t": "C"}],
                [T4, "Journal of Clinical Medicine · 2022", CIREL22,
                 "<b>Design:</b> safety and technical analysis of the CIREL registry (152 patients). <b>Results:</b> adverse events were associated with liver involvement, bilobar disease and microsphere size. <b>Conclusion:</b> LP-irinotecan TACE was well tolerated, with a high proportion of completed treatment plans.",
                 202210, "Helmberger et al.", {"d": "prosp", "n": 152, "mc": 1, "t": "C"}],
                [T5, "British Journal of Cancer · 2020", FFCD,
                 "<b>Design:</b> single-arm multicentre phase 2 study (FFCD 1201) of DEBIRI with mFOLFOX6 as first line in unresectable liver metastases, 58 patients included. <b>Results:</b> to be confirmed in a second source. <b>Conclusion:</b> first-line combination feasible; place next to systemic standard unclear.",
                 202006, "Pernot et al.", {"d": "prosp", "n": 58, "mc": 1, "t": "C"}]],
            "ongoing": [],
            "editorial": "Draft page from the exploration round, 26 Dec 2026. Not live; awaiting approval by Kenneth Hergaarden."}},
    "pos": {
        "nl": {"g": "Plaats in de Nederlandse richtlijn, ESMO en de CIRSE Standards of Practice (2021) nog na te lezen voordat de pagina live gaat.",
               "l": "Niet-resectabele, leverbeperkte of leverdominante colorectale levermetastasen, als salvage of als consolidatie na inductiechemotherapie.",
               "v": "Tegen FOLFIRI: mediane overleving 22 versus 15 maanden (fase 3, 74 patienten). Naast FOLFOX met bevacizumab: respons 78% versus 54% (p=0,02) en downsizing naar resectie 35% versus 16% (p=0,05) bij 70 patienten."},
        "en": {"g": "Position in the Dutch guideline, ESMO and the CIRSE Standards of Practice (2021) still to be checked before the page goes live.",
               "l": "Unresectable, liver-limited or liver-dominant colorectal liver metastases, as salvage or as consolidation after induction chemotherapy.",
               "v": "Versus FOLFIRI: median survival 22 versus 15 months (phase 3, 74 patients). Added to FOLFOX with bevacizumab: response 78% versus 54% (p=0.02) and downsizing to resection 35% versus 16% (p=0.05) in 70 patients."}},
    "open_punten": [
        "p-waarden van de fase 3-trial van Fiorentini (overleving, progressievrije overleving) en de erratum van november 2013 (ar.iiarjournals.org/content/33/11/5211.1) nalezen; nu alleen de medianen met BI opgenomen, die letterlijk op de artikelpagina staan.",
        "CIREL (ESMO Open 2025): mediane overleving en progressievrije overleving per indicatie bevestigen in het volledige artikel; de Terumo-samenvatting gaf andere getallen dan de PDF-samenvatting.",
        "FFCD 1201 (British Journal of Cancer 2020): primair eindpunt (9-maands progressievrije overleving) en responspercentage in een tweede bron bevestigen.",
        "Richtlijnen: Nederlandse richtlijn colorectaal carcinoom, ESMO mCRC en CIRSE Standards of Practice on Hepatic TACE (Lucatelli et al., CVIR 2021) op hun standpunt over irinotecan-TACE nalezen; guides is nu leeg.",
        "URL van Martin et al. vervangen door https://doi.org/10.1002/cncr.29534 na controle.",
        "Lopende trials zoeken (ClinicalTrials.gov) en in ongoing en verwacht.json zetten.",
        "Beslissen of DSM-TACE en cTACE bij colorectale metastasen (o.a. RCT Eur Radiol 2021, 31 patienten) op deze pagina horen."]}
os.makedirs(P("pipeline/conceptkaarten"), exist_ok=True)
save("pipeline/conceptkaarten/crc-tace.json", kaart)

# 4. gezien.json -------------------------------------------------------------------
gz = load("pipeline/gezien.json")
bydoi = {(x.get("doi") or "").lower(): x for x in gz if x.get("doi")}
bypmid = {x.get("pmid"): x for x in gz if x.get("pmid") and not x.get("doi")}
items = [
    {"pmid": "22493375", "doi": None, "titel": T1},
    {"doi": "10.1002/cncr.29534", "titel": T2},
    {"doi": "10.1016/j.esmoop.2025.104292", "titel": T3},
    {"doi": "10.3390/jcm11206178", "titel": T4},
    {"doi": "10.1038/s41416-020-0917-4", "titel": T5},
]
for it in items:
    rec = {"titel": it["titel"], "datum": DATUM, "kaart": None, "besluit": "nieuwe_kaart",
           "reden": "geen kaart: bewijs voor conceptpagina crc-tace (DEBIRI), niet live", "bron": "eigen"}
    if it.get("doi"):
        rec["doi"] = it["doi"]
        old = bydoi.get(it["doi"].lower())
    else:
        rec["pmid"] = it["pmid"]
        old = bypmid.get(it["pmid"])
    if old is not None:
        old.update(rec)
    else:
        gz.append(rec)
save("pipeline/gezien.json", gz)

# 5. status.json ---------------------------------------------------------------------
s = load("pipeline/status.json")
s.setdefault("rondes", {})["verkenning"] = {
    "datum": DATUM, "geslaagd": True, "venster_van": "2025-12-26", "venster_tot": DATUM,
    "bekeken": 145,
    "opgenomen": 0, "tekstwijzigingen": 0,
    "laatste_kaarten": ["desmoid-cryo", "hcc-ablatie", "histotripsie", "hcc-tace", "haic-hcc", "hcc-tare"],
    "nieuwe_tijdschriften": ["La radiologia medica", "Clinical Radiology", "Japanese Journal of Radiology"],
    "conceptkaarten": ["crc-tace"],
    "toelichting": "Sneeuwbal voor desmoid-cryo, hcc-ablatie, histotripsie, hcc-tace, haic-hcc en hcc-tare: alle kandidaten passen bij bestaande kaarten. Drie bladen toegevoegd aan groep B en de PubMed-zoekvraag aangevuld met vijf IR-termen. Vijf nieuwe weesclusters beoordeeld (alle afgewezen), splitsingssignalen ongewijzigd. Conceptpagina crc-tace (DEBIRI bij colorectale levermetastasen) geschreven, niet live; CIREL-overlevingscijfers niet in twee bronnen te bevestigen en weggelaten. Interventional Radiology (JSIR) niet opgenomen: DOAJ-status niet te controleren (DOAJ en OpenAlex vanuit de sessie geblokkeerd). Geen trialregister doorzocht."}
save("pipeline/status.json", s)
print("klaar")
