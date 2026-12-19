#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 5 (run 2): kaart cca-ablatie, alle open niveau-A-items (2024 tot en met 2011).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# of data/bronnen/abstracts.json (geen volledige tekst in de repo voor deze items).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'cca-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='core', doi='10.1016/j.eclinm.2023.102336', sk=202401, auteur='Pang et al.',
         titel='Microwave ablation versus liver resection for primary intrahepatic cholangiocarcinoma within Milan criteria: a long-term multicenter cohort study',
         venue='EClinicalMedicine · 2024', score={'d': 'retro', 'n': 944, 'mc': 1, 'cmp': 1, 't': 'C'},
         vs=['ablatie', 'chirurgie'], vs_reden='microgolfablatie tegenover leverresectie, propensity score matching',
         pop={'gmax': 5.0, 'nmax': 3, 'bewijs': ['Patients who underwent curative-intent microwave ablation (MWA) or liver resection (LR) for tumors within Milan criteria were included.'], 'door': DOOR},
         nl='<b>Opzet:</b> multicentrisch cohort uit tien tertiaire ziekenhuizen (2009 tot 2022) bij primair intrahepatisch cholangiocarcinoom binnen de Milaan-criteria: 221 patiënten kregen microgolfablatie (MWA) en 723 leverresectie, vergeleken na propensity score matching (203 tegen 588), met een mediane follow-up van 4,7 jaar. '
            '<b>Resultaten:</b> de totale overleving was gelijk, met een 5-jaarsoverleving van 44,8% na MWA tegen 40,4% na resectie (HR 0,96; 95% BI 0,71-1,29). '
            'De 5-jaars ziektevrije overleving na MWA steeg van 17,1% (2009 tot 2016) naar 37,3% (2017 tot 2022), vergelijkbaar met 40,8% na resectie (p=0,129), terwijl het aandeel ablatiemarges van ten minste 5 mm steeg van 25% naar 61%. '
            'De marge verklaarde 34,5% van het verschil in ziektevrije overleving; bij marges van ten minste 5 mm aan beide kanten was die gelijk (HR 0,83; 95% BI 0,52-1,32). '
            '<b>Kanttekening:</b> niet gerandomiseerd en uit expertcentra, dus restselectie is niet uit te sluiten; de gelijke ziektevrije overleving geldt alleen voor het recente tijdvak en bij een marge van ten minste 5 mm. Zelfde tien-ziekenhuizencohort als Pang et al. (Radiology 2026), daar bij recidief.',
         en='<b>Design:</b> multicentre cohort from ten tertiary hospitals (2009 to 2022) of primary intrahepatic cholangiocarcinoma within the Milan criteria: 221 patients underwent microwave ablation (MWA) and 723 liver resection, compared after propensity score matching (203 versus 588), with a median follow-up of 4.7 years. '
            '<b>Results:</b> overall survival was equal, with 5-year survival of 44.8% after MWA versus 40.4% after resection (HR 0.96; 95% CI 0.71-1.29). '
            'Five-year disease-free survival after MWA rose from 17.1% (2009 to 2016) to 37.3% (2017 to 2022), comparable to 40.8% after resection (p=0.129), while the share of ablation margins of at least 5 mm rose from 25% to 61%. '
            'The margin explained 34.5% of the difference in disease-free survival; with margins of at least 5 mm on both sides it was equal (HR 0.83; 95% CI 0.52-1.32). '
            '<b>Caveat:</b> not randomised and from expert centres, so residual selection cannot be excluded; equal disease-free survival applies only to the recent period and with a margin of at least 5 mm. Same ten-hospital cohort as Pang et al. (Radiology 2026), there in recurrence.'),
    dict(lijst='latest', doi='10.1080/17474124.2022.2021067', sk=202112, auteur='Yan et al.',
         titel='Addition of thermal ablation to systemic chemotherapy for the treatment of unresectable intrahepatic cholangiocarcinoma: a propensity score matching analysis',
         venue='Expert Review of Gastroenterology & Hepatology · 2021', score={'d': 'retro', 'n': 189, 'cmp': 1, 't': 'C'},
         vs=['ablatie+systemisch', 'systemisch'], vs_reden='thermale ablatie toegevoegd aan chemotherapie tegenover chemotherapie alleen',
         pop={'geen': True, 'door': DOOR},
         nl='<b>Opzet:</b> retrospectieve studie bij 189 patiënten met niet-resectabel intrahepatisch cholangiocarcinoom: 55 kregen thermale ablatie plus chemotherapie en 134 chemotherapie alleen als eerste behandeling, vergeleken na 1:1 propensity score matching. '
            '<b>Resultaten:</b> de mediane overleving was 16,3 tegen 6,1 maanden en na matching 15,2 tegen 8,0 maanden (p=0,009); de behandeling was in multivariabele analyse een onafhankelijke factor voor overleving. '
            '<b>Kanttekening:</b> wie voor ablatie in aanmerking kwam had vermoedelijk minder tumorlast, en matching corrigeert alleen voor gemeten factoren; het aantal gematchte paren en de chemotherapieschema\'s staan niet in het abstract. Het verschil kan dus deels selectie zijn.',
         en='<b>Design:</b> retrospective study of 189 patients with unresectable intrahepatic cholangiocarcinoma: 55 received thermal ablation plus chemotherapy and 134 chemotherapy alone as initial treatment, compared after 1:1 propensity score matching. '
            '<b>Results:</b> median overall survival was 16.3 versus 6.1 months and after matching 15.2 versus 8.0 months (p=0.009); treatment was an independent factor for survival in multivariable analysis. '
            '<b>Caveat:</b> patients eligible for ablation probably had less tumour burden, and matching adjusts only for measured factors; the number of matched pairs and the chemotherapy regimens are not given in the abstract. Part of the difference may therefore be selection.'),
]

