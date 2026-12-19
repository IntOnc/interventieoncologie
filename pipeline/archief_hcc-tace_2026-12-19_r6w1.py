#!/usr/bin/env python3
# Archiefronde 2026-12-19 22:01, kaart hcc-tace (ronde 6, werker 1): de laatste 21 open niveau-A-items van 2021
# en de eerste 19 van 2020, na de eerdere hcc-tace-scripts van 2026-12-19.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2020.json; volledige teksten waren
# voor de opgenomen items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord.
# Sorteersleutel: publicatiemaand staat niet in de bestanden, dus JJJJ01 (niet geschat).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='chir',
         titel='A systematic review and meta-analysis of adjuvant transarterial chemoembolization after curative resection for patients with hepatocellular carcinoma',
         tijdschrift='HPB', jaar=2020, doi='10.1016/j.hpb.2019.12.013', sk=202001, auteur='Chen et al.',
         score={'d': 'meta', 'n': 11165, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='postoperatieve adjuvante TACE tegenover resectie alleen',
         nl='<b>Opzet:</b> systematische review en meta-analyse (tot juli 2019) van 40 studies (10 gerandomiseerde en 30 niet-gerandomiseerde) met 11.165 patiënten: postoperatieve adjuvante TACE tegen resectie alleen na curatieve resectie van HCC; eindpunten totale en ziektevrije overleving, met subgroepen naar tumorgrootte, aantal haarden en microvasculaire invasie. <b>Resultaten:</b> gepoold langere totale overleving met adjuvante TACE (HR 0,71; 95%-BI 0,65 tot 0,77); bij tumoren groter dan 5 cm en bij meerdere haarden betere totale en ziektevrije overleving. Zonder microvasculaire invasie geen langere totale overleving (HR 1,14; 95%-BI 0,85 tot 1,53; p=0,370) en zelfs een kortere ziektevrije overleving dan na resectie alleen (HR 1,20; 95%-BI 1,03 tot 1,39; p=0,002). <b>Betekenis:</b> adjuvante TACE lijkt alleen zinvol bij een hoog recidiefrisico en kan bij een laag risico het recidief bevorderen, in lijn met Feng et al. (Front Oncol 2023). Het gepoolde voordeel rust vooral op niet-gerandomiseerde studies; de latere fase 3-trial bij TNM-stadium I tot II vond geen voordeel (Ma et al., Hepatology 2025). De heterogeniteit staat niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis (to July 2019) of 40 studies (10 randomised and 30 non-randomised) with 11,165 patients: postoperative adjuvant TACE versus resection alone after curative resection of HCC; endpoints overall and disease-free survival, with subgroups by tumour size, number of nodules and microvascular invasion. <b>Results:</b> pooled longer overall survival with adjuvant TACE (HR 0.71; 95% CI 0.65 to 0.77); with tumours larger than 5 cm and with multiple nodules better overall and disease-free survival. Without microvascular invasion no longer overall survival (HR 1.14; 95% CI 0.85 to 1.53; p=0.370) and even shorter disease-free survival than after resection alone (HR 1.20; 95% CI 1.03 to 1.39; p=0.002). <b>Significance:</b> adjuvant TACE appears useful only at high recurrence risk and may promote recurrence at low risk, in line with Feng et al. (Front Oncol 2023). The pooled benefit rests mainly on non-randomised studies; the later phase 3 trial in TNM stage I to II found no benefit (Ma et al., Hepatology 2025). Heterogeneity is not reported in the abstract.',
         vgl_nl='Over 40 studies (10 RCT\'s; 11.165 patiënten) langere totale overleving met adjuvante TACE (HR 0,71), maar zonder microvasculaire invasie niet (HR 1,14) en kortere ziektevrije overleving (HR 1,20); overwegend niet gerandomiseerd.',
         vgl_en='Across 40 studies (10 RCTs; 11,165 patients) longer overall survival with adjuvant TACE (HR 0.71), but not without microvascular invasion (HR 1.14), with shorter disease-free survival (HR 1.20); mostly non-randomised.',
         pop={'geen': True, 'bewijs': ['adjuvant transarterial chemoembolization after curative resection for patients with hepatocellular carcinoma'], 'door': DOOR}),
    dict(lijst='latest', groep='b',
         titel='Comparison of Partial Hepatectomy and Transarterial Chemoembolization in Intermediate-Stage Hepatocellular Carcinoma: A Systematic Review and Meta-Analysis',
         tijdschrift='Liver Cancer', jaar=2020, doi='10.1159/000505093', sk=202001, auteur='Labgaa et al.',
         score={'d': 'meta', 'n': 1730, 'cmp': 1},
         vs=['tace', 'chirurgie'], vsreden='partiële hepatectomie tegenover TACE bij intermediair HCC (BCLC B)',
         nl='<b>Opzet:</b> systematische review en meta-analyse volgens PRISMA van zeven studies die partiële hepatectomie en TACE vergeleken bij intermediair HCC, met alleen patiënten in BCLC-stadium B (1730: 750 na hepatectomie, 980 na TACE); primair eindpunt totale overleving, secundair sterfte binnen 90 dagen na de ingreep. <b>Resultaten:</b> langere overleving na hepatectomie (gepoolde time ratio 1,91; 95%-BI 1,24 tot 2,94; p<0,001); overleving na 1, 3 en 5 jaar 85%, 60% en 42% na hepatectomie tegen 73%, 60% en 20% na TACE. Sterfte na de ingreep gelijk: 3,7% tegen 3,4% (TR 0,95; 95%-BI 0,17 tot 5,50; p=0,879). <b>Betekenis:</b> bij resectabel intermediair HCC hangt hepatectomie samen met een langere overleving dan TACE, zonder hogere vroege sterfte. Niet gerandomiseerd: hepatectomie kreeg vermoedelijk de fittere patiënten met minder tumorlast; de grotere meta-analyse van Bogdanovic et al. (Int J Surg 2023) wijst dezelfde kant op.',
         en='<b>Design:</b> systematic review and meta-analysis following PRISMA of seven studies comparing partial hepatectomy and TACE in intermediate-stage HCC, including only patients in BCLC stage B (1730: 750 after hepatectomy, 980 after TACE); primary endpoint overall survival, secondary 90-day postprocedural mortality. <b>Results:</b> longer survival after hepatectomy (pooled time ratio 1.91; 95% CI 1.24 to 2.94; p<0.001); survival at 1, 3 and 5 years 85%, 60% and 42% after hepatectomy versus 73%, 60% and 20% after TACE. Postprocedural mortality similar: 3.7% versus 3.4% (TR 0.95; 95% CI 0.17 to 5.50; p=0.879). <b>Significance:</b> in resectable intermediate HCC, hepatectomy is associated with longer survival than TACE, without higher early mortality. Not randomised: hepatectomy probably went to fitter patients with less tumour burden; the larger meta-analysis by Bogdanovic et al. (Int J Surg 2023) points the same way.',
         vgl_nl='Zeven studies, 1730 patiënten in BCLC B: langere overleving na hepatectomie (TR 1,91), 5-jaarsoverleving 42% tegen 20%; sterfte na de ingreep 3,7% tegen 3,4%; niet gerandomiseerd.',
         vgl_en='Seven studies, 1730 patients in BCLC B: longer survival after hepatectomy (TR 1.91), 5-year survival 42% versus 20%; postprocedural mortality 3.7% versus 3.4%; not randomised.',
         pop={'geen': True, 'bewijs': ['Only patients of BCLC-B stage were included in the analyses'], 'door': DOOR}),
]

