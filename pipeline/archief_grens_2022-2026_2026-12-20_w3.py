"""Archiefronde 2026-12-20 06:00, werker 3: grensgevallen publicatiejaar 2022-2026.
Portie: 60 items uit data/archief/grens.json (groep 'n rond de grens A/B', nieuwste eerst; de groep
'sterke opzet maar geen kaart op regels' had in deze jaren geen open items meer).
Herhaalbaar: voegt publicaties, tekstwijzigingen, populatie en besluiten alleen toe als ze er nog niet staan.
Opgenomen: crc-tare (Topcuoglu 2026), lymfocele (Bulut 2026), thyroid-ablatie (Zhao 2025)."""
import json, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM
GK = 'geen kaart: '
OP, GA, AF, WI = 'opgenomen', 'gezien_archief', 'afgewezen', 'wacht_op_index'


def norm(u):
    u = (u or '').strip().lower()
    u = re.sub(r'^https?://', '', u)
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- opnames
PUBS = [
    {
        'kaart': 'crc-tare', 'lijst': 'latest',
        'titel': 'Tumor absorbed dose and outcomes after Y-90 glass radioembolization for colorectal liver metastases: does dose escalation improve survival in real-world practice?',
        'tijdschrift': 'European Journal of Nuclear Medicine and Molecular Imaging', 'jaar': 2026, 'sk': 202605,
        'url': 'https://doi.org/10.1007/s00259-026-07933-z', 'auteur': 'Topcuoglu et al.',
        'auteurs': ['Topcuoglu OM', 'Uzunoglu B', 'Orhan T', 'Selcuk NA'],
        'score': {'d': 'retro', 'n': 78, 't': 'B'},
        'nl': '<b>Opzet:</b> retrospectieve studie (2014 tot 2024) bij 78 patiënten met chemorefractaire colorectale levermetastasen, behandeld met TARE met glasmicrosferen en ingedeeld naar tumordosis: onder 189 Gy (46 patiënten, mediaan 150 Gy) tegen 189 Gy of meer (32 patiënten, mediaan 202 Gy). <b>Resultaten:</b> mediane overleving in het hele cohort 8,9 maanden. Voor de lagere tegen de hogere dosisgroep mediane overleving 9,4 tegen 7,1 maanden (p=0,107) en hepatische progressievrije overleving 5,2 tegen 5,5 maanden (p=0,663); objectieve respons niet verschillend (p=0,943). <b>Betekenis:</b> bij zwaar voorbehandelde patiënten gaf een hogere tumordosis geen langere overleving; ziektelast en extrahepatische progressie wogen zwaarder. Klein, retrospectief en met een dichotome dosisgrens; een tegenwicht bij de dosis-responsstudies op deze pagina.',
        'en': '<b>Design:</b> retrospective study (2014 to 2024) of 78 patients with chemorefractory colorectal liver metastases treated with glass-microsphere TARE and grouped by tumour absorbed dose: below 189 Gy (46 patients, median 150 Gy) versus 189 Gy or more (32 patients, median 202 Gy). <b>Results:</b> median overall survival in the whole cohort 8.9 months. For the lower versus the higher dose group median overall survival 9.4 versus 7.1 months (p=0.107) and hepatic progression-free survival 5.2 versus 5.5 months (p=0.663); objective response did not differ (p=0.943). <b>Meaning:</b> in heavily pretreated patients a higher tumour dose did not translate into longer survival; disease burden and extrahepatic progression weighed more. Small, retrospective and with a dichotomous dose cut-off; a counterweight to the dose-response studies on this page.',
        'pop': {'geen': True, 'bewijs': ['patients with chemorefractory CRCLM who underwent Y90 TARE using glass microspheres were retrospectively included'], 'door': DOOR},
    },
    {
        'kaart': 'lymfocele', 'lijst': 'latest',
        'titel': 'Comparative Analysis of Minimally Invasive Therapeutic Strategies for Post-Surgical Pelvic and Retroperitoneal Lymphoceles',
        'tijdschrift': 'Journal of Clinical Medicine', 'jaar': 2026, 'sk': 202602,
        'url': 'https://doi.org/10.3390/jcm15041346', 'auteur': 'Bulut et al.',
        'auteurs': ['Bulut E', 'Küpeli A', 'Aydın HR', 'Kadıoğlu ME'],
        'score': {'d': 'retro', 'n': 47, 'cmp': 1, 't': 'C'},
        'nl': '<b>Opzet:</b> retrospectieve vergelijking (september 2020 tot april 2023) bij 47 patiënten met 55 symptomatische bekken- of retroperitoneale lymfoceles na oncologische bekkenchirurgie: percutane sclerotherapie alleen (24 lymfoceles) tegen sclerotherapie met intranodale lymfangiografie en lymfembolisatie (31 lymfoceles). <b>Resultaten:</b> uitgangskenmerken niet verschillend. De drainproductie op dag 3, het aantal sclerotherapiesessies en de verblijfsduur van de drain waren lager met embolisatie erbij (alle p&lt;0,001); in multivariabele analyse bleef embolisatie onafhankelijk geassocieerd met een kortere drainduur (p=0,001). <b>Betekenis:</b> steunt embolisatie van het lek naast sclerotherapie om de drainduur te bekorten; retrospectief en niet gerandomiseerd, en klinisch succes, recidief en complicaties staan niet in het abstract.',
        'en': '<b>Design:</b> retrospective comparison (September 2020 to April 2023) of 47 patients with 55 symptomatic pelvic or retroperitoneal lymphoceles after oncologic pelvic surgery: percutaneous sclerotherapy alone (24 lymphoceles) versus sclerotherapy with intranodal lymphangiography and lymphatic embolization (31 lymphoceles). <b>Results:</b> baseline characteristics did not differ. Third-day drainage volume, number of sclerotherapy sessions and catheter dwell time were lower with added embolization (all p&lt;0.001); in multivariable analysis embolization remained independently associated with a shorter catheter dwell time (p=0.001). <b>Meaning:</b> supports embolization of the leak alongside sclerotherapy to shorten drainage; retrospective and non-randomised, and clinical success, recurrence and complications are not given in the abstract.',
        'pop': {'geen': True, 'bewijs': ['47 patients (55 lymphoceles) who developed symptomatic pelvic or retroperitoneal lymphoceles after oncologic pelvic surgery'], 'door': DOOR},
    },
    {
        'kaart': 'thyroid-ablatie', 'lijst': 'latest',
        'titel': 'Microwave ablation for T1N1M0 papillary thyroid cancer with lymph node oligometastasis (≤3) - a preliminary study with median follow-up beyond 3 years',
        'tijdschrift': 'International Journal of Hyperthermia', 'jaar': 2025, 'sk': 202510,
        'url': 'https://doi.org/10.1080/02656736.2025.2571047', 'auteur': 'Zhao et al.',
        'auteurs': None,
        'score': {'d': 'retro', 'n': 41, 'cmp': 0, 't': 'B'},
        'nl': '<b>Opzet:</b> retrospectieve studie (juni 2018 tot juni 2023) van microwave-ablatie bij 41 patiënten met papillair schildkliercarcinoom T1N1M0 met hooguit 3 kliermetastasen; mediane leeftijd 37 jaar. <b>Resultaten:</b> technisch succes bij alle patiënten. Na een mediane follow-up van 43 maanden progressievrije overleving 90,2% na 1, 75,3% na 3 en 62,0% na 5 jaar. De maximale diameter van de primaire tumor was de enige risicofactor voor progressie (HR 7,60; p=0,010). Majeure complicaties alleen voorbijgaande heesheid bij 7,3% (3 van 41), hersteld binnen 2 tot 3 maanden. <b>Betekenis:</b> met kliermetastasen ligt de progressievrije overleving ver onder die bij T1N0M0 op deze pagina; een kleine retrospectieve serie zonder vergelijking met chirurgie, buiten de gangbare indicatie.',
        'en': '<b>Design:</b> retrospective study (June 2018 to June 2023) of microwave ablation in 41 patients with T1N1M0 papillary thyroid carcinoma with at most 3 lymph node metastases; median age 37 years. <b>Results:</b> technical success in all patients. After a median follow-up of 43 months progression-free survival was 90.2% at 1, 75.3% at 3 and 62.0% at 5 years. Maximum diameter of the primary tumour was the only risk factor for progression (HR 7.60; p=0.010). Major complications were limited to transient hoarseness in 7.3% (3 of 41), recovering within 2 to 3 months. <b>Meaning:</b> with nodal metastases progression-free survival is far below that for T1N0M0 on this page; a small retrospective series without a surgical comparator, outside the usual indication.',
        'pop': {'bewijs': ['41 patients who underwent MWA for T1N1M0 PTC with LN oligometastasis between June 2018 and June 2023'], 'door': DOOR},
    },
]

