#!/usr/bin/env python3
# Archiefronde 2027-01-01, kaart hcc-tace (werker 1): 40 open niveau-A-items van 2002 (6), 2001 (5), 2000 (12), 1999 (4), 1998 (3), 1997 (7) en 1996 (3).
# Herhaalbaar. Getallen letterlijk uit de PubMed-abstracts in data/archief/screening/JJJJ.json.
import json, re, sys

DATUM = '2027-01-01'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Prospective randomized trial of chemoembolization versus intra-arterial injection of 131I-labeled-iodized oil in the treatment of hepatocellular carcinoma.',
         tijdschrift='Hepatology', jaar=1997, doi='10.1002/hep.510260511', sk=199711, auteur='Raoul et al.',
         score={'d': 'rct', 'n': 142, 'cmp': 1},
         vs=['tace', 'tare'], vsreden='TACE (cisplatine) tegenover intra-arteriële 131I-lipiodol (interne bestraling), gerandomiseerd', groep='b',
         nl='<b>Opzet:</b> prospectieve gerandomiseerde trial (september 1990 tot september 1993) bij 142 patiënten met HCC: 131I-lipiodol (60 mCi; n=73) tegenover chemo-embolisatie met 70 mg cisplatine (n=69); herhaalde behandelingen na 2, 5, 8, 12 en 18 maanden; hoofdeindpunt overleving. Geanalyseerd werden 129 patiënten (65 en 64); 13 werden uitgesloten, vooral wegens trombose van de vena porta. <b>Resultaten:</b> de overlevingscurves verschilden niet significant; overleving na 6 maanden, 1, 2, 3 en 4 jaar was 69%, 38%, 22%, 14% en 10% met 131I-lipiodol en 66%, 42%, 22%, 3% en 0% na chemo-embolisatie. Partiële respons bij 15 tegen 16 patiënten. Ernstige bijwerkingen bij 3 tegen 29 patiënten (p<0,001) en arteriële trombose bij 1 tegen 10 (p<0,01). <b>Betekenis:</b> gelijke werkzaamheid, duidelijk minder bijwerkingen met de radioactieve lipiodol; cisplatine-chemo-embolisatie uit de jaren negentig is niet de huidige techniek en de 13 uitgesloten patiënten vallen buiten de analyse. 131I-lipiodol is geen gangbare behandeling meer.',
         en='<b>Design:</b> prospective randomised trial (September 1990 to September 1993) in 142 patients with HCC: 131I-lipiodol (60 mCi; n=73) versus chemoembolisation with 70 mg cisplatin (n=69); repeat treatments at 2, 5, 8, 12 and 18 months; primary end point survival. 129 patients were analysed (65 and 64); 13 were excluded, mainly because of portal vein thrombosis. <b>Results:</b> survival curves did not differ significantly; survival at 6 months, 1, 2, 3 and 4 years was 69%, 38%, 22%, 14% and 10% with 131I-lipiodol and 66%, 42%, 22%, 3% and 0% after chemoembolisation. Partial response in 15 versus 16 patients. Severe side effects in 3 versus 29 patients (p<0.001) and arterial thrombosis in 1 versus 10 (p<0.01). <b>Meaning:</b> equal efficacy, clearly fewer side effects with radioactive lipiodol; cisplatin chemoembolisation of the 1990s is not the current technique and the 13 excluded patients fall outside the analysis. 131I-lipiodol is no longer a standard treatment.',
         vgl_nl='RCT (142 patiënten, 129 geanalyseerd): 131I-lipiodol tegenover cisplatine-TACE, overleving niet verschillend (3 jaar 14% tegen 3%, niet significant); ernstige bijwerkingen 3 tegen 29 (p<0,001). Jaren negentig.',
         vgl_en='RCT (142 patients, 129 analysed): 131I-lipiodol versus cisplatin TACE, survival not different (3 years 14% vs 3%, not significant); severe side effects 3 vs 29 (p<0.001). 1990s.',
         pop={'geen': True, 'bewijs': ['142 patients (135 men, 7 women; age: 65 +/- 6.6 years) were randomly assigned'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparative study of different interventional therapies for primary liver cancer.',
         tijdschrift='World Journal of Gastroenterology', jaar=1997, doi='10.3748/wjg.v3.i4.231', sk=199712, auteur='Liu et al.',
         score={'d': 'rct', 'n': 468, 'cmp': 1},
         vs=[], vsreden='TACE met en zonder gelfoam tegenover chemotherapie alleen; toedieningsroute van de chemotherapie niet vermeld in het abstract', groep='alg',
         nl='<b>Opzet:</b> 468 patiënten met primaire leverkanker, als gerandomiseerd beschreven over drie groepen: alleen chemotherapie met mitomycine C, adriamycine en 5-FU (n=138), chemo-embolisatie met lipiodol (n=158) en chemo-embolisatie met lipiodol en gelfoam (n=172). <b>Resultaten:</b> overleving na 1 en 3 jaar 20,5% en 1,9% (chemotherapie), 51,3% en 10,1% (lipiodol) en 63,0% en 13,9% (lipiodol plus gelfoam); gemiddelde overleving 9,6, 16,1 en 17,9 maanden; alle verschillen significant (p<0,05). Tumorverkleining van 50% of meer bij 20,3%, 41,2% en 44,8%. <b>Betekenis:</b> embolisatie gaf meer dan chemotherapie alleen, en gelfoam voegde toe aan lipiodol. Kanttekening: het abstract beschrijft geen randomisatiemethode, geen tumorstadium of leverfunctie en geen complicaties, en de populatie (primaire leverkanker, niet alleen HCC) en de techniek zijn van de jaren negentig.',
         en='<b>Design:</b> 468 patients with primary liver cancer, described as randomised over three groups: chemotherapy alone with mitomycin C, adriamycin and 5-FU (n=138), chemoembolisation with lipiodol (n=158) and chemoembolisation with lipiodol and gelfoam (n=172). <b>Results:</b> survival at 1 and 3 years 20.5% and 1.9% (chemotherapy), 51.3% and 10.1% (lipiodol) and 63.0% and 13.9% (lipiodol plus gelfoam); mean survival 9.6, 16.1 and 17.9 months; all differences significant (p<0.05). Tumour reduction of 50% or more in 20.3%, 41.2% and 44.8%. <b>Meaning:</b> embolisation gave more than chemotherapy alone, and gelfoam added to lipiodol. Caveat: the abstract describes no randomisation method, tumour stage or liver function and no complications, and the population (primary liver cancer, not only HCC) and technique date from the 1990s.',
         vgl_nl='Als RCT beschreven (468 patiënten, primaire leverkanker): 3-jaarsoverleving 1,9% (chemotherapie), 10,1% (lipiodol-TACE) en 13,9% (lipiodol plus gelfoam; p<0,05); geen randomisatiemethode en geen complicaties in het abstract.',
         vgl_en='Described as an RCT (468 patients, primary liver cancer): 3-year survival 1.9% (chemotherapy), 10.1% (lipiodol TACE) and 13.9% (lipiodol plus gelfoam; p<0.05); no randomisation method and no complications in the abstract.',
         pop={'geen': True, 'bewijs': ['A total of 468 patients with primary liver cancer were randomly allocated'], 'door': DOOR}),
]

