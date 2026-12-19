#!/usr/bin/env python3
"""Inhaalslag paginamodel: biopsie (2026-12-19). Herhaalbaar: zet velden op een vaste waarde."""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'biopsie'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d, compact=False):
    with open(P(p), 'w', encoding='utf-8') as f:
        if compact:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

U_CIRSE = 'https://ssvir.ch/app/uploads/2018/09/Percutaneous-Needle-Biopsy.pdf'
U_HCC = 'https://richtlijnendatabase.nl/richtlijn/hepatocellulair_carcinoom_hcc/startpagina_-_hcc.html'
U_WDT = 'https://richtlijnendatabase.nl/richtlijn/wekedelentumoren/pathologie_wekedelentumoren.html'

# ---------- kostenstudies (stap 3b), uit de archiefscreening ----------
U_PED = 'https://doi.org/10.1007/s00247-016-3735-3'
U_KOR = 'https://doi.org/10.3346/jkms.2020.35.e261'
NIEUW = [
    (["Percutaneous guided biopsy for diagnosing suspected primary malignant bone tumors in pediatric patients: a safe, accurate, and cost-saving procedure",
      "Pediatric Radiology · 2016", U_PED,
      "<b>Opzet:</b> retrospectieve studie over vijf jaar bij patiënten tot en met 21 jaar met verdenking op een primaire maligne bottumor: 90 percutane biopsieën tegen 27 open biopsieën (117 patiënten). <b>Resultaten:</b> percutaan een diagnostische opbrengst van 95,5% (95% BI 88,8 tot 98,7), een accuratesse van 96,2% en een effectiviteit van 89,3%, zonder statistisch verschil met open biopsie (p&gt;0,05). De gemiddelde kosten waren lager: 1937 euro tegen 6362 euro (p&lt;0,0001). Bij 32 van 48 patiënten (67%) in klinische studies was er materiaal over voor aanvullend onderzoek. <b>Kanttekening:</b> één centrum, zonder correctie voor verschillen tussen de groepen.",
      201601, None, {"d": "retro", "n": 117, "mc": 0, "cmp": 1, "t": "C"}],
     ["Percutaneous guided biopsy for diagnosing suspected primary malignant bone tumors in pediatric patients: a safe, accurate, and cost-saving procedure",
      "Pediatric Radiology · 2016", U_PED,
      "<b>Design:</b> five-year retrospective study of patients aged 21 years or younger with a suspected primary malignant bone tumour: 90 percutaneous versus 27 open biopsies (117 patients). <b>Results:</b> percutaneous diagnostic yield 95.5% (95% CI 88.8 to 98.7), accuracy 96.2% and efficacy 89.3%, with no statistical difference from open biopsy (p&gt;0.05). Mean costs were lower: 1937 euros versus 6362 euros (p&lt;0.0001). In 32 of 48 patients (67%) enrolled in clinical trials, material was left for ancillary analyses. <b>Caveat:</b> single centre, no adjustment for differences between groups.",
      201601, None, {"d": "retro", "n": 117, "mc": 0, "cmp": 1, "t": "C"}]),
    (["Efficacy and Cost-effectiveness of Surgical Biopsy for Histologic Diagnosis of Indeterminate Nodules Suspected for Early Stage Lung Cancer: Comparison with Percutaneous Needle Biopsy",
      "Journal of Korean Medical Science · 2020", U_KOR,
      "<b>Opzet:</b> retrospectieve studie in één Koreaans centrum (2018) bij patiënten met een onbepaalde longnodus verdacht voor vroeg longcarcinoom: operatie na percutane naaldbiopsie (n=113) tegen chirurgische biopsie in dezelfde sessie als de resectie (n=245); propensity-score-matching tot 58 paren. <b>Resultaten:</b> 11,5% complicaties na naaldbiopsie, en 11,5% kreeg geen bevestiging van longkanker via de naaldbiopsie. Na matching werd 94,8% in de naaldbiopsiegroep twee keer opgenomen; de opnameduur was langer (12,9 tegen 7,3 dagen; p&lt;0,001) en de totale kosten hoger (14.403 tegen 12.669 USD; p=0,006), bij gelijke operatiekosten (p=0,782). <b>Kanttekening:</b> de meerkosten komen vooral door de aparte opname voor de naaldbiopsie, gebruikelijk in Korea; in een poliklinisch zorgpad geldt dat niet.",
      202001, None, {"d": "retro", "n": 358, "mc": 0, "cmp": 1, "t": "C"}],
     ["Efficacy and Cost-effectiveness of Surgical Biopsy for Histologic Diagnosis of Indeterminate Nodules Suspected for Early Stage Lung Cancer: Comparison with Percutaneous Needle Biopsy",
      "Journal of Korean Medical Science · 2020", U_KOR,
      "<b>Design:</b> retrospective single-centre Korean study (2018) of patients with an indeterminate pulmonary nodule suspected of early lung cancer: surgery after percutaneous needle biopsy (n=113) versus surgical biopsy in the same session as the resection (n=245); propensity score matching to 58 pairs. <b>Results:</b> 11.5% complications after needle biopsy, and 11.5% did not get lung cancer confirmed by the needle biopsy. After matching, 94.8% of the needle biopsy group were admitted twice; hospital stay was longer (12.9 versus 7.3 days; p&lt;0.001) and total costs higher (14,403 versus 12,669 USD; p=0.006), with similar operation costs (p=0.782). <b>Caveat:</b> the extra costs stem mainly from the separate admission for needle biopsy, customary in Korea; this does not apply in an outpatient pathway.",
      202001, None, {"d": "retro", "n": 358, "mc": 0, "cmp": 1, "t": "C"}]),
]
for rnl, ren in reversed(NIEUW):
    rnl = [x for x in rnl]; ren = [x for x in ren]
    for r in (rnl, ren):
        if r[5] is None:
            r[5] = ''
    bestaand = {sl(r[2]) for l in ('core', 'latest') for r in nl[l]}
    if sl(rnl[2]) in bestaand:
        continue
    nl['latest'].insert(0, rnl)
    en['latest'].insert(0, ren)

