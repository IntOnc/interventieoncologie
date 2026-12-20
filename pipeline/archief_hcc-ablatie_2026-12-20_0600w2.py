#!/usr/bin/env python3
# Archiefronde 2026-12-20 06:00, kaart hcc-ablatie (werker 2): 40 open niveau-A-items (39 uit 2014, 1 uit 2013 met de
# hoogste score), na aftrek van pipeline/gezien.json. Herhaalbaar: elke stap controleert of hij al gedaan is.
# Getallen letterlijk uit de abstracts in data/archief/screening/2014.json (geen volledige tekst in
# data/archief/volledig voor deze items). Eerste auteur uit 'auteurs' van de screening. Publicatiemaand niet te
# bevestigen: sorteersleutel 201401.
# Opgenomen (2, latest): Huang (Br J Surg 2014, kwaliteit van leven na resectie tegen RFA, prospectief) en
# Yi (Chin J Cancer Res 2014, RCT TACE plus RFA of microwave tegen ablatie alleen tot 7 cm).
# Tekstwijzigingen (3 velden, beide talen): res_groepen klein ablatie|chirurgie b (kwaliteit van leven),
# res_groepen groot ablatie+tace|ablatie o en n (derde RCT). Plus vgl_res voor beide studies.
# Populatie: de twee opgenomen publicaties (geen auto-items meer op hcc-ablatie).
import json, re, sys

DATUM = '2026-12-20'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM

