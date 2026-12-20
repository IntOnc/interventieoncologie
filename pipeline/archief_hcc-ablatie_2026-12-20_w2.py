#!/usr/bin/env python3
# Archiefronde 2026-12-20, kaart hcc-ablatie (werker 2): 40 open niveau-A-items uit 2016 (hoogste score eerst),
# na aftrek van pipeline/gezien.json. Herhaalbaar: elke stap controleert of hij al gedaan is.
# Getallen letterlijk uit de abstracts in data/archief/screening/2016.json (geen volledige tekst beschikbaar in
# data/archief/volledig voor deze items). Eerste auteur uit 'auteurs' van de screening. Publicatiemaand niet te
# bevestigen: sorteersleutel 201601.
# Opgenomen (2, latest): Ahn (J Hepatol 2016, prospectief, fusiebeeldvorming bij RFA) en Chen (J Gastroenterol
# Hepatol 2016, TACE tegen RFA bij niet-resectabel BCLC 0/A, gematcht).
# Tekstwijzigingen (3, beide talen):
#  1. lim: regel over slechte zichtbaarheid aangescherpt (fusiebeeldvorming, steunt op Ahn et al.; bron staat in de
#     literatuur, zonder extra woorden in de zichtbare tekst);
#  2. res_groepen klein, ablatie|tace: o en n aangevuld met Chen et al. (k ongewijzigd: dekt 'geen verschil' al);
#  3. vgl_res voor Chen et al.
# Populatie: de twee opgenomen publicaties. Er staan op hcc-ablatie geen publicaties met bron auto meer.
import json, re, sys

