#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-ablatie (werker 2, run r3): 40 open niveau-A-items uit 2024
# (hoogste score eerst), na aftrek van pipeline/gezien.json.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2024.json
# (voor deze 40 items waren geen volledige teksten in data/archief/volledig beschikbaar).
# Eerste auteur uit het veld 'auteurs' van de screening; Crossref was in deze sessie niet bereikbaar,
# dus de maand in de sorteersleutel volgt de PubMed-invoerperiode (Cancers 16(17): september 2024).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Chemoembolization versus radiofrequency ablation for single small (≤ 3 cm) hepatocellular carcinoma: a propensity score matching analysis',
         tijdschrift='European Radiology', jaar=2024, doi='10.1007/s00330-024-10634-6', sk=202402, auteur='Kim et al.',
         score={'d': 'retro', 'n': 870, 'cmp': 1, 't': 'B'},
         vs=['rfa', 'tace'], vsreden='RFA tegen TACE als eerste behandeling bij solitair HCC tot 3 cm, propensity-matching',
         nl='<b>Opzet:</b> niet-gerandomiseerde vergelijking met propensity score matching bij onbehandelde patiënten met een solitair HCC van 3 cm of kleiner en behouden leverfunctie (Child-Pugh A): TACE (440) tegen RFA (430) als eerste behandeling; primair eindpunt totale overleving. <b>Resultaten:</b> na matching (323 paren) 5- en 10-jaarsoverleving 81% en 61% na RFA tegen 77% en 51% na TACE (p=0,021); ook lokaal tumorrecidief en recidiefvrije overleving waren in alle subgroepen gunstiger na RFA. <b>Betekenis:</b> steunt RFA boven TACE als eerste behandeling van een klein solitair HCC, met een lange follow-up. Wel niet gerandomiseerd: de reden om voor TACE te kiezen (bijvoorbeeld ligging of zichtbaarheid op echo) kan restconfounding geven, en complicaties staan niet in het abstract.',
         en='<b>Design:</b> non-randomised comparison with propensity score matching in treatment-naive patients with a single HCC of 3 cm or smaller and preserved liver function (Child-Pugh A): TACE (440) versus RFA (430) as first treatment; primary end point overall survival. <b>Results:</b> after matching (323 pairs), 5- and 10-year overall survival 81% and 61% after RFA versus 77% and 51% after TACE (p=0.021); local tumour recurrence and recurrence-free survival were also more favourable after RFA in all subgroups. <b>Meaning:</b> supports RFA over TACE as first treatment for a small single HCC, with long follow-up. However, not randomised: the reason to choose TACE (for example location or visibility on ultrasound) may cause residual confounding, and complications are not reported in the abstract.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['patients with single small (≤ 3 cm) hepatocellular carcinoma (HCC) and preserved liver function (Child-Pugh class A)'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Initial Trans-Arterial Chemo-Embolisation (TACE) Is Associated with Similar Survival Outcomes as Compared to Upfront Percutaneous Ablation Allowing for Follow-Up Treatment in Those with Single Hepatocellular Carcinoma (HCC) ≤ 3 cm: Results of a Real-World Propensity-Matched Multi-Centre Australian Cohort Study',
         tijdschrift='Cancers', jaar=2024, doi='10.3390/cancers16173010', sk=202409, auteur='Abdelmalak et al.',
         score={'d': 'retro', 'n': 348, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'tace'], vsreden='directe percutane ablatie tegen eerst TACE bij solitair HCC tot 3 cm, propensity-matching',
         nl='<b>Opzet:</b> retrospectieve multicentrische Australische cohortstudie (diagnose 2016 tot 2020) bij 348 patiënten met BCLC 0/A en een solitair HCC van 3 cm of kleiner: eerst TACE (147) tegen direct percutane ablatie (201), vergeleken na propensity score matching (115 per groep). <b>Resultaten:</b> na een mediane follow-up van 43 maanden geen verschil in totale overleving (p=0,652) of leverspecifieke overleving (p=0,495). Complete respons na de eerste behandeling vaker na ablatie (74% tegen 56%; p<0,004), maar niet meer significant verschillend als vervolgbehandelingen werden meegeteld (86% tegen 80%; p=0,219). <b>Betekenis:</b> wijst erop dat TACE met tijdige vervolgbehandeling in de praktijk geen kortere overleving gaf dan directe ablatie, terwijl ablatie vaker in één behandeling complete respons bereikte. Kleine groepen, beperkte follow-up en geen gerandomiseerde toewijzing; de grotere gematchte studie met langere follow-up vond wel een betere overleving na RFA (Kim et al., Eur Radiol 2024).',
         en='<b>Design:</b> retrospective multicentre Australian cohort study (diagnosis 2016 to 2020) of 348 patients with BCLC 0/A and a single HCC of 3 cm or smaller: initial TACE (147) versus upfront percutaneous ablation (201), compared after propensity score matching (115 per group). <b>Results:</b> after a median follow-up of 43 months no difference in overall survival (p=0.652) or liver-related survival (p=0.495). Complete response after the first treatment was more frequent after ablation (74% versus 56%; p<0.004), but no longer significantly different when subsequent treatments were counted (86% versus 80%; p=0.219). <b>Meaning:</b> suggests that TACE with timely follow-up treatment did not shorten survival in practice compared with upfront ablation, while ablation more often achieved complete response in a single treatment. Small groups, limited follow-up and no randomised allocation; the larger matched study with longer follow-up did find better survival after RFA (Kim et al., Eur Radiol 2024).',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['Patients with a new diagnosis of BCLC 0/A HCC with a single tumour ≤3 cm'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Short-Term Out-of-Pocket and Total Costs of Care After Ablation, Resection, or Transplant for Early-Stage Hepatocellular Carcinoma: A National SEER-Medicare Cost Comparison',
         tijdschrift='American Journal of Roentgenology', jaar=2024, doi='10.2214/ajr.24.31272', sk=202406, auteur='Charalel et al.',
         score={'d': 'retro', 'n': 1067, 'mc': 1, 'cmp': 1, 't': 'B'},
         vs=['ablatie', 'chirurgie'], vsreden='kosten van ablatie tegen resectie en transplantatie, propensity-matching ablatie tegen resectie',
         nl='<b>Opzet:</b> retrospectieve Amerikaanse kostenstudie in de gekoppelde SEER-Medicare-gegevens (2009 tot 2016) bij 1067 Medicare-verzekerden (gemiddeld 73 jaar) met vroeg HCC (tot 5 cm), behandeld met ablatie (623), resectie (201) of transplantatie (243); daarnaast ablatie tegen resectie na propensity score matching (172 per groep). <b>Resultaten:</b> mediane totale kosten van de ingreep US$6689 na ablatie tegen US$25.614 na resectie en US$66.034 na transplantatie, en over 90 dagen US$14.572 tegen US$34.984 en US$88.103 (alle p<0,001). In de gematchte groepen kostte de ingreep US$6690 na ablatie tegen US$25.716 na resectie, en de eerste 90 dagen US$15.851 tegen US$34.455. Ook de eigen bijdrage van de patiënt was het laagst na ablatie. <b>Betekenis:</b> in het Amerikaanse Medicare-systeem kost ablatie voor de ingreep ongeveer een kwart en over 90 dagen minder dan de helft van resectie, ook na correctie voor comorbiditeit en leverziekte. Het gaat om kosten op korte termijn, niet om kosteneffectiviteit, en de bedragen zijn niet direct naar Nederland te vertalen.',
         en='<b>Design:</b> retrospective US cost study in the linked SEER-Medicare data (2009 to 2016) of 1067 Medicare beneficiaries (mean age 73 years) with early-stage HCC (up to 5 cm) treated with ablation (623), resection (201) or transplant (243); in addition ablation versus resection after propensity score matching (172 per group). <b>Results:</b> median total index-procedure cost US$6689 after ablation versus US$25,614 after resection and US$66,034 after transplant, and over 90 days US$14,572 versus US$34,984 and US$88,103 (all p<0.001). In the matched groups the index procedure cost US$6690 after ablation versus US$25,716 after resection, and the first 90 days US$15,851 versus US$34,455. Out-of-pocket costs were also lowest after ablation. <b>Meaning:</b> in the US Medicare system ablation costs about a quarter of resection for the procedure and less than half over 90 days, also after adjustment for comorbidity and liver disease. These are short-term costs, not cost-effectiveness, and the amounts do not translate directly to the Netherlands.',
         pop={'gmax': 5.0, 'bewijs': ['diagnosed with early-stage HCC (size ≤ 5 cm)'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Open, laparoscopic liver resection and percutaneous thermal ablation in elderly patients with hepatocellular carcinoma: outcomes and therapeutic strategy',
         tijdschrift='Surgical Endoscopy', jaar=2024, doi='10.1007/s00464-024-11269-w', sk=202409, auteur='Delvecchio et al.',
         score={'d': 'retro', 'n': 239, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='percutane thermale ablatie tegen open en laparoscopische resectie bij ouderen, propensity-matching',
         nl='<b>Opzet:</b> retrospectieve multicentrische studie in 10 Europese centra bij 239 patiënten van 70 jaar of ouder met een solitair HCC van 30 mm of kleiner: open resectie (61), laparoscopische resectie (88) of percutane thermale ablatie (90), ook vergeleken na propensity score matching. <b>Resultaten:</b> opnameduur 3 dagen na ablatie tegen 6 en 5 dagen na open en laparoscopische resectie, en morbiditeit 11% na ablatie tegen 26% na open resectie (p<0,05). Totale overleving na 5 jaar 34% na ablatie tegen 82% en 81% na open en laparoscopische resectie (p<0,001), ziektevrije overleving 20% tegen 66% en 50% (p<0,001); de matching bevestigde dit. <b>Betekenis:</b> een belangrijke ongunstige uitkomst voor ablatie bij ouderen uit Europa, naast een kortere opname en minder morbiditeit. Een 5-jaarsoverleving van 34% bij tumoren tot 30 mm ligt ver onder die na ablatie in de gerandomiseerde SURF-trial, wat sterk wijst op selectie (ablatie bij de minst fitte patiënten); de grootte van de gematchte groepen, de ablatietechniek en de doodsoorzaken staan niet in het abstract.',
         en='<b>Design:</b> retrospective multicentre study in 10 European centres of 239 patients aged 70 years or older with a single HCC of 30 mm or smaller: open resection (61), laparoscopic resection (88) or percutaneous thermal ablation (90), also compared after propensity score matching. <b>Results:</b> hospital stay 3 days after ablation versus 6 and 5 days after open and laparoscopic resection, and morbidity 11% after ablation versus 26% after open resection (p<0.05). Overall survival at 5 years 34% after ablation versus 82% and 81% after open and laparoscopic resection (p<0.001), disease-free survival 20% versus 66% and 50% (p<0.001); matching confirmed this. <b>Meaning:</b> an important unfavourable result for ablation in older patients from Europe, alongside a shorter stay and less morbidity. A 5-year survival of 34% for tumours up to 30 mm is far below that after ablation in the randomised SURF trial, which strongly suggests selection (ablation for the least fit patients); the size of the matched groups, the ablation technique and the causes of death are not reported in the abstract.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['elderly patients ≥ 70 years old with single HCC ≤ 30 mm'], 'door': DOOR}),
]

# Tekstwijziging: Kracht van IR, kostenpunt aanvullen met werkelijke kosten (relatief, met land).
STERK = {
    'nl': ('Klein, vroeg HCC: ook kosteneffectiever dan resectie.',
           'Klein, vroeg HCC: ook kosteneffectiever dan resectie; in de Amerikaanse Medicare-gegevens kostte ablatie na matching voor de ingreep ongeveer een kwart van resectie en over 90 dagen minder dan de helft.',
           {'t': 'Charalel et al., AJR 2024 (kosten, Medicare)', 'u': 'https://doi.org/10.2214/ajr.24.31272'}),
    'en': ('Small early HCC: also more cost-effective than resection.',
           'Small early HCC: also more cost-effective than resection; in US Medicare data, after matching, ablation cost about a quarter of resection for the procedure and less than half over 90 days.',
           {'t': 'Charalel et al., AJR 2024 (cost, Medicare)', 'u': 'https://doi.org/10.2214/ajr.24.31272'}),
}

BESLUITEN = {
 '10.1016/j.jhepr.2024.101151': ('gezien_archief', 'SBRT (122) tegen RFA (166) bij solitair HCC ≤5 cm, niet gerandomiseerd: minder lokaal recidief na SBRT (HR 0,30); abstract deels afgekapt; gerandomiseerd bewijs (Xi, JCO 2024; STEREO, JCO 2026) en de meta-analyse van Bae (Clin Mol Hepatol 2026) op de pagina zijn sterker'),
 '10.1007/s00330-024-10634-6': ('opgenomen', 'PSM 323 paren, solitair HCC ≤3 cm, Child-Pugh A: 5- en 10-jaars OS 81% en 61% na RFA tegen 77% en 51% na TACE (p=0,021); eerste grote vergelijking RFA tegen TACE op de pagina; latest, geen resultaatregel (results al boven maximum)'),
 '10.1097/js9.0000000000000839': ('gezien_archief', 'multicentrisch PSM (210 paren) MWA tegen laparoscopische resectie bij 3 tot 5 cm en 60 jaar of ouder: OS gelijk (HR 0,98), DFS slechter na MWA (HR 1,52; p=0,007); bevestigt pos.l (tot 5 cm mogelijk met meer recidief), zoals eerder bij 10.1007/s00423-025-03632-9; leeftijdssubgroepen klein'),
 '10.1080/02656736.2024.2380001': ('gezien_archief', 'resectie tegen thermale ablatie na intra-arteriële conversie (185 paren): 10-jaars OS 45,2% tegen 36,1% (p=0,190); buiten indicatie (onresectabel HCC na conversie), zelfde vraag als eerder gezien 10.1177/17588359241306648'),
 '10.1111/hepr.14147': ('afgewezen', 'prognose naar etiologie na resectie of ablatie (Japans register), geen behandelvergelijking'),
 '10.1038/s41598-024-51436-6': ('afgewezen', 'zwak bewijs: SEER, ablatie met of zonder radiotherapie (soort radiotherapie onbekend), geen leverfunctie; combinatie niet gangbaar'),
 '10.2147/jhc.s477265': ('gezien_archief', 'overlap weighting, 1778 pt (234 ablatie) BCLC 0-A: 5-jaars RFS 55,6% (LLR) tegen 48,0% (open) en 30,2% (ablatie), OS 89,1% tegen 79,7% en 84,0%; zelfde vraag beter getoond door Masuda (SURF-nevenstudie), Hobeika en Giuliante op de pagina'),
 '10.1002/cncr.35541': ('gezien_archief', 'RFA-cohort (598) naar steatotische leverziekte: lagere sterfte bij SLD (aHR 0,67); prognostische factor, raakt de kaarttekst niet'),
 '10.1080/02656736.2024.2419912': ('gezien_archief', 'MWA bij MAFLD-HCC (41) tegen HBV-HCC (100) na PSM: OS gelijk, RFS beter bij MAFLD; kleine groep, prognostische vraag'),
 '10.3389/fonc.2024.1330851': ('gezien_archief', 'eencentrum MWA tegen resectie binnen Milaan naar tumor burden score: gelijk bij TBS ≤3, resectie beter bij TBS >3; subgroephypothese, Qi (EJSO 2026) op de pagina toont de vergelijking beter'),
 '10.1186/s12893-024-02432-0': ('gezien_archief', 'laparoscopisch geassisteerde MWA (68) tegen laparoscopische resectie (72), niet gerandomiseerd: OS en DFS gelijk, minder morbiditeit (14,7% tegen 34,7%) en kortere opname; niet percutaan, klein'),
 '10.1080/02656736.2024.2318829': ('gezien_archief', 'MWA bij primair (294) tegen recidief HCC (131) binnen Milaan: OS lager bij recidief, marge ≥0,5 cm prognostisch; prognostische vraag, het belang van de marge staat al op de pagina via de Delphi-consensus'),
 '10.17998/jlc.2024.01.25': ('afgewezen', 'buiten kernvraag: extra haarden op EOB-MRI, behandeling resectie of RFA samen, geen ablatie-uitkomst apart'),
 '10.1186/s13244-024-01792-8': ('afgewezen', 'prognostisch beeldvormingsmodel (SMARS) na MWA, geen behandelvergelijking'),
 '10.47717/turkjsurg.2024.6358': ('afgewezen', 'verkeerde populatie: NSQIP, primaire en secundaire levertumoren samen, alleen 30-dagenuitkomsten zonder HCC-specifieke getallen'),
 '10.1016/j.clinre.2024.102498': ('afgewezen', 'overleving naar geslacht bij HCC, geen ablatievraag'),
 '10.1007/s13304-024-02016-w': ('gezien_archief', 'SEER PSM (623 paren) laparoscopische resectie tegen RFA: OS beter na resectie; SEER mist leverfunctie, zelfde registersignaal als Lin (EJSO 2026) en eerder gezien SEER-studies'),
 '10.3233/thc-230871': ('afgewezen', 'zwak bewijs: retrospectief, 40 patiënten DC-CIK plus MWA; immunotherapie niet gangbaar'),
 '10.35772/ghm.2024.01002': ('afgewezen', 'narratieve review over resectie en systemische therapie (screening rct onjuist)'),
 '10.3390/curroncol31060242': ('afgewezen', 'narratieve review immuuntherapie plus locoregionale behandeling (screening rct onjuist)'),
 '10.4251/wjgo.v16.i12.4757': ('afgewezen', 'editoriaal over HAIC bij gevorderd HCC, buiten kaart'),
 '10.21147/j.issn.1000-9604.2024.02.06': ('afgewezen', 'narratieve review locoregionale therapie en immunotherapie (screening rct onjuist)'),
 '10.1371/journal.pone.0307712': ('afgewezen', 'antivirale therapie en recidief na resectie of RFA, geen ablatievraag'),
 '10.1016/j.hpb.2024.12.010': ('gezien_archief', 'MWA tegen RFA bij gedecompenseerde cirrose (315 pt, PSM): minder LTP na MWA (3 jaar 14,7% tegen 27,8%; p=0,032), OS gelijk (p=0,105); zelfde richting als de meta-analyse van Ortiz (Cureus 2026) op de pagina; bijzondere populatie, lim noemt transplantatie bij decompensatie'),
 '10.1002/cnr2.2030': ('afgewezen', 'geen getallen: resectie tegen ablatie BCLC 0/A (801), abstract alleen kwalitatief'),
 '10.3390/cancers16173010': ('opgenomen', 'Australisch multicentrisch PSM (115 paren), solitair HCC ≤3 cm: eerst TACE tegen directe ablatie, OS gelijk (p=0,652), CR na eerste behandeling 74% tegen 56%; tegenwicht bij Kim (Eur Radiol 2024); latest'),
 '10.1002/cam4.70217': ('afgewezen', 'buiten kaart: atezolizumab-bevacizumab tegen lenvatinib bij BCLC B'),
 '10.1016/j.jfma.2024.02.011': ('afgewezen', 'antivirale therapie (TDF tegen ETV) na resectie of RFA, geen ablatievraag'),
 '10.2214/ajr.24.31272': ('opgenomen', 'SEER-Medicare (1067), kosten ablatie tegen resectie en transplantatie; na PSM ingreep US$6690 tegen US$25,716, 90 dagen US$15,851 tegen US$34,455; werkelijke kosten naast de kosteneffectiviteit van Cucchetti; latest en kostenpunt in Kracht van IR'),
 '10.1002/jmrs.760': ('afgewezen', 'scoping review navigatiesoftware bij angiografie, buiten kaart'),
 '10.1186/s12876-024-03358-w': ('gezien_archief', 'prospectief eencentrum (110) stapsgewijze hoogvermogen-RFA met drie elektroden: LTP 7,0% na 3 jaar, geen majeure complicaties; techniekserie, Park (no-touch) staat op de pagina'),
 '10.21873/anticanres.17019': ('gezien_archief', 'eencentrum resectie plus intraoperatieve ablatie tegen resectie alleen bij multinodulair HCC: geen verschil; intraoperatief, buiten kernvraag'),
 '10.1016/j.asjsur.2024.01.184': ('gezien_archief', 'resectie tegen MWA bij vroeg recidief ≤3 cm (86 paren): gelijk na PSM, resectie beter zonder of met lichte cirrose; de RCT bij laat recidief (Zhang, Radiology 2025) op de pagina is sterker bewijs'),
 '10.1097/js9.0000000000001398': ('gezien_archief', 'multicentrisch (12 centra) laparoscopische resectie tegen MWA bij multifocaal 3 tot 5 cm: OS gelijk (HR 1,03), DFS slechter na MWA (HR 0,35 voor resectie); abstract deels afgekapt; bevestigt lim (meer recidief boven 3 cm en bij meerdere tumoren); mogelijk zelfde consortium als 10.1097/js9.0000000000000839'),
 '10.1111/hepr.14021': ('afgewezen', 'antivirale therapie (TAF) na resectie of RFA, geen ablatievraag'),
 '10.1007/s00464-024-11269-w': ('opgenomen', 'tien Europese centra, 70 jaar of ouder, solitair HCC ≤30 mm: 5-jaars OS 34% na ablatie tegen 82% en 81% na resectie (p<0,001), korter opname en minder morbiditeit na ablatie; belangrijke ongunstige uitkomst, sterk selectie-gevoelig; latest'),
 '10.1097/js9.0000000000001950': ('afgewezen', 'bibliometrische review van richtlijnen, geen eigen bewijs; de richtlijnen zelf staan op de pagina'),
 '10.3390/life14060661': ('gezien_archief', 'target-trial-emulatie SEER-Medicare (1146, 66 jaar of ouder): ablatie slechtere OS tot 5 cm (HR 1,35), geen verschil tot 3 cm (HR 1,15); bevestigt de 3 cm-grens, registersignaal al gedekt door Lin (EJSO 2026) en Yang (Int J Surg 2025)'),
 '10.3389/fphar.2024.1336347': ('afgewezen', 'zwak bewijs: Huaier-granules na MWA, retrospectief eencentrum, niet gangbaar'),
 '10.3348/kjr.2023.1225': ('gezien_archief', 'prospectief eenarmig (102) no-touch RFA met twin cooled wet-elektroden bij recidief ≤3 cm: LTP 6,0% na 2 en 3 jaar (ITT); zelfde groep en techniek als Park (no-touch) op de pagina'),
}


def main():
    titels, pmids = {}, {}
    for it in json.load(open('data/archief/screening/2024.json'))['items']:
        k = (it.get('doi') or '').lower()
        if k in BESLUITEN:
            titels.setdefault(k, it['titel'].rstrip('.'))
            pmids.setdefault(k, it.get('pmid'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    for p in PUBS:
        if titels[p['doi'].lower()] != p['titel']:
            sys.exit(f"TITEL WIJKT AF: {p['doi']}")

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])

    for taal, (oud, nieuw, bron) in STERK.items():
        s = c[taal]['sterk']
        if nieuw not in s['punten']:
            if oud not in s['punten']:
                sys.exit(f'STERK-PUNT NIET GEVONDEN ({taal}): {oud}')
            s['punten'][s['punten'].index(oud)] = nieuw
            wijz.append(f'sterk/{taal}')
        if not any(b.get('u') == bron['u'] for b in s['bronnen']):
            s['bronnen'].append(bron)

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'pmid': pmids[doi.lower()], 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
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
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
