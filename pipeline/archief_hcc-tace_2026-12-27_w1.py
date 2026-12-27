#!/usr/bin/env python3
# Archiefronde 2026-12-27, kaart hcc-tace (werker 1): 40 open niveau-A-items van 2011 (17) en 2010 (23).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2010.json en 2011.json; volledige teksten
# waren voor deze items niet beschikbaar. Eerste auteur: Takayasu uit het screeningrecord (AJR), Li uit het record (Eur J Cancer).
# Sorteersleutel: publicatiemaand staat niet in de bestanden, dus JJJJ01 (niet geschat).
import json, re, sys

DATUM = '2026-12-27'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='alg',
         titel='Overall survival after transarterial lipiodol infusion chemotherapy with or without embolization for unresectable hepatocellular carcinoma: propensity score analysis',
         tijdschrift='American Journal of Roentgenology', jaar=2010, doi='10.2214/ajr.09.3308', sk=201001, auteur='Takayasu et al.',
         score={'d': 'prosp', 'n': 11030, 'cmp': 1},
         vs=[], vsreden='TACE tegenover infusie van lipiodol met cytostaticum zonder embolisatie; geen vergelijkingspaar op de pagina',
         nl='<b>Opzet:</b> prospectieve niet-gerandomiseerde observationele cohortstudie over 8 jaar bij 11.030 patiënten met niet-resectabel HCC, van wie 8507 TACE kregen en 2523 infusie van een emulsie van lipiodol en cytostaticum zonder embolisatie; patiënten met extrahepatische metastasen of eerdere behandeling uitgesloten; primair eindpunt totale sterfte; propensity-score-analyse tegen selectiebias. <b>Resultaten:</b> 5044 patiënten (46%) overleden. In alle patiënten HR 0,60 voor TACE tegenover infusie (95%-BI 0,56 tot 0,64; p=0,0001); na propensity-score-matching (1699 paren) HR 0,70 (95%-BI 0,63 tot 0,76; p=0,0001). Mediane overleving na TACE 2,74 tegen 1,98 jaar; overleving na 1, 3 en 5 jaar 81%, 46% en 25% tegen 71%, 33% en 16%. <b>Betekenis:</b> bij niet-resectabel HCC hangt TACE samen met een langere overleving dan infusie zonder embolisatie. Niet gerandomiseerd: matching corrigeert alleen voor geregistreerde factoren en de reden voor infusie zonder embolisatie staat niet in het abstract; complicaties en leverfunctie na behandeling ook niet. Dit staat tegenover de kleinere RCT van Shi et al. (JNCI 2012), waarin weglaten van de sponsembolisatie de overleving niet significant verkortte.',
         en='<b>Design:</b> prospective non-randomised observational cohort study over 8 years in 11,030 patients with unresectable HCC, of whom 8507 received TACE and 2523 an infusion of an emulsion of lipiodol and a cytotoxic drug without embolisation; patients with extrahepatic metastasis or previous treatment excluded; primary endpoint all-cause mortality; propensity score analysis to limit selection bias. <b>Results:</b> 5044 patients (46%) died. In all patients the HR for TACE versus infusion was 0.60 (95% CI 0.56 to 0.64; p=0.0001); after propensity score matching (1699 pairs) HR 0.70 (95% CI 0.63 to 0.76; p=0.0001). Median survival after TACE 2.74 versus 1.98 years; survival at 1, 3 and 5 years 81%, 46% and 25% versus 71%, 33% and 16%. <b>Significance:</b> in unresectable HCC, TACE is associated with longer survival than infusion without embolisation. Not randomised: matching corrects only for recorded factors and the reason for infusion without embolisation is not reported in the abstract; neither are complications or liver function after treatment. This contrasts with the smaller RCT of Shi et al. (JNCI 2012), in which omitting sponge embolisation did not significantly shorten survival.',
         vgl_nl='Niet-resectabel HCC, 11.030 patiënten: HR 0,70 voor TACE tegenover infusie zonder embolisatie (1699 gematchte paren; 95%-BI 0,63 tot 0,76); mediane overleving 2,74 tegen 1,98 jaar; niet gerandomiseerd.',
         vgl_en='Unresectable HCC, 11,030 patients: HR 0.70 for TACE versus infusion without embolisation (1699 matched pairs; 95% CI 0.63 to 0.76); median survival 2.74 versus 1.98 years; not randomised.',
         pop={'geen': True, 'bewijs': ['Patients with extrahepatic metastasis or any previous treatment were excluded.'], 'door': DOOR}),
    dict(lijst='latest', groep='b',
         titel='Therapeutic effects and prognostic factors in high-intensity focused ultrasound combined with chemoembolisation for larger hepatocellular carcinoma',
         tijdschrift='European Journal of Cancer', jaar=2010, doi='10.1016/j.ejca.2010.06.015', sk=201001, auteur='Li et al.',
         score={'d': 'rct', 'n': 89, 'cmp': 1},
         vs=['ablatie+tace', 'tace'], vsreden='TACE met HIFU-ablatie tegenover TACE alleen bij groter niet-resectabel HCC',
         nl='<b>Opzet:</b> gerandomiseerde studie bij 89 patiënten met niet-resectabel, groter HCC: TACE alleen (45) tegen TACE met HIFU-ablatie (44); de wijze van randomiseren, het aantal centra en de tumorgrootte staan niet in het abstract. <b>Resultaten:</b> respons van de tumor 72,8% met TACE en HIFU tegen 44,5% met TACE alleen (p<0,05). Totale overleving na 1, 2, 3 en 5 jaar 72,7%, 50,0%, 31,8% en 11,4% tegen 47,2%, 16,7%, 2,8% en 0% (p<0,01); ziektevrije overleving 34,1%, 18,2%, 9,1% en 0% tegen 13,9%, 5,6%, 0% en 0% (p<0,01). Geen ernstige complicatie. Stadium, portatrombus en Child-Pugh-klasse beïnvloedden de overleving. <b>Betekenis:</b> bij groter HCC wijst een kleine RCT op betere respons en overleving als HIFU-ablatie aan TACE wordt toegevoegd. Klein en waarschijnlijk uit één Chinees centrum; geen HR of mediane follow-up in het abstract, en HIFU is geen gangbare ablatietechniek buiten China; de standaard is TACE met RFA of microwave (zie de RCT van Lyu et al., JAMA Oncol 2026).',
         en='<b>Design:</b> randomised study in 89 patients with unresectable, larger HCC: TACE alone (45) versus TACE with HIFU ablation (44); the method of randomisation, the number of centres and the tumour size are not reported in the abstract. <b>Results:</b> tumour response 72.8% with TACE and HIFU versus 44.5% with TACE alone (p<0.05). Overall survival at 1, 2, 3 and 5 years 72.7%, 50.0%, 31.8% and 11.4% versus 47.2%, 16.7%, 2.8% and 0% (p<0.01); disease-free survival 34.1%, 18.2%, 9.1% and 0% versus 13.9%, 5.6%, 0% and 0% (p<0.01). No severe complication. Stage, portal vein tumour thrombosis and Child-Pugh class affected survival. <b>Significance:</b> in larger HCC, a small RCT points to better response and survival when HIFU ablation is added to TACE. Small and probably from one Chinese centre; no HR or median follow-up in the abstract, and HIFU is not a common ablation technique outside China; the standard is TACE with RFA or microwave (see the RCT of Lyu et al., JAMA Oncol 2026).',
         vgl_nl='Groter niet-resectabel HCC (RCT, 89 patiënten): totale overleving na 3 jaar 31,8% met TACE en HIFU tegen 2,8% met TACE alleen (p<0,01); klein, HIFU geen standaardablatie.',
         vgl_en='Larger unresectable HCC (RCT, 89 patients): 3-year overall survival 31.8% with TACE and HIFU versus 2.8% with TACE alone (p<0.01); small, HIFU is not standard ablation.',
         pop={'geen': True, 'bewijs': ['Eighty-nine (89) patients with unrespectable larger HCC were randomised into a TACE group (n=45) and a TACE plus HIFU group (n=44).'], 'door': DOOR}),
]