DATUM = '2026-12-20'
KAART = 'hcc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Real-time US-CT/MR fusion imaging for percutaneous radiofrequency ablation of hepatocellular carcinoma',
         tijdschrift='Journal of Hepatology', jaar=2016, doi='10.1016/j.jhep.2016.09.003', sk=201601,
         auteur='Ahn et al.', score={'d': 'prosp', 'n': 216, 't': 'A'},
         nl='<b>Opzet:</b> prospectieve studie (NCT02687113) bij 216 patiënten met 243 HCC\'s van 5 cm of kleiner, verwezen voor RFA. De operateurs scoorden vooraf de zichtbaarheid en de technische uitvoerbaarheid op B-mode-echo en op real-time fusie van echo met CT of MRI; RFA met een schakelend monopolair systeem en een scheidbare clusterelektrode onder fusiegeleiding. <b>Resultaten:</b> zichtbaarheid en uitvoerbaarheid waren met fusie significant beter dan met B-mode-echo (p<0,001). Technische effectiviteit bij tumoren die op B-mode-echo onzichtbaar waren 96,1% tegen 97,6% bij zichtbare tumoren (p=0,295). Geschatte cumulatieve lokale tumorprogressie na 24 maanden 4,7%; eerdere behandeling van andere levertumoren, meer verwachte elektrodeplaatsingen en een lagere uitvoerbaarheidsscore op fusie voorspelden lokale tumorprogressie. <b>Betekenis:</b> met fusiebeeldvorming is RFA ook mogelijk bij tumoren die op gewone echo slecht zichtbaar zijn, met dezelfde technische effectiviteit. Geen gerandomiseerde vergelijking van de geleiding, één specifiek RFA-systeem en een follow-up op middellange termijn; de RCT van Huang et al. (Int J Hyperthermia 2019) vond geen significant verschil in lokale tumorprogressie tussen fusie en CEUS.',
         en='<b>Design:</b> prospective study (NCT02687113) of 216 patients with 243 HCCs of 5 cm or smaller referred for RFA. Before RFA the operators scored tumour visibility and technical feasibility on B-mode ultrasound and on real-time fusion of ultrasound with CT or MRI; RFA with a switching monopolar system and a separable cluster electrode under fusion guidance. <b>Results:</b> visibility and feasibility were significantly better with fusion than with B-mode ultrasound (p<0.001). Technique effectiveness for tumours invisible on B-mode ultrasound 96.1% versus 97.6% for visible tumours (p=0.295). Estimated cumulative local tumour progression at 24 months 4.7%; previous treatment of other hepatic tumours, a higher expected number of electrode insertions and a lower feasibility score on fusion predicted local tumour progression. <b>Meaning:</b> with fusion imaging, RFA is also possible for tumours poorly visible on conventional ultrasound, with the same technique effectiveness. No randomised comparison of guidance, one specific RFA system and mid-term follow-up; the RCT by Huang et al. (Int J Hyperthermia 2019) found no significant difference in local tumour progression between fusion and CEUS.',
         pop={'gmax': 5.0, 'bewijs': ['A total of 216 patients with 243 HCCs ⩽5cm referred for RFA were prospectively enrolled.'], 'door': DOOR}),
    dict(lijst='latest',
         titel='Comparison of transarterial chemoembolization with radiofrequency ablation for unresectable Barcelona Clinic Liver Cancer stage 0/A hepatocellular carcinoma: a propensity score matching',
         tijdschrift='Journal of Gastroenterology and Hepatology', jaar=2016, doi='10.1111/jgh.13077', sk=201601,
         auteur='Chen et al.', score={'d': 'retro', 'n': 443, 'cmp': 1, 't': 'C'},
         vs=['rfa', 'tace'], vsreden='RFA tegen TACE bij onbehandeld, niet-resectabel HCC BCLC 0/A, propensity-matching', groep='klein',
         vgl_nl='Niet-resectabel BCLC 0/A: 5-jaarsoverleving vóór matching 58,1% na RFA tegen 30,4% na TACE (p<0,001), na matching niet significant verschillend (p=0,207).',
         vgl_en='Unresectable BCLC 0/A: 5-year survival before matching 58.1% after RFA versus 30.4% after TACE (p<0.001), after matching not significantly different (p=0.207).',
         nl='<b>Opzet:</b> retrospectieve vergelijking (2007 tot 2011) bij onbehandelde patiënten met niet-resectabel HCC BCLC 0/A: TACE (208) tegen RFA (235), met propensity score matching (103 per groep); primair eindpunt totale overleving. <b>Resultaten:</b> vóór matching 1-, 3- en 5-jaarsoverleving 93,7%, 72,6% en 58,1% na RFA tegen 88,1%, 50,3% en 30,4% na TACE (p<0,001); na matching geen significant verschil (p=0,207). In een subgroep met gamma-GT onder 75 IU/L een betere overleving na RFA (p=0,035). Child-Pugh B en hepatitis C voorspelden een kortere overleving. <b>Betekenis:</b> het grote ongecorrigeerde overlevingsverschil in het voordeel van RFA was na correctie voor patiëntkenmerken niet meer significant; de auteurs zien TACE als alternatief als RFA niet uitvoerbaar is. Niet gerandomiseerd en met kleine gematchte groepen; TACE wordt vooral gekozen bij een ligging die ongeschikt is voor RFA, zodat restconfounding mogelijk is, en de subgroepbevinding is een hypothese. De grotere gematchte studie met langere follow-up vond wel een betere overleving na RFA (Kim et al., Eur Radiol 2024).',
         en='<b>Design:</b> retrospective comparison (2007 to 2011) of treatment-naive patients with unresectable BCLC 0/A HCC: TACE (208) versus RFA (235), with propensity score matching (103 per group); primary endpoint overall survival. <b>Results:</b> before matching 1-, 3- and 5-year survival 93.7%, 72.6% and 58.1% after RFA versus 88.1%, 50.3% and 30.4% after TACE (p<0.001); after matching no significant difference (p=0.207). In a subgroup with gamma-GT below 75 IU/L better survival after RFA (p=0.035). Child-Pugh B and hepatitis C predicted shorter survival. <b>Meaning:</b> the large unadjusted survival difference in favour of RFA was no longer significant after adjustment for patient characteristics; the authors regard TACE as an alternative when RFA is not feasible. Not randomised and with small matched groups; TACE is mainly chosen for a location unsuitable for RFA, so residual confounding is possible, and the subgroup finding is a hypothesis. The larger matched study with longer follow-up did find better survival after RFA (Kim et al., Eur Radiol 2024).',
         pop={'geen': True, 'bewijs': ['Treatment-naïve patients with unresectable Barcelona Clinic Liver Cancer (BCLC) stage 0/A HCC who underwent TACE or RFA were recruited from 2007 to 2011.'], 'door': DOOR}),
]