AFK = {'Chinese Journal of Cancer Research': 'Chin J Cancer Res'}


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Quality of life after surgical resection compared with radiofrequency ablation for small hepatocellular carcinomas',
         tijdschrift='British Journal of Surgery', jaar=2014, doi='10.1002/bjs.9539', sk=201401,
         auteur='Huang et al.', score={'d': 'prosp', 'n': 389, 'cmp': 1, 't': 'B'},
         vs=['rfa', 'chirurgie'], vsreden='kwaliteit van leven na percutane RFA tegen resectie bij solitair HCC tot 3 cm, prospectief parallel cohort', groep='klein',
         vgl_nl='Eén HCC tot 3 cm (389 patiënten, prospectief, niet gerandomiseerd): <span class="irplus">betere kwaliteit van leven na RFA</span> op elk meetmoment tot 3 jaar, overleving niet verschillend.',
         vgl_en='Single HCC up to 3 cm (389 patients, prospective, not randomised): <span class="irplus">better quality of life after RFA</span> at every time point up to 3 years, survival not different.',
         nl='<b>Opzet:</b> prospectief, niet-gerandomiseerd parallel cohort (2006 tot 2009) bij 389 patiënten met een nieuw gediagnosticeerd solitair HCC tot 3 cm, behandeld met resectie of percutane RFA; kwaliteit van leven gemeten met de FACT-Hep-vragenlijst. <b>Resultaten:</b> vragenlijsten volledig ingevuld door 99,7% bij aanvang en 95,1% (289 van 304) na 3 jaar. Totaalscores voor kwaliteit van leven na 3, 6, 12, 24 en 36 maanden beter na RFA dan na resectie (p<0,001, p<0,001, p=0,001, p=0,003 en p=0,025). Ziektevrije en totale overleving niet significant verschillend. Bijkomende ziekte, cirrose en resectie voorspelden een slechtere score. <b>Betekenis:</b> een van de weinige studies met kwaliteit van leven als eindpunt na ablatie tegenover resectie, met een hoge respons tot 3 jaar. Niet gerandomiseerd: het abstract geeft de toewijzing en de scores per groep niet, dus verschillen in uitgangssituatie kunnen meespelen; het verschil wordt kleiner na 3 jaar.',
         en='<b>Design:</b> prospective, non-randomised parallel cohort (2006 to 2009) of 389 patients with a newly diagnosed solitary HCC up to 3 cm treated with resection or percutaneous RFA; quality of life measured with the FACT-Hep questionnaire. <b>Results:</b> questionnaires completed fully by 99.7% at baseline and 95.1% (289 of 304) at 3 years. Total quality-of-life scores at 3, 6, 12, 24 and 36 months better after RFA than after resection (p<0.001, p<0.001, p=0.001, p=0.003 and p=0.025). Disease-free and overall survival not significantly different. Concomitant disease, cirrhosis and resection predicted a worse score. <b>Meaning:</b> one of the few studies with quality of life as the endpoint after ablation versus resection, with high response up to 3 years. Not randomised: the abstract does not report allocation or scores per group, so baseline differences may play a role; the difference narrows by 3 years.',
         pop={'gmax': 3.0, 'nmax': 1, 'bewijs': ['patients with newly diagnosed solitary, small (3 cm or less) HCC were invited to participate in this non-randomized prospective parallel cohort study'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Radiofrequency ablation or microwave ablation combined with transcatheter arterial chemoembolization in treatment of hepatocellular carcinoma by comparing with radiofrequency ablation alone',
         tijdschrift='Chinese Journal of Cancer Research', jaar=2014, doi='10.3978/j.issn.1000-9604.2014.02.09', sk=201401,
         auteur='Yi et al.', score={'d': 'rct', 'n': 94, 'cmp': 1, 't': 'C'},
         vs=['ablatie+tace', 'ablatie'], vsreden='gerandomiseerd: TACE plus RFA of microwave tegen RFA of microwave alleen bij HCC tot 7 cm', groep='groot',
         vgl_nl='Tot 7 cm (94 patiënten, één centrum): 5-jaarsoverleving 61,7% met TACE plus RFA of microwave tegen 44,7% met ablatie alleen (HR 0,526; p=0,002).',
         vgl_en='Up to 7 cm (94 patients, single centre): 5-year survival 61.7% with TACE plus RFA or microwave versus 44.7% with ablation alone (HR 0.526; p=0.002).',
         nl='<b>Opzet:</b> gerandomiseerde trial in één Chinees centrum (2008 tot 2010) bij 94 patiënten met HCC tot 7 cm: TACE gevolgd door RFA of microwave tegen RFA of microwave alleen; primair eindpunt totale overleving. <b>Resultaten:</b> overleving na 1, 3 en 5 jaar 93,6%, 68,1% en 61,7% met de combinatie tegen 85,1%, 59,6% en 44,7% met ablatie alleen (HR 0,526; 95% BI 0,334 tot 0,823; p=0,002); recidiefvrije overleving HR 0,582 (95% BI 0,368 tot 0,895; p=0,008). Overleden 17 tegen 25 patiënten. <b>Betekenis:</b> bevestigt de richting van de grotere RCT van Peng (J Clin Oncol 2013) bij tumoren tot 7 cm. Klein en uit één centrum; RFA en microwave zijn samengenomen, het abstract geeft geen uitsplitsing naar tumorgrootte en noemt geen getallen voor bijwerkingen.',
         en='<b>Design:</b> randomised trial at a single Chinese centre (2008 to 2010) of 94 patients with HCC up to 7 cm: TACE followed by RFA or microwave versus RFA or microwave alone; primary endpoint overall survival. <b>Results:</b> survival at 1, 3 and 5 years 93.6%, 68.1% and 61.7% with the combination versus 85.1%, 59.6% and 44.7% with ablation alone (HR 0.526; 95% CI 0.334 to 0.823; p=0.002); recurrence-free survival HR 0.582 (95% CI 0.368 to 0.895; p=0.008). Deaths 17 versus 25 patients. <b>Meaning:</b> confirms the direction of the larger RCT by Peng (J Clin Oncol 2013) for tumours up to 7 cm. Small and single centre; RFA and microwave are pooled, and the abstract gives no breakdown by tumour size and no figures for adverse events.',
         pop={'gmax': 7.0, 'bewijs': ['A prospective, randomized, controlled trial was conducted on 94 patients with HCC ≤7 cm at a single tertiary referral center'], 'door': DOOR}),
]

TEKST = {}