# ---------------------------------------------------------------- tekstwijzigingen (vervang oud -> nieuw)
CRC_RES = {
    'nl': ('een tumordosis van 120 Gy of meer voorspelde een betere overleving (p=0,043; Dimopoulos et al., Cardiovasc Intervent Radiol 2026).',
           'een tumordosis van 120 Gy of meer voorspelde een betere overleving (p=0,043; Dimopoulos et al., Cardiovasc Intervent Radiol 2026), maar bij 78 zwaar voorbehandelde patiënten gaf 189 Gy of meer geen langere overleving (7,1 tegen 9,4 maanden, p=0,107; Topcuoglu et al., Eur J Nucl Med Mol Imaging 2026).'),
    'en': ('a tumour dose of 120 Gy or more predicted better survival (p=0.043; Dimopoulos et al., Cardiovasc Intervent Radiol 2026).',
           'a tumour dose of 120 Gy or more predicted better survival (p=0.043; Dimopoulos et al., Cardiovasc Intervent Radiol 2026), but in 78 heavily pretreated patients 189 Gy or more did not give longer survival (7.1 versus 9.4 months, p=0.107; Topcuoglu et al., Eur J Nucl Med Mol Imaging 2026).'),
}
CRC_REGEL = {
    'nl': ('Onafhankelijke voorspeller (p=0,043); 231 patiënten (Dimopoulos et al., Cardiovasc Intervent Radiol 2026)',
           'Onafhankelijke voorspeller (p=0,043); 231 patiënten (Dimopoulos et al., Cardiovasc Intervent Radiol 2026); 189 Gy of meer gaf geen langere overleving bij 78 chemorefractaire patiënten (p=0,107; Topcuoglu et al., Eur J Nucl Med Mol Imaging 2026)'),
    'en': ('Independent predictor (p=0.043); 231 patients (Dimopoulos et al., Cardiovasc Intervent Radiol 2026)',
           'Independent predictor (p=0.043); 231 patients (Dimopoulos et al., Cardiovasc Intervent Radiol 2026); 189 Gy or more did not give longer survival in 78 chemorefractory patients (p=0.107; Topcuoglu et al., Eur J Nucl Med Mol Imaging 2026)'),
}
LYM_RES = {
    'nl': ('niet gerandomiseerd, de operateur koos de behandeling (Moussa et al., Diagn Interv Radiol 2023).',
           'niet gerandomiseerd, de operateur koos de behandeling (Moussa et al., Diagn Interv Radiol 2023); embolisatie naast sclerotherapie gaf minder sessies en een kortere drainduur dan sclerotherapie alleen (p<0,001; 55 lymfoceles, retrospectief; Bulut et al., J Clin Med 2026).'),
    'en': ('non-randomised, the operator chose the treatment (Moussa et al., Diagn Interv Radiol 2023).',
           'non-randomised, the operator chose the treatment (Moussa et al., Diagn Interv Radiol 2023); embolisation added to sclerotherapy gave fewer sessions and a shorter catheter dwell time than sclerotherapy alone (p<0.001; 55 lymphoceles, retrospective; Bulut et al., J Clin Med 2026).'),
}
LYM_REGEL = {
    'nl': ('Tegen 47% met sclerotherapie; niet gerandomiseerd (Moussa et al., Diagn Interv Radiol 2023)',
           'Tegen 47% met sclerotherapie; niet gerandomiseerd (Moussa et al., Diagn Interv Radiol 2023); embolisatie naast sclerotherapie gaf een kortere drainduur (p<0,001; Bulut et al., J Clin Med 2026)'),
    'en': ('Versus 47% with sclerotherapy; non-randomised (Moussa et al., Diagn Interv Radiol 2023)',
           'Versus 47% with sclerotherapy; non-randomised (Moussa et al., Diagn Interv Radiol 2023); embolisation added to sclerotherapy shortened catheter dwell time (p<0.001; Bulut et al., J Clin Med 2026)'),
}
LYM_VGL_RES = {
    'nl': '55 lymfoceles: minder sclerotherapiesessies en <span class="irplus">kortere drainduur</span> met embolisatie erbij (p&lt;0,001); klinisch succes en complicaties staan niet in het abstract.',
    'en': '55 lymphoceles: fewer sclerotherapy sessions and <span class="irplus">shorter catheter dwell time</span> with added embolisation (p&lt;0.001); clinical success and complications are not given in the abstract.',
}
THY_TITEL = {'nl': ('T1b, T2 en multifocaal', 'T1b, T2, multifocaal en N1'),
             'en': ('T1b, T2 and multifocal', 'T1b, T2, multifocal and N1')}
