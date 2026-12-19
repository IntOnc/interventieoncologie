#!/usr/bin/env python3
"""Inhaalslag paginamodel, ect-wervel (19-12-2026). Herdraaibaar: zet de velden absoluut.

Bronnen: abstract Deschamps et al., Eur J Cancer 2023 (data/archief/screening/2023.json,
doi 10.1016/j.ejca.2023.03.012, retrospectief!), volledige tekst EJC en Br J Radiol 2025
(gelezen), abstracts Bianchi 2016, Campanacci 2021, Cevolani 2023, Deschamps Eur Radiol Exp 2025
(data/bronnen/abstracts.json), Bocchi J Clin Med 2023 en Angelini Diagnostics 2024 (artikelpagina),
ESOPE-SOP 2018 (volledige tekst, iris.unito.it).
"""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CID = "ect-wervel"
DATUM = "2026-12-19"

EJC = "https://www.ejcancer.com/article/S0959-8049(23)00148-X/fulltext"
BJR = "https://academic.oup.com/bjr/article/98/1170/828/7997703"
ERE = "https://link.springer.com/article/10.1186/s41747-025-00607-9"
ESOPE = "https://www.tandfonline.com/doi/full/10.1080/0284186X.2018.1454602"

T = {
 "nl": {
  "date": "Herzien: 19 dec 2026 · v2.0",
  "naam_kort": "ECT van de wervel",
  "grade": "Bewijs: voor de wervelkolom één retrospectieve serie van 40 patiënten uit één centrum en enkele casussen; voor botmetastasen elders een multicentrische prospectieve studie en een systematische review. Geen vergelijkende of gerandomiseerde studies.",
  "bl": "Elektrochemotherapie (ECT) is een redmiddel bij epidurale ruggenmergcompressie door wervelmetastasen die na bestraling progressief blijft.\n\nDe grootste serie is retrospectief, bij 40 eerder bestraalde patiënten zonder effectieve systemische behandeling. Daarin was de objectieve respons op MRI 77% na 1 maand en daalde de mediane pijnscore van 7,0 naar 1,0 (Deschamps et al., Eur J Cancer 2023). Daar staat paraplegie bij 7,5% tegenover. Het bewijs komt uit één centrum en enkele casussen, zonder vergelijkende studie.",
  "crit": [
   "Epidurale compressie (MESCC) die na bestraling progressief blijft of opnieuw pijn geeft, zonder effectieve systemische behandeling (Deschamps et al., Eur J Cancer 2023).",
   "Herbestraling niet meer mogelijk, onder meer door de cumulatieve dosis op het ruggenmerg, en chirurgie niet geschikt (Deschamps et al., Br J Radiol 2025).",
   "Elektroden via de pedikels te plaatsen onder CT-geleide; deze toegang bleek in een diermodel veilig voor het ruggenmerg (Deschamps et al., Eur Radiol Exp 2025)."
  ],
  "lim": [
   "Instabiliteit of snel progressieve uitval: directe chirurgische decompressie en stabilisatie.",
   "Herbestraling of stereotactische radiotherapie nog mogelijk: die gaat voor.",
   "Technisch veeleisend door de nabijheid van het ruggenmerg; ervaring in slechts enkele Europese centra."
  ],
  "results": [
   "<b>Respons op MRI</b>: objectieve respons <b>77%</b> na 1 maand (46% compleet; 35 patiënten) en <b>66,5%</b> na 3 maanden (21 patiënten), progressie bij 9,5% (Deschamps et al., Eur J Cancer 2023).",
   "<b>Pijn</b>: mediane NRS van <b>7,0 naar 1,0</b> na 1 maand en van 6,0 naar 2,0 na 3 maanden, beide p<0,001 (Deschamps et al., Eur J Cancer 2023).",
   "<b>Neurologie</b>: verbetering bij <b>55%</b> na 1 maand en <b>57%</b> na 3 maanden; achteruitgang bij 8% en 9,5% (Deschamps et al., Eur J Cancer 2023).",
   "<b>Veiligheid</b>: paraplegie bij <b>7,5%</b> (3 van 40: 1 acuut, 2 subacuut), langdurige radiculaire hypesthesie bij 10% en voorbijgaande radiculaire pijn bij 25%; geen procedure-gebonden overlijden gemeld (Deschamps et al., Eur J Cancer 2023).",
   "<b>Botmetastasen elders</b>: objectieve respons <b>40,4%</b> en stabiele ziekte 50,6% in een multicentrische prospectieve studie (102 patiënten; Campanacci et al., Eur J Surg Oncol 2021); in een systematische review van 8 studies daalde de VAS van 6,9 naar 2,7 (246 patiënten; Bocchi et al., J Clin Med 2023)."
  ],
  "alts": [
   ["Herbestraling / SBRT", "Eerste overweging bij progressie na conventionele radiotherapie, als de tolerantiedosis van het ruggenmerg dat toelaat."],
   ["Chirurgische decompressie en stabilisatie", "Standaard bij instabiliteit of snel progressieve uitval; een grotere ingreep."],
   ["Separation surgery gevolgd door SBRT", "Gecombineerde aanpak bij epidurale ziekte als opereren mogelijk is."],
   ["Percutane ablatie ± cementoplastie", "Bij pijn en botdestructie zonder ernstige epidurale component; zie de aparte pagina."],
   ["Cementaugmentatie", "Bij mechanische pijn door een pathologische inzakkingsfractuur; zie de aparte pagina."]
  ],
  "gl_kort": {
   ESOPE: "Geldt alleen voor huidtumoren en huidmetastasen; diepgelegen tumoren vallen uitdrukkelijk buiten deze standaard, dus ook de wervelkolom. Legt het bleomycineprotocol, de verdoving (lokaal of algeheel) en herbehandeling bij onvoldoende effect vast."
  },
  "sterk": {
   "punten": [
    "<b>Behandelbaar als bestraling niet meer helpt</b>: alle 40 patiënten in de grootste serie hadden een eerder bestraalde compressie en geen effectieve systemische behandeling meer (Deschamps et al., Eur J Cancer 2023).",
    "<b>Percutaan, zonder open operatie</b>: de elektroden gaan via de pedikels onder CT-geleide, zonder laminectomie; in een diermodel bleef het ruggenmerg daarbij zonder blijvende schade (Deschamps et al., Eur Radiol Exp 2025).",
    "<b class=\"kant\">Kanttekening</b>: de ingreep gebeurt onder algehele anesthesie (Deschamps et al., Br J Radiol 2025) en kan het ruggenmerg beschadigen: paraplegie bij 3 van 40 patiënten (Deschamps et al., Eur J Cancer 2023)."
   ],
   "kort": [
    ["Ook na bestraling", "40 van 40 patiënten eerder bestraald, zonder systemische optie"],
    ["Percutaan", "elektroden via de pedikels, zonder laminectomie"]
   ]
  },
  "res_groepen": [
   {"id": "mescc", "titel": "Epidurale compressie na bestraling", "vgl_sam": {}, "regels": [
    {"m": "Objectieve respons op MRI na 1 maand", "g": "77%", "b": "46% compleet; 35 patiënten (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Objectieve respons na 3 maanden", "g": "66,5%", "b": "28,5% compleet, progressie 9,5%; 21 patiënten (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Mediane pijnscore (NRS) na 1 maand", "g": "7,0 → 1,0", "b": "p<0,001; na 3 maanden 6,0 → 2,0 (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Neurologische verbetering na 3 maanden", "g": "57%", "b": "Duidelijk 38%, matig 19%, achteruitgang 9,5%; na 1 maand 55% (Deschamps et al., Eur J Cancer 2023)"}
   ]},
   {"id": "bot", "titel": "Botmetastasen elders", "vgl_sam": {}, "regels": [
    {"m": "Objectieve respons", "g": "40,4%", "b": "Stabiele ziekte 50,6%; 102 patiënten in 11 centra, prospectief (Campanacci et al., Eur J Surg Oncol 2021)"},
    {"m": "Pijnscore (VAS)", "g": "6,9 → 2,7", "b": "Systematische review, 8 studies, 246 patiënten (Bocchi et al., J Clin Med 2023)"},
    {"m": "Pijn minstens gehalveerd", "g": "20 van 24", "b": "Fase II, 29 patiënten (Bianchi et al., World J Surg 2016)"},
    {"m": "Pijnverlichting met ECT en penfixatie", "g": "23 van 29", "b": "Lange pijpbeenderen (Cevolani et al., J Surg Oncol 2023)"}
   ]},
   {"id": "alg", "titel": "Veiligheid en techniek", "vgl_sam": {}, "regels": [
    {"m": "Paraplegie", "g": "3 van 40", "b": "1 acuut, 2 subacuut (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Voorbijgaande radiculaire pijn", "g": "25%", "b": "Langdurige hypesthesie bij 10% (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Open benadering met laminectomie: wondcomplicatie met heroperatie", "g": "1 van 3", "b": "Casusserie (Angelini et al., Diagnostics 2024)"},
    {"m": "Diermodel: tijdelijk verlies van motorische potentialen", "g": "5 van 6", "b": "Telkens binnen 30 minuten hersteld, geen blijvende schade (Deschamps et al., Eur Radiol Exp 2025)"}
   ]}
  ],
  "res_noot": "Het bewijs voor de wervelkolom komt uit één retrospectieve serie in één centrum met korte follow-up (mediaan 5,1 maanden); vergelijkende studies tegenover herbestraling of chirurgie ontbreken.",
  "pos": {"g": "Geen richtlijn noemt ECT van de wervelkolom; de ESOPE-standaard geldt alleen voor huidtumoren. Een redmiddel na falende radiotherapie, in ervaren centra.", "l": "", "v": ""}
 },
 "en": {
  "date": "Reviewed: 19 Dec 2026 · v2.0",
  "naam_kort": "Spinal ECT",
  "grade": "Evidence: for the spine one retrospective single-centre series of 40 patients and a few case reports; for bone metastases elsewhere a multicentre prospective study and a systematic review. No comparative or randomised studies.",
  "bl": "Electrochemotherapy (ECT) is a salvage treatment for epidural spinal cord compression from vertebral metastases that keeps progressing after radiotherapy.\n\nThe largest series is retrospective, in 40 previously irradiated patients without effective systemic treatment. In it, the objective response on MRI was 77% at 1 month and the median pain score fell from 7.0 to 1.0 (Deschamps et al., Eur J Cancer 2023). Against that stands paraplegia in 7.5%. The evidence comes from one centre and a few case reports, without a comparative study.",
  "crit": [
   "Epidural compression (MESCC) that progresses or causes recurrent pain after radiotherapy, without effective systemic treatment (Deschamps et al., Eur J Cancer 2023).",
   "Re-irradiation no longer possible, partly because of the cumulative spinal cord dose, and surgery not suitable (Deschamps et al., Br J Radiol 2025).",
   "Electrodes can be placed through the pedicles under CT guidance; this access proved safe for the spinal cord in an animal model (Deschamps et al., Eur Radiol Exp 2025)."
  ],
  "lim": [
   "Instability or rapidly progressive deficit: immediate surgical decompression and stabilisation.",
   "Re-irradiation or stereotactic radiotherapy still possible: that comes first.",
   "Technically demanding because of the proximity of the spinal cord; experience in only a few European centres."
  ],
  "results": [
   "<b>Response on MRI</b>: objective response <b>77%</b> at 1 month (46% complete; 35 patients) and <b>66.5%</b> at 3 months (21 patients), progression in 9.5% (Deschamps et al., Eur J Cancer 2023).",
   "<b>Pain</b>: median NRS from <b>7.0 to 1.0</b> at 1 month and from 6.0 to 2.0 at 3 months, both p<0.001 (Deschamps et al., Eur J Cancer 2023).",
   "<b>Neurology</b>: improvement in <b>55%</b> at 1 month and <b>57%</b> at 3 months; deterioration in 8% and 9.5% (Deschamps et al., Eur J Cancer 2023).",
   "<b>Safety</b>: paraplegia in <b>7.5%</b> (3 of 40: 1 acute, 2 subacute), prolonged radicular hypoesthesia in 10% and transient radicular pain in 25%; no procedure-related death reported (Deschamps et al., Eur J Cancer 2023).",
   "<b>Bone metastases elsewhere</b>: objective response <b>40.4%</b> and stable disease 50.6% in a multicentre prospective study (102 patients; Campanacci et al., Eur J Surg Oncol 2021); in a systematic review of 8 studies VAS fell from 6.9 to 2.7 (246 patients; Bocchi et al., J Clin Med 2023)."
  ],
  "alts": [
   ["Re-irradiation / SBRT", "First consideration on progression after conventional radiotherapy, if spinal cord tolerance dose allows."],
   ["Surgical decompression and stabilisation", "Standard for instability or rapidly progressive deficit; a larger procedure."],
   ["Separation surgery followed by SBRT", "Combined approach for epidural disease when surgery is possible."],
   ["Percutaneous ablation ± cementoplasty", "For pain and bone destruction without severe epidural component; see the separate page."],
   ["Cement augmentation", "For mechanical pain from a pathological compression fracture; see the separate page."]
  ],
  "gl_kort": {
   ESOPE: "Applies only to cutaneous tumours and skin metastases; deep-seated tumours are explicitly outside this standard, and so is the spine. Sets out the bleomycin protocol, anaesthesia (local or general) and retreatment when the effect is insufficient."
  },
  "sterk": {
   "punten": [
    "<b>Treatable when radiotherapy no longer helps</b>: all 40 patients in the largest series had previously irradiated compression and no effective systemic treatment left (Deschamps et al., Eur J Cancer 2023).",
    "<b>Percutaneous, without open surgery</b>: the electrodes are placed through the pedicles under CT guidance, without laminectomy; in an animal model the spinal cord showed no lasting damage (Deschamps et al., Eur Radiol Exp 2025).",
    "<b class=\"kant\">Caveat</b>: the procedure is performed under general anaesthesia (Deschamps et al., Br J Radiol 2025) and can damage the spinal cord: paraplegia in 3 of 40 patients (Deschamps et al., Eur J Cancer 2023)."
   ],
   "kort": [
    ["Also after radiotherapy", "40 of 40 patients previously irradiated, with no systemic option"],
    ["Percutaneous", "electrodes through the pedicles, without laminectomy"]
   ]
  },
  "res_groepen": [
   {"id": "mescc", "titel": "Epidural compression after radiotherapy", "vgl_sam": {}, "regels": [
    {"m": "Objective response on MRI at 1 month", "g": "77%", "b": "46% complete; 35 patients (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Objective response at 3 months", "g": "66.5%", "b": "28.5% complete, progression 9.5%; 21 patients (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Median pain score (NRS) at 1 month", "g": "7.0 → 1.0", "b": "p<0.001; at 3 months 6.0 → 2.0 (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Neurological improvement at 3 months", "g": "57%", "b": "Marked 38%, moderate 19%, deterioration 9.5%; at 1 month 55% (Deschamps et al., Eur J Cancer 2023)"}
   ]},
   {"id": "bot", "titel": "Bone metastases elsewhere", "vgl_sam": {}, "regels": [
    {"m": "Objective response", "g": "40.4%", "b": "Stable disease 50.6%; 102 patients in 11 centres, prospective (Campanacci et al., Eur J Surg Oncol 2021)"},
    {"m": "Pain score (VAS)", "g": "6.9 → 2.7", "b": "Systematic review, 8 studies, 246 patients (Bocchi et al., J Clin Med 2023)"},
    {"m": "Pain at least halved", "g": "20 of 24", "b": "Phase II, 29 patients (Bianchi et al., World J Surg 2016)"},
    {"m": "Pain relief with ECT and nail fixation", "g": "23 of 29", "b": "Long bones (Cevolani et al., J Surg Oncol 2023)"}
   ]},
   {"id": "alg", "titel": "Safety and technique", "vgl_sam": {}, "regels": [
    {"m": "Paraplegia", "g": "3 of 40", "b": "1 acute, 2 subacute (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Transient radicular pain", "g": "25%", "b": "Prolonged hypoesthesia in 10% (Deschamps et al., Eur J Cancer 2023)"},
    {"m": "Open approach with laminectomy: wound complication requiring reoperation", "g": "1 of 3", "b": "Case series (Angelini et al., Diagnostics 2024)"},
    {"m": "Animal model: transient loss of motor potentials", "g": "5 of 6", "b": "Always recovered within 30 minutes, no lasting damage (Deschamps et al., Eur Radiol Exp 2025)"}
   ]}
  ],
  "res_noot": "The evidence for the spine comes from one retrospective single-centre series with short follow-up (median 5.1 months); comparative studies against re-irradiation or surgery are lacking.",
  "pos": {"g": "No guideline addresses ECT of the spine; the ESOPE standard covers cutaneous tumours only. A salvage option after failed radiotherapy, in experienced centres.", "l": "", "v": ""}
 }
}

