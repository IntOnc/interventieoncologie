#!/usr/bin/env python3
# Archiefronde 2026-12-20, werker 4: 60 grensgevallen uit data/archief/grens.json, publicatiejaar 2003 tot en met
# 2005, groep "sterke opzet maar geen kaart op regels", nieuwste eerst: alle 57 open items uit 2005 en de eerste 3
# open items uit 2004 (bestandsvolgorde), na aftrek van pipeline/gezien.json (doi of pmid).
# Eén opname (Mulier et al., Ann Surg 2005, meta-analyse lokaal recidief na RFA) op crc-ablatie, alleen in latest;
# geen tekstwijzigingen.
# Herhaalbaar: items die al in gezien.json staan worden overgeslagen, een rij die al op de kaart staat wordt niet
# opnieuw toegevoegd.
# Alle getallen komen letterlijk uit de abstracts in data/archief/grens.json.
import json, re, sys

DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


RJ = 'buiten IR: radiojodium bij schildkliercarcinoom'
SK = 'buiten IR: diagnostiek of beleid bij schildkliercarcinoom'
ZWAK = 'zwak bewijs: '

MULIER_DOI = '10.1097/01.sla.0000171032.99149.fe'

PUBS = [
    dict(kaart='crc-ablatie',
         url='https://doi.org/' + MULIER_DOI,
         titel='Local recurrence after hepatic radiofrequency coagulation: multivariate meta-analysis and review of contributing factors',
         tijdschrift='Annals of Surgery', jaar=2005, sk=200501, auteur=None,
         score={'d': 'meta', 'cmp': 0, 't': 'A'},
         nl='<b>Opzet:</b> meta-analyse van 95 onafhankelijke series uit de periode 1990 tot 2004, met ten minste 6 maanden follow-up, samen 5224 met RFA behandelde levertumoren (primaire tumoren en metastasen); univariate en multivariate analyse op het niveau van de series. <b>Resultaten:</b> het lokaal recidief liep in de literatuur uiteen van 2% tot 60%. Univariaat was het lokaal recidief lager bij kleinere tumoren, neuro-endocriene metastasen, niet-subcapsulaire ligging en ligging weg van grote vaten. Ook een chirurgische (open of laparoscopische) benadering, vaatocclusie, algehele anesthesie, een bewuste marge van 1 cm en meer ervaring gingen samen met minder recidief. Multivariaat bleven een kleine tumor (p<0,001) en de chirurgische tegenover de percutane benadering (p<0,001) over. <b>Betekenis:</b> lang de referentie voor de factoren achter lokaal recidief, met een ongunstige uitkomst voor de percutane route. Het gaat wel om gepoolde series uit de vroege RFA-periode, met gemengde tumortypen en zonder correctie voor de selectie van patiënten voor de percutane of chirurgische route. Met de huidige techniek en margecontrole is de lokale controle na percutane ablatie sterk verbeterd (AmCORE, Cardiovasc Intervent Radiol 2022). Geldt ook voor HCC.',
         en='<b>Design:</b> meta-analysis of 95 independent series from 1990 to 2004, with at least 6 months of follow-up, together 5224 liver tumours treated with RFA (primary tumours and metastases); univariate and multivariate analysis at series level. <b>Results:</b> local recurrence in the literature ranged from 2% to 60%. In univariate analysis local recurrence was lower for smaller tumours, neuroendocrine metastases, non-subcapsular location and location away from large vessels. A surgical (open or laparoscopic) approach, vascular occlusion, general anaesthesia, an intentional 1 cm margin and greater experience were also associated with fewer recurrences. In multivariate analysis small tumour size (p<0.001) and a surgical versus percutaneous approach (p<0.001) remained. <b>Meaning:</b> long the reference for the factors behind local recurrence, with an unfavourable result for the percutaneous route. These are pooled series from the early RFA era, with mixed tumour types and without adjustment for the selection of patients for the percutaneous or surgical route. With current technique and margin confirmation, local control after percutaneous ablation has improved considerably (AmCORE, Cardiovasc Intervent Radiol 2022). Also applies to HCC.',
         pop={'geen': True, 'bewijs': ['Ninety-five independent series were included, allowing the analysis of the local recurrence rate of 5224 treated liver tumors.'], 'door': DOOR}),
]

