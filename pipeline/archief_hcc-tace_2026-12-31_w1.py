#!/usr/bin/env python3
# Archiefronde 2026-12-31, kaart hcc-tace (werker 1): de 40 open niveau-A-items van 2004 (7), 2003 (18) en 2002 (15).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2003.json en 2002.json (PubMed);
# volledige tekst was voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord.
# Sorteersleutel: maand niet in de bestanden, geschat uit PMID-volgorde en nummer van het blad.
import json, re, sys

DATUM = '2026-12-31'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Chemoembolization of hepatocellular carcinoma: results of a metaanalysis.',
         tijdschrift='American Journal of Clinical Oncology', jaar=2003, doi='10.1097/01.coc.0000020588.20717.bb',
         sk=200308, auteur='Geschwind et al.',
         score={'d': 'meta_rct', 'n': 268, 'cmp': 1},
         vs=['tace', 'conservatief'], vsreden='TACE tegenover ondersteunende zorg, meta-analyse van gerandomiseerde trials', groep='b',
         nl='<b>Opzet:</b> meta-analyse (Peto-methode, intention-to-treat) van gerandomiseerde trials die TACE vergelijken met ondersteunende zorg bij niet-resectabel HCC; MEDLARS-zoekopdracht 1970 tot 2002; van 1.100 treffers voldeden vier trials aan de inclusiecriteria, samen 268 patiënten; primair eindpunt het aandeel patiënten in leven na 3 en 6 maanden. <b>Resultaten:</b> de odds ratio voor overleving na 3 maanden was 1,31 (95%-BI 0,66 tot 2,58) en na 6 maanden 0,91 (95%-BI 0,49 tot 1,68); beide niet significant, dus geen overlevingsvoordeel van embolisatie tegenover ondersteunende zorg. <b>Betekenis:</b> een negatieve poolinganalyse, in tegenspraak met de meta-analyse in Hepatology 2003 en de Lancet-trial uit 2002 elders op deze pagina. De auteurs noemen de gegevens uit de trials van slechte kwaliteit en de aantallen te klein voor een betrouwbare conclusie; de eindpunten na 3 en 6 maanden zijn bovendien kort voor een effect op overleving. ',
         en='<b>Design:</b> meta-analysis (Peto method, intention to treat) of randomised trials comparing TACE with supportive care in unresectable HCC; MEDLARS search 1970 to 2002; of 1,100 citations four trials met the inclusion criteria, 268 patients in total; primary outcome the proportion of patients alive at 3 and 6 months. <b>Results:</b> the odds ratio for survival at 3 months was 1.31 (95% CI 0.66 to 2.58) and at 6 months 0.91 (95% CI 0.49 to 1.68); both not significant, so no survival advantage of embolisation over supportive care. <b>Meaning:</b> a negative pooled analysis, contradicting the 2003 meta-analysis in Hepatology and the 2002 Lancet trial elsewhere on this page. The authors call the trial data of poor quality and the numbers too small for a reliable conclusion; the 3 and 6 month end points are also short for an effect on survival. ',
         vgl_nl='Meta-analyse van vier RCT\'s (268 patiënten): geen verschil in overleving na 3 en 6 maanden (OR 1,31 en 0,91; beide niet significant); auteurs noemen de trialdata van slechte kwaliteit.',
         vgl_en='Meta-analysis of four RCTs (268 patients): no difference in survival at 3 and 6 months (OR 1.31 and 0.91; both not significant); the authors call the trial data of poor quality.',
         pop={'geen': True, 'bewijs': ['patients with unresectable hepatocellular carcinoma'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Therapeutic efficacy of transcatheter arterial chemoembolization as compared with hepatic resection in hepatocellular carcinoma patients with compensated liver function in a hepatitis B virus-endemic area: a prospective cohort study.',
         tijdschrift='Journal of Clinical Oncology', jaar=2002, doi='10.1200/jco.2002.02.013',
         sk=200211, auteur='Lee et al.',
         score={'d': 'prosp', 'n': 182, 'cmp': 1},
         vs=['tace', 'chirurgie'], vsreden='TACE tegenover resectie bij operabel HCC, prospectief cohort', groep='b',
         nl='<b>Opzet:</b> prospectief cohort in een HBV-endemisch gebied (inclusie januari 1993 tot december 1994) bij 182 patiënten met operabel HCC (Child-Pugh A, UICC T1-3N0M0): na een eerste TACE met lipiodol-CT kregen 91 patiënten een resectie en 91, die de operatie weigerden, herhaalde TACE; gestratificeerd naar tumorstadium (UICC en CLIP) en lipiodolretentie; mediane follow-up 83 maanden. <b>Resultaten:</b> op 31 december 2000 waren 48 patiënten uit de resectiegroep en 68 uit de TACE-groep overleden. De overleving was na resectie significant hoger bij UICC T1-2N0M0 (p=0,0058) en CLIP 0 (p=0,0027), maar niet bij UICC T3N0M0 (p=0,7512) of CLIP 1-2 (p=0,5366); bij UICC T1-2N0M0 met compacte lipiodolretentie was het verschil niet significant (p=0,0596). <b>Betekenis:</b> resectie gaf bij vroeg HCC een betere overleving; TACE gaf bij uitgebreidere tumoren en goede leverfunctie een vergelijkbare overleving. Niet gerandomiseerd: de TACE-groep bestond uit patiënten die de operatie weigerden, de stratificatie corrigeert niet voor alle verschillen, hazard ratio\'s en percentages ontbreken in het abstract en de subgroepanalyses zijn niet gecorrigeerd voor meervoudig toetsen.',
         en='<b>Design:</b> prospective cohort in a hepatitis B endemic area (enrolment January 1993 to December 1994) of 182 patients with operable HCC (Child-Pugh A, UICC T1-3N0M0): after an initial TACE with lipiodol CT, 91 patients underwent resection and 91, who refused surgery, received repeated TACE; stratified by tumour stage (UICC and CLIP) and lipiodol retention pattern; median follow-up 83 months. <b>Results:</b> on 31 December 2000, 48 patients in the resection group and 68 in the TACE group had died. Survival was significantly higher after resection in UICC T1-2N0M0 (p=0.0058) and CLIP 0 (p=0.0027), but not in UICC T3N0M0 (p=0.7512) or CLIP 1-2 (p=0.5366); in UICC T1-2N0M0 with compact lipiodol retention the difference was not significant (p=0.0596). <b>Meaning:</b> resection gave better survival in early HCC; TACE gave comparable survival in more extensive tumours with good liver function. Not randomised: the TACE group consisted of patients who refused surgery, stratification does not correct for all differences, hazard ratios and percentages are not in the abstract and the subgroup analyses are not corrected for multiple testing.',
         vgl_nl='Prospectief cohort (182 patiënten, Child-Pugh A): resectie beter bij UICC T1-2 (p=0,0058) en CLIP 0 (p=0,0027); geen verschil bij UICC T3 (p=0,7512) of CLIP 1-2 (p=0,5366); niet gerandomiseerd.',
         vgl_en='Prospective cohort (182 patients, Child-Pugh A): resection better in UICC T1-2 (p=0.0058) and CLIP 0 (p=0.0027); no difference in UICC T3 (p=0.7512) or CLIP 1-2 (p=0.5366); not randomised.',
         pop={'geen': True, 'bewijs': ['182 patients with operable HCC (Child-Pugh class A and International Union Against Cancer [UICC] stage T1-3N0M0) were enrolled'], 'door': DOOR}),
]

