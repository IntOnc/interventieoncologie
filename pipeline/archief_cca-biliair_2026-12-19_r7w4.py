#!/usr/bin/env python3
"""Archiefronde 19 december 2026 23:01 (r7), werker 4: kaart cca-biliair.

Herhaalbaar: voegt alleen toe wat er nog niet staat en overschrijft velden met dezelfde tekst.
Draaien vanuit de root van de kloon: python3 pipeline/archief_cca-biliair_2026-12-19_r7w4.py
"""
import json

DATUM = "2026-12-19"
KAART = "cca-biliair"
DOOR = "ronde 2026-12-19"


def norm(u):
    u = u.lower().strip()
    for p in ("https://", "http://"):
        if u.startswith(p):
            u = u[len(p):]
    for p in ("www.", "dx."):
        if u.startswith(p):
            u = u[len(p):]
    return u.rstrip("/")


# ---------------------------------------------------------------- opnames
OPNAMES = [
    {
        "lijst": "core",
        "doi": "10.1016/j.cgh.2015.12.032",
        "titel": "Similar Efficacies of Endoscopic Ultrasound-guided Transmural and Percutaneous Drainage for Malignant Distal Biliary Obstruction",
        "blad": "Clinical Gastroenterology and Hepatology · 2016",
        "sort": 201601,
        "auteur": "Lee et al.",
        "bk": {"d": "rct", "n": 66, "mc": 1, "cmp": 1, "t": "C"},
        "nl": "<b>Opzet:</b> multicentrische, open gerandomiseerde non-inferioriteitstrial in vier Zuid-Koreaanse centra bij 66 patiënten met niet-resectabele maligne distale galwegobstructie en mislukte ERCP door een onbereikbare papil: EUS-geleide transmurale drainage met een gedeeltelijk gecoverde metalen stent (34) tegen percutane transhepatische drainage (PTBD, 32). <b>Resultaten:</b> technisch succes 94,1% tegen 96,9% (non-inferioriteitsmarge 15%; p=0,008) en klinisch succes 87,5% tegen 87,1% (p=1,00). Procedurele complicaties 8,8% na EUS-geleide drainage tegen 31,2% na PTBD (p=0,022); gemiddeld aantal ongeplande reïnterventies 0,34 tegen 0,93 (p=0,02); kwaliteit van leven gelijk. <b>Betekenis:</b> na mislukte ERCP bij distale obstructie even effectief als PTBD, met minder complicaties en reïnterventies; kleine trial met korte follow-up (tot juni 2015) in ervaren endoscopiecentra, niet over hilaire obstructie.",
        "en": "<b>Design:</b> multicentre, open-label randomised non-inferiority trial in four South Korean centres in 66 patients with unresectable malignant distal biliary obstruction and failed ERCP due to an inaccessible papilla: EUS-guided transmural drainage with a partially covered metal stent (34) versus percutaneous transhepatic drainage (PTBD, 32). <b>Results:</b> technical success 94.1% versus 96.9% (non-inferiority margin 15%; p=0.008) and clinical success 87.5% versus 87.1% (p=1.00). Procedure-related adverse events 8.8% after EUS-guided drainage versus 31.2% after PTBD (p=0.022); mean number of unscheduled reinterventions 0.34 versus 0.93 (p=0.02); quality of life similar. <b>Meaning:</b> after failed ERCP in distal obstruction as effective as PTBD, with fewer adverse events and reinterventions; small trial with short follow-up (until June 2015) in experienced endoscopy centres, not about hilar obstruction.",
        "groep": "pall",
        "vgl_nl": "Distaal na mislukte ERCP, RCT: technisch succes 94,1% tegen 96,9% en klinisch succes gelijk; complicaties 31,2% na PTBD tegen 8,8% na EUS (p=0,022), ongeplande reïnterventies 0,93 tegen 0,34.",
        "vgl_en": "Distal, after failed ERCP, RCT: technical success 94.1% versus 96.9% and clinical success similar; adverse events 31.2% after PTBD versus 8.8% after EUS (p=0.022), unscheduled reinterventions 0.93 versus 0.34.",
        "pop": {"geen": True, "bewijs": ["Patients with unresectable malignant distal biliary obstructions and failed primary ERCP, caused by inaccessible papilla"]},
        "reden": "RCT (66) EUS-geleide drainage tegen PTBD na mislukte ERCP, distaal: technisch succes non-inferieur, complicaties 31,2% na PTBD tegen 8,8% (p=0,022); ongunstig voor IR en ontbrak; core, vgl_res en vergelijking palliatief bijgewerkt",
    },
    {
        "lijst": "latest",
        "doi": "10.1245/s10434-015-4676-z",
        "titel": "Percutaneous Preoperative Biliary Drainage for Resectable Perihilar Cholangiocarcinoma: No Association with Survival and No Increase in Seeding Metastases",
        "blad": "Annals of Surgical Oncology · 2015",
        "sort": 201501,
        "auteur": "Wiggers et al.",
        "bk": {"d": "retro", "n": 245, "mc": 1, "cmp": 1, "t": "B"},
        "nl": "<b>Opzet:</b> retrospectieve studie in twee centra (Nederland en Verenigde Staten, 1991 tot 2012) van 278 patiënten met preoperatieve galwegdrainage en resectie van perihilair cholangiocarcinoom; na uitsluiting van 33 patiënten met postoperatieve sterfte werden 88 patiënten met PTBD (al dan niet na eerdere endoscopische drainage) vergeleken met 157 met alleen endoscopische drainage, met correctie voor propensity score. <b>Resultaten:</b> mediane overleving 35 tegen 41 maanden (p=0,26); na correctie HR 1,05 (95%-BI 0,74 tot 1,49; p=0,80). Entmetastasen in het laparotomielitteken als eerste recidief bij 3,4% tegen 2,7% (p=0,71); geen recidief in de katheterkanalen. <b>Betekenis:</b> geen aanwijzing voor kortere overleving of meer entmetastasen na percutane drainage, anders dan Komaya et al. (Surgery 2017). Door de uitsluiting van postoperatieve sterfte valt juist het nadeel buiten beeld dat de DRAINAGE-trial vond; lang tijdvak.",
        "en": "<b>Design:</b> retrospective study in two centres (the Netherlands and the United States, 1991 to 2012) of 278 patients with preoperative biliary drainage and resection of perihilar cholangiocarcinoma; after excluding 33 patients with postoperative mortality, 88 patients with PTBD (with or without previous endoscopic drainage) were compared with 157 with endoscopic drainage only, with propensity score adjustment. <b>Results:</b> median survival 35 versus 41 months (p=0.26); after adjustment HR 1.05 (95% CI 0.74 to 1.49; p=0.80). Seeding metastasis in the laparotomy scar as initial recurrence in 3.4% versus 2.7% (p=0.71); no recurrence in catheter tracts. <b>Meaning:</b> no sign of shorter survival or more seeding metastasis after percutaneous drainage, unlike Komaya et al. (Surgery 2017). Excluding postoperative deaths leaves out precisely the disadvantage the DRAINAGE trial found; long time span.",
        "groep": "preop",
        "vgl_nl": "Vóór resectie, gecorrigeerd voor propensity score: overleving gelijk (HR 1,05; p=0,80) en entmetastasen 3,4% tegen 2,7%; postoperatieve sterfte uitgesloten.",
        "vgl_en": "Before resection, propensity-adjusted: survival similar (HR 1.05; p=0.80) and seeding metastasis 3.4% versus 2.7%; postoperative deaths excluded.",
        "pop": {"geen": True, "bewijs": ["a total of 278 patients underwent preoperative biliary drainage and resection of PHC at 2 institutions in the Netherlands and the United States"]},
        "reden": "gecorrigeerd cohort (245) vóór resectie perihilair CCA: geen verschil in overleving (HR 1,05) of entmetastasen na PTBD; tegenwicht voor Komaya (Surgery 2017), maar postoperatieve sterfte uitgesloten; ander cohort dan DRAINAGE (RCT, Coelen 2018); latest en vergelijking vóór resectie bijgewerkt",
    },
    {
        "lijst": "latest",
        "doi": "10.1016/j.jvir.2016.02.035",
        "titel": "Percutaneous Transhepatic Biliary Stent Implantation for Obstructive Jaundice of Perihilar Cholangiocarcinoma: A Prospective Study on Predictors of Stent Patency and Survival in 92 Patients",
        "blad": "Journal of Vascular and Interventional Radiology · 2016",
        "sort": 201601,
        "auteur": "Li et al.",
        "bk": {"d": "prosp", "n": 92, "cmp": 0, "t": "B"},
        "nl": "<b>Opzet:</b> prospectieve serie van 92 opeenvolgende patiënten met perihilair cholangiocarcinoom en een percutane metalen stent (januari 2013 tot juli 2014), met Cox-regressie naar voorspellers van doorgankelijkheid en overleving. <b>Resultaten:</b> tumorgrootte voorspelde de stent-doorgankelijkheid (HR 2,425; 95%-BI 1,134 tot 5,168). Lymfekliermetastasen, een intrahepatische massa, CA19-9, ascites en de duur van de geelzucht voorspelden de overleving. Na stentocclusie leefden patiënten met rekanalisatie langer dan zonder (109 tegen 29 dagen; p=0,001). <b>Betekenis:</b> tumorlast en duur van de geelzucht bepalen de uitkomst na een percutane stent bij perihilair cholangiocarcinoom; het verschil na rekanalisatie is niet gerandomiseerd en weerspiegelt deels selectie.",
        "en": "<b>Design:</b> prospective series of 92 consecutive patients with perihilar cholangiocarcinoma and a percutaneous metal stent (January 2013 to July 2014), with Cox regression for predictors of patency and survival. <b>Results:</b> tumour size predicted stent patency (HR 2.425; 95% CI 1.134 to 5.168). Lymph node metastasis, an intrahepatic mass, CA19-9, ascites and duration of jaundice predicted survival. After stent occlusion, patients with recanalisation lived longer than those without (109 versus 29 days; p=0.001). <b>Meaning:</b> tumour burden and duration of jaundice determine the outcome after a percutaneous stent in perihilar cholangiocarcinoma; the difference after recanalisation is not randomised and partly reflects selection.",
        "pop": {"geen": True, "bewijs": ["This prospective study followed 92 consecutive patients with pCCA who underwent metal stent placement"]},
        "reden": "prospectieve percutane stentserie (92) precies bij perihilair CCA met voorspellers (tumorgrootte, duur geelzucht) en winst van rekanalisatie; latest, geen tekstwijziging",
    },
    {
        "lijst": "latest",
        "doi": "10.1007/s00464-013-3232-9",
        "titel": "Endoscopic radiofrequency ablation for malignant biliary obstruction: a nationwide retrospective study of 84 consecutive applications",
        "blad": "Surgical Endoscopy · 2014",
        "sort": 201401,
        "auteur": "Dolak et al.",
        "bk": {"d": "retro", "n": 58, "mc": 1, "cmp": 0, "t": "C"},
        "nl": "<b>Opzet:</b> landelijke retrospectieve studie van prospectief verzamelde gegevens: alle 58 patiënten die in Oostenrijk tussen november 2010 en december 2012 endoscopische endobiliaire RFA kregen (84 procedures in 11 centra), meestal voor een Klatskin-tumor (45 van 58). <b>Resultaten:</b> alle procedures technisch haalbaar. Binnen 30 dagen vijf keer cholangitis, drie keer hemobilie, twee keer cholangiosepsis en een partieel leverinfarct door RFA. Mediane stent-doorgankelijkheid na de laatste RFA 170 dagen (218 met metalen tegen 115 met plastic stent; p=0,051); mediane overleving 10,6 maanden vanaf de eerste RFA. <b>Betekenis:</b> haalbaar bij hilaire tumoren, maar met ernstige complicaties als hemobilie en leverinfarct; zonder controlegroep zegt de overleving niets over het effect van RFA.",
        "en": "<b>Design:</b> nationwide retrospective study of prospectively collected data: all 58 patients treated with endoscopic endobiliary RFA in Austria between November 2010 and December 2012 (84 procedures in 11 centres), mostly for a Klatskin tumour (45 of 58). <b>Results:</b> all procedures technically feasible. Within 30 days five cases of cholangitis, three of haemobilia, two of cholangiosepsis and one partial liver infarction caused by RFA. Median stent patency after the last RFA 170 days (218 with metal versus 115 with plastic stents; p=0.051); median survival 10.6 months from the first RFA. <b>Meaning:</b> feasible in hilar tumours, but with serious complications such as haemobilia and liver infarction; without a control group the survival says nothing about the effect of RFA.",
        "pop": {"geen": True, "bewijs": ["all patients treated by biliary RFA in Austria between November 2010 and December 2012 were included"]},
        "reden": "multicentrische landelijke serie endoscopische RFA (58, 45 Klatskin) met ernstige complicaties (hemobilie, leverinfarct) juist bij hilaire tumoren; aanvulling op de veiligheid naast de RCT's; latest, geen tekstwijziging",
    },
]