# (groep-id, vgl-paar, veld, taal, oude tekst (deel) of None voor een nieuw veld, nieuwe tekst)
VERVANG = [
    # 1. conclusie adjuvante/preoperatieve TACE: meta-analyse Chen et al. laat gepoolde winst zien, maar alleen bij hoog risico
    ('chir', 'tace+chirurgie|chirurgie', 'k', 'nl',
     'Adjuvante of preoperatieve TACE gaf in de grootste RCT en de meta-analyse geen langere overleving.',
     'Adjuvante TACE gaf in de grootste RCT geen langere overleving en lijkt alleen bij een hoog recidiefrisico te helpen; preoperatieve TACE gaf in een meta-analyse geen winst.'),
    ('chir', 'tace+chirurgie|chirurgie', 'k', 'en',
     'Adjuvant or preoperative TACE gave no longer survival in the largest RCT and the meta-analysis.',
     'Adjuvant TACE gave no longer survival in the largest RCT and appears to help only at high recurrence risk; preoperative TACE gave no gain in a meta-analysis.'),
    # 2. overleving adjuvante TACE: meta-analyse Chen et al., HPB 2020
    ('chir', 'tace+chirurgie|chirurgie', 'o', 'nl',
     'Adjuvant: recidiefvrije HR 0,88 en totale HR 1,06 (Ma et al., Hepatology 2025); bij een portatrombus',
     'Adjuvant: recidiefvrije HR 0,88 en totale HR 1,06 (Ma et al., Hepatology 2025); over 40 overwegend niet-gerandomiseerde studies totale overleving HR 0,71, maar zonder microvasculaire invasie HR 1,14 en een kortere ziektevrije overleving (HR 1,20; Chen et al., HPB 2020); bij een portatrombus'),
    ('chir', 'tace+chirurgie|chirurgie', 'o', 'en',
     'Adjuvant: recurrence-free HR 0.88 and overall HR 1.06 (Ma et al., Hepatology 2025); with portal vein thrombus',
     'Adjuvant: recurrence-free HR 0.88 and overall HR 1.06 (Ma et al., Hepatology 2025); across 40 mostly non-randomised studies overall survival HR 0.71, but without microvascular invasion HR 1.14 and shorter disease-free survival (HR 1.20; Chen et al., HPB 2020); with portal vein thrombus'),
    # 3. belasting resectie tegen TACE bij BCLC B: vroege sterfte gelijk (Labgaa et al., Liver Cancer 2020)
    ('b', 'tace|chirurgie', 'b', 'nl', None,
     'Sterfte binnen 90 dagen gelijk: 3,7% na resectie tegen 3,4% na TACE (zeven studies, 1730 patiënten; Labgaa et al., Liver Cancer 2020).'),
    ('b', 'tace|chirurgie', 'b', 'en', None,
     'Mortality within 90 days similar: 3.7% after resection versus 3.4% after TACE (seven studies, 1730 patients; Labgaa et al., Liver Cancer 2020).'),
]

