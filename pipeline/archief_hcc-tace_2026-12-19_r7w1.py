#!/usr/bin/env python3
# Archiefronde 2026-12-19 23:01, kaart hcc-tace (run r7, werker 1): de eerste 40 open niveau-A-items van 2020
# (hoogste score eerst; 2021 had geen open items meer), na de eerdere hcc-tace-scripts van 2026-12-19.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2020.json; volledige teksten waren
# voor deze items niet beschikbaar in data/archief/volledig. Eerste auteur uit het screeningrecord.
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
    dict(lijst='latest', groep='b',
         titel='Liver Resection for Multiple Hepatocellular Carcinomas: A Japanese Nationwide Survey',
         tijdschrift='Annals of Surgery', jaar=2020, doi='10.1097/sla.0000000000003192', sk=202001, auteur='Fukami et al.',
         score={'d': 'retro', 'n': 3246, 'mc': 1, 'cmp': 1},
         vs=['tace', 'chirurgie'], vsreden='leverresectie tegenover TACE bij meerdere HCC-haarden (hooguit drie)',
         nl='<b>Opzet:</b> retrospectieve analyse van een Japans landelijk register (77.268 patiënten met HCC, van wie 27.164 met meerdere haarden); na uitsluiting van Child-Pugh B/C, meer dan drie tumoren en andere behandelingen 3246 patiënten (1944 na leverresectie, 1302 na TACE), vergeleken met propensity score matching (1089 paren). <b>Resultaten:</b> 5-jaarsoverleving 60,0% na resectie tegen 41,6% na TACE (p<0,001); bij een tumor van 30 mm of groter 53,0% tegen 32,7% (p<0,001). TACE was in de multivariate analyse een onafhankelijke voorspeller van slechtere overleving. <b>Betekenis:</b> bij Child-Pugh A met twee of drie haarden hangt resectie samen met een langere overleving dan TACE. Niet gerandomiseerd: matching corrigeert alleen voor geregistreerde factoren, en de keuze voor resectie hangt ook af van ligging en leverreserve; complicaties staan niet in het abstract.',
         en='<b>Design:</b> retrospective analysis of a Japanese nationwide survey (77,268 patients with HCC, 27,164 with multiple tumours); after excluding Child-Pugh B/C, more than three tumours and other treatments, 3246 patients (1944 after liver resection, 1302 after TACE), compared with propensity score matching (1089 pairs). <b>Results:</b> 5-year survival 60.0% after resection versus 41.6% after TACE (p<0.001); with a tumour of 30 mm or larger 53.0% versus 32.7% (p<0.001). TACE was an independent predictor of poorer survival in multivariate analysis. <b>Significance:</b> in Child-Pugh A with two or three tumours, resection is associated with longer survival than TACE. Not randomised: matching corrects only for recorded factors, and the choice of resection also depends on location and liver reserve; complications are not reported in the abstract.',
         vgl_nl='Japans landelijk register, hooguit drie haarden, Child-Pugh A: 5-jaarsoverleving 60,0% na resectie tegen 41,6% na TACE (1089 gematchte paren; p<0,001); niet gerandomiseerd.',
         vgl_en='Japanese nationwide survey, up to three tumours, Child-Pugh A: 5-year survival 60.0% after resection versus 41.6% after TACE (1089 matched pairs; p<0.001); not randomised.',
         pop={'nmax': 3, 'bewijs': ['The exclusion criteria were Child-Pugh B/C, treatment other than LR and TACE, >3 tumors, and insufficient available data.'], 'door': DOOR}),
    dict(lijst='latest', groep='chir',
         titel='Liver Resection Versus Embolization for Recurrent Hepatocellular Carcinoma',
         tijdschrift='World Journal of Surgery', jaar=2020, doi='10.1007/s00268-019-05225-2', sk=202001, auteur='Midorikawa et al.',
         score={'d': 'retro', 'n': 292, 'cmp': 1},
         vs=['tace', 'chirurgie'], vsreden='herhaalde leverresectie tegenover TACE bij intrahepatisch recidief',
         nl='<b>Opzet:</b> retrospectief cohort van patiënten met intrahepatisch recidief na resectie van HCC, met hooguit drie haarden; overleving na eerste (1234), tweede (273) en derde resectie (90), en na het eerste recidief herhaalde resectie tegen TACE na propensity score matching (146 paren). Mediane follow-up 3,1 jaar. <b>Resultaten:</b> mediane overleving na het eerste recidief 5,7 jaar na herhaalde resectie tegen 3,1 jaar na TACE (p<0,001); na het tweede recidief 6,2 tegen 3,4 jaar (41 paren; p=0,010). <b>Betekenis:</b> bij een recidief met hooguit drie haarden hangt herhaalde resectie samen met een langere overleving dan TACE. Niet gerandomiseerd; het aantal centra, complicaties per behandeling en tumorgrootte staan niet in het abstract, en ablatie als alternatief bij een klein recidief is niet onderzocht.',
         en='<b>Design:</b> retrospective cohort of patients with intrahepatic recurrence after resection of HCC, with up to three lesions; survival after first (1234), second (273) and third resection (90), and after first recurrence repeat resection versus TACE after propensity score matching (146 pairs). Median follow-up 3.1 years. <b>Results:</b> median survival after first recurrence 5.7 years after repeat resection versus 3.1 years after TACE (p<0.001); after second recurrence 6.2 versus 3.4 years (41 pairs; p=0.010). <b>Significance:</b> in recurrence with up to three lesions, repeat resection is associated with longer survival than TACE. Not randomised; the number of centres, complications per treatment and tumour size are not reported in the abstract, and ablation as an alternative for small recurrence was not studied.',
         vgl_nl='Recidief met hooguit drie haarden: mediane overleving 5,7 jaar na herhaalde resectie tegen 3,1 jaar na TACE (146 gematchte paren; p<0,001); niet gerandomiseerd.',
         vgl_en='Recurrence with up to three lesions: median survival 5.7 years after repeat resection versus 3.1 years after TACE (146 matched pairs; p<0.001); not randomised.',
         pop={'nmax': 3, 'bewijs': ['Patients with intrahepatic recurrence with up to three lesions were included.'], 'door': DOOR}),
]

