#!/usr/bin/env python3
# Kaartenronde 2026-12-24 (tweede run), pagina cca-biliair (galwegdrainage en endobiliaire RFA).
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de abstracts in het repo):
# - Speer et al., Lancet 1987 (10.1016/s0140-6736(87)92733-4): data/archief/screening (PMID 2439854).
# - Inamdar et al., JAMA Oncol 2016 (10.1001/jamaoncol.2015.3670): data/archief/screening/2016.json.
# - Lubbe et al., HPB 2022 (10.1016/j.hpb.2022.09.005): data/archief/screening/2022.json.
# - Baş et al., J Clin Med 2026 (10.3390/jcm15114146): data/bronnen/nieuw.json.
# - Inoue et al., Endosc Int Open 2026 (10.1055/a-2900-1143): data/bronnen/nieuw.json.
# - RACCOON-protocol (Trials 2026) en CARP-protocol (BMC Gastroenterol 2026): data/bronnen/nieuw.json.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'cca-biliair'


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
SPEER = 'https://doi.org/10.1016/S0140-6736(87)92733-4'
INAMDAR = 'https://doi.org/10.1001/jamaoncol.2015.3670'
LUBBE = 'https://doi.org/10.1016/j.hpb.2022.09.005'
BAS = 'https://doi.org/10.3390/jcm15114146'
INOUE = 'https://doi.org/10.1055/a-2900-1143'

nieuw = [
    ('core',
     ["Randomised trial of endoscopic versus percutaneous stent insertion in malignant obstructive jaundice",
      "The Lancet · 1987", SPEER,
      "<b>Opzet:</b> gerandomiseerde trial bij patiënten met een maligne galwegobstructie die niet geschikt waren voor een open operatie: endoscopische stentplaatsing via de papil tegen percutane stentplaatsing; analyse na 75 patiënten. <b>Resultaten:</b> endoscopisch vaker verlichting van de geelzucht (81% versus 61%; p=0,017) en een lagere 30-dagensterfte (15% versus 33%; p=0,016). De hogere sterfte na percutane stentplaatsing kwam door complicaties van de leverpunctie (bloeding en gallekkage). <b>Kanttekening:</b> historisch (1987): percutane stentplaatsing in één sessie met de techniek van toen, zonder huidige metalen stents en beeldgeleiding; voor huidige vergelijkingen weegt de meta-analyse van Bian et al. (zes RCT's) zwaarder. Voor de percutane route de meest ongunstige RCT.",
      198707, None, {"d": "rct", "n": 75, "cmp": 1, "t": "A"}],
     ["Randomised trial of endoscopic versus percutaneous stent insertion in malignant obstructive jaundice",
      "The Lancet · 1987", SPEER,
      "<b>Design:</b> randomised trial in patients with malignant biliary obstruction unfit for open surgery: endoscopic stent insertion via the papilla versus percutaneous stent insertion; analysis after 75 patients. <b>Results:</b> endoscopic insertion more often relieved jaundice (81% versus 61%; p=0.017) and had lower 30-day mortality (15% versus 33%; p=0.016). The higher mortality after percutaneous stents was due to complications of liver puncture (haemorrhage and bile leaks). <b>Caveat:</b> historical (1987): one-stage percutaneous stenting with the technique of the time, without current metal stents and image guidance; for current comparisons the meta-analysis by Bian et al. (six RCTs) weighs more. The most unfavourable RCT for the percutaneous route.",
      198707, None, {"d": "rct", "n": 75, "cmp": 1, "t": "A"}]),
    ('latest',
     ["Comparison of Adverse Events for Endoscopic vs Percutaneous Biliary Drainage in the Treatment of Malignant Biliary Tract Obstruction in an Inpatient National Cohort",
      "JAMA Oncology · 2016", INAMDAR,
      "<b>Opzet:</b> retrospectieve analyse van de Amerikaanse National Inpatient Sample (2007 tot 2009), representatief voor gemeenschaps- en academische ziekenhuizen: 7445 patiënten met ERCP en 1690 met percutane transhepatische drainage (PTBD) voor een maligne galwegobstructie; eindpunt proceduregebonden complicaties. <b>Resultaten:</b> complicaties bij 12,3% na PTBD tegen 8,6% na ERCP (p<0,001). Bij pancreascarcinoom 6,2% tegen 2,9% (OR voor ERCP 0,46). Bij cholangiocarcinoom 4,2% tegen 2,6% (OR 0,62; p=0,10, niet significant); in centra met weinig percutane drainages 5,7% tegen 2,5% (OR 2,28; p=0,04), in centra met veel percutane drainages gelijk (3,5% tegen 3,0%; p=0,68). <b>Kanttekening:</b> administratieve gegevens zonder klinische details over obstructieniveau en indicatie, zodat selectie (PTBD bij hoge of moeilijke obstructie) kan meespelen. <b>Betekenis:</b> ongunstig voor de percutane route, maar bij cholangiocarcinoom bepaalt het volume van het centrum het verschil.",
      201603, "Inamdar et al.", {"d": "retro", "n": 9135, "cmp": 1, "mc": 1, "t": "A"}],
     ["Comparison of Adverse Events for Endoscopic vs Percutaneous Biliary Drainage in the Treatment of Malignant Biliary Tract Obstruction in an Inpatient National Cohort",
      "JAMA Oncology · 2016", INAMDAR,
      "<b>Design:</b> retrospective analysis of the US National Inpatient Sample (2007 to 2009), representative of community and tertiary hospitals: 7445 patients with ERCP and 1690 with percutaneous transhepatic biliary drainage (PTBD) for malignant biliary obstruction; endpoint procedure-related adverse events. <b>Results:</b> adverse events in 12.3% after PTBD versus 8.6% after ERCP (p<0.001). In pancreatic cancer 6.2% versus 2.9% (OR for ERCP 0.46). In cholangiocarcinoma 4.2% versus 2.6% (OR 0.62; p=0.10, not significant); in centres performing few percutaneous drainages 5.7% versus 2.5% (OR 2.28; p=0.04), in high-volume percutaneous centres similar (3.5% versus 3.0%; p=0.68). <b>Caveat:</b> administrative data without clinical detail on level of obstruction and indication, so selection (PTBD for high or difficult obstruction) may play a role. <b>Significance:</b> unfavourable for the percutaneous route, but in cholangiocarcinoma centre volume determines the difference.",
      201603, "Inamdar et al.", {"d": "retro", "n": 9135, "cmp": 1, "mc": 1, "t": "A"}]),
    ('latest',
     ["Endoscopic versus percutaneous intervention for palliation in malignant hilar bile duct obstruction - A comparative cohort study",
      "HPB · 2022", LUBBE,
      "<b>Opzet:</b> retrospectieve vergelijking in twee academische ziekenhuizen (2015 tot 2020) bij 293 patiënten met palliatieve drainage van een maligne hilaire obstructie: endoscopisch (ERC, 153) tegen percutaan transhepatisch (PTC, 140), per Bismuth-Corlette-type. <b>Resultaten:</b> toegang lukte vaker percutaan (97,2% versus 83,5%; p<0,001); technisch succes (99,3% versus 98,3%) en therapeutisch succes (73,3% versus 81,7%; p=0,242) gelijk. Het therapeutisch succes duurde na ERC langer (winst 3 maanden; p=0,006). Cholangitis gelijk (24,7% versus 21,4%), pancreatitis alleen na ERC (0% versus 9,4%; p<0,001), proceduregebonden sterfte vaker na PTC (15,8% versus 6,0%; p<0,001). <b>Kanttekening:</b> niet gerandomiseerd en niet gecorrigeerd; PTC werd vermoedelijk vaker gekozen bij complexere stricturen. <b>Betekenis:</b> bij hilaire obstructie lukt de percutane toegang vaker, maar de endoscopische drainage was duurzamer, met minder proceduregebonden sterfte.",
      202212, "Lubbe et al.", {"d": "retro", "n": 293, "cmp": 1, "mc": 1, "t": "B"}],
     ["Endoscopic versus percutaneous intervention for palliation in malignant hilar bile duct obstruction - A comparative cohort study",
      "HPB · 2022", LUBBE,
      "<b>Design:</b> retrospective comparison at two academic hospitals (2015 to 2020) in 293 patients undergoing palliative drainage of malignant hilar obstruction: endoscopic (ERC, 153) versus percutaneous transhepatic (PTC, 140), by Bismuth-Corlette type. <b>Results:</b> access succeeded more often percutaneously (97.2% versus 83.5%; p<0.001); technical success (99.3% versus 98.3%) and therapeutic success (73.3% versus 81.7%; p=0.242) similar. Therapeutic success lasted longer after ERC (gain of 3 months; p=0.006). Cholangitis similar (24.7% versus 21.4%), pancreatitis only after ERC (0% versus 9.4%; p<0.001), procedure-related deaths more frequent after PTC (15.8% versus 6.0%; p<0.001). <b>Caveat:</b> non-randomised and unadjusted; PTC was probably chosen more often for complex strictures. <b>Significance:</b> in hilar obstruction percutaneous access succeeds more often, but endoscopic drainage was more durable, with fewer procedure-related deaths.",
      202212, "Lubbe et al.", {"d": "retro", "n": 293, "cmp": 1, "mc": 1, "t": "B"}]),
    ('latest',
     ["Initial Biliary Drainage in Unresectable Bismuth Type III Malignant Hilar Obstruction: Comparative Effectiveness of ERCP and PTBD According to Drainage Adequacy in a Retrospective Two-Center Study",
      "Journal of Clinical Medicine · 2026", BAS,
      "<b>Opzet:</b> retrospectieve studie in twee centra bij 199 patiënten met een niet-resectabele maligne hilaire obstructie Bismuth type III: eerste drainage met ERCP (102) of PTBD (97); adequate drainage gedefinieerd als decompressie van minstens 50% van de niet-atrofische lever. <b>Resultaten:</b> PTBD gaf vaker een adequate drainage (p=0,006); de biochemische respons was numeriek hoger na PTBD, maar in de multivariabele analyse bepaalde de adequaatheid van de drainage, niet de route, het succes. Na ERCP vaker en sneller een reïnterventie (p<0,001). Na PTBD vaker cholangitis en meer pijn; pancreatitis alleen na ERCP. Sterfte na 30 dagen en 1 jaar gelijk. <b>Kanttekening:</b> niet gerandomiseerd; het abstract geeft geen percentages per arm. <b>Betekenis:</b> bij Bismuth III lijkt adequate drainage belangrijker dan de route; de percutane route haalt die vaker.",
      202605, "Baş et al.", {"d": "retro", "n": 199, "cmp": 1, "mc": 1, "t": "C"}],
     ["Initial Biliary Drainage in Unresectable Bismuth Type III Malignant Hilar Obstruction: Comparative Effectiveness of ERCP and PTBD According to Drainage Adequacy in a Retrospective Two-Center Study",
      "Journal of Clinical Medicine · 2026", BAS,
      "<b>Design:</b> retrospective two-centre study in 199 patients with unresectable malignant hilar obstruction Bismuth type III: initial drainage by ERCP (102) or PTBD (97); adequate drainage defined as decompression of at least 50% of the non-atrophic liver. <b>Results:</b> PTBD more often achieved adequate drainage (p=0.006); biochemical response was numerically higher after PTBD, but in multivariable analysis drainage adequacy, not the route, determined success. Reinterventions were more frequent and earlier after ERCP (p<0.001). More cholangitis and pain after PTBD; pancreatitis only after ERCP. Mortality at 30 days and 1 year similar. <b>Caveat:</b> non-randomised; the abstract gives no percentages per arm. <b>Significance:</b> in Bismuth III adequate drainage seems more important than the route; the percutaneous route achieves it more often.",
      202605, "Baş et al.", {"d": "retro", "n": 199, "cmp": 1, "mc": 1, "t": "C"}]),
    ('latest',
     ["Determinants of Survival Benefit From Endobiliary Radiofrequency Ablation for Extrahepatic Cholangiocarcinoma According to Tumor Stage, Systemic Therapy, and Session Number",
      "Endoscopy International Open · 2026", INOUE,
      "<b>Opzet:</b> retrospectieve multicentrische studie bij 336 patiënten met een niet-resectabel extrahepatisch cholangiocarcinoom en endoscopische stentplaatsing met (121) of zonder (215) endobiliaire RFA; primair eindpunt totale overleving, apart voor patiënten met en zonder metastasen op afstand. <b>Resultaten:</b> zonder metastasen langere overleving met RFA (mediaan 527 versus 300 dagen; p<0,001), zowel met systemische therapie (611 versus 344 dagen; p=0,005) als zonder (415 versus 282 dagen; p=0,040). Twee of meer sessies: 573 dagen, één sessie 426 dagen, geen RFA 300 dagen (p=0,002). Met metastasen geen overlevingswinst, behalve bij meerdere sessies met systemische therapie (274 versus 163 dagen; p=0,044). Complicaties vergelijkbaar. <b>Kanttekening:</b> niet gerandomiseerd; het abstract noemt geen correctie voor verschillen tussen de groepen, en wie vaker RFA kreeg leefde ook langer (immortal time). <b>Betekenis:</b> het eerste cohort waarin de overlevingswinst ook met systemische therapie wordt gezien; de RCT's met metalen stents vonden die niet.",
      202606, "Inoue et al.", {"d": "retro", "n": 336, "cmp": 1, "mc": 1, "t": "C"}],
     ["Determinants of Survival Benefit From Endobiliary Radiofrequency Ablation for Extrahepatic Cholangiocarcinoma According to Tumor Stage, Systemic Therapy, and Session Number",
      "Endoscopy International Open · 2026", INOUE,
      "<b>Design:</b> retrospective multicentre study in 336 patients with unresectable extrahepatic cholangiocarcinoma and endoscopic stenting with (121) or without (215) endobiliary RFA; primary endpoint overall survival, analysed separately for patients with and without distant metastases. <b>Results:</b> without metastases longer survival with RFA (median 527 versus 300 days; p<0.001), both with systemic therapy (611 versus 344 days; p=0.005) and without (415 versus 282 days; p=0.040). Two or more sessions: 573 days, one session 426 days, no RFA 300 days (p=0.002). With metastases no survival benefit, except with multiple sessions combined with systemic therapy (274 versus 163 days; p=0.044). Adverse events comparable. <b>Caveat:</b> non-randomised; the abstract mentions no adjustment for differences between groups, and those who received more RFA sessions also lived longer (immortal time). <b>Significance:</b> the first cohort showing the survival benefit also with systemic therapy; the RCTs with metal stents did not find it.",
      202606, "Inoue et al.", {"d": "retro", "n": 336, "cmp": 1, "mc": 1, "t": "C"}]),
]