# ---------------------------------------------------------------- tekstwijzigingen
# 1. vgl_sam 'ablatie|chirurgie' (nieuw): de vier vergelijkende studies van de kaart samen, beide richtingen.
VGL_SAM = {
    'nl': ('Gerandomiseerde vergelijkingen ontbreken; de gecorrigeerde cohorten geven een tegenstrijdig beeld. '
           'In het grootste gematchte cohort (944 patiënten, tien ziekenhuizen, binnen de Milaan-criteria) was de <span class="irplus">5-jaarsoverleving na microgolfablatie gelijk aan die na resectie (44,8% tegen 40,4%; HR 0,96)</span>, en de ziektevrije overleving bij een ablatiemarge van ten minste 5 mm (Pang et al., EClinicalMedicine 2024). '
           'Bij recidief na resectie was de overleving na microgolfablatie vergelijkbaar met herhaalde resectie (HR 0,89), met <span class="irplus">minder complicaties boven Clavien-Dindo graad II (5,5% tegen 31,3%) en een kortere opname</span> (Pang et al., Radiology 2026). '
           'Daartegenover gaf resectie in de Amerikaanse SEER-database, na weging, een betere 5-jaarsoverleving dan RFA (61,5% tegen 23,9%) (Xiang et al., Front Oncol 2020). '
           'In de NCDB bij tumoren kleiner dan 3 cm was het verschil in mediane overleving niet significant (50,5 tegen 39,5 maanden; p=0,14) (Masoud et al., Ann Surg Oncol 2023). '
           'Registers missen marge en techniek; in beide richtingen kan selectie meespelen.'),
    'en': ('Randomised comparisons are lacking; the adjusted cohorts give a conflicting picture. '
           'In the largest matched cohort (944 patients, ten hospitals, within the Milan criteria) <span class="irplus">5-year survival after microwave ablation equalled that after resection (44.8% versus 40.4%; HR 0.96)</span>, as did disease-free survival with an ablation margin of at least 5 mm (Pang et al., EClinicalMedicine 2024). '
           'For recurrence after resection, survival after microwave ablation was comparable to repeat resection (HR 0.89), with <span class="irplus">fewer complications above Clavien-Dindo grade II (5.5% versus 31.3%) and a shorter hospital stay</span> (Pang et al., Radiology 2026). '
           'In contrast, in the US SEER database resection gave better 5-year survival than RFA after weighting (61.5% versus 23.9%) (Xiang et al., Front Oncol 2020). '
           'In the NCDB, for tumours smaller than 3 cm, the difference in median survival was not significant (50.5 versus 39.5 months; p=0.14) (Masoud et al., Ann Surg Oncol 2023). '
           'Registries lack margin and technique data; selection may play a role in both directions.'),
}

# 2. lim: de marge kwantificeren
LIM = {
    'nl': ('iCCA groeit vaak infiltratief, wat een adequate ablatiemarge lastig maakt.',
           'iCCA groeit vaak infiltratief, wat een adequate ablatiemarge lastig maakt; in een gematcht cohort verklaarde de marge 34,5% van het verschil in ziektevrije overleving met resectie, en bij een marge van ten minste 5 mm verdween dat verschil (Pang et al., EClinicalMedicine 2024).'),
    'en': ('iCCA often grows infiltratively, making an adequate ablation margin difficult.',
           'iCCA often grows infiltratively, making an adequate ablation margin difficult; in a matched cohort the margin explained 34.5% of the difference in disease-free survival with resection, and with a margin of at least 5 mm that difference disappeared (Pang et al., EClinicalMedicine 2024).'),
}

