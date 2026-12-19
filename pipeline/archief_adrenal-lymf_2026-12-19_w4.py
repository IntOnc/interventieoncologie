#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 4: kaarten adrenal-ablatie, lymfocele en lymfe-interventies.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(kaart='adrenal-ablatie', lijst='latest', na='dirjournal.org/articles/doi/dir.2024.242956',
         titel='Image-guided radiofrequency ablation for adrenal metastatic tumors: a systematic review and meta-analysis',
         tijdschrift='International Journal of Hyperthermia', jaar=2023, doi='10.1080/02656736.2023.2185575', sk=202303,
         auteur='Liu et al.', score={'d': 'meta', 'n': 351, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 11 studies (351 patiënten, 373 bijniermetastasen) naar beeldgestuurde RFA. <b>Resultaten:</b> gepoold primair technisch succes 84% en secundair 91%; lokaal recidief 7%; bloeding 4%, pneumothorax 6% en hypertensieve crisis 6%; 1- en 3-jaarsoverleving 82% en 46%, met forse heterogeniteit (I² 75,2% en 81,4%). Bij een gemiddelde tumordiameter van 4 cm of meer lag het primaire technische succes onder 80%. <b>Betekenis:</b> onderbouwt RFA als lokale behandeling van bijniermetastasen, het best onder 4 cm; de gepoolde studies zijn kleine, niet-vergelijkende series die deels overlappen met eerdere meta-analyses, en de overleving weerspiegelt vooral de selectie.',
         en='<b>Design:</b> systematic review and meta-analysis of 11 studies (351 patients, 373 adrenal metastases) of image-guided RFA. <b>Results:</b> pooled primary technical success 84% and secondary 91%; local recurrence 7%; haemorrhage 4%, pneumothorax 6% and hypertensive crisis 6%; 1- and 3-year overall survival 82% and 46%, with marked heterogeneity (I² 75.2% and 81.4%). With a mean tumour diameter of 4 cm or more, primary technical success was below 80%. <b>Meaning:</b> supports RFA as local treatment of adrenal metastases, best below 4 cm; the pooled studies are small non-comparative series partly overlapping with earlier meta-analyses, and survival mainly reflects selection.',
         pop={'geen': True, 'door': DOOR}),
    dict(kaart='lymfocele', lijst='latest', na=None,
         titel='Anatomical Mapping of Lymphatic Leakage Leading to Symptomatic Lymphoceles Formation After Pelvic Lymph Node Dissection for Prostate Cancer',
         tijdschrift='The Journal of Urology', jaar=2026, doi='10.1097/ju.0000000000005342', sk=202610,
         auteur='Ridouani et al.', score={'d': 'prosp', 'n': 40, 'mc': 0, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve studie in één centrum bij 40 patiënten met 45 symptomatische lymfoceles na radicale prostatectomie met uitgebreide of salvage-lymfeklierdissectie (2018 tot 2024), allen behandeld met echo- en doorlichtingsgeleide lymfangiografie, met of zonder embolisatie van het lek. <b>Resultaten:</b> lymfangiografie liet een actief lek zien bij 43 van 45 lymfoceles (96%); 42 van 43 lekken (98%; 95% BI 88 tot 100%) lagen in de regio van de klier van Cloquet. Klinisch succes van de embolisatie 84%. <b>Betekenis:</b> lymfangiografie lokaliseert het lek vrijwel altijd, en embolisatie van dat lek was meestal succesvol; primair een anatomische studie zonder vergelijkingsarm, en het aantal geëmboliseerde patiënten en de follow-up staan niet in het abstract.',
         en='<b>Design:</b> prospective single-centre study of 40 patients with 45 symptomatic lymphoceles after radical prostatectomy with extended or salvage pelvic lymph node dissection (2018 to 2024), all treated with ultrasound- and fluoroscopy-guided lymphangiography, with or without embolization of the leak. <b>Results:</b> lymphangiography showed active leakage in 43 of 45 lymphoceles (96%); 42 of 43 leaks (98%; 95% CI 88 to 100%) were in the region of Cloquet\'s node. Clinical success of embolization 84%. <b>Meaning:</b> lymphangiography almost always localises the leak, and embolization of that leak was mostly successful; primarily an anatomical study without a comparator arm, and the number of embolized patients and the follow-up are not given in the abstract.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'The Journal of Urology': 'J Urol'}

# ---------------------------------------------------------------- tekstwijzigingen
# (kaart, veld, taal, oude regel (volledig), nieuwe regel)
VERVANG = [
    # 1. adrenal-ablatie results: vage meta-analyseregel met verwijzing naar een niet-aanwezige review 2023 gekwantificeerd
    ('adrenal-ablatie', 'results', 'nl',
     'Meta-analyses ondersteunen een hoge lokale controle en een gunstige overleving bij geselecteerde patiënten (JVIR 2020; systematische review 2023).',
     'Meta-analyse van 37 studies (959 patiënten): lokale controle na 1 jaar <b>80%</b> (95% BI 76 tot 83%) en 1-jaarsoverleving <b>77%</b>, met ernstige complicaties (CTCAE graad 3 of hoger) bij <b>16,1%</b> (JVIR 2020). Bij RFA (11 studies, 351 patiënten) was het primaire technische succes <b>84%</b> en het lokaal recidief <b>7%</b>; bij een gemiddelde diameter van 4 cm of meer lag het primaire technische succes onder 80% (Liu et al., Int J Hyperthermia 2023).'),
    ('adrenal-ablatie', 'results', 'en',
     'Meta-analyses support high local control and favourable survival in selected patients (JVIR 2020; systematic review 2023).',
     'Meta-analysis of 37 studies (959 patients): 1-year local control <b>80%</b> (95% CI 76 to 83%) and 1-year overall survival <b>77%</b>, with severe adverse events (CTCAE grade 3 or higher) in <b>16.1%</b> (JVIR 2020). For RFA (11 studies, 351 patients) primary technical success was <b>84%</b> and local recurrence <b>7%</b>; with a mean diameter of 4 cm or more, primary technical success was below 80% (Liu et al., Int J Hyperthermia 2023).'),
]

# nieuwe resultaatregels: (kaart, anker nl, anker en, nl, en); ingevoegd na de ankerregel
NIEUWE_REGELS = [
    # 2. lymfocele results: lymfangiografie en embolisatie
    ('lymfocele', 'Meta-analyse van 16 studies (335 lymfoceles)', 'Meta-analysis of 16 studies (335 lymphoceles)',
     'Lymfangiografie bij 40 patiënten met 45 symptomatische lymfoceles na lymfeklierdissectie voor prostaatkanker: actief lek zichtbaar bij <b>96%</b> (43/45), vrijwel altijd in de regio van de klier van Cloquet (98%); klinisch succes van embolisatie van het lek <b>84%</b> (prospectieve studie in één centrum, zonder vergelijkingsarm; J Urol 2026).',
     'Lymphangiography in 40 patients with 45 symptomatic lymphoceles after lymph node dissection for prostate cancer: active leak visible in <b>96%</b> (43/45), almost always in the region of Cloquet\'s node (98%); clinical success of leak embolization <b>84%</b> (prospective single-centre study, without a comparator arm; J Urol 2026).'),
]

# ---------------------------------------------------------------- gezien.json
# (doi, kaart, besluit, reden)
BESLUITEN = [
    # adrenal-ablatie
    ('10.1007/s00261-026-05859-6', 'adrenal-ablatie', 'gezien_archief',
     'narratieve review (opzet ten onrechte als rct gescreend) over biopsie, veneuze sampling, ablatie en embolisatie van de bijnier, zonder eigen getallen; voegt voor ablatie van bijniermetastasen niets toe aan de meta-analyses op de pagina (Pan et al., JVIR; Zhang et al., Videosurgery 2022). Referenties niet nagelopen: OpenAlex niet bereikbaar'),
    ('10.1080/02656736.2023.2185575', 'adrenal-ablatie', 'opgenomen',
     'meta-analyse RFA bij bijniermetastasen (11 studies, 351): primair technisch succes 84%, lokaal recidief 7%, primair technisch succes <80% bij gemiddelde diameter >=4 cm; onderbouwt de groottegrens en vervangt de bronloze verwijzing "systematische review 2023"'),
    ('10.1002/jum.16198', 'adrenal-ablatie', 'gezien_archief',
     'meta-analyse echogeleide RFA/MWA (7 studies, 140): technisch succes 85%, lokale controle 1 jaar 83%, hypertensieve crisis 14%; klein, overlappend en beperkt tot echogeleiding; Pan et al. (JVIR, 959) en Liu et al. (Int J Hyperthermia 2023) op de pagina laten het beter zien'),
    ('10.5114/wiitm.2022.119585', 'adrenal-ablatie', 'gezien_archief',
     'dubbel: staat al in core als Zhang et al. (Videosurgery 2022) via de PMC-link'),
    ('10.1016/j.jvir.2020.12.010', 'adrenal-ablatie', 'gezien_archief',
     'dubbel: staat al in core als Pan et al. (JVIR) via de jvir.org-link S1051-0443(20)31035-6'),
    ('10.1016/j.crad.2021.06.004', 'adrenal-ablatie', 'gezien_archief',
     'systematische review RFA bijniertumoren (15 studies, 292 patiënten) zonder pooling; LTP bij metastasen 29,3% na 12 maanden, intraprocedurele complicaties 30,2%; ruwe, heterogene cijfers uit dezelfde kleine series als Pan et al. (JVIR, 959) en Liu et al. (2023) op de pagina'),
    ('10.21037/gs.2020.03.32', 'adrenal-ablatie', 'afgewezen',
     'geen getallen: narratieve systematische review zonder uitkomstcijfers in het abstract'),
    ('10.1016/j.jvir.2019.12.579', 'adrenal-ablatie', 'afgewezen',
     'geen getallen: congresabstract (SIR 2020, Abstract No. 518) zonder tekst of cijfers in de bestanden, geen volledige publicatie'),
    ('10.1002/14651858.cd006120.pub3', 'adrenal-ablatie', 'afgewezen',
     'buiten IR: pijnstilling bij colposcopische behandeling van CIN (screening koppelde op "adrenaline")'),
    ('10.1016/j.eururo.2012.07.028', 'adrenal-ablatie', 'afgewezen',
     'verkeerde populatie: chirurgie van gelokaliseerd niercelcarcinoom, geen bijnierablatie'),
    ('10.1016/j.jvir.2010.12.014', 'adrenal-ablatie', 'afgewezen',
     'verkeerde populatie: IRE-veiligheid bij lever-, nier- en longtumoren (38 patiënten); bijnier alleen als onbedoeld geraakt orgaan met voorbijgaande hypertensie'),
    ('10.1007/s00270-008-9337-1', 'adrenal-ablatie', 'afgewezen',
     'zwak bewijs: serie van 6 patiënten (opzet ten onrechte als rct gescreend), vroege RFA-ervaring; grotere series en meta-analyses op de pagina'),
    # lymfocele
    ('10.1097/ju.0000000000005342', 'lymfocele', 'opgenomen',
     'prospectief (40 patiënten, 45 lymfoceles na PLND): lek zichtbaar bij 96%, 98% in de regio van Cloquet, klinisch succes embolisatie 84%; eerste prospectieve gegevens over lymfangiografie met embolisatie bij lymfocele op de pagina'),
    ('10.1016/j.euf.2021.10.005', 'lymfocele', 'afgewezen',
     'buiten IR: salvage-prostatectomie na focale therapie; lymfoceledrainage alleen als complicatie-uitkomst'),
    # lymfe-interventies
    ('10.1097/ju.0000000000005342', 'lymfe-interventies', 'gezien_archief',
     'gaat over lymfocele na PLND, niet over chyluslekkage; opgenomen op de pagina lymfocele'),
]

# bestaande publicaties op adrenal-ablatie, nagekeken in de abstracts (data/archief/screening, data/bronnen/abstracts.json)
POP_BESTAAND = {
    'jvir.org/article/s1051-0443(15)01107-0/abstract': {'gmed': 4.0, 'bewijs': ['Tumors measured 0.7-11.3 cm (mean, 4 cm ± 2.5).']},
    'doi.org/10.1016/j.jvir.2017.07.026': {'gmax': 5.0, 'gmed': 2.8, 'bewijs': ['Image-guided ablations of adrenal metastases measuring < 5 cm performed at 2 academic medical centers', '46 tumors (mean diameter 2.8 cm ± 1.1; range, 0.7-4.9 cm)']},
    'doi.org/10.1080/02656736.2021.1993356': {'gmed': 5.8, 'bewijs': ['58.03 ± 12.76 mm (34-89 mm) in the thermal ablation group']},
    'doi.org/10.1007/s00261-020-02848-1': {'gmed': 3.2, 'bewijs': ['Mean tumor and ablation size was 3.2 cm and 5.2 cm, respectively.']},
    'link.springer.com/article/10.1007/s00330-026-12380-3': {'geen': True},
    'doi.org/10.1007/s40618-020-01212-w': {'geen': True},
    'doi.org/10.1148/radiol.2015142029': {'gmed': 3.3, 'bewijs': ['Tumors ranged in size from 1.2 to 8.2 cm (mean, 3.3 cm ± 1.6).']},
    'doi.org/10.1148/radiol.10100631': {'nmax': 1, 'bewijs': ['Twelve patients (undergoing 13 procedures) with single adrenal tumors were included in the analysis.']},
    'jvir.org/article/s1051-0443(20)31035-6/abstract': {'geen': True},
    'pmc.ncbi.nlm.nih.gov/articles/pmc9909773': {'geen': True},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(2008, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, (it.get('titel') or '').rstrip('.'))
    return t


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    wijz = []

    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            lst = c[taal][p['lijst']]
            rij = [p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']]
            if p['na']:
                idx = [i for i, r in enumerate(lst) if norm(r[2]) == p['na']]
                if not idx:
                    sys.exit(f"ANKER NIET GEVONDEN: {p['kaart']}/{taal}/{p['lijst']}: {p['na']}")
                lst.insert(idx[0] + 1, rij)
            else:
                lst.insert(0, rij)
        wijz.append(f"pub {p['kaart']} {p['doi']}")
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for kaart, veld, taal, oud, nieuw in VERVANG:
        lst = d['cards'][kaart][taal][veld]
        if nieuw in lst:
            continue
        if oud not in lst:
            sys.exit(f'ANKER NIET GEVONDEN: {kaart}/{veld}/{taal}: {oud[:60]}')
        lst[lst.index(oud)] = nieuw
        wijz.append(f'{kaart} {veld}/{taal}')

    for kaart, anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = d['cards'][kaart][taal]['results']
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: {kaart}/results/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'{kaart} results/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {((x.get('doi') or '').lower(), x.get('kaart')) for x in g}
    for doi, kaart, besluit, reden in BESLUITEN:
        if (doi.lower(), kaart) in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': kaart,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, {**v, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
