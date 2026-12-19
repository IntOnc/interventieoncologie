#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart long-ablatie (werker 1, portie 2026 en 2021 tot 2018). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json (Uhlig 2018 uit data/bronnen/abstracts.json).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'long-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='guides', doi='10.1016/j.jvir.2021.04.024', tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2021, sk=202108, auteur='Genshaft et al.',
         score=None,
         nl='<b>Bron:</b> positiebepaling van de Society of Interventional Radiology (SIR), onderschreven door de Canadese IR-vereniging, CIRSE en de Society of Interventional Oncology; opgesteld door een multidisciplinaire schrijfgroep op basis van 63 studies, met een gemodificeerde Delphi-methode. <b>Standpunt:</b> zeven aanbevelingen; beeldgeleide thermale ablatie is een aanvaardbare behandeloptie bij inoperabel stadium I NSCLC, bij recidief NSCLC en bij longmetastasen. <b>Betekenis:</b> het gezamenlijke standpunt van de Noord-Amerikaanse en Europese IR-verenigingen; het onderliggende bewijs bestaat uit systematische reviews, retrospectieve cohorten en enkelarmige studies, zonder gerandomiseerde vergelijking.',
         en='<b>Source:</b> position statement of the Society of Interventional Radiology (SIR), endorsed by the Canadian Association for Interventional Radiology, CIRSE and the Society of Interventional Oncology; written by a multidisciplinary group based on 63 studies, using a modified Delphi technique. <b>Position:</b> seven recommendations; image-guided thermal ablation is an acceptable treatment option for inoperable stage I NSCLC, recurrent NSCLC and lung metastases. <b>Significance:</b> the joint position of the North American and European IR societies; the underlying evidence consists of systematic reviews, retrospective cohorts and single-arm trials, without randomised comparison.',
         pop=None),
    dict(lijst='latest', doi='10.6004/jnccn.2018.7269', tijdschrift='Journal of the National Comprehensive Cancer Network', jaar=2019, sk=201905, auteur='Baine et al.',
         score={'d': 'retro', 'n': 27734, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse van de National Cancer Database bij niet-geopereerd vroeg-stadium NSCLC: SBRT (26.725 patiënten) tegen niet-radiotherapeutische ablatie, gecodeerd als laser-, cryoablatie of elektrocauterisatie (1.009 patiënten), met propensity score matching. <b>Resultaten:</b> na matching een mediane overleving van 33,4 maanden na ablatie tegen 40,4 maanden na SBRT en een 5-jaarsoverleving van 26,4% tegen 34,4% (p=0,003); ongematcht 5 jaar 26,9% tegen 30,6% (p=0,001), terwijl de SBRT-groep ouder was en vaker stadium IB had. <b>Betekenis:</b> een ongunstige uitkomst voor ablatie, tegengesteld aan de analyse van Uhlig et al. (Radiology 2018) in dezelfde database. Registerdata zonder gegevens over ablatietechniek en lokale controle, een grove codering van ablatie en ongemeten confounding laten geen oorzakelijke conclusie toe, zoals de auteurs zelf zeggen.',
         en='<b>Design:</b> retrospective National Cancer Database analysis of non-surgically treated early-stage NSCLC: SBRT (26,725 patients) versus non-radiotherapeutic ablation, coded as laser/cryoablation or electrocautery (1,009 patients), with propensity score matching. <b>Results:</b> after matching a median overall survival of 33.4 months after ablation versus 40.4 months after SBRT and 5-year survival of 26.4% versus 34.4% (p=0.003); unmatched 5-year survival 26.9% versus 30.6% (p=0.001), although the SBRT group was older and more often stage IB. <b>Significance:</b> an unfavourable result for ablation, opposite to the analysis by Uhlig et al. (Radiology 2018) in the same database. Registry data without information on ablation technique or local control, coarse coding of ablation and unmeasured confounding do not allow causal conclusions, as the authors acknowledge.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', doi='10.1016/j.jvir.2019.11.035', tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2020, sk=202006, auteur='Iguchi et al.',
         score={'d': 'retro', 'n': 289, 'mc': 0, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve vergelijking in één centrum van RFA (38 patiënten), SBRT (58) en sublobaire resectie (193) bij klinisch stadium I NSCLC, met correctie via een multipele propensity score (IPTW). <b>Resultaten:</b> 5-jaarsoverleving 58,9% na RFA, 42,0% na SBRT en 85,5% na sublobaire resectie; 5-jaars progressievrije overleving 39,9%, 34,9% en 75,9%. Na statistische correctie geen significante verschillen, behalve een lager risico op progressie of overlijden na sublobaire resectie dan na RFA in het IPTW-model. Mediane opnameduur 6,5, 6 en 16 dagen; complicaties van graad 3 of hoger alleen na resectie (11 patiënten). <b>Betekenis:</b> resectie gaf de langste overleving, maar de ruwe verschillen weerspiegelen vooral selectie; met 38 RFA-patiënten is de studie te klein om gelijkwaardigheid aan te tonen.',
         en='<b>Design:</b> retrospective single-centre comparison of RFA (38 patients), SBRT (58) and sublobar resection (193) for clinical stage I NSCLC, adjusted with a multiple propensity score (IPTW). <b>Results:</b> 5-year overall survival 58.9% after RFA, 42.0% after SBRT and 85.5% after sublobar resection; 5-year progression-free survival 39.9%, 34.9% and 75.9%. After statistical adjustment no significant differences, except a lower hazard of progression or death after sublobar resection than after RFA in the IPTW model. Median hospital stay 6.5, 6 and 16 days; grade 3 or higher adverse events only after resection (11 patients). <b>Significance:</b> resection gave the longest survival, but the crude differences mainly reflect selection; with 38 RFA patients the study is too small to show equivalence.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest', doi='10.1007/s00270-020-02601-7', tijdschrift='CardioVascular and Interventional Radiology', jaar=2020, sk=202009, auteur='Hu et al.',
         score={'d': 'retro', 'n': 223, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> retrospectieve vergelijking van wigresectie (155 patiënten) en microwave-ablatie (68) als eerste behandeling bij T1N0 NSCLC tegen het pericard aan (2014 tot 2018), met propensity score matching tot 56 paren; mediane follow-up 47 maanden. <b>Resultaten:</b> na matching een 5-jaars progressievrije overleving van 36,0% na ablatie tegen 56,0% na resectie (p=0,029) en een 5-jaarsoverleving van 55,0% tegen 72,0% (p=0,031). Tumoren die het pericard raakten gaven meer lokaal recidief en een kortere progressievrije overleving dan tumoren dichtbij maar zonder contact (p=0,018 en p=0,025). <b>Betekenis:</b> een ongunstige uitkomst voor ablatie bij een lastige ligging; ondanks matching kan selectie (fittere patiënten naar resectie) meespelen en de aantallen zijn klein. Volgens de auteurs blijft ablatie een optie bij hoog operatierisico, vooral als de tumor het pericard niet raakt.',
         en='<b>Design:</b> retrospective comparison of wedge resection (155 patients) and microwave ablation (68) as first-line treatment of T1N0 NSCLC adjacent to the pericardium (2014 to 2018), with propensity score matching to 56 pairs; median follow-up 47 months. <b>Results:</b> after matching 5-year progression-free survival of 36.0% after ablation versus 56.0% after resection (p=0.029) and 5-year overall survival of 55.0% versus 72.0% (p=0.031). Tumours contiguous to the pericardium had more local recurrence and shorter progression-free survival than tumours close to but not touching it (p=0.018 and p=0.025). <b>Significance:</b> an unfavourable result for ablation in a difficult location; despite matching, selection (fitter patients to resection) may contribute and numbers are small. According to the authors ablation remains an option for high-risk patients, particularly when the tumour does not touch the pericardium.',
         pop={'bewijs': ['a total of 223 consecutive patients with T1N0 NSCLC underwent first-line treatment by WR (n = 155) or image-guided lung MWA (n = 68)'], 'door': DOOR}),
]

AFKORTINGEN = {'Journal of the National Comprehensive Cancer Network': 'J Natl Compr Canc Netw'}

# ---------------------------------------------------------------- tekstwijzigingen
# (veld, taal, oude tekst (deel), nieuwe tekst (deel)) voor pos
POS_VERVANG = [
    ('g', 'nl', 'met beoordeling in een MDO. ',
     'met beoordeling in een MDO. Een positiebepaling van de SIR, onderschreven door CIRSE, noemt beeldgeleide thermale ablatie een aanvaardbare behandeloptie bij inoperabel stadium I NSCLC, recidief NSCLC en longmetastasen. '),
    ('g', 'en', 'with tumour board assessment. ',
     'with tumour board assessment. A SIR position statement, endorsed by CIRSE, considers image-guided thermal ablation an acceptable treatment option for inoperable stage I NSCLC, recurrent NSCLC and lung metastases. '),
]

# nieuwe regels in results, ingevoegd na een ankerregel: (veld, anker_nl, anker_en, nl, en)
NIEUWE_REGELS = [
    ('results', 'Thermale ablatie tegen SBRT bij NSCLC (meta-analyse', 'Thermal ablation versus SBRT',
     'Thermale ablatie tegen SBRT bij vroeg-stadium NSCLC in de National Cancer Database (twee retrospectieve analyses met propensity score matching, met tegengestelde uitkomst): in de ene (1070 patiënten per groep) een 5-jaarsoverleving van <b>24,6% versus 26,1%</b> (p=0,81) (Uhlig et al., Radiology 2018), in de andere (ablatie gecodeerd als laser-, cryoablatie of elektrocauterisatie, 27.734 patiënten) een kortere overleving na ablatie, 5-jaarsoverleving <b>26,4% versus 34,4%</b> (p=0,003) (Baine et al., J Natl Compr Canc Netw 2019); registerdata zonder gegevens over lokale controle of techniek laten geen oorzakelijke conclusie toe.',
     'Thermal ablation versus SBRT for early-stage NSCLC in the National Cancer Database (two retrospective propensity-matched analyses with opposite results): in one (1070 patients per group) 5-year survival of <b>24.6% versus 26.1%</b> (p=0.81) (Uhlig et al., Radiology 2018), in the other (ablation coded as laser/cryoablation or electrocautery, 27,734 patients) shorter survival after ablation, 5-year survival <b>26.4% versus 34.4%</b> (p=0.003) (Baine et al., J Natl Compr Canc Netw 2019); registry data without information on local control or technique do not allow causal conclusions.'),
    ('results', 'Thermale ablatie tegen wigresectie bij NSCLC stadium I tot 2 cm', 'Thermal ablation versus wedge resection',
     'Microwave-ablatie tegen wigresectie bij NSCLC stadium I tegen het pericard aan (retrospectief, propensity score matching, 56 paren, mediane follow-up 47 maanden): 5-jaarsoverleving <b>55,0% versus 72,0%</b> (p=0,031) en 5-jaars progressievrije overleving 36,0% versus 56,0% (p=0,029), in het voordeel van resectie; tumoren die het pericard raakten deden het slechter dan tumoren dichtbij zonder contact (Hu et al., CVIR 2020).',
     'Microwave ablation versus wedge resection for stage I NSCLC adjacent to the pericardium (retrospective, propensity score matching, 56 pairs, median follow-up 47 months): 5-year overall survival <b>55.0% versus 72.0%</b> (p=0.031) and 5-year progression-free survival 36.0% versus 56.0% (p=0.029), favouring resection; tumours touching the pericardium fared worse than tumours close by without contact (Hu et al., CVIR 2020).'),
    ('results', 'Ablatie tegen chirurgie bij NSCLC stadium I (twee meta-analyses', 'Ablation versus surgery for stage I NSCLC (two meta-analyses',
     'RFA, SBRT en sublobaire resectie bij klinisch stadium I NSCLC (retrospectief, één centrum, 289 patiënten, IPTW): 5-jaarsoverleving <b>58,9%, 42,0% en 85,5%</b>; na correctie geen significant verschil, behalve een lager risico op progressie of overlijden na resectie dan na RFA in één model. De opname na RFA was ruim de helft korter dan na resectie (Japan) en complicaties van graad 3 of hoger kwamen alleen na resectie voor (Iguchi et al., JVIR 2020).',
     'RFA, SBRT and sublobar resection for clinical stage I NSCLC (retrospective, single centre, 289 patients, IPTW): 5-year overall survival <b>58.9%, 42.0% and 85.5%</b>; after adjustment no significant difference, except a lower hazard of progression or death after resection than after RFA in one model. Hospital stay after RFA was less than half that after resection (Japan) and grade 3 or higher adverse events occurred only after resection (Iguchi et al., JVIR 2020).'),
]

# ---------------------------------------------------------------- gezien.json
# Open gelaten (horen bij een andere kaart die ze ook als kandidaat heeft):
OPEN_GELATEN = {
    '10.1111/bju.15224',              # microwave-ablatie niermassa's: rcc-ablatie
    '10.1002/ejp.1274',               # RFA tegen alcohol splanchnicus: neurolyse
    '10.1634/theoncologist.2017-0536',  # fase II ablatie gemetastaseerd sarcoom: sarcoom-lokaal
}
# sleutel: doi of 'pmid:NUMMER'
BESLUITEN = {
 '10.1016/j.jvir.2021.04.024': ('opgenomen', 'SIR-positiebepaling 2021, onderschreven door CIRSE en SIO: thermale ablatie aanvaardbaar bij inoperabel stadium I NSCLC, recidief en longmetastasen; ontbrak in guides; guides en pos g'),
 '10.6004/jnccn.2018.7269': ('opgenomen', 'NCDB PSM SBRT tegen ablatie (laser/cryo/elektrocauterisatie) vroeg-stadium NSCLC: 5-jaars OS 34,4% tegen 26,4% (p=0,003); belangrijke ongunstige uitkomst, tegengesteld aan Uhlig 2018 in dezelfde database; latest en resultaatregel naast Uhlig'),
 '10.1016/j.jvir.2019.11.035': ('opgenomen', 'enige vergelijking van RFA, SBRT en sublobaire resectie bij stadium I NSCLC met IPTW (289): na correctie geen verschil behalve progressie of overlijden in een model; klein (38 RFA); latest en resultaatregel'),
 '10.1007/s00270-020-02601-7': ('opgenomen', 'PSM 56 paren microwave-ablatie tegen wigresectie stadium I NSCLC naast pericard: 5-jaars OS 55% tegen 72% (p=0,031) in het voordeel van resectie; ongunstige uitkomst bij lastige ligging; latest en resultaatregel'),
 'pmid:42603327': ('afgewezen', 'geen kaart: selectieve bronchiale arteriële chemo-infusie of chemo-embolisatie bij lokaal gevorderd NSCLC (narratieve synthese, geen ablatie)'),
 'pmid:37976476': ('afgewezen', 'buiten kaart: systematische review RFA bij chronische thoracale en abdominale pijn (deels benigne, case reports), geen tumorablatie'),
 '10.21037/jgo-21-540': ('afgewezen', 'buiten IR: palliatieve radiotherapie bij gemetastaseerd colorectaal carcinoom'),
 '10.1016/j.jvir.2021.04.027': ('gezien_archief', 'SIR-kwaliteitsdrempels voor longablatie (29 studies): drempels zonder getallen in het abstract; de SIR-positiebepaling en de CIRSE-standaard staan in guides'),
 '10.1080/02656736.2021.1936214': ('gezien_archief', 'retrospectief één centrum RFA tegen MWA plus chemotherapie, 32 paren na PSM: te klein; RFA tegen MWA staat beter in de RCT van Wang et al. (Radiol Imaging Cancer 2026) en de meta-analyse van He et al. (Acad Radiol 2024)'),
 '10.1097/md.0000000000021626': ('afgewezen', 'trialprotocol zonder resultaten (cryoablatie plus Chinese kruidengeneeskunde tegen chemotherapie)'),
 '10.7717/peerj.9228': ('gezien_archief', 'meta-analyse 4 retrospectieve studies (309) RFA tegen sublobaire resectie: geen getallen in het abstract; dezelfde vraag beter in Chan et al. (Eur Radiol 2021) en Li et al. (J Cardiothorac Surg 2022)'),
 '10.1111/1759-7714.13779': ('gezien_archief', 'RCT 81 patienten co-ablatie tegen argon-helium cryoablatie stadium III-IV: apparaatvergelijking met surrogaateindpunten na 1 maand (ijsbaldekking, ziektecontrole) en onduidelijke non-inferioriteitsmarge; voegt niets toe aan de klinische vraag'),
 '10.1097/eja.0000000000001324': ('afgewezen', 'buiten kaart: zuurstoftoediening bij sedatie voor RFA van levertumoren (atelectase)'),
 '10.1089/cbr.2020.3859': ('gezien_archief', 'gerandomiseerd 100 patienten MWA plus chemoradiotherapie stadium IIIB-IV: abstract zonder kerngetallen (alleen p-waarden); de fase III-RCT van Wei et al. (Eur Radiol 2020) laat dit beter zien'),
 '10.4103/jcrt.jcrt_1040_19': ('gezien_archief', 'SEER RFA tegen geen behandeling stadium IA (189 RFA): onbehandelde vergelijkingsgroep met sterke selectie, abstract deels verminkt; ablatie tegen actieve behandeling staat beter op de kaart'),
 '10.1016/j.jvir.2020.02.018': ('gezien_archief', 'NCDB ablatie tegen geen behandeling bij gevorderd NSCLC: mediane OS 5,9 tegen 4,7 maanden, sterke selectie; gerandomiseerd bewijs (Wei et al., Eur Radiol 2020) staat al op de kaart'),
 '10.3389/fonc.2020.571684': ('gezien_archief', 'SEER ablatie tegen wigresectie stadium I (4372): abstract onvolledig; dezelfde vraag met PSM en heldere getallen in Yim et al. (Cancer Imaging 2024)'),
 '10.1055/s-0039-3400290': ('afgewezen', 'narratieve review oligometastatisch NSCLC, vooral radiotherapie en chirurgie; geen eigen getallen'),
 '10.3389/fonc.2020.00688': ('afgewezen', 'buiten IR: follow-up na hoofd-halskanker (review)'),
 '10.1111/1754-9485.13091': ('gezien_archief', 'retrospectief MWA vroeg-stadium NSCLC (30 patienten): lokale progressie 29%, 5-jaars OS 46,7%; klein, de 5-jaarsstudie in JVIR 2026 en de meta-analyse van He et al. (Acad Radiol 2024) zijn groter'),
 '10.1016/j.jtho.2020.02.022': ('gezien_archief', 'SOLSTICE staat al in core (pubmed-link 32151777); populatie al vastgelegd'),
 '10.1148/rg.2020190121': ('afgewezen', 'buiten kaart: beeldvorming van recidief prostaatcarcinoom (pictorial review)'),
 '10.1080/0284186x.2020.1806357': ('afgewezen', 'translationele pilot ctDNA na lokale behandeling CRC-metastasen (35 patienten), geen ablatie-uitkomst'),
 '10.23750/abm.v91i10-s.10342': ('gezien_archief', 'MWA tegen lobectomie bij hoog risico (32 tegen 35, propensity-gewogen): meer lokaal recidief na MWA; te klein, de meta-analyses van Chan et al. en Li et al. en Hu et al. (CVIR 2020) laten de ongunstige kant beter zien'),
 '10.1016/j.jacr.2018.10.012': ('gezien_archief', 'meta-analyse 53 studies RFA en MWA (3432): abstract zonder getallen, enkelarmige studies indirect vergeleken; RFA tegen MWA beter in de RCT van Wang et al. (2026) en He et al. (2024)'),
 '10.4253/wjge.v11.i3.239': ('afgewezen', 'buiten kaart: endoscopische RFA bij Barrett-dysplasie'),
 '10.1186/s12871-019-0906-4': ('afgewezen', 'geen kaart: RFA van thoracale dorsale wortelganglia bij kankerpijn (geleidingstechniek)'),
 '10.1111/1759-7714.12973': ('gezien_archief', 'meta-analyse 7 niet-gerandomiseerde studies RFA tegen MWA: geen verschil; achterhaald door de RCT van Wang et al. (Radiol Imaging Cancer 2026)'),
 '10.1001/jamanetworkopen.2019.9702': ('afgewezen', 'NCDB stadium IV NSCLC: thermale ablatie samengevoegd met uitwendige radiotherapie (9539), effect van ablatie niet apart te beoordelen'),
 '10.1111/1759-7714.13129': ('gezien_archief', 'retrospectief 49 patienten MWA plus chemotherapie stadium IV: klein en niet gerandomiseerd; de fase III-RCT van Wei et al. (Eur Radiol 2020) staat op de kaart'),
 '10.1093/icvts/ivz044': ('gezien_archief', 'best evidence topic MWA tegen RFA: geen verschil aantoonbaar; achterhaald door de RCT van Wang et al. (2026)'),
 '10.3748/wjg.v25.i1.1': ('afgewezen', 'buiten kaart: endoscopische chirurgie van de voordarm (review)'),
 '10.1016/j.athoracsur.2018.10.049': ('gezien_archief', 'systematische review MWA (985 patienten), lokaal recidief 9 tot 37% zonder pooling; He et al. (Acad Radiol 2024) en de meta-analyses op de kaart zijn recenter en gepoold'),
 '10.4103/atm.atm_392_17': ('gezien_archief', 'netwerkmeta-analyse RFA, MWA en cryoablatie (1840): RFA en MWA beter dan cryo voor lokale progressie, maar GRADE zeer laag en onwaarschijnlijke effectgroottes (OR 0,02 tot 0,04) uit indirecte vergelijking van enkelarmige series; te zwak voor een modaliteitsvoorkeur'),
 '10.1016/j.ejrad.2018.01.009': ('gezien_archief', 'meta-analyse RFA (1989): lokale progressie 26%, majeure complicaties 6%; He et al. (Acad Radiol 2024) en Nguyenhuy et al. (CVIR 2022) zijn recenter'),
 '10.1111/1759-7714.12822': ('gezien_archief', 'retrospectief één centrum RFA tegen MWA (238): geen verschil; achterhaald door de RCT van Wang et al. (2026)'),
 '10.4038/cmj.v63i3.8724': ('afgewezen', 'buiten IR: epidemiologie van HCC in Sri Lanka'),
 '10.1111/1759-7714.12817': ('gezien_archief', 'Chinese expertconsensus RFA longtumoren 2018: CIRSE-standaard (2020) en SIR-positiebepaling (2021) zijn recenter en staan in guides'),
 '10.1016/j.jvir.2018.04.029': ('gezien_archief', 'NCDB RFA tegen SBRT in hoogvolumecentra: geen verschil in OS; dezelfde vraag in dezelfde database groter in Uhlig et al. (Radiology 2018, core); zelfde cohort als Lam et al. JVIR 2018 (10.1016/j.jvir.2018.06.005)'),
 '10.1016/j.jvir.2018.06.005': ('gezien_archief', 'NCDB RFA stadium IA (967): betere OS in hoogvolumecentra (HR 0,766), maar confounding; zelfde NCDB-cohort als Lam et al. (10.1016/j.jvir.2018.04.029)'),
}


def main():
    titels = {}
    for j in range(2016, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dl = (it.get('doi') or '').lower()
            pk = 'pmid:' + str(it.get('pmid'))
            for sleutel in (dl, pk):
                if sleutel in BESLUITEN:
                    titels.setdefault(sleutel, (it['titel'].rstrip('.'), it.get('pmid'), it.get('doi')))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit('NIET GEVONDEN IN SCREENING: ' + ', '.join(ontbreekt))

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        titel = titels[p['doi'].lower()][0]
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            rij = [titel, venue, url, p[taal], p['sk'], p['auteur']]
            if p['score'] is not None:
                rij.append(p['score'])
            c[taal][p['lijst']].append(rij)
        wijz.append('pub ' + p['doi'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    pos = d['cards'][KAART].get('pos') or d.get('pos', {}).get(KAART)
    for veld, taal, oud, nieuw in POS_VERVANG:
        tekst = pos[taal][veld]
        if nieuw in tekst:
            continue
        if oud not in tekst:
            sys.exit(f'ANKER NIET GEVONDEN: pos/{taal}/{veld}: {oud}')
        pos[taal][veld] = tekst.replace(oud, nieuw, 1)
        wijz.append(f'pos/{taal}/{veld} vervangen')

    for veld, anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal][veld]
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if isinstance(x, str) and x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'{veld}/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    for sleutel, (besluit, reden) in BESLUITEN.items():
        titel, pmid, doi = titels[sleutel]
        if (doi and doi.lower() in al_doi) or (pmid and str(pmid) in al_pmid):
            continue
        r = {}
        if doi:
            r['doi'] = doi
        r.update({'titel': titel, 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        if pmid:
            r['pmid'] = str(pmid)
        g.append(r)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        if p['pop']:
            pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'open gelaten:', len(OPEN_GELATEN))


if __name__ == '__main__':
    main()