# sleutel (doi, of pmid:NUMMER zonder doi) -> (pmid, kaart, besluit, reden)
BESLUITEN = {
 # 2005
 '10.1097/01.ajp.0000120792.69705.c9': ('15951652', None, 'afgewezen', 'geen oncologie: RF-denervatie van facetgewrichten bij chronische lage rugpijn (kanker was een exclusiecriterium)'),
 '10.1097/00006231-200501000-00002': ('15604941', None, 'afgewezen', SK + ' (omvang van de schildklierresectie bij multifocaal microcarcinoom)'),
 '10.1097/01.rvi.0000179793.69590.1a': ('16319148', None, 'afgewezen', 'geen oncologie: embolisatie van uterusmyomen (twee soorten partikels)'),
 '10.1097/01.sla.0000167925.90380.fe': ('15973099', 'hcc-ablatie', 'gezien_archief', 'RCT percutane ethanolinjectie tegen resectie bij HCC tot 3 cm met 1 of 2 tumoren (76 patienten): geen significant verschil in recidief of overleving; ethanolinjectie is vervangen door thermale ablatie, en de RCT van Chen et al. (Ann Surg 2006) en SURF op de pagina beantwoorden dezelfde vraag met RFA en meer patienten'),
 'pmid:16200036': ('16200036', 'biopsie', 'gezien_archief', 'CT-geleide dunnenaaldaspiratie van longlaesies met cytopatholoog ter plaatse (312 patienten, 321 puncties): diagnostisch materiaal bij 86%, pneumothorax bij 42 patienten, waarvan 21 met drain; eencentrisch; de meta-analyse van complicaties van CT-geleide longbiopsie (Eur Radiol 2017) en de longbiopsiestudie in Radiology 2024 op de pagina laten dit beter zien'),
 '10.1111/j.1365-2036.2005.02404.x': ('15771754', 'hcc-tace', 'gezien_archief', 'niet-gerandomiseerde vergelijking TAE (425) tegen ondersteunende zorg (51) bij irresectabel HCC in vier Taiwanese centra (1991 tot 1995): 5-jaarsoverleving 11,5% tegen 2% (P = 0.0002); selectie bepaalt de behandelkeuze; de gerandomiseerde trial van Llovet et al. (Lancet 2002) op de pagina toont het overlevingsvoordeel beter'),
 '10.1089/end.2005.19.976': ('16253062', None, 'afgewezen', 'buiten IR: laparoscopische nefrectomie met vaatsealer'),
 '10.1210/jc.2005-1651': ('16384850', None, 'afgewezen', RJ + ' (rhTSH tegen schildklierhormoononttrekking, RCT)'),
 'pmid:15719740': ('15719740', 'hcc-tace', 'afgewezen', ZWAK + 'Chinees kruidenmiddel plus HCPT-infusie via de leverarterie tegen TACE bij groot HCC (85 patienten); experimentele arm geen standaardbehandeling, methodologie in het abstract onvoldoende beschreven'),
 '10.1200/jco.2005.06.064': ('15860853', None, 'afgewezen', 'buiten IR: transdermale 4-hydroxytamoxifengel bij borstkanker ("percutaneous" betekent hier via de huid)'),
 '10.1016/j.gassur.2004.11.002': ('15862257', 'hcc-tace', 'afgewezen', ZWAK + 'prognostische factoren na TAE bij irresectabel HCC (98 patienten, eencentrisch, zonder vergelijking)'),
 '10.1007/s00586-003-0664-2': ('15931511', 'vertebroplastiek', 'afgewezen', 'verkeerde populatie: vertebrale augmentatie met bis-GMA-composiet (Cortoss) bij 53 patienten met vooral osteoporotische fracturen, maligniteit niet apart gerapporteerd; tussentijdse resultaten na 1 maand'),
 '10.1097/01.rvi.0000188738.84911.3b': ('16371545', None, 'afgewezen', 'geen kaart: arteriele infusiechemotherapie gevolgd door RFA bij levermetastasen van maagcarcinoom (7 patienten)'),
 MULIER_DOI: ('16041205', 'crc-ablatie', 'opgenomen', 'mijlpaal en belangrijke ongunstige uitkomst: meta-analyse van 95 series (5224 levertumoren, 1990 tot 2004) over factoren voor lokaal recidief na RFA; multivariaat kleine tumor en chirurgische tegenover percutane benadering (beide P < 0.001); vroege RFA-techniek, gemengde tumortypen, geen correctie voor selectie; alleen latest, geen tekstwijziging (de margeregel en AmCORE dekken de huidige stand); geldt ook voor hcc-ablatie; screening noemde de ziekte melanoom en de kaart crc-ire, beide onjuist'),
 '10.1007/s00384-004-0723-0': ('15973545', 'crc-ablatie', 'gezien_archief', 'prospectief vastgelegde, niet gecorrigeerde vergelijking resectie (168) tegen cryotherapie (55, deels met resectie) bij CRLM (1996 tot 2002): 5-jaarsoverleving 23% tegen 26%, meer leverrecidief na cryotherapie; open cryotherapie is verlaten; COLLISION (Lancet Oncol 2025) en de gematchte cohorten op de pagina laten de vergelijking beter zien'),
 '10.1097/00008390-200508000-00011': ('16034309', 'leverperfusie', 'gezien_archief', 'fase II chemo-embolisatie met BCNU bij levermetastasen van uveamelanoom (30 patienten, 24 evalueerbaar): responskans 16,7% (intention to treat), mediane overleving 5,2 maanden; alternatief voor leverperfusie; de meta-analyse van overleving na behandeling van gemetastaseerd uveamelanoom (Melanoma Res 2019) op de pagina dekt dit'),
 '10.18926/amo/31983': ('16049563', None, 'afgewezen', SK + ' (scintigrafie na thyreoidectomie)'),
 '10.1148/radiol.2362041105': ('16055692', None, 'afgewezen', 'geen kaart: HIFU bij gevorderd pancreascarcinoom (8 patienten, haalbaarheid)'),
 'pmid:16227743': ('16227743', 'hcc-tace', 'afgewezen', ZWAK + 'eenarmige materiaalstudie poreuze gelatinepartikels bij TAE van HCC (63 patienten), surrogaat tumornecrose'),
 '10.1007/s00384-005-0782-x': ('15942741', None, 'afgewezen', 'geen kaart: chemo-embolisatie met lipiodol en 5-FU plus systemische chemotherapie bij irresectabele colorectale levermetastasen (40 patienten, eenarmig)'),
 '10.1159/000088992': ('16230863', None, 'afgewezen', 'geen kaart: percutane CT-geleide cervicale cordotomie bij kankerpijn (8 patienten)'),
 '10.5414/cpp43012': ('15704609', None, 'afgewezen', 'geen oncologie: ethanolinjectie van benigne schildkliernodi (auto-antistoffen)'),
 'pmid:15886755': ('15886755', None, 'afgewezen', RJ + ' (genotoxiciteit)'),
 '10.3748/wjg.v11.i8.1091': ('15754387', 'cca-arterieel', 'afgewezen', ZWAK + 'TACE plus gemcitabine bij irresectabel intrahepatisch cholangiocarcinoom (8 patienten)'),
 '10.3748/wjg.v11.i10.1433': ('15770717', 'hcc-tace', 'afgewezen', ZWAK + 'TAE voor levertransplantatie (29 patienten, 19 met TAE), niet gerandomiseerd'),
 '10.1016/s0016-5107(05)00364-0': ('15933687', 'biopsie', 'afgewezen', 'buiten IR: vooral endoscopische (EUS) punctie van de pancreas (843 van 1050), percutane echo- en CT-puncties alleen als kleine subgroep; cytologische uitkomstmaat'),
 '10.1016/j.ejso.2005.04.007': ('16150565', 'ect', 'gezien_archief', 'twee eenarmige fase II-studies elektroporatie met bleomycine bij gevorderd plaveiselcelcarcinoom in hoofd en hals (54 patienten met elektroporatie): respons bij 57% van de tumoren, tegen vrijwel geen respons met bleomycine alleen; slijmvliestumoren vallen buiten de cutane focus van de pagina; EURECA (Eur J Cancer 2016) op de pagina laat hoofd-halsbehandeling met de huidige techniek beter zien'),
 '10.1016/j.transproceed.2005.02.025': ('15866645', 'hcc-ablatie', 'afgewezen', ZWAK + 'histologie na ethanolinjectie bij 27 patienten op de wachtlijst voor transplantatie; ethanolinjectie is geen huidige techniek'),
 '10.1016/j.transproceed.2005.02.024': ('15866652', 'hcc-ablatie', 'afgewezen', 'buiten IR: Doppler-echografie voor responsbeoordeling na ethanolinjectie (beeldvorming, geen behandeluitkomst)'),
 '10.1002/pros.20242': ('16015591', 'prostaat-ablatie', 'afgewezen', ZWAK + 'pilot RF-ablatie bij lokaal recidief van prostaatcarcinoom (11 patienten, PSA-eindpunt)'),
 '10.3748/wjg.v11.i33.5221': ('16127757', 'hcc-tace', 'afgewezen', ZWAK + 'chemotherapieschema met HCPT via TAE en poortaderembolisatie; aantallen en uitkomsten in het abstract onvoldoende beschreven'),
 '10.1016/j.surg.2005.06.030': ('16213893', None, 'afgewezen', 'buiten IR: celbiologie (galzuren en EGFR in darmkankercellen)'),
 '10.1111/j.1440-1827.2005.01891.x': ('16271085', None, 'afgewezen', 'buiten IR: pathologie van scirrheus HCC'),
 'pmid:15995635': ('15995635', None, 'afgewezen', RJ + ' (longmetastasen)'),
 '10.1097/01.mlg.0000165806.99675.a9': ('16094109', None, 'afgewezen', 'buiten IR: somatostatine-analoog bij paragangliomen in hoofd en hals'),
 '10.1002/mc.20139': ('16240454', None, 'afgewezen', 'buiten IR: genexpressie in prostaatepitheel (androgeenablatie)'),
 '10.1097/01.mlg.0000154730.31281.0c': ('15689747', None, 'afgewezen', SK + ' (thyreoglobuline voor radiojodiumablatie)'),
 '10.1007/s00384-005-0781-y': ('15875202', 'crc-ablatie', 'afgewezen', ZWAK + 'bipolaire RFA tijdens laparotomie (6 patienten, 10 metastasen), eerste ervaring'),
 '10.1016/s0002-9440(10)62490-x': ('15920165', None, 'afgewezen', 'buiten IR: interleukine-8 bij prostaatcarcinoom (pathologie)'),
 '10.2165/00003088-200544090-00005': ('16122282', None, 'afgewezen', 'geen kaart: intra-arteriele gemcitabine na embolisatie bij irresectabel pancreascarcinoom (farmacokinetiek, 7 tegen 4 patienten)'),
 '10.1016/j.gassur.2005.07.028': ('16332494', 'crc-ablatie', 'afgewezen', ZWAK + 'fase I microwave-antenne getest in tumoren voor resectie, eindpunt ablatievolume'),
 '10.1016/j.amjsurg.2005.01.017': ('15820448', 'crc-ablatie', 'afgewezen', ZWAK + 'peroperatieve MRI-geleide ablatie van levertumoren, techniek zonder vergelijking'),
 '10.2214/ajr.04.1580': ('16177400', 'hcc-tace', 'afgewezen', 'geen klinische uitkomst: stralingsdosis voor patient en radioloog bij TAE (24 procedures, flat-panel tegen conventioneel)'),
 'pmid:16366376': ('16366376', 'crc-ablatie', 'afgewezen', 'narratief overzicht RFA en cryoablatie van levertumoren, geen eigen getallen'),
 '10.1080/02656730500331967': (None, None, 'afgewezen', 'buiten IR: transrectale hyperthermie naast uitwendige radiotherapie bij prostaatcarcinoom'),
 '10.1148/radiol.2373041104': ('16237132', 'crc-ablatie', 'afgewezen', ZWAK + 'multipolaire RFA van levertumoren (19 tumoren), eerste ervaring, technische uitkomst'),
 '10.1177/030089160509100105': ('15850000', None, 'afgewezen', 'geen kaart: arteriele infusiechemotherapie bij levermetastasen van sarcoom (6 patienten, geen respons)'),
 '10.1002/cncr.21290': ('16047345', None, 'afgewezen', 'buiten IR: prognostische index op cytologie bij gevorderd NSCLC'),
 '10.1016/j.critrevonc.2004.09.006': ('15661566', None, 'afgewezen', 'buiten IR: narratief overzicht peniscarcinoom'),
 '10.1148/radiol.2363041248': ('16118150', None, 'afgewezen', SK + ' (echo-elastografie van schildkliernodi)'),
 '10.1055/s-2005-871195': ('15918144', None, 'afgewezen', 'buiten IR: preventie van HCC (overzicht)'),
 '10.1016/j.apmr.2004.10.035': ('16003674', None, 'afgewezen', 'buiten IR: revalidatie van trismus na hoofd-halschirurgie'),
 'pmid:16437890': ('16437890', None, 'afgewezen', 'buiten IR: leverresectie met monopolair apparaat (chirurgische techniek)'),
 '10.1016/j.amjoto.2005.01.019': ('15991091', None, 'afgewezen', SK + ' (narratief overzicht)'),
 '10.1148/radiol.2342040654': ('15671006', None, 'afgewezen', 'buiten IR: PET-mammografie bij borstkanker (diagnostiek)'),
 '10.1677/erc.1.00880': ('16322322', None, 'afgewezen', RJ + ' (kinderen, kwalitatief overzicht)'),
 'pmid:16359067': ('16359067', None, 'afgewezen', 'geen oncologie: chirurgische excisie van papillair fibro-elastoom van het hart'),
 # 2004
 '10.1210/jc.2003-031152': ('15070929', None, 'afgewezen', RJ + ' (dosis voor restablatie, RCT)'),
 '10.1111/j.1365-2265.2004.02060.x': ('15212646', None, 'afgewezen', SK + ' (meta-analyse thyreoglobuline in de follow-up)'),
 '10.1097/01.cmr.0000129377.22141.ea': ('15179192', 'leverperfusie', 'afgewezen', ZWAK + 'fase I/II dosisescalatie intra-arteriele cisplatine met of zonder sponspartikels bij levermetastasen van uveamelanoom (19 patienten), responskans 16%'),
}


