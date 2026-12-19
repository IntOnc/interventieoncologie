#!/usr/bin/env python3
"""Inhaalslag paginamodel 19-12-2026, werker 2: pve (alle stappen en stap 5, lay 2).
Herdraaibaar: zet de velden van deze pagina op een vaste inhoud. Getallen alleen uit
data/bronnen/abstracts.json, data/archief/screening/*.json (abstracts van de pagina) en de
nagelezen pagina's: CIRSE-standaard 2024 (PMC11303578), richtlijnmodule Locoregionale behandeling
levermetastasen (richtlijnendatabase, 6-3-2025), Huang et al. (jcancer.org) en Bell et al. (BJS Open)."""
import json, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda p: os.path.join(ROOT, p)
ID = 'pve'
DATUM = '2026-12-19'


def schrijf_zoals(p, d, origineel):
    eind = '\n' if origineel.endswith('\n') else ''
    ea = '\\u00' in origineel and 'é' not in origineel
    with open(P(p), 'w', encoding='utf-8') as f:
        f.write(json.dumps(d, ensure_ascii=ea, indent=1) + eind)


GL_CIRSE = 'https://doi.org/10.1007/s00270-024-03743-8'
GL_NL_OUD = 'https://richtlijnendatabase.nl/richtlijn/colorectaal_carcinoom_crc/startpagina_-_colorectaal_carcinoom.html'
GL_NL = 'https://richtlijnendatabase.nl/richtlijn/colorectaal_carcinoom_crc/gemetastaseerd_colorectaalcarcinoom_crc/locoregionale_behandeling_levermetastasen.html'

# genormaliseerde sleutels (vgl_pop en vgl_res)
U = {
    'bell': 'academic.oup.com/bjsopen/article/6/6/zrac131/6832521',
    'che': 'doi.org/10.1097/jcma.0000000000001313',
    'dragon0': 'doi.org/10.1093/bjs/znae087',
    'fotiadou': 'doi.org/10.1016/j.hpb.2026.04.464',
    'isfordink': 'pubmed.ncbi.nlm.nih.gov/28807245',
    'chebaro': 'doi.org/10.1097/sla.0000000000005121',
    'farges': 'doi.org/10.1097/01.sla.0000048447.16651.7b',
    'ligro': 'doi.org/10.1097/sla.0000000000002511',
    'giglio': 'doi.org/10.1245/s10434-016-5264-6',
    'fischer': 'doi.org/10.1001/jamasurg.2013.2126',
    'li': 'doi.org/10.21037/hbsn-20-264',
    'chan': 'doi.org/10.1097/sla.0000000000003433',
    'beppu': 'doi.org/10.1016/j.jamcollsurg.2016.03.023',
    'liao': 'doi.org/10.1007/s13304-023-01571-y',
    'olthof': 'doi.org/10.1245/s10434-020-08258-3',
    'garlipp': 'doi.org/10.1002/hep.26947',
    'hughes': 'doi.org/10.1016/j.surg.2026.110614',
}
VGL_POP = {
    U['bell']: 'alle', U['che']: 'alle', U['dragon0']: 'alle', U['fotiadou']: 'alle', U['isfordink']: 'alle',
    U['chebaro']: 'alle', U['farges']: 'alle',
    U['ligro']: 'crlm', U['giglio']: 'crlm', U['fischer']: 'crlm',
    U['li']: 'hcc', U['chan']: 'hcc', U['beppu']: 'hcc', U['liao']: 'hcc',
    U['olthof']: 'pcca',
    U['garlipp']: 'tech', U['hughes']: 'tech',
}

