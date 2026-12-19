#!/usr/bin/env python3
# Archiefronde 2026-12-19 22:01, kaart biopsie (werker 4). Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json (geen volledige tekst beschikbaar).
# Publicatiemaanden staan niet in de bestanden, dus sorteersleutel JJJJ01.
import json, re, sys, glob, os

os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DATUM = '2026-12-19'
KAART = 'biopsie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest',
         titel="CT Scan-Guided Abrams' Needle Pleural Biopsy versus Ultrasound-Assisted Cutting Needle Pleural Biopsy for Diagnosis in Patients with Pleural Effusion: A Randomized, Controlled Trial",
         tijdschrift='Respiration', jaar=2016, url='https://doi.org/10.1159/000443483',
         sk=201601, auteur='Metintas et al.', score={'d': 'rct', 'n': 150, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde prospectieve trial (februari 2009 tot april 2013) bij 150 patiënten met exsudatief pleuravocht dat met cytologie niet te diagnosticeren was: CT-geleide pleurabiopsie met een Abrams-naald tegen echo-ondersteunde pleurabiopsie met een snijdende naald. Einddiagnose onder meer maligne mesothelioom (45) en pleurametastasen (46); 7 patiënten gingen verloren voor follow-up. <b>Resultaten:</b> diagnostische sensitiviteit 82,4% met CT en Abrams-naald tegen 66,7% met echo en snijdende naald (p=0,029); bij een pleuraverdikking van ten minste 1 cm 93,7% met CT en Abrams-naald. Complicaties volgens de auteurs laag en aanvaardbaar, zonder cijfers in het abstract. <b>Kanttekening:</b> de trial vergelijkt geleiding en naaldtype tegelijk, zodat niet te zeggen is welke van de twee het verschil maakt.',
         en='<b>Design:</b> randomised prospective trial (February 2009 to April 2013) in 150 patients with an exudative pleural effusion that could not be diagnosed by cytology: CT-guided pleural biopsy with an Abrams needle versus ultrasound-assisted pleural biopsy with a cutting needle. Final diagnoses included malignant mesothelioma (45) and metastatic pleural disease (46); 7 patients were lost to follow-up. <b>Results:</b> diagnostic sensitivity 82.4% with CT and Abrams needle versus 66.7% with ultrasound and cutting needle (p=0.029); with pleural thickening of at least 1 cm 93.7% with CT and Abrams needle. Complications described by the authors as low and acceptable, without figures in the abstract. <b>Caveat:</b> the trial compares guidance and needle type at the same time, so it cannot say which of the two makes the difference.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Contrast-enhanced US-guided percutaneous biopsy of anterior mediastinal lesions',
         tijdschrift='Diagnostic and Interventional Radiology', jaar=2017, url='https://doi.org/10.5152/dir.2016.15590',
         sk=201701, auteur='Yi et al.', score={'d': 'rct', 'n': 90, 'cmp': 1, 't': 'B'},
         nl='<b>Opzet:</b> gerandomiseerde studie bij 90 patiënten met een solitaire laesie in het voorste mediastinum: echogeleide 16G-core-biopsie met realtime CEUS (45) tegen conventionele echo (45). <b>Resultaten:</b> CEUS toonde vaker niet-aankleurende necrose (88,9% tegen 46,7%; p=0,041) en bracht de arteria mammaria interna in beeld, zodat die bij 68,9% (31/45) van de laesies kon worden vermeden. Biopsiesucces 100% tegen 95,5% (p=0,045) en diagnostische accuratesse 97,8% tegen 82,2% (p=0,035). <b>Kanttekening:</b> klein, en het abstract noemt geen complicatiecijfers; het grote verschil in accuratesse vraagt om bevestiging. Sluit aan bij de veel grotere RCT met CEUS in de lever (Wu et al., Radiology 2022).',
         en='<b>Design:</b> randomised study in 90 patients with a solitary anterior mediastinal lesion: ultrasound-guided 16G core needle biopsy with real-time CEUS (45) versus conventional ultrasound (45). <b>Results:</b> CEUS more often showed non-enhancing necrosis (88.9% versus 46.7%; p=0.041) and depicted the internal mammary arteries, which could be avoided in 68.9% (31/45) of lesions. Biopsy success 100% versus 95.5% (p=0.045) and diagnostic accuracy 97.8% versus 82.2% (p=0.035). <b>Caveat:</b> small, and the abstract gives no complication figures; the large difference in accuracy needs confirmation. Consistent with the much larger RCT of CEUS in the liver (Wu et al., Radiology 2022).',
         pop={'nmax': 1, 'bewijs': ['Ninety patients with solitary anterior mediastinal lesions'], 'door': DOOR}),
]

