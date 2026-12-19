#!/usr/bin/env python3
# Archiefronde 2026-12-19, werker 3, kaart rcc-ablatie: 40 open niveau-A-items (2016 tot 2013, nieuwste eerst,
# hoogste score eerst). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (geen volledige teksten in data/archief/volledig/ voor deze items).
#
# Open gelaten, zoals in r4w3 (horen bij een andere kaart die ze ook als kandidaat heeft; niet in gezien.json
# gezet zodat de run voor die kaart ze beoordeelt):
#   10.1016/s2468-1253(22)00339-9  START-FIT, TACE plus SBRT plus avelumab bij HCC (hcc-tace)
#   10.1002/14651858.cd009058.pub3 Cochrane cryotherapie bij levermetastasen (hcc-ablatie)
#   10.1007/s11604-019-00843-1     ablatiemarge RFA bij HCC met SPIO-MRI (hcc-ablatie)
#   10.1016/j.euf.2017.10.002      optische coherentietomografie tegen nierbiopsie (biopsie)
#   10.1111/jgh.12669              nierinsufficientie bij RFA van HCC (hcc-ablatie)
#   10.1016/j.jvir.2014.01.028     systematische review IRE (ire-pancreas)
#   10.1002/cncy.21371             FNA tegen naaldbiopt bij nierlaesies (biopsie)
#   10.1007/s00270-013-0740-x      embolisatie, RFA en cementoplastiek bij botmetastasen van RCC (bot-ablatie)
#
# Opgenomen: 1 (Wah et al., BJU Int 2014, RFA van 200 tumoren). Geen tekstwijziging: de groep cT1a heeft al
# vier regels en de serie verandert geen uitspraak op de pagina.
import json, re, sys
from collections import Counter

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
KAART = 'rcc-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


ANKER_LATEST = 'doi.org/10.1371/journal.pone.0131290'   # PLOS ONE 2015; nieuwe (oudere) rij komt direct daarna

PUBS = [
    dict(doi='10.1111/bju.12349', sk=201401, auteur='Wah et al.',
         titel='Radiofrequency ablation (RFA) of renal cell carcinoma (RCC): experience in 200 tumours',
         tijdschrift='BJU International', jaar=2014,
         score={'d': 'prosp', 'n': 165, 'mc': 0, 'cmp': 0, 't': 'B'},
         nl='<b>Opzet:</b> prospectief vastgelegde serie uit één groot tertiair universitair verwijscentrum (2004 tot 2012): 200 niertumoren bij 165 patiënten, percutane RFA onder echo- of CT-geleiding; gemiddelde tumorgrootte 2,9 cm (1 tot 5,6 cm), gemiddelde leeftijd 67,7 jaar, gemiddelde follow-up 46,1 maanden. <b>Resultaten:</b> primair technisch succes (geen aankleuring op CT of MRI) 95,5% en uiteindelijk 98,5%; nierfunctie behouden bij 161 van 165 patiënten (98%). 5-jaars totale overleving 75,8%, kankerspecifieke overleving 97,9%, lokaal recidiefvrije overleving 93,5% en metastasevrije overleving 87,7%. <b>Kanttekening:</b> één centrum zonder vergelijkingsarm; het abstract in de bron is deels afgekapt, zodat voorspellers van succes en complicatiecijfers ontbreken.',
         en='<b>Design:</b> prospectively recorded series from a single large tertiary university referral centre (2004 to 2012): 200 renal tumours in 165 patients, percutaneous RFA under ultrasound or CT guidance; mean tumour size 2.9 cm (1 to 5.6 cm), mean age 67.7 years, mean follow-up 46.1 months. <b>Results:</b> primary technical success (no enhancement on CT or MRI) 95.5% and overall 98.5%; renal function preserved in 161 of 165 patients (98%). 5-year overall survival 75.8%, cancer-specific survival 97.9%, local recurrence-free survival 93.5% and metastasis-free survival 87.7%. <b>Caveat:</b> single centre without a comparison arm; the abstract in the source is partly truncated, so predictors of success and complication rates are missing.',
         pop={'gmed': 2.9, 'bewijs': ['200 tumours were RF ablated with a mean (range) tumour size of 2.9 (1-5.6) cm'], 'door': DOOR}),
]

