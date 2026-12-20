#!/usr/bin/env python3
# Archiefronde 2026-12-20 (werker 3), kaarten vertebroplastiek (alle 28 open niveau-A-items, 2009 tot 1997)
# en bc-lever (alle 3 open niveau-A-items, 2012 tot 2004).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
#
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json; voor geen van deze
# items is volledige tekst beschikbaar in data/archief/volledig/.
#
# Dubbele cohorten en dubbele records:
# - Pflugmacher et al. (Acta Radiol 2007, 31 patiënten, 1 jaar) en (Eur Spine J 2008, 65 patiënten, 2 jaar):
#   zelfde centrum en opzet, overlappend cohort.
# - Georgy (Pain Physician 2007) staat twee keer in het overzicht (PMID-record en DOI-record via de sneeuwbal).
# - Shindle et al. (J Bone Joint Surg Am 2006) staat twee keer (twee DOI's van hetzelfde artikel).
# - Yang et al. (Acta Radiol 2009) en 10.1089/cbr.2012.1204 (al afgewezen) komen uit dezelfde groep; andere
#   vraagstelling (vertebroplastiek plus 125I tegen radiotherapie), dus geen dubbel cohort.
import json, re, sys
from collections import Counter

DATUM = '2026-12-20'
KAART = 'vertebroplastiek'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


KOBAYASHI_URL = 'https://doi.org/10.1093/annonc/mdp242'
YANG_URL = 'https://doi.org/10.3109/02841850903229133'