GEZ = 'gezien_archief'
AFW = 'afgewezen'
NIETS = 'buiten kaart of zonder klinische uitkomst: '
B = {
 '11812961': (AFW, 'buiten kaart: biomarker (AFP-mRNA in bloed) na resectie of transplantatie, geen TACE'),
 '12225484': (AFW, 'diagnostiek (Doppler-echografie met CO2) bij 43 patiënten, geen klinische uitkomst'),
 '11916199': (AFW, 'buiten kaart: percutane ethanolinjectie als salvage (49 patiënten), geen TACE'),
 '11920537': (GEZ, 'prospectieve complicatiestudie (197 sessies bij 59 patiënten): acute leverdecompensatie in 20% van de sessies, 3% onomkeerbaar, samenhangend met bilirubine en cirrose; selectie naar leverfunctie komt ook uit de RCT\'s Lancet 2002 en Hepatology 2002 (core)'),
 '11740604': (AFW, 'beeldvorming (late aankleuring op dynamische CT) zonder klinische uitkomst'),
 '11895553': (AFW, 'zwak bewijs: recidiefpatroon na TACE bij 40 patiënten, geen vergelijking'),
 '11319307': (GEZ, 'narratief overzicht van RCT\'s op TACE (J Clin Gastroenterol 2001), geen eigen getallen; de systematische review Hepatology 2003 en de Cochrane-review 2011 staan in latest'),
 '11178697': (AFW, 'beeldvorming (Lipiodol-CT, power-Doppler) na TACE bij 70 patiënten, geen klinische uitkomst'),
 '11907741': (GEZ, 'prospectieve vergelijking van intra-arteriële lidocaïne voor of na TACE (113 patiënten): minder en lichtere pijn voor de ingreep; pijnprofylaxe bij TACE staat al met de RCT\'s dexamethason (Hepatology 2018) en N-acetylcysteïne (Dig Dis Sci 2019) in latest'),
 '11819728': (AFW, 'zwak bewijs: HCC met tumortrombus in de poortader (147 patiënten), groepen ongecorrigeerd vergeleken, resectie als bepalende factor; geen TACE-vergelijking'),
 '11387012': (AFW, 'buiten kaart: kwaliteit van leven na resectie, geen TACE'),
 '10898316': (GEZ, 'RCT (100 patiënten) autologe bloedstolsel tegen gelfoam bij TACE: geen verschil in overleving (p=0,129 en 0,388 voor Okuda I en II); materiaalvraag zonder gevolg voor de indicatie, embolisatiemateriaal is met de RCT van Liu et al. (World J Gastroenterol 1997) en de meta-analyse bland embolisatie tegen TACE (BMC Gastroenterol 2024) vertegenwoordigd'),
 '10796754': (GEZ, 'Cochrane-review neo-adjuvante en adjuvante behandeling bij operabel HCC: geen bewijs van werkzaamheid in de acht trials; de adjuvante TACE-meta-analyses (HPB 2020) en de RCT\'s staan in latest'),
 '10655254': (AFW, 'buiten kaart: screening op HCC (Hongkong), geen TACE-vergelijking'),
 '10862190': (AFW, 'narratief overzicht recidief na resectie, geen TACE-uitkomst'),
 '10694648': (GEZ, 'prospectieve reeks (484 patiënten): morbiditeit 23% en mortaliteit 4,3%, 20% bij tumoren groter dan 10 cm met laag albumine; geen vergelijking, de selectiegrenzen sluiten aan bij de RCT Lancet 2002 (core)'),
 '10937752': (AFW, 'anatomie (arteria falciformis) zonder uitkomst van behandeling'),
 '10966200': (AFW, 'diagnostiek (angiografie bij dysplastische noduli), geen TACE-uitkomst'),
 '10719462': (AFW, 'beeldvorming na TACE (37 patiënten) zonder klinische uitkomst'),
 '10751477': (GEZ, 'prospectief (111 patiënten, Child-Pugh A of B): Child-Pugh-score steeg van 5,96 naar 6,28 na de eerste en 6,51 na de tweede TACE, niemand overleed; de RCT\'s in core en de studie Hepatic Function during Repeated TACE (Dig Dis 2017, latest) laten hetzelfde zien'),
 '10954453': (AFW, 'beeldvorming (CT tegenover resectiepreparaat na TACE, 40 patiënten), geen klinische uitkomst'),
 '11271902': (AFW, 'zwak bewijs: eenarmige reeks TACE plus bestraling bij groot HCC (107 patiënten), auteurs vragen zelf om gecontroleerde trials; de Cochrane-review en de RCT\'s TACE plus radiotherapie staan in latest'),
 '11044926': (AFW, 'beeldvorming (contrast-echografie na TACE, 68 patiënten), geen klinische uitkomst'),
 '9888740': (AFW, 'zwak bewijs: twee groepen van 80 patiënten (geplande tegenover selectieve herhaling van TACE), randomisatie niet vermeld in het abstract, ongelijke periodes; de vraag naar on-demand herhaling wordt beter beantwoord door de trials in latest'),
 '9888742': (AFW, 'beeldvorming (power-Doppler voor recidief na TACE), geen klinische uitkomst'),
 '10220738': (AFW, 'biomarker (M-CSF) voor leverschade na TACE, geen klinische uitkomst'),
 '10030267': (AFW, 'zwak bewijs: eenarmig TACE plus lokale radiotherapie (30 patiënten), geen vergelijking'),
 '9824276': (AFW, 'zwak bewijs: prospectieve reeks van 224 patiënten, behandeling naar stadium gekozen, geen gecorrigeerde vergelijking; selectie naar Child-Pugh en Okuda staat al in de RCT\'s in core'),
 '9842968': (AFW, 'zwak bewijs: 132 patiënten, niet gerandomiseerd, TACE plus ethanolinjectie tegen elk apart, geen correctie voor selectie; PEI is verouderd'),
 '9510580': (AFW, 'zwak bewijs: eenarmig TACE plus ethanolinjectie bij groot HCC (86 patiënten), PEI is verouderd'),
 '9124201': (AFW, 'zwak bewijs: kleine RCT (40 patiënten) orale 5\'-DFUR na TAE, necrose als surrogaateindpunt, geen overlevingsverschil aangetoond'),
 '9185772': (AFW, 'buiten kaart: overleving na levertransplantatie met en zonder HCC, geen TACE'),
 '9114104': (AFW, 'diagnostiek (CT met jodiumolie bij transplantatiepatiënten), geen TACE-uitkomst'),
 '9231926': (AFW, 'biomarker (urinair TGF-bèta1) als prognostische factor, geen behandeleffect'),
 '9376548': (AFW, 'beeldvorming (CT-parameters bij arteriële chemo-embolisatie, 74 patiënten), geen klinische uitkomst'),
 '8661839': (AFW, 'zwak bewijs: retrospectieve vergelijking (60 tegen 68 patiënten) van preoperatieve TACE: 5-jaarsoverleving 24% tegen 63% (p<0,05), ongecorrigeerd; de gerandomiseerde trials over preoperatieve TACE (Br J Surg 1995, Ann Surg 2009) staan met hun ongunstige of neutrale uitkomst op de pagina'),
 '8912142': (AFW, 'buiten kaart: hepatitis D-superinfectie bij HBV-HCC, geen TACE-vergelijking'),
 '8778195': (AFW, 'zwak bewijs: niet gecorrigeerd vergelijkend cohort (42 TACE, 30 resectie, 17 transplantatie, Okuda I) met verschillen in leeftijd en stadium; de RCT Lancet 2002 en de vergelijkingen met resectie (J Hepatol 2014) staan op de pagina'),
 '9362356': ('opgenomen', 'RCT (142 patiënten, 129 geanalyseerd) 131I-lipiodol tegenover cisplatine-TACE: overleving niet verschillend (3 jaar 14% tegen 3%), ernstige bijwerkingen 3 tegen 29 (p<0,001); 1990s-techniek, 13 uitsluitingen vooral door poorttrombose'),
 '27053872': ('opgenomen', 'als RCT beschreven (468 patiënten, primaire leverkanker): chemotherapie alleen tegenover lipiodol-TACE met en zonder gelfoam, 3-jaarsoverleving 1,9%, 10,1% en 13,9% (p<0,05); randomisatiemethode en complicaties ontbreken in het abstract, 1990s'),
}