T = {
 'nl': {
  'naam_kort': 'PVE',
  'grade': 'Bewijs: meta-analyses van cohortstudies en niet-gerandomiseerde vergelijkingen; PVE is nooit gerandomiseerd tegen geen voorbereiding. Gerandomiseerd zijn alleen ALPPS tegen tweetrapshepatectomie met PVE (LIGRO) en twee embolisatiemiddelen (BestFLR); de gerandomiseerde DRAGON 2 tegen dubbele-vene-embolisatie loopt.',
  'bl': 'Vena porta-embolisatie (PVE) laat de toekomstige leverrest groeien, zodat een grote leverresectie mogelijk wordt als die rest te klein is.\n\nIn een meta-analyse van 26 studies (2335 patiënten) volgde na PVE bij 76% een resectie (Huang et al., J Cancer 2021). ALPPS bracht in de gerandomiseerde LIGRO-trial vaker tot resectie dan tweetrapshepatectomie met PVE of ligatie (92% tegen 57%; Sandstrom et al., Ann Surg 2018), en dubbele-vene-embolisatie gaf in meta-analyses meer groei (Bell et al., BJS Open 2022). De indicatie is een leverrest onder 20% bij een gezonde lever, onder 30% na chemotherapie en onder 40% bij cirrose of cholestase (CIRSE-standaard 2024).',
  'pos_g': 'Standaard voorbereidende stap vóór een grote leverresectie bij een te kleine toekomstige leverrest (CIRSE-standaard 2024); de Nederlandse richtlijn laat de keuze tussen PVE, radio-embolisatie en tweetrapshepatectomie aan lokale ervaring.',
  'crit': [
   'Grote leverresectie gepland met een toekomstige leverrest onder 20% (gezonde lever), 30% (na chemotherapie) of 40% (cirrose of cholestase) (CIRSE-standaard 2024).',
   'Vooral colorectale levermetastasen, cholangiocarcinoom en HCC (Wajswol et al., Cardiovasc Intervent Radiol 2018); PVE bereidt de resectie voor en behandelt de tumor niet.',
   'Volumetrie 14 tot 28 dagen na de embolisatie; een groei van meer dan 2% per week (kinetische groeisnelheid) geldt als veilig voor de resectie (CIRSE-standaard 2024).'
  ],
  'lim': [
   'Bij 24% volgt geen resectie, door onvoldoende groei, tumorprogressie of extrahepatische ziekte (Huang et al., J Cancer 2021).',
   'Tumorgroei in de wachttijd: bij colorectale metastasen progredieerde zonder chemotherapie ongeveer een derde van de laesies, met chemotherapie 18,9% (Fischer et al., JAMA Surg 2013).',
   'Cirrose remt de groei (van Lienden et al., Cardiovasc Intervent Radiol 2013); bij behoefte aan snelle, sterke groei komen dubbele-vene-embolisatie (volgens de NL-richtlijn bij voorkeur in studieverband) of ALPPS in beeld.'
  ],
  'results': [
   '<b>Resectie na PVE</b>: bij 76% van 2335 patiënten (Huang et al., J Cancer 2021); bij HCC bij 91% (Charalel et al., Curr Oncol Rep 2021).',
   '<b>Groei van de leverrest</b>: gemiddeld 37,9% (van Lienden et al., Cardiovasc Intervent Radiol 2013); met NBCA meer dan met PVA-partikels en coils, 57% tegen 37% na 28 dagen (BestFLR; Luz et al., Radiology 2021).',
   '<b>Uitval vóór de resectie</b>: door tumorprogressie bij 6,1% en onvoldoende groei bij 2,8% (van Lienden et al., Cardiovasc Intervent Radiol 2013); bij een zeer kleine leverrest geen resectie bij 27,8%, vooral door progressie (Shindoh et al., J Am Coll Surg 2013).',
   '<b>Veiligheid</b>: technisch succes 99,3%, ernstige complicaties 2,5% en sterfte 0,1% (van Lienden et al., Cardiovasc Intervent Radiol 2013).',
   '<b>Dubbele-vene-embolisatie</b>: in DRAGON 1 (43 centra) resectie bij 86 van 96, maar 90-dagensterfte na de resectie 8% en leverfalen graad B/C 22% (DRAGON 1, Lancet Reg Health Eur 2025).'
  ],
  'sterk_punten': [
   '<b>Minder complicaties dan ALPPS</b>: in een gerandomiseerde studie bij HCC ernstige complicaties na de hepatectomie 20,0% na TACE plus PVE tegen 54,1% na ALPPS (p=0,007) (Li et al., Hepatobiliary Surg Nutr 2022).',
   '<b>Minder leverfalen na resectie</b>: bij perihilair cholangiocarcinoom na propensity-matching leverfalen 8% tegen 36% en 90-dagensterfte 7% tegen 18% met tegen zonder PVE (Olthof et al., Ann Surg Oncol 2020).',
   '<b class="kant">Kanttekening</b>: ALPPS bracht vaker tot resectie (92% tegen 57%; Sandstrom et al., Ann Surg 2018), en dubbele-vene-embolisatie gaf meer groei (66% tegen 27%) en minder uitval vóór de operatie (13% tegen 25%) (Bell et al., BJS Open 2022).'
  ],
  'sterk_kort': [
   ['Minder complicaties dan ALPPS', 'ernstig 20,0% tegen 54,1% (gerandomiseerd, HCC)'],
   ['Minder leverfalen na resectie', '8% tegen 36% bij perihilair cholangiocarcinoom (gematcht)']
  ],
  'nl_regel': '<b>In Nederland</b> De <a href="' + GL_NL + '" target="_blank" rel="noopener">richtlijn Colorectaal carcinoom (2025)</a> laat de keuze tussen vena porta-embolisatie, radio-embolisatie en tweetrapshepatectomie over aan lokale ervaring; na resectie moet meer dan 20% van het levervolume overblijven. Veneuze deprivatie bij voorkeur in studieverband.',
  'gl_kort': {
   GL_CIRSE: 'Indicatie bij een toekomstige leverrest onder 20% (gezonde lever), 30% (na chemotherapie) of 40% (cirrose of cholestase); geen absolute contra-indicaties als de patiënt geschikt is voor een grote hepatectomie. NBCA is de eerste keus. Dubbele-vene-embolisatie kan bij behoefte aan snelle, sterke groei, maar kost meer tijd en geld en geeft mogelijk meer bijwerkingen.',
   GL_NL: 'Kies tussen vena porta-embolisatie, radio-embolisatie of tweetrapshepatectomie op basis van lokale ervaring en expertise; na resectie moet meer dan 20% van het levervolume overblijven (gezonde lever, geen inductietherapie). Veneuze deprivatie bij voorkeur in studieverband; ALPPS geldt als experimenteel.',
  },
  'guide_cirse': '<b>Bron:</b> de praktijkstandaard van de interventieradiologische beroepsvereniging (CIRSE) over PVE en dubbele-vene-embolisatie. <b>Standpunt:</b> PVE of dubbele-vene-embolisatie bij een toekomstige leverrest onder 20% (gezonde lever), 30% (na chemotherapie) of 40% (cirrose of cholestase); geen absolute contra-indicaties bij een patiënt die geschikt is voor grote hepatectomie; NBCA als eerste keus; volumetrie 14 tot 28 dagen na de ingreep. <b>Betekenis:</b> de IR-standaard voor deze techniek.',
  'guide_nl': ['Richtlijn Colorectaal carcinoom - Locoregionale behandeling levermetastasen', 'Richtlijnendatabase (NL) · 2025', GL_NL,
               '<b>Bron:</b> de Nederlandse richtlijn Colorectaal carcinoom, module locoregionale behandeling van levermetastasen (6 maart 2025). <b>Standpunt:</b> keuze tussen vena porta-embolisatie, radio-embolisatie of tweetrapshepatectomie op basis van lokale ervaring en expertise; na resectie moet meer dan 20% van het levervolume overblijven; veneuze deprivatie bij voorkeur in studieverband; ALPPS experimenteel. <b>Betekenis:</b> nationale context voor de indicatiestelling.',
               202503],
  'alt_alpps': 'Chirurgische tweetrapsbenadering met snellere groei en vaker een resectie, maar in een gerandomiseerde studie bij HCC meer ernstige complicaties dan TACE plus PVE; volgens de NL-richtlijn experimenteel.',
  'res_noot': 'Het bewijs voor PVE zelf komt uit cohorten en meta-analyses daarvan; PVE is nooit gerandomiseerd tegen geen voorbereiding. De meeste vergelijkingen zijn niet gerandomiseerd; de gerandomiseerde DRAGON 2 (PVE tegen dubbele-vene-embolisatie) loopt.',
  'groepen': [
   {'id': 'alle', 'titel': 'Groei van de leverrest en resectie',
    'regels': [
     {'m': 'Resectie na PVE', 'g': '76%', 'b': '26 studies, 2335 patiënten (Huang et al., J Cancer 2021)'},
     {'m': 'Groei van de toekomstige leverrest', 'g': '37,9%', 'b': 'Gemiddeld; 44 studies, 1791 patiënten (van Lienden et al., Cardiovasc Intervent Radiol 2013)'},
     {'m': 'Geen resectie door tumorprogressie', 'g': '6,1%', 'b': 'Door onvoldoende groei 2,8% (van Lienden et al., Cardiovasc Intervent Radiol 2013)'},
     {'m': 'Dubbele-vene-embolisatie tegen ALPPS: geslaagde resectie', 'g': '72,6% tegen 90,6%', 'b': 'Retrospectief, 8 Franse centra, 209 patiënten; kortere opname na dubbele-vene-embolisatie (Chebaro et al., Ann Surg 2021)'},
    ],
    'vgl_sam': {
     'lvd|pve': {
      'k': 'Meer groei (66% tegen 27%) en minder uitval vóór de operatie (13% tegen 25%) na dubbele-vene-embolisatie dan na PVE (Bell et al., BJS Open 2022).',
      'o': 'Mediane overleving niet bereikt tegen 20 maanden na PVE alleen (HR 0,46; DRAGON 0, Korenblik et al., Br J Surg 2024), niet gerandomiseerd.',
      'b': 'Perioperatieve sterfte 1% tegen 10% (Bell et al., BJS Open 2022); minder leverfalen na resectie (OR 0,45) en vaker een voltooide resectie (OR 1,73) (Che et al., J Chin Med Assoc 2025).',
      'n': 'Twee meta-analyses van retrospectieve vergelijkingen en een multicentrisch cohort; de gerandomiseerde DRAGON 2 loopt.'},
     'pve|chirurgie': {
      'k': 'ALPPS gaf snellere groei en vaker een voltooide hepatectomie dan PVE (OR 13,75), maar een slechtere ziektevrije overleving na 1 jaar; chirurgische poortaderligatie gaf evenveel groei als PVE.',
      'o': 'Ziektevrije overleving na 1 jaar slechter na ALPPS dan na PVE (OR 0,45; p=0,03) (Fotiadou et al., HPB 2026).',
      'b': 'Poortaderligatie tegen PVE: groei 38,5% tegen 43,2% (p=0,39), geen verschil in morbiditeit of sterfte, wel minder afgelaste resecties na ligatie (p=0,002) (Isfordink et al., Surg Oncol 2017).',
      'n': 'Meta-analyses van retrospectieve studies, overwegend met ernstig risico op bias.'},
     'pve+chirurgie|chirurgie': {
      'k': 'Bij een gezonde lever veranderde PVE het beloop na rechter hemihepatectomie niet; bij chronische leverziekte gaf PVE minder complicaties en een kortere opname.',
      'n': 'Eén prospectieve studie met afwisselende toewijzing, niet gerandomiseerd (55 patiënten; Farges et al., Ann Surg 2003).'},
    }},
   {'id': 'crlm', 'titel': 'Colorectale levermetastasen',
    'regels': [
     {'m': 'Dubbele-vene-embolisatie: resectie', 'g': '86 van 96', 'b': '90-dagensterfte na de resectie 8%, leverfalen graad B/C 22%; eenarmig, 43 centra (DRAGON 1, Lancet Reg Health Eur 2025)'},
     {'m': 'Progressie in de wachttijd, met chemotherapie', 'g': '18,9%', 'b': 'Zonder chemotherapie ongeveer een derde van de laesies; per laesie, niet gerandomiseerd (Fischer et al., JAMA Surg 2013)'},
    ],
    'vgl_sam': {
     'pve|chirurgie': {
      'k': 'In de gerandomiseerde LIGRO-trial haalden meer patiënten de resectie met ALPPS dan met tweetrapshepatectomie met PVE of ligatie: 92% tegen 57%.',
      'b': 'Tweetraps tegen ALPPS: ernstige complicaties 43% tegen 43%, 90-dagensterfte 6,1% tegen 8,3%, niet significant verschillend (Sandstrom et al., Ann Surg 2018).',
      'n': 'Eén multicentrische RCT (97 patiënten); 12 patiënten met te weinig groei na tweetraps kregen alsnog ALPPS.'},
     'pve+chirurgie|chirurgie': {
      'k': 'Resectie na PVE gaf geen meer intrahepatisch recidief en geen slechtere overleving dan directe resectie.',
      'o': 'Intrahepatisch recidief OR 0,78 (95%-BI 0,42 tot 1,44); 3-jaarsoverleving OR 0,80 en 5-jaarsoverleving OR 1,12 (Giglio et al., Ann Surg Oncol 2016).',
      'n': 'Meta-analyse van zes niet-gerandomiseerde studies (668 patiënten); wie PVE nodig heeft, verschilt van wie direct geopereerd wordt.'},
    }},
   {'id': 'hcc', 'titel': 'Hepatocellulair carcinoom',
    'regels': [
     {'m': 'Hepatectomie na PVE', 'g': '91%', 'b': '21 studies, 636 patiënten; groei 30,9% (Charalel et al., Curr Oncol Rep 2021)'},
     {'m': 'Ernstige complicaties', 'g': '5%', 'b': 'Gepoold over 21 studies (Charalel et al., Curr Oncol Rep 2021)'},
    ],
    'vgl_sam': {
     'pve|chirurgie': {
      'k': 'ALPPS bracht bij HBV-gerelateerd HCC vaker tot resectie dan TACE plus PVE (97,4% tegen 65,8%) en gaf een betere 3-jaarsoverleving, met <span class="irplus">minder dan half zoveel ernstige complicaties na PVE</span>.',
      'o': '3-jaarsoverleving 42,1% na TACE plus PVE tegen 65,8% na ALPPS (HR 0,50); onder geresecteerde patiënten geen verschil (HR 0,80; p=0,595) (Li et al., Hepatobiliary Surg Nutr 2022). Niet gerandomiseerd: 5-jaarsoverleving 64,1% na PVE tegen 46,8% na ALPPS (p=0,234) (Chan et al., Ann Surg 2021).',
      'b': 'Ernstige complicaties 20,0% tegen 54,1% (p=0,007) (Li et al., Hepatobiliary Surg Nutr 2022).',
      'n': 'Eén kleine gerandomiseerde studie in één centrum (76 patiënten) en een ongecorrigeerd cohort.'},
     'pve+chirurgie|chirurgie': {
      'k': 'Na PVE en rechter hemihepatectomie een vergelijkbare langetermijnuitkomst als na directe resectie.',
      'o': '5-jaarsoverleving 58,6% tegen 52,8%; recidiefvrije overleving 36,4% tegen 35,3% (Beppu et al., J Am Coll Surg 2016).',
      'n': 'Gematcht cohort (148 paren); alleen geresecteerde patiënten, dus wie na PVE niet aan resectie toekwam telt niet mee.'},
     'pve+tace|pve': {
      'k': 'TACE vóór PVE gaf vaker een hepatectomie (OR 2,37) en een betere overleving dan PVE alleen.',
      'o': 'Totale overleving HR 0,55 (p=0,001); ziektevrije overleving HR 0,61 (Liao et al., Updates Surg 2023).',
      'b': 'Geen verschil in morbiditeit, sterfte of leverfalen na hepatectomie (Liao et al., Updates Surg 2023).',
      'n': 'Meta-analyse van vijf vergelijkende studies (411 patiënten); het abstract noemt geen gerandomiseerde studies, dus selectie kan meespelen.'},
    }},
   {'id': 'pcca', 'titel': 'Perihilair cholangiocarcinoom',
    'regels': [
     {'m': 'Indicatie bij een leverrest onder 40%', 'g': '90%', 'b': 'Van de patiënten in 45 publicaties (Higuchi et al., J Hepatobiliary Pancreat Sci 2014)'},
     {'m': 'Sterfte na hepatectomie', 'g': '3,7%', 'b': 'Tegen 1,9% bij andere levertumoren (Higuchi et al., J Hepatobiliary Pancreat Sci 2014)'},
    ],
    'vgl_sam': {
     'pve+chirurgie|chirurgie': {
      'k': 'Na propensity-matching <span class="irplus">minder leverfalen en een lagere 90-dagensterfte</span> na resectie met PVE vooraf.',
      'o': '90-dagensterfte 7% tegen 18% (p=0,03) (Olthof et al., Ann Surg Oncol 2020).',
      'b': 'Leverfalen 8% tegen 36% en gallekkage 10% tegen 35%. Zonder matching hadden patiënten met PVE juist vaker leverfalen (27% tegen 14%) en een hogere sterfte (18% tegen 12%) (Olthof et al., Ann Surg Oncol 2020).',
      'n': 'Internationaal cohort uit 20 centra, 98 gematchte paren; niet gerandomiseerd.'},
    }},
   {'id': 'tech', 'titel': 'Veiligheid en techniek',
    'regels': [
     {'m': 'Technisch succes', 'g': '99,3%', 'b': 'Ernstige complicaties 2,5%, sterfte 0,1%; 1791 patiënten (van Lienden et al., Cardiovasc Intervent Radiol 2013)'},
     {'m': 'Complicaties door PVE', 'g': '10,6%', 'b': 'Zonder gevolgen voor de geplande resectie (Huang et al., J Cancer 2021)'},
     {'m': 'NBCA tegen PVA-partikels met coils: voldoende groei na 14 dagen', 'g': '87% tegen 53%', 'b': 'Gerandomiseerd, 60 patiënten, één centrum (BestFLR; Luz et al., Radiology 2021)'},
     {'m': 'Segmentele tegen hoofdstam-PVE: groei', 'g': '47,15% tegen 40,78%', 'b': 'Niet significant (p=0,54); retrospectief, 220 patiënten (Can et al., CVIR Endovasc 2025)'},
    ],
    'vgl_sam': {
     'pve|tare': {
      'k': 'PVE gaf meer groei van de leverrest dan radio-embolisatie (61,5% tegen 29%; p<0,001); vóór grote hepatectomie waren leverfalen en ernstige morbiditeit gelijk.',
      'b': 'Ernstig leverfalen 11,2% tegen 9,9% (p=0,695) en ernstige morbiditeit 36,6% tegen 34,3% na PVE tegen transarteriële embolisatie (Hughes et al., Surgery 2026).',
      'n': 'Gematcht cohort (26 paren; Garlipp et al., Hepatology 2014) en een Amerikaans register (1240 patiënten); radio-embolisatie behandelt ook de tumor.'},
    }},
  ],
  'vgl_sam_plat': {
   'lvd|pve': 'Dubbele-vene-embolisatie gaf in meta-analyses van retrospectieve studies meer groei dan PVE (66% tegen 27%), minder uitval vóór de operatie (13% tegen 25%) en minder perioperatieve sterfte (1% tegen 10%) (Bell et al., BJS Open 2022), en minder leverfalen (OR 0,45; Che et al., J Chin Med Assoc 2025). De gerandomiseerde DRAGON 2 loopt.',
   'pve|chirurgie': 'ALPPS bracht in de gerandomiseerde LIGRO-trial vaker tot resectie dan tweetraps met PVE (92% tegen 57%; Sandstrom et al., Ann Surg 2018) bij gelijke ernstige complicaties (43%). Bij HCC gaf ALPPS meer resecties en een betere 3-jaarsoverleving, maar ernstige complicaties 54,1% tegen 20,0% (Li et al., Hepatobiliary Surg Nutr 2022).',
   'pve+chirurgie|chirurgie': 'Resectie na PVE gaf bij colorectale metastasen geen meer recidief (OR 0,78; Giglio et al., Ann Surg Oncol 2016) en bij HCC een vergelijkbare 5-jaarsoverleving (58,6% tegen 52,8%; Beppu et al., J Am Coll Surg 2016). Bij perihilair cholangiocarcinoom gematcht minder leverfalen (8% tegen 36%), ongematcht juist meer (27% tegen 14%) (Olthof et al., Ann Surg Oncol 2020).',
   'pve+tace|pve': 'Bij HCC gaf TACE vóór PVE vaker een hepatectomie (OR 2,37) en een betere totale overleving (HR 0,55) dan PVE alleen, zonder meer complicaties; vijf niet-gerandomiseerde studies (Liao et al., Updates Surg 2023).',
   'pve|tare': 'PVE gaf meer groei dan radio-embolisatie (61,5% tegen 29%; Garlipp et al., Hepatology 2014), met gelijk ernstig leverfalen (11,2% tegen 9,9%) en ernstige morbiditeit (Hughes et al., Surgery 2026); beide niet gerandomiseerd.',
  },
  'vgl_res': {
   U['bell']: 'Meer groei na dubbele-vene-embolisatie (66% tegen 27%), minder uitval vóór de operatie (13% tegen 25%; OR 0,53) en perioperatieve sterfte 1% tegen 10%.',
   U['che']: 'Na dubbele-vene-embolisatie vaker een voltooide resectie (OR 1,73) en minder leverfalen (OR 0,45) dan na PVE; geen gerandomiseerde studies in het abstract.',
   U['dragon0']: 'Resectie 92% na PVE met levervene-embolisatie tegen 68% na PVE alleen; mediane overleving niet bereikt tegen 20 maanden (HR 0,46).',
   U['fotiadou']: 'ALPPS gaf vaker een voltooide hepatectomie dan PVE (OR 13,75), maar <span class="irplus">een slechtere ziektevrije overleving na 1 jaar</span> (OR 0,45; p=0,03).',
   U['isfordink']: 'Groei 43,2% na PVE tegen 38,5% na poortaderligatie (p=0,39), zonder verschil in morbiditeit of sterfte; minder afgelaste resecties na ligatie (p=0,002).',
   U['chebaro']: 'Geslaagde resectie 72,6% na dubbele-vene-embolisatie tegen 90,6% na ALPPS (p<0,001); <span class="irplus">kortere operatie en opname</span> na embolisatie.',
   U['farges']: 'Groei 44% bij een gezonde en 35% bij een zieke lever; geen voordeel bij een gezonde lever, <span class="irplus">minder complicaties bij chronische leverziekte</span>.',
   U['ligro']: 'Resectie 57% na tweetraps met PVE of ligatie tegen 92% na ALPPS; ernstige complicaties 43% tegen 43%, 90-dagensterfte 6,1% tegen 8,3%.',
   U['giglio']: '<span class="irplus">Geen meer intrahepatisch recidief na PVE</span> (OR 0,78; 95%-BI 0,42 tot 1,44); 3-jaarsoverleving OR 0,80.',
   U['fischer']: 'Zonder chemotherapie na PVE progredieerde ongeveer een derde van de laesies, met chemotherapie 18,9% (p=0,03); per laesie geteld.',
   U['li']: 'Resectie 65,8% na TACE plus PVE tegen 97,4% na ALPPS; 3-jaarsoverleving 42,1% tegen 65,8% (HR 0,50); <span class="irplus">ernstige complicaties 20,0% tegen 54,1%</span>.',
   U['chan']: 'Resectie 67,7% na PVE tegen 97,8% na ALPPS; 5-jaarsoverleving 64,1% tegen 46,8% (p=0,234), morbiditeit niet verschillend.',
   U['beppu']: '<span class="irplus">5-jaarsoverleving 58,6% tegen 52,8%</span> na PVE tegen directe resectie; recidiefvrij 36,4% tegen 35,3%.',
   U['liao']: 'TACE plus PVE tegen PVE alleen: hepatectomie OR 2,37, totale overleving HR 0,55; morbiditeit en leverfalen niet verschillend.',
   U['olthof']: 'Gematcht <span class="irplus">leverfalen 8% tegen 36%</span> en 90-dagensterfte 7% tegen 18%; ongematcht leverfalen 27% tegen 14% en sterfte 18% tegen 12%.',
   U['garlipp']: 'Groei van de leverrest 61,5% na PVE tegen 29% na radio-embolisatie (p<0,001); radio-embolisatie behandelt ook de tumor.',
   U['hughes']: 'Ernstig leverfalen 11,2% na PVE tegen 9,9% na transarteriële embolisatie (p=0,695); ernstige morbiditeit 36,6% tegen 34,3%.',
  },
 },
 'en': {
  'naam_kort': 'PVE',
  'grade': 'Evidence: meta-analyses of cohort studies and non-randomised comparisons; PVE has never been randomised against no preparation. Only ALPPS versus two-stage hepatectomy with PVE (LIGRO) and two embolic agents (BestFLR) were randomised; the randomised DRAGON 2 trial against double vein embolization is ongoing.',
  'bl': 'Portal vein embolization (PVE) grows the future liver remnant, so that a major liver resection becomes possible when that remnant is too small.\n\nIn a meta-analysis of 26 studies (2335 patients), 76% proceeded to resection after PVE (Huang et al., J Cancer 2021). In the randomised LIGRO trial ALPPS led to resection more often than two-stage hepatectomy with PVE or ligation (92% versus 57%; Sandstrom et al., Ann Surg 2018), and double vein embolization gave more growth in meta-analyses (Bell et al., BJS Open 2022). The indication is a remnant below 20% in a healthy liver, below 30% after chemotherapy and below 40% with cirrhosis or cholestasis (CIRSE standard 2024).',
  'pos_g': 'Standard preparatory step before major liver resection when the future liver remnant is too small (CIRSE standard 2024); the Dutch guideline leaves the choice between PVE, radioembolization and two-stage hepatectomy to local experience.',
  'crit': [
   'Planned major liver resection with a future liver remnant below 20% (healthy liver), 30% (after chemotherapy) or 40% (cirrhosis or cholestasis) (CIRSE standard 2024).',
   'Mainly colorectal liver metastases, cholangiocarcinoma and HCC (Wajswol et al., Cardiovasc Intervent Radiol 2018); PVE prepares the resection and does not treat the tumour.',
   'Volumetry 14 to 28 days after embolization; growth of more than 2% per week (kinetic growth rate) is considered safe for resection (CIRSE standard 2024).'
  ],
  'lim': [
   'In 24% no resection follows, because of insufficient growth, tumour progression or extrahepatic disease (Huang et al., J Cancer 2021).',
   'Tumour growth while waiting: in colorectal metastases about one third of lesions progressed without chemotherapy, 18.9% with chemotherapy (Fischer et al., JAMA Surg 2013).',
   'Cirrhosis impairs growth (van Lienden et al., Cardiovasc Intervent Radiol 2013); when fast, strong growth is needed, double vein embolization (according to the Dutch guideline preferably within a study) or ALPPS come into view.'
  ],
  'results': [
   '<b>Resection after PVE</b>: in 76% of 2335 patients (Huang et al., J Cancer 2021); in HCC in 91% (Charalel et al., Curr Oncol Rep 2021).',
   '<b>Growth of the remnant</b>: on average 37.9% (van Lienden et al., Cardiovasc Intervent Radiol 2013); more with NBCA than with PVA particles and coils, 57% versus 37% at 28 days (BestFLR; Luz et al., Radiology 2021).',
   '<b>Drop-out before resection</b>: because of tumour progression in 6.1% and insufficient growth in 2.8% (van Lienden et al., Cardiovasc Intervent Radiol 2013); with a very small remnant no resection in 27.8%, mostly because of progression (Shindoh et al., J Am Coll Surg 2013).',
   '<b>Safety</b>: technical success 99.3%, major complications 2.5% and mortality 0.1% (van Lienden et al., Cardiovasc Intervent Radiol 2013).',
   '<b>Double vein embolization</b>: in DRAGON 1 (43 centres) resection in 86 of 96, but 90-day mortality after resection 8% and grade B/C liver failure 22% (DRAGON 1, Lancet Reg Health Eur 2025).'
  ],
  'sterk_punten': [
   '<b>Fewer complications than ALPPS</b>: in a randomised study in HCC, major complications after hepatectomy 20.0% after TACE plus PVE versus 54.1% after ALPPS (p=0.007) (Li et al., Hepatobiliary Surg Nutr 2022).',
   '<b>Less liver failure after resection</b>: in perihilar cholangiocarcinoma after propensity matching, liver failure 8% versus 36% and 90-day mortality 7% versus 18% with versus without PVE (Olthof et al., Ann Surg Oncol 2020).',
   '<b class="kant">Caveat</b>: ALPPS led to resection more often (92% versus 57%; Sandstrom et al., Ann Surg 2018), and double vein embolization gave more growth (66% versus 27%) and fewer drop-outs before surgery (13% versus 25%) (Bell et al., BJS Open 2022).'
  ],
  'sterk_kort': [
   ['Fewer complications than ALPPS', 'major 20.0% versus 54.1% (randomised, HCC)'],
   ['Less liver failure after resection', '8% versus 36% in perihilar cholangiocarcinoma (matched)']
  ],
  'nl_regel': '<b>In the Netherlands</b> The <a href="' + GL_NL + '" target="_blank" rel="noopener">Colorectal cancer guideline (2025)</a> leaves the choice between portal vein embolization, radioembolization and two-stage hepatectomy to local experience; more than 20% of the liver volume must remain after resection. Venous deprivation preferably within a study.',
  'gl_kort': {
   GL_CIRSE: 'Indicated with a future liver remnant below 20% (healthy liver), 30% (after chemotherapy) or 40% (cirrhosis or cholestasis); no absolute contraindications if the patient is fit for major hepatectomy. NBCA is the first choice. Double vein embolization can be used when fast, strong growth is needed, but takes more time and money and may cause more adverse events.',
   GL_NL: 'Choose between portal vein embolization, radioembolization or two-stage hepatectomy based on local experience and expertise; more than 20% of the liver volume must remain after resection (healthy liver, no induction therapy). Venous deprivation preferably within a study; ALPPS is considered experimental.',
  },
  'guide_cirse': '<b>Source:</b> the practice standard from the IR professional society (CIRSE) on PVE and double vein embolization. <b>Position:</b> PVE or double vein embolization with a future liver remnant below 20% (healthy liver), 30% (after chemotherapy) or 40% (cirrhosis or cholestasis); no absolute contraindications in a patient fit for major hepatectomy; NBCA as first choice; volumetry 14 to 28 days after the procedure. <b>Significance:</b> the IR standard for this technique.',
  'guide_nl': ['Richtlijn Colorectaal carcinoom - Locoregionale behandeling levermetastasen', 'Richtlijnendatabase (NL) · 2025', GL_NL,
               '<b>Source:</b> the Dutch Colorectal cancer guideline, module on locoregional treatment of liver metastases (6 March 2025). <b>Position:</b> choice between portal vein embolization, radioembolization or two-stage hepatectomy based on local experience and expertise; more than 20% of the liver volume must remain after resection; venous deprivation preferably within a study; ALPPS experimental. <b>Significance:</b> national context for the indication.',
               202503],
  'alt_alpps': 'Surgical two-stage approach with faster growth and more resections, but in a randomised study in HCC more major complications than TACE plus PVE; experimental according to the Dutch guideline.',
  'res_noot': 'The evidence for PVE itself comes from cohorts and their meta-analyses; PVE has never been randomised against no preparation. Most comparisons are not randomised; the randomised DRAGON 2 trial (PVE versus double vein embolization) is ongoing.',
  'groepen': [
   {'id': 'alle', 'titel': 'Remnant growth and resection',
    'regels': [
     {'m': 'Resection after PVE', 'g': '76%', 'b': '26 studies, 2335 patients (Huang et al., J Cancer 2021)'},
     {'m': 'Growth of the future liver remnant', 'g': '37.9%', 'b': 'Mean; 44 studies, 1791 patients (van Lienden et al., Cardiovasc Intervent Radiol 2013)'},
     {'m': 'No resection because of tumour progression', 'g': '6.1%', 'b': 'Because of insufficient growth 2.8% (van Lienden et al., Cardiovasc Intervent Radiol 2013)'},
     {'m': 'Double vein embolization versus ALPPS: successful resection', 'g': '72.6% versus 90.6%', 'b': 'Retrospective, 8 French centres, 209 patients; shorter stay after double vein embolization (Chebaro et al., Ann Surg 2021)'},
    ],
    'vgl_sam': {
     'lvd|pve': {
      'k': 'More growth (66% versus 27%) and fewer drop-outs before surgery (13% versus 25%) after double vein embolization than after PVE (Bell et al., BJS Open 2022).',
      'o': 'Median survival not reached versus 20 months after PVE alone (HR 0.46; DRAGON 0, Korenblik et al., Br J Surg 2024), not randomised.',
      'b': 'Perioperative mortality 1% versus 10% (Bell et al., BJS Open 2022); less liver failure after resection (OR 0.45) and more completed resections (OR 1.73) (Che et al., J Chin Med Assoc 2025).',
      'n': 'Two meta-analyses of retrospective comparisons and a multicentre cohort; the randomised DRAGON 2 trial is ongoing.'},
     'pve|chirurgie': {
      'k': 'ALPPS gave faster growth and more completed hepatectomies than PVE (OR 13.75), but worse 1-year disease-free survival; surgical portal vein ligation gave as much growth as PVE.',
      'o': 'One-year disease-free survival worse after ALPPS than after PVE (OR 0.45; p=0.03) (Fotiadou et al., HPB 2026).',
      'b': 'Portal vein ligation versus PVE: growth 38.5% versus 43.2% (p=0.39), no difference in morbidity or mortality, but fewer cancelled resections after ligation (p=0.002) (Isfordink et al., Surg Oncol 2017).',
      'n': 'Meta-analyses of retrospective studies, mostly at serious risk of bias.'},
     'pve+chirurgie|chirurgie': {
      'k': 'In a healthy liver PVE did not change the course after right hemihepatectomy; with chronic liver disease PVE gave fewer complications and a shorter stay.',
      'n': 'One prospective study with alternating allocation, not randomised (55 patients; Farges et al., Ann Surg 2003).'},
    }},
   {'id': 'crlm', 'titel': 'Colorectal liver metastases',
    'regels': [
     {'m': 'Double vein embolization: resection', 'g': '86 of 96', 'b': '90-day mortality after resection 8%, grade B/C liver failure 22%; single-arm, 43 centres (DRAGON 1, Lancet Reg Health Eur 2025)'},
     {'m': 'Progression while waiting, with chemotherapy', 'g': '18.9%', 'b': 'Without chemotherapy about one third of lesions; per lesion, not randomised (Fischer et al., JAMA Surg 2013)'},
    ],
    'vgl_sam': {
     'pve|chirurgie': {
      'k': 'In the randomised LIGRO trial more patients reached resection with ALPPS than with two-stage hepatectomy with PVE or ligation: 92% versus 57%.',
      'b': 'Two-stage versus ALPPS: major complications 43% versus 43%, 90-day mortality 6.1% versus 8.3%, not significantly different (Sandstrom et al., Ann Surg 2018).',
      'n': 'One multicentre RCT (97 patients); 12 patients with too little growth after two-stage were rescued with ALPPS.'},
     'pve+chirurgie|chirurgie': {
      'k': 'Resection after PVE gave no more intrahepatic recurrence and no worse survival than upfront resection.',
      'o': 'Intrahepatic recurrence OR 0.78 (95% CI 0.42 to 1.44); 3-year survival OR 0.80 and 5-year survival OR 1.12 (Giglio et al., Ann Surg Oncol 2016).',
      'n': 'Meta-analysis of six non-randomised studies (668 patients); patients who need PVE differ from those operated upfront.'},
    }},
   {'id': 'hcc', 'titel': 'Hepatocellular carcinoma',
    'regels': [
     {'m': 'Hepatectomy after PVE', 'g': '91%', 'b': '21 studies, 636 patients; growth 30.9% (Charalel et al., Curr Oncol Rep 2021)'},
     {'m': 'Major complications', 'g': '5%', 'b': 'Pooled over 21 studies (Charalel et al., Curr Oncol Rep 2021)'},
    ],
    'vgl_sam': {
     'pve|chirurgie': {
      'k': 'In HBV-related HCC ALPPS led to resection more often than TACE plus PVE (97.4% versus 65.8%) and gave better 3-year survival, with <span class="irplus">less than half the major complications after PVE</span>.',
      'o': '3-year survival 42.1% after TACE plus PVE versus 65.8% after ALPPS (HR 0.50); among resected patients no difference (HR 0.80; p=0.595) (Li et al., Hepatobiliary Surg Nutr 2022). Not randomised: 5-year survival 64.1% after PVE versus 46.8% after ALPPS (p=0.234) (Chan et al., Ann Surg 2021).',
      'b': 'Major complications 20.0% versus 54.1% (p=0.007) (Li et al., Hepatobiliary Surg Nutr 2022).',
      'n': 'One small single-centre randomised study (76 patients) and an unadjusted cohort.'},
     'pve+chirurgie|chirurgie': {
      'k': 'After PVE and right hemihepatectomy, long-term outcome comparable to upfront resection.',
      'o': '5-year survival 58.6% versus 52.8%; recurrence-free survival 36.4% versus 35.3% (Beppu et al., J Am Coll Surg 2016).',
      'n': 'Matched cohort (148 pairs); resected patients only, so those who did not reach resection after PVE are not counted.'},
     'pve+tace|pve': {
      'k': 'TACE before PVE gave more hepatectomies (OR 2.37) and better survival than PVE alone.',
      'o': 'Overall survival HR 0.55 (p=0.001); disease-free survival HR 0.61 (Liao et al., Updates Surg 2023).',
      'b': 'No difference in morbidity, mortality or post-hepatectomy liver failure (Liao et al., Updates Surg 2023).',
      'n': 'Meta-analysis of five comparative studies (411 patients); the abstract mentions no randomised studies, so selection may play a role.'},
    }},
   {'id': 'pcca', 'titel': 'Perihilar cholangiocarcinoma',
    'regels': [
     {'m': 'Indication with a remnant below 40%', 'g': '90%', 'b': 'Of patients in 45 publications (Higuchi et al., J Hepatobiliary Pancreat Sci 2014)'},
     {'m': 'Mortality after hepatectomy', 'g': '3.7%', 'b': 'Versus 1.9% for other liver tumours (Higuchi et al., J Hepatobiliary Pancreat Sci 2014)'},
    ],
    'vgl_sam': {
     'pve+chirurgie|chirurgie': {
      'k': 'After propensity matching <span class="irplus">less liver failure and lower 90-day mortality</span> after resection with prior PVE.',
      'o': '90-day mortality 7% versus 18% (p=0.03) (Olthof et al., Ann Surg Oncol 2020).',
      'b': 'Liver failure 8% versus 36% and biliary leakage 10% versus 35%. Without matching, patients with PVE actually had more liver failure (27% versus 14%) and higher mortality (18% versus 12%) (Olthof et al., Ann Surg Oncol 2020).',
      'n': 'International cohort from 20 centres, 98 matched pairs; not randomised.'},
    }},
   {'id': 'tech', 'titel': 'Safety and technique',
    'regels': [
     {'m': 'Technical success', 'g': '99.3%', 'b': 'Major complications 2.5%, mortality 0.1%; 1791 patients (van Lienden et al., Cardiovasc Intervent Radiol 2013)'},
     {'m': 'PVE-related complications', 'g': '10.6%', 'b': 'Without affecting the planned resection (Huang et al., J Cancer 2021)'},
     {'m': 'NBCA versus PVA particles with coils: sufficient growth at 14 days', 'g': '87% versus 53%', 'b': 'Randomised, 60 patients, single centre (BestFLR; Luz et al., Radiology 2021)'},
     {'m': 'Segmental versus main right PVE: growth', 'g': '47.15% versus 40.78%', 'b': 'Not significant (p=0.54); retrospective, 220 patients (Can et al., CVIR Endovasc 2025)'},
    ],
    'vgl_sam': {
     'pve|tare': {
      'k': 'PVE gave more remnant growth than radioembolization (61.5% versus 29%; p<0.001); before major hepatectomy, liver failure and serious morbidity were similar.',
      'b': 'Serious liver failure 11.2% versus 9.9% (p=0.695) and serious morbidity 36.6% versus 34.3% after PVE versus transarterial embolization (Hughes et al., Surgery 2026).',
      'n': 'Matched cohort (26 pairs; Garlipp et al., Hepatology 2014) and a US registry (1240 patients); radioembolization also treats the tumour.'},
    }},
  ],
  'vgl_sam_plat': {
   'lvd|pve': 'In meta-analyses of retrospective studies, double vein embolization gave more growth than PVE (66% versus 27%), fewer drop-outs before surgery (13% versus 25%) and lower perioperative mortality (1% versus 10%) (Bell et al., BJS Open 2022), and less liver failure (OR 0.45; Che et al., J Chin Med Assoc 2025). The randomised DRAGON 2 trial is ongoing.',
   'pve|chirurgie': 'In the randomised LIGRO trial ALPPS led to resection more often than two-stage with PVE (92% versus 57%; Sandstrom et al., Ann Surg 2018) with equal major complications (43%). In HCC, ALPPS gave more resections and better 3-year survival, but major complications 54.1% versus 20.0% (Li et al., Hepatobiliary Surg Nutr 2022).',
   'pve+chirurgie|chirurgie': 'Resection after PVE gave no more recurrence in colorectal metastases (OR 0.78; Giglio et al., Ann Surg Oncol 2016) and comparable 5-year survival in HCC (58.6% versus 52.8%; Beppu et al., J Am Coll Surg 2016). In perihilar cholangiocarcinoma less liver failure when matched (8% versus 36%), but more when unmatched (27% versus 14%) (Olthof et al., Ann Surg Oncol 2020).',
   'pve+tace|pve': 'In HCC, TACE before PVE gave more hepatectomies (OR 2.37) and better overall survival (HR 0.55) than PVE alone, without more complications; five non-randomised studies (Liao et al., Updates Surg 2023).',
   'pve|tare': 'PVE gave more growth than radioembolization (61.5% versus 29%; Garlipp et al., Hepatology 2014), with similar serious liver failure (11.2% versus 9.9%) and serious morbidity (Hughes et al., Surgery 2026); neither randomised.',
  },
  'vgl_res': {
   U['bell']: 'More growth after double vein embolization (66% versus 27%), fewer drop-outs before surgery (13% versus 25%; OR 0.53) and perioperative mortality 1% versus 10%.',
   U['che']: 'After double vein embolization more completed resections (OR 1.73) and less liver failure (OR 0.45) than after PVE; no randomised studies in the abstract.',
   U['dragon0']: 'Resection 92% after PVE with hepatic vein embolization versus 68% after PVE alone; median survival not reached versus 20 months (HR 0.46).',
   U['fotiadou']: 'ALPPS gave more completed hepatectomies than PVE (OR 13.75), but <span class="irplus">worse 1-year disease-free survival</span> (OR 0.45; p=0.03).',
   U['isfordink']: 'Growth 43.2% after PVE versus 38.5% after portal vein ligation (p=0.39), with no difference in morbidity or mortality; fewer cancelled resections after ligation (p=0.002).',
   U['chebaro']: 'Successful resection 72.6% after double vein embolization versus 90.6% after ALPPS (p<0.001); <span class="irplus">shorter operation and stay</span> after embolization.',
   U['farges']: 'Growth 44% in a healthy and 35% in a diseased liver; no benefit in a healthy liver, <span class="irplus">fewer complications with chronic liver disease</span>.',
   U['ligro']: 'Resection 57% after two-stage with PVE or ligation versus 92% after ALPPS; major complications 43% versus 43%, 90-day mortality 6.1% versus 8.3%.',
   U['giglio']: '<span class="irplus">No more intrahepatic recurrence after PVE</span> (OR 0.78; 95% CI 0.42 to 1.44); 3-year survival OR 0.80.',
   U['fischer']: 'Without chemotherapy after PVE about one third of lesions progressed, with chemotherapy 18.9% (p=0.03); counted per lesion.',
   U['li']: 'Resection 65.8% after TACE plus PVE versus 97.4% after ALPPS; 3-year survival 42.1% versus 65.8% (HR 0.50); <span class="irplus">major complications 20.0% versus 54.1%</span>.',
   U['chan']: 'Resection 67.7% after PVE versus 97.8% after ALPPS; 5-year survival 64.1% versus 46.8% (p=0.234), morbidity not different.',
   U['beppu']: '<span class="irplus">5-year survival 58.6% versus 52.8%</span> after PVE versus upfront resection; recurrence-free 36.4% versus 35.3%.',
   U['liao']: 'TACE plus PVE versus PVE alone: hepatectomy OR 2.37, overall survival HR 0.55; morbidity and liver failure not different.',
   U['olthof']: 'Matched <span class="irplus">liver failure 8% versus 36%</span> and 90-day mortality 7% versus 18%; unmatched liver failure 27% versus 14% and mortality 18% versus 12%.',
   U['garlipp']: 'Remnant growth 61.5% after PVE versus 29% after radioembolization (p<0.001); radioembolization also treats the tumour.',
   U['hughes']: 'Serious liver failure 11.2% after PVE versus 9.9% after transarterial embolization (p=0.695); serious morbidity 36.6% versus 34.3%.',
  },
 },
}

