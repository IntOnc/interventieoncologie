#!/usr/bin/env python3
# Archiefronde 2026-12-20, kaart hcc-tace (werker 1): de eerste 40 open niveau-A-items van 2018
# (hoogste score eerst), na de eerdere hcc-tace-scripts van 2026-12-19.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2018.json; volledige teksten waren
# voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord.
# Sorteersleutel: publicatiemaand staat niet in de bestanden, dus JJJJ01 (niet geschat).
import json, re, sys

DATUM = '2026-12-20'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='chir',
         titel='Systematic Review and Meta-Analysis of Posttransplant Hepatic Artery and Biliary Complications in Patients Treated With Transarterial Chemoembolization Before Liver Transplantation',
         tijdschrift='Transplantation', jaar=2018, doi='10.1097/tp.0000000000001936', sk=201801, auteur='Sneiders et al.',
         score={'d': 'meta', 'n': 1122, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='TACE voor levertransplantatie tegenover transplantatie zonder TACE: arteriële en biliaire complicaties',
         nl='<b>Opzet:</b> systematische review en meta-analyse van 14 retrospectieve studies (1122 patiënten met TACE) naar complicaties van de leverarterie en de galwegen na levertransplantatie voor HCC, met en zonder TACE vooraf; kwaliteit beoordeeld met de checklist van Downs en Black, random-effects-modellen. <b>Resultaten:</b> TACE voor de transplantatie ging samen met meer complicaties van de leverarterie na de transplantatie (trombose, stenose en (pseudo)aneurysma samen; OR 1,57; 95%-BI 1,09 tot 2,26; p=0,02). Voor trombose van de leverarterie alleen en voor galwegcomplicaties werd geen significant verband gevonden. <b>Betekenis:</b> wijst op een verhoogd risico op arteriële complicaties na overbrugging met TACE. Alleen retrospectieve studies, dus selectie (wie TACE kreeg) kan meespelen; heterogeniteit en absolute percentages staan niet in het abstract. Een later gematcht Europees cohort van dezelfde groep vond geen significant verschil (Sneiders et al., Br J Surg 2021).',
         en='<b>Design:</b> systematic review and meta-analysis of 14 retrospective studies (1122 patients with TACE) on hepatic artery and biliary complications after liver transplantation for HCC, with and without prior TACE; quality assessed with the Downs and Black checklist, random-effects models. <b>Results:</b> TACE before transplantation was associated with more hepatic artery complications after transplantation (thrombosis, stenosis and (pseudo)aneurysm combined; OR 1.57; 95% CI 1.09 to 2.26; p=0.02). No significant association was found for hepatic artery thrombosis alone or for biliary complications. <b>Significance:</b> suggests an increased risk of arterial complications after bridging with TACE. Retrospective studies only, so selection (who received TACE) may play a role; heterogeneity and absolute rates are not reported in the abstract. A later matched European cohort from the same group found no significant difference (Sneiders et al., Br J Surg 2021).',
         vgl_nl='TACE voor transplantatie: leverarteriecomplicaties vaker (OR 1,57; 95%-BI 1,09 tot 2,26; p=0,02), trombose alleen en galwegcomplicaties niet; 14 retrospectieve studies.',
         vgl_en='TACE before transplantation: hepatic artery complications more frequent (OR 1.57; 95% CI 1.09 to 2.26; p=0.02), thrombosis alone and biliary complications not; 14 retrospective studies.',
         pop={'geen': True, 'bewijs': ['Fourteen retrospective studies, representing 1122 TACE patients, met the inclusion criteria.'], 'door': DOOR}),
]

