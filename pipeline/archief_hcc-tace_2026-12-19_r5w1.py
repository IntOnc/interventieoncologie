#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-tace (ronde 5, werker 1): de volgende 40 open niveau-A-items van 2023,
# na archief_hcc-tace_2026-12-19.py, _w2b.py, _r2.py, _r3w1.py en _r4w1.py.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2023.json; volledige teksten waren
# voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord (PubMed).
# Sorteersleutel: maand niet in de bestanden, geschat uit de PMID-volgorde.
# Populatie: alle publicaties in core en latest van hcc-tace staan al in pipeline/populatie-correcties.json
# (geen 'auto' meer over; alleen richtlijnen en lopende studies, zonder populatie); alleen de nieuwe is toegevoegd.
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
         titel='Adjuvant TACE may not improve recurrence-free or overall survival in HCC patients with low risk of recurrence after hepatectomy',
         tijdschrift='Frontiers in Oncology', jaar=2023, doi='10.3389/fonc.2023.1104492', sk=202306, auteur='Feng et al.',
         score={'d': 'retro', 'n': 489, 'mc': 1, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='adjuvante TACE na hepatectomie tegenover geen adjuvante behandeling bij laag recidiefrisico',
         nl='<b>Opzet:</b> retrospectieve studie in twee Chinese centra (Shanghai Cancer Center en Eastern Hepatobiliary Surgery Hospital) bij 489 patiënten met HCC en een laag recidiefrisico na hepatectomie (solitaire tumor van hooguit 5 cm, zonder satellieten en zonder micro- of macrovasculaire invasie): adjuvante TACE tegen geen adjuvante behandeling, met propensity score matching per cohort. <b>Resultaten:</b> in het eerste cohort kregen 40 van 201 patiënten adjuvante TACE. Na matching was de recidiefvrije overleving in beide cohorten korter met adjuvante TACE (p=0,035 en p=0,035), zonder verschil in totale overleving (p=0,638 en p=0,159); in de multivariate analyse was adjuvante TACE de enige onafhankelijke factor voor recidief (HR 1,95 en 1,57). <b>Betekenis:</b> wijst erop dat adjuvante TACE bij een laag recidiefrisico geen winst geeft en het recidief mogelijk zelfs bevordert. Retrospectief en niet gerandomiseerd; de aantallen in het tweede cohort zijn in het abstract niet eenduidig en absolute overlevingscijfers ontbreken.',
         en='<b>Design:</b> retrospective study in two Chinese centres (Shanghai Cancer Center and Eastern Hepatobiliary Surgery Hospital) of 489 patients with HCC and a low risk of recurrence after hepatectomy (solitary tumour of at most 5 cm, without satellites and without micro- or macrovascular invasion): adjuvant TACE versus no adjuvant treatment, with propensity score matching per cohort. <b>Results:</b> in the first cohort 40 of 201 patients received adjuvant TACE. After matching, recurrence-free survival was shorter with adjuvant TACE in both cohorts (p=0.035 and p=0.035), with no difference in overall survival (p=0.638 and p=0.159); in multivariable analysis adjuvant TACE was the only independent factor for recurrence (HR 1.95 and 1.57). <b>Significance:</b> suggests that adjuvant TACE gives no benefit at low recurrence risk and may even promote recurrence. Retrospective and not randomised; the numbers in the second cohort are not unambiguous in the abstract and absolute survival figures are missing.',
         vgl_nl='Laag recidiefrisico (solitair, hooguit 5 cm, geen vasculaire invasie; 489 patiënten): na matching kortere recidiefvrije overleving met adjuvante TACE (HR 1,95 en 1,57), geen verschil in totale overleving; retrospectief.',
         vgl_en='Low recurrence risk (solitary, at most 5 cm, no vascular invasion; 489 patients): after matching shorter recurrence-free survival with adjuvant TACE (HR 1.95 and 1.57), no difference in overall survival; retrospective.',
         pop={'gmax': 5.0, 'nmax': 1, 'bewijs': ['low risk of recurrence (tumor size ≤ 5 cm, single nodule, no satellites, and no microvascular or macrovascular invasions) after hepatectomy'], 'door': DOOR}),
]