BESLUITEN = {
 # opgenomen
 '10.1016/j.hpb.2019.12.013': ('opgenomen', 'meta-analyse 40 studies (10 RCTs, 11165) adjuvante TACE na resectie: OS HR 0,71 gepoold, zonder MVI OS HR 1,14 en DFS slechter (HR 1,20); eerste meta-analyse van adjuvante TACE op de pagina, met ongunstige subgroep; abstract in screening deels afgekapt (DFS-HR overall ontbreekt)'),
 '10.1159/000505093': ('opgenomen', 'meta-analyse zeven studies, 1730 BCLC B: hepatectomie langere OS dan TACE (TR 1,91; 5 jaar 42 tegen 20%), 90-dagensterfte gelijk (3,7 tegen 3,4%); voegt de vroege sterfte toe aan de vergelijking, Bogdanovic et al. 2023 (groter) staat al op de pagina; screening n=980 is alleen de TACE-arm'),
 # 2021
 '10.1016/j.ejrad.2021.109768': ('afgewezen', 'zwak bewijs: PBV-cone-beam-CT tegen alleen DSA bij DEB-TACE, gematcht 28 tegen 28; technisch detail, alleen minder sessies (2 tegen 3)'),
 '10.3390/jcm10040713': ('afgewezen', 'beeldvorming: CBCT-perfusie voor responsvoorspelling (42), geen behandelvergelijking'),
 '10.1159/000515896': ('gezien_archief', 'retrospectief multicenter (208, IPW) vroege lenvatinib tegen TACE bij BCLC B buiten up-to-7: HR 0,230 (95%-BI 0,059 tot 0,904) alleen univariaat gewogen, breed interval; lenvatinib- en TACE-strategieen bij TACE-ongeschikt HCC staan op de pagina (Giannini et al., Liver Cancer 2026)'),
 '10.1186/s12957-021-02199-1': ('afgewezen', 'buiten IR: ALPPS bij solitair HCC >=10 cm (20 patienten), TACE alleen als gematchte controle'),
 '10.3390/life11070600': ('afgewezen', 'zwak bewijs: Oncozene tegen LC-beads bij DEB-TACE, 23 tegen 24 patienten, eencentrum; volledige tekst nagelezen'),
 '10.21037/hbsn.2020.03.14': ('gezien_archief', 'retrospectief PSM drie centra FOLFOX-TAI tegen TACE en sorafenib bij BCLC C; hoort bij haic-hcc, de RCT Li et al. (JCO 2022) staat op de pagina'),
 '10.1159/000515865': ('afgewezen', 'zwak bewijs: LEN-TACE tegen lenvatinib, PSM 19 tegen 19'),
 '10.21037/atm-20-7037': ('afgewezen', 'zwak bewijs: sintilimab plus TKI, TACE-subgroep 14 tegen 22, geen verschil in PFS (p=0,73)'),
 '10.1002/jgh3.12573': ('afgewezen', 'zwak bewijs: cisplatine-TAI plus TACE tegen TACE, historisch cohort 44 tegen 24, surrogaateindpunt intrahepatisch recidief'),
 '10.1016/j.hpb.2021.09.005': ('gezien_archief', 'retrospectief twee centra PSM (106 paren) adjuvante TACE bij HCC met galwegtrombus: OS en DFS beter (p=0,039 en 0,013), geen absolute cijfers; nichepopulatie; meta-analyse Chen et al. (HPB 2020) dekt adjuvante TACE bij hoog risico; mogelijk overlap met eerder BDTT-cohort van dezelfde groep (10.1245/s10434-019-07223-z)'),
 '10.14218/jcth.2020.00188': ('afgewezen', 'zwak bewijs: resectie tegen CyberKnife-SBRT plus TACE bij groot HCC, PSM 36 paren, geen verschil (OS p=0,143)'),
 '10.3389/fmolb.2021.633590': ('afgewezen', 'predictiemodel voor vroege TACE-refractairheid, geen behandelvergelijking'),
 '10.1007/s00261-021-03349-5': ('afgewezen', 'zwak bewijs: TACE plus PEI tegen TACE bij portatrombus, 33 tegen 97, retrospectief; portatrombus buiten de indicatie'),
 '10.1016/j.hbpd.2020.12.018': ('gezien_archief', 'eencentrum retrospectief PSM (255, 93 met adjuvante TACE) bij HCC >=10 cm: 5-jaars RFS 28,8 tegen 17,6% en OS 42,5 tegen 25,0% na PSM; past in de hoog-risicosubgroep van de meta-analyse Chen et al. (HPB 2020), die nu op de pagina staat'),
 '10.1111/hepr.13708': ('gezien_archief', 'multicenter retrospectief PSM raltitrexed-TACE tegen lobaplatine plus pirarubicine: OS 10,0 tegen 7,0 mnd; keuze cytostaticum met controle-arm buiten de Europese praktijk; ACE 500 en idarubicine-RCT staan op de pagina'),
 '10.1186/s12885-021-08843-z': ('afgewezen', 'prognostische biomarker (gamma-GT) voor winst van adjuvante TACE, subgroepanalyse'),
 '10.1016/j.jvir.2021.12.023': ('afgewezen', 'correspondentie (auteursantwoord), geen data'),
 '10.1016/j.jvir.2021.12.024': ('afgewezen', 'correspondentie (auteursantwoord), geen data'),
 '10.1016/j.jvir.2021.09.026': ('afgewezen', 'correspondentie (brief), geen data'),
 '10.1016/j.jvir.2021.10.040': ('afgewezen', 'correspondentie (brief), geen data'),
 '10.2147/rmhp.s316740': ('afgewezen', 'prognostische biomarker (SIRI) bij TACE, geen behandelvergelijking'),
 # 2020
 '10.1007/s00270-019-02392-6': ('gezien_archief', 'meta-analyse 26 studies (6 RCTs, 7817) adjuvante TACE na resectie: 1-jaarsoverleving OR 2,53, winst vooral bij MVI; zelfde vraag als Chen et al. (HPB 2020, 40 studies, 10 RCTs, met ongunstige subgroep zonder MVI), die is opgenomen'),
 '10.1177/1756284820977693': ('gezien_archief', 'meta-analyse 24 studies (6977) adjuvante TACE: OS HR 0,67, winst bij meerdere haarden, MVI en portatrombus, niet bij HCC >=5 cm; overlapt met Chen et al. (HPB 2020, groter), die is opgenomen'),
 '10.1111/jgh.15180': ('gezien_archief', 'meta-analyse 1 RCT en 8 retrospectieve studies (3868) TACE plus sorafenib tegen sorafenib: OS HR 0,74; de fase 3-RCT SELECT (Liver Cancer 2025, ITT niet significant) staat op de pagina en weegt zwaarder'),
 '10.14701/ahbps.2020.24.3.243': ('gezien_archief', 'meta-analyse vijf observationele studies (1422) resectie tegen TACE bij portatrombus: HR 1,64 in nadeel van TACE; portatrombus buiten de indicatie van TACE, niet gecorrigeerd voor selectie'),
 '10.1007/s00330-020-06900-y': ('gezien_archief', 'meta-onderzoek: van 67 geregistreerde TACE-RCTs had 39% openbare resultaten; geen klinische uitkomst, wel relevant voor publicatiebias in de meta-analyses op de pagina (signalering); screening rct onjuist'),
 '10.21037/atm.2020.02.125': ('gezien_archief', 'meta-analyse 23 overwegend Chinese studies (1342) TACE plus apatinib tegen TACE: 1-jaarsoverleving OR 2,284; kwaliteit van de kleine trials onduidelijk; de multicenter-RCT apatinib (BMC Medicine 2025) en Peng et al. (14 RCTs, Cancers 2025) staan op de pagina'),
 '10.3348/kjr.2020.0325': ('afgewezen', 'predictiemodel beeldvorming bij solitair klein HCC na TACE (750), geen behandelvergelijking; screening rct onjuist'),
 '10.1007/s10620-020-06384-2': ('afgewezen', 'prognostisch nomogram (ALBI) bij TACE, geen behandelvergelijking; screening rct onjuist'),
 '10.3748/wjg.v26.i27.3975': ('gezien_archief', 'eencentrum RCT (117) TACE/HAIC met of zonder oraal S-1: geen verschil in PFS (5,0 tegen 4,4 mnd) of OS; beide armen TACE plus HAIC, geen vraag van deze pagina; hoort eerder bij haic-hcc'),
 '10.4103/jcrt.jcrt_504_19': ('gezien_archief', 'meta-analyse zes RCTs DEB-TACE tegen cTACE: geen verschil, maar geen effectmaten in het abstract; PRECISION V, JIVROSG-1302 en Zhou et al. 2024 staan op de pagina'),
 '10.1371/journal.pone.0230879': ('afgewezen', 'prognostische ontstekingsindices bij TACE (meta-analyse), geen behandelvergelijking'),
 '10.1186/s40644-019-0282-9': ('afgewezen', 'diagnostiek: DWI/ADC voor rest-HCC na TACE (meta-analyse), geen behandeluitkomst'),
 '10.1016/j.jvir.2020.04.017': ('gezien_archief', 'eencentrum cohort (726, BCLC B, Child-Pugh A): initiele en beste respons na herhaalde TACE beide prognostisch (HR 0,638 en 0,304); responsbeoordeling, geen behandelkeuze; screening prosp onjuist (retrospectief)'),
 '10.1245/s10434-020-08699-w': ('gezien_archief', 'eencentrum RCT (114) adjuvante transarteriele infusie (TAI, geen embolisatie) na hepatectomie: geen verschil in RFS of OS; consistent met de fase 3-RCT Ma et al. (Hepatology 2025) op de pagina; TAI is geen TACE'),
 '10.1002/14651858.cd009498.pub4': ('afgewezen', 'buiten kaart: levermetastasen (een RCT van 61 patienten met colorectale metastasen), geen HCC'),
 '10.1097/meg.0000000000001629': ('afgewezen', 'prognostische biomarker (NLR) bij neoadjuvante TACE (73 tegen 368, geen verschil in overleving)'),
 '10.1177/1533033820965587': ('afgewezen', 'zwak bewijs: TACE plus anlotinib tegen TACE, eencentrum retrospectief 36 tegen 46, niet gecorrigeerd'),
}


def main():
    titels, pmids = {}, {}
    for j in (2020, 2021):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            doi = (it.get('doi') or '').lower()
            if doi in BESLUITEN:
                titels.setdefault(doi, it['titel'].rstrip('.'))
                if it.get('pmid'):
                    pmids.setdefault(doi, str(it['pmid']))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'GEEN SCREENINGRECORD: {ontbreekt}')

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
    bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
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
        cur = vs.get(veld)
        if cur and nieuw in cur:
            continue
        if oud is None:
            if cur:
                sys.exit(f'VELD BESTAAT AL (verse inhoud lezen): {gid}/{paar}/{veld}/{taal}: {cur[:80]}')
            vs[veld] = nieuw
        else:
            if not cur or oud not in cur:
                sys.exit(f'ANKER NIET GEVONDEN: {gid}/{paar}/{veld}/{taal}: {oud[:60]}')
            vs[veld] = cur.replace(oud, nieuw, 1)
        wijz.append(f'res_groepen/{gid}/vgl_sam/{paar}/{veld}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        rec = {'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if doi in pmids:
            rec['pmid'] = pmids[doi]
        g.append(rec)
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
