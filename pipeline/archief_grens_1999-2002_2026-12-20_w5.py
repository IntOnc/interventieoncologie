#!/usr/bin/env python3
# Archiefronde 2026-12-20, werker 5: 60 grensgevallen uit data/archief/grens.json met publicatiejaar 1999 tot en met
# 2002, groep "sterke opzet maar geen kaart op regels", nieuwste jaar eerst (alle 26 open items uit 2002 en de eerste
# 34 open items uit 2001, bestandsvolgorde), na aftrek van pipeline/gezien.json.
# Geen opnames en geen tekstwijzigingen: geen van de items verandert of versterkt het bewijsbeeld op een kaart.
# Herhaalbaar: items die al in gezien.json staan (doi of pmid) worden overgeslagen.
# Getallen in de redenen komen letterlijk uit het abstract in data/archief/grens.json.
import json, sys

DATUM = '2026-12-20'

RJ = 'geen kaart: radiojodium bij schildkliercarcinoom (buiten IR)'
CRLM = 'geen kaart: TACE bij colorectale levermetastasen'
WACHT = 'geen abstract in grens.json of screening; opnieuw beoordelen zodra het abstract er is'
OUD = 'techniek niet meer gangbaar'
# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 # 2002
 'pmid:12174922': ('12174922', None, 'afgewezen', 'geen kaart: adjuvante hormonale therapie bij mammacarcinoom (RCT CMF tegen leuproreline; "ablation" is ovariele suppressie, geen IR)'),
 '10.3816/ccc.2002.n.022': ('12482334', None, 'afgewezen', CRLM + ' (gerandomiseerde fase 2 in tweede lijn, 50 patienten: bland embolisatie tegen chemo-embolisatie, partiele respons 15,4% tegen 20,8%; crc-tare gaat over radio-embolisatie)'),
 'pmid:12560620': ('12560620', 'biopsie', 'afgewezen', 'zwak bewijs: beschrijvende serie CT-geleide transthoracale punctie bij 20 patienten met kleine longtumoren; de pagina heeft grotere series en meta-analyses'),
 '10.1046/j.1524-4741.2002.08604.x': ('12390357', None, 'afgewezen', 'geen kaart: voorspellers van okselkliermetastasen bij T1-mammacarcinoom (pathologie, geen IR)'),
 '10.1159/000059570': ('12065870', 'hcc-tace', 'afgewezen', 'zwak bewijs: eenarmige fase 2 TAE met SMANCS en lipiodol (50 patienten), alleen respons en ongecontroleerde overleving; middel niet gangbaar, de pagina steunt op RCT\'s en meta-analyses'),
 '10.1007/s00259-002-0781-x': ('12029550', None, 'afgewezen', RJ + ' (diagnostische scintigrafie en thyreoglobuline)'),
 '10.1210/jc.2001-011918': ('12213846', None, 'afgewezen', RJ + ' (restablatie na rhTSH of onttrekking)'),
 '10.1089/105072502320288438': ('12193302', None, 'afgewezen', RJ + ' (follow-up met thyreoglobuline na rhTSH)'),
 'pmid:12452025': ('12452025', None, 'afgewezen', CRLM + ' (arteriele infusie plus chemo-embolisatie, eenarmig, 26 patienten)'),
 '10.1007/s005350200050': ('12051535', 'hcc-tace', 'afgewezen', 'beeldvorming: CO2-angio-echografie als voorspeller van het effect van TAE bij tumortrombus (41 patienten); geen behandelvergelijking, portatrombus valt buiten de indicatie van de pagina'),
 'pmid:12474771': ('12474771', None, 'afgewezen', 'geen kaart: preoperatieve en palliatieve nierarterie-embolisatie bij niercelcarcinoom (29 patienten, beschrijvend)'),
 'pmid:11865632': ('11865632', 'hcc-tace', 'afgewezen', 'zwak bewijs: eenarmige serie SMANCS-TAE (40 patienten), lipiodolstapeling als maat; middel niet gangbaar'),
 '10.1002/cncr.10853': ('12237924', 'long-ablatie', 'afgewezen', 'buiten IR: eenarmige hypofractioneerde radiotherapie bij inoperabel stadium I NSCLC (22 patienten), geen vergelijking met ablatie'),
 '10.1038/sj.bjc.6600042': ('11870505', None, 'afgewezen', 'geen kaart: neoadjuvante intra-arteriele chemo-embolisatie bij mond- en orofarynxcarcinoom (30 patienten tegen een controlegroep van 30 met cisplatine-oplossing, alleen respons en toxiciteit)'),
 'pmid:12101575': ('12101575', None, 'afgewezen', CRLM + ' (gecombineerde arteriele en portale olie-chemo-embolisatie, eenarmig, 45 patienten)'),
 '10.1007/s104-002-8024-9': ('11974458', None, 'afgewezen', 'geen kaart: endoscopische behandeling van complicaties na gastro-intestinale chirurgie (overzicht, buiten IR)'),
 'pmid:12044059': ('12044059', None, 'afgewezen', CRLM + ' (fase 2 na falen van 5-FU, 11 patienten, geen objectieve respons, gestopt na de eerste fase)'),
 '10.1007/s00464-001-9205-4': ('12072996', None, 'afgewezen', 'geen kaart: laparoscopische leverresectie (chirurgie, buiten IR)'),
 '10.1016/s1051-0443(07)61990-3': ('12171984', None, 'afgewezen', 'geen kaart: percutane transhepatische portografie met IVUS voor stadiering van vaatingroei (diagnostiek, 15 patienten)'),
 '10.1007/bf02574517': ('12464591', None, 'afgewezen', 'geen kaart: intraoperatieve echografie bij borstsparende chirurgie (buiten IR)'),
 '10.1007/s002340100660': ('11942505', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van meningeoom (MRI-veranderingen)'),
 '10.1148/radiol.2251011357': ('12355006', None, 'afgewezen', 'geen oncologie: PCR op tuberculose in transthoracale punctaten'),
 '10.1046/j.1365-2265.2002.t01-1-01545.x': ('12072044', None, 'afgewezen', RJ + ' (testisdosis en vruchtbaarheid)'),
 '10.1054/brst.2002.0464': ('14965717', None, 'afgewezen', 'geen kaart: beeldgeleide percutane excisie van kleine borsttumoren (ABBI)'),
 '10.1002/hed.10020': ('11891957', None, 'afgewezen', 'geen kaart: pathologie van halskliermetastasen bij hoofd-halscarcinoom (buiten IR)'),
 '10.1016/s1074-3804(05)60130-2': ('11960046', None, 'afgewezen', 'geen oncologie: thermische endometriumablatie bij benigne bloedingsklachten'),
 # 2001
 'pmid:12182036': ('12182036', None, 'afgewezen', RJ + ' (vroege evaluatie van radiojodiumtherapie)'),
 '10.1054/bjoc.2000.1716': ('11286466', 'hcc-tace', 'afgewezen', 'buiten IR: RCT pravastatine na TAE bij gevorderd HCC (83 gerandomiseerd); TAE in beide armen, de vraag is systemische therapie'),
 'pmid:11810777': ('11810777', None, 'afgewezen', 'geen kaart: adjuvante endocriene therapie bij mammacarcinoom (buiten IR)'),
 '10.1080/003655201750153494': ('11346212', 'hcc-tace', 'afgewezen', 'surrogaateindpunt: galblaasfunctie op scintigrafie na TAE (40 patienten), geen klinische uitkomst'),
 '10.1055/s-2001-16567': ('11518994', 'crc-ablatie', 'gezien_archief', 'zelfde Frankfurtse LITT-cohort als Vogl et al., Abdom Imaging 2001 (705 patienten), hier 600 patienten met gemengde levertumoren; laserablatie is geen huidige techniek, de pagina laat met COLLISION en vergelijkende studies sterker bewijs voor thermische ablatie zien'),
 '10.1067/mge.2001.118947': ('11677469', None, 'afgewezen', 'geen kaart: palliatie van dysfagie bij oesofaguscarcinoom (endoscopische thermische ablatie tegen stent)'),
 '10.1080/02656730110039449': (None, None, 'wacht_op_index', WACHT + ' (zelfde titel als 10.1080/02656730121338: regionale hyperthermie bij wekedelensarcoom, vrijwel zeker geen kaart)'),
 '10.1080/02656730121338': (None, None, 'afgewezen', 'geen kaart: regionale hyperthermie met preoperatieve radiotherapie bij wekedelensarcoom (fase 2, 35 patienten)'),
 'pmid:12182032': ('12182032', None, 'afgewezen', 'geen kaart: radiogeleide schildklierchirurgie (buiten IR)'),
 '10.1053/jhep.2001.27950': ('11584366', 'hcc-ablatie', 'gezien_archief', 'niet-gecorrigeerde vergelijking ethanolinjectie (39) tegen resectie (58) bij HCC kleiner dan 3 cm: 5-jaarsoverleving 59,0% tegen 61,5% (P =.96), met duidelijke verschillen in tumorlast en leverfunctie; ethanolinjectie is geen thermale ablatie, de pagina heeft RCT\'s en gecorrigeerde vergelijkingen ablatie tegen resectie'),
 'pmid:11265400': ('11265400', None, 'afgewezen', 'geen kaart: hyperthermie met chemoradiotherapie bij hoofd-halscarcinoom'),
 '10.1053/ejvs.2001.1319': ('11352522', None, 'afgewezen', 'geen kaart: vena-cava-inferiorfilter (trombo-embolie; kanker alleen als subgroep)'),
 '10.1007/s002610000197': ('11441548', 'crc-ablatie', 'gezien_archief', 'prospectieve eenarmige LITT-serie (705 patienten, gemengde levermetastasen, 1993 tot 2000): lokale tumorcontrole 97,9% na 6 maanden, 5-jaarsoverleving 30% bij colorectale metastasen; ' + OUD + ', zelfde soort serie al als gezien_archief vastgelegd, de pagina laat met COLLISION en vergelijkende studies sterker bewijs zien'),
 '10.1177/000331970105200505': ('11386383', None, 'afgewezen', 'geen kaart: percutane ballonpericardiotomie bij maligne pericardvocht (10 patienten); de drainagepagina gaat over pleura en ascites'),
 '10.1016/s0090-4295(01)01086-x': ('11445470', None, 'afgewezen', 'geen kaart: RF-coagulatie bij laparoscopische partiele nefrectomie (chirurgische techniek, 10 patienten)'),
 'pmid:11517781': ('11517781', None, 'wacht_op_index', WACHT + ' (preoperatieve chemo-embolisatie bij levertumoren)'),
 '10.1007/s002590000443': ('11303890', None, 'afgewezen', RJ + ' (hoge therapeutische doses bij detecteerbaar thyreoglobuline)'),
 '10.1053/ejso.2001.1193': ('11669594', None, 'afgewezen', CRLM + ' (intra-arteriele 5-FU met GM-CSF plus chemo-embolisatie, twee opeenvolgende eenarmige studies, 103 patienten)'),
 '10.1007/s00270-001-0070-2': ('11907744', 'hcc-tace', 'afgewezen', 'beeldvorming: mechanisme van lipiodolstapeling naast HCC na TAE (56 patienten), geen klinische uitkomst'),
 '10.3171/foc.2001.10.5.6': ('16724828', None, 'afgewezen', 'geen kaart: orbitale meningeomen (neurochirurgisch overzicht)'),
 '10.1097/00003072-200101000-00002': ('11139058', None, 'afgewezen', RJ + ' (jodium-123 tegen jodium-131 scintigrafie, 14 patienten)'),
 '10.2214/ajr.176.5.1761199': ('11312181', 'hcc-tace', 'afgewezen', 'beeldvorming: contrastecho na TAE (29 patienten, 39 laesies), geen behandeluitkomst'),
 '10.1097/00000421-200106000-00007': ('11404494', None, 'afgewezen', 'geen kaart: intra-arteriele cisplatine met percutane bekkenperfusie bij cervixcarcinoom (pilot, 20 patienten)'),
 '10.1007/s002700000389': ('11443405', None, 'afgewezen', 'geen kaart: angio-CT tijdens intra-arteriele therapie van gemengde levertumoren (techniekstudie, 38 patienten)'),
 '10.1200/jco.2001.19.9.2404': ('11331319', None, 'afgewezen', 'geen kaart: hepatische arteriele infusie bij colorectale levermetastasen (fase 2, 43 patienten); haic-hcc gaat over HCC'),
 '10.1007/s00261-001-0007-x': ('11503090', None, 'afgewezen', 'geen oncologie: TAE bij symptomatisch caverneus leverhemangioom (8 patienten)'),
 '10.1002/1097-0142(20010101)91:1<74::aid-cncr10>3.0.co;2-6': ('11148562', None, 'afgewezen', 'geen kaart: intra-arteriele cisplatine met TAE bij lokaal gevorderd cervixcarcinoom (fase I/II)'),
 '10.1016/s0168-8278(01)00083-6': ('11580145', 'hcc-ablatie', 'afgewezen', 'beeldvorming: power-Doppler als voorspeller van lokaal recidief na ethanolinjectie (199 patienten); geen behandelvergelijking en ethanolinjectie is geen huidige techniek'),
 'pmid:12067139': ('12067139', None, 'afgewezen', 'geen kaart: intra-arteriele cisplatine met TAE bij lokaal gevorderd cervixcarcinoom (waarschijnlijk zelfde cohort als Cancer 2001, 10.1002/1097-0142(20010101)91:1<74::aid-cncr10>3.0.co;2-6)'),
 '10.1016/s0093-7754(01)90125-3': ('11498825', None, 'afgewezen', 'geen kaart: adjuvante endocriene therapie bij mammacarcinoom (overzicht, buiten IR)'),
 '10.1097/00000658-200112000-00012': ('11729387', None, 'afgewezen', 'geen kaart: FDG-PET bij radiojodium-negatief recidief schildkliercarcinoom (diagnostiek, buiten IR)'),
 '10.1007/s002680020390': ('11343199', 'hcc-tace', 'afgewezen', 'zwak bewijs: niet-gerandomiseerde vergelijking TAE plus percutane chemotherapie-injectie tegen TAE alleen (17 tegen 24), zonder correctie; techniek niet gangbaar'),
 'pmid:11780551': ('11780551', 'hcc-tace', 'afgewezen', 'surrogaateindpunt: leverfunctiescintigrafie na TAE (26 patienten), geen klinische uitkomst'),
 'pmid:11791376': ('11791376', 'hcc-tace', 'afgewezen', 'narratief overzicht (Japans) van IR bij HCC zonder eigen gegevens; de RCT\'s waarnaar het verwijst staan op de pagina (onder meer Llovet et al., Lancet 2002)'),
}


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


def sleutel(it):
    if it.get('doi'):
        return it['doi'].lower()
    if it.get('pmid'):
        return 'pmid:' + str(it['pmid'])
    return None


def main():
    titels = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        k = sleutel(it)
        if k in BESLUITEN:
            titels.setdefault(k, it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = overgeslagen = 0
    for k, (pmid, kaart, besluit, reden) in BESLUITEN.items():
        doi = None if k.startswith('pmid:') else k
        if (doi and doi in al_doi) or (pmid and pmid in al_pmid):
            overgeslagen += 1
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        if pmid:
            rec['pmid'] = pmid
        rec.update({'titel': titels[k].rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