# (groep-id, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst)
VERVANG = [
    # 1. belasting TACE voor transplantatie: de ongunstige meta-analyse (Sneiders et al., Transplantation 2018) naast het latere gematchte cohort
    ('chir', 'tace+chirurgie|chirurgie', 'b', 'nl',
     'Voor transplantatie: leverarteriecomplicaties na de transplantatie niet vaker na TACE (OR 1,73; 95%-BI 0,82 tot 3,63; p=0,149), intraoperatieve ingrepen aan de leverarterie evenmin (OR 0,94; p=0,870); zes Europese centra, gematcht (Sneiders et al., Br J Surg 2021).',
     'Voor transplantatie: leverarteriecomplicaties na de transplantatie vaker na TACE over 14 retrospectieve studies (OR 1,57; 95%-BI 1,09 tot 2,26; p=0,02; Sneiders et al., Transplantation 2018), niet significant vaker in een later gematcht cohort uit zes Europese centra (OR 1,73; 95%-BI 0,82 tot 3,63; p=0,149), met evenveel intraoperatieve ingrepen aan de leverarterie (OR 0,94; p=0,870; Sneiders et al., Br J Surg 2021).'),
    ('chir', 'tace+chirurgie|chirurgie', 'b', 'en',
     'Before transplantation: hepatic artery complications after transplantation not more frequent after TACE (OR 1.73; 95% CI 0.82 to 3.63; p=0.149), nor intraoperative hepatic artery interventions (OR 0.94; p=0.870); six European centres, matched (Sneiders et al., Br J Surg 2021).',
     'Before transplantation: hepatic artery complications after transplantation more frequent after TACE across 14 retrospective studies (OR 1.57; 95% CI 1.09 to 2.26; p=0.02; Sneiders et al., Transplantation 2018), not significantly more frequent in a later matched cohort from six European centres (OR 1.73; 95% CI 0.82 to 3.63; p=0.149), with as many intraoperative hepatic artery interventions (OR 0.94; p=0.870; Sneiders et al., Br J Surg 2021).'),
]