# ---------- kernboodschap ----------
nl['bl'] = ("Beeldgeleide percutane naaldbiopsie is de gangbare route naar weefsel voor diagnose, subtypering en moleculaire diagnostiek bij solide tumoren buiten het bereik van de endoscoop.\n\n"
            "Een biopt dat volstaat voor de diagnose volstaat niet automatisch voor moleculaire diagnostiek. Een meta-analyse bij niet-kleincellig longcarcinoom toont dat de moleculaire geschiktheid sterk verschilt tussen centra en protocollen (Eur J Radiol 2026).\n\n"
            "Daarom bepaalt de moleculaire vraag (tumorcelpercentage en hoeveelheid DNA) nu het aantal cores en de naalddikte, en niet meer alleen de histologische.")
en['bl'] = ("Image-guided percutaneous needle biopsy is the usual route to tissue for diagnosis, subtyping and molecular profiling of solid tumours beyond the reach of the endoscope.\n\n"
            "A biopsy adequate for diagnosis is not automatically adequate for molecular profiling. A meta-analysis in non-small cell lung cancer shows that molecular adequacy varies widely between centres and protocols (Eur J Radiol 2026).\n\n"
            "The molecular question (tumour cell percentage and amount of DNA) therefore now drives core number and needle gauge, no longer the histological question alone.")

# ---------- Kracht van IR ----------
k_nl = {"punten": [
    "<b>Minder complicaties dan chirurgische biopsie</b>: in een systematische review bij kinderen met solide tumoren (2477 patiënten) had 2,9% een complicatie na beeldgeleide core-biopsie tegen 21,4% na chirurgische biopsie (p&lt;0,001), met bloeding bij 2,3% tegen 22,1% (Teke et al., J Pediatr Surg 2024).",
    "<b>Lagere kosten</b>: bij verdenking op een primaire bottumor bij kinderen kostte percutane biopsie in één centrum bijna 70% minder dan open biopsie, bij gelijke diagnostische opbrengst (Pediatr Radiol 2016). In een Amerikaans kostenmodel bij een afwijkend mammogram waren de totale kosten bij kanker via kernbiopsie ongeveer een derde lager dan via chirurgische biopsie (Golub et al., J Clin Oncol 2004).",
    "<b>Poliklinisch, met korte nazorg</b>: in een sarcoomcentrum werd 87,6% van 392 echogeleide core-biopsieën van wekedelentumoren poliklinisch gedaan, met majeure complicaties bij 0,8% (Weigl et al., Cancers 2021). Na 7494 echogeleide biopsieën van thoracale en abdominale tumoren had 0,39% een ernstige complicatie, meestal binnen 6 tot 24 uur, wat een op risico afgestemde observatietijd mogelijk maakt (Weilert et al., BMC Med Imaging 2026).",
    "<b class=\"kant\">Kanttekening</b>: chirurgische biopsie was bij kinderen vaker diagnostisch (98,8% tegen 90,8%; p&lt;0,001; Teke et al.). Waar een naaldbiopsie een aparte opname vraagt, kan het voordeel omslaan: in een Koreaanse gematchte studie bij een verdachte longnodus waren opnameduur en totale kosten hoger na naaldbiopsie gevolgd door operatie dan na chirurgische biopsie in dezelfde sessie (J Korean Med Sci 2020)."],
    "bronnen": [
        {"t": "Teke et al., J Pediatr Surg 2024", "u": "https://doi.org/10.1016/j.jpedsurg.2024.161893"},
        {"t": "Pediatr Radiol 2016 (kosten)", "u": U_PED},
        {"t": "Golub et al., J Clin Oncol 2004 (kosten)", "u": "https://doi.org/10.1200/JCO.2004.06.154"},
        {"t": "Weigl et al., Cancers 2021", "u": "https://doi.org/10.3390/cancers13225659"},
        {"t": "Weilert et al., BMC Med Imaging 2026", "u": "https://doi.org/10.1186/s12880-026-02430-z"},
        {"t": "J Korean Med Sci 2020 (kosten)", "u": U_KOR}]}
k_en = {"punten": [
    "<b>Fewer complications than surgical biopsy</b>: in a systematic review of children with solid tumours (2477 patients), 2.9% had a complication after image-guided core biopsy versus 21.4% after surgical biopsy (p&lt;0.001), with bleeding in 2.3% versus 22.1% (Teke et al., J Pediatr Surg 2024).",
    "<b>Lower costs</b>: for suspected primary bone tumours in children, percutaneous biopsy at a single centre cost nearly 70% less than open biopsy, with similar diagnostic yield (Pediatr Radiol 2016). In a US cost model for abnormal mammograms, total costs for cancers diagnosed by core biopsy were about a third lower than via surgical biopsy (Golub et al., J Clin Oncol 2004).",
    "<b>Outpatient, with short aftercare</b>: in a sarcoma centre, 87.6% of 392 ultrasound-guided core biopsies of soft tissue tumours were done as outpatients, with major complications in 0.8% (Weigl et al., Cancers 2021). After 7494 ultrasound-guided biopsies of thoracic and abdominal tumours, 0.39% had a severe complication, mostly within 6 to 24 hours, which allows risk-adjusted observation times (Weilert et al., BMC Med Imaging 2026).",
    "<b class=\"kant\">Caveat</b>: surgical biopsy was more often diagnostic in children (98.8% versus 90.8%; p&lt;0.001; Teke et al.). Where a needle biopsy requires a separate admission the advantage can reverse: in a Korean matched study of suspicious lung nodules, hospital stay and total costs were higher after needle biopsy followed by surgery than after surgical biopsy in the same session (J Korean Med Sci 2020)."],
    "bronnen": [
        {"t": "Teke et al., J Pediatr Surg 2024", "u": "https://doi.org/10.1016/j.jpedsurg.2024.161893"},
        {"t": "Pediatr Radiol 2016 (cost)", "u": U_PED},
        {"t": "Golub et al., J Clin Oncol 2004 (cost)", "u": "https://doi.org/10.1200/JCO.2004.06.154"},
        {"t": "Weigl et al., Cancers 2021", "u": "https://doi.org/10.3390/cancers13225659"},
        {"t": "Weilert et al., BMC Med Imaging 2026", "u": "https://doi.org/10.1186/s12880-026-02430-z"},
        {"t": "J Korean Med Sci 2020 (cost)", "u": U_KOR}]}