# Bestaande publicaties op hcc-tace zonder correctie (geen enkele heeft nog bron: auto; dit zijn de laatste twee)
POP_BESTAAND = {
    'doi.org/10.1159/000549979': {'geen': True, 'bewijs': ['We retrospectively analyzed 398 patients who started Atezo/Bev therapy between October 2020 and April 2024.'], 'door': DOOR},
    'doi.org/10.1093/bjsopen/zrag007': {'geen': True, 'bewijs': ['enrolled patients with hepatocellular carcinoma and PVTT who received either liver resection or transarterial chemoembolization, each combined with PD-1 inhibitors and lenvatinib'], 'door': DOOR},
}

# (groep-id, vgl-paar, veld, taal, oude tekst (deel), nieuwe tekst)
VERVANG = [
    # 1. conclusie resectie tegen TACE in groep b: Fukami et al. (Ann Surg 2020) erbij
    ('b', 'tace|chirurgie', 'k', 'nl',
     'Langere overleving na resectie dan na TACE bij BCLC B, in een meta-analyse van niet-gerandomiseerde studies.',
     'Langere overleving na resectie dan na TACE bij BCLC B en bij hooguit drie haarden, in niet-gerandomiseerde studies.'),
    ('b', 'tace|chirurgie', 'k', 'en',
     'Longer survival after resection than after TACE in BCLC B, in a meta-analysis of non-randomised studies.',
     'Longer survival after resection than after TACE in BCLC B and with up to three tumours, in non-randomised studies.'),
    # 2. overleving: Fukami et al.
    ('b', 'tace|chirurgie', 'o', 'nl',
     '(Bogdanovic et al., Int J Surg 2023).',
     '(Bogdanovic et al., Int J Surg 2023); bij hooguit drie haarden en Child-Pugh A 5-jaarsoverleving 60,0% tegen 41,6% in 1089 gematchte paren (Fukami et al., Ann Surg 2020).'),
    ('b', 'tace|chirurgie', 'o', 'en',
     '(Bogdanovic et al., Int J Surg 2023).',
     '(Bogdanovic et al., Int J Surg 2023); with up to three tumours and Child-Pugh A 5-year survival 60.0% versus 41.6% in 1089 matched pairs (Fukami et al., Ann Surg 2020).'),
    # 3. conclusie groep chir: recidief, Midorikawa et al. (World J Surg 2020)
    ('chir', 'tace|chirurgie', 'k', 'nl',
     'Na geslaagde downstaging een betere overleving na levertransplantatie dan met voortgezette locoregionale en systemische behandeling.',
     'Na geslaagde downstaging een betere overleving na levertransplantatie dan met voortgezette locoregionale en systemische behandeling; bij een recidief langer na herhaalde resectie dan na TACE (niet gerandomiseerd).'),
    ('chir', 'tace|chirurgie', 'k', 'en',
     'After successful downstaging, better survival after liver transplantation than with continued locoregional and systemic treatment.',
     'After successful downstaging, better survival after liver transplantation than with continued locoregional and systemic treatment; for recurrence longer after repeat resection than after TACE (non-randomised).'),
    # 4. overleving groep chir: Midorikawa et al.
    ('chir', 'tace|chirurgie', 'o', 'nl',
     '5-jaarsoverleving 77,5% tegen 31,2% (HR 0,32; XXL; Lancet Oncol 2020).',
     '5-jaarsoverleving 77,5% tegen 31,2% (HR 0,32; XXL; Lancet Oncol 2020); bij een recidief met hooguit drie haarden mediane overleving 5,7 jaar na herhaalde resectie tegen 3,1 jaar na TACE (146 gematchte paren; p<0,001; Midorikawa et al., World J Surg 2020).'),
    ('chir', 'tace|chirurgie', 'o', 'en',
     '5-year survival 77.5% versus 31.2% (HR 0.32; XXL; Lancet Oncol 2020).',
     '5-year survival 77.5% versus 31.2% (HR 0.32; XXL; Lancet Oncol 2020); for recurrence with up to three lesions median survival 5.7 years after repeat resection versus 3.1 years after TACE (146 matched pairs; p<0.001; Midorikawa et al., World J Surg 2020).'),
]