THY_REGEL = {
    'nl': {'m': 'Progressievrije overleving na 5 jaar bij T1N1M0 (microwave)', 'g': '62,0%',
           'b': '41 patiënten met hooguit 3 kliermetastasen, mediaan 43 maanden; 75,3% na 3 jaar, retrospectief (Zhao et al., Int J Hyperthermia 2025)'},
    'en': {'m': '5-year progression-free survival in T1N1M0 (microwave)', 'g': '62.0%',
           'b': '41 patients with at most 3 nodal metastases, median 43 months; 75.3% at 3 years, retrospective (Zhao et al., Int J Hyperthermia 2025)'},
}

# ---------------------------------------------------------------- besluiten: sleutel (pmid of doi) -> (kaart, besluit, reden)
B = {
 '43141098': ('pve', GA, 'retrospectief, één centrum, 42 patienten: uitgebreide rechter hemihepatectomie na PVE (23) tegen uitgebreide leverveneuze deprivatie (19); LVD tegen PVE staat beter in de meta-analyses HPB 2026 en J Chin Med Assoc 2025 op de kaart'),
 '42284463': ('biopsie', GA, 'PTCD met intraductale tangbiopsie bij 47 patienten, sensitiviteit 85,1%; transluminale tangbiopsie staat beter in de meta-analyse Eur Radiol 2022 op de kaart'),
 '41354880': (None, AF, GK + 'grote taalmodellen voor data-extractie uit TACE-verslagen (geen klinische uitkomst)'),
 '41198505': ('hcc-tare', GA, 'kostenvergelijking in één Amerikaans centrum (44 TACE, 33 TARE), gemengde primaire en metastatische tumoren, alleen betalingen per procedure zonder effectiviteit; kosten staan beter in de kosteneffectiviteitsanalyses Liver Transpl 2023 en Clin Ther 2021 op de kaart'),
 '41482267': ('vertebroplastiek', AF, 'zwak bewijs: retrospectieve niet-gecorrigeerde vergelijking (25 tegen 30) van vertebroplastiek met of zonder jodium-125-zaadjes; geen standaardtechniek'),
 '10.1007/s44343-026-00066-y': ('hcc-ablatie', AF, 'verkeerde vraag: technische studie (29 patienten, 43 laesies) naar gemeten tegen voorspeld ablatievolume na microwave, geen klinische uitkomst'),
 '41546596': ('cca-biliair', GA, 'eenarmige retrospectieve serie (50 patienten) van percutane drainage en stenting bij maligne hilaire obstructie; stenting staat beter in de RCT Abdom Radiol 2019 en de RCTs over gedekte stents op de kaart'),
 '43177893': (None, AF, GK + 'verdeling en orthopedische behandeling van fracturen bij multipel myeloom (één kyfoplastiek)'),
 '41640156': ('neurolyse', AF, 'zwak bewijs: pilotregister in twee centra, gemengde pijnprocedures (48 patienten), alleen trends'),
 '41753035': ('lymfocele', OP, 'tweede vergelijkende studie sclerotherapie met of zonder lymfembolisatie (47 patienten, 55 lymfoceles), kortere drainduur met embolisatie, multivariabel; opgenomen in latest, results en res_groepen bijgewerkt'),
 '42287903': (None, AF, GK + 'responsbeoordeling met dual-energy CT na TACE (beeldvorming)'),
 '42736038': ('thyroid-ablatie', AF, 'geen oncologie: RFA van overwegend benigne knopen na lobectomie (8 van 47 met voorgeschiedenis van PTC)'),
 '41815126': ('cca-arterieel', AF, 'zwak bewijs: retrospectief, 50 patienten, vergelijkt PD-1- met PD-L1-remmers naast TACE; de vraag betreft de systemische component'),
 '41836815': ('hcc-tace', AF, 'zwak bewijs: retrospectief, één centrum, DEB-TACE met lenvatinib met of zonder pembrolizumab; vraag over de systemische toevoeging'),
 '42168645': ('crc-tare', OP, 'dosisescalatie boven 189 Gy gaf geen langere overleving bij 78 chemorefractaire patienten (glas); tegenwicht bij Dimopoulos 2026; opgenomen in latest, dosisregel in results en res_groepen bijgewerkt'),
 '42137460': ('hcc-ablatie', AF, 'zwak bewijs: retrospectief, 21 tegen 31, tumorlast onvolledig vastgelegd en residuele confounding (auteurs); immuuntherapie met of zonder microwave bij gevorderd HCC'),
 '41918824': ('hcc-ablatie', AF, 'zwak bewijs: eenarmige serie van 43 patienten over tien jaar met TIPS gevolgd door TACE en ablatie, vooral stentdoorgankelijkheid'),
 '41919579': (None, AF, GK + 'chirurgie van glomus caroticum-tumoren (preoperatieve embolisatie bij één patient)'),
 '41047403': ('wervel-ablatie', AF, 'zwak bewijs: retrospectief, 18 tegen 25, niet gecorrigeerd, follow-up 6 maanden; robotgeassisteerde co-ablatie met vertebroplastiek'),
 '41862827': ('hcc-tace', AF, 'zwak bewijs: eenarmige retrospectieve serie (52 patienten, één centrum) van TACE met tislelizumab en lenvatinib'),
 '42446191': ('hcc-tare', AF, 'zwak bewijs: eenarmige retrospectieve serie van 41 patienten met boosted TARE na TACE-falen, mediane tijd tot lokale progressie niet bereikt'),
 '41753269': ('hcc-tare', GA, 'eenarmige retrospectieve serie (56 patienten); uitkomsten van TARE staan beter in de RCTs en registers op de kaart (onder meer EClinicalMedicine 2026, 989 patienten)'),
 '42707588': ('hcc-tace', AF, 'zwak bewijs: eenarmige retrospectieve serie (52 patienten) van nivolumab, lenvatinib en intra-arteriele therapie'),
 '40418918': (None, AF, GK + 'regionale toegang tot TACE en TARE in de VS (zorggebruik, geen uitkomst)'),
 '42971854': ('hcc-tace', AF, 'zwak bewijs: retrospectief, één centrum, 36 tegen 40, jodium-125-streng bij levervenetrombus; geen standaardtechniek'),
 '43122261': (None, AF, GK + 'CT-textuuranalyse als voorspeller van opname en progressie na TARE (beeldvorming)'),
 '40719926': ('biopsie', GA, 'serie van 58 patienten met percutane biopsie van blaastumoren, diagnostisch bij 94,9%; veiligheid en opbrengst staan beter in de grote series en meta-analyses op de kaart'),
 '42491366': ('hcc-tace', AF, 'zwak bewijs: vier behandelgroepen van 4 tot 15 patienten met tumortrombus in vena cava of atrium, niet gecorrigeerd'),
 '42587589': ('tumorbloeding', GA, 'TAE bij maligne GI-bloeding, 40 patienten, ingedeeld naar CT-extravasatie; maligne GI-bloeding staat beter in J Gastrointest Oncol 2026 (85 patienten) en de meta-analyses op de kaart'),
 '42859607': ('neurolyse', AF, 'geen oncologie: splanchnicus-RFA bij chronische niet-maligne buikpijn'),
 '40779163': ('vertebroplastiek', GA, 'anterolaterale transdiscale vertebroplastiek bij C2/C3-metastasen (54 patienten, één centrum); cervicale vertebroplastiek staat beter in Clarençon et al., Eur Radiol 2019 (cohort met systematische review) op de kaart'),
 '41780673': (None, AF, 'geen oncologie: stenting bij compressie van de linker nierader'),
 '41935364': ('hcc-ablatie', AF, 'zwak bewijs: haalbaarheidsstudie van lipiodolmarkering voor CT-geleide microwave, één centrum, zonder vergelijking'),
 '41709410': (None, AF, 'geen oncologie: benigne juveniel nasofaryngeaal angiofibroom'),
 '41820692': (None, AF, 'geen oncologie: radiochirurgie van arterioveneuze malformaties bij kinderen'),
 '42646914': ('hcc-ablatie', AF, 'verkeerde vraag: krimp van het ablatiegebied op CT na RFA, geen klinische uitkomst'),
 '41624555': (None, AF, GK + 'virtuele blanco beelden van spectrale CT na TACE (beeldvorming)'),
 '42772510': ('hcc-ablatie', GA, 'techniekserie (38 patienten, 46 laesies) van microwave onder cone-beam CT-arteriografie bij echografisch onzichtbare laesies; lokale controle en veiligheid van microwave staan beter in de grotere studies op de kaart'),
 '42439173': ('bot-consolidatie', GA, 'casusserie cementoplastiek van sternum, ribben, clavicula en scapula (43 patienten), pijn semi-kwantitatief; cementoplastiek buiten de wervelkolom staat beter in de meta-analyse CVIR 2015 en Ann Surg Oncol 2021 op de kaart'),
 '41337768': ('vertebroplastiek', AF, 'zwak bewijs: apparaatstudie zonder vergelijking, gemengd osteoporotische en pathologische fracturen'),
 '40499316': ('cca-biliair', GA, 'gedekte tegen ongedekte 12-mm-stents met historische controlegroep (49 tegen 48), niet gerandomiseerd; de vraag is beter beantwoord in de RCTs Eur Radiol 2019 en JVIR 2019 op de kaart'),
 '10.1055/s-0044-1801792': ('rcc-ablatie', GA, 'eenarmige serie microwave bij 49 patienten met T1a/T1b-niermassa; staat beter in JVIR 2026 (206 patienten), Radiology 2020 en de meta-analyse J Endourol 2023 op de kaart'),
 '39540588': ('adrenal-ablatie', AF, 'buiten IR: retroperitoneoscopische adrenalectomie bij metastasen zonder vergelijking met ablatie'),
 '41006019': (None, AF, GK + 'kosteneffectiviteit van atezolizumab-bevacizumab tegen lenvatinib bij intermediair HCC (geen TACE-arm)'),
 '40261573': ('pve', GA, 'PVE voor hemihepatectomie bij HCC in één centrum (58 patienten); staat beter in JACS 2016 (510 patienten) en de meta-analyses op de kaart'),
 '40617122': ('hcc-ablatie', AF, 'zwak bewijs: twee centra uit verschillende perioden (33 tegen 52), centrum- en tijdperkeffect niet te scheiden van de geleiding'),
 '39986373': (None, AF, GK + 'radiologisch-pathologische correlatie van responsbeoordeling na TACE en ablatie voor transplantatie (beeldvorming)'),
 '40803984': (None, AF, GK + 'urotheelcarcinoom van de hoge urinewegen, nierfunctiesparende chirurgie (vooral ureteroscopische ablatie)'),
 '40947514': ('biopsie', GA, 'vacuumbiopsie van wekedelentumoren bij 55 kinderen; biopsie bij kinderen staat beter in de meta-analyse J Pediatr Surg 2024 en Pediatr Radiol 2016 op de kaart'),
 '41081301': ('thyroid-ablatie', OP, 'microwave bij T1N1M0 met hooguit 3 kliermetastasen (41 patienten, mediaan 43 maanden), 5-jaars progressievrije overleving 62,0%; nieuwe subgroep buiten de gangbare indicatie; opgenomen in latest, regel in res_groepen'),
 '39757653': ('long-ablatie', AF, 'zwak bewijs: retrospectief, niet gecorrigeerd, ongespecificeerde longkankerpopulatie, respons na 6 weken'),
 '40729165': ('biopsie', AF, 'verkeerde vraag: sarcopenie als voorspeller van complicaties na longbiopsie, één centrum'),
 '39688248': ('thyroid-ablatie', GA, 'RFA bij recidief schildkliercarcinoom met huidbetrokkenheid (43 patienten), zeldzame subgroep; RFA bij lokaal recidief staat beter in Kim et al., Radiology 2015 en Suh et al., Thyroid 2016 op de kaart'),
 '41315980': (None, AF, 'geen oncologie: TACE met microwave bij hemangiomen van de lever'),
 '40677475': (None, AF, GK + 'preoperatieve embolisatie van paraganglioom van de arteria carotis'),
 '39576304': ('wervel-ablatie', AF, 'zwak bewijs: retrospectief, niet gecorrigeerd (47 tegen 40); microwave met kyfoplastiek staat beter in de meta-analyse Eur Spine J 2026 op de kaart'),
 '39961293': ('net-embolisatie', GA, 'eenarmige serie SIRT bij NET-levermetastasen (50 patienten); staat beter in J Nucl Med 2022 (multicentrisch), het RESiN-register (BMC Cancer 2022) en de meta-analyse J Nucl Med 2014 op de kaart'),
}