nl['sterk'], en['sterk'] = k_nl, k_en

# ---------- per vergelijking ----------
nl['vgl_sam'] = {
    "biopsie|chirurgie": "Er is geen gerandomiseerde vergelijking. In de sterkste studie, een systematische review van 27 studies bij kinderen met solide tumoren (2065 core-biopsieën tegen 412 chirurgische biopsieën), was chirurgische biopsie vaker diagnostisch (98,8% tegen 90,8%; p&lt;0,001), maar gaf core-biopsie ruim zeven keer minder complicaties (2,9% tegen 21,4%; Teke et al., J Pediatr Surg 2024). Bij bottumoren bij kinderen was er geen verschil in diagnostische opbrengst, tegen bijna 70% lagere kosten (Pediatr Radiol 2016), en ook een Amerikaans kostenmodel bij borstafwijkingen wees op lagere kosten van kernbiopsie (Golub et al., J Clin Oncol 2004). Een Koreaanse gematchte studie bij longnodi vond juist hogere kosten en een langere opname na naaldbiopsie, doordat daar voor de biopsie apart werd opgenomen (J Korean Med Sci 2020); geen van deze vergelijkingen is gerandomiseerd.",
    "biopsie|endoscopisch": "Een meta-analyse bij pancreaslaesies vond voor percutane biopsie een hogere gepoolde sensitiviteit dan voor EUS-geleide biopsie (89,6% versus 80,6%) bij gelijke specificiteit (94,9% versus 95,5%); de auteurs wijzen erop dat percutaan vaker grotere, beter bereikbare tumoren werden gebiopteerd (J Clin Med 2024). Dit berust op één studie."}
en['vgl_sam'] = {
    "biopsie|chirurgie": "There is no randomised comparison. In the strongest study, a systematic review of 27 studies in children with solid tumours (2065 core biopsies versus 412 surgical biopsies), surgical biopsy was more often diagnostic (98.8% versus 90.8%; p&lt;0.001), but core biopsy caused more than seven times fewer complications (2.9% versus 21.4%; Teke et al., J Pediatr Surg 2024). For bone tumours in children there was no difference in diagnostic yield, at nearly 70% lower cost (Pediatr Radiol 2016), and a US cost model for breast lesions also pointed to lower costs for core biopsy (Golub et al., J Clin Oncol 2004). A Korean matched study of lung nodules found higher costs and a longer stay after needle biopsy, because patients were admitted separately for the biopsy (J Korean Med Sci 2020); none of these comparisons is randomised.",
    "biopsie|endoscopisch": "A meta-analysis of pancreatic lesions found higher pooled sensitivity for percutaneous than for EUS-guided biopsy (89.6% versus 80.6%) with similar specificity (94.9% versus 95.5%); the authors point out that larger, more accessible tumours were more often biopsied percutaneously (J Clin Med 2024). This rests on a single study."}

nl['vgl_res'] = {
    "doi.org/10.1016/j.jpedsurg.2024.161893": "Chirurgische biopsie vaker diagnostisch (98,8% tegen 90,8%; p&lt;0,001); <span class=\"irplus\">complicaties 2,9% na core-biopsie tegen 21,4% na chirurgische biopsie</span> (p&lt;0,001), bloeding 2,3% tegen 22,1%.",
    sl(U_PED): "Diagnostische opbrengst percutaan 95,5%, niet verschillend van open biopsie (p&gt;0,05); <span class=\"irplus\">gemiddelde kosten 1937 tegen 6362 euro</span> (p&lt;0,0001).",
    "doi.org/10.1200/jco.2004.06.154": "Bij kanker <span class=\"irplus\">lagere totale kosten via kernbiopsie</span> (mastectomie 1849 tegen 2775 USD, lumpectomie 1365 tegen 2112 USD); kernbiopsie optimaal in 95,4% van de simulaties. De groepen verschilden in type afwijking en verdenking.",
    sl(U_KOR): "Na matching (58 paren) na naaldbiopsie een langere opname (12,9 tegen 7,3 dagen; p&lt;0,001) en hogere totale kosten (14.403 tegen 12.669 USD; p=0,006), vooral door een aparte opname voor de biopsie.",
    "doi.org/10.3390/jcm13113108": "<span class=\"irplus\">Gepoolde sensitiviteit percutaan 89,6% tegen 80,6% via EUS</span>, specificiteit 94,9% tegen 95,5%; mogelijk mede door selectie van grotere tumoren voor de percutane route."}
en['vgl_res'] = {
    "doi.org/10.1016/j.jpedsurg.2024.161893": "Surgical biopsy more often diagnostic (98.8% versus 90.8%; p&lt;0.001); <span class=\"irplus\">complications 2.9% after core biopsy versus 21.4% after surgical biopsy</span> (p&lt;0.001), bleeding 2.3% versus 22.1%.",
    sl(U_PED): "Percutaneous diagnostic yield 95.5%, not different from open biopsy (p&gt;0.05); <span class=\"irplus\">mean costs 1937 versus 6362 euros</span> (p&lt;0.0001).",
    "doi.org/10.1200/jco.2004.06.154": "For cancers <span class=\"irplus\">lower total costs via core biopsy</span> (mastectomy 1849 versus 2775 USD, lumpectomy 1365 versus 2112 USD); core biopsy optimal in 95.4% of simulations. The groups differed in lesion type and level of suspicion.",
    sl(U_KOR): "After matching (58 pairs), needle biopsy was followed by a longer stay (12.9 versus 7.3 days; p&lt;0.001) and higher total costs (14,403 versus 12,669 USD; p=0.006), mainly due to a separate admission for the biopsy.",
    "doi.org/10.3390/jcm13113108": "<span class=\"irplus\">Pooled sensitivity 89.6% percutaneous versus 80.6% via EUS</span>, specificity 94.9% versus 95.5%; possibly partly owing to selection of larger tumours for the percutaneous route."}

