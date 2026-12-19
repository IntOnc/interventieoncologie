#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-tace (werker 1, ronde r2): de volgende 40 open niveau-A-items van 2025
# (na archief_hcc-tace_2026-12-19.py en _w2b.py). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2025.json; volledige teksten waren
# voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord (PubMed).
# Sorteersleutel: maand niet in de bestanden, geschat uit de PMID-volgorde (Crossref niet bereikbaar).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Immune checkpoint inhibitor plus tyrosine kinase inhibitor with or without transarterial chemoembolization for unresectable hepatocellular carcinoma',
         tijdschrift='Frontiers in Oncology', jaar=2025, doi='10.3389/fonc.2025.1385304', sk=202503, auteur='Pan et al.',
         score={'d': 'retro', 'n': 120, 'cmp': 1},
         vs=['tace+systemisch', 'systemisch'], vsreden='immuuntherapie plus tyrosinekinaseremmer met of zonder TACE (retrospectief, gematcht)',
         nl='<b>Opzet:</b> retrospectieve eencentrumstudie (Eastern Hepatobiliary Surgery Hospital, 2016 tot 2021) bij niet-resectabel HCC: immuuntherapie plus tyrosinekinaseremmer met of zonder TACE, met propensity score matching (120 gematchte patiënten); primair eindpunt progressievrije overleving. <b>Resultaten:</b> mediane progressievrije overleving 8,4 tegen 6,6 maanden (HR 0,72; 95%-BI 0,48 tot 1,08; p=0,115) en mediane totale overleving 26,9 tegen 24,2 maanden (HR 0,88; 95%-BI 0,51 tot 1,52; p=0,670) met en zonder TACE; objectieve respons 16,6% tegen 21,6% (p=0,487); vergelijkbare behandelingsgerelateerde bijwerkingen. <b>Betekenis:</b> geen aantoonbare winst van TACE bovenop systemische combinatietherapie, anders dan de grotere retrospectieve multicenterstudies op deze pagina. Het voordeel zonder eerdere locoregionale behandeling of met lenvatinib komt uit subgroepanalyses en is hypothesevormend; klein cohort uit één centrum.',
         en='<b>Design:</b> retrospective single-centre study (Eastern Hepatobiliary Surgery Hospital, 2016 to 2021) in unresectable HCC: immunotherapy plus tyrosine kinase inhibitor with or without TACE, with propensity score matching (120 matched patients); primary end point progression-free survival. <b>Results:</b> median progression-free survival 8.4 versus 6.6 months (HR 0.72; 95% CI 0.48 to 1.08; p=0.115) and median overall survival 26.9 versus 24.2 months (HR 0.88; 95% CI 0.51 to 1.52; p=0.670) with and without TACE; objective response 16.6% versus 21.6% (p=0.487); similar treatment-related adverse events. <b>Meaning:</b> no demonstrable benefit of TACE added to systemic combination therapy, unlike the larger retrospective multicentre studies on this page. The benefit without prior locoregional treatment or with lenvatinib comes from subgroup analyses and is hypothesis-generating; small single-centre cohort.',
         vgl_nl='Na matching (120 patiënten) geen significant langere progressievrije overleving met TACE bovenop immuuntherapie plus tyrosinekinaseremmer (8,4 tegen 6,6 maanden; HR 0,72; p=0,115) en geen langere totale overleving (HR 0,88; p=0,670); eencentrum, retrospectief.',
         vgl_en='After matching (120 patients) no significantly longer progression-free survival with TACE added to immunotherapy plus tyrosine kinase inhibitor (8.4 versus 6.6 months; HR 0.72; p=0.115) and no longer overall survival (HR 0.88; p=0.670); single-centre, retrospective.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparative Effectiveness and Safety of Molecular Targeted Therapy Plus PD-(L)1 with or without TACE in Unresectable Hepatocellular Carcinoma: A Retrospective Study',
         tijdschrift='ImmunoTargets and Therapy', jaar=2025, doi='10.2147/itt.s495451', sk=202507, auteur='Liu et al.',
         score={'d': 'retro', 'n': 222, 'cmp': 1},
         vs=['tace+systemisch', 'systemisch'], vsreden='doelgerichte therapie plus PD-(L)1-remmer met of zonder TACE (retrospectief, gematcht)',
         nl='<b>Opzet:</b> retrospectieve studie bij 222 patiënten met niet-resectabel HCC: doelgerichte therapie plus PD-(L)1-remmer met TACE (113) of zonder TACE (109), met propensity score matching (80 per groep); primair eindpunt objectieve respons bij de eerste evaluatie. <b>Resultaten:</b> geen verschil in objectieve respons (OR 1,29; 95%-BI 0,64 tot 2,60; p=0,479); in multivariabele analyse geen significant verschil in progressievrije overleving (HR 0,68; p=0,131) of totale overleving (HR 0,86; p=0,674); bijwerkingen van graad 3 of hoger vaker met TACE (52% tegen 15%; p<0,0001). <b>Betekenis:</b> een voor TACE ongunstige uitkomst: geen aantoonbare winst, wel meer ernstige bijwerkingen. Het voordeel bij AFP tot 200 ng/ml komt uit een subgroepanalyse; mediane overlevingen en follow-up staan niet in het abstract.',
         en='<b>Design:</b> retrospective study of 222 patients with unresectable HCC: molecular targeted therapy plus PD-(L)1 inhibitor with TACE (113) or without TACE (109), with propensity score matching (80 per group); primary end point objective response at first assessment. <b>Results:</b> no difference in objective response (OR 1.29; 95% CI 0.64 to 2.60; p=0.479); in multivariable analysis no significant difference in progression-free survival (HR 0.68; p=0.131) or overall survival (HR 0.86; p=0.674); grade 3 or higher adverse events more frequent with TACE (52% versus 15%; p<0.0001). <b>Meaning:</b> an unfavourable result for TACE: no demonstrable benefit, but more serious adverse events. The benefit with AFP up to 200 ng/ml comes from a subgroup analysis; median survival and follow-up are not given in the abstract.',
         vgl_nl='Na matching (80 per groep) geen significant verschil in progressievrije (HR 0,68; p=0,131) of totale overleving (HR 0,86; p=0,674) met TACE bovenop doelgerichte therapie plus PD-(L)1-remmer, wel vaker bijwerkingen van graad 3 of hoger (52% tegen 15%).',
         vgl_en='After matching (80 per group) no significant difference in progression-free (HR 0.68; p=0.131) or overall survival (HR 0.86; p=0.674) with TACE added to targeted therapy plus PD-(L)1 inhibitor, but more grade 3 or higher adverse events (52% versus 15%).',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'ImmunoTargets and Therapy': 'Immunotargets Ther'}