PUBS = [
    dict(lijst='latest', url=KOBAYASHI_URL,
         titel='Phase I/II clinical study of percutaneous vertebroplasty (PVP) as palliation for painful malignant vertebral compression fractures (PMVCF): JIVROSG-0202',
         tijdschrift='Annals of Oncology', jaar=2009, sk=200901, auteur='Kobayashi et al.',
         score={'d': 'prosp', 'n': 33, 'cmp': 0, 't': 'A'},
         nl='<b>Opzet:</b> prospectieve fase 1/2-studie van de Japanse onderzoeksgroep JIVROSG naar percutane vertebroplastiek bij pijnlijke maligne wervelinzakkingen, 33 patiënten (42 wervels). Veiligheid volgens de NCI-CTC (versie 2), werkzaamheid op de VAS 1 week na de ingreep. <b>Resultaten:</b> de ingreep slaagde bij alle 33 patiënten; geen bijwerkingen boven graad 2. Na 30 dagen waren twee patiënten overleden aan progressie van de grondziekte. Respons na 1 week <b>70%</b> (95% BI 54% tot 83%; 61% sterk en 9% matig effectief), oplopend tot 83% in week 4; mediane tijd tot respons 1 dag; mediane pijnverlichte overleving 73 dagen. <b>Betekenis:</b> een van de weinige prospectieve studies bij kanker met vooraf vastgelegde eindpunten; eenarmig en klein, maar het laat zien dat de pijnverlichting vrijwel direct intreedt.',
         en='<b>Design:</b> prospective phase 1/2 study of the Japanese JIVROSG group of percutaneous vertebroplasty for painful malignant vertebral compression fractures, 33 patients (42 vertebrae). Safety by NCI-CTC (version 2), efficacy by VAS 1 week after the procedure. <b>Results:</b> the procedure was completed in all 33 patients; no adverse events above grade 2. At 30 days two patients had died of progression of the primary disease. Response at 1 week <b>70%</b> (95% CI 54% to 83%; 61% significantly and 9% moderately effective), rising to 83% at week 4; median time to response 1 day; median pain-mitigated survival 73 days. <b>Meaning:</b> one of few prospective studies in cancer with predefined endpoints; single-arm and small, but it shows that pain relief starts almost immediately.',
         pop={'geen': True, 'bewijs': ['Procedures were completed in all 33 patients (42 vertebrae).'], 'door': DOOR}),
    dict(lijst='latest', url=YANG_URL,
         titel='Treatment of metastatic spinal tumors by percutaneous vertebroplasty versus percutaneous vertebroplasty combined with interstitial implantation of 125I seeds',
         tijdschrift='Acta Radiologica', jaar=2009, sk=200901, auteur='Yang et al.',
         score={'d': 'rct', 'n': 80, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde studie bij 80 patiënten met wervelmetastasen: vertebroplastiek alleen (40) tegenover vertebroplastiek met interstitiële implantatie van 125I-zaadjes (40), onder DSA-geleide en lokale verdoving; blindering wordt in het abstract niet vermeld. <b>Resultaten:</b> na 6 maanden geen significant verschil in klinisch voordeel (100% met zaadjes tegen 95,0% zonder), wel een lagere pijnscore (VAS 2,26 tegen 5,41; p=0,028) en een hogere Karnofsky-score (92,5 tegen 87,7; p=0,009) met zaadjes. Gemiddelde tijd tot tumorprogressie 9,0 tegen 8,9 maanden (niet significant). <b>Betekenis:</b> kleine gerandomiseerde vergelijking met subjectieve eindpunten; het pijnverschil ging niet samen met een langere tijd tot progressie.',
         en='<b>Design:</b> randomised study of 80 patients with spinal metastases: vertebroplasty alone (40) versus vertebroplasty with interstitial implantation of 125I seeds (40), under DSA guidance and local anaesthesia; blinding is not mentioned in the abstract. <b>Results:</b> at 6 months no significant difference in clinical benefit (100% with seeds versus 95.0% without), but a lower pain score (VAS 2.26 versus 5.41; p=0.028) and a higher Karnofsky score (92.5 versus 87.7; p=0.009) with seeds. Mean time to tumour progression 9.0 versus 8.9 months (not significant). <b>Meaning:</b> small randomised comparison with subjective endpoints; the difference in pain did not come with a longer time to progression.',
         pop={'geen': True, 'bewijs': ['80 patients with metastatic spinal tumors were randomized to receive PVP alone (40 cases) or PVP combined with 125I seed implantation (40 cases).'], 'door': DOOR}),
]

AFKORTINGEN = {'Acta Radiologica': 'Acta Radiol'}

VERG_CORR = {norm(YANG_URL): {'vs': ['cement+radiotherapie', 'cement'],
                              'reden': 'RCT vertebroplastiek met interstitiële 125I-zaadjes (brachytherapie) tegen vertebroplastiek alleen',
                              'door': 'archiefronde vertebroplastiek ' + DATUM}}

VGL_RES = {
    'nl': 'Na 6 maanden VAS 2,26 met 125I-zaadjes tegen 5,41 zonder (p=0,028); klinisch voordeel 100% tegen 95,0% (niet significant) en tijd tot progressie 9,0 tegen 8,9 maanden (niet significant).',
    'en': 'At 6 months VAS 2.26 with 125I seeds versus 5.41 without (p=0.028); clinical benefit 100% versus 95.0% (not significant) and time to progression 9.0 versus 8.9 months (not significant).',
}

# ---------------------------------------------------------------- tekstwijziging: platte results, thema pijn en functie
PIJN_OUD_NL = 'In een prospectieve serie (115 patiënten) daalde de VAS mediaan 4 punten (Markmiller et al., 2015).'
PIJN_NIEUW_NL = PIJN_OUD_NL + ' In een prospectieve fase 1/2-studie (33 patiënten) reageerde 70% (95% BI 54% tot 83%) na 1 week, met een mediane tijd tot respons van 1 dag (Kobayashi et al., Ann Oncol 2009).'
PIJN_OUD_EN = 'In a prospective series (115 patients) VAS fell by a median of 4 points (Markmiller et al., 2015).'
PIJN_NIEUW_EN = PIJN_OUD_EN + ' In a prospective phase 1/2 study (33 patients) 70% (95% CI 54% to 83%) responded at 1 week, with a median time to response of 1 day (Kobayashi et al., Ann Oncol 2009).'

# ---------------------------------------------------------------- besluiten (kaart, doi, pmid, besluit, reden)
OP, GA, AF = 'opgenomen', 'gezien_archief', 'afgewezen'
V, B = 'vertebroplastiek', 'bc-lever'
BESLUITEN = [
    (V, '10.1097/brs.0b013e31818f8bc1', '19139662', AF, 'geen oncologie: RCT calciumfosfaat tegen PMMA bij osteoporotische fracturen, tumorlaesies uitgesloten'),
    (V, '10.3109/02841850903229133', '19922311', OP, 'RCT bij wervelmetastasen (80 patiënten): vertebroplastiek plus 125I-zaadjes tegen vertebroplastiek alleen, lagere VAS na 6 maanden (2,26 tegen 5,41; p=0,028), geen verschil in tijd tot progressie; blindering niet vermeld; primaire RCT achter de meta-analyse van Mattie 2021; latest, vgl_res en vergelijkingscorrectie; andere vraagstelling dan 10.1089/cbr.2012.1204 (afgewezen), geen dubbel cohort'),
    (V, '10.1016/j.spinee.2009.01.003', '19251485', GA, 'systematische review 1980 tot 2008: bij tumorfracturen 18 studies, alle niveau IV, bewijs van slechte kwaliteit; achterhaald door Sorensen 2019, Mattie 2021 en Sadeghi-Naini 2018 op de pagina'),
    (V, '10.1007/s00586-009-0986-9', '19437044', AF, 'geen oncologie: osteoporotische fracturen, maligniteit via biopsie uitgesloten'),
    (V, '10.1055/s-0029-1243631', '20077364', AF, 'geen oncologie: verse osteoporotische fracturen; vertebroplastiek tegen kyfoplastiek niet gerandomiseerd'),
    (V, '10.1093/annonc/mdp242', '19570963', OP, 'prospectieve fase 1/2-studie JIVROSG-0202 bij maligne wervelinzakkingen (33 patiënten): respons 70% (95% BI 54% tot 83%) na 1 week, mediane tijd tot respons 1 dag, geen bijwerkingen boven graad 2; een van de weinige prospectieve studies met vooraf vastgelegde eindpunten bij kanker; latest, platte resultaatregel pijn bijgewerkt'),
    (V, '10.1200/jco.2008.19.3508', '19738130', AF, 'buiten IR: fractuurrisico na eenmalige SBRT (39% van de wervels) zonder cementaugmentatie; de auteurs noemen profylactische augmentatie alleen als hypothese'),
    (V, '10.1007/s11547-008-0301-6', '18836816', GA, 'eencentrum gemengde serie (485 patiënten, 160 met metastasen): succes na 24 tot 72 uur 77% bij metastasen tegen 90% bij osteoporose; niet gestandaardiseerd, voegt niets toe aan Sorensen 2019 en Correia 2026'),
    (V, '10.1007/s11547-008-0230-1', '18338132', GA, 'eencentrum gemengde serie (106 patiënten, 39 metastasen), CT-geleide: lekkage op CT 43,9%; veiligheid en de invloed van CT-controle staan sterker in Correia 2026'),
    (V, '10.1097/brs.0b013e31818c680a', '19092627', AF, 'buiten IR: CyberKnife-radiochirurgie van wervelmetastasen; kyfoplastiek alleen als behandeling van een complicatie bij enkele patiënten'),
    (V, '10.1007/s00586-008-0701-2', '18560905', GA, 'eencentrum prospectieve serie kyfoplastiek bij metastasen (65 patiënten) met 2 jaar follow-up: lekkage 12%, nieuwe fractuur 8%, geen symptomatische lekkage; pijnwinst zonder getallen in het abstract; Markmiller 2015 (115 patiënten) laat hetzelfde sterker zien; meest complete publicatie van het cohort (zie ook 10.1080/02841850601026427)'),
    (V, '10.1097/bsd.0b013e3181454630', '18600145', GA, 'eencentrum serie bij multipel myeloom (64 patiënten): pijn 8,04 naar 1,82 na 1 maand, geen complicaties; McDonald 2008 (AJNR, 67 patiënten) en de IMWG-consensus op de pagina dekken dit'),
    (V, '10.1186/1471-2474-8-126', '18096050', AF, 'geen oncologie en geen resultaten: trialprotocol van INVEST bij osteoporotische fracturen, myeloom en tumor uitgesloten'),
    (V, None, '17876364', AF, 'zwak bewijs: retrospectieve eencentrumserie (144 patiënten, benigne en maligne door elkaar) naar pijninjecties na augmentatie; automatische opzet meta onjuist'),
    (V, '10.36076/ppj.2007/10/673', None, AF, 'dubbel: zelfde artikel als PMID 17876364 (afgewezen, zwak bewijs)'),
    (V, '10.1080/02841850601026427', '17325932', GA, 'dubbel cohort: zelfde groep en opzet als Pflugmacher et al., Eur Spine J 2008 (65 patiënten, 2 jaar), dat vollediger is; lekkage 12,5% zonder klinische gevolgen'),
    (V, '10.1007/s00198-006-0068-3', '16518574', GA, 'eencentrum kyfoplastiek bij osteoporose en myeloom (211 van 314 met volledige gegevens): ODI 12,6 punten lager, geen verschil tussen osteoporose en myeloom; een derde viel uit de analyse; myeloom staat sterker in McDonald 2008 en de IMWG-consensus'),
    (V, '10.2106/jbjs.f.00100', '17142423', AF, 'verkeerde populatie: biopsie bij vermoedelijk osteoporotische fracturen, onverwacht lymfoom bij 3 van 238 patiënten; geen uitkomst van cementaugmentatie bij kanker'),
    (V, '10.2106/00004623-200612000-00020', None, AF, 'dubbel: zelfde artikel als 10.2106/jbjs.f.00100 (afgewezen)'),
    (V, None, '16719207', AF, 'zwak bewijs: gemengde serie van 30 patiënten, 13 met een pathologische fractuur'),
    (V, None, '16200048', AF, 'zwak bewijs: gemengde serie (49 patiënten, 21 met benigne of maligne infiltratie), gemiddelde follow-up 3,8 maanden; dezelfde groep publiceerde het grotere EVEREST-cohort op de pagina'),
    (V, None, '23074451', AF, 'verouderd en verkeerde populatie: Ontario HTA 2004 over kyfoplastiek, vooral osteoporose, geen RCT gevonden (automatische opzet rct onjuist); de economische Ontario-analyse van 2016 staat op de pagina'),
    (V, None, '15634429', AF, 'zwak bewijs: techniekvergelijking enkele tegen dubbele ballon (58 patiënten, osteoporose, tumor en hemangioom door elkaar), geen uitkomsten per oorzaak'),
    (V, '10.1055/s-2003-44950', '14648434', AF, 'zwak bewijs: kleine historische serie (28 patiënten met metastasen, 38 met osteoporose)'),
    (V, None, '11066214', AF, 'narratief overzicht uit 2000 zonder eigen gegevens (automatische opzet prosp onjuist), achterhaald'),
    (V, '10.1007/s005860000182', '11057541', AF, 'geen oncologie: de analyse betreft alleen 17 patiënten met osteoporotische fracturen'),
    (V, '10.1016/s8756-3282(99)00126-x', '10458267', AF, 'zwak bewijs: historische gemengde serie (40 patiënten), succes en complicaties alleen bij benadering'),
    (V, None, '9090767', GA, 'historische eerste serie bij metastasen en myeloom (37 patiënten): pijnafname na 48 uur bij 97,3%, cementlekkage 72,5%, twee ernstige zenuwwortelpijnen; techniek uit 1997, veiligheid van nu staat in Correia 2026 en Chew 2011'),
    (B, None, '23022754', GA, 'systematische review 2000 tot 2012 (61 studies, 8260 patiënten) zonder pooling: mediane overleving 17,9 maanden chemotherapie, 38,1 resectie, 27,9 leverarteriële behandeling, maar tussen studies vergeleken; dezelfde selectieboodschap staat recenter in Rivera 2021 en Aarts 2021'),
    (B, None, '16315888', AF, 'zwak bewijs en verkeerde populatie: Japans overzicht van intra-arteriële infusie, vooral HCC en gastro-intestinale metastasen, geen getallen voor mammacarcinoom'),
    (B, None, '23074458', AF, 'verkeerde populatie: Ontario HTA 2004 over RFA bij HCC; voor hcc-ablatie verouderd, de pagina heeft recentere meta-analyses en RCT\'s'),
]


def titels_ophalen():
    t = {}
    ov = json.load(open('data/archief/overzicht.json'))['kaarten']
    for k in (V, B):
        for x in ov[k]['kandidaten']:
            tt = re.sub(r'^\[(.*)\]$', r'\1', x['titel'].rstrip('.'))
            if x.get('doi'):
                t.setdefault(x['doi'].lower(), tt)
            if x.get('pmid'):
                t.setdefault('pmid:' + str(x['pmid']), tt)
    return t


def vervang(s, oud, nieuw, label, wijz):
    if nieuw in s:
        return s
    if oud not in s:
        sys.exit(f'TEKST NIET GEVONDEN ({label}): {oud}')
    wijz.append(label)
    return s.replace(oud, nieuw, 1)


def main():
    titels = titels_ophalen()
    def titel(doi, pmid):
        return (doi and titels.get(doi.lower())) or (pmid and titels.get('pmid:' + pmid))
    ontbreekt = [b for b in BESLUITEN if not titel(b[1], b[2])]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []
    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        bestaand_t = {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) in bestaand or p['titel'].lower() in bestaand_t:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            c[taal][p['lijst']].append([p['titel'], venue, p['url'], p[taal], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])
    # tekst 1: platte results, pijn en functie
    for taal, oud, nieuw in (('nl', PIJN_OUD_NL, PIJN_NIEUW_NL), ('en', PIJN_OUD_EN, PIJN_NIEUW_EN)):
        idx = [j for j, r in enumerate(c[taal]['results']) if r.startswith('<b>Pijn en functie</b>') or r.startswith('<b>Pain and function</b>')]
        if len(idx) != 1:
            sys.exit(f'PIJNREGEL NIET GEVONDEN ({taal})')
        c[taal]['results'][idx[0]] = vervang(c[taal]['results'][idx[0]], oud, nieuw, f'results pijn ({taal})', wijz)
    # tekst 2: vgl_res en vgl_pop voor Yang
    k = norm(YANG_URL)
    for taal in ('nl', 'en'):
        if k not in c[taal]['vgl_res']:
            c[taal]['vgl_res'][k] = VGL_RES[taal]
            wijz.append(f'vgl_res Yang ({taal})')
        c[taal]['vgl_pop'].setdefault(k, 'abl')
    for a, b in AFKORTINGEN.items():
        d['afkortingen'].setdefault(a, b)
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for a, b in VERG_CORR.items():
        vc['pubs'].setdefault(a, b)
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for kaart, doi, pmid, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        e = {}
        if doi:
            e['doi'] = doi
        if pmid:
            e['pmid'] = pmid
        e.update({'titel': titel(doi, pmid), 'datum': DATUM, 'kaart': kaart,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
        nieuw += 1
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    for kaart in (V, B):
        print(kaart, 'besluiten:', Counter(b[3] for b in BESLUITEN if b[0] == kaart))
    print('nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