# ---------------------------------------------------------------- overige besluiten
BESLUITEN = [
    ("10.1159/000452921", "28229077", "Surgical Therapy of Cholangiocarcinoma.", "afgewezen", "buiten IR: chirurgische review, geen eigen getallen over drainage"),
    ("10.1097/meg.0000000000000455", None, "A retrospective study assessing fully covered metal stents as first-line management for malignant biliary strictures", "gezien_archief", "retrospectief (315), geen RCT zoals gescreend; endoscopische stentkeuze bij distale obstructie (FCSEMS langer doorgankelijk, meer pancreatitis dan ongecoverd); voegt niets toe aan de percutane stent-RCT's op de pagina"),
    ("10.3748/wjg.v21.i47.13374", None, "Endoscopic stenting for inoperable malignant biliary obstruction: A systematic review and meta-analysis", "gezien_archief", "meta-analyse 13 RCT's (1133) metaal tegen plastic endoscopisch: minder disfunctie (21,6 tegen 46,8%); ondersteunt de ESMO-voorkeur voor een metalen stent die al in crit staat; overlevingsvergelijking methodologisch zwak (t-toets op gewogen gemiddelden)"),
    ("10.1186/s12876-015-0251-0", "25887103", "Preoperative endoscopic versus percutaneous transhepatic biliary drainage in potentially resectable perihilar cholangiocarcinoma (DRAINAGE trial): design and rationale of a randomized controlled trial.", "gezien_archief", "protocol van de DRAINAGE-trial; de resultaten (Coelen et al., Lancet Gastroenterol Hepatol 2018) staan op de pagina"),
    ("10.3109/00365521.2015.1057219", None, "Partially covered versus uncovered self-expandable nitinol stents with anti-migration properties for the palliation of malignant distal biliary obstruction: A randomized controlled trial", "gezien_archief", "endoscopische RCT (103) gedeeltelijk gecoverd tegen ongecoverd bij distale obstructie: geen verschil in doorgankelijkheid of overleving; zelfde boodschap als de percutane RCT's van Dhondt et al. (2019) op de pagina"),
    ("10.4236/jct.2015.611106", None, "Metal Stenting with or without Endobiliary Radiofrequency Ablation for Unresectable Extrahepatic Cholangiocarcinoma", "afgewezen", "zwak bewijs: retrospectief (76), geen RCT zoals gescreend, ongecorrigeerd, klein verschil in doorgankelijkheid (9,5 tegen 8,4 maanden); RCT's en meta-analyses over RFA staan op de pagina"),
    ("10.1055/s-0034-1393090", None, "Palliation of unresectable cholangiocarcinoma: can we do more than merely drain?", "afgewezen", "redactioneel commentaar, geen eigen getallen"),
    ("10.7314/apjcp.2015.16.6.2543", "25824794", "Comparison of infection between internal-external and external percutaneous transhepatic biliary drainage in treating patients with malignant obstructive jaundice.", "afgewezen", "zwak bewijs: niet-gerandomiseerd (110), drainagetype gekozen naar passeerbaarheid van de stenose (confounding by indication); overlapt met hetzelfde cohort (APJCP 2014, 42)"),
    ("10.1055/s-0034-1398796", "25965985", "Percutaneous transhepatic cholangiography and drainage using extravascular contrast enhanced ultrasound.", "afgewezen", "zwak bewijs: technische haalbaarheid (38), benigne en maligne gemengd, geen klinische uitkomstvergelijking"),
    ("10.1007/s10620-015-3547-6", "25648642", "Percutaneous Intraluminal Radiofrequency Ablation for Malignant Extrahepatic Biliary Obstruction: A Safe and Feasible Method.", "gezien_archief", "retrospectieve percutane RFA-serie (47) zonder controlegroep; Kong et al. (Surg Endosc 2021, 150) en Cui et al. (BMC Gastroenterol 2024, gematcht) laten hetzelfde beter zien"),
    ("10.1177/2050640615571159", "26279839", "Emerging indications of endoscopic radiofrequency ablation.", "afgewezen", "review van endoscopische RFA, vooral slokdarm en maag; biliair alleen een studie van 64 patiënten, geen eigen getallen"),
    ("10.1111/den.12320", "25040581", "Comparison of percutaneous transhepatic biliary drainage and endoscopic biliary drainage in the management of malignant biliary tract obstruction: a meta-analysis.", "gezien_archief", "meta-analyse (8 studies, 692; drie RCT's) PTBD tegen endoscopisch: succes alleen beter na uitsluiten van uitschieters, minder cholangitis; achterhaald door Bian et al. (Front Oncol 2023, zes RCT's) en Moll et al. (Clinics 2023)"),
    ("10.1186/1477-7819-12-272", "25148939", "Percutaneous transhepatic and endoscopic biliary drainage for malignant biliary tract obstruction: a meta-analysis.", "gezien_archief", "meta-analyse van drie RCT's (183); succes van PTBD alleen beter na uitsluiten van Speer et al.; achterhaald door Bian et al. (Front Oncol 2023, zes RCT's)"),
    ("10.1007/s10620-014-3300-6", "25081224", "A comparative evaluation of EUS-guided biliary drainage and percutaneous drainage in patients with distal malignant biliary obstruction and failed ERCP.", "gezien_archief", "retrospectief (73) EUS-geleid tegen PTBD na mislukte ERCP, meer complicaties en reïnterventies na PTBD; dezelfde boodschap staat beter onderbouwd in de RCT van Lee et al. (Clin Gastroenterol Hepatol 2016) en Schmitz et al. (Endoscopy 2026)"),
    ("10.1111/den.12287", None, "Endoscopic management of benign biliary stricture: S hould we treat more aggressively?", "afgewezen", "geen oncologie: commentaar over benigne galwegstenose"),
    ("10.1016/j.jhep.2014.08.028", "25173969", "Lack of arterial hypervascularity at contrast-enhanced ultrasound should not define the priority for diagnostic work-up of nodules <2 cm.", "afgewezen", "buiten IR: diagnostiek van HCC-noduli met CEUS, geen galwegdrainage"),
    ("10.7314/apjcp.2014.15.21.9391", "25422230", "Internal-external percutaneous transhepatic biliary drainage for patients with malignant obstructive jaundice.", "afgewezen", "zwak bewijs: kleine serie (42) zonder vergelijkingsarm; zelfde cohort als APJCP 2015 (110)"),
    ("10.5754/hge12324", "22641110", "Percutaneous transhepatic biliary stenting vs. surgical bypass in advanced malignant biliary obstruction: cost- effectiveness analysis.", "uitgesteld", "enige RCT percutane stent tegen chirurgische bypass (142), maar geen intention-to-treat (7 mislukte stentplaatsingen buiten de analyse) en noemers die niet kloppen (vroege complicaties 3/75 bij een groep van 70); getallen niet betrouwbaar genoeg zonder volledige tekst"),
    ("10.1038/ajg.2013.305", None, "Covered Self-Expandable Metal Stents With an Anti-Migration System Improve Patency Duration Without Increased Complications Compared With Uncovered Stents for Distal Biliary Obstruction Caused by Pancreatic Carcinoma: A Randomized Multicenter Trial", "afgewezen", "verkeerde populatie: endoscopische RCT (120) bij pancreascarcinoom; gecoverde stent langer doorgankelijk (219 tegen 167 dagen gemiddeld), overleving gelijk; genoemd in verslag"),
    ("10.1155/2013/910897", "23690775", "Safety and efficacy of radiofrequency ablation in the management of unresectable bile duct and pancreatic cancer: a novel palliation technique.", "afgewezen", "zwak bewijs: pilot (20) zonder controlegroep, geen RCT zoals gescreend; alleen stricturdiameter als uitkomst"),
    ("10.1055/s-0033-1355552", "24142437", "Single-phase percutaneous recanalization of malignant bile duct obstructions with a covered stent graft.", "gezien_archief", "kleine percutane serie (32) met ePTFE-FEP-stent na mislukte ERCP; de gerandomiseerde trials van Dhondt et al. (2019) met dezelfde stent staan op de pagina"),
    ("10.1016/j.jvir.2013.02.021", "23707094", "Prognostic utility of serum neopterin in obstructive jaundice secondary to malignant lesions treated by percutaneous transhepatic biliary drainage.", "afgewezen", "buiten de vraag: biomarkerstudie (47), geen uitkomst van de drainage zelf; 30-dagensterfte 15% wel genoteerd"),
    ("10.1097/mcg.0b013e31825f264c", "22810111", "Biliary drainage in patients with unresectable, malignant obstruction where ERCP fails: endoscopic ultrasonography-guided choledochoduodenostomy versus percutaneous drainage.", "gezien_archief", "kleine RCT (25) EUS-choledochoduodenostomie tegen PTBD, geen verschillen; opgenomen in de meta-analyse van Miller et al. (Endosc Int Open 2019) en overtroffen door de RCT van Lee et al. (2016)"),
    ("10.5754/hge11693", "22115804", "Improvement of percutaneous transhepatic biliary internal-external drainage and its initial experience in patients with malignant obstruction of the upper biliary tree.", "afgewezen", "zwak bewijs: kleine RCT (43) met eigen katheteraanpassing, toewijzing 'by the doctors', alleen infectie als harde uitkomst"),
    ("10.1016/j.brachy.2012.06.002", "23186613", "Evaluation of high-dose-rate intraluminal brachytherapy by percutaneous transhepatic biliary drainage in the palliative management of malignant biliary obstruction--a pilot study.", "afgewezen", "zwak bewijs: pilot (18) zonder controlegroep"),
    ("10.1007/s10620-012-2272-7", "22732833", "Management of occluded metal stents in malignant biliary obstruction: similar outcomes with second metal stents compared to plastic stents.", "gezien_archief", "systematische review van tien retrospectieve, vooral endoscopische studies over afgesloten SEMS; geen verschil tweede SEMS tegen plastic; heterogeen en zwak, voegt niets toe"),
    ("10.1007/s00270-012-0529-3", "23232859", "Percutaneous intraductal radiofrequency ablation is a safe treatment for malignant biliary obstruction: feasibility and early results.", "gezien_archief", "eerste percutane endobiliaire RFA bij de mens (39), korte follow-up, co-auteur is ontwikkelaar van de katheter; mijlpaal, maar Kong et al. (Surg Endosc 2021, 150) en Cui et al. (2024) laten de uitkomsten beter zien"),
    ("10.1007/s10620-011-1961-y", "22057240", "Levels of evidence in endoscopic ultrasonography: a systematic review.", "afgewezen", "buiten IR: bibliometrische review van EUS-literatuur"),
    ("10.1007/s00270-010-9880-4", "20467870", "Percutaneous palliation of pancreatic head cancer: randomized comparison of ePTFE/FEP-covered versus uncovered nitinol biliary stents.", "gezien_archief", "percutane RCT (80) bij pancreaskopcarcinoom: gecoverd langer primair doorgankelijk (234 tegen 166 dagen, p=0,007), overleving niet verschillend; andere populatie dan de pagina en de grotere latere infrahilaire RCT (Dhondt et al., J Vasc Interv Radiol 2019, 154) vond geen voordeel; genoemd in verslag"),
]