BRONNEN = [
    {'t': 'Li et al., Hepatobiliary Surg Nutr 2022', 'u': 'https://doi.org/10.21037/hbsn-20-264'},
    {'t': 'Olthof et al., Ann Surg Oncol 2020', 'u': 'https://doi.org/10.1245/s10434-020-08258-3'},
    {'t': 'Sandstrom et al., Ann Surg 2018 (LIGRO)', 'u': 'https://doi.org/10.1097/sla.0000000000002511'},
    {'t': 'Bell et al., BJS Open 2022', 'u': 'https://academic.oup.com/bjsopen/article/6/6/zrac131/6832521'},
]

CORRECTIES = {
    U['hughes']: {'vs': ['pve', 'tare'], 'reden': 'PVE tegenover transarteriële embolisatie (waaronder radio-embolisatie) vóór grote hepatectomie', 'door': 'paginamodel ' + DATUM},
    U['dragon0']: {'vs': ['lvd', 'pve'], 'reden': 'PVE met levervene-embolisatie tegenover PVE alleen (DRAGON 0)', 'door': 'paginamodel ' + DATUM},
}


def main():
    craw = open(P('content.json'), encoding='utf-8').read()
    c = json.loads(craw)
    kaart = c['cards'][ID]
    for t in ('nl', 'en'):
        d, x = kaart[t], T[t]
        d['lay'] = 2
        d['naam_kort'] = x['naam_kort']
        d['grade'] = x['grade']
        d['bl'] = x['bl']
        d['crit'] = x['crit']
        d['lim'] = x['lim']
        d['results'] = x['results']
        d['sterk'] = {'punten': x['sterk_punten'], 'bronnen': BRONNEN, 'kort': x['sterk_kort']}
        d['nl_regel'] = x['nl_regel']
        d['gl_kort'] = x['gl_kort']
        d['res_noot'] = x['res_noot']
        d['vgl_sam'] = x['vgl_sam_plat']
        d['vgl_res'] = x['vgl_res']
        d['vgl_pop'] = VGL_POP
        d['res_groepen'] = x['groepen']
        for a in d['alts']:
            if a[0] == 'ALPPS':
                a[1] = x['alt_alpps']
        nieuw = []
        for g in d['guides']:
            if g[2] == GL_CIRSE:
                g[3] = x['guide_cirse']
            if g[2] in (GL_NL_OUD, GL_NL):
                g = list(x['guide_nl'])
            nieuw.append(g)
        d['guides'] = nieuw
        for lijst in ('core', 'latest'):
            for r in d[lijst]:
                if r[2] == 'https://www.jcancer.org/v12p1770.htm':
                    r[5] = 'Huang et al.'
                if r[2] == 'https://pubmed.ncbi.nlm.nih.gov/28807245/':
                    r[1] = 'Surgical Oncology · 2017'
        d['date'] = 'Herzien: 19 dec 2026 · v2.0' if t == 'nl' else 'Reviewed: 19 Dec 2026 · v2.0'
    for t in ('nl', 'en'):
        c['pos'][ID][t]['g'] = T[t]['pos_g']
        c['pos'][ID][t]['l'] = ''
    schrijf_zoals('content.json', c, craw)

    vraw = open(P('pipeline/vergelijkingen-correcties.json'), encoding='utf-8').read()
    v = json.loads(vraw)
    for k, w in CORRECTIES.items():
        v['pubs'][k] = w
    schrijf_zoals('pipeline/vergelijkingen-correcties.json', v, vraw)

    praw = open(P('pipeline/paginamodel.json'), encoding='utf-8').read()
    pm = json.loads(praw)
    for r in pm['paginas']:
        if r['id'] == ID:
            r.update({'status': 'af', 'datum': DATUM, 'opzet2': True, 'voordelen': True, 'notities': NOTITIES})
    schrijf_zoals('pipeline/paginamodel.json', pm, praw)

    nraw = open(P('pipeline/nagelopen.json'), encoding='utf-8').read()
    na = json.loads(nraw)
    na[ID] = DATUM
    schrijf_zoals('pipeline/nagelopen.json', na, nraw)


