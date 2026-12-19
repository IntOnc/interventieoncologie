#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart bc-cryo, run 3 werker 3. Herhaalbaar: items die al in gezien.json staan worden overgeslagen.
# Beoordeeld: alle 24 resterende open niveau-A-items van bc-cryo (2004 tot 1996). Abstracts uit data/archief/screening/JJJJ.json;
# geen volledige teksten beschikbaar in data/archief/volledig/. Geen enkel item gaat over cryoablatie van mammacarcinoom:
# de automatische screening koppelde ze aan de kaart op het woord "ablation" (ovariele ablatie, myeloablatieve chemotherapie)
# of op cryoablatie van benigne borstlaesies. Geen opnames, geen tekstwijzigingen, content.json blijft ongemoeid.
# Populatie: alle core/latest-publicaties op bc-cryo hebben al een handmatige vastlegging (geen bron auto meer).
import json, sys

DATUM = '2026-12-19'
KAART = 'bc-cryo'
AF = 'afgewezen'

BESLUITEN = {
    '10.1002/cncr.20481': (AF, 'buiten IR: ovariele ablatie met bekkenradiotherapie (E3193, 22 patienten)'),
    '10.1200/jco.2004.08.148': (AF, 'buiten IR: botdichtheid na ovariele suppressie met goserelin (ZIPP)'),
    '10.1016/s1521-690x(03)00046-0': (AF, 'buiten IR: narratieve review adjuvante endocriene therapie'),
    '10.1016/j.breast.2004.04.008': (AF, 'geen oncologie: cryoablatie benigne borsttumoren (12 centra, 124 laesies, 12 maanden); geen kaart voor benigne borstlaesies'),
    '10.1016/j.jamcollsurg.2004.02.014': (AF, 'geen oncologie: cryoablatie fibroadenomen (57 patienten, 12 maanden); waarschijnlijk zelfde Visica-cohort (start juni 2000) als 10.1016/j.amjsurg.2004.06.025'),
    '10.1016/j.amjsurg.2004.06.025': (AF, 'geen oncologie: cryoablatie benigne borstlaesies (63 patienten, 12 maanden); waarschijnlijk zelfde Visica-cohort als 10.1016/j.jamcollsurg.2004.02.014'),
    '10.1016/s0960-9776(03)00158-9': (AF, 'buiten IR: adjuvante endocriene therapie bij jonge patienten (review)'),
    '10.1023/a:1024911625339': (AF, 'buiten IR: ovariele suppressie met leuprorelin tegen CMF (HER-2-expressie)'),
    '10.1200/jco.2002.08.169': (AF, 'buiten IR: chirurgische ovariectomie plus tamoxifen'),
    '10.3816/cbc.2002.n.029': (AF, 'buiten IR: ovariele suppressie bij premenopauzale patienten (review)'),
    '10.1054/brst.1999.0155': (AF, 'buiten IR: laparoscopische ovariectomie'),
    '10.1016/s0093-7754(01)90126-5': (AF, 'buiten IR: ovariele ablatie als adjuvante therapie (review)'),
    '10.1111/j.1749-6632.2001.tb04006.x': (AF, 'buiten IR: preventie met selectieve oestrogeenreceptormodulatoren'),
    '10.1634/theoncologist.6-4-376': (AF, 'buiten IR: verslag St. Gallen-conferentie adjuvante therapie'),
    '10.1002/14651858.cd000485': (AF, 'buiten IR: Cochrane-review ovariele ablatie'),
    '10.1016/s0140-6736(00)02292-3': (AF, 'buiten IR: chemotherapie bij jonge vrouwen met ER-positief mammacarcinoom'),
    '10.1053/bbmt.1999.v5.pm10371360': (AF, 'buiten IR: myeloablatieve chemotherapie met stamceltransplantatie'),
    '10.1023/a:1008282806910': (AF, 'buiten IR: kwaliteit van leven CMF tegen goserelin (ZEBRA)'),
    '10.1007/978-3-642-45769-2_27': (AF, 'buiten IR: GnRH-analogen en ovariele ablatie (review)'),
    '10.1038/bjc.1998.754': (AF, 'buiten IR: LHRH-analogen adjuvant (review)'),
    '10.1016/s0305-7372(98)90068-8': (AF, 'buiten IR: chemo-endocriene adjuvante therapie (review)'),
    '10.1038/bjc.1997.281': (AF, 'buiten IR: audit volume en kwaliteit borstkankerzorg'),
    '10.1016/s0140-6736(96)05023-4': (AF, 'buiten IR: overzicht gerandomiseerde trials ovariele ablatie (EBCTCG); op titel, geen abstract nodig'),
    '10.1016/s0748-7983(96)92911-x': (AF, 'buiten IR: laparoscopische ovariectomie'),
}


def main():
    info = {}
    for it in json.load(open('data/archief/overzicht.json'))['kaarten'][KAART]['kandidaten']:
        k = (it.get('doi') or '').lower()
        if k in BESLUITEN:
            info.setdefault(k, it)
    ontbreekt = [k for k in BESLUITEN if k not in info]
    if ontbreekt:
        sys.exit(f'NIET IN OVERZICHT: {ontbreekt}')

    for _, reden in BESLUITEN.values():
        if '\u2013' in reden or '\u2014' in reden or '  ' in reden:
            sys.exit('DASH OF DUBBELE SPATIE: ' + reden)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    alp = {str(x.get('pmid')) for x in g if x.get('pmid')}
    n = 0
    for doi, (besluit, reden) in BESLUITEN.items():
        it = info[doi]
        if doi in al or (it.get('pmid') and str(it['pmid']) in alp):
            continue
        kaart = None if reden.startswith(('buiten IR', 'geen kaart', 'geen oncologie', 'diermodel')) else KAART
        rec = {'doi': doi, 'titel': it['titel'], 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        g.append(rec)
        n += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', n)


if __name__ == '__main__':
    main()
