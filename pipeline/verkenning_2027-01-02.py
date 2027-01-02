#!/usr/bin/env python3
"""Verkenningsronde 2027-01-02. Herhaalbaar: elke stap is idempotent."""
import json, os

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(R, *a)
DATUM = "2027-01-02"


def load(p):
    with open(P(p), encoding="utf-8") as f:
        return json.load(f)


def save(p, d):
    with open(P(p), "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")


# 1. Nieuwe tijdschriften (groep B) ------------------------------------------
NIEUW_BLAD = [
    {"issn": "2211-5684", "naam": "Diagnostic and Interventional Imaging", "toegevoegd": DATUM,
     "reden": "Verkenning: 10 IR-oncologieartikelen in het archief van 2025 en 2026 (7 in 2026) en 24 keer in de sneeuwbal; al als feed opgehaald maar ontbrak in bronnen.json, waardoor de Crossref-route en de groepsindeling ontbraken. Tijdschrift van de Societe Francaise de Radiologie (Elsevier)."},
    {"issn": "1557-900X", "naam": "Journal of Endourology", "toegevoegd": DATUM,
     "reden": "Verkenning: 21 IR-oncologieartikelen in het archief van 2025 en 2026 (6 in 2026) en 31 keer in de sneeuwbal, vooral percutane en laparoscopische ablatie van niertumoren en focale therapie van de prostaat (Mary Ann Liebert, abonnementsblad)."},
    {"issn": "1386-6346", "naam": "Hepatology Research", "toegevoegd": DATUM,
     "reden": "Verkenning: 18 IR-oncologieartikelen in het archief van 2025 en 2026 (9 in 2026) en 28 keer in de sneeuwbal, vooral Japanse studies naar TACE, RFA en MWA bij HCC; tijdschrift van de Japan Society of Hepatology (Wiley)."},
]
b = load("pipeline/bronnen.json")
have = {j.get("issn") for g in ("groep_a", "groep_b", "mega") for j in b.get(g, [])}
for j in NIEUW_BLAD:
    if j["issn"] not in have:
        b["groep_b"].append(j)
save("pipeline/bronnen.json", b)

gp = P("pipeline/rondes/gemeenschappelijk.md")
g = open(gp, encoding="utf-8").read()
regels = {
    "2211-5684": "    2211-5684 Diagnostic and Interventional Imaging (groep B, 2027-01-02): Franse IR-oncologie; werd al als feed opgehaald maar stond niet in de bronnenlijst.",
    "1557-900X": "    1557-900X Journal of Endourology (groep B, 2027-01-02): ablatie van niertumoren en focale therapie van de prostaat uit de urologie.",
    "1386-6346": "    1386-6346 Hepatology Research (groep B, 2027-01-02): Japanse studies naar TACE en thermische ablatie bij HCC.",
}
anker = "    0098-7484 JAMA en 2574-3805 JAMA Network Open"
pos = g.index(anker)
eind = g.index("\n", pos)
nieuw = "".join("\n" + r for k, r in regels.items() if k not in g)
if nieuw:
    g = g[:eind] + nieuw + g[eind:]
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


def herbekeken(onderwerp, extra, **velden):
    for x in v:
        if x.get("onderwerp") == onderwerp:
            x["bijgewerkt"] = DATUM
            x.update(velden)
            if extra not in x.get("toelichting", ""):
                x["toelichting"] = (x.get("toelichting", "") + " " + extra).strip()