# ---------- richtlijnen ----------
nl['gl_kort'] = {
    U_CIRSE: "Praktijkstandaard voor percutane naaldbiopsie: technisch succes 70 tot 96%, met 70 tot 75% als drempel. De coaxiale techniek maakt meerdere monsters via één punctie mogelijk zonder hogere complicatiekans. Zaaiing is bij colorectale levermetastasen in operabele patiënten niet verwaarloosbaar (16 tot 19%); bij potentieel resectabele patiënten vraagt CIRSE een individuele afweging.",
    U_HCC: "De risico's van een biopt, bloeding en zaaiing, komen niet vaak voor, zijn behandelbaar en beïnvloeden het ziekteverloop en de overleving niet.",
    U_WDT: "Schrijft voor de diagnostiek van wekedelentumoren naalden van 14 tot 16 gauge voor."}
en['gl_kort'] = {
    U_CIRSE: "Practice standard for percutaneous needle biopsy: technical success 70 to 96%, with 70 to 75% as the threshold. The coaxial technique allows multiple samples through one puncture without a higher complication rate. Seeding is not negligible in colorectal liver metastases in operable patients (16 to 19%); in potentially resectable patients CIRSE asks for an individual assessment.",
    U_HCC: "The risks of a biopsy, bleeding and seeding, are infrequent, treatable and do not influence the disease course or survival.",
    U_WDT: "Specifies 14 to 16 gauge needles for the diagnosis of soft tissue tumours."}

# ---------- positie ----------
pos = c['pos'][KID]
pos['nl']['g'] = "CIRSE (2017) is de geldende praktijkstandaard voor percutane naaldbiopsie. Nederlandse richtlijnen normeren de naalddikte bij wekedelentumoren en noemen bij HCC de risico's van een biopt beperkt; voor de moleculaire vraag bestaat geen internationale richtlijn."
pos['en']['g'] = "CIRSE (2017) is the governing practice standard for percutaneous needle biopsy. Dutch guidelines set needle gauge for soft tissue tumours and describe the risks of a biopsy in HCC as limited; no international guideline covers the molecular question."
pos['nl']['l'] = ""
pos['en']['l'] = ""

# ---------- wanneer geschikt ----------
nl['crit'] = [
    "Weefseldiagnose bij een verdachte laesie, subtypering bij een bekende maligniteit, of <b>hernieuwde biopsie bij progressie</b> wanneer het moleculaire profiel kan zijn veranderd.",
    "Plan de biopsie op de <b>moleculaire vraag</b> en niet alleen op de histologische: spreek vooraf met de patholoog af welk panel of welke sequencing er gaat volgen, want de vereiste hoeveelheid tumorweefsel verschilt per platform.",
    "Voor whole genome sequencing in Nederland zijn een <b>tumorcelpercentage van ten minste 20%</b> en ten minste 50 ng DNA nodig. Kies daarom de laesie met de hoogste verwachte tumorfractie en niet de best bereikbare.",
    "Gebruik een <b>coaxiale techniek</b> wanneer meerdere cores nodig zijn: die ontkoppelt het aantal cores van het aantal puncties, en elke extra pleurapunctie verhoogt de kans op pneumothorax.",
    "Bij <b>bot</b>: streef naar ten minste drie cores en 20 mm totale corelengte. Bij scleroserend bot voorspelt de attenuatie beter dan het etiket sclerotisch of lytisch: onder 610 HU is de kans op een diagnostisch biopt hoog, onder 370 HU de kans op een NGS-geschikt monster.",
    "Weeg <b>naaldtractzaaiing</b> waar die reëel is: bij een resectabele colorectale levermetastase is terughoudendheid terecht, en bij vroeg, vooral subpleuraal longcarcinoom dat voor resectie in aanmerking komt is een individuele afweging nodig."]
en['crit'] = [
    "Tissue diagnosis of a suspicious lesion, subtyping in a known malignancy, or <b>rebiopsy at progression</b> when the molecular profile may have changed.",
    "Plan the biopsy around the <b>molecular question</b> and not the histological one alone: agree in advance with the pathologist which panel or sequencing will follow, since the tumour tissue required differs by platform.",
    "Whole genome sequencing in the Netherlands requires a <b>tumour cell percentage of at least 20%</b> and at least 50 ng of DNA. Choose the lesion with the highest expected tumour fraction rather than the most accessible one.",
    "Use a <b>coaxial technique</b> whenever multiple cores are needed: it decouples core number from puncture number, and every additional pleural puncture raises the chance of pneumothorax.",
    "In <b>bone</b>: aim for at least three cores and 20 mm total core length. In sclerotic bone, attenuation predicts better than the sclerotic versus lytic label: below 610 HU the chance of a diagnostic biopsy is high, below 370 HU the chance of an NGS-suitable sample.",
    "Weigh <b>needle tract seeding</b> where it is real: in a resectable colorectal liver metastasis caution is justified, and in early, especially subpleural lung cancer that is a candidate for resection an individual decision is needed."]