# ---------------------------------------------------------------- populatie bestaande publicaties
# Op deze kaart staat geen publicatie meer met bron auto: alle core- en latest-rijen (behalve Lancet Oncol 2025,
# zonder abstract in het repo) hebben al een correctie. Vijf daarvan hadden {"geen": true} zonder bewijs; die
# zijn nagelezen in het abstract (abstracts.json of archief) en krijgen hier het letterlijke fragment erbij.
POP_BEWIJS = {
    'pmc.ncbi.nlm.nih.gov/articles/pmc2704569': 'reviewing the world literature for clinically localized renal masses treated by cryoablation or RFA',
    'pmc.ncbi.nlm.nih.gov/articles/pmc10331136': 'patients with solitary small renal tumors (SRMs) treated with ablation (AT) or partial nephrectomy (PN)',
    'sciencedirect.com/science/article/abs/pii/s0090429525007460': 'Adult patients with RCC who underwent partial nephrectomy, cryoablation, or heat-based thermal ablation 2004-2025 were identified.',
    'doi.org/10.1016/j.eururo.2023.07.012': 'a cohort-embedded RCT comparing cryoablation (CRA) to robotic partial nephrectomy (RPN)',
    'doi.org/10.1007/s11701-026-03442-1': 'Studies directly comparing PTA and RAPN in patients with localized Renal Cell Carcinoma (RCC) were included.',
    'link.springer.com/article/10.1007/s00270-026-04482-8': 'Patients were propensity score matched for age, body mass index, ASA score, renal function, tumor diameter and R.E.N.A.L. score.',
}