def vervang(s, oud, nieuw, label, wijz):
    if nieuw in s:
        return s
    if oud not in s:
        sys.exit(f'TEKST NIET GEVONDEN ({label}): {oud}')
    wijz.append(label)
    return s.replace(oud, nieuw, 1)


def regel_b(card, taal, oud, nieuw, label, wijz):
    hits = [r for g in card[taal]['res_groepen'] for r in g['regels'] if r.get('b') in (oud, nieuw)]
    if len(hits) != 1:
        sys.exit(f'REGEL NIET GEVONDEN ({label})')
    hits[0]['b'] = vervang(hits[0]['b'], oud, nieuw, label, wijz)


def results_regel(card, taal, oud, nieuw, label, wijz):
    idx = [j for j, r in enumerate(card[taal]['results']) if oud in r or nieuw in r]
    if len(idx) != 1:
        sys.exit(f'RESULTSREGEL NIET GEVONDEN ({label})')
    card[taal]['results'][idx[0]] = vervang(card[taal]['results'][idx[0]], oud, nieuw, label, wijz)


def main():
    for t in [p[k] for p in PUBS for k in ('nl', 'en')] + [v[1] for dct in (CRC_RES, CRC_REGEL, LYM_RES, LYM_REGEL) for v in dct.values()] + [r for _, _, r in B.values()]:
        assert '\u2013' not in t and '\u2014' not in t, t
    d = json.load(open('content.json'))
    wijz = []
    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        bestaand_t = {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) not in bestaand and p['titel'].lower() not in bestaand_t:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal][p['lijst']].append([p['titel'], venue, p['url'], p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['kaart'] + ' ' + p['url'])
        if p['auteurs']:
            d['auteurs'].setdefault(norm(p['url']), p['auteurs'])
    # tekstwijziging 1 en 2: crc-tare dosis (results en res_groepen)
    c = d['cards']['crc-tare']
    for taal in ('nl', 'en'):
        results_regel(c, taal, *CRC_RES[taal], f'crc-tare results dosis ({taal})', wijz)
        regel_b(c, taal, *CRC_REGEL[taal], f'crc-tare res_groepen dosis ({taal})', wijz)
    # tekstwijziging 3 en 4: lymfocele (results en res_groepen), plus vgl_res/vgl_pop
    c = d['cards']['lymfocele']
    k = norm('https://doi.org/10.3390/jcm15041346')
    for taal in ('nl', 'en'):
        results_regel(c, taal, *LYM_RES[taal], f'lymfocele results embolisatie ({taal})', wijz)
        regel_b(c, taal, *LYM_REGEL[taal], f'lymfocele res_groepen emb ({taal})', wijz)
        if k not in c[taal]['vgl_res']:
            c[taal]['vgl_res'][k] = LYM_VGL_RES[taal]
            wijz.append(f'lymfocele vgl_res ({taal})')
        c[taal]['vgl_pop'].setdefault(k, 'emb')
    # tekstwijziging 5: thyroid-ablatie, regel N1 in groep 'buiten'
    c = d['cards']['thyroid-ablatie']
    for taal in ('nl', 'en'):
        g = [x for x in c[taal]['res_groepen'] if x['id'] == 'buiten']
        if len(g) != 1:
            sys.exit('GROEP buiten NIET GEVONDEN')
        g = g[0]
        oud, nieuw = THY_TITEL[taal]
        if g['titel'] == oud:
            g['titel'] = nieuw
            wijz.append(f'thyroid titel buiten ({taal})')
        elif g['titel'] != nieuw:
            sys.exit(f'TITEL buiten ONVERWACHT ({taal}): {g["titel"]}')
        if not any('Zhao et al., Int J Hyperthermia 2025' in r['b'] for r in g['regels']):
            if len(g['regels']) >= 4:
                sys.exit('GROEP buiten VOL')
            g['regels'].append(THY_REGEL[taal])
            wijz.append(f'thyroid regel N1 ({taal})')
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    # gezien
    items = json.load(open('data/archief/grens.json'))['items']
    per = {}
    for it in items:
        if not (2022 <= int(it['jaar']) <= 2026):
            continue
        for s in (str(it.get('pmid') or ''), (it.get('doi') or '').lower()):
            if s:
                per.setdefault(s, it)
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for sleutel, (kaart, besluit, reden) in B.items():
        it = per.get(sleutel.lower())
        if it is None:
            sys.exit(f'ITEM NIET GEVONDEN: {sleutel}')
        doi, pmid = it.get('doi'), (str(it['pmid']) if it.get('pmid') else None)
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        e = {}
        if doi:
            e['doi'] = doi
        if pmid:
            e['pmid'] = pmid
        e.update({'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': kaart,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e); nieuw += 1
        if doi: al_doi.add(doi.lower())
        if pmid: al_pmid.add(pmid)
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')

    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(B), Counter(b[1] for b in B.values()))
    print('nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
