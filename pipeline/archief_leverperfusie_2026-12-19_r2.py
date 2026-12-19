#!/usr/bin/env python3
# Archiefronde 2026-12-19 (run 2), kaart leverperfusie (werker 4). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle 13 open niveau-A-items van de kaart beoordeeld (2024 tot 1998); items die bij een andere kaart horen zijn tegen
# die kaart beoordeeld (kaart-id in gezien.json). Getallen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
import json, re, sys, glob

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'leverperfusie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(kaart=KAART, lijst='latest',
         titel='Management of isolated nonresectable liver metastases in colorectal cancer patients: a case-control study of isolated hepatic perfusion with melphalan versus systemic chemotherapy',
         tijdschrift='Annals of Oncology', jaar=2010, doi='10.1093/annonc/mdp589', sk=201001, auteur='van Iersel et al.',
         score={'d': 'retro', 'n': 210, 'cmp': 1, 't': 'A'},
         nl='<b>Opzet:</b> case-control-vergelijking bij colorectale kanker met alleen niet-resectabele levermetastasen: 99 patiënten met chirurgische geïsoleerde leverperfusie met melfalan tegenover een controlegroep van 111 patiënten met alleen levermetastasen uit de gerandomiseerde fase 3-trial CAIRO (capecitabine, irinotecan, oxaliplatine). De groepen waren vergelijkbaar behalve in leeftijd; mediane follow-up 78,1 tegen 54,7 maanden. <b>Resultaten:</b> mediane totale overleving 25,0 maanden (95% BI 19,4-30,6) na leverperfusie tegen 21,7 maanden (95% BI 19,6-23,8) na systemische behandeling, zonder significant verschil (p=0,29); behandelingsgerelateerde sterfte 6% tegen 2% (p=0,11). <b>Betekenis:</b> een negatieve vergelijkende studie buiten uveamelanoom: geen overlevingswinst bij een hogere behandelingssterfte, en de auteurs raden de behandeling buiten studieverband af. Niet gerandomiseerd, met een leeftijdsverschil tussen de groepen, een controlegroep uit een trialpopulatie en chemotherapie uit een eerder tijdperk.',
         en='<b>Design:</b> case-control comparison in colorectal cancer with isolated non-resectable liver metastases: 99 patients treated with surgical isolated hepatic perfusion with melphalan versus a control group of 111 patients with liver-only metastases from the randomised phase 3 CAIRO trial (capecitabine, irinotecan, oxaliplatin). Groups were comparable except for age; median follow-up 78.1 versus 54.7 months. <b>Results:</b> median overall survival 25.0 months (95% CI 19.4-30.6) after hepatic perfusion versus 21.7 months (95% CI 19.6-23.8) after systemic treatment, with no significant difference (p=0.29); treatment-related mortality 6% versus 2% (p=0.11). <b>Meaning:</b> a negative comparative study outside uveal melanoma: no survival benefit with higher treatment mortality, and the authors advise against the treatment outside clinical studies. Not randomised, with an age difference between the groups, a control group drawn from a trial population and chemotherapy from an earlier era.',
         pop={'geen': True, 'bewijs': ['Colorectal cancer patients with isolated liver metastases, who underwent IHP, were included in this study.'], 'door': DOOR}),
]

# tekstwijzigingen: zin toevoegen aan een lim-regel (kaart, taal, veld, begin van de regel, toe te voegen tekst)
AANVULLEN = [
    (KAART, 'nl', 'lim', 'Buiten uveamelanoom is de onderbouwing dun tot afwezig.',
     ' Ook de chirurgische variant gaf bij colorectale levermetastasen in een niet-gerandomiseerde vergelijking met systemische chemotherapie uit de CAIRO-trial (99 tegen 111 patiënten) geen overlevingswinst: mediaan 25,0 tegen 21,7 maanden (p=0,29), bij 6% tegen 2% behandelingsgerelateerde sterfte (van Iersel et al., Ann Oncol 2010).'),
    (KAART, 'en', 'lim', 'Outside uveal melanoma the evidence is thin to absent.',
     ' The surgical variant likewise showed no survival benefit in colorectal liver metastases in a non-randomised comparison with systemic chemotherapy from the CAIRO trial (99 versus 111 patients): median 25.0 versus 21.7 months (p=0.29), with 6% versus 2% treatment-related mortality (van Iersel et al., Ann Oncol 2010).'),
]

