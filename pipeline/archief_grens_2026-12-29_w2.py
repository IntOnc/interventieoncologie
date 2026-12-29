#!/usr/bin/env python3
# Archiefronde 2026-12-29, werker 2 (grensgevallen): 40 items uit data/archief/grens.json, jaar 2025,
# categorie "opzet onbekend" met kaarthint en abstract (de categorieen "sterke opzet maar geen kaart op regels"
# en "n rond de grens A/B" stonden al volledig in gezien.json; voor 2026 waren er geen open items met kaarthint).
# Volgorde: nieuwste jaar eerst, daarbinnen de volgorde van grens.json. Beoordeeld op het abstract in grens.json.
# Een opname: patologiestudie naar tumorinfiltratie voor de ablatiemarge bij papillair schildkliercarcinoom
# (thyroid-ablatie, latest). Geen tekstwijzigingen. Herhaalbaar: elke stap controleert of hij al gedaan is.
import json, re, sys

DATUM = '2026-12-29'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


KAART = 'thyroid-ablatie'
DOI = '10.3389/fendo.2025.1614005'
URL = 'https://doi.org/' + DOI
TITEL = 'Optimizing extended ablation margins in papillary thyroid carcinoma using digital pathology'
VENUE = 'Frontiers in Endocrinology · 2025'
ROW_NL = ('<b>Opzet:</b> pathologieonderzoek op coupes van 227 patiënten die een chirurgische resectie van een papillair schildkliercarcinoom ondergingen (mediane leeftijd 45 jaar); '
          'op de coupe met de grootste tumordiameter mat men onafhankelijk door twee auteurs de grootste afstand van de tumorrand tot de verste infiltratie. '
          '<b>Resultaten:</b> 23 tumoren toonden geen infiltratie; bij de overige 204 lag de afstand tussen 0,14 en 2,26 mm en bij 3 tumoren boven 2 mm (2,17, 2,19 en 2,26 mm). '
          'In de meervoudige regressie was alleen het groeipatroon van de tumor een risicofactor voor de infiltratieafstand. '
          '<b>Betekenis:</b> ondersteunt de gangbare marge van 2 tot 3 mm rond de tumor bij thermale ablatie (de auteurs adviseren 2,5 mm voor alle stadia). '
          'Het is een pathologiestudie bij geopereerde patiënten, geen ablatiestudie: over lokale controle na ablatie en over de nauwkeurigheid waarmee de marge op echo te plannen is zegt het niets.')
ROW_EN = ('<b>Design:</b> pathology study on slides from 227 patients who underwent surgical resection of papillary thyroid carcinoma (median age 45 years); '
          'on the slide with the largest tumor diameter two authors independently measured the greatest distance from the tumor edge to the farthest infiltration. '
          '<b>Results:</b> 23 tumors showed no infiltration; in the other 204 the distance ranged from 0.14 to 2.26 mm, with 3 tumors above 2 mm (2.17, 2.19 and 2.26 mm). '
          'In multiple regression only the tumor growth pattern was a risk factor for the infiltration distance. '
          '<b>Meaning:</b> supports the usual margin of 2 to 3 mm around the tumor in thermal ablation (the authors recommend 2.5 mm regardless of stage). '
          'It is a pathology study in operated patients, not an ablation study: it says nothing about local control after ablation or about how accurately the margin can be planned on ultrasound.')
BK = {'d': 'serie', 'n': 227, 't': 'C'}
POP = {'geen': True, 'bewijs': ['A total of 227 patients who underwent surgical resection for PTC were included in the study.'], 'door': DOOR}
SORT = 202509
AUTEUR = 'Zhao et al.'

