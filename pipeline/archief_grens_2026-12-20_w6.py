#!/usr/bin/env python3
# Archiefronde 2026-12-20, werker 6: 60 grensgevallen uit data/archief/grens.json, groep
# "sterke opzet maar geen kaart op regels", nieuwste jaar eerst: de 3 open items uit 2009 en de eerste 57
# open items uit 2008 (bestandsvolgorde), na aftrek van pipeline/gezien.json.
# Geen opnames en geen tekstwijzigingen: geen van de items verandert of versterkt het bewijsbeeld op een kaart.
# Herhaalbaar: items die al in gezien.json staan (doi of pmid) worden overgeslagen.
# Getallen in de redenen komen letterlijk uit het abstract in data/archief/grens.json.
import json, sys

DATUM = '2026-12-20'

RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
RT = 'buiten IR: radiotherapie'
SK = 'buiten IR: beeldvorming of beleid bij schildkliercarcinoom'
WACHT = 'geen abstract in grens.json of screening; opnieuw beoordelen zodra het abstract er is'
# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 # 2009
 '10.4103/0973-1482.57119': ('19841555', None, 'afgewezen', 'buiten IR: narratief overzicht leverchirurgie (screening noemde het een RCT)'),
 '10.1016/j.bmc.2008.11.067': ('19095454', None, 'afgewezen', 'geen oncologie: TACE staat hier voor TNF-alpha converting enzyme (remmers bij reumatoide artritis)'),
 'pmid:20141066': ('20141066', None, 'afgewezen', 'buiten IR: chirurgische serie fibrolamellair carcinoom (7 patienten)'),
 # 2008
 '10.1371/journal.pone.0001885': ('18382668', None, 'afgewezen', RJ + ' (lage tegen hoge activiteit, RCT)'),
 '10.1016/j.clon.2008.03.010': ('18474322', 'thyroid-ablatie', 'wacht_op_index', WACHT + ' (HiLo-protocol over radiojodium, vrijwel zeker buiten IR)'),
 '10.1007/s00508-008-1086-2': ('19083165', 'hcc-ablatie', 'gezien_archief', 'RCT ethanolinstillatie plus octreotide tegen octreotide alleen bij inoperabel HCC (61 patienten, tumoren kleiner dan 5 cm of 5-8 cm): geen verschil in overleving (P = 0.9) of lokale controle; octreotide is geen standaardbehandeling en ethanolinjectie geen thermale ablatie; de netwerkmeta-analyse op de pagina laat ethanolinjectie tegen RFA beter zien'),
 'pmid:19253734': ('19253734', None, 'afgewezen', RJ + ' (effectieve halfwaardetijd na uitwendige bestraling)'),
 '10.1016/j.ecl.2008.02.007': ('18502337', None, 'afgewezen', RJ + ' (systematische review restablatie)'),
 '10.3950/jibiinkoka.111.96': ('18411769', None, 'afgewezen', 'geen kaart: preoperatieve embolisatie van glomus caroticum-tumoren (6 patienten, benigne)'),
 '10.1148/radiol.2483070222': ('18632532', 'hcc-ablatie', 'gezien_archief', 'prospectieve serie RFA tijdens tijdelijke ballonocclusie van lever- of poortader (201 patienten, levermaligniteiten gemengd): bij tumoren tot 35 mm tegen grote vaten gelijke lokale controle als ver van vaten (11% tegen 9% progressie), boven 35 mm geen effect; techniek uit het RFA-tijdperk, de recente perivasculaire gegevens op de pagina (Kim et al., J Vasc Interv Radiol 2025) laten de invloed van ligging beter zien'),
 '10.1007/s00268-007-9361-3': ('18204948', None, 'afgewezen', SK + ' (PET voor heroperatie bij recidief)'),
 '10.1200/jco.2008.16.0705': ('18838710', 'leverperfusie', 'gezien_archief', 'fase I immuno-embolisatie met GM-CSF bij levermetastasen, vooral uveamelanoom (39 patienten), eindpunt dosislimiterende toxiciteit; mediane overleving 14,4 maanden zonder vergelijking; geen leverperfusie, immuno-embolisatie staat als voorbehandeling al op de pagina'),
 '10.1111/j.1365-2036.2008.03702.x': ('19086330', 'hcc-ablatie', 'gezien_archief', 'niet-gerandomiseerde vergelijking azijnzuur- tegen ethanolinjectie bij klein HCC (125 patienten): betere overleving na azijnzuur (P = 0.027) bij gelijke lokale recidieven; chemische ablatie is verlaten, thermale ablatie is de standaard op de pagina'),
 '10.1111/j.1464-410x.2007.07176.x': ('17850367', None, 'afgewezen', 'buiten IR: laparoscopische partiele nefrectomie na RF-coagulatie (chirurgische techniek, 32 tumoren)'),
 '10.1016/j.jpainsymman.2007.04.020': ('18215498', None, 'afgewezen', RT + ' (radiochirurgie bij solitaire wervelmetastase)'),
 '10.1016/j.eururo.2007.11.020': ('18069120', 'rcc-ablatie', 'afgewezen', 'zwak bewijs: fase 1 laparoscopische HIFU van kleine niertumoren (10 nieren), gevolgd door resectie; alleen histologische haalbaarheid, geen percutane ablatie'),
 '10.1053/j.semnuclmed.2007.10.006': ('18243842', None, 'afgewezen', 'geen kaart: intra-arterieel rhenium-188-lipiodol bij inoperabel HCC (IAEA, 185 patienten, eenarmig); radioactief lipiodol valt niet onder TARE met microsferen'),
 '10.1530/eje-08-0062': ('18567668', None, 'afgewezen', RJ + ' (opnamegerelateerde tegen vaste dosis)'),
 '10.1093/jjco/hyn015': ('18375446', None, 'afgewezen', 'geen kaart: intra-arteriele infusiechemotherapie bij gevorderd pancreascarcinoom (fase I, 12 patienten)'),
 '10.1007/s00259-008-0754-9': ('18385999', None, 'afgewezen', RJ + ' (opnameduur en kosten bij rhTSH)'),
 '10.1080/13651820802074449': ('19088923', None, 'afgewezen', 'geen kaart: adjuvant lipiodol-I-131 na resectie of ablatie van HCC (34 patienten, retrospectief, zonder controlegroep; screening noemde het een RCT)'),
 '10.1002/dc.20733': ('18064683', 'biopsie', 'afgewezen', 'zwak bewijs: 25G-cytologische punctie van solide niermassa tegen beeldvorming (31 patienten, 6 niet-diagnostisch); de nierbiopsiegegevens op de pagina (Mjaess et al., Eur Urol 2026) laten dit beter zien'),
 '10.1007/s00280-007-0523-7': ('17541589', 'haic-hcc', 'afgewezen', 'zwak bewijs: fase II intra-arteriele epirubicine-lipiodol bij HCC refractair op TAE (20 patienten), negatief (partiele respons 5%); de auteurs raden het regime af'),
 '10.1007/s10620-007-0148-z': ('18231857', 'crc-tare', 'gezien_archief', 'volumeveranderingen na radio-embolisatie met glasmicrosferen bij levermetastasen (17 bilobaire en 15 unilobaire behandelingen, contralaterale hypertrofie 21,2% na unilobaire behandeling), zonder klinische uitkomst; de prospectieve hypertrofiestudie op de pagina laat dit beter zien'),
 '10.1080/02841860701518041': ('17851868', None, 'afgewezen', 'buiten IR: borstkankerscreening (incidentie voor en na invoering)'),
 '10.1227/01.neu.0000335029.85402.89': ('18728592', None, 'afgewezen', 'geen kaart: CT-geleide trigeminale tractotomie-nucleotomie bij aangezichtspijn (65 patienten, waarvan 13 met kankerpijn)'),
 '10.1007/s00464-008-9751-0': ('18247089', 'hcc-ablatie', 'afgewezen', 'zwak bewijs: laparoscopische RFA met selectieve vaatocclusie bij HCC (37 patienten, eenarmig, gemiddelde follow-up 11,8 maanden)'),
 '10.1007/s00330-008-1056-0': ('18553086', None, 'afgewezen', 'geen kaart: transpulmonale chemo-embolisatie van niet-resectabele longmetastasen (52 patienten, eenarmig)'),
 '10.1016/j.ijrobp.2008.08.001': ('18954709', None, 'afgewezen', RT + ' (SBRT bij centraal gelegen NSCLC, 27 patienten)'),
 'pmid:19260480': ('19260480', None, 'afgewezen', 'geen kaart: DEBIRI-chemo-embolisatie bij colorectale levermetastasen (20 patienten, ondersteunende behandeling bij bijwerkingen)'),
 '10.1002/cncr.23573': ('18553366', None, 'afgewezen', 'buiten IR: fotodynamische therapie bij Barrett-oesofagus (biomarkers)'),
 '10.1111/j.1572-0241.2008.02083.x': ('18785950', None, 'afgewezen', 'buiten IR: endoscopische resectie van vroeg Barrett-carcinoom'),
 '10.1088/0031-9155/53/21/011': ('18843168', None, 'afgewezen', 'buiten IR: beeldfusie helium-3-MRI en CT van de long (9 patienten)'),
 '10.1097/sla.0b013e3181907fd9': ('19092344', None, 'afgewezen', 'buiten IR: tweestaps hepatectomie bij colorectale levermetastasen (chirurgische strategie; vena porta-embolisatie alleen als onderdeel, geen eigen uitkomst)'),
 '10.1111/j.1464-410x.2007.07348.x': ('18070196', None, 'afgewezen', 'buiten IR: transrectale fusiebiopsie van de prostaat (eerste ervaring, techniek)'),
 '10.1530/eje-07-0903': ('18426827', None, 'afgewezen', SK + ' (FDG-PET na operatie)'),
 '10.1016/j.ijrobp.2007.07.2352': ('18029110', None, 'afgewezen', RT + ' (cone-beam CT bij stereotactische longbestraling)'),
 '10.1016/s1470-2045(08)70107-4': ('18495536', None, 'afgewezen', 'geen kaart: beeldgeleide intratumorale injectie van oncolytisch virus JX-594 bij levertumoren (fase I, 14 patienten)'),
 '10.1593/neo.08582': ('18714395', None, 'afgewezen', 'buiten IR: biomarkers bij hormonale therapie van prostaatcarcinoom'),
 '10.1227/01.neu.0000335007.07381.df': ('18728600', None, 'afgewezen', 'geen kaart: MR-geleide laserablatie van hersenmetastasen (pilot, neurochirurgisch)'),
 '10.1007/s00380-007-1020-y': ('18389330', None, 'afgewezen', 'geen oncologie: coronaire stents bij instabiele angina pectoris'),
 '10.1159/000144058': ('18758217', 'prostaat-ablatie', 'afgewezen', 'verkeerde interventie: primaire cryotherapie van de hele prostaat, niet focaal (44 patienten, eenarmig, PSA-eindpunt)'),
 '10.1016/j.jvir.2007.12.069': (None, 'crc-tare', 'wacht_op_index', WACHT + ' (congresabstract fase I/II oncolytisch herpesvirus, vermoedelijk geen kaart)'),
 '10.1007/s00270-007-9236-x': ('18071790', 'hcc-tace', 'afgewezen', 'geen klinische uitkomst: CT-anatomie van de rechter arteria phrenica inferior bij HCC (200 patienten), embolisatie bij 7'),
 '10.1007/s00330-008-0887-z': ('18309493', None, 'afgewezen', 'geen kaart: herhaalde TACE van levermetastasen van niercelcarcinoom (22 patienten, eenarmig)'),
 '10.1016/j.jvir.2008.02.020': ('18503907', None, 'afgewezen', 'geen kaart: ballondilatatie of stent bij maligne obstructie van de gastro-oesofageale overgang (86 patienten)'),
 '10.1080/02656730801929915': (None, None, 'afgewezen', 'geen kaart: regionale hyperthermie van het abdomen met chemotherapie bij peritonitis carcinomatosa (fase I/II, 45 patienten)'),
 '10.1016/j.ijrobp.2007.11.046': ('18234445', None, 'afgewezen', RT + ' (hoge dosis in een fractie bij wervelmetastasen)'),
 'pmid:18630475': ('18630475', None, 'afgewezen', 'buiten IR: echografische diagnostiek van prostaatcarcinoom (RULES)'),
 'pmid:19174947': ('19174947', 'ire-pancreas', 'afgewezen', 'zwak bewijs: peroperatieve RFA van pancreastumoren (5 patienten)'),
 '10.1001/archsurg.143.4.396': ('18427028', None, 'afgewezen', 'buiten IR: leverresectie met bipolair RF-apparaat (chirurgische techniek)'),
 '10.1016/j.urology.2008.10.004': ('19095124', None, 'afgewezen', 'buiten IR: narratief overzicht selectie voor focale therapie van prostaatcarcinoom (biopsiestrategie), geen eigen gegevens'),
 'pmid:18380164': ('18380164', None, 'afgewezen', 'buiten IR: RF-geassisteerde leverresectie (chirurgische techniek)'),
 '10.1210/jc.2007-2357': ('18463349', None, 'afgewezen', SK + ' (positief thyreoglobuline, negatieve jodiumscan; overzicht)'),
 '10.1097/med.0b013e32830eb89a': ('18769216', 'thyroid-ablatie', 'afgewezen', 'narratief overzicht laserablatie, vooral benigne schildkliernodi; maligne alleen palliatief; screening noemde het een RCT'),
 '10.3171/jns/2008/108/4/0649': ('18377241', None, 'afgewezen', 'buiten IR: poliklinische hersentumorchirurgie'),
 '10.1097/cco.0b013e3282f1c595': ('18043250', None, 'afgewezen', 'buiten IR: narratief overzicht neuro-endocriene tumoren'),
 '10.1517/17530059.2.8.925': ('23495866', None, 'afgewezen', 'buiten IR: prognostische factoren bij peniscarcinoom'),
 'pmid:18710628': ('18710628', None, 'afgewezen', RT + ' (overzicht radiotherapeutische ontwikkelingen)'),
 '10.1016/s0210-4806(08)73943-3': ('19013983', None, 'afgewezen', 'geen oncologie: embolisatie van varicocele bij kinderen (dosimetrie)'),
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
