#!/usr/bin/env python3
# Archiefronde 2026-12-19 (werker 3, r2): kaart sarcoom-lokaal, alle 17 open niveau-A-items (2024 tot 2000).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (volledige tekst was voor deze items niet in de repo) en data/bronnen/abstracts.json (populatie).
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'sarcoom-lokaal'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(doi='10.1016/j.clon.2014.09.010', lijst='core', sk=201501, auteur='Falk et al.',
         titel='Effect on survival of local ablative treatment of metastases from sarcomas: a study of the French sarcoma group',
         tijdschrift='Clinical Oncology', jaar=2015, score={'d': 'retro', 'n': 281, 'mc': 1, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve multicentrische studie van de Franse Sarcoomgroep (2000 tot 2012) bij 281 patienten met 1 tot 5 metastasen van weke-delen- of botsarcoom, van wie 164 lokale behandeling kregen (chirurgie, radiofrequente ablatie of radiotherapie); analyse met propensity scores. <b>Resultaten:</b> mediane follow-up 25,7 maanden; mediane totale overleving 45,3 maanden (95% BI 34 tot 73) na lokale behandeling tegen 12,6 maanden (95% BI 9,33 tot 22,9) zonder, HR 0,47 (95% BI 0,29 tot 0,78; p<0,001); ook bij een solitaire metastase HR 0,48. <b>Conclusie:</b> lokale behandeling ging samen met een langere overleving, het duidelijkst na chirurgie; het effect van ablatie is niet apart gekwantificeerd, en ook met propensity scores blijft selectie (wie lokaal behandelbaar is) een waarschijnlijke deelverklaring.',
         en='<b>Design:</b> retrospective multicentre study of the French Sarcoma Group (2000 to 2012) in 281 patients with 1 to 5 metastases of soft tissue or bone sarcoma, 164 of whom received local treatment (surgery, radiofrequency ablation or radiotherapy); propensity score analysis. <b>Results:</b> median follow-up 25.7 months; median overall survival 45.3 months (95% CI 34 to 73) after local treatment versus 12.6 months (95% CI 9.33 to 22.9) without, HR 0.47 (95% CI 0.29 to 0.78; p<0.001); also for a single metastasis HR 0.48. <b>Conclusion:</b> local treatment was associated with longer survival, most clearly after surgery; the effect of ablation was not quantified separately, and even with propensity scores selection (who is amenable to local treatment) remains a likely partial explanation.',
         pop={'nmax': 5, 'bewijs': ['patients with oligometastases (one to five lesions, any metastatic site, any grade/histology) from sarcomas'], 'door': DOOR}),
    dict(doi='10.1158/1078-0432.ccr-23-0250', lijst='latest', sk=202301, auteur='Bui et al.',
         titel='Monitoring Sarcoma Response to Immune Checkpoint Inhibition and Local Cryotherapy with Circulating Tumor DNA Analysis',
         tijdschrift='Clinical Cancer Research', jaar=2023, score={'d': 'prosp', 'n': 30, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> fase II-studie bij 30 patienten met niet-resectabel of gemetastaseerd weke-delensarcoom: ipilimumab en nivolumab, met cryoablatie tussen cyclus 1 en 2; primair eindpunt objectieve respons na 14 weken; deze publicatie analyseert vooral circulerend tumor-DNA (ctDNA). <b>Resultaten:</b> bij 27 evalueerbare patienten objectieve respons 4% volgens RECIST en 11% volgens irRECIST; mediane progressievrije overleving 2,7 en totale overleving 12,0 maanden; ctDNA steeg na cryoablatie bij 90% van de patienten; geen nieuwe veiligheidssignalen. <b>Conclusie:</b> cryoablatie verhoogde de respons op immunotherapie niet; een negatief resultaat voor het idee dat ablatie de werking van immunotherapie versterkt.',
         en='<b>Design:</b> phase II trial in 30 patients with unresectable or metastatic soft tissue sarcoma: ipilimumab and nivolumab, with cryoablation between cycles 1 and 2; primary endpoint objective response at 14 weeks; this publication mainly analyses circulating tumour DNA (ctDNA). <b>Results:</b> in 27 evaluable patients objective response 4% by RECIST and 11% by irRECIST; median progression-free survival 2.7 and overall survival 12.0 months; ctDNA rose after cryoablation in 90% of patients; no new safety signals. <b>Conclusion:</b> cryoablation did not increase the response to immunotherapy; a negative result for the idea that ablation enhances the effect of immunotherapy.',
         pop={'geen': True, 'door': DOOR}),
    dict(doi='10.1634/theoncologist.2017-0536', lijst='latest', sk=201801, auteur='Hirbe et al.',
         titel='A Phase II Study of Tumor Ablation in Patients with Metastatic Sarcoma Stable on Chemotherapy',
         tijdschrift='The Oncologist', jaar=2018, score={'d': 'prosp', 'n': 8, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve fase II-studie (een arm) bij gemetastaseerd sarcoom dat stabiel was na zes cycli chemotherapie: ablatie van de resterende ziekte (long en retroperitoneum, tot 3 laesies per sessie), daarna alleen controle zonder verdere therapie; vroegtijdig gestopt wegens trage inclusie, 8 patienten. <b>Resultaten:</b> progressievrij na 3 maanden 75%; mediane progressievrije overleving 19,74 maanden; mediane totale overleving niet bereikt. <b>Conclusie:</b> prospectief signaal dat ablatie als consolidatie na chemotherapie een therapievrij interval kan geven; met 8 patienten alleen hypothesevormend.',
         en='<b>Design:</b> prospective single-arm phase II trial in metastatic sarcoma stable after six cycles of chemotherapy: ablation of residual disease (lung and retroperitoneum, up to 3 lesions per session), followed by surveillance without further therapy; terminated early because of slow accrual, 8 patients. <b>Results:</b> 3-month progression-free rate 75%; median progression-free survival 19.74 months; median overall survival not reached. <b>Conclusion:</b> prospective signal that ablation as consolidation after chemotherapy can provide a treatment-free interval; with 8 patients hypothesis-generating only.',
         pop={'geen': True, 'door': DOOR}),
]

# ---------------------------------------------------------------- tekstwijzigingen (lim)
LIM_AANVULLING = {
    'nl': [
        ('geen gerandomiseerde vergelijking met metastasectomie of SBRT.',
         'geen gerandomiseerde vergelijking met metastasectomie of SBRT. Een prospectieve fase II-studie naar ablatie na stabiele ziekte op chemotherapie stopte na 8 patienten wegens trage inclusie (Hirbe et al., Oncologist 2018).'),
        ('ze bewijst niet dat lokale behandeling de overleving verlengt.',
         'ze bewijst niet dat lokale behandeling de overleving verlengt. Ook een multicentrische analyse met propensity scores (281 patienten met 1 tot 5 metastasen; HR 0,47 voor overleving na lokale behandeling, vooral chirurgie) kan die selectie niet uitsluiten (Falk et al., Clin Oncol 2015).'),
    ],
    'en': [
        ('no randomised comparison with metastasectomy or SBRT.',
         'no randomised comparison with metastasectomy or SBRT. A prospective phase II trial of ablation after stable disease on chemotherapy closed after 8 patients because of slow accrual (Hirbe et al., Oncologist 2018).'),
        ('it does not prove that local treatment prolongs survival.',
         'it does not prove that local treatment prolongs survival. Even a multicentre propensity score analysis (281 patients with 1 to 5 metastases; HR 0.47 for survival after local treatment, mostly surgery) cannot exclude that selection (Falk et al., Clin Oncol 2015).'),
    ],
}
LIM_NIEUW = {
    'nl': ('Na lokale behandeling ontstaan vaak nieuwe metastasen elders',
           'Cryoablatie toegevoegd aan ipilimumab en nivolumab verhoogde de respons niet: objectieve respons 4% volgens RECIST en 11% volgens irRECIST bij 27 evalueerbare patienten met gevorderd weke-delensarcoom (Bui et al., Clin Cancer Res 2023).'),
    'en': ('New metastases elsewhere are common after local treatment',
           'Adding cryoablation to ipilimumab and nivolumab did not increase response: objective response 4% by RECIST and 11% by irRECIST in 27 evaluable patients with advanced soft tissue sarcoma (Bui et al., Clin Cancer Res 2023).'),
}

# ---------------------------------------------------------------- gezien.json: (doi, besluit, reden)
BESLUITEN = [
    ('10.31744/einstein_journal/2024rc1107', 'afgewezen', 'case report: pseudomyogeen hemangio-endothelioom, systemische therapie; geen IR (screening als rct onjuist)'),
    ('10.1158/1078-0432.ccr-23-0250', 'opgenomen', 'fase II (30 patienten) ipilimumab/nivolumab met cryoablatie bij gevorderd weke-delensarcoom: ORR 4% (RECIST) en 11% (irRECIST) bij 27 evalueerbaar; belangrijke negatieve uitkomst voor ablatie plus immunotherapie; ctDNA-analyse is het hoofddoel van deze publicatie'),
    ('10.1016/s1470-2045(22)00326-6', 'afgewezen', 'verkeerde populatie en buiten IR: COSMIC-312, systemische therapie bij HCC; geen sarcoom'),
    ('10.1634/theoncologist.2017-0536', 'opgenomen', 'prospectieve fase II (een arm) ablatie na stabiele ziekte op chemotherapie, vroegtijdig gestopt na 8 patienten: 3-maands PFR 75%, mediane PFS 19,74 maanden; hypothesevormend, maar de enige prospectieve ablatiedata op de kaart en een signaal over de haalbaarheid van trials'),
    ('10.1200/edbk_200573', 'gezien_archief', 'narratief overzicht (ASCO Educational Book 2018, screening als rct onjuist) zonder eigen getallen; de kaart heeft al een recenter overzicht (Curr Oncol Rep 2026); referentielijst niet via OpenAlex nagelopen (geen webtoegang in deze ronde)'),
    ('10.1016/j.jvir.2016.01.001', 'gezien_archief', 'retrospectief, een centrum: microwave-ablatie van longtumoren (44 patienten, 23 met sarcoom), techniekeffectiviteit 98%, drain 19%; geen sarcoomspecifieke uitkomsten in het abstract; Bourgouin et al. (AJR 2021) toont microwave bij sarcoom-longmetastasen beter'),
    ('10.1097/jto.0000000000000632', 'afgewezen', 'verkeerde populatie voor deze kaart: ECLIPSE-interimanalyse cryoablatie longmetastasen, sarcoom slechts 8% (vooral colon en nier); hoort bij long-ablatie'),
    ('10.1007/s00104-013-2687-5', 'afgewezen', 'buiten IR: overzicht regionale hyperthermie met chemotherapie bij lokaal gevorderd weke-delensarcoom (primaire tumor, niet percutaan)'),
    ('10.1007/978-3-319-04843-7_17', 'afgewezen', 'buiten IR: boekhoofdstuk over systemische therapie (L-MTP-PE) bij osteosarcoom'),
    ('10.1016/j.clon.2014.09.010', 'opgenomen', 'multicentrisch retrospectief met propensity scores (281 patienten, 1 tot 5 metastasen): mediane OS 45,3 tegen 12,6 maanden, HR 0,47; lokale behandeling vooral chirurgie, ablatie niet apart; restselectie benoemd in lim'),
    ('10.1016/j.cryobiol.2014.01.009', 'afgewezen', 'zwak bewijs: 19 patienten met recidief dermatofibrosarcoma protuberans, cryoablatie; recidiefcijfers per sessie (68%, 54%, 0%) onduidelijk gedefinieerd en strijdig met "cured", geen follow-upbeschrijving; te klein voor de kaart'),
    ('10.3109/13697137.2013.806471', 'afgewezen', 'geen IR: oestrogeentherapie na gynaecologische kanker'),
    ('10.1016/j.jss.2009.05.021', 'afgewezen', 'verkeerde populatie: leverresectie na yttrium-90 bij levermetastasen, geen sarcoom'),
    ('10.1159/000111710', 'afgewezen', 'verkeerde populatie: complicaties van RFA bij HCC; hoort bij hcc-ablatie'),
    ('10.1055/s-2004-813643', 'afgewezen', 'verkeerde populatie: MRI-geleide RFA van levertumoren, geen sarcoom'),
    ('10.1007/s004640000067', 'afgewezen', 'verkeerde populatie: laparoscopische RFA van levertumoren, geen sarcoom, techniek uit 2000'),
    ('10.1016/s1010-7940(00)00489-9', 'afgewezen', 'geen oncologie: RFA bij atriumfibrilleren'),
]

# bestaande publicaties op sarcoom-lokaal met automatische (of geen) populatie, nagekeken in de abstracts
POP_BESTAAND = {
    'doi.org/10.2214/ajr.24.31490': {'gmed': 2.0, 'bewijs': ['Lesions had a mean long-axis diameter of 2.0 cm (range, 0.4-11.0 cm).']},
    'doi.org/10.1002/cncr.35330': {'gmed': 1.8, 'bewijs': ['the median size of metastases were 1.8 cm (0.3-8.7 cm)']},
    'doi.org/10.2214/ajr.21.26551': {'gmed': 1.1, 'bewijs': ['median tumor diameter, 11.0 mm [range, 5-33 mm]']},
    'doi.org/10.1007/s00270-013-0644-9': {'gmed': 0.7, 'bewijs': ['Mean and median tumor size and initial number were 0.9 cm and 0.7 (range 0.5-2) cm']},
    'doi.org/10.2147/cmar.s333721': {'gmed': 1.46, 'bewijs': ['The mean maximum size of the initial lung metastasis was 14.6 mm.']},
    'doi.org/10.1007/s11912-026-01865-5': {'geen': True},
    'doi.org/10.1186/s12885-026-16380-w': {'gmed': 1.1, 'bewijs': ['The median tumor diameter was 1.1 cm (range: 0.4-6.5 cm).']},
    'doi.org/10.1016/j.ejso.2024.108619': {'geen': True},
    'doi.org/10.1016/j.radonc.2023.110078': {'nmax': 5, 'bewijs': ['treated with SABR for a maximum of 5 cranial or extracranial metastases in up to 3 different organs']},
    'doi.org/10.1007/s10147-026-02975-7': {'geen': True},
}


def titels_ophalen():
    want = {b[0].lower() for b in BESLUITEN}
    t = {}
    for j in range(1996, 2027):
        try:
            items = json.load(open(f'data/archief/screening/{j}.json'))['items']
        except FileNotFoundError:
            continue
        for it in items:
            dd = (it.get('doi') or '').lower()
            if dd in want:
                t.setdefault(dd, ((it.get('titel') or '').rstrip('.'), it.get('pmid')))
    return t


def vervang_eenmaal(tekst, oud, nieuw, wat):
    if nieuw in tekst:
        return tekst, False
    if tekst.count(oud) != 1:
        sys.exit(f'ANKER NIET EENDUIDIG: {wat}: {oud[:70]}')
    return tekst.replace(oud, nieuw), True


def main():
    titels = titels_ophalen()
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    d.setdefault('afkortingen', {}).setdefault('Clinical Cancer Research', 'Clin Cancer Res')

    # publicaties, op sorteersleutel achteraan in core of latest
    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            c[taal][p['lijst']].append([p['titel'], venue, url, p[taal], p['sk'], p['auteur'], p['score']])
        wijz.append(f"pub {p['doi']} ({p['lijst']})")

    # lim: aanvullingen in bestaande zinnen
    for taal in ('nl', 'en'):
        lim = c[taal]['lim']
        for oud, nieuw in LIM_AANVULLING[taal]:
            idx = [i for i, x in enumerate(lim) if oud in x or nieuw in x]
            if len(idx) != 1:
                sys.exit(f'ANKER NIET GEVONDEN: lim/{taal}: {oud[:60]}')
            s, g = vervang_eenmaal(lim[idx[0]], oud, nieuw, f'lim/{taal}')
            lim[idx[0]] = s
            if g:
                wijz.append(f'lim/{taal} aanvulling')
        anker, tekst = LIM_NIEUW[taal]
        if tekst not in lim:
            idx = [i for i, x in enumerate(lim) if x.startswith(anker)]
            if len(idx) != 1:
                sys.exit(f'ANKER NIET GEVONDEN: lim/{taal}: {anker}')
            lim.insert(idx[0] + 1, tekst)
            wijz.append(f'lim/{taal} nieuw')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, besluit, reden in BESLUITEN:
        if doi.lower() in al:
            continue
        titel, pmid = titels.get(doi.lower(), ('', None))
        rec = {'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': KAART if besluit != 'afgewezen' or 'verkeerde' not in reden else None,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmid:
            rec['pmid'] = str(pmid)
        g.append(rec)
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