# gezien.json: (doi of None, pmid, kaart, besluit, reden)
BESLUITEN = [
 ('10.3389/fonc.2024.1500496', '39777346', 'haic-hcc', 'gezien_archief', 'hoort bij haic-hcc, niet bij leverperfusie: meta-analyse van 8 overwegend Chinese cohortstudies (1073 patienten) HAIC met lenvatinib en PD-1-remmer tegen gemengde vergelijkingsarmen, niet gerandomiseerd; screening als vergelijkende meta-analyse klopt maar het gepoolde bewijs is cohortbewijs; de RCTs op haic-hcc (JCO 2022, JAMA Oncol 2019) geven het sterkere bewijs'),
 ('10.1016/j.ejrad.2015.09.009', '26428842', 'hcc-tace', 'afgewezen', 'buiten kaart leverperfusie (perfusie-CT als beeldvorming, geen leverperfusiebehandeling); voor hcc-tace zwak bewijs: 45 patienten, responsbeeldvorming na DEB-TACE zonder klinische uitkomst'),
 ('10.1016/j.dld.2014.06.002', '25023006', 'hcc-tace', 'afgewezen', 'buiten kaart leverperfusie (perfusie-CT als beeldvorming); voor hcc-tace zwak bewijs: 27 patienten, perfusieparameters zonder klinische uitkomst'),
 ('10.1093/annonc/mdp589', '20110289', KAART, 'opgenomen', 'case-control IHP met melfalan (99) tegen CAIRO-subgroep systemische chemotherapie (111) bij colorectale levermetastasen: mediane OS 25,0 tegen 21,7 maanden (p=0,29), behandelingssterfte 6% tegen 2%; screening als rct onjuist (niet gerandomiseerd); belangrijke negatieve uitkomst buiten uveamelanoom, latest en lim aangevuld'),
 ('10.3748/wjg.v16.i47.5993', '21157976', 'hcc-tace', 'afgewezen', 'buiten kaart leverperfusie (perfusie-CT als beeldvorming); voor hcc-tace zwak bewijs: 32 patienten, detectie van resttumor zonder referentiestandaard of klinische uitkomst'),
 ('10.1007/s11604-008-0312-1', '19412682', None, 'afgewezen', 'buiten IR: methodologische vergelijking van perfusie-CT-modellen, geen behandeling'),
 ('10.1097/rct.0b013e318161dc58', '19204443', None, 'afgewezen', 'buiten IR: perfusie-CT bij vroeg HCC (diagnostiek), geen behandeling; zelfde groep als 18572129'),
 ('10.1016/j.acra.2008.02.005', '18572129', None, 'afgewezen', 'buiten IR: perfusie-CT bij HCC (diagnostiek), geen behandeling'),
 ('10.1245/aso.2004.05.013', '15150068', 'crc-ablatie', 'afgewezen', 'buiten kaart leverperfusie (laparoscopische HAI-pomp); voor crc-ablatie zwak bewijs: technische serie van 38 patienten, 68% gecombineerd met laparoscopische RFA of resectie, geen vergelijking, mediane follow-up 11 maanden'),
 ('10.1259/bjr.75.889.750017', '11806953', None, 'afgewezen', 'buiten IR: hemodynamische beeldvorming (CT- en Doppler-perfusie) voor detectie van levermetastasen, geen behandeling'),
 ('10.1067/msy.2001.110365', '11174711', KAART, 'gezien_archief', 'historische single-center NCI-serie IHP met melfalan (met of zonder TNF, gevolgd door HAI) bij 51 patienten met colorectale levermetastasen: partiele respons 76%, mediane overleving 16 en 27 maanden, 1 perioperatief overlijden; eenarmig, overlapt met het NCI-cohort van Libutti 2000; van Iersel et al. (Ann Oncol 2010) laat met een vergelijkingsarm beter zien dat respons niet tot overlevingswinst leidt'),
 ('10.1016/s1072-7515(00)00733-x', '11085732', KAART, 'gezien_archief', 'techniekbeschrijving hypertherme IHP met TNF en melfalan (NCI, 50 patienten, gemengde histologie): geen lek bij 48 van 50, behandelingssterfte 4%, tumorregressie 75%; zelfde centrum en deels zelfde cohort als Bartlett 2001; voegt aan de kaart (percutane route, uveamelanoom) niets toe'),
 ('10.1046/j.1365-2168.1998.00975.x', '9876080', None, 'afgewezen', 'buiten IR: hepatische perfusie-index (scintigrafie) als prognostische marker bij colorectale kanker, geen behandeling'),
]


def main():
    titels = {}
    for f in sorted(glob.glob('data/archief/screening/*.json')) + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'):
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
            if it.get('pmid'):
                titels.setdefault('pmid:' + str(it['pmid']), it['titel'].rstrip('.'))

    d = json.load(open('content.json'))
    wijz = []
    for p in PUBS:
        c = d['cards'][p['kaart']]
        url = 'https://doi.org/' + p['doi']
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(url) in bestaand or any(r[0].lower() == p['titel'].lower() for k in ('core', 'latest') for r in c['nl'][k]):
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append(p['kaart'] + ' pub ' + p['doi'])

    for kaart, taal, veld, begin, extra in AANVULLEN:
        lst = d['cards'][kaart][taal][veld]
        idx = [i for i, x in enumerate(lst) if isinstance(x, str) and x.startswith(begin)]
        if not idx:
            sys.exit(f'ANKER NIET GEVONDEN: {kaart}/{veld}/{taal}: {begin[:60]}')
        i = idx[0]
        if extra.strip() in lst[i]:
            continue
        lst[i] = lst[i].rstrip() + extra
        wijz.append(f'{kaart}/{veld}/{taal}')

    for s in [x for p in PUBS for x in (p['nl'], p['en'])] + [a[4] for a in AANVULLEN]:
        if '\u2013' in s or '\u2014' in s:
            sys.exit('em- of en-dash in nieuwe tekst')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    n = 0
    for doi, pmid, kaart, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        rec['pmid'] = pmid
        rec.update({'titel': titels.get((doi or '').lower()) or titels.get('pmid:' + pmid, ''), 'datum': DATUM, 'kaart': kaart,
                    'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); n += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    # bestaande publicatie op de kaart zonder correctie, nagekeken in data/bronnen/abstracts.json: geen groottecriterium
    pc['pubs'].setdefault('doi.org/10.1016/j.ejca.2026.116893', {
        'geen': True,
        'bewijs': ['Studies evaluating PHP in patients with mUM and BAC cohorts derived from randomized trials of PHP or isolated hepatic perfusion were included.'],
        'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw vastgelegd:', n)
    from collections import Counter
    print(Counter(b[3] for b in BESLUITEN))


if __name__ == '__main__':
    main()