BESLUITEN = {
 # opgenomen
 '10.1097/sla.0000000000003192': ('opgenomen', 'Japans landelijk register, PSM 1089 paren, meerdere HCC (hooguit drie), Child-Pugh A: 5-jaars OS 60,0 tegen 41,6% resectie tegen TACE; grootste gematchte vergelijking resectie tegen TACE bij multinodulair HCC, ongunstig voor TACE'),
 '10.1007/s00268-019-05225-2': ('opgenomen', 'recidief HCC hooguit drie haarden, PSM 146 paren: mediane OS 5,7 tegen 3,1 jaar herhaalde resectie tegen TACE; eerste vergelijking bij recidief op de pagina, ongunstig voor TACE'),
 # gezien_archief
 '10.1016/j.clinre.2020.05.012': ('gezien_archief', 'dubbelblinde gerandomiseerde fase 2 PRODIGE 16 (78) TACE plus sunitinib tegen placebo: primair eindpunt bloeding en leverfalen; PFS 9,05 tegen 5,51 en OS 25,0 tegen 20,5 mnd zonder toets; fase 3-trials met TACE plus systemische therapie staan op de pagina'),
 '10.1186/s12957-020-02017-0': ('gezien_archief', 'meta-analyse 31 overwegend observationele studies (5125) TACE plus sorafenib: OS als gestandaardiseerd verschil (SMD), methodologisch zwak; TACTICS, TACE-2 en de meta-analyses Trovato en Liu op de pagina wegen zwaarder'),
 '10.21037/atm.2020.02.115': ('gezien_archief', 'meta-analyse 14 vergelijkende studies (5 met placebo) TACE plus sorafenib tegen TACE: OS HR 0,65; overwegend niet gerandomiseerd; de RCTs TACTICS (OS HR 0,861; p=0,40) en TACE-2 op de pagina wegen zwaarder'),
 '10.1177/0300891620945029': ('gezien_archief', 'meta-analyse TACE plus sorafenib tegen TACE plus placebo: geen winst in progressie (HR 0,94) of overleving, meer graad 3/4 toxiciteit; aantal trials en patienten niet in abstract; bevestigt TACE-2 en TACTICS op de pagina'),
 '10.4251/wjgo.v12.i6.663': ('gezien_archief', 'eenarmige fase 2 (66) sorafenib plus TACE-HAIC: mediane PFS 13,1 mnd; geen controle-arm; hoort eerder bij haic-hcc'),
 '10.1016/j.jhepr.2020.100196': ('gezien_archief', 'meta-onderzoek 53 TACE-RCTs: 25% correct geregistreerd, 49% niet; 30% van de geregistreerde met afwijkend primair eindpunt; geen klinische uitkomst; relevant voor publicatiebias (signalering), naast 10.1007/s00330-020-06900-y; screening rct onjuist'),
 '10.2214/ajr.19.21669': ('gezien_archief', 'eencentrum retrospectief PSM DEB-TACE 30-60 micrometer tegen cisplatine-cTACE (607): geen verschil in complicaties (1,7 tegen 1,8%), respons of TTP; RCTs PRECISION V, JIVROSG-1302 en Zhou et al. 2024 op de pagina; mogelijk overlap met Asan-cohorten (10.3390/cancers12051116)'),
 '10.1016/j.ijnurstu.2020.103641': ('gezien_archief', 'RCT (78) wisselhouding na femorale TACE: minder rugpijn zonder meer bloeding; verpleegkundige nazorg, geen oncologische uitkomst; transradiale toegang (Zhang et al., Eur Radiol 2022) op de pagina'),
 '10.2147/cmar.s251605': ('gezien_archief', 'big-data-cohort PSM adjuvante TACE bij MVI (695): DFS HR 0,69 en OS HR 0,66 na PSM, ongecorrigeerd geen verschil; past in de hoog-risicosubgroep van Chen et al. (HPB 2020) op de pagina'),
 '10.3747/co.27.5891': ('gezien_archief', 'Canadese richtlijn (Cancer Care Ontario) niet-chirurgische behandeling gevorderd HCC (literatuur tot 2018): TACE bij intermediair HCC, geen bewijs voor sorafenib erbij; achterhaald door de nieuwere richtlijnen (EASL, BCLC) op de pagina'),
 '10.3748/wjg.v26.i10.1042': ('gezien_archief', 'drie centra PSM adjuvante TACE (189 paren): langere OS (p<0,001), winst ook zonder MVI; afwijkend van Chen et al. (HPB 2020) en de fase 3-RCT Ma et al. (Hepatology 2025) op de pagina, die zwaarder wegen'),
 '10.1111/jgh.15060': ('gezien_archief', 'vier centra retrospectief PSM resectie tegen TACE bij infiltratief HCC (319): mediane OS 17,5 tegen 7,3 mnd voor PSM; nichepopulatie met portatrombus; abstract afgekapt; Zhou et al. (Ann Hepatol 2022) dekt groot HCC'),
 '10.3390/cancers12051116': ('gezien_archief', 'eencentrum PSM TACE plus RT tegen TACE plus sorafenib bij portatrombus (87 paren): na matching geen verschil in PFS of OS; portatrombus buiten de indicatie van deze pagina'),
 '10.1016/j.ejrad.2020.108966': ('gezien_archief', 'multicenter prospectief (131 patienten) DEB-TACE met 100-micrometer partikels: ernstige complicaties 6,8%, geen behandelingsgerelateerde sterfte, 2-jaars OS 55,96%; eenarmig; veiligheid DEB-TACE al gedekt door PRECISION V en Brown et al. (JCO 2016); screening n=223 zijn haarden'),
 '10.3389/fonc.2020.00347': ('gezien_archief', 'multicenter retrospectief PSM SBRT tegen TACE bij inoperabel BCLC A (95 paren): betere lokale controle met SBRT (5 jaar 56,9 tegen 36,6%), OS niet verschillend (p=0,29); bevestigt de meta-analyse van RCTs Kuehnle et al. (Cancer 2025) op de pagina, tumoren voor matching ongelijk (3,4 tegen 7,2 cm)'),
 '10.3389/fonc.2020.01754': ('gezien_archief', 'eencentrum PSM adjuvante TACE bij BCLC A (115 paren): geen verschil in RFS (HR 0,847) of OS (HR 0,995); bevestigt Feng et al. (Front Oncol 2023) en Chen et al. (HPB 2020, geen winst zonder MVI) op de pagina'),
 '10.1002/ctm2.137': ('gezien_archief', 'eencentrum PSM adjuvante TACE naar CTC-status (64 paren CTC-positief): OS en TTR beter alleen bij CTC-positief; biomarker voor selectie, hypothesegenererend; adjuvante TACE gedekt door Chen et al. en Ma et al.'),
 '10.1016/j.hpb.2019.12.011': ('gezien_archief', 'eencentrum IPW resectie tegen TACE buiten Milaan (226): OS niet verschillend (p=0,500), DFS 11 tegen 8 mnd in voordeel van resectie; klein, abstract deels afgekapt; Bogdanovic et al. en Fukami et al. op de pagina wegen zwaarder'),
 '10.1111/1751-2980.12911': ('afgewezen', 'zwak bewijs: TACE plus sorafenib tegen TACE bij BCLC B, 30 tegen 34, gemiddelde TTP beter, OS niet (p=1,000); screening prosp onjuist (niet gerandomiseerd)'),
 # wacht_op_index
 '10.1007/s00270-020-02514-5': ('wacht_op_index', 'meta-analyse TAE/TACE tegen spoedchirurgie bij geruptureerd HCC (CVIR 2020): geen abstract en geen PMID in de bestanden'),
 # afgewezen
 '10.1016/j.intimp.2020.106375': ('afgewezen', 'zwak bewijs: pilot dendritische-celvaccin, 20 patienten in vier groepen; geen TACE-vraag'),
 '10.3350/cmh.2019.0021n': ('afgewezen', 'narratieve review (TACE-refractairheid en overstap naar systemische therapie), geen eigen data; screening rct onjuist'),
 '10.1080/13880209.2020.1799040': ('afgewezen', 'buiten IR: Chinees kruidenmiddel (Jinlong-capsule) bij TACE, meta-analyse van Chinese studies'),
 '10.1016/j.clinre.2020.09.006': ('afgewezen', 'buiten IR: aspirinegebruik bij HCC na resectie of TACE (meta-analyse observationeel)'),
 '10.1007/s00117-020-00722-1': ('afgewezen', 'narratieve review (Duits) over immuuntherapie en IR, geen eigen data; screening rct onjuist'),
 '10.7150/jca.44847': ('afgewezen', 'predictiemodel voor TACE-refractairheid, geen behandelvergelijking; screening rct onjuist'),
 '10.1097/md.0000000000020962': ('afgewezen', 'geen getallen: meta-analyse TACE plus sorafenib zonder effectmaten of aantallen in het abstract'),
 '10.1080/17474124.2020.1823215': ('afgewezen', 'prognostische biomarker (VEGF) bij cTACE en DEB-TACE, geen behandelvergelijking'),
 '10.1097/meg.0000000000001637': ('afgewezen', 'zwak bewijs: add-on sorafenib bij TACE-refractairheid, 22 patienten in de behandelarm'),
 '10.1016/j.jceh.2020.10.007': ('afgewezen', 'zwak bewijs: N-acetylcysteine bij postembolisatiesyndroom, niet gerandomiseerd, surrogaateindpunt transaminasen'),
 '10.1016/j.diabres.2020.108375': ('afgewezen', 'prognostische factor (diabetes) bij TACE, geen behandelvergelijking'),
 '10.4103/jcrt.jcrt_801_19': ('afgewezen', 'zwak bewijs: TACE plus apatinib bij macrovasculaire invasie, PSM 40 paren'),
 '10.3389/fonc.2020.00970': ('gezien_archief', 'eencentrum PSM TACE plus apatinib tegen TACE bij BCLC C (90 paren): OS 13,0 tegen 8,0 mnd; de multicenter-RCT apatinib (Kan et al., BMC Medicine 2025) op de pagina weegt zwaarder; mogelijk zelfde groep'),
 '10.1111/hepr.13582': ('afgewezen', 'systematische review HCC na Fontan-chirurgie, overwegend case reports, geen TACE-uitkomst'),
 '10.26355/eurrev_202002_20206': ('afgewezen', 'zwak bewijs: arseentrioxide-beads tegen arseentrioxide-cTACE, 38 tegen 48, geen getallen in abstract'),
 '10.21037/atm-20-7244': ('afgewezen', 'zwak bewijs: eencentrum RCT (80) TACE plus apatinib bij recidief, PFS 17,2 tegen 12,5 mnd (p=0,041), OS niet verschillend; klein; multicenter-RCT apatinib op de pagina'),
 '10.1097/cad.0000000000000913': ('afgewezen', 'prognostische biomarker (PLR) bij TACE plus apatinib; abstract afgekapt'),
 '10.1002/jcla.23633': ('afgewezen', 'zwak bewijs: HIFU plus TACE tegen TACE (68 tegen 54), niet gerandomiseerd, onduidelijke eindpunten'),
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
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
