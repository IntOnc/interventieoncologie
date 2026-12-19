#!/usr/bin/env python3
# Archiefronde 2026-12-19 (run r7, werker 5), kaart crc-tare: alle 25 open niveau-A-items (2016 tot 1999).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
#
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json en
# data/archief/gemist.json (voor deze items is geen volledige tekst beschikbaar in data/archief/volledig/),
# en voor de populatie van bestaande publicaties uit data/bronnen/abstracts.json.
#
# Dubbele cohorten:
# - Cosimelli (Br J Cancer 2010, fase 2, 50 patiënten) is hetzelfde cohort als Melucci (J Exp Clin Cancer Res 2013).
# - Fahmueller 2012 (BMC Cancer) en 2013 (Int J Cancer) beschrijven dezelfde 49 patiënten.
# - Townsend (Cancer Treat Rev 2016) is de bijgewerkte versie van de Cochrane-review van dezelfde groep (2009).
# - Sato 2008, Dunfee 2009 en Mulcahy 2009 komen uit dezelfde Northwestern-ervaring met glasmicrosferen.
# - FOXFIRE-protocol (Clin Oncol 2008): resultaten in de gecombineerde analyse (Wasan et al., Lancet Oncol 2017).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'crc-tare'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


TOWNSEND_URL = 'https://doi.org/10.1016/j.ctrv.2016.09.007'
COSIMELLI_URL = 'https://doi.org/10.1038/sj.bjc.6605770'