B_NL_OUD = 'kosten over 90 dagen minder dan de helft (Verenigde Staten; Charalel et al., Am J Roentgenol 2024).'
B_EN_OUD = 'costs over 90 days less than half (United States; Charalel et al., Am J Roentgenol 2024).'
O_NL_OUD = '3-jaarsoverleving 69,6% tegen 54,3% met microwave alleen bij 3 tot 5 cm (p=0,02; Zaitoun et al., Int J Hyperthermia 2021);'
O_EN_OUD = '3-year survival 69.6% versus 54.3% with microwave alone for 3 to 5 cm (p=0.02; Zaitoun et al., Int J Hyperthermia 2021);'
N_NL_OUD = "Twee RCT's met verschillende populaties; Peng includeerde tumoren tot 7 cm in één centrum."
N_EN_OUD = 'Two RCTs with different populations; Peng included tumours up to 7 cm at a single centre.'
GROEP_TEKST = {
    'nl': [('klein', 'ablatie|chirurgie', 'b', B_NL_OUD,
            B_NL_OUD + ' Kwaliteit van leven tot 3 jaar beter na RFA (prospectief, niet gerandomiseerd, 389 patiënten; Huang et al., Br J Surg 2014).'),
           ('groot', 'ablatie+tace|ablatie', 'o', O_NL_OUD,
            O_NL_OUD + ' 5-jaarsoverleving 61,7% tegen 44,7% met TACE plus RFA of microwave bij HCC tot 7 cm (HR 0,526; Yi et al., Chin J Cancer Res 2014);'),
           ('groot', 'ablatie+tace|ablatie', 'n', N_NL_OUD,
            "Drie RCT's met verschillende populaties; Peng en Yi includeerden tumoren tot 7 cm, elk in één centrum.")],
    'en': [('klein', 'ablatie|chirurgie', 'b', B_EN_OUD,
            B_EN_OUD + ' Quality of life up to 3 years better after RFA (prospective, not randomised, 389 patients; Huang et al., Br J Surg 2014).'),
           ('groot', 'ablatie+tace|ablatie', 'o', O_EN_OUD,
            O_EN_OUD + ' 5-year survival 61.7% versus 44.7% with TACE plus RFA or microwave for HCC up to 7 cm (HR 0.526; Yi et al., Chin J Cancer Res 2014);'),
           ('groot', 'ablatie+tace|ablatie', 'n', N_EN_OUD,
            'Three RCTs with different populations; Peng and Yi included tumours up to 7 cm, each at a single centre.')],
}

