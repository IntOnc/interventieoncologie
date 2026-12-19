#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-tace (werker 2, tweede portie): de volgende 40 open niveau-A-items van 2025
# (na de portie van archief_hcc-tace_2026-12-19.py). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2025.json (en 2024.json voor de
# eerdere versie van de JVIR-studie).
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
         titel='Comparison of the Effectiveness of Transarterial Bland Embolization and Transarterial Chemoembolization for Intermediate-Stage Hepatocellular Carcinoma: A Propensity Score Matched Study of 980 Patients',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2025, doi='10.1016/j.jvir.2025.06.014', sk=202510, auteur='Zhang et al.',
         score={'d': 'retro', 'n': 1246, 'cmp': 1},
         vs=['tace', 'tae'], vsreden='bland embolisatie tegenover TACE (retrospectief, gematcht)',
         nl='<b>Opzet:</b> retrospectieve studie bij 1246 patiënten met intermediair HCC (BCLC B) die als eerste behandeling TACE (720) of bland embolisatie (526) kregen, met propensity score matching tot 490 paren; primair eindpunt totale overleving. <b>Resultaten:</b> na matching 1-, 2- en 3-jaarsoverleving 75,9%, 58,9% en 44,9% na TACE tegen 59,2%, 34,9% en 23,8% na bland embolisatie; in multivariabele analyse HR 0,556 (95%-BI 0,474 tot 0,653; p<0,001) in het voordeel van TACE; objectieve respons 33% versus 26%. <b>Betekenis:</b> wijst op een overlevingsvoordeel van TACE, anders dan de gerandomiseerde trials en de meta-analyse van gerandomiseerde trials op deze pagina. De groep met bland embolisatie had bij aanvang een slechtere leverfunctie en vaker hepatitis B, dus resterende confounding is waarschijnlijk. Dezelfde onderzoeksgroep publiceerde in hetzelfde blad eerder een versie van deze analyse met andere aantallen (504 paren; HR 0,517).',
         en='<b>Design:</b> retrospective study of 1246 patients with intermediate-stage HCC (BCLC B) who received TACE (720) or bland embolisation (526) as first treatment, with propensity score matching to 490 pairs; primary end point overall survival. <b>Results:</b> after matching 1-, 2- and 3-year survival 75.9%, 58.9% and 44.9% after TACE versus 59.2%, 34.9% and 23.8% after bland embolisation; in multivariable analysis HR 0.556 (95% CI 0.474 to 0.653; p<0.001) in favour of TACE; objective response 33% versus 26%. <b>Meaning:</b> points to a survival benefit of TACE, unlike the randomised trials and the meta-analysis of randomised trials on this page. The bland embolisation group had worse liver function and more hepatitis B at baseline, so residual confounding is likely. The same research group earlier published a version of this analysis in the same journal with different numbers (504 pairs; HR 0.517).',
         vgl_nl='Na matching (490 paren) 3-jaarsoverleving 44,9% na TACE tegen 23,8% na bland embolisatie (HR 0,556; 95%-BI 0,474 tot 0,653); retrospectief, met een slechtere leverfunctie bij aanvang in de groep met bland embolisatie.',
         vgl_en='After matching (490 pairs) 3-year survival 44.9% after TACE versus 23.8% after bland embolisation (HR 0.556; 95% CI 0.474 to 0.653); retrospective, with worse baseline liver function in the bland embolisation group.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Proton beam therapy versus trans-arterial chemoembolization for BCLC stage B hepatocellular carcinoma-a propensity-matched analysis',
         tijdschrift='Strahlentherapie und Onkologie', jaar=2025, doi='10.1007/s00066-025-02495-9', sk=202512, auteur='Liu et al.',
         score={'d': 'retro', 'n': 1172, 'mc': 1, 'cmp': 1},
         vs=['tace', 'radiotherapie'], vsreden='protonentherapie tegenover TACE bij BCLC B (retrospectief, gematcht)',
         nl='<b>Opzet:</b> retrospectieve studie met propensity score matching in een multi-institutionele onderzoeksdatabase (2007 tot 2022): van 4349 patiënten met BCLC B-HCC voldeden er 1172 aan de criteria voor monotherapie met protonentherapie (68) of TACE (1104); na matching 68 tegen 272 patiënten. <b>Resultaten:</b> langere totale overleving na protonentherapie (HR 0,64; 95%-BI 0,42 tot 0,97; p=0,032), en vaker behoud van een betere leverfunctie (ALBI-graad, gemeten tot 12 maanden; p=0,006). <b>Betekenis:</b> een voor TACE ongunstige uitkomst, maar de protonengroep is klein en geselecteerd als geschikt voor protonentherapie; mediane overlevingen staan niet in het abstract, en de auteurs beperken hun conclusie tot patiënten die voor protonentherapie in aanmerking komen.',
         en='<b>Design:</b> retrospective propensity score matched study in a multi-institutional research database (2007 to 2022): of 4349 patients with BCLC B HCC, 1172 met the criteria for monotherapy with proton beam therapy (68) or TACE (1104); after matching 68 versus 272 patients. <b>Results:</b> longer overall survival after proton beam therapy (HR 0.64; 95% CI 0.42 to 0.97; p=0.032), and more often preserved better liver function (ALBI grade, measured up to 12 months; p=0.006). <b>Meaning:</b> an unfavourable result for TACE, but the proton group is small and selected as suitable for proton therapy; median survival is not given in the abstract, and the authors restrict their conclusion to patients eligible for proton therapy.',
         vgl_nl='Na matching (68 tegen 272 patiënten) langere totale overleving na protonentherapie dan na TACE (HR 0,64; 95%-BI 0,42 tot 0,97; p=0,032); kleine, geselecteerde protonengroep.',
         vgl_en='After matching (68 versus 272 patients) longer overall survival after proton beam therapy than after TACE (HR 0.64; 95% CI 0.42 to 0.97; p=0.032); small, selected proton group.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Efficacy and safety of preoperative TACE in hepatocellular carcinoma beyond Milan criteria: A propensity score matching analysis',
         tijdschrift='European Journal of Surgical Oncology', jaar=2025, doi='10.1016/j.ejso.2025.110248', sk=202507, auteur='Lan et al.',
         score={'d': 'retro', 'n': 675, 'cmp': 1},
         vs=['tace+chirurgie', 'chirurgie'], vsreden='preoperatieve TACE tegenover directe resectie buiten de Milaan-criteria',
         nl='<b>Opzet:</b> retrospectieve studie (2013 tot 2018) bij 675 patiënten met HCC buiten de Milaan-criteria in BCLC-stadium A of B: resectie alleen tegen preoperatieve TACE gevolgd door resectie, met propensity score matching (118 paren). <b>Resultaten:</b> na matching vergelijkbare morbiditeit binnen 30 dagen (29,7% en 27,1%; p=0,67) en opnameduur (12,0 dagen in beide groepen); langere mediane totale overleving (46,0 versus 29,5 maanden; p<0,001) en recidiefvrije overleving (24,0 versus 12,5 maanden; p<0,001) na preoperatieve TACE; in multivariabele analyse HR 0,62 (95%-BI 0,47 tot 0,82) voor totale overleving. <b>Betekenis:</b> wijst op een voordeel van preoperatieve TACE buiten de Milaan-criteria en spreekt daarmee een ander retrospectief cohort op deze pagina tegen (Park et al., slechtere overleving na preoperatieve TACE); niet gerandomiseerd, en waarom patiënten wel of geen TACE kregen en de duur van de follow-up staan niet in het abstract.',
         en='<b>Design:</b> retrospective study (2013 to 2018) of 675 patients with HCC beyond the Milan criteria in BCLC stage A or B: resection alone versus preoperative TACE followed by resection, with propensity score matching (118 pairs). <b>Results:</b> after matching similar 30-day morbidity (29.7% and 27.1%; p=0.67) and hospital stay (12.0 days in both groups); longer median overall survival (46.0 versus 29.5 months; p<0.001) and recurrence-free survival (24.0 versus 12.5 months; p<0.001) after preoperative TACE; in multivariable analysis HR 0.62 (95% CI 0.47 to 0.82) for overall survival. <b>Meaning:</b> points to a benefit of preoperative TACE beyond the Milan criteria and thereby contradicts another retrospective cohort on this page (Park et al., worse survival after preoperative TACE); not randomised, and why patients did or did not receive TACE and the length of follow-up are not given in the abstract.',
         vgl_nl='Buiten de Milaan-criteria (118 gematchte paren): langere mediane totale overleving na preoperatieve TACE dan na directe resectie, 46,0 tegen 29,5 maanden (HR 0,62; 95%-BI 0,47 tot 0,82), zonder verschil in morbiditeit binnen 30 dagen.',
         vgl_en='Beyond the Milan criteria (118 matched pairs): longer median overall survival after preoperative TACE than after upfront resection, 46.0 versus 29.5 months (HR 0.62; 95% CI 0.47 to 0.82), without a difference in 30-day morbidity.',
         pop={'geen': True, 'door': DOOR}),
]