# ---------- resultaten: zes thema's ----------
nl['results'] = [
    "<b>Diagnostische opbrengst</b>: bot <b>98,2%</b> in 2321 core-biopsieën, beter met drie cores (OR 2,78) en 20 mm totale corelengte (OR 4,16) (Winkler et al., Eur Radiol 2024); long 94,1% in 827 coaxiale biopsieën (Kim et al., Radiology 2024); niertumoren 90% in een meta-analyse van 103 studies (Mjaess et al., Eur Urol 2026); wekedelentumoren 88,5% conclusief bij 392 patiënten (Weigl et al., Cancers 2021). Bij scleroserend bot was 74% tumorpositief: 87% bij milde tegen 56% bij dichte sclerose (p=0,005; Donners et al., Eur Radiol 2022).",
    "<b>Moleculaire geschiktheid</b>: een meta-analyse bij niet-kleincellig longcarcinoom geeft gepoold <b>89,5%</b> (95% BI 84,3 tot 93,2), met een predictie-interval van 48,4 tot 98,7% (Eur J Radiol 2026). In de Nederlandse whole genome sequencing-praktijk slaagde <b>89%</b> van 888 monsters, met cytologie 57% tegen 91% voor biopten en resectiepreparaten; 40% van de mislukkingen had minder dan 20% tumorcellen (Nature Medicine 2026). In MOSCATO-01 slaagde de moleculaire analyse bij 87% van 334 patiënten (Tacher et al., Eur J Cancer 2016).",
    "<b>Meer monsters, meer tumor</b>: in MOSCATO-01 nam de tumorcellulariteit toe met het aantal monsters (p&lt;0,0001) en hing ze niet samen met de naalddikte. Een protocol van tien passages met een 20 gauge-naald bracht de moleculaire geschiktheid van 69% naar <b>92%</b> (p&lt;0,001; Hoang et al., CVIR 2018), en een gestandaardiseerde werkwijze bij longbiopsie gaf 91,2% tegen 82,6% zonder meer majeure complicaties (Marinelli et al., CVIR 2026). Bij 153 core-biopsieën voor sequencing kwam tweederde van de mislukkingen door te weinig DNA en niet door te weinig weefsel (PLOS ONE 2017), en in 5090 cores bevatte 55,8% van de biopsieën ten minste één ongeschikte core (npj Precision Oncology 2021).",
    "<b>Complicaties</b>: lever 1,9% in 12.117 biopsieën, met een mortaliteit van <b>0,02%</b> en minder complicaties na echo- dan na CT-geleide biopsie (p&lt;0,001; Graf et al., PLOS ONE 2025). Long: majeure complicaties 5,7% bij core-biopsie in een meta-analyse van 8133 procedures (Heerink et al., Eur Radiol 2017); in 827 coaxiale longbiopsieën pneumothorax 20,7% en thoraxdrain 3,9%, zonder verband met het aantal cores (p=0,81 en p=0,26; Kim et al.). Nier 3%, met bloeding bij 1% (Mjaess et al.). Na echogeleide biopsie kwam bloeding van 1% of meer alleen voor na milt- (1,6%) en nierbiopsie (1,3%) (Weilert et al.).",
    "<b>Naaldtractzaaiing</b>: bij leverlaesies gepoold <b>1%</b> (95% BI 0 tot 2) in een meta-analyse van 23 studies met 8857 patiënten, overwegend met coaxiale techniek (BJS Open 2024). Bij niertumoren gepoold 0% (Mjaess et al.), en bij cT1-niercelcarcinoom in een gematchte studie geen verschil in 5-jaars recidiefvrije overleving na biopsie: 96,7% tegen 97,8% (HR 0,71; p=0,35; Yoo et al., Ann Surg Oncol 2026). CIRSE noemt onder 0,01% bij niercelcarcinoom en 0,061% bij long, maar 16 tot 19% bij colorectale levermetastasen in operabele patiënten.",
    "<b>Recidief na longbiopsie bij vroeg longcarcinoom</b>: het bewijs is observationeel en niet eenduidig. Een meta-analyse van 8 cohorten (2760 patiënten) vond geen hoger totaal recidief, wel meer pleuraal recidief bij subpleurale laesies (Li et al., BMC Pulm Med 2020); een nieuwere (8 cohorten, 3531 patiënten) meer pleuraal recidief (RR 2,15; 95% BI 1,17 tot 3,94), vooral subpleuraal (RR 5,05), maar met onnauwkeurige gecorrigeerde schattingen (HR 2,26; 95% BI 0,59 tot 8,68; Xu et al., J Thorac Dis 2026). Gematchte studies vonden na biopsie meer recidief na lobectomie (5 jaar <b>21,1% tegen 13,7%</b>; SHR 1,851; p&lt;0,001; 416 tegen 416 patiënten) en meer locoregionaal recidief na sublobaire resectie (HR 2,32; p=0,008), zonder verschil in overleving (HR 1,27; p=0,19; Ahn et al., Radiology 2025)."]