BESLUITEN = {
 '10.1177/0284185114521108': ('afgewezen', 'buiten kaartvraag: follow-upalgoritme met CEUS na RFA (588 patiënten), diagnostische vraag zonder behandeluitkomst'),
 '10.1245/s10434-014-3585-x': ('afgewezen', 'narratieve review van vier RCTs resectie tegen ablatie (screening als RCT onjuist); de RCTs en recentere meta-analyses staan op de pagina'),
 '10.1002/bjs.9539': ('opgenomen', 'prospectief parallel cohort (389 patiënten, solitair HCC tot 3 cm): kwaliteit van leven (FACT-Hep) beter na RFA dan na resectie op elk meetmoment tot 3 jaar, overleving gelijk; enige bron op de pagina voor kwaliteit van leven; latest, vgl_res en belasting in de vergelijking met chirurgie'),
 '10.1111/jebm.12100': ('afgewezen', 'buiten kaartvraag: kwaliteitsbeoordeling van 19 systematische reviews RFA tegen resectie, geen eigen uitkomsten; de pagina steunt op recentere meta-analyses van RCTs (Charbonneau, HPB 2024)'),
 '10.1016/j.clinre.2014.04.010': ('afgewezen', 'zwak bewijs: meta-analyse van kleine studies CIK-cellen bij TACE of TACE plus RFA, alleen odds ratios zonder kwaliteitsbeoordeling; de fase 3-trial (Lee, Gastroenterology 2015) staat op de pagina'),
 '10.1097/md.0000000000000122': ('gezien_archief', 'meta-analyse van 6 retrospectieve studies RFA tegen herresectie bij recidief: OS gelijk, DFS slechter na RFA; Xia (JAMA Oncol 2020, RCT), Yeow (World J Surg 2022) en Yang (Int J Hyperthermia 2021) op de pagina'),
 '10.3978/j.issn.1000-9604.2014.02.09': ('opgenomen', 'RCT (94 patiënten, één centrum, HCC tot 7 cm): TACE plus RFA of microwave tegen ablatie alleen, 5-jaars OS 61,7% tegen 44,7% (HR 0,526); derde RCT in de vergelijking ablatie+tace, onafhankelijk van Peng; latest, vgl_res, o en n bijgewerkt'),
 '10.3748/wjg.v20.i43.15943': ('afgewezen', 'narratieve review over alcohol en HCC (screening als RCT onjuist)'),
 '10.1097/sla.0b013e31829291e9': ('gezien_archief', 'Japans landelijk cohort non-B non-C HCC (4741, waarvan 432 RFA): 5-jaars OS 66% na resectie tegen 49% na RFA, met slechtere leverfunctie in de RFA-groep en alleen multivariabele correctie; gecorrigeerde cohorten met hetzelfde beeld (Charalel, J Am Coll Radiol 2022; Giuliante, JHEP Rep 2025) en de RCTs op de pagina'),
 '10.3109/02656736.2014.951404': ('gezien_archief', 'RFA-serie van 878 patiënten: complicaties 9,68%, vaker subcapsulair en bij de leverhilus, ICGR15 geen onafhankelijke voorspeller; veiligheid gedekt door Doppelt (Radiology 2026, 49 prospectieve studies) en ligging door Han (Eur Radiol 2023)'),
 '10.1097/md.0000000000000271': ('gezien_archief', 'retrospectief, ongecorrigeerd (289, solitair tot 5 cm): 5-jaars OS 66,2% tegen 66,0%; gecorrigeerde cohorten en RCTs op de pagina wegen zwaarder'),
 '10.1016/s0210-5705(14)70075-5': ('afgewezen', 'narratieve review (Spaans) over ablatie als eerste keus, geen eigen data'),
 '10.1245/s10434-014-3831-2': ('gezien_archief', 'Taiwanees cohort RFA tegen TACE binnen Milaan (706, PSM per performance status): bij PS 0 sterfte HR 1,784 voor TACE, bij PS 1 of hoger geen verschil; Kim (Eur Radiol 2024, groter, 10 jaar) en Chen (J Gastroenterol Hepatol 2016) op de pagina; mogelijk deels hetzelfde Taipei-cohort als Hsu (Ann Surg Oncol 2014)'),
 '10.1111/jgh.12572': ('gezien_archief', 'retrospectief, ongecorrigeerd (224 binnen Milaan) microwave tegen resectie: OS gelijk, DFS lager na microwave; dezelfde vraag gematcht op de pagina (Eur J Surg Oncol 2026; Zheng, Int J Hyperthermia 2020)'),
 '10.2214/ajr.13.11709': ('gezien_archief', 'prospectief (150 tegen 90 gematchte controles): beeldregistratie voor margecontrole na RFA, lokale tumorprogressie 10,67% tegen 23,33%; het margethema is gedekt door de Delphi-consensus (Lancet Oncol 2026), de RCT met 10 mm marge (Liao, J Surg Oncol 2017) en 3D-margebeoordeling (J Vasc Interv Radiol 2026)'),
 '10.1371/journal.pone.0095485': ('afgewezen', 'buiten kaartvraag: diabetes als prognostische factor bij HCC over alle behandelingen'),
 '10.3978/j.issn.2078-6891.2014.046': ('afgewezen', 'narratieve review over meetinstrumenten voor kwaliteit van leven bij HCC, geen ablatie-uitkomsten'),
 '10.1007/s00464-014-3617-4': ('gezien_archief', 'Egyptisch cohort RFA tegen microwave (111): lokaal recidief 13,5% tegen 3,9%, klein en niet gecorrigeerd; RCTs Sugimoto (JHEP Rep 2024) en Vietti Violi (Lancet Gastroenterol Hepatol 2018) op de pagina'),
 '10.1097/meg.0000000000000012': ('afgewezen', 'zwak bewijs: 52 patiënten (21 resectie, 31 RFA) ongecorrigeerd; tot 2 cm gedekt door Chu (Liver Int 2019) en de meta-analyse van Fan (Medicine 2020)'),
 '10.2214/ajr.13.11870': ('gezien_archief', 'RFA van restletsel na TACE inclusief achtergebleven lipiodol tegen alleen het vitale deel (88 laesies, niet gerandomiseerd): lokale progressie na 5 jaar 32% tegen 81%; technisch detail, geen plaats op de pagina naast de margestudies'),
 '10.1245/s10434-014-3575-z': ('afgewezen', 'buiten kaartvraag: translationeel (HIF-1, EpCAM) bij 10 resecties van lokaal recidief na RFA'),
 '10.1177/0284185113519623': ('afgewezen', 'buiten kaartvraag: fentanylschema tijdens RFA na embolisatie (83 patiënten), pijnscores niet verschillend'),
 '10.1007/s00464-014-3980-1': ('afgewezen', 'buiten IR: laparoscopische tegen open resectie'),
 'pmid:25337258': ('afgewezen', 'buiten kaartvraag: CEUS tegen CT/MRI na bipolaire RFA bij gemengde levertumoren (39 patiënten)'),
 '10.1016/j.dld.2014.12.007': ('gezien_archief', 'single-step RFA plus DEB-TACE bij solitair HCC boven 3 cm (40 tegen 20 historische controles met TACE): 2-jaars recidief 48,1% tegen 78,2%; klein; TACE plus ablatie gedekt door de RCTs Peng, Zaitoun en Yi op de pagina'),
 '10.1007/s10620-014-3427-5': ('afgewezen', 'buiten kaartvraag: Italiaanse epidemiologische trend in overleving van HCC over alle behandelingen'),
 '10.1245/s10434-014-4151-2': ('afgewezen', 'buiten kaartvraag: agressieve behandeling (resectie, transplantatie, ablatie, TACE samen) tegen systemisch of ondersteunend bij PS 1 of 2'),
 '10.1016/j.gastrohep.2014.11.002': ('afgewezen', 'zwak bewijs: Spaanse ouderen, vooral PEI (RFA bij 4,8%), geen RFA-specifieke uitkomst'),
 '10.1007/s00280-014-2568-8': ('afgewezen', 'buiten kaart: TACE plus sorafenib (SOCRATES, fase 2), hoort bij hcc-tace'),
 '10.1148/radiol.13131760': ('gezien_archief', 'IPW-cohort (197, solitair tot 3 cm) TACE, RFA en resectie: gewogen 5-jaars OS 85,6%, 87,6% en 80,7% (p=0,834); klein; vergelijking met TACE op de pagina met grotere gematchte cohorten (Kim, Eur Radiol 2024; Abdelmalak, Cancers 2024)'),
 '10.1007/s11605-014-2508-2': ('gezien_archief', 'na geslaagde downstaging radicale behandeling (transplantatie, resectie of RFA samen) tegen herhaalde TACE of afwachten; geen RFA-specifieke uitkomst; downstaging gedekt door Shi (Radiology 2019) en Yan (J Vasc Interv Radiol 2022)'),
 '10.1155/2014/901642': ('afgewezen', 'buiten kaartvraag: ARFI-elastografie voor restletsel na RFA, diagnostisch'),
 'pmid:23603490': ('afgewezen', 'zwak bewijs: 37 ouderen met intraoperatieve RFA, heterogene groepen'),
 '10.1007/s00066-014-0781-3': ('afgewezen', 'andere interventie: CT-geleide HDR-brachytherapie bij niet-resectabel HCC (98 patiënten), geen thermale ablatie; geen eigen kaart'),
 '10.1007/s00330-014-3151-8': ('gezien_archief', 'eenarmige serie RFA plus ethanolinjectie bij HCC van 3,1 tot 7 cm (65): lokale progressie 14,9%; combinaties boven 3 cm op de pagina met RCTs (TACE plus ablatie)'),
 '10.7314/apjcp.2014.15.4.1539': ('afgewezen', 'zwak bewijs: tumormarkers na RFA bij 32 patiënten'),
 '10.1111/hpb.12264': ('afgewezen', 'zwak bewijs: laparoscopische microwave bij 42 patiënten, gematcht 28 tegen 28 met laparoscopische RFA'),
 '10.1148/radiol.14131640': ('afgewezen', 'zwak bewijs: sorafenib vooraf aan RFA bij 15 patiënten, surrogaateindpunt (grootte ablatiezone)'),
 '10.1159/000356643': ('afgewezen', 'buiten kaartvraag: SLC22A7-expressie en ontstaan van HCC bij hepatitis C'),
 '10.1002/14651858.cd003046.pub3': ('gezien_archief', "Cochrane 2013 (11 RCTs, 1819): resectie beter dan RFA in twee trials met laag risico op bias (OS HR 0,56), niet significant met de derde (HR 0,71); RFA beter dan PEI (HR 1,64); dezelfde boodschap recenter en vollediger in Charbonneau (HPB 2024, 11 RCTs) en Wade (Health Technol Assess 2023) op de pagina, zoals ook de Cochrane-update 2017 (cd011650) eerder als gezien_archief is beoordeeld"),
}


