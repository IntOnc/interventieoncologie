#!/usr/bin/env python3
# Archiefronde 2026-12-20, kaart hcc-tace (werker 1, latere run): de laatste 14 open niveau-A-items van 2018
# en de eerste 26 van 2017 (hoogste score eerst), na archief_hcc-tace_2026-12-20_w1.py.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2017.json en 2018.json; volledige
# teksten waren voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord.
# Sorteersleutel: publicatiemaand staat niet in de bestanden, dus JJJJ01 (niet geschat).
import json, re, sys

DATUM = '2026-12-20'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Transarterial chemoembolization with miriplatin vs. epirubicin for unresectable hepatocellular carcinoma: a phase III randomized trial',
         tijdschrift='Journal of Gastroenterology', jaar=2017, doi='10.1007/s00535-017-1374-6', sk=201701, auteur='Ikeda et al.',
         score={'d': 'rct3', 'n': 257, 'mc': 1, 'cmp': 1},
         vsreden='twee cytostatica binnen conventionele TACE, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> gerandomiseerde fase III-trial (2008 tot 2010; JapicCTI-080632, gestratificeerd naar stadium, Child-Pugh-klasse en instituut) bij 257 patiënten met irresectabel HCC: TACE met miriplatine tegen TACE met epirubicine, beide in lipiodol; 247 geanalyseerd (124 tegen 123); primair eindpunt totale overleving, opgezet als superioriteitstrial. <b>Resultaten:</b> mediane totale overleving 1111 tegen 1127 dagen (gecorrigeerd HR 1,01; 95%-BI 0,73 tot 1,40; p=0,946); volledig tumoreffect (TE4) 44,4% tegen 37,4%; mediane tijd tot TACE-falen 365,5 tegen 414,0 dagen. Levertoxiciteit van graad 3 of hoger minder vaak met miriplatine (ASAT 39,5% tegen 57,7%; ALAT 31,5% tegen 53,7%). <b>Betekenis:</b> ook dit andere cytostaticum verandert de overleving na conventionele TACE niet, net als cisplatine in ACE 500; miriplatine gaf minder stijging van de leverenzymen. De lange overleving in beide armen wijst op een geselecteerde populatie; miriplatine wordt vrijwel alleen in Japan gebruikt.',
         en='<b>Design:</b> randomised phase III trial (2008 to 2010; JapicCTI-080632, stratified by stage, Child-Pugh class and institution) in 257 patients with unresectable HCC: TACE with miriplatin versus TACE with epirubicin, both in lipiodol; 247 analysed (124 versus 123); primary endpoint overall survival, designed as a superiority trial. <b>Results:</b> median overall survival 1111 versus 1127 days (adjusted HR 1.01; 95% CI 0.73 to 1.40; p=0.946); complete treatment effect (TE4) 44.4% versus 37.4%; median time to TACE failure 365.5 versus 414.0 days. Grade 3 or higher liver toxicity less frequent with miriplatin (AST 39.5% versus 57.7%; ALT 31.5% versus 53.7%). <b>Significance:</b> this alternative cytotoxic agent does not change survival after conventional TACE either, as with cisplatin in ACE 500; miriplatin caused less liver enzyme elevation. The long survival in both arms points to a selected population; miriplatin is used almost only in Japan.',
         pop={'geen': True, 'bewijs': ['Patients with unresectable HCC were randomized 1:1 to receive TACE with miriplatin or epirubicin in lipiodol.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='A randomized placebo-controlled trial of prophylactic dexamethasone for transcatheter arterial chemoembolization',
         tijdschrift='Hepatology', jaar=2018, doi='10.1002/hep.29403', sk=201801, auteur='Ogasawara et al.',
         score={'d': 'rct', 'n': 120, 'cmp': 1},
         vsreden='dexamethason tegen placebo rond TACE, geen vergelijking tussen behandelingen van de tumor',
         nl='<b>Opzet:</b> gerandomiseerde, dubbelblinde, placebogecontroleerde trial (2010 tot 2013) bij 120 patiënten met HCC, Child-Pugh A of B, zonder macrovasculaire invasie of metastasen buiten de lever: dexamethason (20 mg intraveneus met granisetron voor TACE, daarna 8 mg op dag 2 en 3) tegen placebo met granisetron. Primair eindpunt: geen koorts, anorexie of misselijkheid en braken van graad 1 of hoger en geen noodmedicatie in de 120 uur na TACE. <b>Resultaten:</b> dit volledige antwoord bij 47,5% (95%-BI 34,3 tot 60,9%) met dexamethason tegen 10,2% (95%-BI 3,8 tot 20,8%) met placebo (p<0,001); koorts en anorexie minder vaak (beide p<0,001), misselijkheid en braken niet significant (p=0,095). Goed verdragen, ook bij goed ingestelde diabetes en bij hepatitis B. <b>Betekenis:</b> profylactisch dexamethason verminderde in deze trial koorts en anorexie na TACE; ruim de helft had toch klachten. Eén trial; oncologische uitkomsten en langetermijneffecten van de corticosteroïden zijn niet onderzocht.',
         en='<b>Design:</b> randomised, double-blind, placebo-controlled trial (2010 to 2013) in 120 patients with HCC, Child-Pugh A or B, without macrovascular invasion or extrahepatic metastases: dexamethasone (20 mg intravenously with granisetron before TACE, then 8 mg on days 2 and 3) versus placebo with granisetron. Primary endpoint: no grade 1 or higher fever, anorexia or nausea and vomiting and no rescue medication in the 120 hours after TACE. <b>Results:</b> this complete response in 47.5% (95% CI 34.3 to 60.9%) with dexamethasone versus 10.2% (95% CI 3.8 to 20.8%) with placebo (p<0.001); fever and anorexia less frequent (both p<0.001), nausea and vomiting not significantly (p=0.095). Well tolerated, including in well-controlled diabetes and hepatitis B. <b>Significance:</b> prophylactic dexamethasone reduced fever and anorexia after TACE in this trial; more than half still had symptoms. A single trial; oncological outcomes and long-term effects of the corticosteroids were not studied.',
         pop={'geen': True, 'bewijs': ['Child-Pugh class A/B patients with HCC and no macrovascular invasion/extrahepatic metastases were randomly assigned'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Hepatic Function during Repeated TACE Procedures and Prognosis after Introducing Sorafenib in Patients with Unresectable Hepatocellular Carcinoma: Multicenter Analysis',
         tijdschrift='Digestive Diseases', jaar=2017, doi='10.1159/000480256', sk=201701, auteur='Hiraoka et al.',
         score=None,  # observationeel, prospectief of retrospectief staat niet in het abstract: niet vast te stellen
         vsreden='beloop van de leverfunctie bij herhaalde TACE, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> multicentrische observationele analyse in twee cohorten. Studie 1: 212 patiënten met HCC in BCLC-stadium B en Child-Pugh A die herhaalde TACE kregen (66 eerste behandeling, 146 recidief). Studie 2: 435 patiënten met irresectabel HCC en Child-Pugh A bij de start van sorafenib. <b>Resultaten:</b> per TACE-sessie verslechterde de leverfunctie naar Child-Pugh B bij 9 tot 14% en ging 18 tot 21% van ALBI-graad 1 naar graad 2. Na de start van sorafenib was de mediane overleving 16,9 maanden bij ALBI-graad 1 tegen 10,4 maanden bij graad 2 (p=0,001). <b>Betekenis:</b> herhaalde TACE kost bij een niet te verwaarlozen deel van de patiënten leverfunctie, en die bepaalt de uitkomst van de systemische behandeling daarna; de auteurs pleiten voor een strikte beoordeling van TACE-refractairheid. Opzet (prospectief of retrospectief), techniek en selectiviteit van de TACE staan niet in het abstract; geen vergelijkingsarm.',
         en='<b>Design:</b> multicentre observational analysis in two cohorts. Study 1: 212 patients with BCLC stage B HCC and Child-Pugh A who received repeated TACE (66 treatment-naive, 146 recurrent). Study 2: 435 patients with unresectable HCC and Child-Pugh A at the start of sorafenib. <b>Results:</b> with each TACE session liver function worsened to Child-Pugh B in 9 to 14%, and 18 to 21% moved from ALBI grade 1 to grade 2. After the start of sorafenib median survival was 16.9 months with ALBI grade 1 versus 10.4 months with grade 2 (p=0.001). <b>Significance:</b> repeated TACE costs liver function in a non-negligible share of patients, and liver function determines the outcome of subsequent systemic treatment; the authors advocate strict assessment of TACE refractoriness. Design (prospective or retrospective), technique and selectivity of TACE are not reported in the abstract; no comparison arm.',
         pop={'geen': True, 'bewijs': ['Study 1 comprised of 212 Barcelona clinic liver cancer stage-B (BCLC-B) HCC patients classified as Child-Pugh A (CP-A) and who had received repeated TACE treatments'], 'door': DOOR}),
]

# (pad, taal, oude tekst, nieuwe tekst); pad: ('results', i) of ('lim', i) of ('regel', groep-id, i, veld)
VERVANG = [
    # 1. results: cytostaticum, de fase III-trial miriplatine tegen epirubicine erbij
    (('results', 2), 'nl',
     'cisplatine of epirubicine maakte geen verschil in totale overleving (ACE 500, 455 patiënten; <b>HR 0,90</b>; p=0,22; Aramaki et al., Eur J Cancer 2021);',
     'cisplatine of epirubicine maakte geen verschil in totale overleving (ACE 500, 455 patiënten; <b>HR 0,90</b>; p=0,22; Aramaki et al., Eur J Cancer 2021), miriplatine of epirubicine evenmin (fase III, 247 patiënten; HR 1,01; p=0,946; Ikeda et al., J Gastroenterol 2017);'),
    (('results', 2), 'en',
     'cisplatin or epirubicin made no difference in overall survival (ACE 500, 455 patients; <b>HR 0.90</b>; p=0.22; Aramaki et al., Eur J Cancer 2021);',
     'cisplatin or epirubicin made no difference in overall survival (ACE 500, 455 patients; <b>HR 0.90</b>; p=0.22; Aramaki et al., Eur J Cancer 2021), nor did miriplatin or epirubicin (phase III, 247 patients; HR 1.01; p=0.946; Ikeda et al., J Gastroenterol 2017);'),
    # 2. zichtbare regel in Veiligheid en techniek: dezelfde aanvulling
    (('regel', 'alg', 2, 'm'), 'nl', 'Cisplatine tegen epirubicine: totale overleving', 'Cisplatine of miriplatine tegen epirubicine: totale overleving'),
    (('regel', 'alg', 2, 'g'), 'nl', 'HR 0,90', 'HR 0,90 en 1,01'),
    (('regel', 'alg', 2, 'b'), 'nl', 'p=0,22; 455 patiënten (ACE 500; Aramaki et al., Eur J Cancer 2021)',
     'p=0,22; 455 patiënten (ACE 500; Aramaki et al., Eur J Cancer 2021); miriplatine p=0,946; 247 patiënten (Ikeda et al., J Gastroenterol 2017)'),
    (('regel', 'alg', 2, 'm'), 'en', 'Cisplatin versus epirubicin: overall survival', 'Cisplatin or miriplatin versus epirubicin: overall survival'),
    (('regel', 'alg', 2, 'g'), 'en', 'HR 0.90', 'HR 0.90 and 1.01'),
    (('regel', 'alg', 2, 'b'), 'en', 'p=0.22; 455 patients (ACE 500; Aramaki et al., Eur J Cancer 2021)',
     'p=0.22; 455 patients (ACE 500; Aramaki et al., Eur J Cancer 2021); miriplatin p=0.946; 247 patients (Ikeda et al., J Gastroenterol 2017)'),
    # 3. lim: het verlies van leverfunctie bij herhaalde TACE gekwantificeerd
    (('lim', 1), 'nl', 'herhaalde TACE kan de leverfunctie aantasten (AASLD 2023).',
     'herhaalde TACE kan de leverfunctie aantasten (AASLD 2023): per sessie ging 9 tot 14% van Child-Pugh A naar B (Hiraoka et al., Dig Dis 2017).'),
    (('lim', 1), 'en', 'repeated TACE can impair liver function (AASLD 2023).',
     'repeated TACE can impair liver function (AASLD 2023): with each session 9 to 14% moved from Child-Pugh A to B (Hiraoka et al., Dig Dis 2017).'),
]

BESLUITEN = {
 # opgenomen
 '10.1007/s00535-017-1374-6': ('opgenomen', 'fase III-RCT (257) miriplatine tegen epirubicine in conventionele TACE: OS gelijk (HR 1,01; p=0,946), minder levertoxiciteit graad 3 of hoger met miriplatine; negatieve trial die ACE 500 bevestigt, in results en de regel Veiligheid en techniek'),
 '10.1002/hep.29403': ('opgenomen', 'dubbelblinde placebogecontroleerde RCT (120) profylactisch dexamethason rond TACE: volledige preventie van koorts, anorexie en misselijkheid 47,5 tegen 10,2% (p<0,001); grootste trial over postembolisatiesyndroom naast NAC (Siramolpiwat et al., Dig Dis Sci 2019); alleen literatuur'),
 '10.1159/000480256': ('opgenomen', 'multicentrisch cohort (212 met herhaalde TACE bij BCLC B): per sessie 9 tot 14% van Child-Pugh A naar B, 18 tot 21% van ALBI 1 naar 2; ongunstige uitkomst die de beperking over herhaalde TACE kwantificeert (lim); opzet prospectief of retrospectief niet vast te stellen, bewijskracht null'),
 # gezien_archief
 '10.1245/s10434-018-6438-1': ('gezien_archief', 'eencentrum PSM adjuvante TACE bij portatrombus (464 gematcht): lagere sterfte, sterker bij type II en III (OR 0,33); retrospectief; de RCT adjuvante TACE met sorafenib bij portatrombus (JAMA Surg 2024) en Chen et al. (HPB 2020) op de pagina wegen zwaarder; mogelijk zelfde cohort als 10.1634/theoncologist.2018-0305 (al gezien)'),
 '10.1016/j.ijsu.2018.03.051': ('gezien_archief', 'PSM resectie tegen TACE bij adolescenten en jongvolwassenen met BCLC B of C (120 paren): betere OS na resectie (p<0,001), geen effectmaten in abstract; selectie; Bogdanovic et al. (Int J Surg 2023) en Fukami et al. (Ann Surg 2020) op de pagina'),
 '10.7150/jca.25033': ('gezien_archief', 'PSM preoperatieve TACE voor herhaalde resectie bij recidief (28 tegen 50): geen winst in DFS of OS, meer bloedverlies en langere operatie; klein; in lijn met Chan et al. (Acta Chir Belg 2023) en Kobayashi et al. (RCT, Hepatol Res 2024) op de pagina'),
 '10.1007/s00066-018-1391-2': ('gezien_archief', 'eenarmige retrospectieve serie (72) TACE plus SBRT bij BCLC B tot C met tumor van 5 cm of groter: lokale controle na 1 jaar 93,6%, mediane OS 19,8 mnd; zonder vergelijkingsarm; de RCT TACE plus radiotherapie (JHEP Rep 2023) en Kuehnle et al. (Cancer 2025) op de pagina; screening prosp onjuist (abstract zegt retrospectief)'),
 '10.1371/journal.pone.0206381': ('gezien_archief', 'vier centra PSM TACE plus SBRT tegen TACE bij HCC tot 5 cm: lokale controle na 3 jaar 89,9 tegen 44,8%, OS niet verschillend (p=0,206); bevestigt het beeld van Kuehnle et al. (Cancer 2025, betere lokale controle zonder OS-winst) op de pagina'),
 '10.1159/000489790': ('gezien_archief', 'PSM TA(C)E plus sorafenib tegen sorafenib bij BCLC C (63 paren): OS 419 tegen 223 dagen (p=0,028); retrospectief; de fase 3-RCT STAH (Park et al., J Hepatol 2018, OS niet significant) en SELECT op de pagina wegen zwaarder'),
 '10.1111/ctr.13255': ('gezien_archief', 'eencentrum PSM TACE voor levertransplantatie (57 paren): meer ischemische complicaties bij de hepatectomie (40,4 tegen 10,5%), ernstige complicaties na transplantatie gelijk (p=0,134); Sneiders et al. (Br J Surg 2021 en Transplantation 2018) op de pagina dekken dit'),
 '10.1016/j.hpb.2018.08.001': ('gezien_archief', 'eencentrum PSM adjuvante TACE bij MVI (176): winst buiten maar niet binnen de Milaan-criteria; geen effectmaten in abstract; Wei et al. (RCT, Cancer Commun 2018) en Chen et al. (HPB 2020) op de pagina'),
 '10.18632/oncotarget.15075': ('gezien_archief', 'meta-analyse vijf retrospectieve studies TACE plus sorafenib bij portatrombus (973): OS HR 0,62; alleen retrospectief en sorafenib niet meer de standaard; Trovato et al. (ESMO Gastrointest Oncol 2026) en de RCTs met systemische therapie op de pagina'),
 '10.1002/14651858.cd011649.pub2': ('gezien_archief', 'Cochrane-review intermediair HCC: slechts drie RCTs, geen netwerkanalyse mogelijk; sorafenib met of zonder TACE gaf geen lagere sterfte (HR 0,85; zeer lage kwaliteit); achterhaald door TACTICS, Trovato et al. (2026) en de fase 3-trials op de pagina'),
 '10.1186/s12885-017-3707-5': ('gezien_archief', 'meta-analyse 14 overwegend niet-gerandomiseerde studies TACE plus sorafenib bij gevorderd HCC: alleen respons en 1-jaarsoverleving (OR 1,88); de RCTs STAH en SELECT en Trovato et al. op de pagina wegen zwaarder'),
 '10.1016/j.hpb.2017.10.004': ('gezien_archief', 'meta-analyse negen Aziatische niet-gerandomiseerde studies resectie tegen TACE bij BCLC B (2619): 5-jaars HR 0,59, complicaties en 30-dagensterfte gelijk; Bogdanovic et al. (Int J Surg 2023, ook negen studies, 3355 patiënten) en Labgaa et al. (Liver Cancer 2020) op de pagina zijn recenter en groter'),
 '10.1186/s12885-017-3895-z': ('gezien_archief', 'meta-analyse 12 retrospectieve studies resectie tegen TACE bij portatrombus (3129): betere OS na resectie bij type I en II, niet bij type III; Ibrahim et al. (J Gastrointest Oncol 2019) en Guo et al. (BJS Open 2026) op de pagina laten hetzelfde zien'),
 '10.1002/14651858.cd011314.pub2': ('gezien_archief', 'Cochrane-review negen Chinese RCTs radiotherapie plus TACE tegen TACE: 1-jaarssterfte RR 0,51, alle trials hoog risico op bias; de Cochrane-review uit 2019 (TACE plus 3D-CRT) en Kuehnle et al. (Cancer 2025) op de pagina zijn recenter'),
 '10.1080/00365521.2017.1292365': ('gezien_archief', 'meta-analyse acht RCTs en 12 retrospectieve studies adjuvante TACE na resectie (3191): OS HR 0,70; achterhaald door Chen et al. (HPB 2020, 40 studies) en de grootste RCT (Ma et al., Hepatology 2025, geen OS-winst) op de pagina'),
 '10.7150/jca.20978': ('gezien_archief', 'meta-analyse acht retrospectieve Aziatische studies resectie tegen TACE bij macrovasculaire invasie (1683): OS beter na resectie (HR 1,61 voor TACE), niet bij levervene- of cava-trombus; Ibrahim et al. (2019) en Guo et al. (BJS Open 2026) op de pagina'),
 '10.1016/j.hpb.2017.03.009': ('gezien_archief', 'meta-analyse vier cohorten resectie tegen TACE bij solitair HCC van 5 cm of groter (861): 5-jaars HR 0,59; Zhou et al. (Ann Hepatol 2022, 14 studies) op de pagina is groter en recenter'),
 '10.3727/096504017x15051752095738': ('gezien_archief', 'meta-analyse 11 studies (9 cohorten) TACE tegen arteriële chemo-infusie zonder embolisatie: OS HR 0,77 voor TACE; oudere infusietechniek, overwegend cohorten; de FOLFOX-HAIC-RCTs (Li et al., JCO 2022) op de pagina bepalen het huidige beeld'),
 '10.18632/oncotarget.19334': ('gezien_archief', 'meta-analyse vier dubbelblinde RCTs TACE plus sorafenib (877): TTP HR 0,82, OS HR 0,97; zelfde boodschap als Trovato et al. (ESMO Gastrointest Oncol 2026) op de pagina, die meer en nieuwere trials poolt'),
 '10.1080/15384047.2017.1323589': ('gezien_archief', 'eencentrum RCT (44) TACE plus apatinib tegen TACE: mediane PFS 12,5 tegen 6,0 mnd; klein; de multicentrische RCT TACE plus apatinib (BMC Med 2025) op de pagina weegt zwaarder'),
 # wacht_op_index
 '10.1016/j.jvir.2018.01.562': ('wacht_op_index', 'congresabstract (SIR 2018, nr. 517) cTACE tegen DEB-TACE met weging: geen abstracttekst en geen PMID in de bestanden'),
 # afgewezen
 '10.1016/j.jvir.2018.01.783': ('afgewezen', 'zwak bewijs: fase IIa (40 patiënten, 52 tumoren) cone-beam-bloedvolume als voorspeller van respons, surrogaateindpunt zonder klinische uitkomst'),
 '10.6002/ect.tond-tdtd2017.p32': ('afgewezen', 'geen getallen voor TACE: morfologie en immunologie van HCC voor chirurgie (31 patiënten), geen TACE-uitkomst'),
 '10.1016/j.jvir.2018.02.013': ('afgewezen', 'zwak bewijs: 125I-zaadjesstreng plus TACE bij portatrombus, 19 gematchte paren eencentrum; n kleiner dan 30 per arm'),
 '10.18632/oncotarget.25224': ('afgewezen', 'zwak bewijs: volgorde TACE en IMRT bij portatrombus, retrospectief eencentrum (50 tegen 25 na PSM), effect alleen in subgroep met stamtrombus'),
 '10.3390/cancers10120516': ('afgewezen', 'zwak bewijs: TACE plus SBRT tegen TACE plus sorafenib bij macrovasculaire invasie, 26 gematchte paren eencentrum'),
 '10.1177/2156587217730461': ('afgewezen', 'zwak bewijs: meta-analyse negen kleine Chinese RCTs Endostar plus TACE (411), alleen respons en vroege overleving; geen gangbare behandeling'),
 '10.18632/oncotarget.20921': ('afgewezen', 'buiten IR: kruidenmiddel (Compound Kushen-injectie) bij TACE, netwerk-meta-analyse van Chinese RCTs'),
 '10.18632/oncotarget.16689': ('afgewezen', 'zwak bewijs: meta-analyse 23 Chinese RCTs thalidomide plus TACE; geen gangbare behandeling'),
 '10.1111/jgh.13789': ('afgewezen', 'zwak bewijs: meta-analyse 18 Chinese RCTs arseentrioxide plus TACE, alleen respons en 1-jaarsoverleving; geen gangbare behandeling'),
 '10.22034/apjcp.2017.18.10.2695': ('afgewezen', 'zwak bewijs: meta-analyse 14 studies arseentrioxide plus TACE (zelfde vraag als Lv et al., J Gastroenterol Hepatol 2017, ook afgewezen); geen gangbare behandeling'),
 '10.1097/md.0000000000007655': ('afgewezen', 'zwak bewijs: post-hocanalyse START, 36 patiënten met TACE plus sorafenib tegen 36 externe controles uit een ander ziekenhuis; screening rct onjuist'),
 '10.18632/oncotarget.15684': ('afgewezen', 'zwak bewijs: gerandomiseerde pilotstudie (71) celecoxib en lanreotide na TACE; klein, controle-arm met korte mediane OS van 7,5 mnd, niet bevestigd'),
 '10.1016/j.radonc.2017.09.007': ('afgewezen', 'geen getallen: kwaliteitsborging radiotherapie in de TRENDY-trial (TACE tegen SBRT), geen klinische uitkomsten; screening rct onjuist'),
 '10.1007/s10147-017-1190-2': ('afgewezen', 'buiten de pagina: systematische review protonen- en koolstofiontherapie bij HCC, geen TACE-vergelijking in de resultaten; de RCT protonen tegen TACE (Bush et al., Cancer 2023) staat op de pagina'),
 '10.1159/000480441': ('afgewezen', 'verkeerde vraag: overleving na sorafenib naar voorbehandeling, geen TACE-uitkomst'),
 '10.1159/000481315': ('afgewezen', 'narratieve review behandeling bij macrovasculaire invasie, geen eigen data; screening rct onjuist'),
}


def main():
    o = json.load(open('data/archief/overzicht.json'))
    titels, pmids = {}, {}
    for it in o['kaarten'][KAART]['kandidaten']:
        doi = (it.get('doi') or '').lower()
        if doi in BESLUITEN:
            titels.setdefault(doi, (it.get('titel') or '').rstrip('.'))
            if it.get('pmid'):
                pmids.setdefault(doi, str(it['pmid']))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'GEEN OVERZICHTSRECORD: {ontbreekt}')

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
    bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = None
        if p['score'] is not None:
            sc = dict(p['score'])
            sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])

    for pad, taal, oud, nieuw in VERVANG:
        x = c[taal]
        if pad[0] == 'regel':
            houder = next(g for g in x['res_groepen'] if g['id'] == pad[1])['regels'][pad[2]]
            sleutel = pad[3]
        else:
            houder, sleutel = x[pad[0]], pad[1]
        cur = houder[sleutel]
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN (verse inhoud lezen): {pad}/{taal}: {oud[:60]}')
        houder[sleutel] = cur.replace(oud, nieuw, 1)
        wijz.append(f'{"/".join(map(str, pad))}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        rec = {'doi': doi, 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if doi in pmids:
            rec['pmid'] = pmids[doi]
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': [], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    from collections import Counter
    print('besluiten:', len(BESLUITEN), dict(Counter(b for b, _ in BESLUITEN.values())))


if __name__ == '__main__':
    main()