WACHT = [
    ("10.1016/j.gie.2015.03.1980", "Self-expandable metal stents versus plastic stents for malignant biliary obstruction: a meta-analysis", "geen abstract in de bestanden (Gastrointest Endosc 2015, waarschijnlijk congresabstract)"),
    ("10.1016/j.jvir.2013.12.113", "Comparison of the efficacy of covered and uncovered self-expandable metallic stent in inoperable malignant common bile duct obstruction: a randomized trial", "geen abstract in de bestanden (J Vasc Interv Radiol 2014, waarschijnlijk congresabstract)"),
    ("10.1016/j.jvir.2014.05.021", "Comparison of the Efficacy of Covered versus Uncovered Metallic Stents in Treating Inoperable Malignant Common Bile Duct Obstruction: A Randomized Trial", "geen abstract in de bestanden (J Vasc Interv Radiol 2014, RCT gecoverd tegen ongecoverd)"),
    ("10.1007/s12664-013-0413-3", "Bilateral and unilateral stenting for malignant hilar obstruction: A systematic review and meta-analysis", "geen abstract in de bestanden (Indian J Gastroenterol 2013)"),
]

CONGRES = [
    ("10.1016/j.jvir.2011.01.068", "Abstract No. 61: Percutaneous palliation of malignant infrahilar biliary obstruction with covered versus non covered biliary stents: Results of a prospective randomized trial", "congresabstract zonder tekst in de bestanden; de volledige infrahilaire RCT (Dhondt et al., J Vasc Interv Radiol 2019) staat op de pagina"),
    ("10.1016/j.jvir.2009.12.214", "Abstract No. 67: Percutaneous palliation of non-primary malignant biliary obstruction with covered versus non-covered stents: Preliminary results of a prospective randomized trial", "congresabstract met voorlopige resultaten, zonder tekst in de bestanden; niet te verifiëren"),
    ("10.1016/j.jvir.2009.12.215", "Abstract No. 68: Covered versus non-covered biliary stents in percutaneous palliation of primary malignant biliary obstruction: Results of a prospective randomized trial", "congresabstract zonder tekst in de bestanden; niet te verifiëren"),
]