VERVANG = [
    ('results', 'nl',
     'zonder sponsembolisatie was de overleving niet significant korter (10,1 tegen 10,5 maanden; p=0,20; Shi et al., J Natl Cancer Inst 2012).',
     ' In een niet-gerandomiseerde propensity-score-analyse (1699 gematchte paren) was de overleving juist langer na TACE dan na infusie zonder embolisatie (HR 0,70; 95%-BI 0,63 tot 0,76; mediaan 2,74 tegen 1,98 jaar; Takayasu et al., AJR 2010).'),
    ('results', 'en',
     'without sponge embolisation survival was not significantly shorter (10.1 versus 10.5 months; p=0.20; Shi et al., J Natl Cancer Inst 2012).',
     ' In a non-randomised propensity score analysis (1699 matched pairs), however, survival was longer after TACE than after infusion without embolisation (HR 0.70; 95% CI 0.63 to 0.76; median 2.74 versus 1.98 years; Takayasu et al., AJR 2010).'),
]

BESLUITEN = {
 '10.2214/ajr.09.3308': ('opgenomen', 'grootste vergelijking (11.030; 1699 gematchte paren) TACE tegen infusie zonder embolisatie, HR 0,70; niet gerandomiseerd; naast Shi et al. (JNCI 2012) op de pagina'),
 '10.1016/j.ejca.2010.06.015': ('opgenomen', 'RCT (89) TACE met HIFU tegenover TACE alleen bij groter HCC: overleving na 3 jaar 31,8 tegen 2,8%; klein, HIFU niet gangbaar; nog geen HIFU op de pagina'),
 '10.1245/s10434-011-2060-1': ('gezien_archief', 'eencentrum propensity-score-analyse resectie tegen TACE buiten Milaan (146 paren): HR 2,56 voor TACE; het vergelijkende bewijs staat al in Bogdanovic et al. (meta-analyse van 9 studies, Int J Surg 2023) en Ibrahim et al. (J Gastrointest Oncol 2019) op de pagina'),
 '10.1007/s12032-010-9620-2': ('gezien_archief', 'meta-analyse van 7 RCT\'s (623) TACE met PEI tegen TACE; abstract zonder gepoolde effectmaten; TACE met percutane ablatie is gedekt door Peng et al. (J Clin Oncol 2013) en Lyu et al. (JAMA Oncol 2026) op de pagina'),
 '10.1111/j.1872-034x.2010.00710.x': ('gezien_archief', 'meta-analyse van 6 RCT\'s (659) adjuvante TACE na resectie: 1-jaarsmortaliteit RR 0,48, 5-jaars niet significant (RR 0,94); adjuvante TACE gedekt door Chen et al. (HPB 2020) en Hepatology 2025 op de pagina'),
 '10.1007/s12032-011-0145-0': ('gezien_archief', 'prospectief niet-gerandomiseerd TACE tegen conservatief bij portatrombus (150): 8,67 tegen 1,4 maanden; mogelijk zelfde cohort als Ann Surg Oncol 2010 (zelfde groep, 2007 tot 2010); meta-analyses (HPB 2017, BMC Gastroenterol 2013) op de pagina wegen zwaarder'),
 '10.1245/s10434-010-1321-8': ('gezien_archief', 'prospectief niet-gerandomiseerd TACE tegen conservatief bij portatrombus (164): 12-maands overleving 30,9 tegen 3,8%; keuze voor TACE niet toegewezen (selectie); meta-analyses (HPB 2017, BMC Gastroenterol 2013) op de pagina wegen zwaarder'),
 '10.1016/j.rx.2010.07.010': ('gezien_archief', 'eencentrum cohort DEB-TACE tegen cTACE (72, 25 tegen 47): DEB-TACE al gedekt door PRECISION V (CVIR 2010), Golfieri et al. (Br J Cancer 2014) en de meta-analyse van Facciorusso et al. (Dig Liver Dis 2016) op de pagina'),
 '10.1200/jco.2011.37.1021': ('gezien_archief', 'eenarmige fase II sorafenib met DEB-TACE (35, BCLC C 64%): veiligheid; gedekt door de RCT\'s SPACE (J Hepatol 2016) en TACE-2 (Lancet Gastroenterol Hepatol 2017) op de pagina'),
 '10.1007/s00270-011-0118-x': ('gezien_archief', 'diagnostische nauwkeurigheid CBCT (20 patiënten, 88 tumoren), geen uitkomst; cone-beam-CT bij TACE is gedekt door de meta-analyse (J Vasc Interv Radiol 2017) op de pagina'),
 '10.1016/j.jvir.2011.07.008': ('gezien_archief', 'stralingsdosis C-arm-CT bij TACE (87, niet gerandomiseerd): procedurele uitkomst; cone-beam-CT bij TACE is gedekt door de meta-analyse (J Vasc Interv Radiol 2017) op de pagina'),
 '10.1016/j.jvir.2010.03.005': ('gezien_archief', 'prospectieve kwaliteit-van-leven-serie na TACE (73, SF-36), geen vergelijkingsarm; kwaliteit van leven is gedekt door Vogel et al. (CVIR 2017) op de pagina'),
 '10.3350/kjhep.2010.16.4.383': ('gezien_archief', 'eencentrum preoperatieve TACE (32) tegen alleen resectie (64 gematcht): overleving niet verschillend, recidiefvrije overleving lager; preoperatieve TACE is gedekt door de meta-analyse (Scand J Gastroenterol 2016) en de RCT\'s (Ann Surg 2009; Jpn J Cancer Res 1996) op de pagina'),
 '10.1016/j.ejso.2010.12.002': ('gezien_archief', 'eenarmige serie TACE met 3D-conformele radiotherapie (140), screening rct onjuist; TACE met radiotherapie is gedekt door de Cochrane-review (CD012244) en de RCT (JHEP Reports 2023) op de pagina'),
 '10.1097/coc.0b013e3181b0c298': ('gezien_archief', 'eenarmige prospectieve serie 3D-CRT na onvolledige TACE (40 patiënten, 43 haarden); gedekt door de Cochrane-review (CD012244) op de pagina'),
 '10.1016/j.ejrad.2010.08.042': ('gezien_archief', 'eenarmige serie HIFU met TACE (73), mediane overleving 12 maanden; de gerandomiseerde vergelijking (Li et al., Eur J Cancer 2010) is nu opgenomen'),
 # afgewezen
 '10.1016/j.ejps.2011.06.013': ('afgewezen', 'narratieve review over embolisatiematerialen, geen eigen data; screening rct onjuist'),
 '10.1097/meg.0b013e32834701f5': ('afgewezen', 'zwak bewijs: bijwerking portale hypertensie na TACE, HVPG bij 15 patiënten, geen vergelijkingsarm; screening prosp onjuist'),
 '10.4314/ajtcam.v9i2.1': ('afgewezen', 'buiten IR: Chinees kruidenmiddel (kushen-injectie) bij TACE, meta-analyse zonder getallen in het abstract'),
 '10.1016/j.jvir.2010.12.011': ('afgewezen', 'buiten kaartvraag: anatomische afbakening van arteriële territoria met CO2-echografie (31), geen uitkomst'),
 '10.1684/bdc.2011.1370': ('afgewezen', 'zwak bewijs: Franse kostenvergelijking DEB-TACE tegen cTACE bij 30 patiënten, tariefgebonden en niet te generaliseren'),
 '10.1007/s00423-011-0837-0': ('afgewezen', 'prognostische studie na recidief na resectie (134), geen TACE-vergelijking; screening prosp onjuist'),
 '10.1007/s13277-011-0237-7': ('afgewezen', 'prognostische biomarkers (38 patiënten), geen behandelvergelijking'),
 '10.3748/wjg.v17.i16.2143': ('afgewezen', 'buiten IR: adenovirus-p53 gentherapie bij TACE, niet-gerandomiseerde controle, surrogaateindpunten'),
 '10.1007/s00330-011-2324-y': ('afgewezen', 'buiten kaartvraag: diagnostische nauwkeurigheid C-arm-CT (30), geen uitkomst'),
 '10.1016/j.kjms.2011.06.001': ('afgewezen', 'farmacokinetiek: risicofactoren voor lekkage van cytostatica na TACE (53), geen klinische uitkomst'),
 '10.3892/ol_00000151': ('afgewezen', 'zwak bewijs: RCT TACE met PEI tegen PEI bij klein HCC, 27 patiënten na uitval; wel minder lokaal residu (7,6 tegen 42,9%), overleving niet verschillend'),
 '10.1089/cbr.2010.0801': ('afgewezen', 'zwak bewijs: eenarmige serie 131I-metuximab met TACE (110), experimenteel middel'),
 '10.1016/j.jvir.2009.11.006': ('afgewezen', 'zwak bewijs: TACE bij recidief na levertransplantatie, 14 tegen 14 gematcht'),
 '10.1007/s00280-010-1465-z': ('afgewezen', 'retrospectieve vergelijking van historische groepen (intra-arteriële chemotherapie, 1990 tot 1997 tegen 2000 tot 2008); screening rct onjuist'),
 '10.1016/j.ctrv.2010.08.001': ('afgewezen', 'narratieve review over behandelstrategieën bij HCC, geen eigen data; screening rct onjuist'),
 '10.2169/internalmedicine.49.3173': ('afgewezen', 'geen getallen: RCT orale tegenover intraveneuze antibioticaprofylaxe (129) bij TACE zonder getallen in het abstract'),
 '10.1634/theoncologist.2010-0180': ('afgewezen', 'zwak bewijs: fase I sorafenib met TACE, 14 patiënten; screening rct onjuist'),
 '10.1053/j.seminoncol.2010.03.011': ('afgewezen', 'narratieve review over subselectieve intra-arteriële chemotherapie, geen eigen data; screening rct onjuist'),
}
BESLUITEN = {k: v for k, v in BESLUITEN.items() if v}
# zonder DOI of zonder abstract (sleutel: pmid:... of doi)
OVERIG = {
 'pmid:21464864': ('gezien_archief', 'eenarmige retrospectieve serie DEB-TACE (54); gedekt door PRECISION V (CVIR 2010) en Golfieri et al. (Br J Cancer 2014) op de pagina'),
 'pmid:21187503': ('afgewezen', 'buiten IR: voedingssupplement (MGN-3) bij TACE (68), geen TACE-vraag'),
 'pmid:20332676': ('afgewezen', 'narratieve review (Japans) over chemotherapie bij HCC, geen eigen data; screening rct onjuist'),
 'pmid:21029658': ('afgewezen', 'zwak bewijs: eenarmige serie TACE met sorafenib (36) in het Chinees'),
 'pmid:20673581': ('afgewezen', 'zwak bewijs: eencentrum serie van 17 patienten met DEB-TACE'),
 'doi:10.1016/j.jvir.2009.12.290': ('wacht_op_index', 'congresabstract (JVIR 2010, abstract 135) over RCT fase II met superabsorberende microsferen: geen abstracttekst in de bestanden'),
}