# ---------------------------------------------------------------- gezien.json (sleutel: doi, of pmid:NUMMER zonder doi)
GA, AF, OP = 'gezien_archief', 'afgewezen', 'opgenomen'
BESLUITEN = [
    # 2016
    ('10.1007/s12072-016-9704-y', AF, 'buiten IR: RCT meloxicam als chemopreventie na resectie of MWA van HCC; screening koppelde het ten onrechte aan rcc-ablatie'),
    ('10.1097/mou.0000000000000330', GA, 'review metastasectomie bij gemetastaseerd niercelcarcinoom (EAU-panel 2014, update); thermale ablatie van metastasen alleen genoemd als evoluerend met klein bewijs; buiten de gelokaliseerde indicatie van de pagina'),
    # 2015
    ('10.1371/journal.pone.0120064', AF, 'buiten IR: gerandomiseerde fase 2 antineoplastonen naast HAI na hepatectomie voor colorectale levermetastasen; geen nier, geen ablatie-uitkomst'),
    # 2014
    ('10.1089/end.2014.0222', GA, 'retrospectief, 411 patiënten, biopsie tijdens RFA: niet-diagnostisch bij 15,8%, vaker bij CT-geleide RFA en mediale tumoren; ondersteunt de biopsieregel in crit (EAU 2026, biopsie vooraf), voegt geen kaartpunt toe'),
    ('10.1097/mou.0000000000000084', GA, 'narratieve review thermale ablatie (Curr Opin Urol 2014, screening noemde rct); de pagina heeft een recenter overzicht (Eur Radiol 2025)'),
    ('10.1089/end.2013.0724', AF, 'geen getallen voor ablatie: prospectief epidemiologisch register (CROES, 4288 patiënten) van presentatie en behandelkeuze, ablatie niet apart'),
    ('10.1016/j.juro.2014.06.076', AF, 'geen getallen: commentaar (Re:) op Klatte et al. (J Urol 2014), geen abstract'),
    ('10.14694/edbook_am.2014.34.e214', GA, 'educatief overzicht (ASCO 2014) kleine niertumoren en cytoreductieve nefrectomie, screening noemde rct; geen eigen gegevens'),
    ('10.1007/s00270-013-0831-8', GA, 'zelfde prospectieve cryoablatiecohort (134 patiënten, Johns Hopkins) als Morkos et al. (Radiology 2020) op de pagina, die de 10-jaarsresultaten geeft; dit is de 5-jaarsrapportage'),
    ('10.1007/s10637-014-0151-0', AF, 'buiten IR: fase 1 antilichaam-geneesmiddelconjugaat SGN-75 bij gemetastaseerd RCC en NHL; "ablatie" betreft lymfocyten'),
    ('10.1245/s10434-013-3028-0', GA, 'Markov-modelstudie (Canada): active surveillance met uitgestelde cryoablatie dominant; RFA-strategieën minder effectief en duurder; modelstudie zonder patiëntgegevens, kosten tegen SABR staan al via Vargas et al. (2025)'),
    ('10.1016/j.asjsur.2014.09.005', AF, 'zwak bewijs: 27 gematchte paren RFA tegen robotgeassisteerde partiële nefrectomie, geen verschil in complicaties of CKD; te klein (n<30 per arm)'),
    # 2013
    ('10.1111/j.1464-410x.2012.11776.x', GA, 'SEER-Medicare 2005 tot 2007, propensity (1682, 211 ablatie): ablatie hoogste totale sterfte, kosten na surveillance het laagst; screening noemde rct, feitelijk register; Talenfeld et al. (Ann Intern Med 2018) laat dit groter en recenter zien'),
    ('10.1007/s00270-013-0812-y', GA, 'RFA bij 137 patiënten (203 tumoren, gemiddeld 30 mm), gemiddelde follow-up 39 maanden: volledige ablatie 87% (93% bij ≤3 cm), 5-jaars kankerspecifieke overleving 91%; screening noemde rct, feitelijk eenarmige serie; Wah et al. (BJU Int 2014, opgenomen) is groter en prospectief'),
    ('10.1002/14651858.cd009058.pub2', AF, 'dubbel: vervangen door de Cochrane-update cd009058.pub3 (2019); levermetastasen, niet de nier'),
    ('10.1089/end.2012.0694', GA, 'gerandomiseerde pilot (78 met RCC) CEUS tijdens laparoscopische RFA: lokale controle 100% tegen 87,5% (p=0,073), niet significant; laparoscopische route en techniekdetail zonder plaats op de pagina'),
    ('10.1111/j.1464-410x.2012.11497.x', AF, 'geen getallen voor uitkomst: Nationwide Inpatient Sample 1998 tot 2008, trends in gebruik van ablatie en nefrectomie'),
    ('10.1007/s00270-013-0743-7', GA, 'meta-analyse 27 studies thermisch tegen impedantiegestuurde RFA-generator: geen verschil (technisch succes 98,53% tegen 98,78%); apparatuurdetail, geen kaartpunt'),
    ('10.1016/j.juro.2013.11.006', GA, 'meta-analyse 13 retrospectieve studies laparoscopische cryoablatie tegen LPN/RAPN: meer lokale (RR 9,39) en gemetastaseerde progressie (RR 4,68), minder complicaties en kortere opname; laparoscopische route (op de pagina geen vergelijkingsarm, zie r4w3) en oudere techniek; het hogere lokaal recidief na ablatie staat al via recentere meta-analyses (Li 2024, Wen 2023, Chan 2022)'),
    ('10.5152/dir.2013.13070', GA, 'meta-analyse 51 series (3950 laesies) cryoablatie tegen MWA: geen verschil in primaire effectiviteit (93,75% tegen 91,27%) of lokale progressie; indirecte vergelijking van series; modaliteiten staan beter via de netwerkmeta-analyses Lancet Oncol 2025 en JVIR 2025'),
    ('pmid:23406799', GA, 'systematische review 27 series laparoscopische cryoablatie (geen RCT), recidief 0% tot 14%; laparoscopische route, vervangen door recentere meta-analyses'),
    ('pmid:23406800', AF, 'narratieve review laparoscopische RFA zonder eigen getallen (Arch Esp Urol)'),
    ('10.5301/ru.2013.11659', AF, 'narratieve review focale therapie nier (Italiaans) zonder eigen getallen'),
    ('10.2147/cia.s30765', GA, 'narratieve review behandeling RCC bij ouderen, vooral systemisch; geen eigen gegevens over ablatie'),
    ('10.1111/bju.12107', AF, 'zwak bewijs: drie parallelle niet-gerandomiseerde eenarmige studies (114) cytoreductieve RFA plus sunitinib of IFN bij gemetastaseerd RCC; overlevingsverschil (HR 0,71) tussen afzonderlijke studies niet te dragen; buiten de gelokaliseerde indicatie van de pagina'),
    ('10.1590/s0102-86502013001200010', AF, 'geen getallen: methodologisch artikel over proportionele meta-analyse, ablatie alleen als voorbeeld'),
    ('10.1111/bju.12252', GA, 'niet-gerandomiseerd, laparoscopische cryoablatie (56) tegen RAPN (47): opname beide 1 dag, recidief 3,6% na cryoablatie; klein, laparoscopisch; NEST (Eur Urol 2023) en meta-analyses tonen dit beter'),
    ('10.1016/j.ejso.2013.09.025', AF, 'buiten IR: cryoablatie direct gevolgd door partiële nefrectomie in dezelfde sessie (16 patiënten); chirurgische techniek'),
    ('10.1016/j.jvir.2012.11.022', GA, 'retrospectief, 116 patiënten, CT-geleide RFA tegen cryoablatie onder sedatie: minder fentanyl (172,27 tegen 236,43 µg) en midazolam bij cryoablatie; surrogaat (medicatiedosis), geen gevalideerde pijnschaal'),
    ('10.1111/bju.12349', OP, 'prospectief vastgelegd, één centrum, 200 tumoren bij 165 patiënten, gemiddeld 2,9 cm, gemiddelde follow-up 46,1 maanden: 5-jaars kankerspecifieke overleving 97,9%, lokaal recidiefvrije overleving 93,5%; grootste langetermijnserie percutane RFA, die op de pagina ontbrak; mogelijk zelfde cohort als 10.1007/s00270-007-9191-6 (eerdere rapportage, niet op de pagina), dit is de meest complete; abstract deels afgekapt, alleen intacte getallen gebruikt; literatuur, geen tekstwijziging'),
    ('10.1097/mou.0b013e32835d8ec1', AF, 'buiten IR: review nierfunctie na partiële nefrectomie'),
    ('pmid:23406811', AF, 'buiten IR: review nieuwe technieken bij partiële nefrectomie (Arch Esp Urol)'),
    ('10.1016/j.jvir.2013.02.015', AF, 'geen klinische uitkomst: cytokinespiegels (IL-6, IL-10) na thermale ablatie bij 36 patiënten van gemengde tumortypes'),
    ('10.1111/bju.12122', GA, 'prospectief, 147 patiënten (171 tumoren), percutane cryoablatie, gemiddelde radiologische follow-up 20,1 maanden: 1 laat lokaal recidief; korte follow-up; Morkos et al. (Radiology 2020) geeft 10 jaar'),
    ('10.1148/radiol.12121070', GA, 'fase 2, 33 patiënten, RFA met schakelend meerelektrodesysteem: primaire technische effectiviteit 94%, geen lokale progressie bij 20,0 maanden; klein, korte follow-up, techniekstudie'),
    ('10.2214/ajr.13.11084', GA, 'prospectief, 95 patiënten (120 tumoren, gemiddeld 26 mm), cryoablatie bij inoperabelen: technisch succes 94%, ziektevrije overleving 96,4% na 12 maanden; korte follow-up; Morkos et al. (Radiology 2020) is langer'),
    ('10.1089/end.2012.0400', GA, 'pilot, 45 tumoren, CEUS tegen CT/MRI na laparoscopische cryoablatie: overeenstemming 72% na 3 en 91% na 12 maanden; follow-upbeeldvorming, laparoscopisch, klein'),
    ('10.1007/s00270-013-0620-4', AF, 'verkeerde populatie: hoogfrequente jetventilatie bij ablatie, 5 van 66 tumoren in de nier; anesthesietechniek'),
    ('pmid:23406803', AF, 'narratieve review HIFU bij kleine niertumoren; HIFU geen gangbare techniek, fase 1-gegevens'),
    ('10.1007/s00330-013-2784-3', GA, 'retrospectief geselecteerd, prospectief gevolgd, 62 hoogrisicopatiënten (71 tumoren), RFA, gemiddelde follow-up 38,8 maanden: lokale progressie 3,2%, 5-jaars ziektevrije overleving 61,9%, groter dan 4 cm ongunstig; Wah et al. (opgenomen) is groter'),
]


