#!/usr/bin/env python3
# Archiefronde 2026-12-19 (run 6, werker 3), kaart crc-ablatie: 40 open niveau-A-items (2018 tot 2003).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
#
# Oorzaak van de open tellingen in 2016 tot 2018: deze archiefrecords hebben geen DOI (alleen een PMID).
# pipeline/screening.py vergeleek alleen op DOI met gezien.json en de site, dus zulke items bleven altijd
# open staan, ook als ze al beoordeeld of opgenomen waren (de Am Surg-meta-analyse van 2018 staat al op de
# pagina onder DOI 10.1177/000313481808401237). Eerdere werkerscripts filterden op DOI en sloegen items
# zonder DOI stil over. Herstel: besluiten hieronder op PMID vastleggen, PMID aanvullen bij het bestaande
# besluit, en screening.py vergelijkt voortaan ook op PMID.
#
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2003.json tot 2018.json
# (geen volledige teksten beschikbaar voor deze items).
import json, re, sys

DATUM = '2026-12-19'
KAART = 'crc-ablatie'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(pmid='18512529', doi=None,
         url='https://pubmed.ncbi.nlm.nih.gov/18512529/',
         titel='Radiofrequency ablation of colorectal metastases to the liver: results since the first application in the Netherlands',
         tijdschrift='Nederlands Tijdschrift voor Geneeskunde', jaar=2008, sk=200801, auteur='Blussé van Oud-Alblas et al.',
         score={'d': 'prosp', 'n': 87, 'mc': 1, 'cmp': 0, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve beschrijvende studie in acht Nederlandse ziekenhuizen (juni 1999 tot december 2003) van 87 patiënten met colorectale levermetastasen die RFA kregen: 104 procedures, 199 metastasen, 31 procedures percutaan en 73 via laparotomie, 29 gecombineerd met partiële leverresectie. <b>Resultaten:</b> totale postoperatieve morbiditeit 19% en RFA-gerelateerde morbiditeit 14%; mortaliteit 1% (één patiënt na hemihepatectomie rechts met RFA). Mediane overleving 25 maanden, mediane progressievrije overleving 13 maanden. Lokaal recidief 46%; sinds januari 2004 volgens de auteurs gedaald tot ongeveer 6%. Diameter en centrale ligging waren onafhankelijke risicofactoren voor lokaal recidief. <b>Betekenis:</b> de Nederlandse introductieperiode van RFA met een hoog lokaal recidief dat de auteurs aan de leercurve toeschrijven; de daling na 2004 is niet in een vergelijkende analyse onderbouwd. Vermoedelijk hetzelfde cohort als van Duijnhoven et al. (Ann Surg Oncol), met dezelfde 87 patiënten en 199 metastasen.',
         en='<b>Design:</b> prospective descriptive study in eight Dutch hospitals (June 1999 to December 2003) of 87 patients with colorectal liver metastases treated with RFA: 104 procedures, 199 metastases, 31 procedures percutaneous and 73 by laparotomy, 29 combined with partial liver resection. <b>Results:</b> overall postoperative morbidity 19% and RFA-related morbidity 14%; mortality 1% (one patient after right hemihepatectomy with RFA). Median survival 25 months, median progression-free survival 13 months. Local recurrence 46%; since January 2004 reportedly decreased to approximately 6%. Diameter and central location were independent risk factors for local recurrence. <b>Meaning:</b> the Dutch introduction period of RFA with a high local recurrence rate that the authors attribute to the learning curve; the decrease after 2004 is not supported by a comparative analysis. Probably the same cohort as van Duijnhoven et al. (Ann Surg Oncol), with the same 87 patients and 199 metastases.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'Nederlands Tijdschrift voor Geneeskunde': 'Ned Tijdschr Geneeskd'}

# Al op de pagina, maar archiefrecord zonder DOI: PMID aanvullen bij het bestaande besluit.
PMID_AANVULLEN = [('10.1177/000313481808401237', '30606348')]

# ---------------------------------------------------------------- besluiten (doi, pmid, besluit, reden)
BESLUITEN = [
 (None, '28730772', 'afgewezen', 'zwak bewijs: retrospectief (screening prosp onjuist), laparoscopische MWA (71) tegen RFA (108); dezelfde p=0,046 bij complicaties (11,1% tegen 12,7%) en lokale progressie (10,2% tegen 1,4%) wijst op een rapportagefout; MWA tegen RFA beter onderbouwd door de RCT (Sci Rep 2022) en de vergelijkende studies op de pagina'),
 (None, '26722023', 'afgewezen', 'buiten kaart: narratief overzicht van prognostische factoren na metastasectomie van longmetastasen, geen gepoolde gegevens; screening meta onjuist (ook geen bijdrage voor long-ablatie)'),
 (None, '27008168', 'afgewezen', 'buiten kaart: prognostische verschillen colon- tegen rectummetastasen na resectie of RFA samen, geen ablatie-specifieke uitkomst'),
 (None, '25916066', 'gezien_archief', 'meta-analyse 10 studies RFA tegen resectie bij solitaire CRLM: OS HR 1,85, DFS HR 1,68 in het nadeel van RFA; ongecorrigeerde cohorten; oudere en kleinere versie van Yang (Int J Surg 2021) en Ansab (Transl Cancer Res 2025, GRADE) op de pagina'),
 (None, '24901157', 'gezien_archief', 'retrospectief, RFA 32 tegen resectie 60 (2002 tot 2012): lokaal recidief 46,9% tegen 13,3%, geen verschil onder 20 mm; ongecorrigeerd en klein; de grootte-afhankelijkheid laten AmCORE (Cancers 2026), Luo (PeerJ 2020) en COLLISION beter zien'),
 (None, '23965247', 'afgewezen', 'buiten kaart: vergelijking regionaal ziekenhuis tegen UMC bij leverchirurgie; overlevingsverschil toegeschreven aan vaker RFA zonder correctie voor selectie; geen bruikbare ablatie-uitkomst'),
 (None, '21404521', 'afgewezen', 'zwak bewijs: 32 patiënten, RFA en resectie plus RFA samen, 5-jaarsoverleving 13%; te klein en gemengd'),
 (None, '19579590', 'afgewezen', 'buiten kaart: prognostische tumormarkers (TPA, TPS) na resectie of RFA; screening rct onjuist'),
 (None, '18183059', 'gezien_archief', 'systematische review (8 niet-gerandomiseerde studies, 669 patiënten, RFA, cryo en laser): 5-jaarsoverleving 7% tot 30%; historisch, achterhaald door de meta-analyses en COLLISION op de pagina'),
 (None, '18512529', 'opgenomen', 'Nederlandse introductie van RFA, acht ziekenhuizen (87 patiënten, 1999 tot 2003): lokaal recidief 46%, volgens de auteurs na 2004 ongeveer 6%, morbiditeit 19%, mortaliteit 1%; historische Nederlandse mijlpaal en leercurve; meest complete publicatie van dit cohort (zie ook 10.1245/aso.2006.08.014); alleen latest, geen tekstwijziging'),
 ('10.1002/14651858.cd003770.pub3', '17054184', 'afgewezen', 'buiten kaart: Cochrane adjuvante HAI-chemotherapie na resectie (7 RCT, 592 patiënten), geen ablatie-uitkomst'),
 ('10.1001/archsurg.141.5.460', '16702517', 'gezien_archief', 'MD Anderson, solitaire CRLM, resectie 150 tegen RFA 30: lokaal recidief 5% tegen 37%, 5-jaars OS 71% tegen 27%; ongunstig maar ongecorrigeerd (RFA bij onvoldoende restlever of comorbiditeit) en RFA-techniek van voor 2005; de ongunstige boodschap staat gecorrigeerd op de pagina (Scherman 2020, Yang 2021, Ansab 2025) en COLLISION toetst haar gerandomiseerd'),
 ('10.1001/archsurg.141.2.181', '16490897', 'gezien_archief', 'systematische review RFA bij levertumoren (zoekdatum 2003): voor CRLM alleen series, lokaal recidief 4% tot 55%, onvoldoende bewijs; historisch, achterhaald (geldt ook voor hcc-ablatie)'),
 (None, '16565703', 'afgewezen', 'narratieve review behandeling van CRLM; screening rct onjuist'),
 (None, '16702610', 'afgewezen', 'narratieve review (Nederland); screening rct onjuist; de genoemde gerandomiseerde trial is CLOCC, al op de pagina'),
 ('10.1245/aso.2006.08.014', '16538411', 'gezien_archief', 'zelfde Nederlandse cohort (87 patiënten, 199 laesies) als Blussé van Oud-Alblas (Ned Tijdschr Geneeskd 2008, opgenomen): lokaal falen 47,2%, risicofactoren lesiegrootte en centrale ligging; de latere publicatie is completer'),
 (None, '17058725', 'gezien_archief', 'eerste tegen nieuwere generatie RFA-naalden (52 patiënten): margerecidief 17,4% tegen 5,2%; historische techniekvraag; verbetering over de tijd staat op de pagina (CVIR 2022, 10 jaar)'),
 ('10.1245/s10434-006-9312-5', '17195903', 'gezien_archief', 'prospectief niet-gerandomiseerd, lokale ablatie (45) tegen chemotherapie (39) bij irresectabele CRLM: 5-jaars OS 27% tegen 15% (p=0,252), meer QALY; voorloper van CLOCC (JNCI 2017) op de pagina, die dit gerandomiseerd beantwoordt'),
 (None, '16734270', 'afgewezen', 'zwak bewijs: ongecorrigeerde vergelijking van resectie, microwave-coagulatie en de combinatie (166 patiënten, Japans), geen correctie voor selectie'),
 ('10.1080/02841860500438029', '16464799', 'gezien_archief', 'fase II percutane laserablatie (44 patiënten): complete ablatie 61%, geen majeure complicaties; laserablatie is geen huidige techniek bij CRLM'),
 ('10.1245/aso.2006.03.094', '16372158', 'afgewezen', 'buiten kaart: FOLFOXIRI-conversie naar resectie; RFA alleen aanvullend bij 7 patiënten'),
 ('10.1055/s-2006-927141', '17136648', 'afgewezen', 'zwak bewijs: 35 patiënten, gemengd HCC en metastasen (29 CRC-laesies), volumetrische necrose-tumorratio; het margeprincipe staat sterker op de pagina (meta-analyse 21 studies, COVER-ALL, Delphi 2026); geldt ook voor hcc-ablatie'),
 ('10.1016/s0399-8320(06)73128-1', '16514394', 'afgewezen', 'zwak bewijs: 51 patiënten met gemengde levertumoren, slechts 14 met CRLM'),
 ('10.1016/j.ejso.2005.07.010', '16126363', 'gezien_archief', 'cryo tegen RFA bij irresectabele CRLM (58 patiënten, niet gerandomiseerd; screening rct onjuist): complicaties 30% tegen 11% (p=0,052), FDG-PET voorspelde lokaal falen; cryo is geen huidige techniek bij CRLM, historisch'),
 ('10.1053/j.seminoncol.2005.06.011', '16399446', 'afgewezen', 'overzichtsartikel over eigen cohort (418 patiënten), geen getallen in abstract; primaire studie is Abdalla (Ann Surg 2004), niveau B'),
 (None, '16315881', 'afgewezen', 'zwak bewijs: 16 patiënten met metastasen (11 colorectaal) naast HCC; geldt ook voor hcc-ablatie'),
 ('10.1002/jso.20237', '15786433', 'gezien_archief', 'resectie plus intraoperatieve RFA bij technisch irresectabele meervoudige CRLM (63 patiënten): lokaal recidief na RFA 7,1% tegen 7,2% na wigresectie, 2-jaars OS 67%; resectie plus ablatie staat sterker op de pagina (HPB 2024, Frontiers 2025)'),
 (None, '16315903', 'afgewezen', 'zwak bewijs: 9 patiënten met RFA, 15 met MCT'),
 ('10.1007/s00384-005-0743-4', '15864606', 'afgewezen', 'zwak bewijs: 57 patiënten met gemengde metastasen (38 colorectaal), mediane follow-up 18,1 maanden'),
 ('10.1002/14651858.cd003770.pub2', '15106219', 'afgewezen', 'buiten kaart: Cochrane adjuvante HAI-chemotherapie na resectie; vervangen door de update 10.1002/14651858.cd003770.pub3'),
 ('10.1097/00004424-200411000-00007', '15486530', 'afgewezen', 'narratieve review (techniek en indicaties RFA); screening rct onjuist; de genoemde multicenterserie (423 patiënten) is geen eigen analyse'),
 ('10.2165/00126839-200405050-00007', '15357630', 'afgewezen', 'buiten IR: geneesmiddelprofiel rubitecan; screening rct onjuist'),
 ('10.1007/s10151-004-0109-x', '15655640', 'afgewezen', 'buiten kaart: Chinese multicenterreeks leverresectie, 21 patiënten met ablatie zonder correctie'),
 ('10.1016/j.amjsurg.2004.08.042', '15619489', 'afgewezen', 'buiten kaart: morbiditeit van adjuvante HAI-pomp na resectie of RFA'),
 ('10.1097/01.sle.0000136678.39377.86', '15472544', 'afgewezen', 'zwak bewijs: 16 patiënten met laparoscopische RFA plus colorectale ingreep'),
 (None, '15149151', 'afgewezen', 'buiten kaart: diagnostiek (SPIO-MRI) voor selectie tot leverresectie'),
 ('10.1007/s00330-004-2416-z', '15599547', 'gezien_archief', 'UCL-reeks RFA (167 patiënten): 5-jaarsoverleving 26% na eerste ablatie bij hooguit 5 metastasen tot 5 cm, majeure complicaties 4%; historisch, de 10-jaarsanalyse (CVIR 2022) en COLLISION op de pagina zijn actueler'),
 ('10.1002/bjs.4264', '14515293', 'gezien_archief', 'solitaire CRLM, RFA 25 tegen resectie 20, ongecorrigeerd (screening rct onjuist): 3-jaarsoverleving 52,6% tegen 55,4%; te klein, COLLISION beantwoordt dit gerandomiseerd'),
]
# Niet vastgelegd: 10.1097/01.rvi.0000151141.09597.5f (Jaskolka, JVIR 2005, naaldkanaalmetastasen na RFA) heeft
# hcc-ablatie als eerste kaart (153 van 200 patiënten HCC); die kaart beoordeelt het item.


def titels_ophalen():
    t = {}
    for x in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        t.setdefault('pmid:' + str(x.get('pmid')), re.sub(r'^\[(.*)\]$', r'\1', x['titel'].rstrip('.')))
    return t


def main():
    titels = titels_ophalen()
    ontbreekt = [b[1] for b in BESLUITEN if 'pmid:' + b[1] not in titels]
    if ontbreekt:
        sys.exit(f'TITEL NIET GEVONDEN: {ontbreekt}')
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []
    for p in PUBS:
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        bestaand_t = {r[0].lower().rstrip('.') for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        key = norm(p['url'])
        if key not in bestaand and p['titel'].lower() not in bestaand_t:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            for taal in ('nl', 'en'):
                c[taal]['latest'].append([p['titel'], venue, p['url'], p[taal], p['sk'], p['auteur'], p['score']])
            wijz.append(f"pub {p['pmid']}")
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)
    d['bijgewerkt'] = DATUM
    with open('content.json', 'w') as f:
        json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')
    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = aangevuld = 0
    for doi, pmid in PMID_AANVULLEN:
        for x in g:
            if (x.get('doi') or '').lower() == doi.lower() and not x.get('pmid'):
                x['pmid'] = pmid
                aangevuld += 1
    for doi, pmid, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or pmid in al_pmid:
            continue
        e = {}
        if doi:
            e['doi'] = doi
        e.update({'pmid': pmid, 'titel': titels['pmid:' + pmid], 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e)
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)
    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')
    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'pmid aangevuld:', aangevuld)


if __name__ == '__main__':
    main()