def main():
    o = json.load(open('data/archief/overzicht.json'))
    recs = o['kaarten'][KAART]['kandidaten']
    byd = {(it.get('doi') or '').lower(): it for it in recs if it.get('doi')}
    byp = {str(it['pmid']): it for it in recs if it.get('pmid')}
    alle = []
    for doi, (b, r) in BESLUITEN.items():
        it = byd.get(doi.lower())
        if not it:
            sys.exit('GEEN OVERZICHTSRECORD: ' + doi)
        alle.append((it, b, r))
    for sl, (b, r) in OVERIG.items():
        if sl.startswith('pmid:'):
            it = byp.get(sl[5:])
        else:
            it = byd.get(sl[4:].lower())
        if not it:
            sys.exit('GEEN OVERZICHTSRECORD: ' + sl)
        alle.append((it, b, r))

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

    for veld, taal, oud, extra in VERVANG:
        lst = c[taal][veld]
        i = next((k for k, s in enumerate(lst) if oud in s or (oud[:-1] + extra) in s), None)
        if i is None:
            sys.exit('ANKER NIET GEVONDEN: ' + oud[:50])
        if extra.strip() in lst[i]:
            continue
        lst[i] = lst[i].replace(oud, oud + extra, 1)
        wijz.append(f'{veld}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    for it, b, r in alle:
        doi = (it.get('doi') or '')
        if (doi and doi.lower() in al) or ('pmid:' + str(it.get('pmid'))) in al:
            continue
        rec = {'titel': (it.get('titel') or '').rstrip('.'), 'datum': DATUM, 'kaart': KAART,
               'besluit': b, 'reden': r, 'bron': 'archief'}
        if doi:
            rec['doi'] = doi
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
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
    print('besluiten:', len(alle))


if __name__ == '__main__':
    main()