# (pad, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. vgl_sam preoperatieve TACE: tegenstrijdige cohorten
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'nl',
     'Preoperatieve TACE bij resectabel HCC is alleen in retrospectieve, gecorrigeerde cohorten onderzocht en liet geen voordeel zien.',
     'Preoperatieve TACE bij resectabel HCC is alleen in retrospectieve, gecorrigeerde cohorten onderzocht, met tegenstrijdige uitkomsten.'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'nl',
     '(aHR 2,72; p=0,004; Park et al.).',
     '(aHR 2,72; p=0,004; Park et al.), terwijl een ander cohort buiten de Milaan-criteria (BCLC A of B, 118 gematchte paren) op een langere mediane totale overleving wees: 46,0 tegen 29,5 maanden (HR 0,62; Lan et al.).'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'en',
     'Preoperative TACE for resectable HCC has only been studied in retrospective, adjusted cohorts and showed no benefit.',
     'Preoperative TACE for resectable HCC has only been studied in retrospective, adjusted cohorts, with conflicting results.'),
    (('vgl_sam', 'tace+chirurgie|chirurgie'), 'en',
     '(aHR 2.72; p=0.004; Park et al.).',
     '(aHR 2.72; p=0.004; Park et al.), whereas another cohort beyond the Milan criteria (BCLC A or B, 118 matched pairs) pointed to longer median overall survival: 46.0 versus 29.5 months (HR 0.62; Lan et al.).'),
    # 2. vgl_sam TAE: grote retrospectieve studie in de andere richting
    (('vgl_sam', 'tace|tae'), 'nl',
     'Of de chemotherapie in TACE iets toevoegt aan de embolisatie is daarmee niet aangetoond.',
     'Of de chemotherapie in TACE iets toevoegt aan de embolisatie is daarmee niet aangetoond. Een grote retrospectieve studie met matching (490 paren met BCLC B) wijst daarentegen op een langere totale overleving na TACE: 3-jaarsoverleving 44,9% tegen 23,8% (HR 0,556; Zhang et al., JVIR 2025); de groep met bland embolisatie had bij aanvang een slechtere leverfunctie, en een eerdere versie van dezelfde analyse gaf andere aantallen.'),
    (('vgl_sam', 'tace|tae'), 'en',
     'Whether the chemotherapy in TACE adds anything to the embolisation has therefore not been shown.',
     'Whether the chemotherapy in TACE adds anything to the embolisation has therefore not been shown. A large retrospective matched study (490 pairs with BCLC B) by contrast points to longer overall survival after TACE: 3-year survival 44.9% versus 23.8% (HR 0.556; Zhang et al., JVIR 2025); the bland embolisation group had worse liver function at baseline, and an earlier version of the same analysis gave different numbers.'),
    # 3. vgl_sam radiotherapie: protonentherapie bij BCLC B
    (('vgl_sam', 'tace|radiotherapie'), 'nl',
     '(definitieve behandeling of brug naar transplantatie of chirurgie).',
     '(definitieve behandeling of brug naar transplantatie of chirurgie). Bij BCLC B wijst een retrospectieve studie met matching (68 patiënten met protonentherapie tegen 272 met TACE) op een langere totale overleving na protonentherapie (HR 0,64; 95%-BI 0,42 tot 0,97) en vaker behoud van de leverfunctie (Liu et al., Strahlenther Onkol 2025); de protonengroep was klein en geselecteerd.'),
    (('vgl_sam', 'tace|radiotherapie'), 'en',
     '(definitive treatment or bridge to transplantation or surgery).',
     '(definitive treatment or bridge to transplantation or surgery). In BCLC B a retrospective matched study (68 patients with proton beam therapy versus 272 with TACE) points to longer overall survival after proton therapy (HR 0.64; 95% CI 0.42 to 0.97) and more often preserved liver function (Liu et al., Strahlenther Onkol 2025); the proton group was small and selected.'),
]