# (veld, oud, nieuw) per taal; veld is een lijst in c[taal].
TEKST = {
    'lim': {
        'nl': [('Slechte zichtbaarheid of onbereikbare ligging: stereotactische radiotherapie is dan een alternatief',
                'Onbereikbaar, of ook met fusiebeeldvorming onzichtbaar: stereotactische radiotherapie is dan een alternatief')],
        'en': [('Poor visibility or inaccessible location: stereotactic radiotherapy is then an alternative',
                'Inaccessible, or invisible even with fusion imaging: stereotactic radiotherapy is then an alternative')],
    },
}

# (groep, paar, sleutel, oud, nieuw) per taal, in res_groepen[..]['vgl_sam'][paar][sleutel]
GROEP_TEKST = {
    'nl': [
        ('klein', 'ablatie|tace', 'o', 'geen verschil in een Australisch cohort (p=0,652; Abdelmalak et al., Cancers 2024).',
         'geen verschil in een Australisch cohort (p=0,652; Abdelmalak et al., Cancers 2024) en, na matching, bij niet-resectabel BCLC 0/A (p=0,207; Chen et al., J Gastroenterol Hepatol 2016).'),
        ('klein', 'ablatie|tace', 'n', 'Twee gematchte retrospectieve cohorten; geen RCT.', 'Drie gematchte retrospectieve cohorten; geen RCT.'),
    ],
    'en': [
        ('klein', 'ablatie|tace', 'o', 'no difference in an Australian cohort (p=0.652; Abdelmalak et al., Cancers 2024).',
         'no difference in an Australian cohort (p=0.652; Abdelmalak et al., Cancers 2024) nor, after matching, in unresectable BCLC 0/A (p=0.207; Chen et al., J Gastroenterol Hepatol 2016).'),
        ('klein', 'ablatie|tace', 'n', 'Two matched retrospective cohorts; no RCT.', 'Three matched retrospective cohorts; no RCT.'),
    ],
}

