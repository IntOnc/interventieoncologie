#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-ablatie (werker 3), open niveau-A-items 2025 (40 hoogst scorende).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2025.json
# (volledige teksten waren voor deze 40 items niet beschikbaar).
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
         titel='Minimally invasive hepatectomy vs. thermoablation for single small (≤3 cm) hepatocellular carcinoma: A weighted real-life national comparison',
         tijdschrift='JHEP Reports', jaar=2025, doi='10.1016/j.jhepr.2025.101420', sk=202507, auteur='Giuliante et al.',
         score={'d': 'retro', 'n': 1465, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vsreden='percutane thermoablatie tegen laparoscopische resectie, gewogen (IPTW)',
         nl='<b>Opzet:</b> retrospectieve analyse van twee Italiaanse registers (ITA.LI.CA en HE.RC.O.LE.S, 2008 tot 2022) bij 1465 patiënten met een solitair HCC van 3 cm of kleiner: laparoscopische resectie (496) tegen percutane thermoablatie (969), gecorrigeerd met inverse probability of treatment weighting. <b>Resultaten:</b> na weging en een mediane follow-up van 59 maanden mediane totale overleving 60 maanden (95% BI 52 tot 66) na ablatie versus 93 maanden (95% BI 75 tot 110) na laparoscopische resectie (HR 0,607; 95% BI 0,533 tot 0,691; p<0,001) en mediane recidiefvrije overleving 26 versus 39 maanden (HR 0,736; p=0,0013). <b>Betekenis:</b> een belangrijke ongunstige uitkomst voor ablatie uit een Europese populatie. Wel niet gerandomiseerd, met in de ablatiegroep vaker cirrose (90,7% versus 77,3%) en Child-Pugh B (18,4% versus 8,8%), zodat restconfounding door leverfunctie waarschijnlijk is; ablatietechniek, marge en complicaties staan niet in het abstract.',
         en='<b>Design:</b> retrospective analysis of two Italian registries (ITA.LI.CA and HE.RC.O.LE.S, 2008 to 2022) of 1465 patients with a single HCC of 3 cm or smaller: laparoscopic resection (496) versus percutaneous thermoablation (969), adjusted with inverse probability of treatment weighting. <b>Results:</b> after weighting and a median follow-up of 59 months, median overall survival 60 months (95% CI 52 to 66) after ablation versus 93 months (95% CI 75 to 110) after laparoscopic resection (HR 0.607; 95% CI 0.533 to 0.691; p<0.001) and median recurrence-free survival 26 versus 39 months (HR 0.736; p=0.0013). <b>Meaning:</b> an important unfavourable result for ablation from a European population. However, not randomised, and the ablation group more often had cirrhosis (90.7% versus 77.3%) and Child-Pugh B (18.4% versus 8.8%), so residual confounding by liver function is likely; ablation technique, margin and complications are not reported in the abstract.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['Minimally invasive hepatectomy vs. thermoablation for single small (≤3 cm) hepatocellular carcinoma'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparative Study of Laparoscopic Hepatectomy, Open Hepatectomy, and Percutaneous Radiofrequency Ablation for Small Hepatocellular Carcinoma: An Ancillary Study of the SURF Trial',
         tijdschrift='Liver Cancer', jaar=2025, doi='10.1159/000548069', sk=202510, auteur='Masuda et al.',
         score={'d': 'prosp', 'n': 398, 'mc': 1, 'cmp': 1, 't': 'B'},
         vs=['rfa', 'chirurgie'], vsreden='percutane RFA tegen laparoscopische en open resectie binnen de SURF-studie, gewogen (IPTW)',
         nl='<b>Opzet:</b> nevenstudie van de prospectieve multicentrische SURF-studie: 398 patiënten met hoogstens drie HCC-haarden van maximaal 3 cm, behandeld met laparoscopische resectie (38), open resectie (139) of percutane RFA (221); recidiefvrije en totale overleving gecorrigeerd met inverse probability of treatment weighting. <b>Resultaten:</b> vijfjaarsoverleving 80,1% na RFA tegen 85,2% na laparoscopische en 80,1% na open resectie (p=0,83), vijfjaars recidiefvrije overleving 41,8% tegen 50% en 41,6% (p=0,89); complicaties van Clavien-Dindo graad III of hoger bij 4,2% na RFA tegen 22,5% en 23,2%. <b>Betekenis:</b> binnen de SURF-populatie geen overlevingsvoordeel van laparoscopische resectie boven RFA, met veel minder ernstige complicaties na RFA. Wel een kleine laparoscopische groep (38), behandeling niet gerandomiseerd toegewezen, en de p-waarde voor de complicaties is in het abstract afgekapt.',
         en='<b>Design:</b> ancillary study of the prospective multicentre SURF study: 398 patients with at most three HCC nodules of up to 3 cm, treated with laparoscopic resection (38), open resection (139) or percutaneous RFA (221); recurrence-free and overall survival adjusted with inverse probability of treatment weighting. <b>Results:</b> five-year overall survival 80.1% after RFA versus 85.2% after laparoscopic and 80.1% after open resection (p=0.83), five-year recurrence-free survival 41.8% versus 50% and 41.6% (p=0.89); Clavien-Dindo grade III or higher complications in 4.2% after RFA versus 22.5% and 23.2%. <b>Meaning:</b> within the SURF population no survival advantage of laparoscopic resection over RFA, with far fewer severe complications after RFA. However, the laparoscopic group was small (38), treatment was not randomly assigned, and the p value for complications is truncated in the abstract.',
         pop={'gmax': 3.0, 'nmax': 3, 'bewijs': ['To evaluate the efficacy of LH for small HCC (≤3 tumors within ≤3 cm)'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Recombinant human type-5 adenovirus (H101) combined with radiofrequency ablation versus traditional radiofrequency ablation for hepatocellular carcinoma ≤ 3 cm: a phase III randomized controlled trial',
         tijdschrift='International Journal of Surgery', jaar=2025, doi='10.1097/js9.0000000000004438', sk=202512, auteur='Dai et al.',
         score={'d': 'rct3', 'n': 162, 'cmp': 1, 't': 'C'},
         vs=[], vsreden='RFA in beide armen; vraag is de toevoeging van het oncolytische virus H101',
         nl='<b>Opzet:</b> gerandomiseerde fase III-trial (2018 tot 2021) bij 162 patiënten met een solitair HCC van 3 cm of kleiner: RFA plus het oncolytische adenovirus H101 (81) tegen RFA alleen (81); primair eindpunt ziektevrije overleving, analyse volgens intention-to-treat. <b>Resultaten:</b> na een mediane follow-up van 36,47 en 37,57 maanden 3-jaars ziektevrije overleving 54,00% versus 41,20% (p=0,090) en 3-jaarsoverleving 93,00% versus 92,90% (p=0,688), zonder verschil in veiligheid. <b>Betekenis:</b> een negatieve trial: H101 bovenop RFA verlengde de ziektevrije overleving niet significant. H101 is buiten China niet in gebruik; de 3-jaarsoverleving van 92,90% na RFA alleen bij een solitair HCC tot 3 cm is wel een bruikbare referentie.',
         en='<b>Design:</b> randomised phase III trial (2018 to 2021) of 162 patients with a single HCC of 3 cm or smaller: RFA plus the oncolytic adenovirus H101 (81) versus RFA alone (81); primary end point disease-free survival, intention-to-treat analysis. <b>Results:</b> after a median follow-up of 36.47 and 37.57 months, 3-year disease-free survival 54.00% versus 41.20% (p=0.090) and 3-year overall survival 93.00% versus 92.90% (p=0.688), with no difference in safety. <b>Meaning:</b> a negative trial: adding H101 to RFA did not significantly prolong disease-free survival. H101 is not used outside China; the 3-year overall survival of 92.90% after RFA alone for a single HCC up to 3 cm is a useful benchmark.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['a solitary tumor with a maximum diameter of ≤3 cm'], 'door': DOOR}),
]

# Nieuwe resultaatregel, ingevoegd na de regel met dit anker (per taal).
NIEUWE_REGELS = [
    ('nl', '(Hobeika et al., Liver Int 2026).',
     'Ablatie tegen laparoscopische resectie bij klein HCC: in de SURF-populatie (398 patiënten, gewogen analyse) vijfjaarsoverleving 80,1% na RFA versus 85,2% na laparoscopische resectie (p=0,83), met complicaties van Clavien-Dindo graad III of hoger bij <b>4,2% versus 22,5%</b> (Masuda et al., Liver Cancer 2025). In twee Italiaanse registers (solitair HCC van 3 cm of kleiner, 1465 patiënten, gewogen analyse) was de mediane totale overleving na thermoablatie wel korter: <b>60 versus 93 maanden</b> (HR 0,607; p<0,001), bij een ablatiegroep met vaker cirrose en Child-Pugh B (Giuliante et al., JHEP Rep 2025).'),
    ('en', '(Hobeika et al., Liver Int 2026).',
     'Ablation versus laparoscopic resection for small HCC: in the SURF population (398 patients, weighted analysis) five-year overall survival 80.1% after RFA versus 85.2% after laparoscopic resection (p=0.83), with Clavien-Dindo grade III or higher complications in <b>4.2% versus 22.5%</b> (Masuda et al., Liver Cancer 2025). In two Italian registries (single HCC of 3 cm or smaller, 1465 patients, weighted analysis) median overall survival after thermoablation was shorter: <b>60 versus 93 months</b> (HR 0.607; p<0.001), with more cirrhosis and Child-Pugh B in the ablation group (Giuliante et al., JHEP Rep 2025).'),
]

BESLUITEN = {
 '10.1016/j.jhepr.2025.101420': ('opgenomen', 'Italiaanse registers (ITA.LI.CA, HE.RC.O.LE.S), IPTW, 1465 pt, solitair ≤3 cm: laparoscopische resectie langere OS dan thermoablatie (93 tegen 60 mnd, HR 0,607); belangrijke ongunstige uitkomst uit Europa, ablatiegroep vaker cirrose en Child-Pugh B; latest en resultaatregel'),
 '10.1159/000548069': ('opgenomen', 'SURF-nevenstudie (398 pt, IPTW): vijfjaars OS 80,1% RFA, 85,2% laparoscopisch, 80,1% open (p=0,83); CD III+ 4,2% tegen 22,5% en 23,2%; tegenwicht bij Giuliante en Hobeika; zelfde populatie als Takayama/Kawaguchi op de pagina, andere vraag; latest en resultaatregel'),
 '10.1097/js9.0000000000004438': ('opgenomen', 'fase III-RCT (162) RFA plus H101 tegen RFA alleen bij solitair HCC ≤3 cm: primair eindpunt negatief (3-jaars DFS 54,00% tegen 41,20%; p=0,090), OS 93,00% tegen 92,90%; negatieve RCT naast STORM; latest, geen tekstwijziging'),
 '10.1007/s00520-025-09906-8': ('afgewezen', 'buiten IR: verpleegkundige psychosociale interventie rond ablatie, geen uitkomst van de behandeling'),
 '10.3389/fonc.2025.1660569': ('afgewezen', 'prognostisch model (WATS-nomogram) na ablatie, retrospectief eencentrum; screening rct onjuist'),
 '10.3389/fmed.2025.1517819': ('gezien_archief', 'RCT (100) hoge- tegen lage-flow-zuurstof tijdens RFA onder sedatie: matige desaturatie 4% tegen 30%; ondersteunende zorg buiten de kernvraag'),
 '10.1007/s12672-025-03997-9': ('afgewezen', 'prognostische marker (GNR/GPR) na RFA of resectie, retrospectief 145 pt; screening rct onjuist'),
 '10.1186/s12885-025-13972-w': ('afgewezen', 'prognostische marker (NLR) na resectie, transplantatie of ablatie, geen behandelvraag'),
 '10.1016/j.crad.2025.107039': ('afgewezen', 'zwak bewijs: netwerkmeta 11 overwegend Chinese RCT CT/MRI- tegen echogeleide ablatie met vaag eindpunt "efficacy"; consistent met eerder gezien netwerkmeta over geleiding'),
 '10.1007/s12672-025-03008-x': ('afgewezen', 'diagnostische meta-analyse CEUS voor resttumor na RFA, geen behandelvraag'),
 '10.1016/j.jhepr.2025.101715': ('afgewezen', 'buiten kaart: AI-beslisondersteuning (LLM) voor HCC-behandelkeuze, geen ablatie-uitkomsten'),
 '10.1177/15330338241309402': ('afgewezen', 'prognostisch model (immuunkenmerken en NLR) na thermale ablatie; screening rct onjuist'),
 '10.3389/fonc.2025.1607338': ('gezien_archief', 'meta-analyse 10 RCT plus 35 cohorten resectie tegen RFA (OS-OR 1,76 voor resectie, minder complicaties na RFA), RCT en cohorten gepoold; Yang (Int J Surg 2025) en Dai (Syst Rev 2026) op de pagina scheiden RCT en cohorten beter'),
 '10.5306/wjco.v16.i5.105881': ('gezien_archief', 'sentimentanalyse plus meta-analyse van 11 studies met HR (resectie beter, HR 0,59), zonder onderscheid naar opzet; Yang en Dai op de pagina dekken dit beter'),
 '10.1016/j.clinthera.2025.05.014': ('gezien_archief', 'Thaise kosteneffectiviteitsanalyse (Markov): RFA kosteneffectief bij ≤3 cm, resectie bij 3,1 tot 5 cm; zelfde boodschap als Cucchetti (J Hepatol 2013) en JVIR 2026 op de pagina'),
 '10.1097/js9.0000000000002361': ('gezien_archief', 'prospectief multicentrisch nsPEF bij HCC op risicolocaties (192 pt): complete ablatie 91,7%, 3-jaars LTP 15,7%; techniek buiten China niet beschikbaar, overlapt met het eerder gezien pulsed-field-cohort (10.1007/s00330-026-12826-8); IRE-plaats al gedekt'),
 '10.1016/j.jhepr.2025.101336': ('afgewezen', 'epidemiologie HCC in Spanje, geen ablatie-uitkomsten'),
 '10.5306/wjco.v16.i11.112212': ('gezien_archief', 'retrospectief 257 pt, thermale ablatie tegen resectie bij solitair klein HCC zonder correctie, geen OS-verschil; SURF-RCT en gecorrigeerde studies op de pagina sterker'),
 '10.3389/fonc.2025.1623877': ('afgewezen', 'zwak bewijs: retrospectief eencentrum (55) H101 plus TAE en ablatie zonder vergelijkingsarm (screening rct onjuist)'),
 '10.1111/jgh.17025': ('gezien_archief', 'IPTW resectie (41) tegen RFA (456) bij Child-Pugh B: geen verschil OS of RFS; ondersteunt crit (goede Child-Pugh B), maar chirurgische arm te klein voor meer'),
 '10.1159/000546743': ('gezien_archief', 'PSM 5 centra (464): herresectie beter dan RFA bij intrahepatisch recidief (OS HR 0,612); ongunstig voor RFA, maar consistent met eerder besluit over de meta-analyse van 38 studies (10.3389/fonc.2025.1559491): de RCT bij laat recidief (Zhang, Radiology 2025) op de pagina is sterker bewijs; tegenstrijdig met 10.1186/s12885-025-13660-9'),
 '10.1016/j.gassur.2025.101978': ('afgewezen', 'buiten kaart: adjuvante TACE na resectie (hoort bij hcc-tace), geen ablatie'),
 '10.1007/s00330-025-12135-6': ('gezien_archief', 'ablatie bij gerecompenseerde tegen gecompenseerde hepatitis B-cirrose (73 paren na PSM): geen verschil in majeure complicaties of overleving; kleine subgroep, raakt de kaarttekst niet'),
 '10.1186/s12885-025-13660-9': ('gezien_archief', 'PSM/IPTW multicentrisch (473): thermale ablatie gelijk aan herresectie bij recidief (LTP, RFS, PRS); tegenstrijdig met 10.1159/000546743; de RCT bij laat recidief (Zhang, Radiology 2025) op de pagina is sterker bewijs'),
 '10.1016/j.acra.2025.02.012': ('afgewezen', 'zwak bewijs: eencentrum, TACE plus ablatie (74) tegen resectie (300) bij HCC ≥5 cm, buiten indicatie pagina; abstract onvolledig'),
 '10.1007/s12029-025-01256-2': ('gezien_archief', 'systematische review van 10 economische evaluaties RFA; kostenboodschap staat al op de pagina via Cucchetti en JVIR 2026'),
 '10.21037/tcr-2024-2550': ('gezien_archief', 'SEER-competing-risk (600 paren): resectie beter; SEER mist leverfunctie, zelfde registersignaal als Lin (EJSO 2026) en eerder gezien SEER-studies'),
 '10.1177/17588359241306648': ('gezien_archief', 'resectie tegen thermale ablatie na TACE-downstaging (12 centra, 185 paren): geen OS-verschil; buiten indicatie (voorbij Milaan) en overlappend cohort met 10.1177/17588359251316665 en 10.1097/js9.0000000000004486 (zelfde consortium, 2008 tot 2022) met tegenstrijdige conclusies'),
 '10.1186/s13244-025-02080-9': ('gezien_archief', 'RFA bij lokaal recidief tegen nieuw intrahepatisch recidief (109 paren): OS gelijk, PFS slechter bij LTP; prognostische vraag, raakt de kaarttekst niet'),
 '10.1111/hepr.70070': ('afgewezen', 'tijdtrend overleving HCC in Japan, geen ablatievergelijking'),
 '10.1177/17588359251316665': ('gezien_archief', 'resectie tegen MWA na TACE-conversie (15 centra, 542 paren): OS beter na resectie (HR 1,83); buiten indicatie (voorbij Milaan), overlappend consortiumcohort met tegenstrijdige conclusies (zie 10.1177/17588359241306648)'),
 '10.3390/cancers17111794': ('afgewezen', 'buiten indicatie: levervene-invasie, resectie en ablatie samen (42 pt)'),
 '10.1097/js9.0000000000004486': ('gezien_archief', 'resectie tegen MWA na conversie (15 centra, 421 paren): OS langer na resectie, RFS gelijk; abstract deels afgekapt, buiten indicatie (voorbij Milaan), overlappend consortiumcohort (zie 10.1177/17588359241306648)'),
 '10.1016/j.jhepr.2025.101430': ('gezien_archief', 'prospectief (248 pt) tumor- en leverbiopsie tijdens RFA: bloeding 1,9%, diagnostisch 66%, 3% CCA of cHCC-CCA; nuttig voor de praktijk, verandert het bewijsbeeld voor ablatie niet'),
 '10.4251/wjgo.v17.i1.99834': ('afgewezen', 'editoriaal over HAIC bij gevorderd HCC, buiten kaart'),
 '10.3389/ti.2025.15298': ('afgewezen', 'buiten kaart: incidenteel cHCC-CCA na levertransplantatie'),
 '10.3348/kjr.2025.0049': ('gezien_archief', 'MWA tegen resectie bij ouderen met solitair HCC ≤3 cm (80 paren): OS gelijk, meer LTP (HR 2,96), minder complicaties en kortere opname na MWA; zelfde richting als Qi (EJSO 2026) op de pagina, kleine groep'),
 '10.1016/j.hpb.2025.01.003': ('afgewezen', 'zwak bewijs: eencentrum RFA, MWA en HIFU, alleen p-waarden; HIFU niet gangbaar'),
 '10.3389/fonc.2025.1687044': ('afgewezen', 'zwak bewijs: meta-analyse 7 RCT met vaag omschreven strategie (beeldvorming plus biomarkers bij CEUS-geleide MWA)'),
 '10.2147/jhc.s534039': ('gezien_archief', 'retrospectief PSM (93 paren) TACE plus RFA tegen RFA binnen Milaan: betere LPFS, OS gelijk; gerandomiseerd bewijs (Peng, JCO 2013) staat op de pagina'),
}

POP_BESTAAND = {
    # bestaande publicaties op de pagina (automatische of ontbrekende populatie)
    'doi.org/10.1016/j.jvir.2026.108867': {'gmax': 3.0, 'nmax': 1, 'bewijs': ['comparing liver resection, percutaneous thermal ablation (TA), and radiation segmentectomy (RS) for solitary hepatocellular carcinoma (HCC) ≤3 cm with curative intent'], 'door': DOOR},
    'doi.org/10.1111/1754-9485.70191': {'geen': True, 'door': DOOR},
}


def main():
    titels = {}
    for it in json.load(open('data/archief/screening/2025.json'))['items']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')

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

    for taal, anker, regel in NIEUWE_REGELS:
        lst = c[taal]['results']
        if regel in lst:
            continue
        for i, x in enumerate(lst):
            if anker in x:
                lst.insert(i + 1, regel)
                break
        else:
            sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
        wijz.append(f'results/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for k, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(k, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