def schrijf(obj, pad, nl=True):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        if nl:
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
        if k in BESLUITEN and 2003 <= it['jaar'] <= 2005:
            titels.setdefault(k, it['titel'])
    ontbreekt = [k for k in BESLUITEN if k not in titels]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json (jaar 2003 tot en met 2005): {ontbreekt}')

    # content.json: opnames
    d = json.load(open('content.json'))
    wijz = []
    for p in PUBS:
        c = d['cards'][p['kaart']]
        alle = [r for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]]
        bestaand = {norm(r[2]) for r in alle}
        bestaand_t = {r[0].lower().rstrip('.') for r in alle}
        if norm(p['url']) in bestaand or p['titel'].lower() in bestaand_t:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        for taal in ('nl', 'en'):
            c[taal]['latest'].append([p['titel'], venue, p['url'], p[taal], p['sk'], p['auteur'], p['score']])
        wijz.append(f"{p['kaart']}: {p['url']}")
    if wijz:
        d['bijgewerkt'] = DATUM
        schrijf(d, 'content.json')

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    schrijf(pc, 'pipeline/populatie-correcties.json')

    # gezien.json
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
        titel = re.sub(r'^\[(.*)\]\.?$', r'\1', titels[k]).rstrip('.')
        rec.update({'titel': titel, 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('opnames toegevoegd:', wijz)
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'al gezien (overgeslagen):', overgeslagen)


if __name__ == '__main__':
    main()