def schrijf(obj, pad):
    # slotregel van het bestaande bestand behouden, zodat de diff alleen de inhoud raakt
    with open(pad, 'rb') as f:
        f.seek(-1, 2)
        nl = f.read(1) == b'\n'
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        if nl:
            f.write('\n')


def vervang_check(s):
    return '\u2013' in s or '\u2014' in s or '  ' in s


def main():
    for p in PUBS:
        for taal in ('nl', 'en'):
            if vervang_check(p[taal]):
                sys.exit('DASH OF DUBBELE SPATIE: ' + p['doi'])
    for _, _, reden in BESLUITEN:
        if vervang_check(reden):
            sys.exit('DASH OF DUBBELE SPATIE: ' + reden)

    info = {}
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        if it.get('doi'):
            info.setdefault(it['doi'].lower(), it)
        if it.get('pmid'):
            info.setdefault('pmid:' + str(it['pmid']), it)
    ontbreekt = [b[0] for b in BESLUITEN if b[0] not in info]
    if ontbreekt:
        sys.exit(f'NIET IN OVERZICHT: {ontbreekt}')
    if len({b[0] for b in BESLUITEN}) != len(BESLUITEN):
        sys.exit('DUBBELE SLEUTEL IN BESLUITEN')

    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            lst = c[taal]['latest']
            idx = [i for i, r in enumerate(lst) if norm(r[2]) == ANKER_LATEST]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: latest/{taal}: {ANKER_LATEST}')
            lst.insert(idx[0] + 1, [p['titel'], venue, url, p[taal], p['sk'], p['auteur'], dict(p['score'])])
        wijz.append(f"pub {p['doi']}")

    if wijz:
        d['bijgewerkt'] = DATUM
        schrijf(d, 'content.json')

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    for k, frag in POP_BEWIJS.items():
        e = pc['pubs'].get(k)
        if e is None:
            pc['pubs'][k] = {'geen': True, 'bewijs': [frag], 'door': DOOR}
        elif e.get('geen') and not e.get('bewijs'):
            e['bewijs'] = [frag]
    schrijf(pc, 'pipeline/populatie-correcties.json')

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    alp = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for sleutel, besluit, reden in BESLUITEN:
        it = info[sleutel]
        doi = (it.get('doi') or '').lower() or None
        pmid = str(it['pmid']) if it.get('pmid') else None
        if (doi and doi in al) or (pmid and pmid in alp):
            continue
        kaart = None if reden.startswith(('buiten IR', 'verkeerde')) else KAART
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': (it.get('titel') or '').rstrip('.'), 'datum': DATUM, 'kaart': kaart,
                    'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec)
        nieuw += 1
    schrijf(g, 'pipeline/gezien.json')

    print('besluiten:', len(BESLUITEN), dict(Counter(b[1] for b in BESLUITEN)), 'nieuw in gezien:', nieuw)
    print('wijzigingen:', len(wijz))
    for w in wijz:
        print(' ', w)


if __name__ == '__main__':
    main()