BESLUITEN = {
 # opgenomen
 '10.1097/tp.0000000000001936': ('opgenomen', 'meta-analyse 14 retrospectieve studies (1122 TACE): TACE voor levertransplantatie gaat samen met meer leverarteriecomplicaties (OR 1,57; p=0,02); ongunstige uitkomst naast het latere gematchte cohort van dezelfde groep (Sneiders et al., Br J Surg 2021) dat geen significant verschil vond'),
 # gezien_archief
 '10.1186/s12885-018-4557-5': ('gezien_archief', 'eencentrum PSM resectie tegen TACE bij UICC T3 (244 paren): mediane OS 17,8 tegen 11,8 mnd; de meta-analyse van 14 studies bij groot HCC (Zhou et al., Ann Hepatol 2022) op de pagina dekt dit'),
 '10.1016/j.jvir.2017.11.033': ('gezien_archief', 'VA-cohort PSM TACE binnen 90 dagen na start sorafenib (232 van 4896): langere OS, sterk geselecteerde groep; abstract deels afgekapt; de fase 3-RCT STAH (Park et al., J Hepatol 2018, negatief voor OS) op de pagina weegt zwaarder'),
 '10.1200/jco.2018.36.4_suppl.206': ('gezien_archief', 'dubbel: congresabstract (ASCO GI 2018) van TACTICS, PFS 25,2 tegen 13,5 mnd; de volledige publicaties (Kudo et al., Gut 2020 en Liver Cancer 2022 met OS) staan op de pagina'),
 '10.1186/s12876-018-0849-0': ('gezien_archief', 'meta-analyse 27 overwegend niet-gerandomiseerde studies TACE plus sorafenib: TTP HR 0,66, OS niet significant (p=0,058); TACTICS, TACE-2 en Trovato et al. op de pagina wegen zwaarder'),
 '10.1634/theoncologist.2018-0305': ('gezien_archief', 'eencentrum PSM adjuvante TACE bij MVI (444 gematcht): winst alleen bij tumor tot 5 cm (5-jaars OS 72,4 tegen 50,9%), niet boven 5 cm; botst met Wei et al. (Cancer Commun 2018) en Chen et al. (HPB 2020) op de pagina, die winst juist bij grotere tumoren vinden; retrospectief, signalering'),
 '10.1016/j.amjsurg.2018.07.054': ('gezien_archief', 'prospectief niet-gerandomiseerd (200) adjuvante TACE bij MVI: OS beter (p=0,030), DFS niet; winst vooral boven 5 cm of multinodulair; in lijn met Wei et al. (RCT, Cancer Commun 2018) en Chen et al. (HPB 2020) op de pagina'),
 '10.2147/ott.s171612': ('gezien_archief', 'meta-analyse acht studies adjuvante chemotherapie of TACE bij portatrombus: TACE alleen winst in 1-jaarsoverleving; de RCT adjuvante TACE met sorafenib bij portatrombus (JAMA Surg 2024) op de pagina weegt zwaarder'),
 '10.1186/s12885-018-4696-8': ('gezien_archief', 'eencentrum PSM SBRT (35) tegen TACE (70): lokale controle na 1 jaar 84,8 tegen 82,9%, OS gelijk; klein; de meta-analyse van RCTs Kuehnle et al. (Cancer 2025) op de pagina weegt zwaarder'),
 '10.7150/jca.24250': ('gezien_archief', 'eencentrum PSM lang tegen kort TACE-interval (476): langere OS bij lang interval (14,2 tegen 9,1 mnd), alleen bij BCLC C; interval is uitkomst van respons en leverfunctie (omgekeerde causaliteit), hypothesegenererend'),
 '10.1016/j.dld.2018.03.006': ('gezien_archief', 'retrospectief PSM resectie tegen TACE buiten Milaan met portale hypertensie (193 gematcht): betere overleving na resectie alleen bij solitaire tumor; geen getallen voor OS in abstract; Bogdanovic et al. en Zhou et al. op de pagina dekken dit'),
 '10.1097/md.0000000000011800': ('gezien_archief', 'twee centra retrospectief, resectie tegen TACE bij BCLC B: resectie beter bij cumulatieve tumorgrootte onder 11 cm en minder dan vier haarden (HR 0,67); alleen multivariaat, geen matching; Bogdanovic et al. en Fukami et al. op de pagina'),
 '10.1186/s12885-018-4308-7': ('gezien_archief', 'Markov-kosteneffectiviteitsmodel sorafenib tegen TACE bij gevorderd HCC (China en VS); modelstudie, sorafenib niet meer de eerstelijnsstandaard'),
 '10.1016/j.avsg.2018.05.077': ('gezien_archief', 'prospectief cohort (253 patienten, 449 DEB-TACE) met Perclose-sluitsysteem: technisch succes 96%, punctieplaatscomplicaties 1,56%; eenarmig; toegang al gedekt door Zhang et al. (Eur Radiol 2022, transradiaal) op de pagina'),
 '10.1159/000487608': ('gezien_archief', 'Taiwanese consensus over DEBDOX-TACE, geen eigen data; regionaal; de internationale richtlijnen (EASL, AASLD, BCLC 2026) en PRECISION V op de pagina'),
 '10.1097/md.0000000000010940': ('gezien_archief', 'prospectief niet-gerandomiseerd (98) entecavir bij HBV-DNA-negatieve patienten rond TACE: HBV-reactivatie 5,9 tegen 23,4%; ondersteunende zorg, geen TACE-uitkomst; buiten de scope van de pagina'),
 # wacht_op_index
 '10.1016/j.jvir.2018.01.049': ('wacht_op_index', 'congresabstract (SIR 2018) pilot-RCT TACE met of zonder SBRT voor transplantatie: geen abstracttekst en geen PMID in de bestanden'),
 '10.1016/j.jvir.2018.01.556': ('wacht_op_index', 'congresabstract (SIR 2018) CTILC-cohort CalliSpheres DEB-TACE (367): geen abstracttekst en geen PMID in de bestanden'),
 # afgewezen
 '10.1016/j.hpb.2018.03.019': ('afgewezen', 'prognostische factor (voedingsindex PNI) bij HCC, geen TACE-vraag'),
 '10.1016/j.ajg.2018.02.002': ('afgewezen', 'zwak bewijs: drie antibiotica oraal tegen intraveneus rond TACE, geen arm zonder profylaxe, geen infecties, eindpunt laboratoriumwaarden; screening rct deels onjuist'),
 '10.1016/j.acra.2017.12.022': ('afgewezen', 'zwak bewijs: cone-beam-CT-navigatie (42 tegen 49), technische surrogaateindpunten (detectie, doorlichtingstijd), geen klinische uitkomst'),
 '10.18632/oncotarget.24029': ('afgewezen', 'zwak bewijs: eencentrum RCT (60) DEB-TACE plus cryoablatie tegen cryoablatie; klein en cryoablatie bij HCC geen gangbare optie; Peng et al. (JCO 2013, RFA met TACE) op de pagina'),
 '10.1016/j.phrs.2018.04.010': ('afgewezen', 'buiten IR: kruidenmiddel (Huaier) bij gastro-intestinale kanker, netwerk-meta-analyse'),
 '10.22034/apjcp.2018.19.8.2043': ('afgewezen', 'zwak bewijs: meta-analyse 12 Chinese RCTs TACE plus thalidomide, GRADE matig tot zeer laag; geen gangbare behandeling'),
 '10.4254/wjh.v10.i9.571': ('afgewezen', 'narratieve review HAIC tegen sorafenib, geen eigen data; screening rct onjuist'),
 '10.4251/wjgo.v10.i12.496': ('afgewezen', 'verkeerde interventie: poortaderstent met jodium-125 bij portatrombus, niet gerandomiseerd; screening rct onjuist'),
 '10.2147/ott.s182840': ('afgewezen', 'buiten IR: kruidenmiddel (cinobufotaline) bij TACE, meta-analyse van Chinese studies'),
 '10.1007/s11655-017-2426-8': ('afgewezen', 'buiten IR: kruidenmiddel (Aidi-injectie) bij leverkanker, meta-analyse van Chinese RCTs'),
 '10.1111/jgh.14152': ('afgewezen', 'verkeerde interventie: HAIC tegen sorafenib, geen TACE-arm (hoort bij haic-hcc)'),
 '10.4254/wjh.v10.i7.485': ('afgewezen', 'narratieve review ballon-geoccludeerde TACE, geen eigen data; screening rct onjuist'),
 '10.1016/j.phrs.2018.06.021': ('afgewezen', 'geen getallen: netwerk-meta-analyse cytostatica bij TACE plus sorafenib, alleen rangordes in het abstract'),
 '10.4103/jcrt.jcrt_1261_16': ('afgewezen', 'zwak bewijs: meta-analyse epirubicine bij TACE (10 studies), vergelijkingsarm onduidelijk in abstract; de RCT ACE 500 (Aramaki et al., Eur J Cancer 2021) op de pagina'),
 '10.1159/000493136': ('afgewezen', 'prognostische score (M-TACE), geen behandelvergelijking'),
 '10.3350/cmh.2017.0041': ('afgewezen', 'zwak bewijs: resectie tegen TACE plus radiotherapie bij portatrombus, 43 gematchte paren retrospectief; screening prosp onjuist'),
 '10.1186/s12885-018-4566-4': ('afgewezen', 'zwak bewijs: eenarmig cohort (99) CalliSpheres DEB-TACE, alleen respons volgens mRECIST'),
 '10.1155/2018/8632069': ('afgewezen', 'diagnostiek (CEUS na TACE), geen behandeluitkomst'),
 '10.3727/096504018x15223171140640': ('afgewezen', 'zwak bewijs: DEB-TACE bij ouderen (30) tegen middelbare leeftijd (61), respons als eindpunt'),
 '10.1159/000485471': ('afgewezen', 'narratieve review (niet-systematisch) over patientselectie voor TACE, geen eigen data; screening meta onjuist'),
 '10.1016/j.jvir.2018.07.030': ('afgewezen', 'prognostische biomarker (circulerende tumorcellen) bij TACE, geen behandelvergelijking'),
 '10.3760/cma.j.issn.0376-2491.2018.39.008': ('afgewezen', 'zwak bewijs: eencentrum Chinese RCT (160) bleomycine erbij bij TACE-refractair HCC; gangbaar alternatief is systemische therapie'),
}


def main():
    o = json.load(open('data/archief/overzicht.json'))
    titels, pmids = {}, {}
    for it in o['kaarten'][KAART]['kandidaten']:
        doi = (it.get('doi') or '').lower()
        if doi in BESLUITEN:
            titels.setdefault(doi, (it.get('titel') or '').rstrip('.'))
            if it.get('pmid'):
                pmids.setdefault(doi, str(it['pmid']))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'GEEN OVERZICHTSRECORD: {ontbreekt}')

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
        if not cur or oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN (verse inhoud lezen): {gid}/{paar}/{veld}/{taal}: {oud[:60]}')
        vs[veld] = cur.replace(oud, nieuw, 1)
        wijz.append(f'res_groepen/{gid}/vgl_sam/{paar}/{veld}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        rec = {'doi': doi, 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': KAART,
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
    from collections import Counter
    print('besluiten:', len(BESLUITEN), dict(Counter(b for b, _ in BESLUITEN.values())))


if __name__ == '__main__':
    main()
