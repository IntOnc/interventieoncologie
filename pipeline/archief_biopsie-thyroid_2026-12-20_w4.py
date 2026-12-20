#!/usr/bin/env python3
# Archiefronde 2026-12-20, werker 4: kaarten biopsie (36 open niveau-A-items, 2008 en ouder) en
# thyroid-ablatie (6 open, 2011 en ouder). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json (geen volledige
# tekst beschikbaar). Publicatiemaanden staan niet in de bestanden, dus sorteersleutel JJJJ01.
import json, re, sys, glob, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties (alleen biopsie)
PUBS = [
    dict(kaart='biopsie', lijst='latest',
         titel='The role of contrast-enhanced sonography of focal liver lesions before percutaneous biopsy',
         tijdschrift='American Journal of Roentgenology', jaar=2006, url='https://doi.org/10.2214/ajr.05.0535',
         sk=200601, auteur='Wu et al.', score={'d': 'rct', 'n': 186, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> gerandomiseerde studie bij 186 patiënten met focale leverlaesies: CEUS (SonoVue) vóór de biopsie (79 patiënten, 129 laesies) tegen geen CEUS (107 patiënten, 143 laesies); de biopsie zelf was in beide armen geleid met gewone echo. Referentie bij een benigne of negatieve uitslag: CT, MRI, angiografie, AFP of klinische follow-up van 6 maanden. <b>Resultaten:</b> diagnostische accuratesse van de eerste biopsie 95,3% met CEUS tegen 87,4% zonder (p&lt;0,05); bij maligne laesies tot en met 2,0 cm 97,1% tegen 78,8% (p&lt;0,05). Geen majeure complicaties, op één pneumothorax in de arm zonder CEUS na. <b>Kanttekening:</b> ongelijke armen (79 tegen 107 patiënten) en een deels klinische referentiestandaard; het abstract beschrijft de randomisatie niet. De multicentrische RCT van Wu et al. (Radiology 2022) laat op veel grotere schaal een kleiner voordeel zien.',
         en='<b>Design:</b> randomised study in 186 patients with focal liver lesions: CEUS (SonoVue) before biopsy (79 patients, 129 lesions) versus no CEUS (107 patients, 143 lesions); the biopsy itself was guided by conventional ultrasound in both arms. Reference for a benign or negative result: CT, MRI, angiography, AFP or clinical follow-up of 6 months. <b>Results:</b> diagnostic accuracy of the initial biopsy 95.3% with CEUS versus 87.4% without (p&lt;0.05); in malignant lesions up to 2.0 cm 97.1% versus 78.8% (p&lt;0.05). No major complications apart from one pneumothorax in the arm without CEUS. <b>Caveat:</b> unequal arms (79 versus 107 patients) and a partly clinical reference standard; the abstract does not describe the randomisation. The multicentre RCT by Wu et al. (Radiology 2022) shows a smaller benefit on a much larger scale.',
         pop={'geen': True, 'door': DOOR}),
    dict(kaart='biopsie', lijst='latest',
         titel='Peritoneal carcinomatosis: image-guided peritoneal core biopsy for tumor type and patient care',
         tijdschrift='Radiology', jaar=2001, url='https://doi.org/10.1148/radiol.2203010070',
         sk=200101, auteur='Spencer et al.', score={'d': 'prosp', 'n': 35, 't': 'A'},
         nl='<b>Opzet:</b> prospectieve serie in een gynaecologisch-oncologisch centrum: 35 vrouwen met onverklaarde peritoneale carcinomatose kregen een beeldgeleide 18G core-biopsie van een omentumkoek (25), het peritoneum (7) of de adnexen (3), aangevuld met immunohistochemie (CA-125, CEA, CK7, CK20). Diagnose gevalideerd met multidisciplinaire bespreking, latere chirurgie en respons op chemotherapie. <b>Resultaten:</b> bij 27 van 35 (77%) een betrouwbare diagnose van de primaire tumor op standaardkleuring (ovarium 22, mamma 2, colon 2, lymfoom 1); bij nog 7 (20%) een slecht gedifferentieerd adenocarcinoom met een immunoprofiel passend bij ovariumcarcinoom. Eén fout-negatieve biopsie, geen complicaties. <b>Kanttekening:</b> klein, overwegend ovariumcarcinoom en zonder vergelijking met chirurgische of laparoscopische biopsie.',
         en='<b>Design:</b> prospective series at a gynaecological oncology centre: 35 women with undiagnosed peritoneal carcinomatosis underwent image-guided 18G core biopsy of an omental cake (25), the peritoneum (7) or the adnexa (3), supplemented by immunohistochemistry (CA-125, CEA, CK7, CK20). Diagnoses validated by multidisciplinary review, subsequent surgery and response to chemotherapy. <b>Results:</b> in 27 of 35 (77%) a confident primary site diagnosis on standard staining (ovary 22, breast 2, colon 2, lymphoma 1); in another 7 (20%) a poorly differentiated adenocarcinoma with an immunoprofile suggesting ovarian cancer. One false-negative biopsy, no complications. <b>Caveat:</b> small, predominantly ovarian cancer and without comparison with surgical or laparoscopic biopsy.',
         pop={'geen': True, 'door': DOOR}),
]

# ---------------------------------------------------------------- tekstwijzigingen: geen (de nieuwe studies veranderen geen zin op de pagina)
TEKST = []

# ---------------------------------------------------------------- gezien.json (sleutel: doi, of 'pmid:NUMMER') -> (kaart, besluit, reden)
B = 'biopsie'
T = 'thyroid-ablatie'
MAMMA = 'buiten kaart: mammabiopsie (borstradiologie), zoals eerdere besluiten op deze pagina; '
BESLUITEN = {
 # biopsie, 2008
 '10.1111/j.1872-034x.2008.00408.x': (B, 'afgewezen', 'geen getallen: open RCT (101) levofloxacine tegen geen profylaxe na echogeleide leverbiopsie of RFA; abstract noemt alleen "geen verschil" zonder infectiecijfers, en de populatie mengt biopsie bij diffuse leverziekte met ablatie (screening: opzet prosp, moet rct zijn)'),
 '10.1016/j.purol.2008.04.002': (B, 'gezien_archief', 'serie 53 kleine niertumoren tot 4 cm: precieze diagnose 77%, sensitiviteit 96%, Fuhrman-graad juist bij 60%; achterhaald door Mjaess et al. (Eur Urol 2026) en Stokes et al. (BJU Int 2025) op de pagina'),
 '10.1016/j.purol.2008.03.024': (B, 'gezien_archief', 'serie 66 niertumoren tot 4 cm (2001 tot 2006): 18% niet bijdragend, graadconcordantie 64%, beleid gewijzigd bij 6,3%; ongunstig voor routinematige biopsie, maar diagnostische opbrengst en graad staan recenter en groter op de pagina (Mjaess, Eur Urol 2026; Stokes, BJU Int 2025)'),
 '10.1038/sc.2008.108': (B, 'gezien_archief', 'serie 71 transpediculaire wervelbiopsieën onder doorlichting met eigen 5 mm-instrument, diagnose bij 88,7%; overwegend infectie en osteoporose, weinig tumoren; botbiopsie staat beter op de pagina (Winkler, Eur Radiol 2024)'),
 '10.1016/j.breast.2008.08.004': (B, 'afgewezen', MAMMA + 'vacuumexcisie van overwegend benigne laesies'),
 # 2007
 '10.1111/j.1524-4741.2006.00360.x': (B, 'afgewezen', MAMMA + 'evaluatie van een nieuw vacuumbiopsie-apparaat (113), industrieel en zonder echte vergelijkingsarm'),
 # 2006
 '10.2214/ajr.05.0535': (B, 'opgenomen', 'RCT (186 gerandomiseerd; screening noemde n=143, dat is het aantal laesies in één arm) CEUS vóór echogeleide leverbiopsie: accuratesse eerste biopsie 95,3% tegen 87,4%, bij maligne laesies tot 2,0 cm 97,1% tegen 78,8%; ongelijke armen, deels klinische referentie; eerdere en kleinere RCT naast Wu et al. (Radiology 2022); latest'),
 '10.1007/s00247-006-0123-4': (B, 'gezien_archief', 'systematische review 13 studies core-biopsie bij kinderen: adequaat 94%, accuraat 94%, behandelbehoeftige complicaties 1%; achterhaald door Teke et al. (J Pediatr Surg 2024), die ook met chirurgische biopsie vergelijkt'),
 '10.1055/s-2006-926804': (B, 'gezien_archief', '4D-echogeleide biopsie (53) tegen gematchte 2D-serie: sensitiviteit 87,5% tegen 89,5%, geen verschil; techniek die niet is doorgebroken'),
 # 2005
 '10.1148/radiol.2343031701': (B, 'afgewezen', 'verkeerde vraag: telomerase-activiteit als laboratoriumtest op het biopt (99), niet de biopsie zelf'),
 '10.1007/s00256-005-0038-4': (B, 'gezien_archief', 'prospectief 128 patiënten CT-geleide core-biopsie van diepe bot- en wekedelenlaesies: opbrengst 79,41%, accuratesse 95,37%; achterhaald door Winkler (Eur Radiol 2024, 2321 biopsieën) en Weigl (Cancers 2021) op de pagina'),
 '10.1080/02841850500225740': (B, 'afgewezen', MAMMA + 'echogeleide 14G-biopsie van niet-palpabele mammalaesies (198)'),
 # 2004
 '10.1016/s1076-6332(03)00510-5': (B, 'afgewezen', MAMMA + 'RDOG V, multicentrisch (2403 vrouwen), sensitiviteit core-biopsie 0,91; geen randomisatie tussen biopsie en chirurgie (screening rct onjuist). Sterkste bewijs dat core-biopsie de chirurgische mammabiopsie kan vervangen, genoteerd'),
 '10.1097/00000478-200401000-00015': (B, 'afgewezen', MAMMA + 'interobservervariatie van pathologen bij RDOG V (kappa 0,90), pathologische vraag'),
 '10.1007/s00330-004-2250-3': (B, 'gezien_archief', 'prospectief 595 patiënten CT-geleide coaxiale longbiopsie: sensitiviteit 92,2%, pneumothorax 17,4%, drain 0,5%, fout-negatief vaker bij laesies tot 10 mm; achterhaald door Kim (Radiology 2024) en Heerink (Eur Radiol 2017) op de pagina'),
 '10.1097/01.rvi.0000130814.63277.f2': (B, 'gezien_archief', 'CT-geleide longbiopsie bij kinderen (64 patiënten, 75 biopsieën, 1992 tot 2003): diagnostisch 85%, één majeure complicatie; gemengde indicaties (deels infectie); kinderen staan beter op de pagina via Teke (J Pediatr Surg 2024)'),
 '10.1007/s00330-004-2577-9': (B, 'gezien_archief', 'serie 54 niertumorbiopsieën bij 46 patiënten, 18G (titel noemt fine-needle, het is core-biopsie); klein, achterhaald door Mjaess (Eur Urol 2026)'),
 '10.2214/ajr.183.2.1830383': (B, 'gezien_archief', 'prospectief 32 patiënten met vermoed HCC: geen stijging van circulerend tumor-DNA (p16M) na 18G-leverbiopsie; surrogaat voor hematogene verspreiding, klein; risico van de biopsie bij HCC staat beter op de pagina (zaaiing, BJS Open 2024)'),
 # 2003
 '10.1159/000074643': (B, 'afgewezen', MAMMA + 'papillaire mammalaesies (51 van 1442 biopsieën)'),
 '10.1097/01.mp.0000052375.72841.e2': (B, 'afgewezen', MAMMA + 'atypie in mammabiopten, upgrade bij excisie (pathologische vraag)'),
 # 2002
 '10.1016/s0002-9610(02)00953-4': (B, 'afgewezen', MAMMA + 'concordantie van prognostische markers tussen biopt en resectie (44)'),
 '10.1016/s0002-9610(02)01099-1': (B, 'afgewezen', MAMMA + 'vacuumexcisie van benigne mammalaesies (therapeutisch)'),
 '10.7863/jum.2002.21.3.275': (B, 'gezien_archief', 'prospectief 74, echogeleide 14G-biopsie van bot- en wekedelentumoren: accuraat 97% van 48 geverifieerde biopsieën; klein en oud, echogeleide wekedelenbiopsie staat beter op de pagina (Weigl, Cancers 2021)'),
 '10.1007/s117-002-8114-6': (B, 'afgewezen', MAMMA + 'MRI-geleide lokalisatie en biopsie in een open 0,5T-systeem, haalbaarheid'),
 # 2001
 '10.1097/00000658-200106000-00006': (B, 'afgewezen', MAMMA + 'core-biopsie tegen chirurgische lokalisatiebiopsie bij 939 patiënten, gematchte controles: minder operaties en vaker vrije marges na core-biopsie; ondersteunt biopsie tegenover chirurgie, maar buiten de reikwijdte van de pagina (Golub, JCO 2004 dekt de mamma al als kostenvoorbeeld), genoteerd'),
 'pmid:11247262': (B, 'afgewezen', MAMMA + 'stereotactische biopsie op een standaard mammografietafel tegen excisie (70)'),
 '10.1007/s003300000736': (B, 'afgewezen', MAMMA + 'en-blocexcisie met ABBI, chirurgisch alternatief'),
 '10.1148/radiology.218.1.r01ja02195': (B, 'gezien_archief', 'prospectief 64 patiënten met leverlaesies tot 1 cm: sensitiviteit 98%, accuratesse 99%, geen complicaties; klein en één centrum; lever staat beter op de pagina (Wu, Radiology 2022; Graf, PLOS ONE 2025). Screening noemt mogelijk zelfde cohort als Br J Radiol 1998 (10.1259/bjr.71.846.9849384); beide niet opgenomen'),
 '10.1148/radiol.2203010070': (B, 'opgenomen', 'prospectief 35 vrouwen, beeldgeleide core-biopsie bij onverklaarde peritoneale carcinomatose (omentumkoek, peritoneum, adnex): diagnose primaire tumor bij 77%, met immunohistochemie nog 20%, geen complicaties; klein, maar de pagina had nog geen studie over peritoneale biopsie; latest'),
 # 2000
 '10.1054/bjoc.1999.1036': (B, 'afgewezen', MAMMA + 'meta-analyse 5 cohorten, sensitiviteit 97%; oud'),
 '10.1002/1097-0142(20001215)89:12<2538::aid-cncr4>3.0.co;2-#': (B, 'afgewezen', MAMMA + 'radiologisch-pathologische discordantie 3,1% van 1785 laesies; dit punt staat al op de pagina via Camacho (JVIR 2021)'),
 # 1999 tot 1996
 'pmid:10410482': (B, 'gezien_archief', 'aspiratiebiopsie van de long onder doorlichting of echo (195), sensitiviteit 92,0%, pneumothorax 2,0%; oude techniek, achterhaald door Kim (Radiology 2024) en Heerink (Eur Radiol 2017)'),
 'pmid:9972218': (B, 'gezien_archief', '1605 CT-geleide FNA-biopsieën van de thorax (1992 tot 1997): accuratesse 91,01%, pneumothorax 16,0%, drain 5,0%; oude FNA-techniek, achterhaald door Kim (Radiology 2024) en Heerink (Eur Radiol 2017)'),
 '10.1001/archsurg.1997.01430320017002': (B, 'afgewezen', MAMMA + 'histologische correlatie core-biopsie en excisie (552 patiënten)'),
 '10.2214/ajr.166.2.8553958': (B, 'gezien_archief', 'prospectief 138 skeletbiopsieën met zowel core als aspiratie: aanvullend (diagnose alleen met core 17, alleen met aspiratie 11); oud, botbiopsie staat beter op de pagina (Winkler, Eur Radiol 2024)'),
 '10.1097/00007632-199609010-00022': (B, 'gezien_archief', 'serie 32 transpediculaire wervelbiopsieën, geen complicaties; klein en oud, achterhaald door Winkler (Eur Radiol 2024)'),
 # thyroid-ablatie: geen van de zes gaat over thermische ablatie
 'pmid:22416410': (T, 'afgewezen', 'verkeerde interventie: centrale halsklierdissectie bij schildkliercarcinoom (chirurgie, "ablation" van lymfeklieren); geen thermische ablatie, geen uitkomstcijfers in het abstract'),
 'pmid:19910907': (T, 'afgewezen', 'verkeerde interventie: 124I-PET/CT en radiojodiumablatie van schildklierrest, geen thermische ablatie'),
 'pmid:16883241': (T, 'afgewezen', 'verkeerde interventie: microgolfradiothermometrie als diagnostiek, geen ablatie'),
 'pmid:15291124': (T, 'afgewezen', 'verkeerde interventie: hydrochloorthiazide bij radiojodiumablatie van schildklierrest (RCT, 30 patiënten), geen thermische ablatie'),
 'pmid:11585858': (T, 'afgewezen', 'verkeerde interventie: FDG-PET bij verhoogd thyreoglobuline na radiojodium, beeldvorming, geen thermische ablatie'),
 'pmid:9170428': (T, 'afgewezen', 'verkeerde interventie: thallium- en jodiumscintigrafie in de follow-up na radiojodiumablatie, geen thermische ablatie'),
}

# ---------------------------------------------------------------- populatie van bestaande publicaties zonder correctie (nagekeken in de abstracts)
POP_BESTAAND = {
    'doi.org/10.1080/02656736.2026.2705282': {'nmax': 1, 'bewijs': ['adolescent patients with solitary T1N0M0 PTC who underwent TA between January 2015 and January 2025'], 'door': DOOR},
    'doi.org/10.1016/j.jvir.2026.108684': {'geen': True, 'door': DOOR},
    'doi.org/10.1148/radiol.253546': {'geen': True, 'door': DOOR},
}


def titels_laden():
    titels = {}
    for f in sorted(glob.glob('data/archief/screening/*.json')) + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'):
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
            if it.get('pmid'):
                titels.setdefault('pmid:' + str(it['pmid']), it['titel'].rstrip('.'))
    return titels


def main():
    titels = titels_laden()
    d = json.load(open('content.json'))
    wijz = []

    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        if norm(p['url']) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, p['url'], p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, p['url'], p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])

    for kaart, veld, taal, oud, nieuw in TEKST:
        c = d['cards'][kaart]
        tekst = c[taal][veld]
        if nieuw in tekst:
            continue
        if oud not in tekst:
            sys.exit(f'FRAGMENT NIET GEVONDEN: {kaart} {veld}/{taal}: {oud}')
        c[taal][veld] = tekst.replace(oud, nieuw)
        wijz.append(f'{kaart} {veld}/{taal}')

    if wijz:
        d['bijgewerkt'] = DATUM
        json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    nieuw = 0
    for sleutel, (kaart, besluit, reden) in BESLUITEN.items():
        if sleutel in al:
            continue
        rec = {'titel': titels.get(sleutel, ''), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if sleutel.startswith('pmid:'):
            rec = {'pmid': sleutel[5:], **rec}
        else:
            rec = {'doi': sleutel, **rec}
        g.append(rec)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien.json:', nieuw)


if __name__ == '__main__':
    main()