herbekeken(
    "Thermale ablatie (RFA, MWA) van vroeg mammacarcinoom naast cryoablatie",
    "2027-01-02: nu wel gerandomiseerd bewijs, maar het pleit voor cryoablatie. De Nederlandse THERMAC-trial "
    "(gerandomiseerd fase 2, pick-the-winner, RFA, MWA of cryoablatie gevolgd door resectie, 41 patienten) stopte de "
    "RFA-arm na 5 inclusies op een stopregel; volledige ablatie 72% na MWA en 94% na cryoablatie; alleen cryoablatie "
    "haalde de drempels en gaat naar fase 3 (congresabstract Miami Breast Cancer Conference 2025; volledige publicatie "
    "Radiology 2025, doi 10.1148/radiol.243386, nog zonder abstract in de bestanden). Een meta-analyse (Clin Breast "
    "Cancer 2021) vond bij 1266 patienten 86% volledige ablatie, het hoogst na RFA (92%). Getallen komen uit een "
    "enkele opgehaalde bron en zijn niet in een tweede bron bevestigd. Oordeel: geen eigen pagina; wel voorstel aan "
    "Kenneth om bc-cryo te verbreden tot percutane ablatie van vroeg mammacarcinoom met een alinea over de keuze van "
    "de techniek, en THERMAC (Radiology 2025 en de cosmetische uitkomsten in EJSO 2025, doi 10.1016/j.ejso.2025.110305) "
    "op bc-cryo te zetten via de kaartronde.",
    status="kandidaat",
    bewijs=[
        {"titel": "Percutaneous Thermal Ablation for Early-Stage Breast Cancer: An Open-Label, Randomized, Phase II Trial to Select the Preferred Technique for Evaluating Thermal Ablation as a Surgical Alternative", "doi": "10.1148/radiol.243386", "opzet": "rct", "n": 41},
        {"titel": "Cosmetic outcome and patient satisfaction following percutaneous thermal ablation of early-stage breast cancer; results of an open label randomized phase 2 trial", "doi": "10.1016/j.ejso.2025.110305", "opzet": "rct", "n": 41},
        {"titel": "Thermal Ablation as an Alternative for Surgical Resection of Small (≤ 2 cm) Breast Cancers: A Meta-Analysis", "doi": "10.1016/j.clbc.2021.03.004", "opzet": "meta", "n": 1266},
        {"titel": "Radiofrequency Ablation for Early Stage Breast Cancer as a Potential Alternative to Partial Mastectomy: 5-Year Results from the Multiple-Center, Single-Arm, Phase 3 RAFAELO Study (NCCH1409).", "doi": "10.1245/s10434-026-19220-0", "opzet": "eenarmig fase 3, abstract niet gelezen", "n": 370},
    ],
)

for naam, status, reden in [
    ("Weescluster EMBO lever (HCC)", "afgewezen",
     "Voorbeelden zijn TACE-varianten, prognostische scores en transarteriele embolisatie bij geruptureerd HCC gevolgd door gefaseerde resectie; gedekt door hcc-tace en tumorbloeding."),
    ("Weescluster ABL levermetastasen (niet colorectaal, niet mamma)", "signaal",
     "330 publicaties, 36 RCT of meta-analyse; vooral systematische reviews van ablatie of resectie bij levermetastasen van neuro-endocriene tumoren en maagcarcinoom, en MWA tegen RFA bij levermetastasen in het algemeen. Geen zelf geverifieerde vergelijkende studie per ziektebeeld; eerst overwegen als alinea op net-embolisatie (ablatie van NET-levermetastasen). Opnieuw bekijken."),
    ("Weescluster BRACHY prostaat", "afgewezen",
     "Brachytherapie van de prostaat is radiotherapie; focale HIFU en cryo in dit cluster horen bij prostaat-ablatie (live)."),
    ("Weescluster ABL en LITT hersenen", "signaal",
     "Laser interstitiele thermotherapie bij hersenmetastasen en glioblastoom: meerdere meta-analyses (2024 tot 2026), maar neurochirurgisch uitgevoerd. Valt onder dezelfde scopevraag als meningeoomembolisatie: is neuro-IR in scope? Ter beslissing aan Kenneth."),
    ("Weescluster EMBO gynaecologisch", "afgewezen",
     "Vooral uterusarterie-embolisatie bij myomen (benigne) en Chinese intra-arteriele chemo-embolisatie bij cervixcarcinoom zonder zelf geverifieerde RCT; buiten de oncologische focus."),
    ("Weescluster BIOP mamma", "afgewezen",
     "Borstdiagnostiek (MRI, screening, excisiesystemen) en okselchirurgie; hoort bij mammaradiologie, niet bij IR-oncologie. Beeldgeleide biopsie in het algemeen staat op biopsie."),
]:
    zet({"onderwerp": naam, "status": status, "type": "wees", "bewijs": [],
         "bijgewerkt": DATUM, "toelichting": reden})