# (groep-id, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. adjuvante TACE: ongunstig signaal bij laag recidiefrisico (Feng et al.)
    ('chir', 'tace+chirurgie|chirurgie', 'o', 'nl',
     'bij een portatrombus met sorafenib wel langer (HR 0,57; JAMA Surg 2024).',
     'bij een portatrombus met sorafenib wel langer (HR 0,57; JAMA Surg 2024), bij laag recidiefrisico juist vaker recidief in twee gematchte cohorten (HR 1,95 en 1,57; Feng et al., Front Oncol 2023).'),
    ('chir', 'tace+chirurgie|chirurgie', 'o', 'en',
     'with portal vein thrombus, with sorafenib, longer (HR 0.57; JAMA Surg 2024).',
     'with portal vein thrombus, with sorafenib, longer (HR 0.57; JAMA Surg 2024), with low recurrence risk more recurrence in two matched cohorts (HR 1.95 and 1.57; Feng et al., Front Oncol 2023).'),
]

BESLUITEN = {
 # opgenomen
 '10.3389/fonc.2023.1104492': ('opgenomen', 'retrospectief, twee centra (489, PSM per cohort) adjuvante TACE bij laag recidiefrisico (solitair <=5 cm, geen MVI): RFS korter met TACE (HR 1,95 en 1,57), OS gelijk; ongunstige uitkomst die de RCT Ma et al. (geen winst) aanvult; aantallen tweede cohort in abstract inconsistent (113 tegen 133/288)'),
 # overige 2023
 '10.1097/js9.0000000000000256': ('gezien_archief', 'eencentrum PSM (743) TACE-HAIC plus TKI plus PD-1 tegen TACE alleen bij portatrombus: OS niet bereikt tegen 10,4 mnd; tijdperkconfounding (2011 tot 2020, combinatie recent), portatrombus valt buiten de indicatie van TACE; hoort eerder bij haic-hcc'),
 '10.1007/s00330-023-09754-2': ('gezien_archief', 'CHANCE2211, retrospectief PSM (84 tegen 147) TACE plus camrelizumab en apatinib tegen TACE: OS 24,1 tegen 15,7 mnd (aHR 0,41); controle-arm TACE alleen bij overwegend gevorderd HCC is geen standaard; RCTs (EMERALD-1, LEAP-012, EMERALD-3) en CHANCE2202 staan op de pagina; mogelijk overlap met CHANCE001 (zelfde groep)'),
 '10.1016/j.dld.2023.11.027': ('afgewezen', 'buiten kaart: conversiechirurgie (32) tegen primaire resectie (419) na lenvatinib plus TACE plus PD-1; vergelijkt chirurgische populaties, geen TACE-vergelijking; zwak bewijs (32 patienten)'),
 '10.1038/s41392-022-01235-0': ('gezien_archief', 'CHANCE001, landelijk retrospectief PSM (826; 228 paren) TACE plus PD-(L)1 en MTT tegen TACE alleen: PFS 9,5 tegen 8,0 mnd (aHR 0,70), OS 19,2 tegen 15,7 mnd (aHR 0,63); overwegend gevorderd HCC, waarvoor TACE alleen niet de huidige standaard is; RCTs en CHANCE2202 (intermediair) en CHANCE2201 (gevorderd, TACE bovenop systemisch) staan op de pagina'),
 '10.3350/cmh.2023.0114': ('afgewezen', 'narratieve review over lenvatinib; screening rct onjuist; geen eigen data'),
 '10.1002/cam4.6339': ('afgewezen', 'buiten IR: verzekeringsstatus en overleving na resectie'),
 '10.22575/interventionalradiology.2023-0009': ('afgewezen', 'narratieve review cTACE tegen DEB-TACE; screening rct onjuist; PRECISION V en PRESIDENT staan op de pagina'),
 '10.1016/j.ejrad.2023.110938': ('afgewezen', 'prognostische factor (T1-mapping MRI) voor leverdisfunctie na TACE, geen behandelvergelijking'),
 '10.1186/s40644-023-00574-7': ('afgewezen', 'zwak bewijs: TACE plus sorafenib tegen TACE plus apatinib (PSM 116 paren) met overleving als gemiddelde plus of min SD; vergelijking van systemische middelen'),
 '10.7759/cureus.48673': ('afgewezen', 'zwak bewijs: gepoolde eenarmige uitkomsten TACE plus camrelizumab (6 studies), geen vergelijking'),
 '10.1016/j.jep.2023.117267': ('afgewezen', 'buiten IR: Compound Kushen-injectie naast TACE, overzicht van reviews van kritisch lage kwaliteit'),
 '10.3748/wjg.v29.i5.890': ('gezien_archief', 'RCT (100) NAC plus dexamethason tegen placebo bij postembolisatiesyndroom na cTACE: PES 6% tegen 80%; ondersteunende zorg buiten de kernvraag, consistent met eerdere besluiten (10.3748/wjg.v31.i31.109630)'),
 '10.1097/md.0000000000034165': ('afgewezen', 'buiten IR: Chinese kruidengeneesmiddelen naast TACE'),
 '10.2147/jhc.s417739': ('afgewezen', 'buiten IR: laparoscopische tegen open resectie na conversietherapie'),
 '10.1148/rycan.220019': ('afgewezen', 'haalbaarheidsstudie beeldvorming (28 patienten, chemical shift MRI van lipiodol), geen klinische vergelijking'),
 '10.3892/ol.2023.14094': ('afgewezen', 'zwak bewijs: retrospectief, klein (34 tegen 32), niet gecorrigeerd; screening prosp onjuist; LAUNCH en andere RCTs staan op de pagina'),
 '10.1097/meg.0000000000002663': ('afgewezen', 'prognostische biomarker (PIVKA-II, AFP) voor respons na TACE, geen behandelvergelijking'),
 '10.1186/s12957-023-02986-y': ('afgewezen', 'predictiemodel pijn na TACE, geen behandelvergelijking'),
 '10.1080/17474124.2023.2192479': ('gezien_archief', 'retrospectief PSM (832) adjuvante TACE na anatomische resectie: OS HR 0,673, RFS HR 0,650, geen absolute cijfers; de fase 3-RCT Ma et al. (Hepatology 2025, geen winst) en Li et al. (2025, MVI) staan op de pagina'),
 '10.1016/j.heliyon.2023.e18494': ('afgewezen', 'prognostische factor (prealbumine) bij TACE, geen behandelvergelijking'),
 '10.3389/fonc.2023.1274235': ('afgewezen', 'verpleegkundige evidence summary over postembolisatiesyndroom, geen eigen data'),
 '10.2147/jhc.s410952': ('gezien_archief', 'prospectief eencentrum (119, 134 sessies) hemostase na transradiale TACE: geen majeure complicaties, compressieduur naar trombocyten; technisch detail van de toegang, voegt niets toe aan de keuze voor TACE'),
 '10.2147/jhc.s400948': ('gezien_archief', 'retrospectief twee centra PSM (53 paren) TACE plus TKI plus camrelizumab tegen TACE plus TKI bij gevorderd HCC; RCTs met immuuntherapie staan op de pagina'),
 '10.1002/cam4.6302': ('gezien_archief', 'eenarmige prospectieve multicenterstudie (69) TACE plus lenvatinib plus camrelizumab bij portatrombus: PFS 9,3, OS 18,2 mnd; geen vergelijking, portatrombus buiten de indicatie'),
 '10.3389/fimmu.2023.1188308': ('gezien_archief', 'eenarmig prospectief (87) TACE plus TKI plus camrelizumab: PFS 10,5 mnd, conversie 11,5%; geen vergelijking; RCTs staan op de pagina'),
 '10.2147/jhc.s443041': ('gezien_archief', 'eencentrum PSM (37 paren) TACE plus TKI plus ICI tegen TACE bij gevorderd HCC: OS 19,6 tegen 12,5 mnd; klein; RCTs en CHANCE2201 staan op de pagina'),
 '10.1016/j.acra.2023.09.001': ('gezien_archief', 'retrospectief PSM (54 paren) TACE plus TKI plus ICI tegen TKI plus ICI: OS niet bereikt tegen 18,5 mnd (p=0,003); zelfde richting als CHANCE2201 (1244, gewogen), dat op de pagina staat'),
 '10.1097/hc9.0000000000000054': ('gezien_archief', 'eenarmige fase 2 (60) preoperatieve DEB-TACE plus sintilimab bij BCLC A buiten Milaan of BCLC B: 51 geopereerd, pCR 14%, PFS 30,5 mnd; geen vergelijking; GUIDANCE002 (Yang et al.) staat op de pagina'),
 '10.1007/s12072-023-10561-6': ('gezien_archief', 'retrospectief multicenter (83) salvage-resectie na TACE plus TKI plus PD-1: complicaties 48,2%, majeur 16,9%; geen vergelijking; LEN-TAP en GUIDANCE002 staan op de pagina; screening prosp onjuist'),
 '10.1186/s40644-023-00604-4': ('afgewezen', 'buiten kaart: TKI plus jodium-125-zaadjes tegen TKI bij TACE-refractair HCC; brachytherapie, geen TACE-arm'),
 '10.3390/ijms241813715': ('afgewezen', 'zwak bewijs: PSM met 19 per arm, lenvatinib plus intra-arteriele therapie tegen lenvatinib'),
 '10.2147/jhc.s415843': ('gezien_archief', 'retrospectief PSM (145) TACE plus PD-1 plus anti-angiogeen tegen zonder TACE: OS 19,7 tegen 10,5 mnd na PSM, PFS voor PSM korter in de TACE-groep; CHANCE2201 (groter, gewogen) staat op de pagina'),
 '10.3389/fonc.2023.1178428': ('afgewezen', 'buiten kaart: HAIC plus lenvatinib plus PD-1 tegen HAIC plus lenvatinib na TACE-refractairheid; hoort bij haic-hcc'),
 '10.1177/15330338231166765': ('gezien_archief', 'retrospectief PSM (86) TACE plus PD-1 plus lenvatinib tegen PD-1 plus lenvatinib: OS 20,5 tegen 12,8 mnd; zelfde richting als CHANCE2201, dat op de pagina staat'),
 '10.1016/j.jvir.2023.01.032': ('afgewezen', 'prognostische biomarker (serum-CCL14, 52), geen behandelvergelijking'),
 '10.1159/000530441': ('gezien_archief', 'eencentrum retrospectief PSM (96 patienten, 130 laesies): centrale ligging (binnen 1 cm van de vena porta) gaf kortere LRFS na TACE (3,3 mnd tegen niet bereikt) en PFS; prognostische factor, eencentrum; signalering voor een themaregel over wat de uitkomst bepaalt'),
 '10.1016/j.acra.2023.06.021': ('gezien_archief', 'retrospectief PSM (196) HAIC tegen TACE bij solitair HCC >5 cm met pseudokapsel: PFS 5,7 na TACE tegen 2,8 mnd na HAIC (p=0,003), OS 12,0 tegen 16,8 mnd (p=0,267, niet verschillend); surrogaateindpunt, subgroep; de RCTs Li et al. (JCO 2022) en Lai et al. (2026) staan op de pagina'),
 '10.14309/ctg.0000000000000581': ('gezien_archief', 'retrospectief multicenter (40 tegen 69, PSM en IPTW) TACE plus apatinib plus PD-1 tegen TACE plus apatinib bij portatrombus: OS 14,6 tegen 8,5 mnd; klein, portatrombus buiten de indicatie'),
 '10.2147/jhc.s418256': ('afgewezen', 'zwak bewijs: PSM 34 per arm, atezolizumab-bevacizumab plus TACE tegen lenvatinib plus TACE, geen verschil (HR 1,09); vergelijking van systemische middelen'),
}


def main():
    titels, pmids = {}, {}
    for it in json.load(open('data/archief/screening/2023.json'))['items']:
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

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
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