BESLUITEN = {
 '10.1016/j.jvir.2025.06.014': ('opgenomen', 'retrospectief gematcht (490 paren, BCLC B): TACE tegen bland embolisatie 3-jaars OS 44,9% tegen 23,8%, HR 0,556; tegenwicht voor RCT/meta op pagina; confounding (slechtere leverfunctie TAE). Eerdere versie 10.1016/j.jvir.2024.09.005 met andere aantallen, alleen deze recentste opgenomen; screening-kaart net-embolisatie onjuist'),
 '10.1016/j.jvir.2024.09.005': ('gezien_archief', 'dubbel: eerdere versie van dezelfde analyse door dezelfde groep in JVIR (504 paren, HR 0,517); de recentere versie 10.1016/j.jvir.2025.06.014 (490 paren) is opgenomen'),
 '10.1007/s00066-025-02495-9': ('opgenomen', 'retrospectief gematcht (68 PBT tegen 272 TACE, BCLC B): OS HR 0,64 voor protonentherapie, betere ALBI; voor TACE ongunstige vergelijking; screening-n 4349 is het gescreende aantal (1172 ingesloten)'),
 '10.1016/j.ejso.2025.110248': ('opgenomen', 'retrospectief gematcht (118 paren) preoperatieve TACE buiten Milaan: mediane OS 46,0 tegen 29,5 mnd, HR 0,62; spreekt Park et al. (Eur Radiol 2026, aHR 2,72) tegen; vgl_sam aangepast naar tegenstrijdige uitkomsten'),
 '10.1245/s10434-025-17257-1': ('uitgesteld', 'preoperatieve TACE bij solitair resectabel HCC (378 tegen 4521, eencentrum): abstract in screening afgekapt (tekst tussen < en > weggevallen), kernresultaten voor 3 tot 5 cm niet te verifieren; opnieuw beoordelen met volledig abstract'),
 '10.1016/j.ijrobp.2025.11.062': ('uitgesteld', 'TACE plus RT tegen TACE alleen bij solitair BCLC 0-A (986 tegen 257): abstract afgekapt (p-waarden en subgroepgrenzen weggevallen); bovendien BCLC 0-A, waar TACE geen eerste keus is; opnieuw beoordelen met volledig abstract'),
 '10.3389/fimmu.2025.1667785': ('afgewezen', 'zwak bewijs: eenarmige fase 2 (31), BCLC C, DEB-TACE plus intra-arteriele PD-L1-remmer en anlotinib (screening rct onjuist)'),
 '10.1016/j.jhepr.2025.101336': ('afgewezen', 'geen TACE-vraag: epidemiologie HCC in Spanje'),
 '10.4240/wjgs.v17.i6.105826': ('afgewezen', 'buiten IR: verpleegkundige zorg en mindfulness bij TACE, psychologische eindpunten'),
 '10.1016/j.jvir.2024.12.287': ('gezien_archief', 'congresabstract subgroepen EMERALD-1 zonder abstracttekst; de volledige EMERALD-1-publicatie (Lancet 2025) staat op de pagina'),
 '10.1016/j.jvir.2024.12.288': ('wacht_op_index', 'congresabstract pilot-RCT TACE met of zonder SBRT voor transplantatie, geen abstracttekst in de bestanden'),
 '10.1159/000545594': ('wacht_op_index', 'Liver Cancer 2025 over ICI plus anti-VEGF/TKI met TACE bij lokaal gevorderd HCC: geen abstract in de bestanden'),
 '10.1111/jgh.17024': ('afgewezen', 'zwak bewijs: retrospectief, na matching 36 per arm, LEN-TACE tegen atezolizumab-bevacizumab buiten up-to-seven; geen verschil'),
 '10.1093/bjsopen/zrag007': ('afgewezen', 'buiten indicatie pagina: portatrombose, resectie tegen TACE plus PD-1 en lenvatinib (retrospectief)'),
 '10.1016/j.gassur.2025.101978': ('gezien_archief', 'retrospectief gematcht adjuvante TACE binnen Milaan, alleen RFS-winst in subgroepen (MVI, satellieten, slechte differentiatie); de gerandomiseerde adjuvante TACE-trial (Ma et al., Hepatology 2025) staat op de pagina'),
 '10.3389/fonc.2025.1615911': ('afgewezen', 'zwak bewijs: eenarmig prospectief register TACE plus apatinib (389) bij gevorderd HCC; de RCT van Kan et al. (BMC Med 2025) staat op de pagina'),
 '10.1016/j.acra.2025.02.012': ('afgewezen', 'zwak bewijs: eencentrum, 74 patienten TACE plus ablatie tegen 300 resectie bij HCC 5 cm of groter; abstract afgekapt; TORCH staat op de pagina'),
 '10.1186/s12957-025-03826-x': ('afgewezen', 'prognostische marker (SMI/SII), geen vraag over de behandeling'),
 '10.2147/jhc.s549670': ('gezien_archief', 'retrospectief eencentrum adjuvante TACE bij zeldzaam dual-phenotype HCC (210 tegen 134 na matching); te smal subtype; gerandomiseerde adjuvante TACE-trial staat op de pagina'),
 '10.1097/js9.0000000000004088': ('afgewezen', 'zwak bewijs: retrospectief, adjuvante TACE plus lenvatinib plus PD-1 tegen TACE na resectie; vraag is systemische toevoeging, medianen in abstract inconsistent met de HR'),
 '10.3390/cancers18010033': ('gezien_archief', 'IPTW atezolizumab-bevacizumab tegen locoregionaal (TACE met of zonder RT) bij macrovasculaire invasie: OS gelijk (HR 0,95), PFS beter met systemisch; buiten indicatie van de pagina (lim verwijst bij tumortrombus al naar systemische therapie)'),
 '10.2196/64929': ('afgewezen', 'prognostische marker (AFP-tumorgrootteratio) na resectie, buiten kaart'),
 '10.1097/js9.0000000000004390': ('afgewezen', 'buiten indicatie pagina: Vp4-portatrombose, 125I-stent plus TACE plus systemisch'),
 '10.1177/17588359241306648': ('gezien_archief', 'resectie tegen thermale ablatie na geslaagde TACE-downstaging (185 paren, OS HR 1,22 niet significant); vraag gaat over de vervolgbehandeling, niet over TACE; overlappend multicentercohort met 10.1177/17588359251316665 met tegengestelde conclusie'),
 '10.1177/17588359251316665': ('gezien_archief', 'resectie tegen MWA na TACE-conversie (zelfde groep en periode als 10.1177/17588359241306648, overlappend cohort), resectie betere OS (HR 1,83); vraag gaat over de vervolgbehandeling, abstract deels afgekapt'),
 '10.1111/hepr.70070': ('gezien_archief', 'Japans multicentercohort overleving over twee tijdperken; TACE verbeterde niet over de tijd bij BCLC A, maar geen vergelijking van behandelingen'),
 '10.3389/fphar.2025.1657794': ('gezien_archief', 'retrospectief adjuvante TACE tegen HAIC na resectie; hoort bij haic-hcc; gerandomiseerde adjuvante TACE-trial staat op de pagina'),
 '10.1186/s12916-025-04446-8': ('gezien_archief', 'retrospectief gematcht TACE tegen HAIC bij intermediair HCC per radiologisch patroon; alleen p-waarden voor PFS, abstract deels afgekapt; hoort vooral bij haic-hcc; RCT HAIC tegen TACE (JNCC 2026) staat op de pagina'),
 '10.1016/j.medj.2025.100635': ('afgewezen', 'commentaar zonder eigen data (screening rct onjuist)'),
 '10.1097/js9.0000000000002890': ('afgewezen', 'zwak bewijs: retrospectief eencentrum (158), HAIC-TACE plus systemisch in drie groepen, niet gecorrigeerd'),
 '10.4251/wjgo.v17.i1.99834': ('afgewezen', 'editorial over HAIC-meta-analyse, geen eigen data'),
 '10.4251/wjgo.v17.i3.99068': ('afgewezen', 'editorial over HAIC-netwerkmeta, geen eigen data'),
 '10.1177/17588359251357719': ('gezien_archief', 'narratieve review ICI-combinaties bij embolisatiegeschikt HCC; de trials zelf (EMERALD-1, LEAP-012) staan op de pagina'),
 '10.4251/wjgo.v17.i3.102932': ('afgewezen', 'editorial over HAIC-netwerkmeta, geen eigen data'),
 '10.1016/j.annonc.2025.05.542': ('gezien_archief', 'dubbel: congresabstract TALENTACE; de volledige publicatie (Lancet Gastroenterol Hepatol 2026) staat op de pagina'),
 '10.1007/s12072-025-10895-3': ('gezien_archief', 'IPTW TACE plus atezolizumab-bevacizumab tegen atezolizumab-bevacizumab (311): OS 26,8 tegen 14,9 mnd; zelfde richting als Zhang et al. (Liver Cancer 2026) en de andere gecorrigeerde cohorten op de pagina, voegt niets nieuws toe'),
 '10.1007/s00432-025-06257-z': ('afgewezen', 'geen vergelijking van behandelingen: ouderen tegen jongeren binnen TACE plus ICI plus MTT'),
 '10.3389/fimmu.2025.1661923': ('afgewezen', 'zwak bewijs: retrospectief, gemengde adjuvante therapieen na resectie bij hoog risico; TACE alleen als subgroep'),
 '10.1097/js9.0000000000001872': ('afgewezen', 'co-medicatie (metformine) bij TACE, retrospectief; geen vraag over de procedure'),
 '10.1159/000549979': ('gezien_archief', 'Japans retrospectief, sandwich-TACE tijdens atezolizumab-bevacizumab, 49 per arm na matching; klein, zelfde richting als de grotere gecorrigeerde cohorten op de pagina'),
 '10.1097/meg.0000000000003069': ('afgewezen', 'buiten kaart: HCC in ectopisch leverweefsel, casuistiek'),
}


def zet(c, pad, taal, waarde=None):
    obj = c[taal]
    for p in pad[:-1]:
        obj = obj[p]
    if waarde is None:
        return obj[pad[-1]]
    obj[pad[-1]] = waarde


def main():
    titels = {}
    for jaar in ('2024', '2025'):
        for it in json.load(open(f'data/archief/screening/{jaar}.json'))['items']:
            if (it.get('doi') or '').lower() in BESLUITEN:
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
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
        g.append({'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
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