for x in v:
    if x.get("type") in ("splitsing", "opkomend") and x.get("onderwerp", "").startswith("Splitsingssignaal"):
        if any(k in x["onderwerp"] for k in ("net-embolisatie", "hcc-tace", "cca-arterieel", "cca-biliair", "bc-lever")):
            x["bijgewerkt"] = DATUM
            if DATUM not in x.get("toelichting", ""):
                x["toelichting"] += " 2027-01-02 opnieuw bekeken in splitsing.json: aantallen gelijk aan vorige week, oordeel ongewijzigd."
        if any(k in x["onderwerp"] for k in ("pve: radiation lobectomy", "hcc-tare: blande")):
            x["bijgewerkt"] = DATUM
            if DATUM not in x.get("toelichting", ""):
                x["toelichting"] += " 2027-01-02: staat niet meer als signaal in splitsing.json."
herbekeken("EUS-geleide RFA van pancreastumoren (NET, insulinoom)",
           "2027-01-02: wezen.json niet ververst sinds 2026-12-18; geen nieuw bewijs, blijft signaal.")
save("pipeline/verkenning.json", v)

# 3. gezien.json -----------------------------------------------------------------
gz = load("pipeline/gezien.json")
have = {(x.get("doi") or "").lower() for x in gz}
for item in [
    {"doi": "10.1016/s1499-3872(13)60066-1", "titel": "Endobiliary radiofrequency ablation for malignant biliary obstruction",
     "datum": DATUM, "kaart": "cca-biliair", "besluit": "afgewezen",
     "reden": "zwak bewijs: narratieve review uit 2013; cca-biliair dekt endobiliaire RFA al met primaire studies", "bron": "kandidaten"},
]:
    if item["doi"] not in have:
        gz.append(item)
save("pipeline/gezien.json", gz)

# 4. status.json -----------------------------------------------------------------
st = load("pipeline/status.json")
st["rondes"]["verkenning"] = {
    "datum": DATUM, "geslaagd": True, "venster_van": "2026-01-02", "venster_tot": DATUM,
    "bekeken": 83, "opgenomen": 0, "tekstwijzigingen": 0,
    "laatste_kaarten": ["pve", "cca-ablatie", "cca-arterieel", "cca-biliair", "bc-cryo", "adrenal-ablatie"],
    "nieuwe_tijdschriften": ["Diagnostic and Interventional Imaging", "Journal of Endourology", "Hepatology Research"],
    "conceptkaarten": [],
    "toelichting": "Sneeuwbal voor pve, cca-ablatie, cca-arterieel, cca-biliair, bc-cryo en adrenal-ablatie: 83 kandidaten, op een na al beoordeeld; de ene (narratieve review endobiliaire RFA 2013) afgewezen. Drie bladen aan groep B toegevoegd. Zes weesclusters beoordeeld (vier afgewezen, twee signaal). Thermische ablatie van mammacarcinoom naar kandidaat, maar het nieuwe gerandomiseerde bewijs (THERMAC) selecteert cryoablatie; voorstel tot verbreding van bc-cryo in plaats van een eigen pagina, dus geen conceptkaart. Korean Journal of Radiology en Interventional Radiology (JSIR) niet opgenomen: DOAJ-status niet te controleren (doaj.org geweigerd). signalen.json niet ververst (2026-12-26), wezen.json en zoekvraag-advies.json sinds 2026-12-18 ongewijzigd. Trialregisters en congresprogramma's niet doorzocht.",
}
save("pipeline/status.json", st)
print("klaar")