# Twee bestaande populatie-items zonder nagekeken populatie op deze kaart (de overige staan al handmatig vast).
POP_BESTAAND = {
    'doi.org/10.1002/1097-0142(19941101)74:9<2449::aid-cncr2820740910>3.0.co;2-4':
        {'geen': True, 'bewijs': ['All had a pathologic verification of HCC. Clinically, all of the patients were considered inoperable.'], 'door': DOOR},
    'doi.org/10.1007/bf00687096':
        {'geen': True, 'bewijs': ['289 patients were entered in the trial'], 'door': DOOR},
}

# (groep, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    ('b', 'tace|conservatief', 'o', 'nl',
     'Eur J Cancer 2008).',
     'Eur J Cancer 2008). Een eerdere meta-analyse van vier RCT\'s (268 patiënten) vond geen verschil in overleving na 3 en 6 maanden (OR 1,31 en 0,91; Geschwind et al., Am J Clin Oncol 2003).'),
    ('b', 'tace|conservatief', 'o', 'en',
     'Eur J Cancer 2008).',
     'Eur J Cancer 2008). An earlier meta-analysis of four RCTs (268 patients) found no difference in survival at 3 and 6 months (OR 1.31 and 0.91; Geschwind et al., Am J Clin Oncol 2003).'),
    ('b', 'tace|chirurgie', 'o', 'nl',
     'Zhong et al., PLoS One 2013).',
     'Zhong et al., PLoS One 2013); in een prospectief cohort (182 patiënten met operabel HCC; de TACE-groep weigerde operatie) was resectie beter bij UICC T1-2 (p=0,0058) maar was de overleving gelijk bij UICC T3 (p=0,7512; Lee et al., J Clin Oncol 2002).'),
    ('b', 'tace|chirurgie', 'o', 'en',
     'Zhong et al., PLoS One 2013).',
     'Zhong et al., PLoS One 2013); in a prospective cohort (182 patients with operable HCC; the TACE group refused surgery) resection was better in UICC T1-2 (p=0.0058) but survival was similar in UICC T3 (p=0.7512; Lee et al., J Clin Oncol 2002).'),
]