en['results'] = [
    "<b>Diagnostic yield</b>: bone <b>98.2%</b> in 2321 core biopsies, better with three cores (OR 2.78) and 20 mm total core length (OR 4.16) (Winkler et al., Eur Radiol 2024); lung 94.1% in 827 coaxial biopsies (Kim et al., Radiology 2024); renal tumours 90% in a meta-analysis of 103 studies (Mjaess et al., Eur Urol 2026); soft tissue tumours 88.5% conclusive in 392 patients (Weigl et al., Cancers 2021). In sclerotic bone 74% were tumour-positive: 87% with mild versus 56% with dense sclerosis (p=0.005; Donners et al., Eur Radiol 2022).",
    "<b>Molecular adequacy</b>: a meta-analysis in non-small cell lung cancer gives a pooled <b>89.5%</b> (95% CI 84.3 to 93.2), with a prediction interval of 48.4 to 98.7% (Eur J Radiol 2026). In Dutch whole genome sequencing practice <b>89%</b> of 888 samples succeeded, with cytology at 57% versus 91% for biopsies and resection specimens; 40% of failures had fewer than 20% tumour cells (Nature Medicine 2026). In MOSCATO-01 molecular analysis succeeded in 87% of 334 patients (Tacher et al., Eur J Cancer 2016).",
    "<b>More samples, more tumour</b>: in MOSCATO-01 tumour cellularity increased with the number of samples (p&lt;0.0001) and was not associated with needle size. A protocol of ten passes with a 20 gauge needle raised molecular adequacy from 69% to <b>92%</b> (p&lt;0.001; Hoang et al., CVIR 2018), and a standardised lung biopsy workflow gave 91.2% versus 82.6% without more major complications (Marinelli et al., CVIR 2026). In 153 core biopsies for sequencing, two thirds of failures were due to insufficient DNA rather than insufficient tissue (PLOS ONE 2017), and across 5090 cores 55.8% of biopsies contained at least one inadequate core (npj Precision Oncology 2021).",
    "<b>Complications</b>: liver 1.9% in 12,117 biopsies, with mortality of <b>0.02%</b> and fewer complications after ultrasound- than after CT-guided biopsy (p&lt;0.001; Graf et al., PLOS ONE 2025). Lung: major complications 5.7% for core biopsy in a meta-analysis of 8133 procedures (Heerink et al., Eur Radiol 2017); in 827 coaxial lung biopsies pneumothorax 20.7% and chest tube 3.9%, with no association with core number (p=0.81 and p=0.26; Kim et al.). Kidney 3%, with bleeding in 1% (Mjaess et al.). After ultrasound-guided biopsy, bleeding of 1% or more occurred only after spleen (1.6%) and kidney biopsy (1.3%) (Weilert et al.).",
    "<b>Needle tract seeding</b>: in liver lesions a pooled <b>1%</b> (95% CI 0 to 2) in a meta-analysis of 23 studies with 8857 patients, mostly with coaxial technique (BJS Open 2024). In renal tumours a pooled 0% (Mjaess et al.), and in cT1 renal cell carcinoma a matched study found no difference in 5-year recurrence-free survival after biopsy: 96.7% versus 97.8% (HR 0.71; p=0.35; Yoo et al., Ann Surg Oncol 2026). CIRSE cites below 0.01% in renal cell carcinoma and 0.061% in lung, but 16 to 19% in colorectal liver metastases in operable patients.",
    "<b>Recurrence after lung biopsy in early lung cancer</b>: the evidence is observational and inconsistent. A meta-analysis of 8 cohorts (2760 patients) found no higher overall recurrence, but more pleural recurrence in subpleural lesions (Li et al., BMC Pulm Med 2020); a newer one (8 cohorts, 3531 patients) found more pleural recurrence (RR 2.15; 95% CI 1.17 to 3.94), especially subpleural (RR 5.05), but with imprecise adjusted estimates (HR 2.26; 95% CI 0.59 to 8.68; Xu et al., J Thorac Dis 2026). Matched studies found more recurrence after biopsy following lobectomy (5 years <b>21.1% versus 13.7%</b>; SHR 1.851; p&lt;0.001; 416 versus 416 patients) and more local-regional recurrence after sublobar resection (HR 2.32; p=0.008), with no difference in survival (HR 1.27; p=0.19; Ahn et al., Radiology 2025)."]

# ---------- beperkingen: hooguit vier ----------
nl['lim'] = [
    "Een diagnostisch adequaat biopt is niet hetzelfde als een moleculair adequaat biopt. Die twee percentages worden in de literatuur en in kwaliteitsregistraties vaak door elkaar gehaald.",
    "Cytologie is geen simpele tweede keus: in gepaarde bemonstering binnen SHIVA02 kwam 80% van de moleculaire afwijkingen overeen tussen punctie en core (Dupain et al., Mol Oncol 2021), maar waar veel DNA nodig is blijven cores de basis.",
    "Voor het zaaiingsrisico bestaat geen richtlijnzin die zegt dat men een biopsie er niet om moet nalaten. CIRSE vraagt om een individuele afweging bij potentieel resectabele patiënten; de duidelijkste uitspraak staat in de Nederlandse HCC-richtlijn.",
    "Vergelijkingen tussen echografische en CT-geleide biopsie zijn vertekend doordat de moeilijkere laesies onder CT worden gedaan."]
en['lim'] = [
    "A diagnostically adequate biopsy is not the same as a molecularly adequate one. Those two percentages are frequently conflated in the literature and in quality registries.",
    "Cytology is not simply second best: in paired sampling within SHIVA02, 80% of molecular alterations were concordant between aspirate and core (Dupain et al., Mol Oncol 2021), but where substantial DNA is needed cores remain the basis.",
    "For seeding risk there is no guideline sentence saying biopsy should not be withheld because of it. CIRSE asks for an individual assessment in potentially resectable patients; the clearest statement sits in the Dutch HCC guideline.",
    "Comparisons between ultrasound and CT guidance are confounded because the more difficult lesions are done under CT."]

# ---------- alternatieven: wanneer in beeld, geen uitkomsten van biopsie ----------
nl['alts'] = [
    ["Chirurgische of incisiebiopsie", "Komt in beeld als een percutane biopsie niet diagnostisch was of de laesie percutaan niet veilig bereikbaar is, of als de diagnose in dezelfde sessie als de resectie kan worden gesteld. De vergelijkende studies staan onder Per vergelijking."],
    ["Endoscopische bemonstering", "Eerste keuze bij laesies in of direct naast de tractus digestivus of de luchtwegen, zoals pancreas (EUS) en mediastinale klieren (EBUS). De vergelijking bij pancreaslaesies staat onder Per vergelijking."],
    ["Cytologische punctie (FNA)", "Minder invasief en bruikbaar naast cores; minder geschikt als vervanging waar veel DNA nodig is, zoals bij whole genome sequencing."],
    ["Liquid biopsy (circulerend tumor-DNA)", "Waardevol wanneer weefsel niet haalbaar is of bij hernieuwde profilering; in ACCELERATE was de mediane tijd tot behandeling 39 dagen met ctDNA-analyse vóór de weefseldiagnose tegen 62 dagen in een referentiecohort (niet gerandomiseerd; Garcia-Pardo et al., JAMA Netw Open 2023). Mist alteraties bij lage tumorlast en vervangt weefsel niet wanneer histologische subtypering nodig is."],
    ["Afzien van biopsie", "Verdedigbaar bij een radiologisch typisch hepatocellulair carcinoom in een cirrotische lever volgens de bekende beeldvormingscriteria, en bij een resectabele colorectale levermetastase waar het zaaiingsrisico reëel is."]]