PUBS = [
    dict(lijst='core', url=TOWNSEND_URL,
         titel='Selective internal radiation therapy for liver metastases from colorectal cancer',
         tijdschrift='Cancer Treatment Reviews', jaar=2016, sk=201601, auteur='Townsend et al.',
         score={'d': 'meta', 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> systematische review van gerandomiseerde trials naar SIRT met SIR-Spheres, alleen of met systemische of regionale chemotherapie via de leverslagader, tegenover chemotherapie alleen of best supportive care, bij lever-only of leverdominante colorectale metastasen. Vier RCT\'s gevonden; door heterogeniteit van patiënten en behandelingen geen formele meta-analyse, alleen een beschrijvende analyse. <b>Resultaten:</b> in de eerste lijn gaf SIRT bij chemotherapie in een trial met 21 patiënten een significant langere progressievrije en mediane overleving; in SIRFLOX (530 patiënten, FOLFOX met of zonder bevacizumab) geen langere progressievrije overleving op elke locatie. Bij chemorefractaire ziekte verbeterde SIRT met fluorouracil de progressievrije overleving maar niet de totale overleving. Een trial met 63 patiënten van SIRT bovenop regionale chemotherapie (floxuridine) in de eerste lijn vond geen significant verschil in progressievrije en mediane overleving. <b>Betekenis:</b> de auteurs concluderen dat bewijs ontbreekt dat SIRT de overleving of kwaliteit van leven verbetert; de gecombineerde overlevingsanalyse van SIRFLOX, FOXFIRE en FOXFIRE-Global stond nog uit (Wasan et al., Lancet Oncol 2017). Bijgewerkte versie van de Cochrane-review van dezelfde groep (2009), en de enige bron op deze pagina voor de RCT met regionale chemotherapie.',
         en='<b>Design:</b> systematic review of randomised trials of SIRT with SIR-Spheres, alone or with systemic or regional hepatic artery chemotherapy, versus chemotherapy alone or best supportive care, in liver-only or liver-dominant colorectal metastases. Four RCTs were identified; because of heterogeneity of patients and treatments no formal meta-analysis was possible, only a descriptive analysis. <b>Results:</b> first line, SIRT with chemotherapy significantly improved progression-free and median survival in a 21-patient trial; in SIRFLOX (530 patients, FOLFOX with or without bevacizumab) overall progression-free survival did not improve. In chemotherapy-refractory disease, SIRT with fluorouracil improved progression-free survival but not overall survival. A 63-patient trial of SIRT added to regional chemotherapy (floxuridine) first line showed no significant difference in progression-free and median survival. <b>Meaning:</b> the authors conclude that evidence that SIRT improves survival or quality of life is lacking; the combined overall survival analysis of SIRFLOX, FOXFIRE and FOXFIRE-Global was still awaited (Wasan et al., Lancet Oncol 2017). Updated version of the Cochrane review by the same group (2009), and the only source on this page for the RCT with regional chemotherapy.',
         pop={'geen': True, 'bewijs': ['All studies included patients with either liver only or liver dominant metastatic colorectal cancer.'], 'door': DOOR}),
    dict(lijst='core', url=COSIMELLI_URL,
         titel='Multi-centre phase II clinical trial of yttrium-90 resin microspheres alone in unresectable, chemotherapy refractory colorectal liver metastases',
         tijdschrift='British Journal of Cancer', jaar=2010, sk=201001, auteur=None,
         score={'d': 'prosp', 'n': 50, 'mc': 1, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve multicentrische fase 2-trial van radio-embolisatie met resin-Y-90-microsferen als monotherapie bij 50 patiënten met niet-resectabele colorectale levermetastasen na falen van chemotherapie met oxaliplatine en irinotecan; de arteria gastroduodenalis en gastrica dextra werden vooraf geëmboliseerd (mediane activiteit 1,7 GBq). 38 patiënten (76%) hadden vier of meer lijnen chemotherapie gehad, 58% had meer dan vier levermetastasen en 70% bilaterale spreiding. <b>Resultaten:</b> intention-to-treat volgens RECIST complete respons bij 1 (2%), partiële respons bij 11 (22%), stabiele ziekte bij 12 (24%) en progressie bij 22 patiënten (44%). Mediane totale overleving 12,6 maanden (95% BI 7,0 tot 18,3), 2-jaarsoverleving 19,6%. Bijwerkingen WHO graad 1 tot 2 (vooral koorts en pijn) bij 16% vroeg en 22% later; twee patiënten overleden, aan nierfalen na 40 dagen en aan leverfalen na 60 dagen. <b>Betekenis:</b> de eerste prospectieve multicentrische studie van radio-embolisatie alleen bij zwaar voorbehandelde patiënten; eenarmig, dus de overleving weerspiegelt ook de selectie. Een latere biomarkeranalyse (J Exp Clin Cancer Res 2013) gebruikt hetzelfde cohort.',
         en='<b>Design:</b> prospective multicentre phase 2 trial of radioembolisation with yttrium-90 resin microspheres alone in 50 patients with unresectable colorectal liver metastases who failed oxaliplatin- and irinotecan-based chemotherapy; gastroduodenal and right gastric arteries were embolised beforehand (median activity 1.7 GBq). 38 patients (76%) had received four or more lines of chemotherapy, 58% had more than four hepatic metastases and 70% bilateral spread. <b>Results:</b> by intention to treat (RECIST) complete response in 1 (2%), partial response in 11 (22%), stable disease in 12 (24%) and progression in 22 patients (44%). Median overall survival 12.6 months (95% CI 7.0 to 18.3), 2-year survival 19.6%. WHO grade 1 to 2 adverse events (mostly fever and pain) in 16% early and 22% later; two patients died, of renal failure at 40 days and of liver failure at 60 days. <b>Meaning:</b> the first prospective multicentre study of radioembolisation alone in heavily pretreated patients; single-arm, so survival also reflects selection. A later biomarker analysis (J Exp Clin Cancer Res 2013) uses the same cohort.',
         pop={'geen': True, 'bewijs': ['Most presented with synchronous disease (72%), >4 hepatic metastases (58%), 25-50% replacement of total liver volume (60%) and bilateral spread (70%).'], 'door': DOOR}),
]

AFKORTINGEN = {'Cancer Treatment Reviews': 'Cancer Treat Rev', 'British Journal of Cancer': 'Br J Cancer'}

VERG_CORR = {norm(TOWNSEND_URL): {'vs': ['tare+systemisch', 'systemisch'],
                                  'reden': 'systematische review van RCT\'s: SIRT bovenop systemische of regionale chemotherapie tegenover chemotherapie alleen',
                                  'door': 'archiefronde crc-tare ' + DATUM}}

# ---------------------------------------------------------------- tekstwijzigingen (oud -> nieuw, per taal)
SAL_RES_NL_OUD = 'mediane overleving <b>12 maanden</b> (Saxena et al., J Cancer Res Clin Oncol 2014).'
SAL_RES_NL = 'mediane overleving <b>12 maanden</b> (Saxena et al., J Cancer Res Clin Oncol 2014); in een prospectieve multicentrische fase 2-trial (50 patiënten, 76% na vier of meer lijnen) 12,6 maanden en 2-jaarsoverleving 19,6% (Br J Cancer 2010).'
SAL_RES_EN_OUD = 'median survival <b>12 months</b> (Saxena et al., J Cancer Res Clin Oncol 2014).'
SAL_RES_EN = 'median survival <b>12 months</b> (Saxena et al., J Cancer Res Clin Oncol 2014); in a prospective multicentre phase 2 trial (50 patients, 76% after four or more lines) 12.6 months and 2-year survival 19.6% (Br J Cancer 2010).'

SAL_REGEL_NL = '; in een prospectieve multicentrische fase 2-trial 12,6 maanden en 2-jaarsoverleving 19,6% (50 patiënten; Br J Cancer 2010)'
SAL_REGEL_EN = '; in a prospective multicentre phase 2 trial 12.6 months and 2-year survival 19.6% (50 patients; Br J Cancer 2010)'

N_NL = ' Een RCT van SIRT bovenop chemotherapie via de leverslagader (63 patiënten) vond geen significant verschil in progressievrije en mediane overleving (Townsend et al., Cancer Treat Rev 2016).'
N_EN = ' An RCT of SIRT added to hepatic arterial chemotherapy (63 patients) found no significant difference in progression-free and median survival (Townsend et al., Cancer Treat Rev 2016).'

VGL_RES = {
    'nl': 'Vier RCT\'s, beschrijvend zonder meta-analyse: geen bewijs dat SIRT de overleving of kwaliteit van leven verbetert; bovenop regionale chemotherapie (63 patiënten) geen verschil in progressievrije en mediane overleving.',
    'en': 'Four RCTs, descriptive without meta-analysis: no evidence that SIRT improves survival or quality of life; added to regional chemotherapy (63 patients) no difference in progression-free and median survival.',
}

# ---------------------------------------------------------------- populatie van bestaande publicaties (bron auto, nagelezen in data/bronnen/abstracts.json)
POP_BESTAAND = {
    'doi.org/10.1016/s1470-2045(17)30457-6': {'geen': True, 'bewijs': ['Chemotherapy-naive patients with metastatic colorectal cancer (WHO performance status 0 or 1) with liver metastases not suitable for curative resection or ablation']},
    'link.springer.com/article/10.1007/s00432-013-1564-4': {'geen': True, 'bewijs': ['patients who underwent Y90 radioembolization of unresectable CRCLM refractory to systemic therapy']},
    'doi.org/10.1200/jco.2010.28.5643': {'geen': True, 'bewijs': ['patients with unresectable, chemotherapy-refractory liver-limited metastatic CRC (mCRC)']},
    'doi.org/10.1002/jso.20141': {'geen': True, 'bewijs': ['Twenty-one patients with previously untreated advanced colorectal liver metastases, with or without extrahepatic metastases, were randomised into the study.']},
    'link.springer.com/article/10.1007/s00270-025-04175-8': {'geen': True, 'bewijs': ['231 patients undergoing 329 TARE sessions from 09/2009 to 07/2023', 'had bilobar metastases (157/231, 68%)']},
    'link.springer.com/article/10.1007/s00270-023-03391-4': {'geen': True, 'bewijs': ['We analysed 1027 patients enrolled between January 2015 and December 2017 and followed up for 24 months.']},
    'doi.org/10.1148/radiol.220387': {'geen': True, 'bewijs': ['adult participants with TARE using resin microspheres for liver-dominant metastatic colorectal cancer at 42 centers']},
    'doi.org/10.3390/cancers17243889': {'geen': True, 'bewijs': ['patients who were treated with high-dose TARE for hepatic metastases with 90Y resin microspheres between May 2019 and April 2025 were included']},
    'doi.org/10.1093/bjr/tqag282': {'geen': True, 'bewijs': ['In transarterial radioembolization (TARE) for liver metastases, dosimetry is essential to optimize therapeutic response while minimizing toxicity.']},
    'doi.org/10.1007/s00330-026-12906-9': {'geen': True, 'bewijs': ['bland embolization and radioembolization mapping procedures performed between November 2021 and December 2024']},
}

# ---------------------------------------------------------------- besluiten (doi, pmid, besluit, reden)
OP, GA, AF = 'opgenomen', 'gezien_archief', 'afgewezen'
BESLUITEN = [
    ('10.1016/j.ctrv.2016.09.007', '27690234', OP, 'systematische review van vier RCT\'s (beschrijvend, geen meta-analyse): geen bewijs voor langere overleving of betere kwaliteit van leven; enige bron op de pagina voor de negatieve RCT met SIRT bovenop regionale floxuridine (63 patiënten); bijgewerkte versie van Cochrane 2009 (10.1002/14651858.cd007045.pub2); core, n van de eerstelijnsvergelijking aangevuld'),
    ('10.1186/s13550-016-0236-1', '28004357', AF, 'buiten kaart: translationele biomarkerstudie (angiogene factoren, 42 patiënten), geen klinisch eindpunt dat de pagina mist'),
    ('10.1371/journal.pone.0139940', '26448327', AF, 'zwak bewijs: meta-analyse van vooral eenarmige series (HAI, RE, TACE) met indirecte vergelijking tussen studies (RE 29,4 tegen HAI 21,4 maanden, p=0,97); geen vergelijking binnen studies, ongeschikt voor de vergelijking TARE tegen HAI (daarvoor Saadat, Ann Surg 2025)'),
    ('10.1016/j.clcc.2015.06.003', '26277696', GA, 'eencentrum salvage (MSKCC, 53 patiënten): mediane overleving 12,7 maanden, leverfalen binnen 90 dagen 8%; prospectieve database, retrospectief geanalyseerd; de salvage-uitkomsten staan sterker op de pagina (Saxena 2014, White 2019, Cosimelli 2010)'),
    ('10.3748/wjg.v21.i27.8271', '26217079', AF, 'verkeerde populatie: overzicht van radio-embolisatie bij niet-colorectale en niet-neuro-endocriene levertumoren (geldt ook voor hcc-tare)'),
    ('10.1007/s11547-015-0504-6', '25678128', GA, 'eencentrum prospectieve serie salvage (52 patiënten): mediane overleving 11,0 maanden, ziektecontrole doellaesies 59% na 3 maanden; voegt niets toe aan Saxena 2014 en Cosimelli 2010 op de pagina'),
    ('10.2217/hep.14.6', '30190962', AF, 'narratieve review (SIR-Spheres bij levertumoren), geen eigen getallen; screening rct onjuist'),
    ('10.2967/jnumed.113.119545', '24071510', GA, 'systematische review salvage (13 plus 13 studies, geen pooling): 12-maandsoverleving 37% tot 59% bij monotherapie; Saxena 2014 op de pagina is recenter en vollediger (20 studies, 979 patiënten)'),
    ('10.1186/1756-9966-32-13', '23497522', AF, 'dubbel cohort en biomarkerstudie: zelfde 50 patiënten als de fase 2-trial van Br J Cancer 2010 (opgenomen); immunohistochemie bij 13 gepaarde biopten'),
    ('10.1002/ijc.27894', '23047645', AF, 'buiten kaart: serumbiomarkers (HMGB1) als voorspeller, 49 patiënten; zelfde cohort als BMC Cancer 2012'),
    ('10.1517/14728222.2011.647811', '22443155', AF, 'narratieve review (Expert Opin Ther Targets), geen eigen getallen; screening rct onjuist; de verwachting van overlevingswinst is weerlegd door de fase 3-trials op de pagina'),
    ('10.1186/1471-2407-12-5', '22216763', AF, 'buiten kaart: serumbiomarkers (nucleosomen) als voorspeller, 49 patiënten; zelfde cohort als Int J Cancer 2013'),
    ('10.1016/j.jvir.2011.02.023', '21515072', AF, 'zwak bewijs: retrospectief, 19 patiënten (screening rct onjuist), eerstelijns RE plus chemotherapie; de vraag is beantwoord door SIRFLOX en de gecombineerde analyse (Wasan 2017) op de pagina'),
    ('10.1038/sj.bjc.6605770', None, OP, 'prospectieve multicentrische fase 2-trial salvage (50 patiënten, 76% na vier of meer lijnen): mediane overleving 12,6 maanden, 2-jaarsoverleving 19,6%, respons 24%; eerste prospectieve multicentrische salvagestudie; meest complete publicatie van dit cohort (zie ook 10.1186/1756-9966-32-13); core, salvageregels bijgewerkt'),
    ('10.1148/radiol.09091028', '20308454', AF, 'buiten kaart: beeldvormingssurrogaat (CT-attenuatie tegen FDG-PET, 28 patiënten), geen klinisch eindpunt'),
    ('10.1002/14651858.cd007045.pub2', '19821394', GA, 'Cochrane-review (2 RCT\'s, 21 en 63 patiënten): bijgewerkt door dezelfde groep in Cancer Treat Rev 2016 (opgenomen), die ook SIRFLOX en de salvage-RCT bevat'),
    ('10.1016/j.jvir.2009.09.011', '19939705', GA, 'gemengde populatie (130 patiënten, colorectaal, neuro-endocrien en overig) met prognostische factoren; Northwestern-cohort overlapt met Sato 2008 en Mulcahy 2009; prognostische factoren staan sterker in Saxena 2014 en Emmons 2022'),
    ('10.1002/cncr.24224', '19267416', GA, 'eencentrum glasmicrosferen (72 patiënten, 120 Gy): mediane overleving 14,5 maanden, bilirubine graad 3 tot 4 bij 12,6%; zelfde Northwestern-ervaring als Sato 2008 en Dunfee 2009; het RESIN-register (498 patiënten) en de dosimetriestudies op de pagina zijn groter en recenter'),
    ('10.1016/j.jvir.2008.11.019', '19167245', AF, 'zwak bewijs: niet-gerandomiseerde, ongecorrigeerde vergelijking TACE (21) tegen RE (15) bij salvage, 6,9 tegen 7,7 maanden (p=0,27); te klein voor een vergelijking'),
    ('10.1016/j.clon.2007.12.008', '18222657', AF, 'dubbel: trialopzet van FOXFIRE zonder resultaten en zonder abstract; de resultaten staan in de gecombineerde analyse (Wasan et al., Lancet Oncol 2017) op de pagina'),
    ('10.1007/s00330-008-1211-7', '18989675', GA, 'meta-analyse van respons (geen overleving) bij CRC en HCC, historisch; voor salvage is Saxena 2014 recenter, voor de eerste lijn gaan de fase 3-trials voor (geldt ook voor hcc-tare)'),
    ('10.1148/radiol.2472062029', '18349311', GA, 'gemengde populatie (137 patiënten, vele primaire tumoren), colorectaal mediane overleving 457 dagen; overlapt met Mulcahy 2009 (zelfde centrum); voegt niets toe'),
    ('10.1111/j.1445-5994.2005.00789.x', '15836500', AF, 'zwak bewijs: gemengde serie (46 patiënten, 32 colorectaal), geen overleving; ernstige maagulceratie bij vier patiënten staat als risico al op de pagina (CVIR 2013, CIRT)'),
    ('10.1053/sonc.2002.31672', '11951213', AF, 'zwak bewijs: historische fase 1/2-serie (37 patiënten, 1986 tot 1994), geen overleving of respons volgens standaardcriteria'),
    ('10.1016/s0090-4295(99)00319-2', '10604701', AF, 'geen oncologie: laserablatie tegen TURP bij benigne prostaathyperplasie; verkeerd toegewezen'),
]


def titels_ophalen():
    t = {}
    for x in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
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


def groep(card, gid):
    return [g for g in card['res_groepen'] if g['id'] == gid][0]


def main():
    titels = titels_ophalen()
    ontbreekt = [b for b in BESLUITEN if b[0].lower() not in titels and ('pmid:' + str(b[1])) not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []
    # publicaties
    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        bestaand_t = {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) in bestaand or p['titel'].lower() in bestaand_t:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            c[taal][p['lijst']].append([p['titel'], venue, p['url'], p[taal], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])
    # tekst 1: results, salvage
    for taal, oud, nieuw in (('nl', SAL_RES_NL_OUD, SAL_RES_NL), ('en', SAL_RES_EN_OUD, SAL_RES_EN)):
        i = [j for j, r in enumerate(c[taal]['results']) if r.startswith('<b>Salvage</b>')][0]
        c[taal]['results'][i] = vervang(c[taal]['results'][i], oud, nieuw, f'results salvage ({taal})', wijz)
    # tekst 2: res_groepen salvage, eerste regel
    for taal, toe in (('nl', SAL_REGEL_NL), ('en', SAL_REGEL_EN)):
        r = groep(c[taal], 'salvage')['regels'][0]
        if toe not in r['b']:
            if 'Saxena' not in r['b']:
                sys.exit('SALVAGEREGEL ONVERWACHT: ' + r['b'])
            r['b'] = r['b'] + toe
            wijz.append(f'res_groepen salvage regel ({taal})')
    # tekst 3: res_groepen eerste lijn, noot bij de vergelijking
    for taal, toe in (('nl', N_NL), ('en', N_EN)):
        v = groep(c[taal], 'eerste')['vgl_sam']['tare+systemisch|systemisch']
        if toe.strip() not in v['n']:
            v['n'] = v['n'].rstrip() + toe
            wijz.append(f'vgl_sam eerste n ({taal})')
    # tekst 4: vgl_res en vgl_pop voor de review
    k = norm(TOWNSEND_URL)
    for taal in ('nl', 'en'):
        if k not in c[taal]['vgl_res']:
            c[taal]['vgl_res'][k] = VGL_RES[taal]
            wijz.append(f'vgl_res Townsend ({taal})')
        c[taal]['vgl_pop'].setdefault(k, 'eerste')
    for a, b in AFKORTINGEN.items():
        d['afkortingen'].setdefault(a, b)
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
    # vergelijkingen-correcties
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for a, b in VERG_CORR.items():
        vc['pubs'].setdefault(a, b)
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')
    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for doi, pmid, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        e = {'doi': doi}
        if pmid:
            e['pmid'] = pmid
        e.update({'titel': titels.get(doi.lower()) or titels['pmid:' + pmid], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
        nieuw += 1
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1); f.write('\n')
    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for a, b in POP_BESTAAND.items():
        pc['pubs'].setdefault(a, dict(b, door=DOOR))
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')
    from collections import Counter
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), Counter(b[2] for b in BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