# ---------------------------------------------------------------- gezien.json: (doi, pmid, kaart, besluit, reden)
BESLUITEN = [
    ('10.1016/j.eclinm.2023.102336', '38261915', KAART, 'opgenomen',
     'grootste gecorrigeerde vergelijking MWA tegen resectie bij primair iCCA binnen Milaan (944, PSM 203 tegen 588, mediane follow-up 4,7 jaar): 5-jaars OS 44,8% tegen 40,4% (HR 0,96), DFS gelijk bij marge van ten minste 5 mm; zelfde tien-ziekenhuizencohort als Pang et al. (Radiology 2026, recidief, andere patiënten); core, lim en vgl_sam'),
    ('10.1080/17474124.2022.2021067', '34937481', KAART, 'opgenomen',
     'enige gecorrigeerde vergelijking ablatie plus chemotherapie tegen chemotherapie alleen bij niet-resectabel iCCA (189, PSM): mediane OS 15,2 tegen 8,0 maanden (p=0,009); retrospectief met waarschijnlijke selectie op tumorlast, vermeld; onderbouwt de zin over ablatie naast systemische therapie; latest'),
    ('10.2478/raon-2023-0059', '38038416', KAART, 'gezien_archief',
     'meta-analyse van tien retrospectieve cohorten (3791) locoregionale plus systemische therapie tegen systemisch alleen: HR OS 0,51; ablatie, arteriële therapie en radiotherapie samen, ablatie niet apart; p-waarde in het abstract onleesbaar; ablatie-specifiek staat Yan et al. (Expert Rev Gastroenterol Hepatol 2021) nu op de kaart'),
    ('10.3390/cancers15174217', '37686493', KAART, 'gezien_archief',
     'narratieve review zonder eigen getallen (opzet ten onrechte als rct gescreend); de kaart heeft al een overzichtsartikel (Hepatoma Research 2023)'),
    ('10.1007/s00330-021-08216-x', '34347159', KAART, 'gezien_archief',
     'dubbel: staat al in core (Kim et al., Eur Radiol 2022, pubmed 34347159) en draagt bl en pos'),
    ('10.1016/j.jvir.2021.09.012', '34600129', KAART, 'afgewezen',
     'buiten kaart: cryoablatie of IRE met en zonder allogene gamma-delta-T-cellen; de vraag is de celtherapie, iCCA-armen 15 en 14 patiënten, geen verschil in OS (p=0,546)'),
    ('10.1016/j.crad.2021.10.013', '34789395', KAART, 'afgewezen',
     'zwak bewijs: 15 iCCA-patiënten, overwegend TACE en enkele ablaties door elkaar, vergeleken met HCC; geen uitspraak over ablatie bij iCCA mogelijk'),
    ('10.1038/s41598-020-58383-y', '32005871', KAART, 'gezien_archief',
     'retrospectief eencentrisch (opzet ten onrechte als prospectief gescreend): stereotactische RFA van tumoren van 8 cm of groter (34 patiënten, gemengd HCC, iCCA en metastasen); aantal iCCA-patiënten niet in het abstract, dus 5-jaars OS 70% bij iCCA niet te wegen; buiten de kleine iCCA van de kaart'),
    ('10.1016/j.jceh.2019.08.001', '31889756', KAART, 'gezien_archief',
     'oudere meta-analyse (10 studies, 206 patiënten, 70,4% recidief): 1-, 3- en 5-jaars OS 76%, 33% en 16%; achterhaald door Kim et al. (Eur Radiol 2022, 20 studies, 917) in core'),
    ('10.1002/jso.25736', '31614000', KAART, 'gezien_archief',
     'NCDB 2004 tot 2013, PSM RFA tegen chemoradiotherapie bij stadium I/II iCCA tot 5 cm (84 tegen 84): 5-jaars OS 17,6% tegen 3,8%, winst alleen in stadium I; zelfde database met nieuwere periode en resectie-arm in Masoud et al. (Ann Surg Oncol 2023) op de kaart; chemoradiotherapie is geen moderne SBRT'),
    ('10.1016/j.jvir.2015.02.024', '25899049', KAART, 'gezien_archief',
     'oudere RFA-meta-analyse (7 studies, 84 patiënten): 1-, 3- en 5-jaars OS 82%, 47% en 24%; achterhaald door Kim et al. (Eur Radiol 2022) in core'),
    ('10.1002/jhbp.960', '33829657', 'cca-biliair', 'gezien_archief',
     'kaart gecorrigeerd: endoscopische endobiliaire RFA, hoort bij cca-biliair. Twee centra, PSM 1:4 (883; 124 RFA): OS 9,5 tegen 6,1 maanden, winst alleen bij niet-gemetastaseerd CCA; voegt niets toe aan Ramai et al. (Endoscopy 2024, meta-analyse van RCT\'s) en Gut 2023 op cca-biliair'),
    ('10.1007/s10620-014-3264-6', '25033929', 'cca-biliair', 'gezien_archief',
     'kaart gecorrigeerd: endoscopische RFA plus metalen stent, hoort bij cca-biliair; geen RCT maar retrospectief gematcht (64, CCA en pancreascarcinoom): HR overleving 0,29; achterhaald door de RCT\'s en meta-analyses op cca-biliair'),
    ('10.1039/c3pp25425a', '23558738', 'cca-biliair', 'afgewezen',
     'buiten IR en zwak bewijs: endoscopische fotodynamische therapie met temoporfine bij hilair CCA, fase II eerste stap (10 analyseerbaar)'),
    ('10.1111/j.1365-2036.2011.04851.x', '21933219', None, 'afgewezen',
     'buiten IR: narratieve review uit 2011 over chirurgische, neoadjuvante en adjuvante behandeling van galwegcarcinoom, geen eigen getallen (opzet ten onrechte als rct gescreend)'),
]

