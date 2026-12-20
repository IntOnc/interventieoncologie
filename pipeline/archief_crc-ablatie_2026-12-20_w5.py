#!/usr/bin/env python3
# Archiefronde 2026-12-20 (werker 5): alle resterende open niveau-A-items van crc-ablatie (24, 2005 en ouder),
# leverperfusie (5), wervel-embolisatie (2), bot-ablatie (2), rcc-ablatie (1) en neurolyse (1).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
#
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/1996.json tot 2011.json en
# data/archief/gemist.json (geen volledige teksten beschikbaar voor deze items).
import json, re, sys

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM
KAART = 'crc-ablatie'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


SHIBATA_DOI = '10.1002/1097-0142(20000715)89:2<276::aid-cncr11>3.0.co;2-0'

PUBS = [
    dict(sleutel='pmid:10918156',
         url='https://pubmed.ncbi.nlm.nih.gov/10918156/',
         titel='Microwave coagulation therapy for multiple hepatic metastases from colorectal carcinoma',
         tijdschrift='Cancer', jaar=2000, sk=200007, auteur='Shibata et al.',
         score={'d': 'rct', 'n': 30, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> gerandomiseerde trial bij 30 patiënten met meervoudige colorectale levermetastasen die in principe resectabel waren: microwave-coagulatie via laparotomie onder echogeleiding (14) tegen hepatectomie (16). <b>Resultaten:</b> 1-, 2- en 3-jaarsoverleving 71%, 57% en 14% na microwave tegen 69%, 56% en 23% na hepatectomie; gemiddelde overleving 27 tegen 25 maanden (p=0,83). Bloedverlies 360 tegen 910 mL (p<0,05); 6 patiënten na hepatectomie kregen een bloedtransfusie, geen na microwave. <b>Betekenis:</b> de eerste gerandomiseerde vergelijking van ablatie en resectie bij colorectale levermetastasen, maar te klein om gelijkwaardigheid aan te tonen (geen non-inferioriteitsopzet), met open microwave van voor 2000; het verschil in 3-jaarsoverleving (14% tegen 23%) is bij deze aantallen niet te duiden. COLLISION (Lancet Oncol 2025) beantwoordt de vraag met de huidige techniek.',
         en='<b>Design:</b> randomised trial in 30 patients with multiple colorectal liver metastases that were potentially resectable: microwave coagulation at laparotomy under ultrasound guidance (14) versus hepatectomy (16). <b>Results:</b> 1-, 2- and 3-year survival 71%, 57% and 14% after microwave versus 69%, 56% and 23% after hepatectomy; mean survival 27 versus 25 months (p=0.83). Blood loss 360 versus 910 mL (p<0.05); 6 patients after hepatectomy needed a blood transfusion, none after microwave. <b>Meaning:</b> the first randomised comparison of ablation and resection for colorectal liver metastases, but too small to show equivalence (no non-inferiority design), with open microwave from before 2000; the difference in 3-year survival (14% versus 23%) cannot be interpreted with these numbers. COLLISION (Lancet Oncol 2025) answers the question with current technique.',
         vgl_groep='klein', vs=['ablatie', 'chirurgie'], vs_reden='microwave-coagulatie tegenover hepatectomie, gerandomiseerd',
         vgl_nl='Kleine RCT met open microwave bij 2 tot 9 metastasen: gemiddelde overleving 27 tegen 25 maanden (p=0,83), 3-jaarsoverleving 14% tegen 23%; <span class="irplus">bloedverlies 360 tegen 910 mL</span>.',
         vgl_en='Small RCT with open microwave in two to nine metastases: mean survival 27 versus 25 months (p=0.83), 3-year survival 14% versus 23%; <span class="irplus">blood loss 360 versus 910 mL</span>.',
         pop={'geen': True, 'bewijs': ['Thirty patients with multiple metastatic colorectal tumors in the liver who were potentially amenable to hepatic resection'], 'door': DOOR}),
    dict(sleutel='pmid:12563138',
         url='https://doi.org/10.1148/radiol.2262012198',
         titel='Treatment of focal liver tumors with percutaneous radio-frequency ablation: complications encountered in a multicenter study',
         tijdschrift='Radiology', jaar=2003, sk=200302, auteur='Livraghi et al.',
         score={'d': 'serie', 'n': 2320, 'mc': 1, 'cmp': 0, 't': 'A'},
         nl='<b>Opzet:</b> multicentrische inventarisatie per vragenlijst in 41 Italiaanse centra van een samenwerkingsgroep met percutane RFA (intern gekoelde elektroden) en een gestandaardiseerd follow-upprotocol: 2320 patiënten met 3554 laesies (diameter 3,1 ± 1,1 cm), 1610 met HCC en 693 met metastasen, vooral colorectaal (501). <b>Resultaten:</b> zes sterfgevallen (0,3%), onder meer na darmperforatie, tumorruptuur met bloeding en stenose van de rechter galweg; daarnaast majeure complicaties bij 50 patiënten (2,2%), het vaakst intraperitoneale bloeding, tumorzaaiing, leverabces en darmperforatie; mineure complicaties bij minder dan 5%. Meer RFA-sessies gingen samen met meer majeure complicaties (p<0,01), tumorgrootte en elektrodetype niet. <b>Betekenis:</b> de grootste complicatieserie van percutane leverablatie en lang de referentie voor de veiligheid; RFA-techniek van rond 2000, complicaties per vragenlijst verzameld en niet volgens een vaste schaal gegradeerd, dus onderrapportage is mogelijk. Geldt ook voor HCC.',
         en='<b>Design:</b> multicentre questionnaire survey in 41 Italian centres of a collaborative group using percutaneous RFA (internally cooled electrodes) and a standardised follow-up protocol: 2320 patients with 3554 lesions (diameter 3.1 ± 1.1 cm), 1610 with HCC and 693 with metastases, mainly colorectal (501). <b>Results:</b> six deaths (0.3%), among others after intestinal perforation, tumour rupture with haemorrhage and stenosis of the right bile duct; in addition major complications in 50 patients (2.2%), most often peritoneal haemorrhage, tumour seeding, liver abscess and intestinal perforation; minor complications in less than 5%. More RF sessions were associated with more major complications (p<0.01), tumour size and electrode type were not. <b>Meaning:</b> the largest complication series of percutaneous liver ablation and long the safety reference; RFA technique from around 2000, complications collected by questionnaire and not graded on a standard scale, so under-reporting is possible. Also applies to HCC.',
         pop={'gmed': 3.1, 'bewijs': ['Enrollment included 2,320 patients with 3,554 lesions (size, 3.1 cm +/- 1.1 [SD] in diameter)'], 'door': DOOR}),
]

# ---------------------------------------------------------------- besluiten (kaart, doi, pmid, besluit, reden)
BESLUITEN = [
 # crc-ablatie
 (KAART, '10.1148/radiol.2262012198', '12563138', 'opgenomen', 'mijlpaal: grootste complicatieserie percutane RFA (41 Italiaanse centra, 2320 patiënten, 501 met colorectale metastasen): sterfte 0,3%, majeure complicaties 2,2%, meer complicaties bij meer sessies; per vragenlijst en zonder vaste schaal; alleen latest, geen tekstwijziging; geldt ook voor hcc-ablatie'),
 (KAART, SHIBATA_DOI, '10918156', 'opgenomen', 'mijlpaal: eerste RCT microwave tegen hepatectomie bij meervoudige CRLM (30 patiënten): gemiddelde overleving 27 tegen 25 maanden (p=0,83), 3-jaarsoverleving 14% tegen 23%, minder bloedverlies; te klein en geen non-inferioriteitsopzet, open microwave; dubbel archiefrecord (met en zonder PMID) samen vastgelegd; latest plus vgl_res-regel in de groep tot 3 cm'),
 (KAART, '10.1097/01.rvi.0000151141.09597.5f', '15802448', 'gezien_archief', 'naaldkanaalmetastasen na RFA (200 patiënten, 153 HCC en 35 colorectaal; LeVeen, kanaal niet gecoaguleerd): 4% per patiënt, risico bij subcapsulaire ligging en meerdere sessies of elektrodeplaatsingen; vooral HCC en verouderde techniek; tumorzaaiing als complicatie staat in de grotere multicenterserie Livraghi (Radiology 2003, opgenomen); geldt ook voor hcc-ablatie (nomogram zaaiing, Cancer Med 2020)'),
 (KAART, '10.1055/s-2003-39205', '12743863', 'afgewezen', 'zwak bewijs: fase I, 5 patiënten, interstitiële fotodynamische lasertherapie; geen huidige techniek; screening rct onjuist'),
 (KAART, '10.1245/aso.2003.03.026', '14597445', 'gezien_archief', 'resectie plus RFA bij multifocale levermetastasen (172 patiënten, 124 colorectaal, 350 tumoren geableerd): falen op de RFA-plaats 2,3%, complicaties 19,8%, mortaliteit 2,3%, recidief 56,9%; gemengde tumortypen, geen vergelijking; resectie plus ablatie staat met recentere data op de pagina (HPB 2024, Frontiers in Oncology 2025); MD Anderson-programma, overlap met Arch Surg 2008 (gezien_archief) mogelijk'),
 (KAART, '10.2214/ajr.180.3.1800697', '12591677', 'afgewezen', 'zwak bewijs: 8 patiënten met tumoren naast de galblaas'),
 (KAART, '10.1245/aso.2003.08.019', '12734081', 'afgewezen', 'zwak bewijs: eenarmige haalbaarheidsstudie adjuvante HAI na RFA (50 patiënten), geen vergelijking; HAI-pomp geen onderwerp van de pagina'),
 (KAART, '10.1055/s-2003-37413', '12599040', 'afgewezen', 'zwak bewijs: 20 patiënten, waarvan 8 met metastasen; geldt ook voor hcc-ablatie'),
 (KAART, '10.2214/ajr.179.1.1790093', '12076912', 'afgewezen', 'zwak bewijs: pilot bij 10 patiënten (3 colorectaal) met surrogaat (coagulatievolume); liposomale doxorubicine bij RFA is geen huidige praktijk'),
 (KAART, None, '11851077', 'afgewezen', 'narratief overzicht (Nederlands) over resectie; screening rct onjuist'),
 (KAART, None, '12632834', 'afgewezen', 'narratieve review (Belgisch); screening rct onjuist'),
 (KAART, '10.1016/s0011-2240(02)00102-5', '12445546', 'afgewezen', 'buiten kaart: serologische studie (gangliosiden, antilichamen) na cryoablatie, geen klinische uitkomst'),
 (KAART, '10.1016/s1091-255x(02)00002-1', '11992812', 'gezien_archief', 'prospectief, RFA bij irresectabele levertumoren (45 patiënten, 143 laesies, gemengd): lokaal recidief 7,7% per laesie, meer bij colorectale metastasen van 4 cm of groter, complicaties 27%; klein; de grootte-afhankelijkheid staat sterker op de pagina (AmCORE, Cancers 2023)'),
 (KAART, None, '12362172', 'afgewezen', 'zwak bewijs: 30 patiënten, waarvan 9 met colorectale metastasen'),
 (KAART, '10.1002/1096-9098(200101)76:1<73::aid-jso1014>3.0.co;2-0', '11223830', 'afgewezen', 'narratieve review interstitiële lasertherapie; screening rct onjuist'),
 (KAART, '10.1080/003655201753265488', '11768565', 'afgewezen', 'narratieve review (Nederland); screening rct onjuist'),
 (KAART, None, '11875929', 'afgewezen', 'narratieve review cryoablatie (Noors); screening rct onjuist'),
 (KAART, '10.1016/s1091-255x(01)80019-6', '11309654', 'gezien_archief', 'preoperatieve CT (1993 tot 1999) onderschatte het aantal metastasen bij 45% en de operatie veranderde bij 55% van 176 patiënten; historische beeldvorming; de huidige onderbouwing is CAMINO (Lancet Oncol 2023, MRI naast CT) op de pagina'),
 (KAART, '10.1016/s1051-0443(07)61507-3', '11435538', 'gezien_archief', 'kosteneffectiviteitsmodel percutane RFA tegen palliatieve zorg (Verenigde Staten, 2001), aannames uit literatuur en 46 eigen patiënten; vergelijkingsarm achterhaald; kosten tegenover resectie staan op de pagina (Tinguely, Eur J Surg Oncol 2022)'),
 (KAART, None, '11086427', 'afgewezen', 'zwak bewijs: 10 patiënten met microwave tegen historische controles'),
 (KAART, '10.1055/s-1999-16', '10376460', 'afgewezen', 'zwak bewijs: 10 patiënten, laparoscopische RFA'),
 (KAART, None, '10520927', 'gezien_archief', 'resectie, cryotherapie of beide bij CRLM (137 patiënten, 1993 tot 1999): overleving bepaald door behandeling van alle metastasen, niet door het aantal; cryotherapie is geen huidige techniek; resectie plus ablatie staat met recentere data op de pagina (HPB 2024)'),
 (KAART, None, '10551746', 'afgewezen', 'zwak bewijs: 30 patiënten met gemengde levertumoren (14 colorectaal), mediane follow-up 5 maanden'),
 # leverperfusie
 ('leverperfusie', None, '21512664', 'afgewezen', 'buiten IR: diagnostiek (Doppler-echografie en radionuclide-angiografie, hepatic perfusion index), geen leverperfusie als behandeling'),
 ('leverperfusie', None, '11309322', 'gezien_archief', 'IHP met melfalan met (15) of zonder TNF (17) bij colorectale levermetastasen (NCI): meer IL-6 en IL-8, hypotensie en bilirubinestijging met TNF, voorbijgaand; volgens het abstract niet gerandomiseerd (screening rct onjuist), toxiciteitsstudie; zelfde NCI-programma als Surgery 2001 (gezien_archief); de pagina rust op melfalan-perfusie bij uveamelanoom (FOCUS, SCANDIUM)'),
 ('leverperfusie', None, '10189920', 'afgewezen', 'buiten IR: diagnostiek (kleurendoppler met contrast bij focale leverlaesies)'),
 ('leverperfusie', None, '9221414', 'afgewezen', 'buiten IR: diagnostiek (kleurendoppler, hepatic perfusion index)'),
 ('leverperfusie', None, '8659969', 'afgewezen', 'buiten IR: diagnostiek (zes methoden voor detectie van levermetastasen)'),
 # wervel-embolisatie
 ('wervel-embolisatie', None, '16913310', 'afgewezen', 'geen oncologie: diagnostische carotisangiografie door vaatchirurgen'),
 ('wervel-embolisatie', None, '11156780', 'afgewezen', 'buiten kaart: neurovasculaire coilembolisatie (durale AV-fistels, aneurysma), geen wervelmetastasen'),
 # bot-ablatie
 ('bot-ablatie', '10.1016/s0090-4295(96)00486-4', '8973671', 'afgewezen', 'buiten IR: PSA-vormen voor diagnostiek van prostaatcarcinoom'),
 ('bot-ablatie', '10.1016/0360-3016(95)02151-5', '8621288', 'afgewezen', 'buiten kaart: uitwendige hyperthermie naast radiotherapie bij halskliermetastasen, geen botablatie'),
 # rcc-ablatie
 ('rcc-ablatie', None, '16734228', 'afgewezen', 'narratieve review (Frans), geen eigen getallen; screening rct onjuist (de genoemde gerandomiseerde PHRC-studie is een aankondiging)'),
 # neurolyse
 ('neurolyse', None, '14983193', 'afgewezen', 'narratieve review neurolytische blokkades (Noors), geen eigen getallen; screening rct onjuist'),
]


def titels_ophalen():
    t = {}
    o = json.load(open('data/archief/overzicht.json'))['kaarten']
    for kaart in {b[0] for b in BESLUITEN}:
        for x in o[kaart]['kandidaten']:
            tt = re.sub(r'^\[(.*)\]$', r'\1', x['titel'].rstrip('.'))
            if x.get('pmid'):
                t.setdefault('pmid:' + str(x['pmid']), tt)
            if x.get('doi'):
                t.setdefault('doi:' + x['doi'].lower(), tt)
    return t


def main():
    titels = titels_ophalen()
    ontbreekt = [b[2] for b in BESLUITEN if 'pmid:' + b[2] not in titels and 'doi:' + (b[1] or '') not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []
    for p in PUBS:
        alle = [r for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]]
        bestaand = {norm(r[2]) for r in alle}
        bestaand_t = {r[0].lower().rstrip('.') for r in alle}
        key = norm(p['url'])
        if key not in bestaand and p['titel'].lower() not in bestaand_t:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal]['latest'].append([p['titel'], venue, p['url'], p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append(f"pub {p['sleutel']}")
        if p.get('vgl_groep'):
            for taal in ('nl', 'en'):
                if key not in c[taal]['vgl_res']:
                    c[taal]['vgl_res'][key] = p['vgl_' + taal]
                    wijz.append(f'vgl_res {taal} {key}')
                if c[taal]['vgl_pop'].get(key) != p['vgl_groep']:
                    c[taal]['vgl_pop'][key] = p['vgl_groep']
                    wijz.append(f'vgl_pop {taal} {key}')
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
    # vergelijkingen-correcties
    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        if p.get('vs'):
            vc['pubs'].setdefault(norm(p['url']), {'vs': p['vs'], 'reden': p['vs_reden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')
    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for kaart, doi, pmid, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or pmid in al_pmid:
            continue
        e = {}
        if doi:
            e['doi'] = doi
        titel = titels.get('pmid:' + pmid) or titels.get('doi:' + (doi or ''))
        e.update({'pmid': pmid, 'titel': titel, 'datum': DATUM, 'kaart': kaart,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
        nieuw += 1
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1)
    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