# titelfragmenten van publicaties die in een reden als "staat op de pagina" worden genoemd (controle dat ze echt in core of latest staan)
BEWEZEN_OP_PAGINA = [
 'arterial embolisation or chemoembolisation versus symptomatic',
 'randomized controlled trial of transarterial lipiodol',
 'systematic review of randomized trials for unresectable',
 'transarterial (chemo)embolisation for unresectable',
 'randomized placebo-controlled trial of prophylactic dexamethasone',
 'n-acetylcysteine prevents post-embolization',
 'hepatic function during repeated tace',
 'embolization alone is as effective as tace',
 'a systematic review and meta-analysis of adjuvant transarterial',
 'transcatheter arterial chemoembolisation followed by three-dimensional',
 'partial hepatectomy vs. transcatheter arterial chemoembolization',
 'a prospective, randomized, controlled trial of preoperative transarterial',
 'preoperative transcatheter arterial chemoembolization for resectable large',
]


def main():
    items = {}
    for jaar in range(1996, 2003):
        for it in json.load(open(f'data/archief/screening/{jaar}.json'))['items']:
            if it.get('pmid'):
                items[str(it['pmid'])] = it
    ontbreekt = [p for p in B if p not in items]
    if ontbreekt:
        sys.exit(f'GEEN SCREENINGRECORD: {ontbreekt}')

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    afk = {v: k for k, v in d.get('afkortingen', {}).items()}
    c = d['cards'][KAART]
    titels = {r[0].lower() for k in ('core', 'latest') for r in c['nl'][k]}
    for frag in BEWEZEN_OP_PAGINA:
        if not any(frag in t for t in titels):
            sys.exit(f'NIET OP PAGINA: {frag}')

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    wijz = []
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        namen = (p['tijdschrift'], afk.get(p['tijdschrift'], ''))
        sc['t'] = 'A' if any(n in tijdschr.get('A', []) for n in namen) else 'B' if any(n in tijdschr.get('B', []) for n in namen) else 'C'
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
        c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for t in ('nl', 'en'):
            c[t]['vgl_pop'].setdefault(norm(url), p['groep'])
    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw_n = 0
    for pmid, (besluit, reden) in B.items():
        it = items[pmid]
        doi = (it.get('doi') or '').lower()
        if (doi and doi in al_doi) or pmid in al_pmid:
            continue
        rec = {'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        rec = {'doi': it['doi'], **rec} if doi else {'pmid': pmid, **rec}
        g.append(rec)
        nieuw_n += 1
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

    print('wijzigingen:', len(wijz), wijz)
    print('besluiten nieuw in gezien:', nieuw_n, 'van', len(B))


if __name__ == '__main__':
    main()