BRONNEN = [
 {"t": "Deschamps et al., Eur J Cancer 2023", "u": EJC},
 {"t": "Deschamps et al., Eur Radiol Exp 2025", "u": ERE},
 {"t": "Deschamps et al., Br J Radiol 2025", "u": BJR},
]

# Correcties literatuurrijen (zelf nagelezen bij de bron)
AUTEUR = {
 BJR: "Deschamps et al.",
 "https://www.mdpi.com/2077-0383/12/19/6150": "Bocchi et al.",
 "https://www.mdpi.com/1718-7729/29/3/139": "Campanacci et al.",
 "https://www.mdpi.com/2075-4418/14/9/936/htm": "Angelini et al.",
}


def main():
    p = os.path.join(ROOT, "content.json")
    d = json.load(open(p, encoding="utf-8"))
    card = d["cards"][CID]
    for taal in ("nl", "en"):
        c = card[taal]
        t = T[taal]
        c["lay"] = 2
        for k in ("date", "naam_kort", "grade", "bl", "crit", "lim", "results", "alts", "gl_kort", "res_groepen", "res_noot"):
            c[k] = t[k]
        c["sterk"] = {"punten": t["sterk"]["punten"], "bronnen": BRONNEN, "kort": t["sterk"]["kort"]}
        c["vgl_pop"] = {}
        c.pop("nl_regel", None)
        for lijst in ("core", "latest"):
            for r in c[lijst]:
                if r[2] in AUTEUR:
                    while len(r) < 7:
                        r.append(None)
                    r[5] = AUTEUR[r[2]]
                if r[2] == BJR:
                    r[6] = {"d": "review"}
                if r[2] == EJC:
                    # De studie is retrospectief (abstract: "This retrospective study analyzed all consecutive patients")
                    r[3] = r[3].replace("prospectieve serie van 40", "retrospectieve serie van 40").replace(
                        "prospective series of 40", "retrospective series of 40")
                    r[6]["d"] = "retro"
        d["pos"][CID][taal] = t["pos"]
    d["bijgewerkt"] = DATUM
    with open(p, "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)

    pm = os.path.join(ROOT, "pipeline", "paginamodel.json")
    m = json.load(open(pm, encoding="utf-8"))
    for r in m["paginas"] if isinstance(m, dict) and "paginas" in m else m:
        if r.get("id") == CID:
            r.update({"status": "af", "datum": DATUM, "opzet2": True, "voordelen": True, "notities": NOTITIES})
    with open(pm, "w", encoding="utf-8") as f:
        json.dump(m, f, ensure_ascii=False, indent=1)

    nl = os.path.join(ROOT, "pipeline", "nagelopen.json")
    n = json.load(open(nl, encoding="utf-8"))
    n[CID] = DATUM
    with open(nl, "w", encoding="utf-8") as f:
        json.dump(n, f, ensure_ascii=False, indent=1)


NOTITIES = (
 "19-12-2026 (werker 5): alle stappen en lay 2. Correctie: Deschamps et al., Eur J Cancer 2023 is retrospectief "
 "(abstract), niet prospectief; rij, grade en tekst aangepast. Vergelijkingsregel met chirurgie- en radiotherapiecijfers "
 "uit de review (Br J Radiol 2025) geschrapt: getallen uit een review en vergelijking tussen studies. Geen vergelijkende "
 "studies, dus geen vgl_sam. Richtlijn: alleen ESOPE-SOP (huidtumoren); tandfonline niet te openen, volledige tekst "
 "gelezen via iris.unito.it. Voordelencheck: niet te onderbouwen waren opnameduur (EJC volledige tekst noemt 1 dag maar "
 "onleesbaar weergegeven, niet in tweede bron bevestigd), kosten, complicaties of herstel tegenover chirurgie of "
 "herbestraling, tijd tot systemische therapie, dagbehandeling en herhaalbaarheid in de wervel. Sleutelstudies die "
 "ontbreken: Cornelis et al., Cardiovasc Intervent Radiol 2019 (10.1007/s00270-019-02316-4) en Gasbarrini et al., "
 "Spine 2015 (10.1097/BRS.0000000000001125). Na te kijken: samenvatting Angelini et al., Diagnostics 2024 (volgens PMC "
 "overleed patient 2 na 3 maanden aan nierfalen, niet tijdens de opname); Bocchi et al., J Clin Med 2023 noemt in het "
 "abstract 3,4% complicaties, in de tekst 9,7%."
)

if __name__ == "__main__":
    main()