def main():
    sel = {}
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        k = (it.get('doi') or '').lower() or 'pmid:' + str(it.get('pmid'))
        sel.setdefault(k, it)
    ontbreekt = [k for k in BESLUITEN if k not in sel]
    if ontbreekt:
        sys.exit(f'NIET IN OVERZICHT: {ontbreekt}')
    for p in PUBS:
        if sel[p['doi'].lower()]['titel'].rstrip('.') != p['titel']:
            sys.exit(f"TITEL WIJKT AF: {p['doi']}")

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    for k, v in AFK.items():
        d['afkortingen'].setdefault(k, v)

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        if 'vgl_nl' in p:
            for t in ('nl', 'en'):
                if norm(url) not in c[t]['vgl_res']:
                    c[t]['vgl_res'][norm(url)] = p['vgl_' + t]
                    wijz.append(f'vgl_res/{t}: {p["doi"]}')
                c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    for veld, per_taal in TEKST.items():
        for taal, paren in per_taal.items():
            lst = c[taal][veld]
            for oud, nieuw in paren:
                if any(nieuw in x for x in lst):
                    continue
                idx = [i for i, x in enumerate(lst) if oud in x]
                if len(idx) != 1:
                    sys.exit(f'TEKST NIET EENDUIDIG GEVONDEN ({veld}/{taal}): {oud[:60]} -> {len(idx)}')
                lst[idx[0]] = lst[idx[0]].replace(oud, nieuw)
                wijz.append(f'{veld}/{taal}: {oud[:40]}')

    for taal, items in GROEP_TEKST.items():
        groepen = {g['id']: g for g in c[taal]['res_groepen']}
        for gid, paar, sl, oud, nieuw in items:
            v = groepen[gid]['vgl_sam'][paar]
            if nieuw in v[sl]:
                continue
            if oud not in v[sl]:
                sys.exit(f'GROEPTEKST NIET GEVONDEN ({taal}/{gid}/{paar}/{sl}): {v[sl][:120]}')
            v[sl] = v[sl].replace(oud, nieuw)
            wijz.append(f'res_groepen/{taal}/{gid}/{paar}/{sl}')

    for veld in ('lim', 'latest', 'core'):
        if len(c['nl'][veld]) != len(c['en'][veld]):
            sys.exit(f'{veld} NL/EN ONGELIJK')
    for t in ('nl', 'en'):
        for p in PUBS:
            u = norm('https://doi.org/' + p['doi'])
            if u in c[t]['vgl_res'] and len(c[t]['vgl_res'][u].split()) > 30:
                sys.exit(f'VGL_RES TE LANG {t} {u}')
    alles = json.dumps([PUBS, TEKST, GROEP_TEKST, BESLUITEN], ensure_ascii=False)
    if '\u2013' in alles or '\u2014' in alles:
        sys.exit('EM- OF EN-DASH IN NIEUWE TEKST')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid') and not x.get('doi')}
    for k, (besluit, reden) in BESLUITEN.items():
        if k in al:
            continue
        it = sel[k]
        rec = {}
        if not k.startswith('pmid:'):
            rec['doi'] = it['doi']
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        rec.update({'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': KAART,
                    'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        if 'vs' in p:
            vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