# ---------------------------------------------------------------- populatie bestaande publicaties op de kaart
POP_BESTAAND = {
    'pubmed.ncbi.nlm.nih.gov/34347159': {'geen': True, 'bewijs': ['studies reporting outcomes in patients with ICC treated with thermal ablation']},
    'doi.org/10.3389/fonc.2020.540662': {'gmax': 5.0, 'bewijs': ['Patients with small (≤5 cm) and early-stage ICC were screened from the Surveillance, Epidemiology, and End Results (SEER) database.']},
    'doi.org/10.1245/s10434-023-13872-y': {'gmax': 3.0, 'bewijs': ['Patients with clinical stage I-III ICC < 3 cm diagnosed 2010-2018 who underwent resection, ablation, or RT were identified']},
    'doi.org/10.1148/radiol.243254': {'gmax': 5.0, 'nmax': 3, 'bewijs': ['participants from 10 hospitals who underwent curative-intent MWA or rLR for recurrent iCCA within Milan-equivalent criteria were identified']},
    'doi.org/10.21037/qims-24-607': {'geen': True, 'bewijs': ['studies reporting the outcomes of MWA for ICC']},
    'pubmed.ncbi.nlm.nih.gov/29869103': {'gmed': 1.8, 'bewijs': ['20 patients (9 males, 11 females; mean age 62.5 ± 15.8 years) with 50 ICCs (mean size 1.8 ± 1.3 cm)']},
    'pubmed.ncbi.nlm.nih.gov/32396398': {'geen': True, 'bewijs': ['all consecutive patients treated with RFA for unresectable ICC']},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(2011, 2027):
        try:
            items = json.load(open(f'data/archief/screening/{j}.json'))['items']
        except FileNotFoundError:
            continue
        for it in items:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, (it.get('titel') or '').rstrip('.'))
    return t


def vervang_eenmaal(lst, oud, nieuw, wat):
    if nieuw in lst:
        return False
    idx = [i for i, x in enumerate(lst) if x == oud]
    if len(idx) != 1:
        sys.exit(f'ANKER NIET EENDUIDIG: {wat}: {oud[:70]}')
    lst[idx[0]] = nieuw
    return True


def main():
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        key = norm(url)
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if key not in bestaand:
            for taal in ('nl', 'en'):
                c[taal][p['lijst']].append([p['titel'], p['venue'], url, p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append(f"pub {p['lijst']} {p['doi']}")

    for taal in ('nl', 'en'):
        vs = c[taal].setdefault('vgl_sam', {})
        if vs.get('ablatie|chirurgie') != VGL_SAM[taal]:
            vs['ablatie|chirurgie'] = VGL_SAM[taal]
            wijz.append(f'vgl_sam ablatie|chirurgie/{taal}')
        if vervang_eenmaal(c[taal]['lim'], LIM[taal][0], LIM[taal][1], f'lim/{taal}'):
            wijz.append(f'lim/{taal}')

    for taal in ('nl', 'en'):
        assert len(c['nl']['core']) == len(c[taal]['core']) and len(c['nl']['latest']) == len(c[taal]['latest'])

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # vergelijkingen
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vs_reden'], 'door': 'handmatig ' + DATUM})
    json.dump(vc, open('pipeline/vergelijkingen-correcties.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    titels = titels_ophalen()
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, pmid, kaart, besluit, reden in BESLUITEN:
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'pmid': pmid, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': kaart,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