NK = 'geen kaart: '
# pmid -> (doi, kaart, besluit, reden, [regex per genoemde publicatie die in core/latest van de kaart moet staan])
B = {
 '41229575': ('10.4103/ua.ua_74_25', 'urineweg-drainage', 'afgewezen', 'zwak bewijs: eencentrumserie van 477 patienten met ureterobstructie waarvan slechts een derde maligne; aantallen in het abstract niet consistent (59 overleden, 37%) en geen vergelijkingsarm', []),
 '39877030': ('10.1016/j.jtocrr.2025.100804', 'biopsie', 'gezien_archief', 'NGS na beeldgestuurde longbiopsie: slechts 70 biopten met NGS (67,1% aspiratiecytologie), het moleculaire opbrengstbeeld staat beter in de meta-analyse Molecular adequacy of image-guided biopsy techniques in non-small cell lung cancer (Eur J Radiol 2026)', [('biopsie', r'Molecular adequacy of image-guided biopsy techniques')]),
 '39905856': ('10.1097/sle.0000000000001342', 'gastrostomie', 'afgewezen', 'buiten IR: endoscopische gastrostomie (PEG) in een chirurgische kliniek, risicofactoren voor complicaties bij 429 patienten met gemengde indicaties, geen oncologische selectie of radiologische plaatsing', []),
 '40241430': ('10.5152/tjg.2025.24632', 'gastrostomie', 'afgewezen', 'buiten IR: endoscopische gastrostomie bij ouderen met aspiratiepneumonie retrospectief met vergelijking voor en na PEG, zonder controlegroep; indicaties gemengd (onder andere beroerte en slokdarmkanker)', []),
 '41009880': ('10.3390/antibiotics14090901', 'vertebroplastiek', 'afgewezen', 'verkeerde populatie: nationaal register van 23.868 vertebroplastieken en kyphoplastieken waarvan het aandeel metastasen in het abstract niet wordt gerapporteerd (de indicatie omvat ook osteoporotische fracturen); infectiegetal (0,20%) niet naar oncologische indicatie te splitsen', []),
 '41242835': ('10.1016/j.tvir.2025.100929', 'pve', 'afgewezen', 'narratief overzicht van leverhypertrofietechnieken (PVE, LVD, ALPPS) zonder eigen gegevens; de kaart steunt op meta-analyses', []),
 '40451419': ('10.1016/j.amjms.2025.05.006', 'hcc-ablatie', 'gezien_archief', 'retrospectieve serie van 791 patienten met percutane RFA, vijfjaarsoverleving 38% bij 80 jaar of ouder tegen 65% onder 70 jaar, zonder vergelijkingsarm of kankerspecifieke overleving (leeftijd en overige sterfte verstoren); het ouderenbeeld staat beter in de gematchte vergelijkingen Comparison of Surgical Resection and Radiofrequency Ablation in Elderly Patients with Hepatocellular Carcinoma (Dig Dis Sci 2024) en Treatment Optimization for Hepatocellular Carcinoma in Elderly Patients in a Japanese Nationwide Cohort (Ann Surg 2019)', [('hcc-ablatie', r'Comparison of Surgical Resection and Radiofrequency Ablation in Elderly Patients'), ('hcc-ablatie', r'Treatment Optimization for Hepatocellular Carcinoma in Elderly Patients')]),
 '39930622': ('10.5009/gnl240214', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: retrospectieve beschrijving van 1442 patienten naar het AASLD-algoritme, behandelgroepen zonder correctie voor selectie (resectie 89,4% tegen 72,3% vijfjaarsoverleving), ablatie en resectie onderling vergelijkbaar', []),
 '39504595': ('10.1016/j.ejso.2024.109531', 'hcc-tare', 'afgewezen', 'verkeerde interventie: downstaging vooral met chemoradiotherapie (800 van 999 patienten, TARE 199), resectie na downstaging, slechts 21 patienten in de vergelijkende groep', []),
 '40887482': ('10.1038/s41392-025-02400-x', 'hcc-tace', 'afgewezen', 'zwak bewijs: eenarmige real-worldserie van 413 patienten met een eigen TACE-variant (bicarbonaat) plus bestraling, objectieve respons 99,01% bij vooral gevorderd HCC (83,3%) is ongebruikelijk hoog en niet toetsbaar zonder vergelijkingsarm', []),
 '39645454': ('10.1016/j.hpb.2025.01.001', 'pve', 'afgewezen', 'zwak bewijs: eencentrum, 71 patienten met hepatectomie plus galwegresectie bij galwegkanker; functioneel restvolume voorspelt ernstige morbiditeit, geen vergelijking van embolisatie met geen embolisatie', []),
 '40901309': ('10.5306/wjco.v16.i8.109419', 'hcc-tace', 'gezien_archief', 'retrospectief gematchte vergelijking (72 paren) van TACE plus PD-(L)1-remmer en doelgerichte therapie tegen TACE alleen bij gevorderd HCC, TACE-resistentie 9,7% tegen 38,8%; dezelfde vraag staat beter in de meta-analyse Transarterial chemoembolization combined with immunotherapy-based treatments versus TACE alone in unresectable hepatocellular carcinoma (ESMO Gastrointest Oncol 2026)', [('hcc-tace', r'Transarterial chemoembolization combined with immunotherapy-based treatments versus TACE alone')]),
 '41139962': (None, 'gastrostomie', 'afgewezen', 'narratief overzicht (Japans) van palliatieve IR bij maligne darmobstructie zonder eigen gegevens', []),
 '39841764': ('10.1590/0102-672020240081e1855', None, 'afgewezen', NK + 'chirurgische technieken om colorectale levermetastasen resectabel te maken (narratief overzicht, embolisatie slechts een van de strategieen)', []),
 '40646663': ('10.1186/s40359-025-02925-1', 'cca-biliair', 'afgewezen', 'geen klinische uitkomsten: dwarsdoorsnede-enquete over stigma en ontslagbereidheid bij 399 patienten met PTCD', []),
 '40769705': ('10.1016/j.yasu.2025.04.002', 'ire-pancreas', 'afgewezen', 'narratief overzicht over IRE bij alvleesklierkanker, geen eigen gegevens', []),
 '41166925': ('10.4143/crt.2025.827', 'sarcoom-lokaal', 'afgewezen', 'verkeerde interventie: lokale ablatieve behandeling bij oligometastatisch weke-delensarcoom was voor 71,2% alleen chirurgie, RFA is de minst genoemde modaliteit', []),
 '39368939': ('10.1016/j.amjsurg.2024.116170', None, 'afgewezen', NK + 'follow-up na atypie op borstbiopsie (432 patienten), vooral herhaalde biopten en maligniteitsrisico, geen interventie of vergelijking', []),
 '41463179': ('10.3390/cancers17243922', 'hcc-tace', 'afgewezen', 'zwak bewijs: nomogram om bij 589 patienten het voordeel van conversietherapie en resectie te voorspellen, prognostisch model zonder vergelijking van TACE met een alternatief', []),
 '40702489': ('10.1186/s12957-025-03772-x', None, 'afgewezen', NK + 'tweede cytoreductieve chirurgie met HIPEC bij peritoneale metastasen van colorectaal carcinoom (435 patienten), geen ablatie', []),
 '41143254': ('10.1016/j.ijrobp.2025.01.001', 'neurolyse', 'afgewezen', 'technische notitie: transaortale benadering bij coeliacusblokkade zonder uitkomstgegevens', []),
 '40226555': ('10.14744/sebtd.2025.60349', 'rcc-ablatie', 'afgewezen', 'zwak bewijs: eencentrum, 119 analyseerbare patienten na nefrectomie met of zonder voorafgaande nierbiopsie, 16 sterfgevallen, zonder correctie voor verschillen; ablatie komt niet voor', []),
 '40837742': ('10.4251/wjgo.v17.i8.107526', 'crc-ablatie', 'afgewezen', 'zwak bewijs: de twee groepen verschillen in beeldvorming (contrastecho tegen MRI) en niet in behandeling, resectie en ablatie gepoold, effect niet aan ablatie toe te schrijven', []),
 '40548161': ('10.1016/j.adro.2025.101790', 'vertebroplastiek', 'afgewezen', 'buiten de kaartvraag: SINS als voorspeller van wervelfractuur na radiotherapie bij 187 patienten, eerdere vertebroplastiek was een uitsluitingscriterium', []),
 '41362699': ('10.1016/j.iotech.2025.101106', 'leverperfusie', 'afgewezen', 'zwak bewijs: ctDNA als biomarker in 18 patienten uit de SCANDIUM II-trial; geen uitkomst van de behandeling zelf', []),
 '40286546': ('10.1016/j.ijporl.2025.112367', None, 'afgewezen', NK + 'preoperatieve embolisatie bij juveniel angiofibroom van de nasofarynx, niet wervelgerelateerd', []),
 '40310490': ('10.1186/s42155-025-00549-1', 'wervel-embolisatie', 'afgewezen', 'zwak bewijs: enquete over 131 embolisaties met Obsidio, 69% bloedingen en 15% tumoren, enige uitkomst technisch succes 100%, zonder klinische uitkomsten per indicatie', []),
 '40947934': ('10.1016/j.jmis.2025.01.001', 'pve', 'afgewezen', 'case report (video) van sequentiele TARE, leveroveneuze deprivatie en laparoscopische hemihepatectomie bij een patient', []),
 '41102116': ('10.1016/j.pan.2025.01.001', None, 'afgewezen', NK + 'sarcopenie als prognostische factor bij galweg- en alvleesklierziekten', []),
 '39631795': ('10.1002/jso.28001', None, 'afgewezen', NK + 'chirurgische stadiering bij papillair microcarcinoom (203 patienten, occulte centrale klieren), geen ablatie', []),
 '39739853': ('10.1002/kjm2.12925', 'hcc-tace', 'gezien_archief', 'retrospectief cohort van 265 patienten, nierfunctie na eerste TACE bij CKD tegen geen CKD (verslechtering 24,07% tegen 31,21%); nierschade na TACE staat al in Risk of acute kidney injury after transarterial chemoembolisation in hepatocellular carcinoma patients: A nationwide population-based study (Eur Radiol 2017)', [('hcc-tace', r'Risk of acute kidney injury after transarterial chemoembolisation')]),
 '40030147': ('10.3171/case24795', 'wervel-embolisatie', 'afgewezen', 'case report: embolisatie bij een symptomatische aneurysmatische botcyste van de wervelkolom', []),
 '40895631': (DOI, KAART, 'opgenomen', 'pathologieonderzoek bij 227 geopereerde patienten naar de verste tumorinfiltratie buiten de tumorrand (hooguit 2,26 mm, 3 tumoren boven 2 mm); ondersteunt de gangbare ablatiemarge van 2 tot 3 mm bij papillair schildkliercarcinoom, waarvoor tot nu toe geen kaartbron was. Geen ablatie-uitkomsten, dus bewijskracht beperkt', []),
 '41223134': ('10.1159/000549516', 'hcc-tace', 'afgewezen', 'zwak bewijs: eencentrum, volgens het abstract gerandomiseerd (140 patienten) met TACE plus nivolumab via hepatische arteriele infusie (niet standaard), surrogaten (angiogenesefactoren, respons), overleving 15,4 tegen 13,4 maanden zonder effectgrootte of betrouwbaarheidsinterval, bij een mediane follow-up van 13,87 maanden', []),
 '40056395': ('10.1259/bjr.20240871', 'vertebroplastiek', 'afgewezen', 'narratief overzicht van vertebrale augmentatie bij kanker zonder eigen gegevens', []),
 '40412888': ('10.1016/j.suc.2025.01.001', 'leverperfusie', 'afgewezen', 'narratief overzicht van regionale therapieen bij melanoom en Merkelcelcarcinoom zonder eigen gegevens', []),
 '40630711': ('10.3892/ol.2025.15023', 'hcc-tace', 'afgewezen', 'zwak bewijs: prognostische marker (SII plus NLR) bij 122 patienten met TACE, eencentrum in China, geen vergelijking van behandelingen', []),
 '41329314': ('10.1007/s12672-025-04084-9', 'thyroid-ablatie', 'gezien_archief', 'eencentrumvergelijking van 90 microwaveablaties tegen 90 resecties bij papillair microcarcinoom met slechts 12 maanden follow-up en zonder vermelde randomisatie of correctie; vergelijkingen met chirurgie staan beter in Microwave ablation versus surgical resection for unifocal T1aN0M0 papillary thyroid carcinoma (2026) en Microwave Ablation Versus Thyroid Lobectomy for Solitary cT1aN0M0 Papillary Thyroid Carcinoma (2026)', [('thyroid-ablatie', r'Microwave ablation versus surgical resection for unifocal T1aN0M0'), ('thyroid-ablatie', r'Microwave Ablation Versus Thyroid Lobectomy for Solitary cT1aN0M0')]),
 '39544823': ('10.3390/ph17111500', None, 'afgewezen', NK + 'analytische chemie: validatie van een UPLC-methode voor fenol en iomeprol in een parenteraal preparaat', []),
 '40376216': ('10.1016/j.tvir.2025.100931', 'tumorbloeding', 'afgewezen', 'narratief overzicht: anatomie en praktijktips bij bronchiaalarterie-embolisatie, zonder eigen gegevens', []),
}


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def main():
    teksten = [ROW_NL, ROW_EN] + [v[3] for v in B.values()]
    for t in teksten:
        if '\u2013' in t or '\u2014' in t:
            sys.exit('DASH IN TEKST')
    items = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        if it.get('pmid') and str(it['pmid']) in B:
            items.setdefault(str(it['pmid']), it)
    miss = [k for k in B if k not in items]
    if miss:
        sys.exit('NIET IN grens.json: %s' % miss)
    if items['40895631']['doi'].lower() != DOI:
        sys.exit('DOI verschilt')

    d = json.load(open('content.json'))
    # controle: elke publicatie die in een reden als beter bewijs genoemd wordt staat in core of latest van die kaart
    for pm, (_, kaart, besluit, reden, eisen) in B.items():
        for k, rx in eisen:
            c = d['cards'][k]['nl']
            if not any(re.search(rx, r[0], re.I) for r in c['core'] + c['latest']):
                sys.exit('GENOEMDE PUBLICATIE NIET OP KAART: %s %s' % (k, rx))
    c = d['cards'][KAART]
    if norm(URL) not in {norm(r[2]) for l in ('core', 'latest') for r in c['nl'][l]}:
        idx = next((i for i, r in enumerate(c['nl']['latest']) if r[4] < SORT), len(c['nl']['latest']))
        for lang, tekst in (('nl', ROW_NL), ('en', ROW_EN)):
            c[lang]['latest'].insert(idx, [TITEL, VENUE, URL, tekst, SORT, AUTEUR, dict(BK)])
        assert len(c['nl']['latest']) == len(c['en']['latest'])
        print('latest toegevoegd op', idx)
    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for pm, (_, kaart, besluit, reden, _e) in B.items():
        it = items[pm]
        doi = (it.get('doi') or '').lower()
        if (doi and doi in al_doi) or pm in al_pmid:
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        rec['pmid'] = pm
        rec.update({'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('besluiten', len(B), 'nieuw', nieuw)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    pc['pubs'].setdefault(norm(URL), POP)
    schrijf(pc, 'pipeline/populatie-correcties.json')


if __name__ == '__main__':
    main()