en['alts'] = [
    ["Surgical or incisional biopsy", "Comes into play when a percutaneous biopsy was non-diagnostic or the lesion cannot be reached safely percutaneously, or when the diagnosis can be made in the same session as the resection. The comparative studies are listed under By comparison."],
    ["Endoscopic sampling", "First choice for lesions in or directly adjacent to the digestive tract or airways, such as the pancreas (EUS) and mediastinal nodes (EBUS). The comparison for pancreatic lesions is listed under By comparison."],
    ["Fine needle aspiration cytology (FNA)", "Less invasive and useful alongside cores; less suitable as a replacement where substantial DNA is needed, as in whole genome sequencing."],
    ["Liquid biopsy (circulating tumour DNA)", "Valuable when tissue is not feasible or for repeat profiling; in ACCELERATE median time to treatment was 39 days with ctDNA testing before tissue diagnosis versus 62 days in a reference cohort (non-randomised; Garcia-Pardo et al., JAMA Netw Open 2023). Misses alterations at low tumour burden and does not replace tissue when histological subtyping is required."],
    ["Withholding biopsy", "Defensible in a radiologically typical hepatocellular carcinoma in a cirrhotic liver by the established imaging criteria, and in a resectable colorectal liver metastasis where the seeding risk is real."]]

nl['date'] = 'Herzien: 19 dec 2026 · v1.1'
en['date'] = 'Reviewed: 19 Dec 2026 · v1.1'
c['bijgewerkt'] = DATUM
if 'Pediatric Radiology' not in c['afkortingen']:
    c['afkortingen']['Pediatric Radiology'] = 'Pediatr Radiol'
if 'Journal of Korean Medical Science' not in c['afkortingen']:
    c['afkortingen']['Journal of Korean Medical Science'] = 'J Korean Med Sci'
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
for key, vs, reden in [
        ("doi.org/10.1016/j.jpedsurg.2024.161893", ["biopsie", "chirurgie"], "beeldgeleide core-biopsie tegenover chirurgische biopsie bij kinderen"),
        (sl(U_PED), ["biopsie", "chirurgie"], "percutane tegenover open biopsie bij bottumoren bij kinderen"),
        ("doi.org/10.1200/jco.2004.06.154", ["biopsie", "chirurgie"], "kernbiopsie tegenover chirurgische excisiebiopsie (kosten)"),
        (sl(U_KOR), ["biopsie", "chirurgie"], "naaldbiopsie tegenover chirurgische biopsie bij longnodi (kosten)"),
        ("doi.org/10.3390/jcm13113108", ["biopsie", "endoscopisch"], "percutane tegenover EUS-geleide biopsie bij pancreaslaesies"),
        ("doi.org/10.1001/jamanetworkopen.2023.25332", [], "ctDNA vóór weefseldiagnose tegen referentiecohort; geen vergelijking tussen behandelingen"),
        ("doi.org/10.1245/s10434-025-18820-6", [], "biopsie tegen geen biopsie (recidief); geen vergelijking tussen behandelingen"),
        ("doi.org/10.1148/radiol.250415", [], "biopsie tegen geen biopsie (recidief); geen vergelijking tussen behandelingen"),
        ("doi.org/10.1245/s10434-026-19195-y", [], "biopsie tegen geen biopsie (recidief); geen vergelijking tussen behandelingen"),
        ("doi.org/10.21037/jtd-2026-0697", [], "biopsie tegen geen biopsie (recidief); geen vergelijking tussen behandelingen"),
        ("doi.org/10.1186/s12890-020-01235-2", [], "biopsie tegen geen biopsie (recidief); geen vergelijking tussen behandelingen"),
        ("link.springer.com/article/10.1007/s00270-026-04407-5", [], "twee cohorten van dezelfde techniek; geen vergelijking tussen behandelingen"),
        ("link.springer.com/article/10.1007/s44343-025-00015-1", [], "serie zonder vergelijkingsarm")]:
    vc['pubs'][key] = {"vs": vs, "reden": reden, "door": "paginamodel " + DATUM}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- gezien ----------
g = laad('pipeline/gezien.json')
have = {(x.get('doi') or '').lower() for x in g}
for doi, titel, besluit, reden in [
        ("10.1007/s00247-016-3735-3", "Percutaneous guided biopsy for diagnosing suspected primary malignant bone tumors in pediatric patients: a safe, accurate, and cost-saving procedure.", "opgenomen", "kostenstudie percutane tegen open biopsie (117); latest, Kracht van IR"),
        ("10.3346/jkms.2020.35.e261", "Efficacy and Cost-effectiveness of Surgical Biopsy for Histologic Diagnosis of Indeterminate Nodules Suspected for Early Stage Lung Cancer: Comparison with Percutaneous Needle Biopsy.", "opgenomen", "ongunstige kostenstudie naaldbiopsie tegen chirurgische biopsie, PSM (58 paren); latest, kanttekening"),
        ("10.1148/radiology.206.2.9457196", "Percutaneous abdominal biopsy: cost-identification analysis.", "afgewezen", "zwak bewijs: kostenschatting tegen een hypothetische chirurgische arm, 1998"),
        ("10.1016/j.amjsurg.2006.08.028", "Cost-effective use of breast biopsy techniques in a Veterans health care system.", "afgewezen", "zwak bewijs: 62 patiënten, ongecorrigeerd; Golub et al. dekt de vraag"),
        ("10.1002/dc.23270", "Comparative cost-effectiveness of fine needle aspiration biopsy versus image-guided biopsy, and open surgical biopsy in the evaluation of breast cancer in the era of Affordable Care Act: a changing landscape.", "afgewezen", "geen getallen: abstract noemt geen kosten; ongunstig voor kernbiopsie (duurder dan chirurgische biopsie), genoteerd")]:
    if doi in have:
        continue
    g.append({"doi": doi, "titel": titel, "datum": DATUM, "kaart": KID, "besluit": besluit, "reden": reden, "bron": "archief"})