EXTRA_POP = {
    "frontiersin.org/journals/oncology/articles/10.3389/fonc.2023.1077794/full": {
        "geen": True,
        "bewijs": ["Impact of endobiliary radiofrequency ablation on survival of patients with unresectable cholangiocarcinoma: a narrative review"],
        "door": DOOR,
    }
}

# ---------------------------------------------------------------- tekstwijzigingen (vgl_sam in res_groepen)
TEKST = {
    ("pall", "b"): {
        "nl": "Tegen ERCP <span class=\"irplus\">vaker technisch succes (OR 0,31 voor ERCP) en minder pancreatitis (OR 5,29 voor ERCP)</span> (Bian et al., Front Oncol 2023); bij palliatief perihilair CCA minder cholangitis (Moll et al., Clinics 2023). Tegen EUS-geleide drainage meer complicaties: 31,2% tegen 8,8% in een RCT (Lee et al., Clin Gastroenterol Hepatol 2016) en OR 0,33 voor EUS (J Laparoendosc Adv Surg Tech 2022).",
        "en": "Against ERCP <span class=\"irplus\">more technical success (OR 0.31 for ERCP) and less pancreatitis (OR 5.29 for ERCP)</span> (Bian et al., Front Oncol 2023); in palliative perihilar CCA less cholangitis (Moll et al., Clinics 2023). Against EUS-guided drainage more complications: 31.2% versus 8.8% in an RCT (Lee et al., Clin Gastroenterol Hepatol 2016) and OR 0.33 for EUS (J Laparoendosc Adv Surg Tech 2022).",
    },
    ("pall", "h"): {
        "nl": "Na mislukte ERCP meer stent- of katheterdisfunctie na PTBD (RR 0,37 voor EUS; Miller et al., Endosc Int Open 2019) en meer reïnterventies: gemiddeld 0,93 tegen 0,34 ongeplande (Lee et al., Clin Gastroenterol Hepatol 2016) en 0,31 tegen 0,03 binnen 30 dagen (Schmitz et al., Endoscopy 2026).",
        "en": "After failed ERCP more stent or catheter dysfunction after PTBD (RR 0.37 for EUS; Miller et al., Endosc Int Open 2019) and more reinterventions: on average 0.93 versus 0.34 unscheduled (Lee et al., Clin Gastroenterol Hepatol 2016) and 0.31 versus 0.03 within 30 days (Schmitz et al., Endoscopy 2026).",
    },
    ("preop", "k"): {
        "nl": "In de enige RCT meer sterfte na percutane drainage, terwijl endoscopische drainage vaker moest worden aangevuld; observationele studies over overleving en entmetastasen spreken elkaar tegen.",
        "en": "In the only RCT higher mortality after percutaneous drainage, while endoscopic drainage more often needed additional drainage; observational studies on survival and seeding metastasis contradict each other.",
    },
    ("preop", "o"): {
        "nl": "Sterfte 41% tegen 11% (p=0,03; Coelen et al., Lancet Gastroenterol Hepatol 2018). Gematcht cohort: kortere overleving na resectie en meer entmetastasen na percutane drainage (p=0,018 en p=0,005; Komaya et al., Surgery 2017). Gecorrigeerd voor propensity score daarentegen geen verschil in overleving (HR 1,05) of entmetastasen (3,4% tegen 2,7%), met postoperatieve sterfte uitgesloten (Wiggers et al., Ann Surg Oncol 2015).",
        "en": "Mortality 41% versus 11% (p=0.03; Coelen et al., Lancet Gastroenterol Hepatol 2018). Matched cohort: shorter survival after resection and more seeding metastasis after percutaneous drainage (p=0.018 and p=0.005; Komaya et al., Surgery 2017). Propensity-adjusted, by contrast, no difference in survival (HR 1.05) or seeding metastasis (3.4% versus 2.7%), with postoperative deaths excluded (Wiggers et al., Ann Surg Oncol 2015).",
    },
}