NOTITIES = ('19-12-2026 werker 2: alle stappen en stap 5 (lay 2). Richtlijnen: CIRSE-standaard 2024 gelezen via PMC11303578 '
            '(drempels 20/30/40%, geen absolute contra-indicaties, NBCA eerste keus, volumetrie 14 tot 28 dagen, KGR >2) en '
            'NL-richtlijn Colorectaal carcinoom, module Locoregionale behandeling levermetastasen (6-3-2025; startpagina-link '
            'vervangen door de module). EASL niet te openen (easl.eu achter inlog, journal-of-hepatology.eu weigert): geen gl_kort; '
            'let op, er is een nieuwere EASL-richtlijn HCC (J Hepatol 2025;82:315-374, doi 10.1016/j.jhep.2024.08.028), de rij '
            'verwijst nog naar 2018. Vergelijkingen: DRAGON 0 (lvd|pve) en Hughes (pve|tare) vastgelegd in vergelijkingen-correcties; '
            'vgl_sam voor lvd|pve, pve|chirurgie (ALPPS/ligatie), pve+chirurgie|chirurgie, pve+tace|pve en pve|tare, vgl_res voor alle 17 '
            'vergelijkende studies. Chebaro (LVD tegen ALPPS) als regel, niet als blok: met naam_kort zou de titel "PVE vs. chirurgie" '
            'luiden. Fischer (pve+systemisch) zonder blok, staat in lim en als regel. Ongunstig zichtbaar: LIGRO (resectie 57% tegen 92% '
            'voor ALPPS), Li (resectie en 3-jaarsoverleving beter na ALPPS), Bell/Che/DRAGON 0 (dubbele-vene-embolisatie beter), Olthof '
            'ongematcht meer leverfalen, DRAGON 1 sterfte 8%. Voordelencheck: onderbouwd minder ernstige complicaties dan ALPPS (Li, RCT) '
            'en minder leverfalen na resectie (Olthof, gematcht); niet te onderbouwen: kosten (archief en WebSearch: geen kostenstudie PVE '
            'tegen ALPPS, ligatie of dubbele-vene-embolisatie), opnameduur PVE zelf, verdoving, dagbehandeling (geen getal in bronnen); '
            'Farges en Chebaro noemen kortere opname zonder getallen in het abstract. Literatuur: Huang-auteur aangevuld, tijdschrift '
            'Isfordink (was "Journal") verbeterd naar Surgical Oncology. Verwijzingen naar DRAGON 1 zonder auteursnaam, omdat "Korenblik et '
            'al." op de site naar DRAGON 0 linkt. Mogelijke sleutelstudies om te beoordelen: de EASL-richtlijn 2025 en een vergelijking '
            'laparoscopische tegen open hepatectomie na PVE (Br J Surg 2024, doi 10.1093/bjs/znae181, in archief als insluiten).')

if __name__ == '__main__':
    main()