for lijst, rn, re_ in nieuw:
    bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
    if norm(rn[2]) in bestaand:
        continue
    # rn[5] is None als de auteur niet op een gelezen record stond (Speer 1987)
    nl[lijst].append(rn)
    en[lijst].append(re_)

# Lopende studies: RACCOON en CARP (protocollen in data/bronnen/nieuw.json)
ONG = [
    (["RACCOON: Endobiliary radiofrequency ablation for malignant biliary obstruction due to perihilar cholangiocarcinoma",
      "Trials (protocol) · 2026 · NCT05546372", "https://clinicaltrials.gov/study/NCT05546372",
      "<b>Opzet:</b> internationale, multicentrische gerandomiseerde superioriteitstrial bij patiënten met een pathologisch bewezen, inoperabel perihilair cholangiocarcinoom: endobiliaire RFA plus ongecoverde metalen stent tegen alleen de stent (1:1), gestratificeerd naar één of meer stents; exclusie bij actieve cholangitis, leverabces of levensverwachting onder 3 maanden. Primair eindpunt stent-doorgankelijkheid tot recidiverende obstructie; daarnaast reïnterventies, de noodzaak van blijvende percutane drainage, kwaliteit van leven en overleving. <b>Doel:</b> de eerste RCT specifiek bij perihilair cholangiocarcinoom met metalen stents, de groep waarin de bestaande RCT's elkaar tegenspreken. <b>Status:</b> protocol gepubliceerd in Trials (november 2026); registerstatus in deze ronde niet nagekeken.",
      202611],
     ["RACCOON: Endobiliary radiofrequency ablation for malignant biliary obstruction due to perihilar cholangiocarcinoma",
      "Trials (protocol) · 2026 · NCT05546372", "https://clinicaltrials.gov/study/NCT05546372",
      "<b>Design:</b> international, multicentre randomised superiority trial in patients with pathologically proven, inoperable perihilar cholangiocarcinoma: endobiliary RFA plus uncovered metal stent versus stent alone (1:1), stratified by one or multiple stents; exclusion for active cholangitis, liver abscess or life expectancy below 3 months. Primary endpoint stent patency until recurrent obstruction; also reinterventions, the need for permanent percutaneous drainage, quality of life and survival. <b>Aim:</b> the first RCT specifically in perihilar cholangiocarcinoma with metal stents, the group in which existing RCTs contradict each other. <b>Status:</b> protocol published in Trials (November 2026); registry status not checked in this round.",
      202611]),
    (["CARP: Cholangiocarcinoma with Radiofrequency Ablation or Photodynamic Therapy",
      "BMC Gastroenterology (protocol) · 2026 · NCT05551299", "https://clinicaltrials.gov/study/NCT05551299",
      "<b>Opzet:</b> multicentrische gerandomiseerde trial bij 258 patiënten met een niet-operabel hilair cholangiocarcinoom: endobiliaire fotodynamische therapie tegen endobiliaire RFA (1:1), beide naast de standaardbehandeling; primair eindpunt totale overleving, daarnaast kwaliteit van leven, stent-doorgankelijkheid en complicaties. <b>Doel:</b> de eerste rechtstreekse gerandomiseerde vergelijking van de twee lokale endobiliaire technieken die ESMO nu experimenteel noemt. <b>Status:</b> protocol gepubliceerd in BMC Gastroenterology (december 2026); registerstatus in deze ronde niet nagekeken.",
      202612],
     ["CARP: Cholangiocarcinoma with Radiofrequency Ablation or Photodynamic Therapy",
      "BMC Gastroenterology (protocol) · 2026 · NCT05551299", "https://clinicaltrials.gov/study/NCT05551299",
      "<b>Design:</b> multicentre randomised trial in 258 patients with inoperable hilar cholangiocarcinoma: endobiliary photodynamic therapy versus endobiliary RFA (1:1), both in addition to standard therapy; primary endpoint overall survival, plus quality of life, stent patency and complications. <b>Aim:</b> the first head-to-head randomised comparison of the two local endobiliary techniques that ESMO currently calls investigational. <b>Status:</b> protocol published in BMC Gastroenterology (December 2026); registry status not checked in this round.",
      202612]),
]
for rn, re_ in ONG:
    if not any(norm(r[2]) == norm(rn[2]) for r in nl['ongoing']):
        # voor de live zoekopdracht (laatste item) invoegen
        pos = len(nl['ongoing'])
        if nl['ongoing'] and 'live' in nl['ongoing'][-1][1]:
            pos -= 1
        nl['ongoing'].insert(pos, rn)
        en['ongoing'].insert(pos, re_)

# ---------- 2. Tekstwijzigingen ----------
def groep(taal, gid):
    for g in taal['res_groepen']:
        if g['id'] == gid:
            return g

pn = groep(nl, 'pall')['vgl_sam']['drainage|endoscopisch']
pe = groep(en, 'pall')['vgl_sam']['drainage|endoscopisch']

# (1) pall o: vroege sterfte tegen endoscopische drainage (Speer 1987, Lubbe 2022)
vervang_veld(pn, 'o',
    "Geen verschil in overleving tussen percutane en EUS-geleide drainage bij distale obstructie (Schmitz et al., Endoscopy 2026).",
    "Geen verschil in overleving tussen percutane en EUS-geleide drainage bij distale obstructie (Schmitz et al., Endoscopy 2026). Tegen endoscopische drainage hogere vroege sterfte na percutane drainage: 30-dagensterfte 33% tegen 15% in de oudste RCT (Lancet 1987) en proceduregebonden sterfte 15,8% tegen 6,0% bij hilaire obstructie (niet gerandomiseerd; Lubbe et al., HPB 2022).")
vervang_veld(pe, 'o',
    "No difference in survival between percutaneous and EUS-guided drainage in distal obstruction (Schmitz et al., Endoscopy 2026).",
    "No difference in survival between percutaneous and EUS-guided drainage in distal obstruction (Schmitz et al., Endoscopy 2026). Against endoscopic drainage higher early mortality after percutaneous drainage: 30-day mortality 33% versus 15% in the oldest RCT (Lancet 1987) and procedure-related deaths 15.8% versus 6.0% in hilar obstruction (non-randomised; Lubbe et al., HPB 2022).")