# Sleutel: doi in kleine letters, of 'pmid:NUMMER' bij een item zonder doi.
BESLUITEN = {
 '10.5301/tj.5000491': ('gezien_archief', 'meta-analyse van 11 RCTs TACE plus ablatie tegen monotherapie: RFA alleen hogere 1-jaarssterfte dan TACE plus RFA (OR 2,20); Peng (J Clin Oncol 2013), Zhang (JAMA Netw Open 2021), Li (Cancer Med 2021) en Kim (Clin Mol Hepatol 2023) op de pagina'),
 '10.1159/000367775': ('afgewezen', 'geen getallen: Japans landelijk register over 28 jaar, overlevingstrend per behandeling zonder ablatiespecifieke kerngetallen in het abstract'),
 '10.1016/j.jhep.2016.09.003': ('opgenomen', 'prospectief (216 patiënten): met fusie van echo en CT/MR technische effectiviteit bij op echo onzichtbare HCC 96,1% tegen 97,6% bij zichtbare, LTP na 24 maanden 4,7%; nuanceert de beperking slechte zichtbaarheid; mogelijk zelfde cohort als andere Seoelse fusiestudies, die niet op de pagina staan; lim aangepast; latest'),
 '10.1097/md.0000000000005422': ('afgewezen', 'zwak bewijs: segmentablatie na TACE bij 6 patiënten (screening als RCT is onjuist, retrospectief)'),
 '10.3760/cma.j.issn.0376-2491.2016.09.006': ('afgewezen', 'zwak bewijs: RFA met of zonder 125I-zaadjes, 47 patiënten retrospectief (screening als RCT is onjuist), overleving niet verschillend'),
 '10.3109/02656736.2016.1164906': ('afgewezen', 'commentaar (brief) zonder eigen data en zonder abstract'),
 '10.1016/j.hpb.2016.11.010': ('afgewezen', 'commentaar (brief) zonder eigen data en zonder abstract'),
 '10.1245/s10434-016-5527-2': ('gezien_archief', 'laparoscopische microwave tegen RFA tot 3 cm (60 tegen 94, ongecorrigeerd): LTP 8,3% tegen 21,2%, overleving niet verschillend; RCTs van Sugimoto (JHEP Rep 2024) en Vietti Violi (Lancet Gastroenterol Hepatol 2018) op de pagina'),
 '10.3760/cma.j.issn.0376-2491.2016.09.005': ('afgewezen', 'zwak bewijs: adjuvante CIK-celtherapie na RFA plus TACE, niet gerandomiseerd, effect alleen in een subgroep'),
 '10.1097/md.0000000000004551': ('gezien_archief', 'PEI tegen RFA bij vroeg HCC (175 gematchte paren): 5-jaars OS 68,0% tegen 72,8% (p=0,709); PEI is geen gangbare techniek meer, netwerkmeta-analyses (Wade, Health Technol Assess 2023) op de pagina'),
 '10.1016/j.jvir.2015.11.032': ('afgewezen', 'verkeerde interventie: transarteriële ethanolablatie (embolisatie) bij niet-resectabel HCC, eenarmig; hoort eerder bij hcc-tace'),
 '10.5604/16652681.1184219': ('gezien_archief', 'RFA plus PEI tegen RFA alleen tot 4 cm (180 gematchte paren): 5-jaars OS 41,1% tegen 30,1%; aanvullende PEI geen gangbare techniek, lage overleving na RFA alleen wijst op een afwijkende populatie; raakt de kaarttekst niet'),
 '10.1148/radiol.2016151243': ('gezien_archief', 'RFA subcapsulair tegen niet-subcapsulair (163 gematchte paren, één centrum 2006 tot 2011): LTP (HR 1,37; p=0,244) en OS niet verschillend; Han (Eur Radiol 2023, twee centra, 402 paren, langere follow-up, waarschijnlijk deels hetzelfde cohort) vond wel meer LTP en staat op de pagina'),
 '10.1631/jzus.b1500322': ('afgewezen', 'zwak bewijs: laparoscopische en open resectie tegen RFA, 94 patiënten zonder correctie voor selectie, alleen p-waarden'),
 '10.1371/journal.pone.0161980': ('gezien_archief', 'prospectief (79 patiënten, 98 HCC): scheidbare clusterelektrode, 3-jaars LTP 12,4%, gelijk aan historische controle; technische variant, raakt de kaarttekst niet'),
 '10.1007/s12072-015-9673-6': ('afgewezen', 'buiten kaartvraag: microwave na TACE bij HCC met portatrombose (gevorderd), vergeleken met een historische groep'),
 '10.1016/j.hpb.2016.03.609': ('afgewezen', 'zwak bewijs: IRE tegen microwave bij Child-Pugh B (30 tegen 25), niet gerandomiseerd, tolerantie zonder vaste schaal'),
 '10.1016/j.crad.2016.10.022': ('gezien_archief', 'eencentrumserie CT-geleide microwave (220 patiënten, 2 jaar follow-up): 2-jaars OS 89,09%; korte follow-up, gemengde BCLC-stadia; raakt de kaarttekst niet'),
 '10.3760/cma.j.issn.1007-3418.2016.04.007': ('afgewezen', 'zwak bewijs: microwave met of zonder TACE, 15 tegen 35 patiënten, ongecorrigeerd'),
 '10.1016/j.jhep.2016.07.024': ('afgewezen', 'geen ablatievraag: MRI-schatting van de restleverfunctie voor resectie of RFA'),
 '10.1111/jgh.13077': ('opgenomen', 'TACE tegen RFA bij niet-resectabel BCLC 0/A (208 tegen 235, PSM 103 paren): 5-jaars OS ongecorrigeerd 58,1% tegen 30,4% voor RFA, na matching niet significant (p=0,207); derde gematchte vergelijking, nuanceert het voordeel van RFA boven TACE; vgl klein ablatie|tace aangevuld; latest'),
 '10.3904/kjim.2015.112': ('gezien_archief', 'TACE plus RFA tegen RFA of TACE bij vroeg HCC (201 patiënten, PSM): minder lokaal recidief en betere OS met de combinatie (HR 0,422), voordeel onder 3 cm uit een subgroep; klein en retrospectief, Peng (J Clin Oncol 2013) en Li (Cancer Med 2021, geen verschil tot 3 cm) op de pagina'),
 '10.18632/oncotarget.9157': ('afgewezen', 'overzicht van meta-analyses zonder eigen getallen in het abstract; de genoemde behandelvergelijkingen staan via recentere meta-analyses op de pagina'),
 '10.1002/cncr.30008': ('afgewezen', 'buiten IR: eenarmige fase 2-studie SBRT (met optionele TACE) bij solitair HCC ongeschikt voor resectie of RFA; STEREO (RCT SBRT tegen RFA) op de pagina'),
 '10.1148/radiol.2016160718': ('gezien_archief', 'radiation segmentectomy tegen TACE plus microwave bij solitair HCC tot 3 cm (41 tegen 80, PSM): respons, TTP en OS niet verschillend; vergelijking hoort primair bij hcc-tare; Wu (J Vasc Interv Radiol 2026) dekt de afweging resectie, ablatie en segmentectomie op de pagina'),
 '10.1159/000367765': ('gezien_archief', 'Japans landelijk register, Child-Pugh C (1344): lokale ablatie tegen best supportive care HR 0,568 binnen Milaan bij een lagere Child-Pugh-score, gematcht; sterke selectie en abstract niet eenduidig over de scoregrens; buiten de doelgroep van de pagina (behouden leverfunctie)'),
 '10.1016/j.hpb.2016.07.004': ('gezien_archief', 'salvagetransplantatie, herresectie of lokale ablatie bij intrahepatisch recidief (25, 31, 74; eencentrum): 5-jaars OS 80%, 60% en 58%, ongecorrigeerd; RCTs van Xia (JAMA Oncol 2020) en Zhang (Radiology 2025) op de pagina'),
 '10.1159/000445730': ('afgewezen', 'narratieve review zonder eigen getallen'),
 'pmid:27501613': ('wacht_op_index', 'pijn na RFA bij HCC, geen abstract en geen DOI in de bestanden'),
 '10.1007/s00268-016-3465-6': ('gezien_archief', 'resectie tegen RFA bij portale hypertensie (81 tegen 40, IPTW): OS niet verschillend, RFS beter na resectie, minder complicaties en kortere opname na RFA; klein; ondersteunt de bestaande regel in crit, Charbonneau (HPB 2024) en SURF op de pagina'),
 '10.1038/srep35336': ('afgewezen', 'geen HCC: TACE bij levermetastasen'),
 '10.3109/02656736.2016.1157904': ('gezien_archief', 'RFA naast het maagdarmkanaal (52 tegen 89 laesies): volledige ablatie 92,3% tegen 94,4%, LTP 15,4% tegen 12,4%; klein, raakt de kaarttekst niet'),
 '10.1111/hepr.12791': ('gezien_archief', 'multipolaire tegen monopolaire RFA in de lobus caudatus (22 gematchte paren): minder LTP na multipolair; te klein, Hobeika (Liver Int 2026) en Bahloul (World J Gastroenterol 2026) over multibipolaire RFA op de pagina'),
 '10.1097/rct.0000000000000427': ('afgewezen', 'geen ablatievraag: perfusie-MRI voor de responsbeoordeling na TACE of RFA'),
 '10.1148/radiol.2016151807': ('afgewezen', 'geen kaart: RFA van lymfekliermetastasen van HCC (46 gematchte paren)'),
 '10.1097/sla.0000000000001178': ('gezien_archief', 'resectie tegen RFA bij solitair HCC tot 2 cm (79 gematchte paren): 5-jaars OS 80% tegen 66% (p=0,034); zelfde Taiwanese centrum en periode als Chu (Liver Int 2019, 1208 patiënten, IPW, 15 jaar), dat op de pagina staat; ook Fan (Medicine 2020) en Lin (Eur J Surg Oncol 2026)'),
 '10.1111/liv.13166': ('gezien_archief', 'resectie tegen ablatie bij AFP-positief HCC binnen Milaan (150 tegen 109 na matching): 5-jaars OS 71,5% tegen 51,3%; ongunstig voor ablatie, maar dezelfde boodschap staat er via Charalel (J Am Coll Radiol 2022), Giuliante (JHEP Rep 2025) en de meta-analyses; SURF gerandomiseerd zonder significant verschil'),
 '10.18632/oncotarget.10026': ('afgewezen', 'buiten IR: antivirale behandeling na RFA bij HBV-HCC'),
 '10.1016/j.jvir.2015.12.030': ('afgewezen', 'congresabstract (JVIR-supplement) zonder abstracttekst en zonder PMID; de volledige publicatie van dezelfde vergelijking (Biederman et al., Radiology 2016) is beoordeeld'),
 '10.18632/oncotarget.8897': ('gezien_archief', 'TACE met of zonder embolisatie vóór RFA binnen Milaan (PSM): OS en DFS niet verschillend; technische TACE-variant, raakt de kaarttekst niet'),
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

    d['afkortingen'].setdefault('Journal of Gastroenterology and Hepatology', 'J Gastroenterol Hepatol')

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