def main():
    with open("content.json", encoding="utf-8") as f:
        d = json.load(f)
    card = d["cards"][KAART]
    tw = 0
    for o in OPNAMES:
        url = "https://doi.org/" + o["doi"]
        key = norm(url)
        for taal in ("nl", "en"):
            c = card[taal]
            bestaand = {norm(r[2]) for r in c["core"] + c["latest"]}
            if key not in bestaand:
                c[o["lijst"]].append([o["titel"], o["blad"], url, o[taal], o["sort"], o["auteur"], o["bk"]])
            if "groep" in o:
                c.setdefault("vgl_res", {})[key] = o["vgl_" + taal]
                c.setdefault("vgl_pop", {})[key] = o["groep"]
    for (gid, veld), t in TEKST.items():
        for taal in ("nl", "en"):
            for g in card[taal]["res_groepen"]:
                if g["id"] == gid:
                    vs = g["vgl_sam"]["drainage|endoscopisch"]
                    if vs.get(veld) != t[taal]:
                        vs[veld] = t[taal]
                        if taal == "nl":
                            tw += 1
    # nl en en even lang en in dezelfde volgorde
    for lst in ("guides", "core", "latest", "ongoing"):
        assert len(card["nl"][lst]) == len(card["en"][lst]), lst
        assert [norm(r[2]) for r in card["nl"][lst]] == [norm(r[2]) for r in card["en"][lst]], lst
    d["bijgewerkt"] = DATUM
    with open("content.json", "w", encoding="utf-8") as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        f.write("\n")

    # populatie
    with open("pipeline/populatie-correcties.json", encoding="utf-8") as f:
        pc = json.load(f)
    for o in OPNAMES:
        v = dict(o["pop"])
        v["door"] = DOOR
        pc["pubs"][norm("https://doi.org/" + o["doi"])] = v
    for k, v in EXTRA_POP.items():
        pc["pubs"].setdefault(k, v)
    with open("pipeline/populatie-correcties.json", "w", encoding="utf-8") as f:
        json.dump(pc, f, ensure_ascii=False, indent=1)
        f.write("\n")

    # gezien
    with open("pipeline/gezien.json", encoding="utf-8") as f:
        gz = json.load(f)
    al = {(x.get("doi") or "").lower() for x in gz}

    def voeg(doi, pmid, titel, besluit, reden):
        if doi.lower() in al:
            return
        e = {"doi": doi, "titel": titel, "datum": DATUM, "kaart": KAART, "besluit": besluit, "reden": reden, "bron": "archief"}
        if pmid:
            e["pmid"] = pmid
        gz.append(e)
        al.add(doi.lower())

    pmids = {"10.1016/j.cgh.2015.12.032": "26748220", "10.1245/s10434-015-4676-z": "26122370",
             "10.1016/j.jvir.2016.02.035": "27241392", "10.1007/s00464-013-3232-9": "24196547"}
    for o in OPNAMES:
        voeg(o["doi"], pmids[o["doi"]], o["titel"], "opgenomen", o["reden"])
    for doi, pmid, titel, besluit, reden in BESLUITEN:
        voeg(doi, pmid, titel, besluit, reden)
    for doi, titel, reden in WACHT:
        voeg(doi, None, titel, "wacht_op_index", reden)
    for doi, titel, reden in CONGRES:
        voeg(doi, None, titel, "afgewezen", reden)
    with open("pipeline/gezien.json", "w", encoding="utf-8") as f:
        json.dump(gz, f, ensure_ascii=False, indent=1)
        f.write("\n")

    n = len(OPNAMES) + len(BESLUITEN) + len(WACHT) + len(CONGRES)
    print("beoordeeld", n, "opgenomen", len(OPNAMES), "tekstwijzigingen (nl-velden gewijzigd deze run)", tw)


if __name__ == "__main__":
    main()