# (2) pall b: complicaties in een landelijk cohort, afhankelijk van volume (Inamdar 2016)
vervang_veld(pn, 'b',
    "Tegen ERCP <span class=\"irplus\">vaker technisch succes (OR 0,31 voor ERCP) en minder pancreatitis (OR 5,29 voor ERCP)</span> (Bian et al., Front Oncol 2023); bij palliatief perihilair CCA minder cholangitis (Moll et al., Clinics 2023). Tegen EUS-geleide drainage meer complicaties: 31,2% tegen 8,8% in een RCT (Lee et al., Clin Gastroenterol Hepatol 2016) en OR 0,33 voor EUS (J Laparoendosc Adv Surg Tech 2022).",
    "Tegen ERCP <span class=\"irplus\">vaker technisch succes (OR 0,31 voor ERCP) en minder pancreatitis (OR 5,29 voor ERCP)</span> (Bian et al., Front Oncol 2023); bij palliatief perihilair CCA minder cholangitis (Moll et al., Clinics 2023). In een Amerikaans landelijk cohort meer complicaties dan na ERCP (12,3% tegen 8,6%); bij cholangiocarcinoom alleen in centra met weinig percutane drainages (5,7% tegen 2,5%), niet in centra met veel (3,5% tegen 3,0%) (Inamdar et al., JAMA Oncol 2016). Tegen EUS-geleide drainage meer complicaties: 31,2% tegen 8,8% in een RCT (Lee et al., Clin Gastroenterol Hepatol 2016) en OR 0,33 voor EUS (J Laparoendosc Adv Surg Tech 2022).")
vervang_veld(pe, 'b',
    "Against ERCP <span class=\"irplus\">more technical success (OR 0.31 for ERCP) and less pancreatitis (OR 5.29 for ERCP)</span> (Bian et al., Front Oncol 2023); in palliative perihilar CCA less cholangitis (Moll et al., Clinics 2023). Against EUS-guided drainage more complications: 31.2% versus 8.8% in an RCT (Lee et al., Clin Gastroenterol Hepatol 2016) and OR 0.33 for EUS (J Laparoendosc Adv Surg Tech 2022).",
    "Against ERCP <span class=\"irplus\">more technical success (OR 0.31 for ERCP) and less pancreatitis (OR 5.29 for ERCP)</span> (Bian et al., Front Oncol 2023); in palliative perihilar CCA less cholangitis (Moll et al., Clinics 2023). In a US national cohort more adverse events than after ERCP (12.3% versus 8.6%); in cholangiocarcinoma only in centres performing few percutaneous drainages (5.7% versus 2.5%), not in high-volume centres (3.5% versus 3.0%) (Inamdar et al., JAMA Oncol 2016). Against EUS-guided drainage more complications: 31.2% versus 8.8% in an RCT (Lee et al., Clin Gastroenterol Hepatol 2016) and OR 0.33 for EUS (J Laparoendosc Adv Surg Tech 2022).")

# (3) rfa n: overlevingswinst ook met systemische therapie in een retrospectief cohort (Inoue 2026)
rn_ = groep(nl, 'rfa')['vgl_sam']['ablatie+stent|stent']
re2 = groep(en, 'rfa')['vgl_sam']['ablatie+stent|stent']
vervang_veld(rn_, 'n',
    "Negen RCT's met verschillende stents, routes en tumoren; Gao et al. behandelden zonder systemische therapie. ESMO noemt de techniek experimenteel.",
    "Negen RCT's met verschillende stents, routes en tumoren; Gao et al. behandelden zonder systemische therapie. In een retrospectief cohort (336 patiënten) was de overleving zonder metastasen ook met systemische therapie langer na RFA (611 tegen 344 dagen; Inoue et al., Endosc Int Open 2026). ESMO noemt de techniek experimenteel.")
vervang_veld(re2, 'n',
    "Nine RCTs with different stents, routes and tumours; Gao et al. treated without systemic therapy. ESMO calls the technique investigational.",
    "Nine RCTs with different stents, routes and tumours; Gao et al. treated without systemic therapy. In a retrospective cohort (336 patients) survival without metastases was also longer after RFA with systemic therapy (611 versus 344 days; Inoue et al., Endosc Int Open 2026). ESMO calls the technique investigational.")

# (4) vgl_res voor de nieuwe vergelijkende publicaties, en vgl_pop
VR = [
    (norm(SPEER), 'pall',
     "RCT, 75 patiënten: endoscopisch vaker verlichting van de geelzucht (81% tegen 61%; p=0,017) en lagere 30-dagensterfte (15% tegen 33%; p=0,016), door bloeding en gallekkage na leverpunctie. Historisch.",
     "RCT, 75 patients: endoscopic insertion more often relieved jaundice (81% versus 61%; p=0.017) with lower 30-day mortality (15% versus 33%; p=0.016), due to haemorrhage and bile leaks after liver puncture. Historical."),
    (norm(INAMDAR), 'pall',
     "Landelijk cohort: complicaties 12,3% na PTBD tegen 8,6% na ERCP; bij cholangiocarcinoom alleen verschil in centra met weinig percutane drainages (5,7% tegen 2,5%).",
     "National cohort: adverse events 12.3% after PTBD versus 8.6% after ERCP; in cholangiocarcinoma a difference only in low-volume percutaneous centres (5.7% versus 2.5%)."),
    (norm(LUBBE), 'pall',
     "Hilair, 140 tegen 153: <span class=\"irplus\">toegang vaker geslaagd (97,2% tegen 83,5%)</span>, therapeutisch succes gelijk maar korter; proceduregebonden sterfte 15,8% tegen 6,0%.",
     "Hilar, 140 versus 153: <span class=\"irplus\">access more often successful (97.2% versus 83.5%)</span>, therapeutic success similar but shorter; procedure-related deaths 15.8% versus 6.0%."),
    (norm(BAS), 'pall',
     "Bismuth III, 97 tegen 102: <span class=\"irplus\">vaker adequate drainage en minder reïnterventies</span> na PTBD, maar meer cholangitis en pijn; sterfte gelijk. Retrospectief.",
     "Bismuth III, 97 versus 102: <span class=\"irplus\">more often adequate drainage and fewer reinterventions</span> after PTBD, but more cholangitis and pain; mortality similar. Retrospective."),
    (norm(INOUE), 'rfa',
     "Endoscopisch, 121 tegen 215, zonder metastasen: <span class=\"irplus\">mediane overleving 527 tegen 300 dagen</span>, ook met systemische therapie; met metastasen geen winst. Retrospectief.",
     "Endoscopic, 121 versus 215, without metastases: <span class=\"irplus\">median survival 527 versus 300 days</span>, also with systemic therapy; no benefit with metastases. Retrospective."),
]
for k, gid, tn, te in VR:
    nl['vgl_res'].setdefault(k, tn)
    en['vgl_res'].setdefault(k, te)
    nl['vgl_pop'].setdefault(k, gid)
    en['vgl_pop'].setdefault(k, gid)

# (5) cureren: twee vgl_res-regels boven 30 woorden inkorten (feiten blijven)
PIN = 'doi.org/10.1148/radiol.2243011517'
CHO = 'doi.org/10.1111/jgh.16442'
vervang_veld(nl['vgl_res'], PIN,
    "Percutane metalen stent tegen endoscopische plastic stent: <span class=\"irplus\">therapeutisch succes 71% tegen 42%</span> en mediane overleving 3,7 tegen 2,0 maanden, maar ernstige complicaties 61% tegen 35% (p=0,09). Stenttype en route verschillen tegelijk.",
    "Metalen stent percutaan tegen plastic stent endoscopisch: <span class=\"irplus\">therapeutisch succes 71% tegen 42%</span>, overleving 3,7 tegen 2,0 maanden; ernstige complicaties 61% tegen 35% (p=0,09). Stent en route verschillen.")
vervang_veld(en['vgl_res'], PIN,
    "Percutaneous metal stent versus endoscopic plastic stent: <span class=\"irplus\">therapeutic success 71% versus 42%</span> and median survival 3.7 versus 2.0 months, but major complications 61% versus 35% (p=0.09). Stent type and route differ at the same time.",
    "Percutaneous metal stent versus endoscopic plastic stent: <span class=\"irplus\">therapeutic success 71% versus 42%</span>, survival 3.7 versus 2.0 months; major complications 61% versus 35% (p=0.09). Stent and route differ.")
vervang_veld(nl['vgl_res'], CHO,
    "Hilair na mislukte ERCP, 18 tegen 24: technisch succes 94% tegen 100% en klinisch succes 83% tegen 83%; langere doorgankelijkheid na EUS (131 tegen 58,5 dagen; p=0,041) en minder reïnterventies (0,35 tegen 1,92; p=0,030).",
    "Hilair na mislukte ERCP, 24 PTBD tegen 18 EUS: succes gelijk; na EUS langere doorgankelijkheid (131 tegen 58,5 dagen; p=0,041) en minder reïnterventies (0,35 tegen 1,92; p=0,030).")
vervang_veld(en['vgl_res'], CHO,
    "Hilar after failed ERCP, 18 versus 24: technical success 94% versus 100% and clinical success 83% versus 83%; longer patency after EUS (131 versus 58.5 days; p=0.041) and fewer reinterventions (0.35 versus 1.92; p=0.030).",
    "Hilar after failed ERCP, 24 PTBD versus 18 EUS: success similar; after EUS longer patency (131 versus 58.5 days; p=0.041) and fewer reinterventions (0.35 versus 1.92; p=0.030).")

# (6) latest: follow-upgetal van Gonçalves et al. staat niet in het abstract (taak fe1b487d0b) en is niet geverifieerd
GON = 'link.springer.com/article/10.1007/s44343-026-00045-3'
for taal, zin in ((nl, " De mediane follow-up was 13 maanden (IQR 4 tot 19,8)."),
                  (en, " Median follow-up was 13 months (IQR 4 to 19.8).")):
    for r in taal['latest']:
        if norm(r[2]) == norm(GON) and zin in r[3]:
            r[3] = r[3].replace(zin, '')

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


