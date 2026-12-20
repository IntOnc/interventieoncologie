#!/usr/bin/env python3
# Archiefronde 2026-12-20 06:00, kaart hcc-tace (werker 1): 2017 en 2018 zijn afgewerkt (het open 2018-item stond al
# in gezien.json); de eerste 40 open niveau-A-items van 2016 (hoogste score eerst).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2016.json; volledige teksten waren voor
# deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord (veld auteurs).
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
         titel='Lipiodol transarterial chemoembolization for hepatocellular carcinoma: A systematic review of efficacy and safety data',
         tijdschrift='Hepatology', jaar=2016, doi='10.1002/hep.28453', sk=201601, auteur='Lencioni et al.',
         score={'d': 'meta', 'n': 10108},
         vs=[], vsreden='systematische review van uitkomsten na lipiodol-TACE zonder vergelijkingsarm',
         nl='<b>Opzet:</b> systematische review van de literatuur van 1980 tot juni 2013 over TACE met lipiodol: 101 artikelen met 10108 patiënten voor de werkzaamheid, 217 artikelen met 15351 patiënten voor de veiligheid; geen vergelijkingsarm. <b>Resultaten:</b> objectieve respons 52,5% (95%-BI 43,6 tot 61,5); totale overleving 70,3% na 1 jaar, 51,8% na 2 jaar, 40,4% na 3 jaar en 32,4% na 5 jaar; mediane overleving 19,4 maanden (95%-BI 16,2 tot 22,6). Afwijkende leverenzymen waren de meest gemelde bijwerking, gevolgd door het postembolisatiesyndroom; de sterfte was 0,6%, meestal door acuut leverfalen. <b>Betekenis:</b> de grootste samenvatting van uitkomsten na conventionele TACE, in lijn met de oudere RCTs. Gepoolde series zonder controlegroep met wisselende selectie, techniek en definities; de cijfers beschrijven de praktijk, niet het effect van TACE.',
         en='<b>Design:</b> systematic review of the literature from 1980 to June 2013 on lipiodol TACE: 101 articles with 10108 patients for efficacy, 217 articles with 15351 patients for safety; no comparison arm. <b>Results:</b> objective response 52.5% (95% CI 43.6 to 61.5); overall survival 70.3% at 1 year, 51.8% at 2 years, 40.4% at 3 years and 32.4% at 5 years; median survival 19.4 months (95% CI 16.2 to 22.6). Liver enzyme abnormalities were the most frequently reported adverse event, followed by postembolisation syndrome; mortality was 0.6%, mostly from acute liver failure. <b>Significance:</b> the largest summary of outcomes after conventional TACE, in line with the older RCTs. Pooled series without a control group with varying selection, technique and definitions; the figures describe practice, not the effect of TACE.',
         pop={'geen': True, 'bewijs': ['101 articles, including a total of 10,108 patients treated with lipiodol TACE, were selected for the efficacy analysis'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Sorafenib or placebo plus TACE with doxorubicin-eluting beads for intermediate stage HCC: The SPACE trial',
         tijdschrift='Journal of Hepatology', jaar=2016, doi='10.1016/j.jhep.2016.01.012', sk=201601, auteur='Lencioni et al.',
         score={'d': 'rct', 'n': 307, 'cmp': 1},
         vs=['tace+systemisch', 'tace'], vsreden='sorafenib of placebo bij DEB-TACE',
         vgl_nl='SPACE (fase II): sorafenib bij DEB-TACE verlengde de tijd tot progressie niet (169 tegen 166 dagen; HR 0,797; p=0,072); totale overleving HR 0,898 (p=0,29).',
         vgl_en='SPACE (phase II): sorafenib with DEB-TACE did not prolong time to progression (169 versus 166 days; HR 0.797; p=0.072); overall survival HR 0.898 (p=0.29).',
         nl='<b>Opzet:</b> gerandomiseerde, placebogecontroleerde fase II-trial (verkennend) bij 307 patiënten met intermediair, multinodulair HCC zonder macrovasculaire invasie of extrahepatische spreiding: DEB-TACE (150 mg doxorubicine) met sorafenib 400 mg tweemaal daags (154) of placebo (153). Primair eindpunt tijd tot progressie, centraal en geblindeerd beoordeeld. <b>Resultaten:</b> mediane tijd tot progressie 169 tegen 166 dagen (HR 0,797; p=0,072); totale overleving HR 0,898 (p=0,29), mediaan nog niet bereikt. Objectieve respons 55,9% tegen 41,3%. Tijd tot niet meer met TACE te behandelen progressie korter met sorafenib (HR 1,586; 95%-BI 1,200 tot 2,096; mediaan 95 tegen 224 dagen). <b>Betekenis:</b> sorafenib erbij verbeterde de tijd tot progressie niet klinisch betekenisvol, in lijn met TACE-2 en TACTICS op de pagina. De mediane overleving was nog niet bereikt, dus de overlevingsgegevens zijn onrijp.',
         en='<b>Design:</b> randomised, placebo-controlled phase II trial (exploratory) in 307 patients with intermediate, multinodular HCC without macrovascular invasion or extrahepatic spread: DEB-TACE (150 mg doxorubicin) with sorafenib 400 mg twice daily (154) or placebo (153). Primary endpoint time to progression by blinded central review. <b>Results:</b> median time to progression 169 versus 166 days (HR 0.797; p=0.072); overall survival HR 0.898 (p=0.29), median not yet reached. Objective response 55.9% versus 41.3%. Time to untreatable (unTACEable) progression shorter with sorafenib (HR 1.586; 95% CI 1.200 to 2.096; median 95 versus 224 days). <b>Significance:</b> adding sorafenib did not improve time to progression in a clinically meaningful way, in line with TACE-2 and TACTICS on this page. Median survival had not been reached, so the survival data are immature.',
         pop={'geen': True, 'bewijs': ['Patients with intermediate stage multinodular HCC without macrovascular invasion (MVI) or extrahepatic spread (EHS) were randomized 1:1'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Preoperative transarterial chemoembolization for resectable hepatocellular carcinoma in Asia area: a meta-analysis of random controlled trials',
         tijdschrift='Scandinavian Journal of Gastroenterology', jaar=2016, doi='10.1080/00365521.2016.1216588', sk=201601, auteur='Si et al.',
         score={'d': 'meta_rct', 'n': 430, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='preoperatieve TACE plus resectie tegenover directe resectie, alleen RCTs',
         vgl_nl='Over vijf Aziatische RCT\'s (430 patiënten) geen langere totale overleving met preoperatieve TACE (HR 1,25; 95%-BI 0,92 tot 1,68); bij tumoren groter dan 5 cm meer postoperatieve morbiditeit (OR 1,90).',
         vgl_en='Across five Asian RCTs (430 patients) no longer overall survival with preoperative TACE (HR 1.25; 95% CI 0.92 to 1.68); with tumours larger than 5 cm more postoperative morbidity (OR 1.90).',
         nl='<b>Opzet:</b> meta-analyse van vijf gerandomiseerde trials uit Azië (430 patiënten: 212 met preoperatieve TACE, 218 met directe resectie) bij resectabel HCC; zoektocht tot februari 2016. <b>Resultaten:</b> geen verschil in totale overleving (HR 1,25; 95%-BI 0,92 tot 1,68), ziektevrije overleving (HR 0,95; 0,76 tot 1,19), perioperatieve sterfte (OR 0,70; 0,22 tot 2,30) of bloedverlies. In de subgroep met een gemiddelde tumordiameter boven 5 cm langere operatieduur, meer postoperatieve morbiditeit (OR 1,90; 1,02 tot 3,53) en vaker resectie van omliggende organen (OR 5,46). <b>Betekenis:</b> preoperatieve TACE verbetert de prognose na resectie niet en kan de operatie bij grote tumoren bemoeilijken; een ongunstige uitkomst voor deze toepassing. Vijf kleine trials, alle uit Azië; de subgroepanalyses zijn verkennend.',
         en='<b>Design:</b> meta-analysis of five randomised trials from Asia (430 patients: 212 with preoperative TACE, 218 with upfront resection) in resectable HCC; search up to February 2016. <b>Results:</b> no difference in overall survival (HR 1.25; 95% CI 0.92 to 1.68), disease-free survival (HR 0.95; 0.76 to 1.19), perioperative mortality (OR 0.70; 0.22 to 2.30) or blood loss. In the subgroup with a mean tumour diameter above 5 cm longer operating time, more postoperative morbidity (OR 1.90; 1.02 to 3.53) and more frequent resection of adjacent organs (OR 5.46). <b>Significance:</b> preoperative TACE does not improve prognosis after resection and may complicate surgery for large tumours; an unfavourable result for this use. Five small trials, all from Asia; the subgroup analyses are exploratory.',
         pop={'geen': True, 'bewijs': ['to collect the published randomized controlled trial (RCT) about the influence of pre-TACE for curative resection of HCC'], 'door': DOOR}),
]

# (pad, taal, oude tekst, nieuwe tekst); pad: ('results', i) of ('vgl', groep-id, vergelijking, veld)
VERVANG = [
    # 1. results: overleving en sterfte over de hele literatuur na lipiodol-TACE
    (('results', 0), 'nl', '<b>Overleving</b>: na superselectieve conventionele TACE',
     '<b>Overleving</b>: in een systematische review van 101 studies met lipiodol-TACE was de mediane overleving 19,4 maanden en de 5-jaarsoverleving 32,4%, met een sterfte van 0,6% (Lencioni et al., Hepatology 2016). Na superselectieve conventionele TACE'),
    (('results', 0), 'en', '<b>Survival</b>: after superselective conventional TACE',
     '<b>Survival</b>: in a systematic review of 101 studies of lipiodol TACE median survival was 19.4 months and 5-year survival 32.4%, with mortality of 0.6% (Lencioni et al., Hepatology 2016). After superselective conventional TACE'),
    # 2. TACE plus systemisch: SPACE bij de negatieve trials
    (('vgl', 'b', 'tace+systemisch|tace', 'n'), 'nl',
     'TACE-2 (Meyer et al., Lancet Gastroenterol Hepatol 2017) en ORIENTAL waren negatief.',
     'TACE-2 (Meyer et al., Lancet Gastroenterol Hepatol 2017), SPACE met DEB-TACE (fase II; Lencioni et al., J Hepatol 2016) en ORIENTAL waren negatief.'),
    (('vgl', 'b', 'tace+systemisch|tace', 'n'), 'en',
     'TACE-2 (Meyer et al., Lancet Gastroenterol Hepatol 2017) and ORIENTAL were negative.',
     'TACE-2 (Meyer et al., Lancet Gastroenterol Hepatol 2017), SPACE with DEB-TACE (phase II; Lencioni et al., J Hepatol 2016) and ORIENTAL were negative.'),
    # 3. preoperatieve TACE: de meta-analyse van RCTs naast die van overwegend cohorten
    (('vgl', 'chir', 'tace+chirurgie|chirurgie', 'o'), 'nl',
     'Preoperatief: geen winst over 12 studies (HR 0,87; Chan et al., Acta Chir Belg 2023),',
     'Preoperatief: geen winst over 12 studies (HR 0,87; Chan et al., Acta Chir Belg 2023) en over vijf Aziatische RCT\'s (HR 1,25; Si et al., Scand J Gastroenterol 2016),'),
    (('vgl', 'chir', 'tace+chirurgie|chirurgie', 'o'), 'en',
     'Preoperative: no gain across 12 studies (HR 0.87; Chan et al., Acta Chir Belg 2023),',
     'Preoperative: no gain across 12 studies (HR 0.87; Chan et al., Acta Chir Belg 2023) and across five Asian RCTs (HR 1.25; Si et al., Scand J Gastroenterol 2016),'),
]

BESLUITEN = {
 # opgenomen
 '10.1002/hep.28453': ('opgenomen', 'systematische review lipiodol-TACE (101 studies, 10108 patiënten; veiligheid 15351): mediane OS 19,4 mnd, 5-jaars 32,4%, sterfte 0,6%; grootste samenvatting van uitkomsten na cTACE, in results; screening meta_rct onjuist (overwegend series), bewijskracht meta'),
 '10.1016/j.jhep.2016.01.012': ('opgenomen', 'SPACE, gerandomiseerde placebogecontroleerde fase II (307) sorafenib bij DEB-TACE: TTP 169 tegen 166 dagen (HR 0,797; p=0,072), OS HR 0,898; negatieve trial, bij de negatieve trials in TACE plus systemisch; screening prosp onjuist (rct)'),
 '10.1080/00365521.2016.1216588': ('opgenomen', 'meta-analyse vijf Aziatische RCTs preoperatieve TACE (430): OS HR 1,25 (0,92 tot 1,68), DFS HR 0,95, meer morbiditeit bij tumoren boven 5 cm (OR 1,90); ongunstige uitkomst op RCT-niveau naast Chan et al. (2023, overwegend cohorten), in de vergelijking rond resectie'),
 # gezien_archief
 '10.1148/radiol.2016150719': ('gezien_archief', 'eencentrum open-label RCT (228) ginsenoside Rg3 bij TACE bij BCLC C: OS HR 0,63; kruidenmiddel, geen gangbare behandeling buiten China en niet bevestigd; mogelijk zelfde cohort als 10.1155/2019/4696843'),
 '10.1016/j.clinre.2016.05.013': ('gezien_archief', 'meta-analyse 16 studies (4 RCTs) DEB-TACE tegen cTACE (1832): betere 1- tot 3-jaarsoverleving met DEB-TACE, overwegend cohorten; tegengesproken door Facciorusso et al. (DLD 2016) en de RCTs PRECISION V en Ikeda et al. (Liver Cancer 2022) en de meta-analyse Int J Surg 2024 op de pagina'),
 '10.1016/j.dld.2016.02.005': ('gezien_archief', 'meta-analyse vier RCTs en acht observationele studies DEB-TACE tegen cTACE (1449): geen superioriteit (HR 0,86; p=0,10); zelfde boodschap als de meta-analyse Int J Surg 2024 en de RCTs op de pagina'),
 '10.2147/tcrm.s126181': ('gezien_archief', 'meta-analyse acht studies TACE of HAIC plus radiotherapie bij portatrombus (1760): OS HR 0,69, meer leukopenie; overwegend niet-gerandomiseerd; de RCT TACE-RT tegen sorafenib (JAMA Oncol 2018) en Lu et al. (Cochrane 2019) op de pagina wegen zwaarder'),
 '10.1016/j.dld.2016.03.031': ('gezien_archief', 'Markov-kostenmodel DEB-TACE tegen cTACE op basis van een meta-analyse (5 RCTs, 11 observationele studies): DEB-TACE kosteneffectief bij een betalingsbereidheid vanaf ongeveer 2000 tot 3500 euro per QALY; modelstudie, en DEB-TACE bleek in latere RCTs niet superieur (Ikeda et al., Liver Cancer 2022)'),
 '10.1097/cad.0000000000000371': ('gezien_archief', 'driearmige Chinese RCT (227) raltitrexed, fluorouracil of doxorubicine met oxaliplatine in TACE: OS 13,4 tegen 9,6 tegen 8,5 mnd zonder toets in abstract; ACE 500 en Ikeda et al. (J Gastroenterol 2017) op de pagina zijn sterker'),
 '10.1016/j.ijrobp.2016.02.027': ('gezien_archief', 'interimanalyse (69) van de RCT protonentherapie tegen TACE; de eindresultaten (Bush et al., Cancer 2023, 76 patiënten) staan op de pagina'),
 '10.1016/j.jvir.2016.06.012': ('gezien_archief', 'externe validatie ART- en ABCR-score (176 van 871): beide beperkt voorspellend (C-index 0,572 en 0,608); prognostisch, verandert de pagina niet'),
 '10.1002/jso.24215': ('gezien_archief', 'niet-gerandomiseerd cohort TACE plus sorafenib (50) tegen TACE (100): OS 21,7 tegen 11,5 mnd; selectie; de RCTs TACTICS, SPACE en TACE-2 op de pagina wegen zwaarder'),
 '10.1097/md.0000000000005606': ('gezien_archief', 'eencentrumserie 1120 patiënten, 2863 TAE/TACE-sessies: ernstige complicaties 2,1% per patiënt, sterfte daarvan 16,7% (4 van 24); retrospectief; Lencioni et al. (Hepatology 2016) en Wang et al. (Quant Imaging Med Surg 2025) dekken de veiligheid; screening prosp onjuist'),
 '10.1007/s00330-016-4207-8': ('gezien_archief', 'eencentrum placebogecontroleerde RCT (120) parecoxib rond TACE: minder pijn en morfinegebruik, koorts p=0,024; geen effectmaten in abstract; ondersteunende zorg, zoals de dexamethason-RCT (Hepatology 2018) op de pagina'),
 '10.1111/1751-2980.12380': ('gezien_archief', 'meta-analyse cTACE tegen DEB-TACE (J Dig Dis): overlevingsrate OR 1,41 voor DEB-TACE, overwegend observationeel; tegengesproken door de RCTs op de pagina'),
 '10.1111/jgh.13147': ('gezien_archief', 'Westers eencentrumcohort 104 cTACE tegen 145 DEB-TACE: betere respons en TTP na cTACE (HR 2,01), OS niet verschillend (HR 1,33; p=0,10); niet gerandomiseerd; de RCT Ikeda et al. (Liver Cancer 2022, vaker complete respons na cTACE) op de pagina laat hetzelfde zien; mogelijk zelfde groep als 10.1007/s00270-014-0907-0'),
 '10.1016/j.jss.2016.09.054': ('gezien_archief', 'PSM adjuvante TACE buiten de Milaan-criteria (284 paren): betere RFS en OS; retrospectief; Chen et al. (HPB 2020) en de RCT Ma et al. (Hepatology 2025) op de pagina'),
 '10.1002/jso.24519': ('gezien_archief', 'Koreaans kankerregister solitair HCC groter dan 5 cm (695): OS beter na chirurgie (5-jaars 58,0 tegen 27,2%; TACE HR 2,18); selectie; Zhou et al. (Ann Hepatol 2022) op de pagina'),
 '10.1016/j.jvir.2016.09.022': ('gezien_archief', 'SEER (37832): TACE tegen geen TACE, OS HR 0,42; vergelijking met onbehandelden sterk door selectie gekleurd; de RCT Llovet et al. (Lancet 2002) op de pagina'),
 '10.1371/journal.pone.0155588': ('gezien_archief', 'PSM resectie tegen TACE bij solitair HCC groter dan 5 cm (156 paren): 5-jaars 61 tegen 36%; Zhou et al. (Ann Hepatol 2022, 14 studies) op de pagina omvat dit'),
 '10.1371/journal.pone.0165722': ('gezien_archief', 'Koreaans cohort (1546) stadiëring van solitair HCC groter dan 5 cm; resectie beter dan TACE alleen als subgroepbevinding zonder effectmaat; Zhou et al. (Ann Hepatol 2022) op de pagina'),
 '10.12659/msm.895548': ('gezien_archief', 'meta-analyse 17 case-controlstudies TACE plus 3D-CRT tegen TACE: 1-jaarsoverleving OR 1,95; Lu et al. (Cochrane 2019, RCTs) en de recente RCTs op de pagina wegen zwaarder'),
 # afgewezen
 '10.3348/kjr.2016.17.6.882': ('afgewezen', 'zwak bewijs: meta-analyse drie RCTs en vijf niet-gerandomiseerde studies 131I-metuximab plus TACE; geen gangbare behandeling'),
 '10.1186/s12957-016-0912-7': ('afgewezen', 'buiten IR: adjuvante interferon bij HBV-gerelateerd HCC, TACE alleen als subgroep'),
 '10.7554/elife.15691': ('afgewezen', 'zwak bewijs: bicarbonaat-infusie bij TACE, gerandomiseerd deel 20 patiënten, surrogaateindpunt'),
 '10.1002/ijc.30124': ('afgewezen', 'verkeerde vraag: huidreactie op sorafenib als biomarker; screening rct onjuist (observationeel)'),
 '10.3748/wjg.v22.i13.3632': ('afgewezen', 'zwak bewijs: niet-gecorrigeerde vergelijking TACE, chirurgie en sorafenib bij hoofdstamtrombus met sterk ongelijke groepen (sorafenib 15)'),
 '10.1007/s10147-016-0966-0': ('afgewezen', 'narratieve review antiangiogene therapie, geen eigen data; screening rct onjuist'),
 '10.1089/gtmb.2016.0073': ('afgewezen', 'verkeerde vraag: microRNA-polymorfismen als voorspeller van respons'),
 '10.1097/rct.0000000000000457': ('afgewezen', 'buiten de pagina: MRI-responsbeoordeling, 19 van 45 patiënten geanalyseerd; screening rct onjuist'),
 '10.3389/fphar.2016.00070': ('afgewezen', 'buiten IR: kruidenmiddel (Compound Kushen-injectie) bij TACE, meta-analyse van Chinese studies'),
 '10.15403/jgld.2014.1121.254.tai': ('afgewezen', 'buiten de pagina: CEUS tegen CT voor responsbeoordeling na TACE, diagnostische review'),
 '10.1007/s00270-016-1382-6': ('afgewezen', 'zwak bewijs: gerandomiseerde vergelijking twee doxorubicinedoses in kleine microsferen, 25 en 27 patiënten; n kleiner dan 30 per arm'),
 '10.1007/s12032-016-0827-8': ('afgewezen', 'verkeerde vraag: prognostische Intermediate Stage Score, geen vergelijking van behandelingen'),
 '10.1016/j.radonc.2015.11.019': ('afgewezen', 'verkeerde vraag: respons van de portatrombus als prognostische factor na TACE-RT, geen vergelijkingsarm'),
 '10.3748/wjg.v22.i11.3242': ('afgewezen', 'buiten de pagina: spectrale CT na TACE (30 patiënten), diagnostisch'),
 '10.1159/000449336': ('afgewezen', 'consensus over chirurgie bij BCLC B en C (APPLE 2014), geen data; screening rct onjuist'),
 '10.2217/hep-2016-0007': ('afgewezen', 'interview over regorafenib, geen data'),
 '10.23938/assn.0269': ('afgewezen', 'verkeerde vraag: regionale beschrijving HCC in Navarra (111), geen TACE-uitkomst'),
 '10.1371/journal.pone.0168798': ('afgewezen', 'zwak bewijs: meta-analyse 19 studies cellulaire immuuntherapie na minimaal invasieve behandeling; geen gangbare behandeling'),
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
    if len(BESLUITEN) != 40:
        sys.exit(f'verwacht 40 besluiten, {len(BESLUITEN)}')

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    d.setdefault('afkortingen', {}).setdefault('Scandinavian Journal of Gastroenterology', 'Scand J Gastroenterol')
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
    bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], dict(sc)])
            wijz.append('pub ' + p['doi'])
        if p.get('vgl_nl'):
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])

    for pad, taal, oud, nieuw in VERVANG:
        x = c[taal]
        if pad[0] == 'vgl':
            houder = next(g for g in x['res_groepen'] if g['id'] == pad[1])['vgl_sam'][pad[2]]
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
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    from collections import Counter
    print('besluiten:', len(BESLUITEN), dict(Counter(b for b, _ in BESLUITEN.values())))


if __name__ == '__main__':
    main()