# ---------------------------------------------------------------- tekstwijzigingen (per veld: oud fragment -> nieuw fragment)
TEKST = [
    # 1. grade: er staan nu meerdere RCT's over geleiding en naaldtype op de pagina
    ('grade', 'nl', "één RCT over de geleiding (CEUS tegen echo)",
     "enkele RCT's over geleiding en naaldtype (onder meer CEUS tegen echo)"),
    ('grade', 'en', "one RCT on guidance (CEUS versus ultrasound)",
     "a few RCTs on guidance and needle type (including CEUS versus ultrasound)"),
    # 2. res_noot: idem
    ('res_noot', 'nl', "de enige RCT vergelijkt twee vormen van geleiding.",
     "de RCT's vergelijken alleen vormen van geleiding of naaldtype, niet naald- met chirurgische biopsie."),
    ('res_noot', 'en', "the only RCT compares two forms of guidance.",
     "the RCTs only compare forms of guidance or needle type, not needle with surgical biopsy."),
]

# ---------------------------------------------------------------- gezien.json (sleutel: doi, of 'pmid:NUMMER')
BESLUITEN = {
 '10.1159/000443483': ('opgenomen', 'RCT (150) CT-geleide Abrams-naald tegen echo-ondersteunde snijdende naald bij onverklaard exsudatief pleuravocht: sensitiviteit 82,4% tegen 66,7% (p=0,029), 93,7% bij verdikking vanaf 1 cm; eerste RCT over pleurabiopsie op de pagina (screening: opzet prosp, moet rct zijn); latest, grade en res_noot bijgewerkt'),
 '10.5152/dir.2016.15590': ('opgenomen', 'RCT (90; screening noemde n=45 per arm) CEUS tegen echo bij biopsie van het voorste mediastinum: accuratesse 97,8% tegen 82,2%, biopsiesucces 100% tegen 95,5%; klein, geen complicatiecijfers; tweede RCT CEUS naast Wu (Radiology 2022). Biomed Res Int 2015 (10.1155/2015/531507, CEUS long, zelfde onderwerp) is een ongecontroleerde serie'),
 '10.1038/srep42762': ('gezien_archief', 'meta-analyse 5 studies (1242): geen toename van totaal recidief (OR 0,78) of pleuraal recidief (OR 1,58), wel bij subpleurale laesies (OR 10,76); achterhaald door de IPD-meta-analyse Hong et al. (Thorax 2021) en Xu et al. (J Thorac Dis 2026) op de pagina'),
 '10.1016/j.athoracsur.2010.12.032': ('gezien_archief', 'PSM 447 stadium I longcarcinoom: meer pleurale disseminatie na CT-geleide biopsie, vooral subpleuraal, zonder effect op 5-jaars ziektevrije overleving; opgenomen in de meta-analyses (Thorax 2021) en Xu 2026 op de pagina'),
 '10.1007/s11999-016-4738-y': ('gezien_archief', 'retrospectief (1997 tot 2014; screening prosp onjuist), centrale chondrosarcomen: graadconcordantie naaldbiopsie 83% lange pijpbeenderen tegen 36% bekken (79 geanalyseerd); relevante beperking van gradering, maar de beperkte accuratesse bij sarcomen staat op de pagina via Kubo et al. (Medicine 2018); klein, één centrum'),
 '10.1016/j.jvir.2017.04.019': ('gezien_archief', 'botbiopsie mCRPC (72 mannen, 80 biopten): histologisch succes 69%, RNA 64%; lucent 95% tegen dichte sclerose 33%; biopsie van sclerotische botlaesies staat beter op de pagina (Suh, AJR 2018; Donners, Eur Radiol 2022), zoals eerder besloten bij het botbiopsieprotocol prostaatcarcinoom'),
 '10.1016/j.wneu.2017.08.089': ('afgewezen', 'buiten IR: neurochirurgische biopsie van de sinus cavernosus via het foramen ovale; review van 14 series met 75 procedures'),
 '10.1002/cncr.29874': ('afgewezen', 'buiten kaart: MRI-echofusiebiopsie van de prostaat (urologisch)'),
 '10.1002/bjs.10128': ('afgewezen', 'buiten kaart: graadconcordantie core-biopsie en excisie bij mammacarcinoom'),
 '10.1016/j.urology.2016.05.044': ('gezien_archief', 'nierbiopsie tegen R.E.N.A.L.-nomogram (281 massa\'s): concordantie benigne/maligne 99%, laag/hoog risico 67%; accuratesse en graad staan beter op de pagina (Mjaess, Eur Urol 2026; Stokes, BJU Int 2025)'),
 '10.1136/thoraxjnl-2016-208381': ('gezien_archief', 'retrospectief één centrum (212): Heimlich-klep maakt longbiopsie ook bij FEV1 onder 1 L veilig en poliklinisch; geen uitkomstcijfers in het abstract; complicaties van longbiopsie staan beter op de pagina (Heerink 2017, Kim 2024)'),
 '10.1016/j.eururo.2016.04.027': ('afgewezen', 'commentaar (Re:) op Marconi et al., geen eigen data en geen abstract'),
 '10.1016/j.eururo.2015.12.044': ('afgewezen', 'commentaar (Re:) op Marconi et al., geen eigen data en geen abstract'),
 '10.1007/s00330-016-4518-9': ('gezien_archief', 'prospectief 65 patiënten, MRI-geleide longbiopsie in een open 1,0T-scanner, accuratesse 96,9%; nichetechniek, zelfde groep als de MRI-geleide pancreas- en wervelbiopsie (eerder gezien)'),
 '10.1590/s1677-5538.ibju.2015.01.04': ('gezien_archief', 'meta-analyse 9 studies (788) kleine niertumoren: sensitiviteit 94,0%; achterhaald door Mjaess et al. (Eur Urol 2026, 103 studies) en Stokes (BJU Int 2025)'),
 '10.1016/j.eururo.2015.07.072': ('gezien_archief', 'meta-analyse EAU (57 studies, 5228): diagnostisch 92%, sensitiviteit/specificiteit core 99,1%/99,7%, graad kappa 0,34; mijlpaal, maar achterhaald door Mjaess et al. (Eur Urol 2026, 103 studies) en Stokes (BJU Int 2025) op de pagina'),
 '10.1097/pas.0000000000000393': ('afgewezen', 'buiten kaart: radiaire litteken na mammabiopsie, beleid excisie'),
 '10.1155/2015/531507': ('gezien_archief', 'ongecontroleerde serie (53) CEUS vóór core-biopsie van perifere longlaesies, diagnostisch 98,1%; CEUS-geleiding staat beter op de pagina met twee RCT\'s (Radiology 2022; Diagn Interv Radiol 2017)'),
 '10.11152/mu.2013.2066.174.deu': ('gezien_archief', 'niet-gerandomiseerd prospectief (171) CEUS tegen echo bij leverbiopsie: sensitiviteit 96,5% tegen 81,48%; de RCT Wu et al. (Radiology 2022, 2056) is sterker'),
 '10.11152/mu.2013.2066.174.prc': ('afgewezen', 'dubbel: zelfde artikel als 10.11152/mu.2013.2066.174.deu (andere DOI)'),
 '10.1002/jmri.24924': ('gezien_archief', 'prospectief 67, MRI-geleide transpediculaire wervelbiopsie op 0,23T, accuratesse 94%; nichetechniek, botbiopsie staat beter op de pagina (Winkler, Eur Radiol 2024)'),
 '10.1016/j.crad.2015.09.009': ('gezien_archief', 'meta-analyse 21 studies CT-geleide core-biopsie tegen FNA long: sensitiviteit 0,95 tegen 0,90; oud, geen n; FNA tegen core staat op de pagina (Dupain, Mol Oncol 2021) en in alts'),
 '10.1007/s00345-014-1332-3': ('afgewezen', 'buiten kaart: gerichte tegen systematische prostaatbiopsie (urologisch); review, geen RCT'),
 '10.1159/000355979': ('gezien_archief', 'prospectief 183, squash-cytologie voor snelle beoordeling ter plaatse (adequaat 95,6%); nuttig maar één centrum en voegt aan het bewijsbeeld van de pagina niets toe'),
 '10.1007/s00330-013-2871-5': ('gezien_archief', 'prospectief 96 kleine longnodi, MRI-geleide coaxiale biopsie, accuratesse 97%; nichetechniek, zelfde groep als Eur Radiol 2016 (MRI 1,0T)'),
 '10.1002/cncr.27916': ('gezien_archief', 'retrospectief (screening prosp onjuist) 142 patiënten met seriële onderzoeksbiopten: bruikbaar 95%, complicaties bij 4; achterhaald door npj Precision Oncology 2021 (meer dan 5000 cores) op de pagina'),
 '10.1002/cncr.27841': ('afgewezen', 'buiten kaart: lobulaire neoplasie na mammabiopsie, upgrade bij excisie'),
 '10.1007/s00259-012-2263-0': ('gezien_archief', 'prospectief 126 patiënten, PET/CT-geleide coaxiale biopsie (130 laesies, 98,5% representatief); één centrum, geen vergelijking; robotgeleide PET/CT-biopsie eerder ook als gezien_archief besloten'),
 '10.1148/radiol.12112613': ('gezien_archief', 'prospectief 94 patiënten, herbiopsie NSCLC na resistentie: adequaat voor mutatieanalyse 80%, complicaties 14%; herbiopsie en moleculaire geschiktheid staan beter op de pagina (Marinelli 2026, MOSCATO-01, Tacher 2016)'),
 '10.1177/030089161109700417': ('afgewezen', 'buiten kaart: vacuumbiopsie van de mamma, proceduretijd'),
 '10.1016/j.ultrasmedbio.2011.07.006': ('afgewezen', 'buiten kaart: discordantie na echogeleide mammabiopsie (radiologisch-pathologische correlatie staat op de pagina via Camacho, JVIR 2021)'),
 '10.1159/000330018': ('gezien_archief', 'prospectief 127 patiënten, echogeleide biopsie van PET-positieve laesies bij thoraxtumoren: maligne 80%, inadequaat 7%; stagering, voegt niets toe aan de pagina'),
 '10.3171/2009.12.jns09573': ('afgewezen', 'buiten IR: neurochirurgische stereotactische hersenbiopsie'),
 '10.1016/j.juro.2010.06.105': ('gezien_archief', 'retrospectief 166 mRCC voor cytoreductieve nefrectomie: Fuhrman-graad gelijk bij 31,7%, sarcomatoïde kenmerken preoperatief bij 4 van 34; ongunstig voor gradering, maar graadconcordantie staat recenter op de pagina (Stokes, BJU Int 2025, 79%) en de periode 1991 tot 2007 is oud'),
 '10.1016/j.lungcan.2009.12.003': ('afgewezen', 'verkeerde vraag: laboratoriumtest (MAGE-PCR) op aspiraat, 53 patiënten; niet de biopsie zelf'),
 '10.3816/clc.2009.n.049': ('gezien_archief', 'prospectief 139, CT-geleide FNA of 20G core-biopsie, accuratesse 67,6%, pneumothorax 34,5%; oude techniek, achterhaald door Kim (Radiology 2024) en Heerink (Eur Radiol 2017)'),
 '10.1016/j.clineuro.2009.03.006': ('afgewezen', 'buiten IR: neurochirurgische stereotactische hersenbiopsie met spectroscopie'),
 '10.2106/jbjs.g.00646': ('gezien_archief', 'meta-analyse 25 studies wervelbiopsie: complicaties CT 3,3% tegen doorlichting 5,3%, meer complicaties met dikkere naald; oud, botbiopsie staat beter op de pagina (Winkler, Eur Radiol 2024)'),
 '10.1111/j.1524-4741.2008.00624.x': ('afgewezen', 'buiten kaart: stereotactische mammabiopsie tegen excisiebiopsie bij BI-RADS 5'),
 '10.1007/s11547-008-0325-y': ('gezien_archief', 'prospectief 84, multiplanaire reconstructie bij CT-geleide longbiopsie, diagnostisch 96%; oude techniek, nu standaard'),
}
BESLUITEN = {k: v for k, v in BESLUITEN.items() if v}

