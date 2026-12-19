#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart bc-cryo (werker 1). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json en data/bronnen/nieuw.json.
# Geen volledige teksten beschikbaar in data/archief/volledig/ voor deze items.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'bc-cryo'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest',
         titel='Cryoablation Versus Breast-Conserving Surgery for Early-Stage, Low-Risk Breast Cancer ≤ 1.5 cm: A Cost-Effectiveness Analysis',
         tijdschrift='CardioVascular and Interventional Radiology', jaar=2025, doi='10.1007/s00270-025-04269-3', sk=202501, auteur='Wu et al.',
         score={'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> Amerikaanse kosteneffectiviteitsanalyse (Markov-model, payerperspectief, horizon 5 jaar) van echogeleide cryoablatie tegen borstsparende chirurgie bij unifocaal, klein (≤1,5 cm), kliernegatief, echografisch zichtbaar mammacarcinoom; de uitkomsten na cryoablatie komen uit de ICE3-trial, die na chirurgie uit een meta-analyse van 17 trials. <b>Resultaten:</b> in de basisanalyse vergelijkbare gezondheidsuitkomsten (0,01 tot 0,09 QALY hoger) bij lagere kosten (ten minste $17.682 besparing per patiënt). Chirurgie werd de betere strategie bij een jaarlijkse sterfte na cryoablatie boven 2,1%, overeenkomend met een 5-jaars kankeroverleving na cryoablatie onder 90,0%. <b>Betekenis:</b> modelstudie zonder eigen patiëntdata; de uitkomst rust op de aanname dat de eenarmige ICE3-resultaten en de chirurgische trialresultaten vergelijkbaar zijn, wat geen gerandomiseerde vergelijking is.',
         en='<b>Design:</b> US cost-effectiveness analysis (Markov model, payer perspective, 5-year horizon) of ultrasound-guided cryoablation versus breast-conserving surgery for unifocal, small (≤1.5 cm), node-negative, ultrasound-visible breast cancer; outcomes after cryoablation were taken from the ICE3 trial, those after surgery from a meta-analysis of 17 trials. <b>Results:</b> in the base case, comparable health outcomes (0.01 to 0.09 QALY higher) at lower cost (at least $17,682 saved per patient). Surgery became the better strategy when annual mortality after cryoablation exceeded 2.1%, equivalent to a 5-year cancer survival after cryoablation below 90.0%. <b>Meaning:</b> a modelling study without its own patient data; the result rests on the assumption that the single-arm ICE3 results and the surgical trial results are comparable, which is not a randomised comparison.',
         pop={'gmax': 1.5, 'nmax': 1, 'bewijs': ['unifocal small (≤ 1.5 cm), lymph node-negative, ultrasound-visible breast cancer'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Post-treatment patient satisfaction in early-stage breast cancer: comparison of cryoablation versus breast conservation therapy using BREAST-Q',
         tijdschrift='Gland Surgery', jaar=2025, doi='10.21037/gs-24-394', sk=202501, auteur='Matsumoto et al.',
         score={'d': 'retro', 'n': 76, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> Japanse vergelijking met propensity score matching van tevredenheid en kwaliteit van leven (BREAST-Q) na cryoablatie of borstsparende therapie bij stadium 0 of 1 mammacarcinoom; 76 patiënten in de analyse (35 cryoablatie, 41 borstsparende therapie), allen met postoperatieve radiotherapie. <b>Resultaten:</b> hogere tevredenheid na cryoablatie op het primaire eindpunt (71,0±18,6 versus 56,3±16,5), bij een gemiddelde follow-up van 4,2 en 4,0 jaar; de trend was gelijk op alle andere schalen. Na borstsparende therapie kreeg 26,8% postoperatieve chemotherapie, na cryoablatie niemand (p=0,003). <b>Betekenis:</b> retrospectief, eenmalig gemeten en zonder voormeting; het verschil in chemotherapie wijst op een gunstiger geselecteerde cryoablatiegroep, wat de tevredenheid mee kan kleuren.',
         en='<b>Design:</b> Japanese propensity score matched comparison of satisfaction and quality of life (BREAST-Q) after cryoablation or breast conservation therapy for stage 0 or 1 breast cancer; 76 patients analysed (35 cryoablation, 41 breast conservation therapy), all with postoperative radiotherapy. <b>Results:</b> higher satisfaction after cryoablation on the primary outcome (71.0±18.6 versus 56.3±16.5), at a mean follow-up of 4.2 and 4.0 years; the trend was consistent across all other measures. After breast conservation therapy 26.8% received postoperative chemotherapy, after cryoablation none (p=0.003). <b>Meaning:</b> retrospective, a single measurement without baseline; the difference in chemotherapy points to a more favourably selected cryoablation group, which may colour satisfaction.',
         pop={'bewijs': ['Women with stage 0 or 1 breast cancer who underwent cryoablation or BCT'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Pre-surgical cryoablation in ≤ 2 cm ER + /HER2-tumors. Prognostic factors for the presence of residual invasive carcinoma',
         tijdschrift='Breast Cancer Research and Treatment', jaar=2024, doi='10.1007/s10549-024-07325-7', sk=202401, auteur='Roca Navarro et al.',
         score={'d': 'prosp', 'n': 59, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve treat-and-resect-studie (april 2021 tot juni 2023): echogeleide cryoablatie (vriezen, ontdooien, vriezen met argon) voor lumpectomie bij 59 vrouwen met 60 unifocale, echografisch zichtbare, kliernegatieve ER-positieve/HER2-negatieve invasief ductale carcinomen tot 2 cm. <b>Resultaten:</b> resterend invasief carcinoom in het resectiepreparaat bij 1 van 38 zuiver invasief ductale tumoren en bij 4 van 22 tumoren met een DCIS-component; alle resectieranden vrij en geen significante procedurele complicaties. <b>Betekenis:</b> cryoablatie verwijderde 97% van de zuiver invasieve tumoren tot 2 cm; een begeleidende DCIS-component is de zwakke plek. Korte reeks zonder langetermijnuitkomsten.',
         en='<b>Design:</b> prospective treat-and-resect study (April 2021 to June 2023): ultrasound-guided cryoablation (freeze, thaw, freeze with argon) before lumpectomy in 59 women with 60 unifocal, ultrasound-visible, node-negative ER-positive/HER2-negative invasive ductal carcinomas up to 2 cm. <b>Results:</b> residual invasive carcinoma in the lumpectomy specimen in 1 of 38 pure invasive ductal tumours and in 4 of 22 tumours with a DCIS component; all margins clear and no significant procedural complications. <b>Meaning:</b> cryoablation eradicated 97% of pure invasive tumours up to 2 cm; an accompanying DCIS component is the weak point. A short series without long-term outcomes.',
         pop={'gmax': 2.0, 'nmax': 1, 'bewijs': ['patients with ER + /HER2- tumors ≤ 2cm and sonographically negative axillary nodes', 'low-risk unifocal IDC'], 'door': DOOR}),
]

AFKORTINGEN = {'Gland Surgery': 'Gland Surg'}

# ------------------------------------------------------ tekstwijzigingen (zin voor zin)
VERVANG = [
    ('results', 'nl', 'Goed verdragen en borstsparend, met hoge patiënttevredenheid en een goed cosmetisch resultaat.',
     'Goed verdragen en borstsparend, met een goed cosmetisch resultaat. Cryoablatie tegen borstsparende therapie in een retrospectieve Japanse vergelijking met propensity score matching (76 patiënten, BREAST-Q): tevredenheid <b>71,0 versus 56,3</b>, al kreeg 26,8% na borstsparende therapie chemotherapie en niemand na cryoablatie (Matsumoto et al., Gland Surg 2025).'),
    ('results', 'en', 'Well tolerated and breast-conserving, with high patient satisfaction and good cosmetic outcome.',
     'Well tolerated and breast-conserving, with good cosmetic outcome. Cryoablation versus breast conservation therapy in a retrospective Japanese propensity score matched comparison (76 patients, BREAST-Q): satisfaction <b>71.0 versus 56.3</b>, although 26.8% received chemotherapy after breast conservation therapy and none after cryoablation (Matsumoto et al., Gland Surg 2025).'),
]

# (anker_nl, anker_en, nl, en): nieuwe regel na de regel met het anker
NIEUWE_REGELS = [
    ('ACOSOG Z1072', 'ACOSOG Z1072',
     'In een prospectieve treat-and-resect-studie (59 patiënten, ER-positief/HER2-negatief tot 2 cm) bleef invasief carcinoom achter bij <b>1 van 38</b> zuiver invasief ductale tumoren tegen <b>4 van 22</b> met een DCIS-component (Roca Navarro et al., Breast Cancer Res Treat 2024).',
     'In a prospective treat-and-resect study (59 patients, ER-positive/HER2-negative up to 2 cm) residual invasive carcinoma remained in <b>1 of 38</b> pure invasive ductal tumours versus <b>4 of 22</b> with a DCIS component (Roca Navarro et al., Breast Cancer Res Treat 2024).'),
    ('Matsumoto et al., Gland Surg 2025', 'Matsumoto et al., Gland Surg 2025',
     'In een Amerikaans kosteneffectiviteitsmodel (5 jaar, payerperspectief, uitkomsten uit ICE3) gaf cryoablatie tegen borstsparende chirurgie <b>0,01 tot 0,09 QALY</b> meer bij lagere kosten; chirurgie werd gunstiger als de 5-jaars kankeroverleving na cryoablatie onder 90,0% zou liggen (modelstudie; Wu et al., Cardiovasc Intervent Radiol 2025).',
     'In a US cost-effectiveness model (5 years, payer perspective, outcomes from ICE3) cryoablation versus breast-conserving surgery gave <b>0.01 to 0.09 QALY</b> more at lower cost; surgery became favourable if 5-year cancer survival after cryoablation fell below 90.0% (modelling study; Wu et al., Cardiovasc Intervent Radiol 2025).'),
]

# ------------------------------------------------------------------- besluiten
GD = 'gezien_archief'
AF = 'afgewezen'
BESLUITEN = {
    '10.12122/j.issn.1673-4254.2026.06.21': (AF, 'buiten IR: huidmarkering voor radiotherapie'),
    '10.3389/fonc.2026.1893430': (AF, 'geen kaart: RFA mammacarcinoom (narratieve review, cijfers uit primaire studies en RAFAELO)'),
    '10.3389/fonc.2026.1786278': (AF, 'geen oncologie: benigne fibroadenoom (HIFU tegen cryoablatie)'),
    '10.1016/j.jvir.2026.108099': ('wacht_op_index', 'congresabstract JVIR zonder abstracttekst in de bestanden; cijfers niet te verifieren'),
    '10.3760/cma.j.cn112137-20251218-03351': (AF, 'buiten IR: narratieve review chirurgische de-escalatie'),
    '10.1002/cnr2.70775': (GD, 'interim fase 1 cryoablatie bij DCIS (20 van 30 geincludeerd, follow-up gemiddeld 10,55 mnd); te vroeg, n<30; opnemen bij eindrapport (NCT05218044)'),
    '10.21037/gs-2026-1-0027': (GD, 'retrospectief PSM, cryoablatie als geleide voor borstsparende chirurgie (37 tegen 74): andere indicatie dan cryoablatie zonder excisie; pathologische complete ablatie al beter getoond door FIRST en Z1072'),
    '10.1007/s10549-026-08042-z': (AF, 'geen kaart: RFA mammacarcinoom (factoren ablatieduur)'),
    '10.1016/j.ejso.2025.110305': (GD, 'gerandomiseerde fase 2 treat-and-resect RFA/MWA/cryo (41 pt), cosmetiek en tevredenheid; geen cryo-specifieke getallen in abstract, kleine aantallen per arm; cryo-specifieke tevredenheid beter in Matsumoto et al. 2025'),
    '10.1177/15330338241300743': (AF, 'geen kaart: laserablatie mammacarcinoom (systematische review)'),
    '10.1007/s00270-025-04269-3': ('opgenomen', 'kosteneffectiviteitsmodel cryoablatie tegen borstsparende chirurgie (ICE3-gebaseerd, 5 jaar): 0,01 tot 0,09 QALY meer bij lagere kosten; modelstudie; latest en results'),
    '10.21037/gs-24-394': ('opgenomen', 'PSM-vergelijking BREAST-Q cryoablatie tegen borstsparende therapie (76): tevredenheid 71,0 versus 56,3, confounding door chemotherapie benoemd; onderbouwt de ongekwantificeerde tevredenheidsregel; latest en results'),
    '10.1016/j.medj.2024.01.015': (AF, 'geen kaart: MWA met camrelizumab mammacarcinoom (window-trial)'),
    '10.1007/s10549-024-07325-7': ('opgenomen', 'prospectief treat-and-resect cryoablatie ER+/HER2- tot 2 cm (59): rest-invasief 1/38 zuiver IDC tegen 4/22 met DCIS; onderbouwt DCIS-beperking; latest en results'),
    '10.2147/bctt.s386803': (AF, 'buiten IR: review neuropathische pijn'),
    '10.21037/gs-23-33': (AF, 'geen kaart: MWA plus endocriene therapie bij ouderen met mammacarcinoom (PSM, 132); kandidaat voor kaart thermale ablatie borst'),
    '10.1021/acsami.2c22095': (AF, 'diermodel: nanofotosensitizer'),
    '10.1016/j.ctrv.2022.102375': (AF, 'buiten IR: adjuvante systeemtherapie'),
    '10.1007/s10840-022-01341-7': (AF, 'buiten IR: katheterablatie atriumfibrilleren'),
    '10.1016/j.clbc.2021.03.004': (GD, 'meta-analyse thermale ablatie tot 2 cm (1266) zonder cryo-specifieke getallen in abstract; cryo-specifieke meta-analyse Tan et al. 2025 staat op de pagina'),
    '10.3389/fonc.2021.651646': (AF, 'geen kaart: RFA mammacarcinoom tot 2 cm (meta-analyse)'),
    '10.1080/02656736.2020.1845401': (AF, 'geen oncologie: MWA benigne borstlaesies'),
    '10.3389/fonc.2021.680091': (AF, 'geen kaart: MWA als geleide bij borstsparende chirurgie'),
    '10.1007/s10549-020-05978-8': (AF, 'buiten IR: trastuzumab'),
    '10.1007/s10840-020-00745-7': (AF, 'buiten IR: katheterablatie atriumfibrilleren'),
    '10.1148/radiol.2018180235': (AF, 'geen kaart: RFA tegen lumpectomie mammacarcinoom (gerandomiseerde fase 2, 40); kandidaat voor kaart thermale ablatie borst'),
    '10.1245/s10434-018-6623-2': (AF, 'geen kaart: laserablatie mammacarcinoom (fase 2)'),
    '10.1080/02656736.2018.1494340': (AF, 'geen oncologie: MWA benigne borsttumoren'),
    '10.1080/02656736.2018.1442589': (AF, 'geen oncologie: MWA benigne borsttumoren'),
    '10.1016/j.ejca.2017.11.010': (AF, 'buiten IR: endocriene therapie'),
    '10.1080/0284186x.2017.1401735': (AF, 'buiten IR: postmastectomie-radiotherapie'),
    '10.1007/s00330-016-4668-9': (GD, 'meta-analyse percutane ablatie mammacarcinoom (45 studies, 1168 laesies; cryo 156): cryo technische effectiviteit 75% (95%-BI 51 tot 90); oudere, gemengde modaliteiten; cryo-specifieke meta-analyse Tan et al. 2025 en FIRST tonen dit actueler'),
    '10.1016/j.ctrv.2017.02.005': (AF, 'buiten IR: ovariele ablatie'),
    '10.1016/j.molimm.2017.10.003': (AF, 'zwak bewijs: cryoablatie plus NK-cellen bij recidief HER2+ (3x16), andere populatie, geen getallen in abstract'),
    '10.1016/j.ejso.2016.11.011': (AF, 'buiten IR: ovariele ablatie of suppressie'),
    '10.1080/02656736.2016.1230232': (GD, 'meta-analyse ablatietechnieken mammacarcinoom 1994 tot 2016 (63 studies, 1608) zonder cryo-specifieke getallen in abstract; achterhaald door Tan et al. 2025'),
    '10.2147/ott.s97828': (AF, 'geen kaart: RFA mammacarcinoom (meta-analyse)'),
    '10.1002/gcc.22393': (AF, 'buiten IR: kiembaanmutaties prostaatcarcinoom'),
    '10.4048/jbc.2016.19.4.341': (AF, 'buiten IR: ovariele suppressie'),
    '10.21037/cco.2016.03.24': (AF, 'buiten IR: endocriene therapie'),
}


def main():
    titels = {}
    for j in range(2016, 2027):
        for it in json.load(open(f'data/archief/screening/{j}.json'))['items']:
            if (it.get('doi') or '').lower() in BESLUITEN:
                titels.setdefault(it['doi'].lower(), it['titel'])
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'])
    ontbreekt = [k for k in BESLUITEN if k.lower() not in titels]
    if ontbreekt:
        sys.exit(f'TITEL ONTBREEKT: {ontbreekt}')

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['doi'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for veld, taal, oud, nieuw in VERVANG:
        lst = c[taal][veld]
        if any(nieuw in x for x in lst):
            continue
        idx = [i for i, x in enumerate(lst) if oud in x]
        if not idx:
            sys.exit(f'ANKER NIET GEVONDEN: {veld}/{taal}: {oud[:60]}')
        lst[idx[0]] = lst[idx[0]].replace(oud, nieuw, 1)
        wijz.append(f'{veld}/{taal}')

    for anker_nl, anker_en, nl, en in NIEUWE_REGELS:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal]['results']
            if tekst in lst:
                continue
            idx = [i for i, x in enumerate(lst) if anker in x]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: results/{taal}: {anker}')
            lst.insert(idx[0] + 1, tekst)
            wijz.append(f'results/{taal} nieuw')

    for t in [x for p in PUBS for x in (p['nl'], p['en'], p['titel'])] + [v[3] for v in VERVANG] + [x for r in NIEUWE_REGELS for x in r[2:]]:
        if '\u2013' in t or '\u2014' in t or '  ' in t:
            sys.exit('DASH OF DUBBELE SPATIE: ' + t[:80])

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    n = 0
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        kaart = KAART if besluit != AF or not reden.startswith(('buiten IR', 'geen kaart', 'geen oncologie', 'diermodel')) else None
        g.append({'doi': doi, 'titel': titels[doi.lower()], 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        n += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    # bestaande publicaties op de kaart met bron auto of zonder vastlegging
    pc['pubs'].setdefault('doi.org/10.1186/s13058-026-02302-y',
                          {'gmax': 2.5, 'nmax': 1, 'bewijs': ['enrolled adults with unifocal invasive breast cancer ≤ 2.5 cm'], 'door': DOOR})
    pc['pubs'].setdefault('ajronline.org/doi/10.2214/ajr.19.21329', {'geen': True, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', n)


if __name__ == '__main__':
    main()