BI = 'buiten IR: endoscopische drainage of stentkeuze zonder percutane of ablatieve arm'
CR = 'case report'
NR = 'zwak bewijs: narratief overzicht zonder eigen data'
CA = 'congresabstract zonder abstracttekst of volledige publicatie'
BK = 'buiten kaart'
NIEUW = [
    ('10.1007/s12029-026-01536-5', '42501210', 'Tools and Techniques of Endoscopic Radiofrequency Ablation in Pancreaticobiliary Diseases: A Narrative Review.', K, 'afgewezen', NR + ' (endoscopische RFA pancreas en galwegen)'),
    ('10.1186/s13063-026-10070-5', None, 'Endobiliary radiofrequency ablation for malignant biliary obstruction due to perihilar cholangiocarcinoma (RACCOON): study protocol for a randomised controlled trial', K, 'opgenomen', 'studieprotocol RCT RFA plus metalen stent tegen stent bij perihilair CCA (NCT05546372); opgenomen onder lopende studies'),
    ('10.3390/medicina62040611', '42075484', 'Percutaneous Transhepatic Endobiliary Microwave Ablation Before Stenting for Malignant Obstructive Jaundice: Evidence Synthesis and Preliminary Technical Experience.', K, 'afgewezen', 'zwak bewijs: narratief overzicht met voorlopige technische ervaring, geen gepoolde getallen; endobiliaire microwave nog zonder vergelijkende studie'),
    ('10.1016/j.hpb.2026.08.277', None, 'Primary Percutaneous Stenting above the Ampulla versus Endoscopic Drainage for Unresectable Malignant Hilar Biliary Obstruction (TESLA RCT): A Multicenter Randomized Controlled Trial', K, 'wacht_op_index', 'abstract ontbreekt (congresabstract HPB 2026 over de TESLA-RCT); beoordelen zodra tekst of volledige publicatie er is, kan de pagina sterk veranderen'),
    ('10.1007/s00270-026-04513-4', '42310222', 'Commentary on Outcomes of Suprapapillary Versus Transpapillary Biliary Stent Placement for Palliation of Malignant Hilar Biliary Obstruction', K, 'afgewezen', 'commentaar zonder abstract bij een studie die al op de pagina staat'),
    ('10.1007/s00270-026-04618-w', '42778638', 'Toward a Common Language for Percutaneous Palliative Stenting of Malignant Hilar Biliary Obstruction: A Three-Domain Descriptor Framework', K, 'afgewezen', 'geen uitkomsten: terminologievoorstel, zonder abstract in de bestanden'),
    ('10.1186/s12876-026-05557-z', '43150032', 'Cholangiocarcinoma with Radiofrequency Ablation or Photodynamic Therapy (CARP) study: study protocol for a multi-center, randomized, controlled trial comparing endobiliary radiofrequency ablation and photodynamic therapy in patients with advanced perihilar cholangiocarcinomas.', K, 'opgenomen', 'studieprotocol RCT endobiliaire RFA tegen PDT bij hilair CCA (NCT05551299, 258 patienten); opgenomen onder lopende studies'),
    ('10.4274/dir.2026.264164', '42834613', 'Fluoroscopy-guided colorectal stent placement for distal malignant colorectal obstruction: a retrospective single-center study', None, 'afgewezen', BK + ': colorectale stent, 19 patienten'),
    ('10.1200/jco.2026.44.16_suppl.e16248', None, 'Self-expandable metallic versus plastic biliary stents in malignant biliary obstruction: A systematic review and meta-analysis.', K, 'afgewezen', 'congresabstract; endoscopische stentkeuze (metaal tegen plastic), al gedekt door ESMO-standpunt over metalen stents'),
    ('10.1002/btm2.70195', '42991204', 'Efficacy and safety of a self-expandable stent-based endobiliary radiofrequency ablation: A preclinical study.', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1055/a-2900-1143', '42592309', 'Determinants of Survival Benefit From Endobiliary Radiofrequency Ablation for Extrahepatic Cholangiocarcinoma According to Tumor Stage, Systemic Therapy, and Session Number.', K, 'opgenomen', 'retrospectief multicentrisch, 336 patienten: overlevingswinst RFA zonder metastasen ook met systemische therapie (611 tegen 344 dagen); latest, vgl_res en vgl_sam n'),
    ('10.1038/s41598-026-63289-2', '42477179', 'Stent-based and catheter-based endobiliary radiofrequency ablation for malignant biliary obstruction: an ex-vivo comparative study.', None, 'afgewezen', 'diermodel of preklinisch (ex vivo en fantoom)'),
    ('10.1016/j.hoc.2026.05.013', '42331687', 'Palliative Therapy for Liver and Biliary Neoplasms.', None, 'afgewezen', NR),
    ('10.1016/j.jvir.2026.108208', None, 'Abstract No. 190 ▪ FEATURED ABSTRACT Percutaneous Drainage of Malignant Biliary Obstruction Precluding Treatment: A Single-Center Experience', K, 'afgewezen', CA),
    ('10.1016/j.jvir.2026.108408', None, 'Abstract No. 500 A Clinical Application Study on Biliary Stent-Based Comprehensive Interventional Therapy for Advanced Pancreatic Cancer with Obstructive Jaundice', None, 'afgewezen', CA),
    ('10.1016/j.jvir.2026.108852', '42142833', 'Portal Vein Stent Placement in a Pancreatic Cancer Cohort: Outcomes and Predictors of Portal Stent Occlusion', None, 'afgewezen', BK + ': poortaderstent bij pancreascarcinoom'),
    ('10.1016/j.hpb.2026.04.456', '42144305', 'Microfibrillar collagen hemostat (Avitene™) can mimic peritoneal metastases after primary percutaneous bile duct stenting for malignant hilar obstruction', K, 'afgewezen', 'beschrijvende serie (21 patienten) over een valkuil bij exploratie na primaire percutane stent; geen uitkomstmaat'),
    ('10.1055/s-0046-1815905', None, 'Percutaneous Hepaticogastrostomy for Noninternalizable Malignant or Benign Biliary Strictures', K, 'afgewezen', 'geen getallen: techniekbeschrijving'),
    ('10.3389/fgstr.2026.1924075', '43141135', 'Endoscopic ultrasound in pancreatic ductal adenocarcinoma and chronic pancreatitis: from diagnosis to intervention.', None, 'afgewezen', NR),
    ('10.3791/74131', '42992699', 'Percutaneous Transhepatic Cholangioscopy: Technical Evolution and Expanding Clinical Roles.', K, 'afgewezen', NR + ' (cholangioscopie)'),
    ('10.1007/s00261-026-05755-z', '42696113', 'Machine Learning Models for Predicting Response to Percutaneous Transhepatic Biliary Drainage in Malignant Obstructive Jaundice: A Retrospective Cohort Study.', K, 'afgewezen', 'geen klinische uitkomst van de behandeling: predictiemodel (243 patienten, respons 25,9%)'),
    ('10.1007/s00330-026-12438-2', '41826765', 'Outcomes of percutaneous metallic stenting for malignant bilioenterostomy stricture: a retrospective single-center study of 368 patients', None, 'afgewezen', 'andere indicatie: stenose van een bilio-enterale anastomose na chirurgie'),
    ('10.1111/1754-9485.70123', '42151755', 'SpyGlass ‐Assisted Percutaneous Transhepatic Cholangioscopy for Benign and Malignant Biliary Strictures: A Retrospective Observational Study', K, 'afgewezen', 'zwak bewijs: eencentrumserie, 39 biopten; Goncalves et al. (68, multicentrisch) staat op de pagina'),
    ('10.3390/life16101759', '42942345', 'Comparative Outcomes of Ultrasound-Guided Versus Fluoroscopy-Guided Percutaneous Transhepatic Biliary Drainage (PTBD) Due to Malignant Obstructive Jaundice: A Single-Center Retrospective Analysis.', K, 'afgewezen', 'zwak bewijs: retrospectieve eencentrumvergelijking van punctietechniek (133 patienten), ongelijke toegangszijde'),
    ('10.3791/69363', '42546075', 'Endoscopic Radiofrequency Ablation Combined with Metal Stent Placement for Malignant Biliary Stricture.', None, 'afgewezen', 'techniekprotocol met een casus'),
    ('10.1016/j.hoc.2026.05.012', '42476720', 'Radiation Therapy for Liver and Biliary Tract Cancers.', None, 'afgewezen', NR),
    ('10.1016/j.hoc.2026.05.003', '42309946', 'Transhepatic Biliary Intervention for Malignant Biliary Obstruction.', K, 'afgewezen', NR + '; overzicht percutane galweginterventies'),
    ('10.22575/interventionalradiology.2026-0001', '42232795', 'Peritoneal Dissemination after Preoperative Percutaneous Transhepatic Portal Vein Embolization in Hilar Cholangiocarcinoma: A Rare but Serious Complication.', None, 'afgewezen', CR),
    ('10.1016/j.crad.2026.107246', '41643397', 'Antegrade cholangioscopy via a percutaneous transhepatic approach-initial single-center experience.', K, 'afgewezen', 'zwak bewijs: 13 patienten'),
    ('10.1016/j.ejro.2025.100722', '41568073', 'The consequences of percutaneous transhepatic biliary drainage (PTBD) in patients with tumoral obstructive jaundice: A retrospective study and review of literature.', K, 'afgewezen', 'zwak bewijs: retrospectief eencentrum (453); complicaties 4,6% en 0% sterfte na 90 dagen wijken sterk af van prospectieve series en zijn niet representatief'),
    ('10.1155/rrp/9346732', '41522302', 'Percutaneous Transhepatic Retrieval of Dysfunctional Plastic Biliary Stents.', None, 'afgewezen', 'zwak bewijs: 36 patienten, techniek'),
    ('10.1002/deo2.70489', '43214620', 'Comparison of 6-mm and 10-mm Fully Covered Self-Expandable Metal Stents and Plastic Stents for Preoperative Biliary Drainage in Pancreatic Cancer: A Multicenter Retrospective Cohort Study.', None, 'afgewezen', BI),
    ('10.14309/crj.0000000000002416', '43202210', 'Lumen-Apposing Metal Stent-Guided Percutaneous Endoscopic Colostomy as a Bridge to Surgery for Benign Large Bowel Obstruction.', None, 'afgewezen', CR),
    ('10.29271/jcpsp.2026.12.1530', '43155004', 'Clinical Prediction of Bilirubin Recovery after External Percutaneous Transhepatic Biliary Drainage in Malignant Biliary Obstruction.', K, 'afgewezen', 'geen klinische uitkomst van de behandeling: predictiemodel'),
    ('10.1016/j.acra.2026.01.047', '41720727', 'Iodine-125 Brachytherapy Combined with Biliary Stenting in Advanced Pancreatic Cancer: A Clinical Application Study', None, 'afgewezen', BK + ': pancreascarcinoom (jodium-125 bij stent)'),
    ('10.1183/13993003/erj.42.suppl_57.p3751', None, 'Peripheral airway stenting. Is it worth the effort? Clinical experience with self-expandable metal stents', None, 'afgewezen', BK + ': luchtwegstent'),
    ('10.3390/jcm15083126', '42074927', 'Clinical Outcomes and Complications of Endoscopic Biliary Stenting for Malignant Distal Biliary Obstruction in Pancreatic Cancer: A Systematic Review', None, 'afgewezen', BI + '; pancreascarcinoom, kwalitatieve synthese'),
    ('10.3390/jcm15145612', '42513526', 'Feasibility of a Fully Covered Self-Expandable Metal Stent with a Central Waist and a Long Removal String for Management of Malignant Distal Biliary Obstruction: A Multicenter Prospective Pilot Study', None, 'afgewezen', BI + '; pilot 46 patienten'),
    ('10.5582/irdr.2026.01068', '43129114', 'Beyond stone clearance: Redefining percutaneous biliary surgery for complex hepatolithiasis.', None, 'afgewezen', 'geen oncologie: hepatolithiasis'),
    ('10.4274/dir.2026.264448', '43122722', 'Preprocedural predictors of survival following percutaneous transhepatic biliary drainage for cholangiocarcinoma involving the hepatic hilum.', K, 'afgewezen', 'prognostische studie (97 patienten, mediane overleving 4,7 maanden), geen vergelijking van behandelingen'),
    ('10.1111/den.70352', '43107477', 'Technical Tips for Gel Immersion Cholangioscopy-Guided Laser Debulking for Intraductal Papillary Neoplasm of the Bile Duct (With Video).', None, 'afgewezen', 'zwak bewijs: 7 patienten, IPNB'),
    ('10.1055/a-2957-2257', '43044631', 'Dual stenting via combined percutaneous transgallbladder drainage and endoscopic retrograde cholangiopancreatography for refractory malignant biliary‑duodenal obstruction.', None, 'afgewezen', CR),
    ('10.1016/j.ctro.2026.101352', '43036779', 'Establishing an image-guided intraluminal biliary brachytherapy program: a practical framework for multidisciplinary implementation.', None, 'afgewezen', 'geen getallen: implementatiekader brachytherapie'),
    ('10.1177/10499091261495075', '42852714', 'Outcomes of Percutaneous Transhepatic Biliary Drainage in Patients With Malignant Biliary Obstruction Receiving Palliative Care.', K, 'afgewezen', 'zwak bewijs: beschrijvend cohort (74) in de palliatieve zorg, 90-dagensterfte 74,3%; het punt hoge vroege sterfte staat al op de pagina (Robson et al., prospectief)'),
    ('10.1016/j.hpb.2026.09.008', '42844051', 'Post percutaneous transhepatic biliary intervention pancreatitis: rate and risk factors.', K, 'afgewezen', 'zwak bewijs: retrospectief eencentrum (201 patienten), pancreatitis na 7,0% van de procedures, alleen bij transpapillaire instrumentatie; signalering bij het voordeel minder pancreatitis'),
    ('10.1177/03000605261487260', '42754834', 'Development and validation of a nomogram for predicting catheter-related complications after percutaneous transhepatic cholangial drainage in malignant obstructive jaundice patients: A retrospective study.', K, 'afgewezen', 'geen klinische uitkomst van de behandeling: predictiemodel (katheterproblemen 32,1%)'),
    ('10.22575/interventionalradiology.2026-0032', '42741212', 'Percutaneous Transhepatic Biliary Drainage Tract Embolization Using Contrast Labelled Gelfoam Plug in Malignant Biliary Obstruction: An Observational Study.', K, 'afgewezen', 'zwak bewijs: techniek, 54 patienten zonder vergelijking'),
    ('10.3791/70738', '42695607', 'Peroral Cholangioscopy-Guided Endoluminal Radiofrequency Ablation and Metal Stenting for the Treatment of Unresectable Perihilar Cholangiocarcinoma.', None, 'afgewezen', 'techniekprotocol met een casus'),
    ('10.4329/wjr.119018', '42676980', 'Vascular complications in percutaneous biliary interventions.', K, 'afgewezen', NR),
    ('10.1002/jhbp.70172', '42642913', 'Biliary Radiofrequency Ablation-Assisted Removal of a Multi-Hole Metallic Stent for Malignant Hilar Biliary Obstruction.', None, 'afgewezen', CR),
    ('10.1016/j.vgie.2025.11.003', '42577225', 'Endoscopic ultrasound-guided coil embolization and glue injection of bleeding bile duct varices causing gastrointestinal hemorrhage.', None, 'afgewezen', CR),
    ('10.1055/a-2878-2412', '42486107', 'Endobiliary radiofrequency ablation for refractory cholangitis caused by mucin-producing intraductal papillary neoplasm of the bile duct.', None, 'afgewezen', CR),
    ('10.62347/rufl1001', '42170436', 'Clinical efficacy of percutaneous transhepatic biliary drainage for obstructive jaundice in pancreatic cancer and risk factors for postoperative pancreatitis.', K, 'afgewezen', 'zwak bewijs: retrospectief eencentrum bij pancreascarcinoom (73 PTBD tegen 72 ERBD), meer pancreatitis na PTBD; ongunstig maar zwakker dan de meta-analyse van RCTs op de pagina'),
    ('10.1186/s12893-026-03843-x', '42135741', 'Risk factors for catheter-related complications after ultrasound-guided percutaneous transhepatic biliary drainage in malignant obstructive jaundice.', K, 'afgewezen', 'geen vergelijking: risicofactoren (infectie 7,4%, bloeding 9,5%)'),
    ('10.4103/njcp.njcp_23_26', '42085087', 'Clinical Outcomes and Prognostic Factors of Percutaneous Transhepatic Biliary Drainage in Malignant Biliary Obstruction: A Retrospective Study of 383 Patients.', K, 'afgewezen', 'zwak bewijs: retrospectief eencentrum, complicaties 33,7%, ziekenhuissterfte 30,3%; prognostisch, pagina heeft prospectieve series'),
    ('10.5946/ce.2025.227', '42076990', 'Latest advancements in endoscopic palliative care for patients with pancreatic cancer.', None, 'afgewezen', NR),
    ('10.1055/a-2836-1486', '41985499', 'Endobiliary radiofrequency ablation for refractory cholangitis caused by mucin-producing intraductal papillary neoplasm of the bile duct.', None, 'afgewezen', CR),
    ('10.5946/ce.2025.395', '41956721', 'Palliative endoscopic biliary drainage for malignant hilar biliary obstruction.', K, 'afgewezen', NR),
    ('10.1016/j.acra.2026.02.034', '41832084', 'Percutaneous Endobiliary Radiofrequency Ablation (PERFA) for Unresectable Cholangiocarcinoma.', K, 'afgewezen', 'zwak bewijs: 8 patienten'),
    ('10.1177/02841851261420817', '41729627', 'Percutaneous metallic stent placement for malignant extrahepatic biliary obstruction: single-center experience in 612 patients.', K, 'gezien_archief', 'retrospectief eencentrum, 612 patienten, gemengde oorzaken: complicaties 12% (majeur 8%), drain verwijderd bij 90%, mediane doorgankelijkheid 274 dagen; zonder vergelijking, pagina heeft prospectieve series (Sahoo, TESLA fase II)'),
    ('10.1016/j.gie.2026.01.025', '41620137', 'Radiofrequency ablation for a malignant biliary stricture by unresectable small-cell neuroendocrine carcinoma of the common bile duct (with video).', None, 'afgewezen', CR),
    ('10.1002/rcr2.70483', '41573268', 'A Case of Bilio-Bronchial Fistula Presenting With Bilioptysis Following Hepatocellular Carcinoma Treatment.', None, 'afgewezen', CR),
    ('10.1055/a-2772-5660', '41558646', 'Laser ablation for tumor ingrowth of the bridging stent via the endoscopic ultrasound-guided hepaticogastrostomy.', None, 'afgewezen', CR),
    ('10.1055/a-2764-4570', '41558641', 'Long-term local tumor control by endoscopic radiofrequency ablation for ampullary carcinoma with biliary extension in a patient with familial adenomatous polyposis.', None, 'afgewezen', CR),
    ('10.4253/wjge.v17.i12.110432', '41479936', 'Endoscopic treatment of malignant hilar biliary obstruction: A retrospective cohort study.', None, 'afgewezen', BI),
    ('10.1016/j.vgie.2025.07.012', '41467159', 'Endoscopic management of malignant intraductal papillary mucinous neoplasm in an elderly patient.', None, 'afgewezen', CR),
    ('10.3760/cma.j.cn112139-20260429-00172', '42765416', '[Efficacy of percutaneous mechanical thrombectomy combined with transjugular intrahepatic portosystemic shunt for acute non-cirrhotic portal vein thrombosis].', None, 'afgewezen', 'geen oncologie'),
    ('10.1556/650.2026.33706', '43217749', '[Retrograde biliary restenting through the mesh of a previously placed uncovered metal stent using a percutaneous-endoscopic "rendezvous" technique].', None, 'afgewezen', CR),
    ('10.3390/cancers18030467', '41681939', 'Biliary Drainage During Neoadjuvant Chemotherapy in Pancreatic Cancer: Evidence and Practical Recommendations', None, 'afgewezen', NR + ' (pancreascarcinoom)'),
    ('10.1016/j.hpb.2026.08.1650', None, 'Mycotic Pseudoaneurysm of the Right Hepatic Artery Following Hepatectomy for an Intraductal Papillary Neoplasm of the Bile Ducts: A Case of Biliary Stent Colonization by Klebsiella pneumoniae', None, 'afgewezen', CR),
    ('10.1016/j.hpb.2026.08.1652', None, 'Primary Percutaneous Stenting above the Ampulla for Unresectable Malignant Hilar Biliary Obstruction: Nationwide Implementation', K, 'afgewezen', CA + '; Nederlandse implementatie primaire percutane stent, opnieuw beoordelen bij volledige publicatie'),
    ('10.1016/j.hpb.2026.08.1658', None, 'Safety of Primary Percutaneous Stenting for Preoperative Biliary Drainage in Resectable Cholangiocarcinoma Presenting with Malignant Hilar Biliary Obstruction: A Retrospective Case Series', K, 'afgewezen', CA),
    ('10.1016/j.hpb.2026.08.1669', None, 'Radiologic Tumor Progression during Preoperative Biliary Drainage for Perihilar Cholangiocarcinoma: Association with Tumor Morphology Rather Than Drainage Duration', None, 'afgewezen', CA),
    ('10.1016/j.hpb.2026.08.306', None, 'Primary Percutaneous Stenting for Palliative Biliary Drainage in Patients with Malignant Hilar Biliary Obstruction - Long-term Results of The TESLA-trial', K, 'wacht_op_index', 'abstract ontbreekt (congresabstract met langetermijnresultaten TESLA fase II, vervolg op Franssen et al. JHEP Rep 2025 op de pagina)'),
    ('10.1016/j.hpb.2026.08.1820', None, 'SpyGlass-assisted Percutaneous Transhepatic Cholangioscopy for Benign and Malignant Biliary Strictures: A Retrospective Observational Study', None, 'afgewezen', CA + '; volledige publicatie (J Med Imaging Radiat Oncol 2026) apart afgewezen'),
    ('10.1016/j.hpb.2026.08.309', None, 'SUPRA-papillary vs Trans-papillary BILiary Stenting in Malignant Perihilar Stenosis (SUPRABILS): A Pilot Study', K, 'afgewezen', CA),
    ('10.1200/jco.2026.44.2_suppl.583', None, 'Initial biliary drainage strategy and in-hospital outcomes in malignant biliary obstruction: A national analysis.', K, 'afgewezen', 'congresabstract (NIS 2020 tot 2022, gewogen); vergelijkt vooral ERCP alleen met ERCP gevolgd door PTBD, PBD alleen niet verschillend in sterfte; Inamdar et al. (JAMA Oncol 2016) opgenomen voor dezelfde vraag'),
    ('10.1200/jco.2026.44.16_suppl.e16279', None, 'Photodynamic Therapy Combined with Biliary Drainage for Extrahepatic Cholangiocarcinoma: A propensity score–matched, single-center retrospective study.', None, 'afgewezen', 'congresabstract; fotodynamische therapie, 22 paren'),
    ('10.7759/cureus.118025', '43036746', 'Biliary Myeloid Sarcoma Mimicking Cholangiocarcinoma: A Diagnostic Pitfall.', None, 'afgewezen', CR),
    ('10.7759/cureus.105913', '42037842', 'Distal Cholangiocarcinoma Diagnosed via Percutaneous SpyGlass Cholangioscopy After Failed Endoscopic Retrograde Cholangiopancreatography (ERCP) in a Patient With Suspected Gallstone Pancreatitis.', None, 'afgewezen', CR),
    ('10.7759/cureus.99625', '41556036', 'Bloody Phenomenon: A Rare Case of Hemobilia From Cystic Artery Hemorrhage Following Percutaneous Cholecystostomy.', None, 'afgewezen', CR),
    ('10.1016/j.annonc.2026.08.4316', None, '4065eP The prognostic impact of the albumin-to-ALP ratio in patients undergoing percutaneous biliary drainage for malignant obstructive jaundice', None, 'afgewezen', CA),
    ('10.3390/jcm15166329', '42652733', 'Endoscopic Ultrasound-Guided Gallbladder Drainage Using Double-Pigtail Plastic Stents for Acute Cholecystitis in Patients with Malignant Biliary Obstruction', None, 'afgewezen', BI),
    ('10.3390/jcm15093263', '42122999', 'Percutaneous Transhepatic Cholangiodrainage (PTCD)-Related Hepatitis B Virus Reactivation in Obstructive Jaundice', K, 'afgewezen', 'geen oncologische uitkomst: HBV-reactivatie na PTCD (retrospectief, 235); specifieke populatie'),
    ('10.3390/jcm15249711', None, 'Endoscopic Reintervention After EUS-Guided Hepaticoenterostomy with Plastic Stent Placement: A Single-Center Retrospective Study', None, 'afgewezen', BI),
    ('10.3390/diagnostics16040522', '41750671', 'Endoscopic Ultrasound-Guided Lumen-Apposing Metal Stent Drainage in Benign Pancreatobiliary and Gastrointestinal Disease: Evolving Techniques and Clinical Outcomes', None, 'afgewezen', 'geen oncologie: narratief overzicht'),
    ('10.3390/jcm15041410', '41753098', 'Multi-Hole Self-Expandable Metallic Stent for Malignant Distal Biliary Obstruction: A Literature Review', None, 'afgewezen', NR),
    ('10.3390/jcm15114146', '42279008', 'Initial Biliary Drainage in Unresectable Bismuth Type III Malignant Hilar Obstruction: Comparative Effectiveness of ERCP and PTBD According to Drainage Adequacy in a Retrospective Two-Center Study', K, 'opgenomen', 'retrospectief, twee centra, 199 patienten Bismuth III: PTBD vaker adequate drainage en minder reinterventies, meer cholangitis en pijn; latest en vgl_res'),
    ('10.3390/jcm15218711', '43030852', 'Comparison of Reintervention Outcomes After Endoscopic Ultrasound-Guided Hepaticogastrostomy According to the Type of Initial Stent', None, 'afgewezen', BI),
    ('10.3390/jcm15082848', '42074657', 'Therapeutic Endoscopic Ultrasound in Biliopancreatic Disease.', None, 'afgewezen', NR),
    ('10.3390/cancers18193138', '42882833', 'Systemic Treatment Versus No Systemic Treatment After Biliary Drainage in Patients with Icteric Hepatocellular Carcinoma: A Retrospective Cohort Study', None, 'afgewezen', BK + ': systemische therapie bij icterisch HCC'),
    ('10.3389/fonc.2026.1633611', '41695353', 'Biliary stents can modify the microbiota and promote the progression of pancreatic cancer', None, 'afgewezen', NR),
    ('10.3389/fonc.2026.1881728', '42528659', 'Diversion ostomy improves treatment tolerance, conversion surgery, and survival compared with self-expanding metal stenting in initially unresectable obstructive colorectal cancer', None, 'afgewezen', BK + ': colorectale obstructie'),
    ('10.3389/fonc.2026.1909866', '42620850', '192Ir brachytherapy combined with external beam radiotherapy and biliary stenting for unresectable hilar cholangiocarcinoma', K, 'afgewezen', 'zwak bewijs: retrospectief, 62 patienten, brachytherapie bovenop radiotherapie; geen overlevingsverschil'),
    ('10.1155/crgm/5469497', '42428231', 'Ruptured Pseudoaneurysm of Right Hepatic Artery as Immediate Complication of Lumen-Apposing Metal Stent Placement for Choledochoduodenostomy: A Case Report.', None, 'afgewezen', CR),
    ('10.3389/fsurg.2026.1813488', '42181541', 'Case Report: When pancreatic cancer is not cancer: a rare case of pancreatic head paraganglioma with life-threatening delayed pseudoaneurysm bleeding.', None, 'afgewezen', CR),
    ('10.1111/1751-2980.70027', '41521848', 'The Scope of Percutaneous Biliary Cholangioscopy: Beyond Choledocholithiasis.', None, 'afgewezen', NR),
    ('10.1097/md.0000000000046942', '41517801', 'Splenic artery rupture and bleeding following endoscopic retrograde cholangiopancreatography: A case report.', None, 'afgewezen', CR),
    ('10.4291/wjgp.v16.i4.111865', '41479861', 'Isolated hilar mass mimicking cholangiocarcinoma as a rare metastatic manifestation of recurrent colorectal cancer: A case report.', None, 'afgewezen', CR),
    ('10.1186/s13256-025-05714-0', '41444674', 'Successful conversion of percutaneous transhepatic gallbladder drainage to endoscopic ultrasound-guided hepaticogastrostomy combined with antegrade stenting for a malignant distal biliary obstruction due to invasive intraductal papillary mucinous carcinoma: a case report.', None, 'afgewezen', CR),
    ('10.1016/j.hpb.2026.08.1673', None, 'Remarkable Tumor Response to 125I Seed-loaded Biliary Stent Combined with QL1706 (PD-1/CTLA-4 Bispecific Antibody) in Advanced Biliary Tract Cancer with Malignant Biliary Obstruction: A Case Report', None, 'afgewezen', CR),
    ('10.7759/cureus.113269', '42634702', 'Severe Hypovolemic Hyponatremia Following Percutaneous External Biliary Drainage in a Patient With Metastatic Lung Adenocarcinoma: A Case Report.', None, 'afgewezen', CR),
    ('10.7759/cureus.109763', '42367471', 'Mirizzi Syndrome Mimicking Cholangiocarcinoma Complicated by Infected Biloma Formation Following Complex Biliary Intervention: A Case Report.', None, 'afgewezen', CR),
    ('10.3389/fonc.2026.1795555', '42440596', 'Metachronous cholangiocarcinoma following pancreaticoduodenectomy and the potential role of a migrated pancreaticojejunal stent: a case report and review of the literature', None, 'afgewezen', CR),
]
KAND = [
    ('10.1067/mge.2003.66', '12556780', 'Plastic or metal stents for malignant stricture of the common bile duct? Results of a randomized prospective study', K, 'afgewezen', BI + ' (RCT plastic tegen metaal, endoscopisch); het ESMO-standpunt over metalen stents staat op de pagina'),
    ('10.1016/s0140-6736(87)92733-4', '2439854', 'Randomised trial of endoscopic versus percutaneous stent insertion in malignant obstructive jaundice', K, 'opgenomen', 'historische RCT (1987, 75 patienten), ongunstig voor de percutane route: geelzucht verlicht 61% tegen 81%, 30-dagensterfte 33% tegen 15%; core, vgl_res en vgl_sam o'),
    ('10.1007/s10620-015-3731-8', '26038094', 'Analysis of Endoscopic Radiofrequency Ablation of Biliary Malignant Strictures in Pancreatic Cancer Suggests Potential Survival Benefit.', K, 'afgewezen', 'zwak bewijs: case-control 23 tegen 46, pancreascarcinoom; RCTs en meta-analyses op de pagina'),
    ('10.1016/j.gie.2010.09.031', None, 'Endoscopically applied radiofrequency ablation appears to be safe in the treatment of malignant biliary obstruction', K, 'wacht_op_index', 'abstract ontbreekt in de bestanden (vroege veiligheidsstudie endoscopische RFA)'),
    ('10.1007/s10620-015-3558-3', '25701319', 'Impact of Radiofrequency Ablation on Malignant Biliary Strictures: Results of a Collaborative Registry.', K, 'afgewezen', 'zwak bewijs: register 69 patienten zonder controlegroep'),
    ('10.1111/den.14059', None, 'Updated evidence on the clinical impact of endoscopic radiofrequency ablation in the treatment of malignant biliary obstruction', K, 'afgewezen', 'overzichtsartikel zonder abstract in de bestanden; meta-analyses van RCTs staan op de pagina'),
    ('10.1038/s41598-019-50132-0', '31548703', 'Endoscopic Radiofrequency Ablation Prolongs Survival of Patients with Unresectable Hilar Cholangiocellular Carcinoma - A Case-Control Study.', K, 'afgewezen', 'zwak bewijs: case-control 20 tegen 22 met historische controles'),
    ('10.1136/gut.2003.018945', None, 'A prospective randomised study of “covered” versus “uncovered” diamond stents for the management of distal malignant biliary obstruction', K, 'afgewezen', BI + ' (endoscopische stentkeuze); percutane RCTs over gecoverde stents staan op de pagina'),
    ('10.1016/j.gie.2010.07.036', None, 'Covered versus uncovered self-expandable nitinol stents in the palliative treatment of malignant distal biliary obstruction: results from a randomized, multicenter study', K, 'afgewezen', BI + ' (endoscopische stentkeuze)'),
    ('10.3390/cancers10010016', None, 'Locally Advanced Pancreatic Cancer: A Review of Local Ablative Therapies', None, 'afgewezen', BK + ': overzicht pancreasablatie'),
    ('10.1097/md.0000000000000580', None, 'Heat Sink Effect on Tumor Ablation Characteristics as Observed in Monopolar Radiofrequency, Bipolar Radiofrequency, and Microwave, Using Ex Vivo Calf Liver Model', None, 'afgewezen', 'diermodel of preklinisch'),
    ('10.1097/01.sla.0000201482.11876.14', '16495702', 'Two Hundred Forty Consecutive Portal Vein Embolizations Before Extended Hepatectomy for Biliary Cancer: Surgical Outcome and Long-term Follow-Up', None, 'afgewezen', BK + ': vena-portae-embolisatie voor hepatectomie, geen galwegdrainage'),
    ('10.3748/wjg.v10.i8.1137', '15069713', 'Rapid progression of hepatocellular carcinoma after Radiofrequency Ablation', None, 'afgewezen', BK + ': RFA bij HCC'),
]
ARCH = [
    ('10.1001/jamaoncol.2015.3670', '26513013', 'Comparison of Adverse Events for Endoscopic vs Percutaneous Biliary Drainage in the Treatment of Malignant Biliary Tract Obstruction in an Inpatient National Cohort.', K, 'opgenomen', 'landelijk Amerikaans cohort (7445 ERCP, 1690 PTBD): complicaties 12,3% tegen 8,6%, bij CCA alleen verschil in centra met laag volume; latest, vgl_res en vgl_sam b'),
    ('10.1016/j.hpb.2022.09.005', '36253268', 'Endoscopic versus percutaneous intervention for palliation in malignant hilar bile duct obstruction - A comparative cohort study.', K, 'opgenomen', 'retrospectief, 293 patienten hilair: toegang vaker percutaan, ERC duurzamer, proceduregebonden sterfte 15,8% tegen 6,0%; latest, vgl_res en vgl_sam o'),
    ('10.1055/s-0046-1821857', None, 'EUS-guided biliary drainage versus percutaneous transhepatic biliary drainage after failed ERCP in oncological patients: a 10-year retrospective comparison', K, 'gezien_archief', 'retrospectief eencentrum, 67 patienten: klinisch succes en complicaties gelijk; kleiner dan Schmitz et al. en de RCT van Lee et al. op de pagina'),
    ('10.1111/den.70048', '41126590', 'Comparative Evaluation of Percutaneous Transhepatic Biliary Drainage and Endoscopic Ultrasound-Guided Biliary Drainage for Preoperative Management of Malignant Distal Bile Duct Obstruction After Failed ERCP: A Multicenter Retrospective Analysis.', K, 'gezien_archief', 'distaal, preoperatief, 65 PTBD tegen 11 EUS (van 2350 gedraineerden): na EUS vaker internalisatie (100% tegen 28%) en kortere opname (10 tegen 22 dagen); te kleine EUS-arm, pancreatoduodenectomie, buiten de hilaire vraag'),
    ('10.1186/s12893-024-02595-w', '39395969', 'Analysis of the efficacy of Percutaneous Transhepatic Cholangiography Drainage (PTCD) and Endoscopic Retrograde Cholangiopancreatography (ERCP) in the treatment of Malignant Obstructive Jaundice (MOJ) in palliative drainage and preoperative biliary drainage: a single-center retrospective study.', K, 'gezien_archief', 'retrospectief eencentrum, 520 patienten: technisch succes 97,1% tegen 85,9%, meer drainverplaatsing na PTCD, meer infectie en pancreatitis na ERCP; ongecorrigeerd, zelfde strekking als de meta-analyses op de pagina'),
    ('10.1016/j.jvir.2024.12.022', '39725055', 'Adverse Events After Percutaneous Transhepatic Biliary Drainage: A 10-Year Retrospective Analysis.', K, 'gezien_archief', 'eencentrum, 2310 procedures bij 449 patienten (goed- en kwaadaardig): complicaties 29,8% bij maligne obstructie, vooral lekkage langs de katheter; bevestigt Sahoo et al. op de pagina'),
    ('10.2147/cmar.s308833', None, 'A Retrospective Study of Biliary Drainage Strategies for Patients with Malignant Hilar Biliary Strictures', K, 'gezien_archief', 'retrospectief, 206 patienten hilair: grotere bilirubinedaling na PTBD bij Bismuth III-IV; ongecorrigeerd, Lubbe et al. en Bas et al. opgenomen voor dezelfde vraag'),
    ('10.1002/bjs.8950', None, 'Multicentre European study of preoperative biliary drainage for hilar cholangiocarcinoma', None, 'afgewezen', 'buiten de vraag van de pagina: drainage tegen geen drainage voor hepatectomie, niet de route'),
    ('10.1007/s00268-012-1844-1', '23188530', 'Catheter tract recurrence after percutaneous biliary drainage for hilar cholangiocarcinoma.', K, 'gezien_archief', 'retrospectief, 232 gereseceerden na PBD: kathetertractrecidief 2,6%; risico entmetastasen staat via DRAINAGE, Komaya en Wiggers al op de pagina'),
    ('10.1002/bjs.7228', '20799295', 'Percutaneous transhepatic biliary drainage catheter tract recurrence in cholangiocarcinoma.', K, 'gezien_archief', 'retrospectief, 445 gereseceerden: kathetertractrecidief 5,2%, risico bij drainage 60 dagen of langer en meerdere katheters; zelfde centrum als Komaya et al. op de pagina'),
    ('10.5009/gnl14243', '26087784', 'A Comparison of Preoperative Biliary Drainage Methods for Perihilar Cholangiocarcinoma: Endoscopic versus Percutaneous Transhepatic Biliary Drainage.', K, 'gezien_archief', 'retrospectief, 106 patienten voor resectie: complicaties 22,6% na PTBD tegen 54,5% na EBD, 2 kathetertractmetastasen; zelfde strekking als de meta-analyse van Hajibandeh op de pagina'),
    ('10.1080/02656736.2017.1309580', '28540797', 'Comparison of intraluminal radiofrequency ablation and stents vs. stents alone in the management of malignant biliary obstruction.', K, 'gezien_archief', 'percutane RFA plus stent tegen stent (50 tegen 39), ongecorrigeerd: primaire doorgankelijkheid 7,0 tegen 5,0 maanden, overleving gelijk; pagina heeft grotere percutane cohorten (Kong, Cui)'),
    ('10.1007/s00261-020-02516-4', '32277241', 'Percutaneous intraductal radiofrequency ablation combined with biliary stent placement for treatment of malignant biliary obstruction.', K, 'gezien_archief', 'percutane RFA plus stent tegen stent (28 tegen 42): doorgankelijkheid 6,6 tegen 4,9 maanden; klein, lijkt op Medicine 2016 op de pagina'),
    ('10.1177/00368504251356422', '40586160', 'The effect of percutaneous endobiliary radiofrequency ablation on biliary stent patency.', K, 'gezien_archief', 'percutane RFA voor stent (45 tegen 49): primaire doorgankelijkheid 8 tegen 6 maanden; klein en ongecorrigeerd'),
    ('10.5152/dir.2020.20333', '33252335', 'Percutaneous endobiliary ablation of malignant biliary strictures with a novel temperature-controlled radiofrequency ablation device.', K, 'gezien_archief', 'percutane RFA met temperatuurgestuurde katheter (30 tegen 32): doorgankelijkheid 223 tegen 158 dagen; klein en ongecorrigeerd'),
    ('10.1016/j.ejrad.2025.112131', '40367561', 'Comparison of unilateral and bilateral percutaneous transhepatic biliary drainage for management of malignant hilar biliary obstruction: Effects on inflammation and outcomes.', K, 'gezien_archief', 'retrospectief unilateraal tegen bilateraal PTBD (46 tegen 56), vooral ontstekingsmarkers; RCT van Fu et al. staat op de pagina'),
    ('10.1007/s00270-014-0992-0', '25338831', 'Percutaneous transhepatic biliary metal stent for malignant hilar obstruction: results and predictive factors for efficacy in 159 patients from a single center.', K, 'gezien_archief', 'eencentrum, 159 patienten hilair: geslaagde drainage 71,4%, cholangitis 7,1% transpapillair tegen 20,3% suprapapillair; de CVIR-studie 2026 over stentpositie staat op de pagina'),
    ('10.1007/s00270-017-1730-1', '28685381', 'Frequency, Severity, and Risk Factors for Acute Pancreatitis After Percutaneous Transhepatic Biliary Stent Placement Across the Papilla of Vater.', K, 'gezien_archief', 'retrospectief, 95 patienten: graad 3-pancreatitis bij 24,2% na transpapillaire percutane stent; signalering bij het voordeel minder pancreatitis'),
    ('10.3389/fonc.2025.1416565', '40376578', 'Application of intraluminal brachytherapy for malignant obstruction in the porta hepatis: a retrospective control study.', None, 'afgewezen', 'zwak bewijs: 68 patienten, jodium-125 en TACE, gemengde porta-hepatisobstructie'),
    ('10.1016/j.gie.2020.05.061', '32531402', 'Survival analysis among unresectable pancreatic adenocarcinoma patients undergoing endoscopic or percutaneous interventions.', None, 'afgewezen', BK + ': pancreascarcinoom (SEER-Medicare, ERCP aHR 0,67 tegen PTBD); context voor distale obstructie, niet voor CCA'),
    ('10.4103/eus-d-21-00031', '35102902', 'Comparison of EUS-guided choledochoduodenostomy and percutaneous drainage for distal biliary obstruction: A multicenter cohort study.', K, 'gezien_archief', 'distaal, 58 PTBD tegen 28 EUS-CD: reinterventie 77,6% tegen 10,7%; zelfde strekking als Schmitz et al. en Lee et al. op de pagina'),
    ('10.1097/sle.0000000000000528', '29683996', 'Biliary Drainage in Patients With Failed ERCP: Percutaneous Versus EUS-guided Drainage.', K, 'gezien_archief', 'retrospectief, 62 patienten (deels benigne): complicaties 28% tegen 6,6%, opname 12,5 tegen 6,5 dagen na PTBD; klein, gedekt door de meta-analyses op de pagina'),
    ('10.4240/wjgs.v16.i6.1592', '38983330', 'Endoscopic ultrasound-guided biliary drainage vs percutaneous transhepatic bile duct drainage in the management of malignant obstructive jaundice.', K, 'gezien_archief', 'retrospectief eencentrum, 68 patienten, geen percentages in het abstract'),
    ('10.1016/j.jceh.2024.101348', '38389867', 'Outcomes of Self-expandable Metal Stents in Patients With Unresectable Gallbladder Cancer Undergoing Percutaneous Biliary Drainage.', None, 'afgewezen', 'zwak bewijs: 28 patienten met galblaascarcinoom'),
    ('10.1186/s12876-023-02704-8', '36973653', 'Impact of cholangitis on survival of patients with malignant biliary obstruction treated with percutaneous transhepatic biliary drainage.', K, 'gezien_archief', 'Fins register, 588 patienten na PTBD: 30-dagensterfte 30,8% bij cholangitis voor PTBD; prognostisch, bevestigt de hoge vroege sterfte op de pagina'),
]
for doi, pmid, titel, kaart, besluit, reden in NIEUW:
    gz(doi, titel, besluit, reden, 'nieuw', kaart=kaart, pmid=pmid)
for doi, pmid, titel, kaart, besluit, reden in KAND:
    gz(doi, titel, besluit, reden, 'kandidaten', kaart=kaart, pmid=pmid)
for doi, pmid, titel, kaart, besluit, reden in ARCH:
    gz(doi, titel, besluit, reden, 'archief', kaart=kaart, pmid=pmid)
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
P = "staat letterlijk in het abstract (data/bronnen/abstracts.json); de taak ziet de p-notatie '.6' of '.488' niet als '0,6' of '0,488'"
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('ee79e13ca9', "Albers et al. (Gastrointest Endosc 2022): 86, p=0,6, HR 0,72, p=0,389 en p=0,18 " + P + " ('P = .6', 'hazard ratio, .72; P = .389', 'P = .18')."),
    ('defc6c64c5', "Gao et al. (Gastrointest Endosc 2021): HR 0,488, 95% BI 0,351 tot 0,678 " + P + " ('hazard ratio, .488; 95% confidence interval, .351-.678'); 161 staat niet meer in de samenvatting."),
    ('bb85aad8ae', "JVIR 2019 (gecoverde tegen ongecoverde stents): p=0,7, p=0,1, p=0,6, p=1,0, p=0,5, p=0,2 " + P + "."),
    ('720f1d1b3e', "Lee et al. (Clin Gastroenterol Hepatol 2016): p=0,02 en p=0,022 " + P + "; 66 = n = 34 plus n = 32 uit het abstract."),
    ('de2592425d', "Pinol et al. (Radiology 2002): p=0,29, p=0,03, p=0,09, p=0,83, p=0,02 " + P + " ('P =.29' enzovoort)."),
    ('fe1b487d0b', "Goncalves et al. (CVIR Oncology 2026): de mediane follow-up (13 maanden, IQR 4 tot 19,8) staat niet in het abstract; artikelpagina kon niet worden opgehaald (WebFetch geweigerd). De zin is uit de samenvatting (nl en en) verwijderd."),
    ('129bd67793', "Hajibandeh et al. (Surg Innov 2020): p<0,00001, p<0,0001, p=0,0004, p=0,06, p=0,16, p=0,010 " + P + "."),
    ('f4bf6c2ed0', "Komaya et al. (Surgery 2017): p=0,011, p=0,018, p=0,019, p=0,413 " + P + " ('P = .011' enzovoort)."),
    ('d7eb8b20d0', "Wang et al. (J Laparoendosc Adv Surg Tech 2022): p=0,02, p=0,24, p=0,71 " + P + "."),
    ('57cff87db4', "Hasimu et al. (JVIR 2017): 28 en 27 per arm volgen uit het abstract ('group A, 11 men and 17 women'; 'group B, 14 men and 13 women')."),
    ('805cdca41c', "Kandidaat beoordeeld: endoscopische RCT plastic tegen metaal, afgewezen (buiten IR), zie gezien.json."),
    ('3dc0d82e5b', "Kandidaat opgenomen: Speer et al., Lancet 1987 in core, vgl_res en vgl_sam."),
    ('807f664761', "Kandidaat beoordeeld: case-control 23 tegen 46 bij pancreascarcinoom, afgewezen (zwak bewijs)."),
    ('90b006f23d', "Nieuwe publicatie beoordeeld: narratief overzicht endoscopische RFA, afgewezen."),
    ('f92fd06813', "RACCOON-protocol (NCT05546372) opgenomen onder lopende studies."),
    ('b66c677bbf', "Narratief overzicht endobiliaire microwave-ablatie, afgewezen (geen gepoolde getallen)."),
    ('22ab705353', "TESLA-RCT congresabstract (HPB 2026) zonder abstracttekst: wacht_op_index."),
    ('9bd0cc3056', "Commentaar bij de CVIR-studie over stentpositie die al op de pagina staat: afgewezen."),
    ('68c3f1400b', "CARP-protocol (NCT05551299) opgenomen onder lopende studies."),
    ('adf5890d0f', "JCO-congresabstract metalen tegen plastic stents (endoscopisch): afgewezen."),
    ('c889ea1b7c', "Systematische review endoscopische stents bij pancreascarcinoom: afgewezen (buiten IR)."),
    ('9a962ecaec', "Endoscopische pilot met volledig gecoverde stent: afgewezen (buiten IR)."),
    ('4784974bb1', "belasting.json cca-biliair nagelopen: herhaalbaar stond er al (Kong et al., Surg Endosc 2021). Opname, verdoving en herstel bewust leeg: geen abstract op de pagina noemt een opnameduur, verdovingsvorm of hersteltermijn voor percutane drainage (Moll et al. noemt alleen een kortere opname na endoscopische drainage bij resectabel pCCA, zonder absolute waarde)."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. populatie-correcties.json ----------
PC = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u in (norm(SPEER), norm(INAMDAR), norm(LUBBE), norm(BAS), norm(INOUE)):
    if u not in PC['pubs']:
        PC['pubs'][u] = {"geen": True, "door": door}
schrijf('pipeline/populatie-correcties.json', PC)

# ---------- 6. vergelijkingen-correcties.json ----------
V = laad('pipeline/vergelijkingen-correcties.json')
for u, vs, r in [
    ('doi.org/10.1016/j.cgh.2015.12.032', ["drainage", "endoscopisch"], "PTBD tegen EUS-geleide drainage na mislukte ERCP (RCT); automatisch als drainage+endoscopisch tegen drainage herkend"),
    ('doi.org/10.1245/s10434-015-4676-z', ["drainage", "endoscopisch"], "percutane tegen endoscopische drainage voor resectie, gecorrigeerd voor propensity score; automatisch als chirurgie herkend"),
    ('doi.org/10.1016/j.cgh.2008.03.028', ["drainage", "endoscopisch"], "unilaterale PTBD tegen endoscopische stent bij galblaascarcinoom (RCT), nagelopen"),
    ('doi.org/10.1148/radiol.2243011517', ["drainage", "endoscopisch"], "percutane metalen stent tegen endoscopische plastic stent (RCT); stent en route verschillen tegelijk"),
    ('doi.org/10.1111/jgh.16442', ["drainage", "endoscopisch"], "PTBD tegen EUS-geleide hepaticoduodenostomie, retrospectief en ongecorrigeerd"),
    ('doi.org/10.1007/s00270-009-9604-9', [], "gecoverde tegen ongecoverde percutane stent: techniekvariant"),
    (norm(SPEER), ["drainage", "endoscopisch"], "percutane tegen endoscopische stentplaatsing (RCT, 1987)"),
    (norm(INAMDAR), ["drainage", "endoscopisch"], "PTBD tegen ERCP in een landelijk administratief cohort, ongecorrigeerd"),
    (norm(LUBBE), ["drainage", "endoscopisch"], "percutane tegen endoscopische drainage bij hilaire obstructie, retrospectief en ongecorrigeerd"),
    (norm(BAS), ["drainage", "endoscopisch"], "PTBD tegen ERCP bij Bismuth III, retrospectief met multivariabele analyse"),
    (norm(INOUE), ["rfa+stent", "stent"], "endoscopische RFA plus stent tegen stent alleen, retrospectief"),
]:
    if u not in V['pubs']:
        V['pubs'][u] = {"vs": vs, "reden": r, "door": "handmatig " + DATUM}
schrijf('pipeline/vergelijkingen-correcties.json', V)
print('klaar')