# ---------------------------------------------------------------- populatie van bestaande publicaties (nagekeken in de abstracts)
POP_BESTAAND = {
    'journals.plos.org/plosone/article?id=10.1371%2fjournal.pone.0189651': {'gmed': 3.8, 'bewijs': ['average size of biopsied lesions was 3.8 cm (+/- 2.7)'], 'door': DOOR},
    'doi.org/10.1007/s00247-016-3735-3': {'geen': True, 'door': DOOR},
    'doi.org/10.3346/jkms.2020.35.e261': {'geen': True, 'door': DOOR},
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
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        if norm(p['url']) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, p['url'], p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, p['url'], p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])

    for veld, taal, oud, nieuw in TEKST:
        tekst = c[taal][veld]
        if nieuw in tekst:
            continue
        if oud not in tekst:
            sys.exit(f'FRAGMENT NIET GEVONDEN: {veld}/{taal}: {oud}')
        c[taal][veld] = tekst.replace(oud, nieuw)
        wijz.append(f'{veld}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    for sleutel, (besluit, reden) in BESLUITEN.items():
        if sleutel in al:
            continue
        rec = {'titel': titels.get(sleutel, ''), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if sleutel.startswith('pmid:'):
            rec = {'pmid': sleutel[5:], **rec}
        else:
            rec = {'doi': sleutel, **rec}
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