# Besluiten per PMID: (besluit, reden)
B = {
 '15026951': ('afgewezen', 'zwak bewijs: prognostische factoren na TACE (91 patiënten, epirubicine), geen vergelijking van behandelingen'),
 '15111346': ('afgewezen', 'zwak bewijs: 152 patiënten, vooral percutane azijnzuurinjectie (94) tegen TACE plus PAI (58); complete necrose als prognostische factor, geen vergelijking'),
 '14736521': ('afgewezen', 'prognosescore (137 patiënten, validatie 40), geen behandeleffect'),
 '15297587': ('afgewezen', 'buiten kaart: HAIC met poortsysteem, retrospectieve prognostische factoren; hoort bij haic-hcc'),
 '15069550': ('afgewezen', 'biomarker (serum VEGF) als prognostische factor, geen behandeleffect; n=80, mogelijk hetzelfde cohort als de RCT in Hepatology 2002 (10.1053/jhep.2002.33156) die al in core staat'),
 '15112309': ('afgewezen', 'diagnostiek (MR-spectroscopie), acht laesies voor en na TACE; geen klinische uitkomst'),
 '15237450': ('afgewezen', 'beeldvorming (MDCT na TACE, 32 patiënten) zonder klinische uitkomst'),
 '12902882': ('opgenomen', 'meta-analyse van vier RCT\'s (268 patiënten) TACE tegen ondersteunende zorg: OR overleving 1,31 na 3 en 0,91 na 6 maanden, niet significant; negatieve poolinganalyse als tegenwicht voor de meta-analyse in Hepatology 2003 (staat op de pagina); korte eindpunten, trialdata van slechte kwaliteit volgens auteurs'),
 '12921577': ('gezien_archief', 'kleine RCT (50, Chinees) HIFU plus TACE tegen TACE bij stadium IV, gemiddelde follow-up 8 maanden, geen aantal in overlevingsanalyse; de grotere RCT HIFU plus TACE (Eur J Cancer 2010) staat in latest'),
 '14696468': ('gezien_archief', 'RCT (82 patiënten) lage tegen conventionele cytostaticadosis bij TACE: geen verschil in overleving (p=0,883); embolisatie lijkt het werkzame deel, zoals ook de RCT van Shi et al. (J Natl Cancer Inst 2012) en de meta-analyse bland embolisatie tegen TACE (BMC Gastroenterol 2024) laten zien; beide staan in latest'),
 '15339557': ('afgewezen', 'buiten populatie: colorectale levermetastasen (39 patiënten), TACE plus traditionele Chinese geneeskunde'),
 '15703564': ('afgewezen', 'narratief jaaroverzicht (Curr Opin Gastroenterol), geen eigen getallen; opzet door screening onjuist als meta_rct gelabeld'),
 '12679900': ('afgewezen', 'narratieve review van RCT\'s naar adjuvante behandeling na resectie, geen getallen; adjuvante TACE-trials staan op de pagina'),
 '12786622': ('afgewezen', 'narratieve review (2003) van intra-arteriële behandelingen, geen getallen'),
 '12638036': ('afgewezen', 'serie van 21 patiënten met omentale collateralen (screening-n 1512 is de achtergrondpopulatie), geen vergelijking'),
 '12917041': ('afgewezen', 'zwak bewijs: niet gerandomiseerde vergelijking (58 tegen 118 patiënten) met TACE plus portale chemo-embolisatie, een verlaten techniek; alleen kortetermijnrespons'),
 '12918103': ('gezien_archief', 'niet gerandomiseerd (76 tegen 89) TACE plus radiotherapie: OS na 1, 3 en 5 jaar 64,0, 28,6 en 19,3% tegen 39,9, 9,5 en 7,2% (p=0,0001); de Cochrane-meta-analyse TACE plus 3D-conformele radiotherapie (10.1002/14651858.cd012244.pub2) en de RCT in JHEP Reports 2023 staan in latest'),
 '14581273': ('afgewezen', 'verouderde comparator: TACE plus percutane azijnzuurinjectie tegen herhaalde PAI (108 patiënten); geen standaardbehandeling meer'),
 '12809846': ('afgewezen', 'zwak bewijs: niet gerandomiseerd, controlegroep 16 patiënten die conservatief werden behandeld (selectie); de RCT van Llovet et al. (Lancet 2002) en de meta-analyses staan op de pagina'),
 '12894018': ('afgewezen', 'biomarker (AFP-mRNA in bloed), geen vergelijking van behandelingen'),
 '14562011': ('afgewezen', 'gemengde populatie (HCC en levermetastasen) en prognostische analyse van het postembolisatiesyndroom; geen vergelijking van behandelingen'),
 '12888922': ('afgewezen', 'eenarmig, 22 behandelde patiënten (kleiner dan 30), één partiële respons: TACE plus systemische chemotherapie en interferon niet aanbevolen'),
 '12902905': ('afgewezen', 'zwak bewijs: eenarmig (45 patiënten) 3D-conformele radiotherapie plus TACE, twee behandelingsgerelateerde sterfgevallen; RCT en Cochrane-meta-analyse voor TACE plus radiotherapie staan op de pagina'),
 '12757174': ('afgewezen', 'zwak bewijs: eencentrumserie (75 patiënten) zonder vergelijkingsarm, geselecteerde patiënten'),
 '14627512': ('afgewezen', 'zwak bewijs: serie van 34 patiënten (waarvan 6 met metastasen), follow-up 3 tot 15 maanden'),
 '12049862': ('gezien_archief', 'staat al in core (pubmed.ncbi.nlm.nih.gov/12049862, Llovet et al., Lancet 2002); screening-n 903 is het aantal beoordeelde patiënten, 112 werden gerandomiseerd'),
 '11833075': ('afgewezen', 'zwak bewijs: als gerandomiseerd beschreven maar ongelijke groepen (216 tegen 257), geen randomisatiemethode, percentages en p-waarden onleesbaar in abstract; dosisvraag (lipiodol) zonder verifieerbare getallen'),
 '12297475': ('afgewezen', 'surrogaateindpunt (T-celsubsets, 36 patiënten), geen klinische uitkomst'),
 '12063979': ('afgewezen', 'buiten kaart: adjuvante interferon bij HCV-positief HCC (46 patiënten), TACE plus ethanolinjectie in beide armen'),
 '12372721': ('afgewezen', 'narratieve review van adjuvante behandeling (Lancet Oncol 2002), geen getallen; adjuvante TACE-trials staan op de pagina'),
 '12113669': ('afgewezen', 'geen getallen: abstract noemt alleen "hoger" en "langer" voor hyperthermale lipiodol tegen chemo-embolisatie (131 patiënten); niet te verifiëren'),
 '12354839': ('afgewezen', 'narratief overzicht (J Vasc Interv Radiol 2002), geen getallen'),
 '12397119': ('afgewezen', 'editorial bij de twee trials in Hepatology en Lancet 2002 (beide staan in core), geen getallen'),
 '12472976': ('afgewezen', 'narratieve review (2002), geen getallen'),
 '12524642': ('afgewezen', 'narratieve review; titel noemt meta-analyse maar het abstract geeft geen gepoolde schatting of getallen (de meta-analyse met getallen is 10.1097/01.coc.0000020588.20717.bb)'),
 '12431969': ('opgenomen', 'prospectief vergelijkend cohort (182) TACE tegen resectie bij operabel HCC, Child-Pugh A, follow-up 83 maanden: resectie beter bij UICC T1-2 (p=0,0058) en CLIP 0, gelijk bij UICC T3 en CLIP 1-2; niet gerandomiseerd (TACE-groep weigerde operatie), subgroepen niet gecorrigeerd; nuanceert vgl TACE tegen chirurgie'),
 '12397120': ('afgewezen', 'zwak bewijs: eenarmig (56 patiënten) met historische controles: 3-jaarsoverleving 56% tegen 50% bij Child-Pugh A en HCC kleiner dan 5 cm, geen verbetering volgens auteurs; negatief maar niet te toetsen, het negatieve gerandomiseerde bewijs staat op de pagina'),
 '12354601': ('afgewezen', 'zwak bewijs: 69 patiënten, TACE plus ethanolinjectie tegen TACE, overleving niet significant verschillend; PEI is een verouderde techniek'),
 '12049535': ('afgewezen', 'prognostische vergelijking diffuus tegen focaal HCC na TACE (88 patiënten), geen vergelijking van behandelingen'),
 '11923610': ('afgewezen', 'buiten kaart: levertransplantatie na multimodaal protocol (43 getransplanteerd van 80 ingesloten), TACE is onderdeel en geen vergelijkingsarm; TACE voor transplantatie (meta-analyse) staat op de pagina'),
}