# (pad, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    (('vgl_sam', 'tace+systemisch|systemisch'), 'nl',
     'Alle studies komen uit China; gerandomiseerd bewijs bij immuuntherapie ontbreekt.',
     'Twee andere Chinese retrospectieve studies met matching vonden daarentegen geen aantoonbare winst van TACE bovenop een tyrosinekinaseremmer of doelgerichte therapie met immuuntherapie: progressievrije overleving HR 0,72 (95%-BI 0,48 tot 1,08) en totale overleving HR 0,88 (120 gematchte patiënten; Pan et al., Front Oncol 2025), en progressievrije overleving HR 0,68 en totale overleving HR 0,86, met vaker bijwerkingen van graad 3 of hoger (52% tegen 15%; 80 per groep; Liu et al., Immunotargets Ther 2025). Alle studies komen uit China; gerandomiseerd bewijs bij immuuntherapie ontbreekt.'),
    (('vgl_sam', 'tace+systemisch|systemisch'), 'en',
     'All studies come from China; randomised evidence with immunotherapy is lacking.',
     'Two other Chinese retrospective matched studies, by contrast, found no demonstrable benefit of TACE added to a tyrosine kinase inhibitor or targeted therapy with immunotherapy: progression-free survival HR 0.72 (95% CI 0.48 to 1.08) and overall survival HR 0.88 (120 matched patients; Pan et al., Front Oncol 2025), and progression-free survival HR 0.68 and overall survival HR 0.86, with more grade 3 or higher adverse events (52% versus 15%; 80 per group; Liu et al., Immunotargets Ther 2025). All studies come from China; randomised evidence with immunotherapy is lacking.'),
]