sla('pipeline/gezien.json', g)
print('ok')

# ---------- vastleggen ----------
NOTITIE = ("Richtlijnen: geen enkele richtlijn was in deze run te openen (CIRSE-pdf, Richtlijnendatabase HCC en wekedelen, ACR via doi gaven een toestemmingsfout bij ophalen). "
           "gl_kort voor CIRSE, HCC en wekedelentumoren steunt op de bestaande, concrete standpunten in guides; ACR Appropriateness Criteria 2025 kreeg geen gl_kort (standpunt te algemeen, beoordeling per scenario staat alleen in de volledige tekst): nalezen. "
           "Nagaan of de HCC-link naar de diagnostiekmodule moet wijzen in plaats van de startpagina. "
           "Vergelijkingen: modaliteit 'biopsie' toegevoegd aan pipeline/vergelijkingen.py (alleen label, geen automatische herkenning) en vijf studies handmatig vastgelegd (biopsie tegen chirurgie: Teke, Pediatr Radiol 2016, Golub, J Korean Med Sci 2020; biopsie tegen endoscopisch: J Clin Med 2024); studies naar recidief na biopsie tegen geen biopsie expliciet als geen behandelvergelijking vastgelegd. "
           "Kracht van IR: onderbouwd zijn complicaties (Teke), kosten (Pediatr Radiol 2016, nieuw; Golub), poliklinisch en korte observatie (Weigl; Weilert, zonder vergelijkingsarm); kanttekening diagnostische opbrengst chirurgische biopsie hoger (Teke) en hogere kosten bij een aparte opname voor de naaldbiopsie (J Korean Med Sci 2020, nieuw). "
           "Niet te onderbouwen met vergelijkende getallen: verdoving (lokaal tegen algeheel), herstel, tijd tot start behandeling (de oude regel 8,4 tegen 15,6 dagen tot het MDO bij weke delen had geen bron op de pagina). "
           "Kostenstudies afgewezen: Radiology 1998 (hypothetische chirurgische arm), Am J Surg 2006 (n=62), Diagn Cytopathol 2015 (ongunstig, geen getallen in abstract). WebSearch niet gebruikt. "
           "Uit results, lim en alts weggehaald omdat de bron niet op de pagina of in de repo staat (opnieuw opnemen met bron is mogelijk): lever 84% in 339 laesies en 4,6% in 938 biopten; lymfeklier sensitiviteit 94%; weke delen core tegen incisiebiopsie (96 tegen 100%, subtype 87 tegen 89%, gradering, 8,4 tegen 15,6 dagen); bot naalddiameter p=0,57 en de oude 57% (2008) en 74 tot 78%; long pneumothorax 25,9% over 23.104 procedures en ernstige pneumothorax 2,4% bij 66.754 patiënten, bulla OR 6,13, emfyseem OR 3,33, meer dan één pleurapunctie OR 2,43; nierregistry 5235 biopsieën (5,04% en 0,74%); pancreas zaaiing 0,3%; mesothelioom 4 tegen 22%; EBUS-TBNA tegen CT-geleide biopsie (NGS 58,1 tegen 53,2%); coaxiaal en pneumothorax 23,2 tegen 27% (p=0,14); papillair niercelcarcinoom 6 van 98; rangorde moleculaire adequaatheid per monstertype; SHIVA02 tumorfractie p=0,003 en DNA p=0,01 (niet in abstract). pos.v bevat nog 8,4 tegen 15,6 dagen; de site verbergt pos.v nu er vgl_sam is. "
           "Mogelijk ontbrekende sleutelstudies: een bron voor core- tegen incisiebiopsie bij wekedelentumoren en de EBUS-TBNA-vergelijking bij NSCLC.")
pm = laad('pipeline/paginamodel.json')
for x in pm['paginas']:
    if x['id'] == KID:
        x.update({'status': 'af', 'datum': DATUM, 'notities': NOTITIE, 'voordelen': True})
pm['klaar'] = all(x['status'] != 'open' for x in pm['paginas'])
sla('pipeline/paginamodel.json', pm)
ng = laad('pipeline/nagelopen.json'); ng[KID] = DATUM; sla('pipeline/nagelopen.json', ng)
st = laad('pipeline/status.json')
st['rondes']['paginamodel'] = {"datum": DATUM, "geslaagd": True, "venster_van": DATUM, "venster_tot": DATUM, "bekeken": 37, "opgenomen": 2, "tekstwijzigingen": 12,
    "toelichting": "Inhaalslag paginamodel, run van 19 december (kaartenronde): biopsie herzien. Kernboodschap zonder getallen; Kracht van IR nieuw (Teke, Pediatr Radiol 2016, Golub, Weigl, Weilert) met kanttekening (diagnostische opbrengst chirurgische biopsie, J Korean Med Sci 2020); twee kostenstudies uit het archief opgenomen; gl_kort voor CIRSE, HCC en wekedelentumoren (bestaande standpunten); vgl_sam voor biopsie tegen chirurgie en tegen endoscopie, vgl_res voor 5 studies; modaliteit biopsie toegevoegd in vergelijkingen.py; results teruggebracht van 17 naar 6 themaregels, lim van 7 naar 4, alts zonder uitkomsten; getallen zonder bron op de pagina weggehaald en in notities gezet. Richtlijnpagina's niet te openen (toestemmingsfout). Volgende open pagina: vertebroplastiek. Bronbestanden van 2026-12-19 (verslag.json)."}
sla('pipeline/status.json', st)