BEWEZEN_OP_PAGINA = {
 '12921577': ['10.1016/j.ejca.2010.06.015'],
 '14696468': ['10.1093/jnci/djs464', '10.1186/s12876-024-03282-z'],
 '12918103': ['10.1002/14651858.cd012244.pub2', '10.1016/j.jhepr.2023.100689'],
 '12049862': ['pubmed.ncbi.nlm.nih.gov/12049862'],
}


def main():
    ov = json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']
    items = {}
    for jaar in ('2002', '2003', '2004'):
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
    wijz = []

    # controle: elke publicatie die een reden noemt staat echt in core of latest
    pagina = {norm(r[2]) for k in ('core', 'latest') for r in c['nl'][k]}
    for pmid, refs in BEWEZEN_OP_PAGINA.items():
        for ref in refs:
            if not any(ref.lower() in u for u in pagina):
                sys.exit(f'NIET OP PAGINA: {pmid} noemt {ref}')

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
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

    for gid, paar, veld, taal, oud, nieuw in VERVANG:
        groep = next(g for g in c[taal]['res_groepen'] if g['id'] == gid)
        vs = groep['vgl_sam'][paar]
        cur = vs[veld]
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN: {gid}/{paar}/{veld}/{taal}: {oud[:60]}')
        vs[veld] = cur.replace(oud, nieuw, 1)
        wijz.append(f'res_groepen/{gid}/vgl_sam/{paar}/{veld}/{taal}')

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
        if doi:
            rec = {'doi': it['doi'], **rec}
        else:
            rec = {'pmid': pmid, **rec}
        g.append(rec)
        nieuw_n += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for k, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(k, v)
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten nieuw in gezien:', nieuw_n, 'van', len(B))


if __name__ == '__main__':
    main()