BESLUITEN = {
 '10.3389/fonc.2025.1385304': ('opgenomen', 'retrospectief eencentrum gematcht (120): ICI plus TKI met of zonder TACE, PFS HR 0,72 (p=0,115), OS HR 0,88; negatieve uitkomst als tegenwicht voor de positieve retrospectieve multicenterstudies op de pagina; vgl_sam aangevuld'),
 '10.2147/itt.s495451': ('opgenomen', 'retrospectief gematcht (222, 80 per groep): MTT plus PD-(L)1 met of zonder TACE, geen verschil ORR/PFS/OS, graad 3+ bijwerkingen 52% tegen 15%; ongunstige uitkomst voor TACE; mogelijk_zelfde_cohort (apatinib 2019, JHC 2023) betreft andere vraagstellingen'),
 '10.1016/j.ejrad.2025.112603': ('afgewezen', 'zwak bewijs: eenarmige post-market studie (50) van een hulpmiddel voor menging en injectie bij cTACE, eindpunt lekkage tot 24 uur, geen klinische uitkomst'),
 '10.21037/jgo-2025-33': ('gezien_archief', 'retrospectief gematcht TACE plus lenvatinib en ICI tegen TACE alleen bij BCLC B (121); de fase 3-trials LEAP-012 en EMERALD-1 en de meta-analyse van Trovato et al. op de pagina tonen deze vergelijking beter'),
 '10.1016/j.acra.2025.02.020': ('afgewezen', 'prognostische factor (vascular lake fenomeen) binnen cTACE, geen vergelijking van behandelingen'),
 '10.2147/jhc.s517855': ('gezien_archief', 'retrospectief gematcht (68 paren) conversie met TACE plus lenvatinib en PD-1 tegen TACE alleen voor resectie; de conversiestudie in Signal Transduct Target Ther 2026 en de fase 3-trials op de pagina tonen het combinatievoordeel beter'),
 '10.4143/crt.2025.076': ('afgewezen', 'buiten indicatie pagina: macrovasculaire invasie, vraag is resectie na respons op TACE plus RT'),
 '10.2147/jhc.s502922': ('afgewezen', 'buiten kaart: HAIC met of zonder TKI, hoort bij haic-hcc'),
 '10.2147/jhc.s509120': ('afgewezen', 'zwak bewijs: retrospectief, controlegroep 26 patienten (TACE plus MTT plus PD-(L)1 tegen systemisch bij longmetastasen); BCLC C buiten indicatie pagina'),
 '10.5306/wjco.v16.i6.106798': ('afgewezen', 'buiten indicatie pagina: portatrombose, vraag is toevoeging van PD-1 aan TACE plus lenvatinib (42 paren)'),
 '10.3389/fonc.2025.1615506': ('afgewezen', 'buiten kaart: TACE-HAIC plus systemisch tegen HAIC plus systemisch, eencentrum (50 paren); hoort bij haic-hcc'),
 '10.1158/1078-0432.ccr-24-1228': ('gezien_archief', 'retrospectief gematcht lenvatinib plus TACE tegen lenvatinib (199) met laboratoriumdeel; de gerandomiseerde fase 3-trial LAUNCH (J Clin Oncol 2023) op de pagina toont dit beter'),
 '10.2147/jhc.s534143': ('afgewezen', 'zwak bewijs: retrospectief, vraag is TKI bovenop adjuvante TACE na resectie (81 paren); OS-verschil 41,3 tegen 38,3 mnd klinisch klein'),
 '10.2147/jhc.s567414': ('afgewezen', 'buiten indicatie pagina: tumortrombus met arterioveneuze fistel, TACE-HAIC plus systemisch tegen TACE'),
 '10.3389/fonc.2025.1652319': ('afgewezen', 'zwak bewijs: retrospectief, vraag is PD-1 bovenop TACE plus regorafenib in tweede lijn na systemisch falen'),
 '10.1016/j.bja.2025.01.042': ('afgewezen', 'geen getallen: intra-arteriele lidocaine bij TACE (374, retrospectief gematcht), alleen p-waarden zonder effectmaten in het abstract; hypothesevormend'),
 '10.2147/jhc.s504016': ('afgewezen', 'zwak bewijs: retrospectief, systemische toevoeging aan adjuvante TACE bij MVI na resectie, alleen DFS-winst, geen OS-verschil'),
 '10.2147/jhc.s532120': ('afgewezen', 'zwak bewijs: eenarmig retrospectief (89), TACE en/of HAIC plus donafenib en PD-1 (screening gecorrigeerd: niet prospectief)'),
 '10.3389/fonc.2025.1570029': ('afgewezen', 'geen vergelijking van behandelingen: patienten met en zonder eerdere TIPS binnen TACE plus systemisch'),
 '10.3389/fimmu.2025.1664519': ('gezien_archief', 'retrospectief gematcht tislelizumab plus TKI met of zonder TACE (283): OS HR 0,53; zelfde richting als Zhang et al. (Liver Cancer 2026) en Ding et al. (Aliment Pharmacol Ther 2026) op de pagina, voegt niets nieuws toe'),
 '10.21037/jgo-2025-262': ('afgewezen', 'buiten kaart: spontane ruptuur en anatomische resectie'),
 '10.1002/cnr2.70212': ('afgewezen', 'zwak bewijs: eenarmig prospectief (42) TACE gevolgd door SBRT, geen vergelijkingsarm'),
 '10.1002/prp2.70114': ('afgewezen', 'farmacogenetische marker, geen vraag over de behandeling'),
 '10.1186/s13014-025-02717-5': ('afgewezen', 'buiten kaart: MR-geleide radiotherapie voor portatrombose (34, retrospectief)'),
 '10.1186/s12967-025-06092-3': ('afgewezen', 'biomarker (circulerende tumorcellen), geen vraag over de behandeling'),
 '10.3748/wjg.v31.i46.112530': ('afgewezen', 'biomarker (telomeerlengte), geen vraag over de behandeling'),
 '10.2147/jhc.s510814': ('afgewezen', 'zwak bewijs: adjuvante HAIC tegen TACE na resectie met 23 patienten in de HAIC-arm; hoort bij haic-hcc'),
 '10.1159/000546899': ('gezien_archief', 'dubbel: primaire analyse van REPLACEMENT (eenarmige fase 2, 74); de eindanalyse (10.1111/liv.70379) is eerder als gezien_archief beoordeeld, vergelijking met TACE alleen tegen historische controle'),
 '10.1186/s12885-025-14931-1': ('afgewezen', 'zwak bewijs: retrospectief, 32 patienten (RT plus lenvatinib tegen TACE plus lenvatinib)'),
 '10.1093/jrr/rraf026': ('gezien_archief', 'retrospectief gematcht koolstofionen tegen TACE bij solitair HCC groter dan 3 cm, 29 per arm: betere lokale controle, OS niet significant (HR 0,578; p=0,106); te klein, abstract deels afgekapt; radiotherapievergelijking staat op de pagina via de meta-analyse van gerandomiseerde trials (Cancer 2025)'),
 '10.4251/wjgo.v17.i1.96267': ('afgewezen', 'zwak bewijs: retrospectief, 57 patienten, na matching 30'),
 '10.1007/s00423-025-03663-2': ('gezien_archief', 'retrospectief gematcht adjuvante TACE na resectie zonder voordeel (RFS HR 1,10; OS HR 0,96 na matching); aantallen niet in abstract; de gerandomiseerde trial van Ma et al. (Hepatology 2025) op de pagina toont hetzelfde beter'),
 '10.3389/fimmu.2025.1657371': ('afgewezen', 'zwak bewijs: retrospectief, 39 gematchte paren, neoadjuvant TACE plus PD-1 plus TKI tegen directe resectie'),
 '10.1007/s12672-025-02286-9': ('gezien_archief', 'cTACE tegen DEB-TACE, alleen biochemische leverschade en cytokines na 5 dagen (43 paren); PRECISION V op de pagina toont minder levertoxiciteit na DEB-TACE gerandomiseerd'),
 '10.1111/hepr.14193': ('afgewezen', 'zwak bewijs: retrospectief, 29 per arm na matching (LEN-TACE tegen TACE binnen up-to-seven)'),
 '10.1177/03008916251327830': ('afgewezen', 'zwak bewijs: retrospectief, 23 gematchte paren HAIC plus TAE tegen TACE'),
 '10.3389/fphar.2025.1533471': ('afgewezen', 'zwak bewijs: retrospectief (134), vraag is ICI bovenop TACE plus TKI; abstract zonder medianen en met inconsistente HR-notatie'),
 '10.3389/fmed.2025.1543903': ('afgewezen', 'prognostische marker (ontstekingsindices), geen vraag over de behandeling'),
 '10.1038/s41598-025-01632-9': ('afgewezen', 'geen getallen: olanzapine als anti-emeticum bij cisplatine-TACE, niet gerandomiseerd, abstract zonder percentages'),
 '10.1186/s40001-025-02444-3': ('afgewezen', 'buiten kaart: adjuvante PD-1-remmers na resectie'),
}


def zet(c, pad, taal, waarde=None):
    obj = c[taal]
    for p in pad[:-1]:
        obj = obj[p]
    if waarde is None:
        return obj[pad[-1]]
    obj[pad[-1]] = waarde


def main():
    titels, pmids = {}, {}
    for it in json.load(open('data/archief/screening/2025.json'))['items']:
        k = (it.get('doi') or '').lower()
        if k in BESLUITEN:
            titels.setdefault(k, it['titel'].rstrip('.'))
            pmids.setdefault(k, it.get('pmid'))
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN SCREENING: {ontbreekt}')

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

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
        if p.get('vgl_nl'):
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])

    for pad, taal, oud, nieuw in VERVANG:
        cur = zet(c, pad, taal)
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        zet(c, pad, taal, cur.replace(oud, nieuw, 1))
        wijz.append(f'{"/".join(pad)}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        rec = {'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
               'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if pmids.get(doi.lower()):
            rec['pmid'] = str(pmids[doi.lower()])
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
