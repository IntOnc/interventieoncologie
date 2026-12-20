#!/usr/bin/env python3
"""Archiefronde 2026-12-20 06:00, werker 5: grensgevallen publicatiejaar 2008-2016 (60 items).
Volgorde: n rond de grens A/B (er zijn in deze jaren geen open items 'sterke opzet maar geen kaart op regels' meer),
nieuwste eerst. Herhaalbaar: elke stap controleert of hij al gedaan is.

Eén opname (long-ablatie: KRAS bij primair longadenocarcinoom, Radiology 2016) met één tekstwijziging in de
resultaatregel 'Wat de lokale controle bepaalt' (nl en en). Alle getallen letterlijk uit het abstract in
data/archief/grens.json / data/archief/screening/2016.json (geen volledige tekst beschikbaar)."""
import json, os, re, sys

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
DATUM = '2026-12-20'
DOOR = 'ronde ' + DATUM
GK = 'geen kaart: '
ZW = 'zwak bewijs: '


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower().strip())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


def normdoi(d):
    return norm(d).replace('doi.org/', '')


# ---------------------------------------------------------------- opname
ZIV_URL = 'https://doi.org/10.1148/radiol.2016160003'
PUB = dict(
    kaart='long-ablatie',
    titel='Lung Adenocarcinoma: Predictive Value of KRAS Mutation Status in Assessing Local Recurrence in Patients Undergoing Image-guided Ablation',
    venue={'nl': 'Radiology · 2016', 'en': 'Radiology · 2016'},
    url=ZIV_URL, sk=201601, auteur='Ziv et al.',
    score={'d': 'retro', 'n': 54, 'cmp': 0, 't': 'A'},
    nl='<b>Opzet:</b> retrospectieve studie van 56 primaire longadenocarcinomen bij 54 patiënten, behandeld met percutane beeldgeleide ablatie en met bekende KRAS-status (37 wildtype, 19 KRAS-mutant); analyse met overlijden als concurrerend risico. <b>Resultaten:</b> technisch succes 100%. Cumulatieve incidentie van lokaal recidief na 1 en 3 jaar 20% en 35% bij wildtype tegen 40% en 63% bij KRAS-mutatie. KRAS-mutatie was een onafhankelijke voorspeller van lokaal recidief (multivariaat sHR 3,75; p=0,006), naast tumorgrootte en ECOG-status; de minimale marge niet (p=0,066). <b>Kanttekening:</b> klein en retrospectief, dus hypothesevormend; het effect van KRAS komt overeen met de grotere studie bij colorectale longmetastasen (Fan et al., Int J Surg 2025).',
    en='<b>Design:</b> retrospective study of 56 primary lung adenocarcinomas in 54 patients treated with percutaneous image-guided ablation and with known KRAS status (37 wild type, 19 KRAS mutant); analysis with death as a competing risk. <b>Results:</b> technical success 100%. Cumulative incidence of local recurrence at 1 and 3 years 20% and 35% for wild type versus 40% and 63% for KRAS mutant tumours. KRAS mutation was an independent predictor of local recurrence (multivariate sHR 3.75; p=0.006), alongside tumour size and ECOG status; minimum margin was not (p=0.066). <b>Caveat:</b> small and retrospective, so hypothesis-generating; the KRAS effect matches the larger study in colorectal lung metastases (Fan et al., Int J Surg 2025).',
    pop={'geen': True, 'bewijs': ['retrospective review of 56 primary lung adenocarcinomas in 54 patients (24 men, 30 women; median age, 72 years; range, 54-87 years) treated with percutaneous image-guided ablation'], 'door': DOOR},
)

# tekstwijziging (resultaatregel 'Wat de lokale controle bepaalt'), per taal oud -> nieuw
TEKST = {
    'nl': ('en bij colorectale metastasen een KRAS-mutatie (lokale progressie na 3 jaar 25% tegen 15%; Fan et al., Int J Surg 2025).',
           'en een KRAS-mutatie: bij colorectale metastasen lokale progressie na 3 jaar 25% tegen 15% (Fan et al., Int J Surg 2025), bij primair adenocarcinoom lokaal recidief na 3 jaar 63% tegen 35% (Ziv et al., Radiology 2016).'),
    'en': ('and in colorectal metastases a KRAS mutation (3-year local progression 25% versus 15%; Fan et al., Int J Surg 2025).',
           'and a KRAS mutation: in colorectal metastases 3-year local progression 25% versus 15% (Fan et al., Int J Surg 2025), in primary adenocarcinoma 3-year local recurrence 63% versus 35% (Ziv et al., Radiology 2016).'),
}

# ---------------------------------------------------------------- besluiten: sleutel (pmid of doi) -> (kaart, besluit, reden)
B = {
 '27440441': ('long-ablatie', 'opgenomen', 'KRAS-mutatie voorspelt lokaal recidief na ablatie van primair longadenocarcinoom (54 patienten, 56 tumoren; na 3 jaar 63% tegen 35%, multivariaat sHR 3,75), onafhankelijk van grootte en marge; Radiology; latest plus aanvulling van de resultaatregel over KRAS (stond alleen voor colorectale metastasen); mogelijk deels zelfde centrum en cohort als de biomarkerstudies Ki-67 (Ann Surg Oncol 2013) en histologisch subtype (CVIR 2017), maar een andere voorspeller'),
 '26724964': ('adrenal-ablatie', 'gezien_archief', 'staat al als kernpublicatie op de kaart (catecholaminepiek bij bijnierablatie, J Vasc Interv Radiol 2016)'),
 '27020696': ('wervel-embolisatie', 'gezien_archief', 'single-center serie preoperatieve angiografie en embolisatie van cervicale wervelkolomtumoren; preoperatieve embolisatie staat beter in de meta-analyse Griessenauer (World Neurosurg 2015) en de gerandomiseerde studie Clausen (CVIR 2015) op de kaart'),
 '27217418': ('hcc-tace', 'gezien_archief', 'retrospectief vergelijkend (54 tegen 54): meer schade aan de leverarterie na DEB-TACE dan na cTACE, samenhangend met de doxorubicinedosis; techniekvraag zonder klinisch eindpunt; DEB-TACE tegen cTACE staat op de kaart in gerandomiseerde vergelijkingen'),
 '10.5152/dir.2016.15201': ('vertebroplastiek', 'gezien_archief', 'retrospectieve serie vertebroplastiek bij multipel myeloom (41 patienten, 166 wervels): pijnscore van 9 naar 1 na 3 maanden, cementlekkage bij 41% van de niveaus; myeloom staat beter in de grotere serie AJNR 2008 en Orgera (CVIR 2013) op de kaart'),
 '27993507': ('ire-pancreas', 'gezien_archief', 'retrospectieve serie percutane IRE bij LAPC (50 patienten): ernstige complicaties 20%, mediane overleving 14,2 maanden na IRE, tumor tot 3 cm gunstiger; staat beter in de prospectieve studies Radiology 2016 en PANFIRE-2 (Radiology 2019) en de serie van 200 patienten (Ann Surg 2015) op de kaart'),
 '28026209': ('biopsie', 'afgewezen', ZW + 'correlatie PET/CT en biopsie bij kinderen (45 patienten), vroege ervaring zonder klinisch eindpunt voor de kaart'),
 '26663886': ('net-embolisatie', 'gezien_archief', 'retrospectief, TAE en TACE bij NET-levermetastasen (50 patienten), geen significant verschil in overleving; TAE tegen TACE staat beter in de RCT Maire (Neuroendocrinology 2012), RETNET en de meta-analyse Current Oncology 2020 op de kaart'),
 '28004119': ('crc-tare', 'afgewezen', ZW + 'single-center serie Y90 bij chemorefractaire CRLM (58 patienten) met verkennende ccfDNA-metingen bij 9; verschil KRAS wildtype tegen mutant niet significant'),
 '27161074': ('crc-tare', 'afgewezen', 'verkeerde vraag: metabole responsmaten op FDG-PET/CT na Y90 (49 patienten), geen uitkomst voor de kaart'),
 '29506092': (None, 'afgewezen', GK + 'preoperatieve embolisatie van intracraniele hemangioblastomen (benigne, neurochirurgie)'),
 '27368924': (None, 'afgewezen', GK + 'perfusie-CT voor onderscheid arterioportale shunt tegen HCC (diagnostiek)'),
 '26971417': ('hcc-ablatie', 'gezien_archief', 'multicentrisch retrospectief, directe punctie van subcapsulair HCC met RFA of MWA (60 patienten, 67 tumoren): geen bloeding, LTP 13,4%, een geval van zaaiing na eerdere biopsie; subcapsulaire ligging staat beter in Eur Radiol 2022 (MWA tegen RFA) en Eur Radiol 2023 (subcapsulair tegen niet-subcapsulair) op de kaart'),
 '27783026': (None, 'afgewezen', GK + 'extracorporale HIFU naast galwegstent bij maligne obstructie (bovendien retrospectief, 51 patienten, niet-gerandomiseerd)'),
 '26906893': (None, 'afgewezen', GK + 'open wervelkolomchirurgie bij gemetastaseerd mammacarcinoom'),
 '27766779': ('effusie-drainage', 'afgewezen', ZW + 'RFA van pleurametastasen na thoracoscopische pleurodese bij NSCLC (20 tegen 20), retrospectief en niet gecorrigeerd voor selectie; geen drainage-uitkomst'),
 '26988830': (None, 'afgewezen', GK + '125I-zaadimplantatie bij levermetastasen van coloncarcinoom (retrospectief tegen RFA, niet gecorrigeerd)'),
 '27444682': ('biopsie', 'gezien_archief', 'PET/CT-geleide botbiopsie bij gevorderd longcarcinoom (51 patienten), moleculaire bepaling mogelijk; botbiopsie en moleculaire adequaatheid staan beter in Donners (Eur Radiol 2022) en Hoang (CVIR 2018) op de kaart'),
 '27513979': (None, 'afgewezen', GK + 'neurochirurgie bij angiomateus meningeoom'),
 '26631239': ('net-embolisatie', 'gezien_archief', 'retrospectief SIRT bij progressieve NET-levermetastasen (40 patienten); staat beter in de meta-analyse J Nucl Med 2014 en het internationale register J Nucl Med 2022 op de kaart'),
 '27121718': ('adrenal-ablatie', 'afgewezen', 'buiten IR: SBRT van bijniermetastasen zonder ablatiearm; de vergelijking ablatie, radiotherapie en chirurgie staat op de kaart (Eur Radiol 2026)'),
 '26164179': (None, 'afgewezen', GK + 'thyreoglobuline voor radiojodiumablatie bij papillair schildkliercarcinoom (nucleaire geneeskunde)'),
 '27652305': ('cca-biliair', 'gezien_archief', 'retrospectief EUS-rendez-vous (2008-2014) tegen historische PTBD-groep (2002-2008), 25 tegen 25: technisch succes 76% tegen 100%; EUS- tegen percutane drainage staat beter in de RCT Clin Gastroenterol Hepatol 2016 en de meta-analyses op de kaart'),
 '26277218': ('hcc-ablatie', 'afgewezen', ZW + 'recidief HCC na levertransplantatie, slechts 11 patienten met RFA, geen correctie voor selectie'),
 '27293455': ('hcc-tace', 'afgewezen', ZW + 'retrospectief, cinobufacini (kruidenextract) tegen epirubicine in TACE bij HCC groter dan 10 cm; geen gangbaar middel'),
 '27382314': ('crc-ablatie', 'afgewezen', ZW + 'retrospectieve serie MWA met gelijktijdige TACE bij CRLM (30 patienten), geen vergelijking'),
 '26933299': ('tumorbloeding', 'afgewezen', 'geen oncologie: lange termijn na bronchiale arterie-embolisatie, overwegend benigne oorzaken (cystische fibrose, bronchiectasie)'),
 '27098539': (None, 'afgewezen', GK + 'adjuvante 131I-lipiodol na resectie of RFA van HCC (vergelijking met historische controles)'),
 '27321889': ('hcc-tare', 'afgewezen', ZW + 'retrospectief, Y90 na eerdere TACE bij HCC (40 patienten gemapt, 29 behandeld), geen vergelijking'),
 '27321886': ('long-ablatie', 'gezien_archief', 'single-center serie cryoablatie van longtumoren (47 tumoren): majeure complicaties 25%, mediane tijd tot lokale progressie 14 maanden; cryoablatie staat beter in ECLIPSE (J Thorac Oncol 2021), SOLSTICE (J Thorac Oncol 2020) en de meta-analyse van cryoprotocollen (J Vasc Interv Radiol 2026) op de kaart'),
 '27461588': ('bc-lever', 'gezien_archief', 'single-center serie TARE bij levermetastasen van mammacarcinoom (44 patienten): responskans 28,9%; staat beter in de grotere serie J Nucl Med 2016 en de meta-analyses (CVIR 2021, Frontiers in Oncology 2022) op de kaart'),
 '26929454': (None, 'afgewezen', GK + 'onderschatting van ADH en DCIS bij stereotactische mammabiopsie (diagnostiek borstafwijkingen)'),
 '26955286': ('crc-ablatie', 'afgewezen', ZW + 'chirurgische (intraoperatieve) microwave-coagulatie met of zonder resectie bij vijf of meer CRLM, retrospectief 1994 tot 2012, geen percutane ablatie en geen gecorrigeerde vergelijking'),
 '27566095': ('hcc-tace', 'afgewezen', ZW + 'retrospectief DEB-TACE bij BCLC A tot D (46 patienten), vergelijking met historische controles'),
 '27107599': ('wervel-embolisatie', 'afgewezen', 'geen oncologie: juveniel nasofaryngeaal angiofibroom (benigne), chirurgische serie met preoperatieve embolisatie'),
 '27856804': ('biopsie', 'gezien_archief', 'CT-fluoroscopisch geleide biopsie van het pancreas (101 patienten, 104 procedures): technisch succes 94,2%; voegt weinig toe aan de algemene biopsiegegevens op de kaart; pancreasbiopsie staat vergelijkend in J Clin Med 2024 (EUS tegen percutaan)'),
 '28799575': ('hcc-tace', 'afgewezen', ZW + 'retrospectief, overbrugging naar transplantatie met SBRT, TACE, RFA of Y90 (60 patienten, kleine groepen, niet gecorrigeerd)'),
 '26819615': ('hcc-tace', 'afgewezen', ZW + 'retrospectief, TAE en ethanolinjectie als overbrugging naar transplantatie (40 patienten), geen vergelijking'),
 '27055585': ('tumorbloeding', 'afgewezen', 'geen oncologie: TAE bij hardnekkige epistaxis, overwegend benigne oorzaken'),
 '27390524': ('hcc-tace', 'afgewezen', ZW + 'retrospectief, adjuvante TACE of radiotherapie na resectie bij HCC met portatrombus, toewijzing niet gerandomiseerd en niet gecorrigeerd voor selectie'),
 '27831830': ('net-embolisatie', 'afgewezen', 'verkeerde vraag: beeldvormende responsmaten (enhancing tumor burden) na TACE van NET-levermetastasen, geen uitkomst voor de kaart'),
 '27988263': ('rcc-ablatie', 'gezien_archief', 'MWA van 45 niertumoren met een complexiteitsscore (P-RAC), mediane follow-up 9,7 maanden; MWA bij T1a staat beter in de grotere series (J Vasc Interv Radiol 2026) en de vergelijkende studies op de kaart'),
 '26803587': ('tumorbloeding', 'afgewezen', ZW + 'gemengde serie embolisatie bij bloedingen in het hoofd-halsgebied (acute bloedingen en preoperatieve embolisatie, deels benigne)'),
 '27275464': ('hcc-ablatie', 'afgewezen', ZW + 'histologische coagulatie op explantaat na DEB-TACE plus RFA (11) tegen DEB-TACE plus MWA (31); te klein, geen klinisch eindpunt'),
 '27617909': ('sarcoom-lokaal', 'gezien_archief', 'retrospectief, pijnverlichting na cryoablatie van recidief retroperitoneaal sarcoom (19 mannen en 20 vrouwen, 50 tumoren); cryoablatie bij sarcoom staat beter in de grotere serie AJR 2024 op de kaart'),
 '26452975': ('rcc-ablatie', 'afgewezen', ZW + 'voorspellers van volledige RFA van niertumoren (44 patienten, mediane follow-up 7 maanden)'),
 '27457972': (None, 'afgewezen', GK + 'actieve surveillance van renaal oncocytoom na biopsie (geen interventie)'),
 '27776662': ('rcc-ablatie', 'gezien_archief', 'retrospectief, MWA van RCC naast de sinus renalis (41 patienten): initieel succes 100% bij tumoren tot 4 cm tegen 75% erboven; MWA bij T1 staat beter in de vergelijkende en grotere series op de kaart (Radiology 2020, J Vasc Interv Radiol 2026)'),
 '26670198': (None, 'afgewezen', GK + 'voorspellers van microvasculaire invasie bij HCC in een resectieserie (geen interventie)'),
 '27601143': (None, 'afgewezen', GK + 'DCE-MRI-perfusie bij systemische chemotherapie voor CRC-levermetastasen (diagnostiek)'),
 '28490983': ('crc-ablatie', 'afgewezen', 'buiten IR: SBRT-serie bij colorectale levermetastasen zonder ablatiearm'),
 '27249401': ('hcc-tace', 'afgewezen', ZW + 'ballon-geoccludeerde TACE met miriplatine (30 patienten), respons per nodus als surrogaat'),
 '27482611': (None, 'afgewezen', GK + 'thyreoglobuline voor radiojodiumablatie bij kinderen met schildkliercarcinoom'),
 '26406612': ('hcc-tace', 'afgewezen', 'geen klinisch eindpunt: drukmeting in de arteriestomp voor ballon-geoccludeerde TACE'),
 '27914917': ('hcc-tace', 'afgewezen', 'verkeerde vraag: cone-beam CT-kenmerken als voorspeller van korte-termijnrespons na TACE (surrogaat)'),
 '27372418': ('hcc-tace', 'afgewezen', ZW + 'retrospectief, BMI en radiologische respons na TACE (57 patienten), surrogaateindpunt'),
 '27396228': ('crc-ablatie', 'afgewezen', ZW + 'single-center serie RFA van gemengde levermetastasen (36 patienten, 57 nodi); staat beter in de grote series en COLLISION op de kaart'),
 '27477949': ('hcc-ablatie', 'afgewezen', ZW + 'eenarmige serie salvage-resectie na percutane ablatie (50 patienten), geen vergelijking'),
 '25106899': ('rcc-ablatie', 'gezien_archief', 'retrospectief RFA tegen partiele nefrectomie bij cT1b (56 patienten), RFA-groep ouder en zieker, niet gecorrigeerd; de vergelijking bij T1b staat beter in de meta-analyses (Urol Oncol 2022, J Vasc Interv Radiol 2025) en de gematchte studies op de kaart'),
 '25819239': ('ect', 'gezien_archief', 'retrospectief multicentrisch (zes Duitse dermatologieklinieken, 56 patienten): responskans 44,6%, slechter bij carcinomen dan bij melanoom; staat beter in InspECT (Eur J Cancer 2020; J Dtsch Dermatol Ges 2022) en de meta-analyses op de kaart'),
}


def main():
    items = [i for i in json.load(open('data/archief/grens.json'))['items'] if 2008 <= int(i['jaar']) <= 2016]
    per = {}
    for it in items:
        k = str(it['pmid']) if it.get('pmid') else normdoi(it.get('doi'))
        per.setdefault(k, it)
    ontbreekt = [k for k in B if k not in per]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')
    for k, (_, _, r) in B.items():
        assert '\u2013' not in r and '\u2014' not in r, k

    # content.json
    d = json.load(open('content.json'))
    c = d['cards'][PUB['kaart']]
    wijz = []
    alle = [r for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]]
    if norm(PUB['url']) not in {norm(r[2]) for r in alle} and PUB['titel'].lower() not in {r[0].lower().rstrip('.') for r in alle}:
        for taal in ('nl', 'en'):
            c[taal]['latest'].append([PUB['titel'], PUB['venue'][taal], PUB['url'], PUB[taal], PUB['sk'], PUB['auteur'], PUB['score']])
        wijz.append('latest long-ablatie: Ziv et al., Radiology 2016')
    for taal, (oud, nieuw) in TEKST.items():
        assert '\u2013' not in nieuw and '\u2014' not in nieuw
        res = c[taal]['results']
        hit = [i for i, r in enumerate(res) if oud in r]
        if hit:
            res[hit[0]] = res[hit[0]].replace(oud, nieuw)
            wijz.append(f'results {taal}[{hit[0]}]: KRAS-regel aangevuld')
        elif not any(nieuw in r for r in res):
            print(f'LET OP: oude zin niet gevonden in results {taal}; tekst niet gewijzigd')
    if wijz:
        d['bijgewerkt'] = DATUM
        with open('content.json', 'w') as f:
            json.dump(d, f, ensure_ascii=False, indent=1); f.write('\n')

    # populatie
    pc = json.load(open('pipeline/populatie-correcties.json'))
    key = norm(PUB['url'])
    if key not in pc['pubs']:
        pc['pubs'][key] = PUB['pop']
        with open('pipeline/populatie-correcties.json', 'w') as f:
            json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')
        wijz.append('populatie ' + key)

    # gezien.json
    g = json.load(open('pipeline/gezien.json'))
    sd = {normdoi(x.get('doi')) for x in g if x.get('doi')}
    sp = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = 0
    for k, (kaart, besluit, reden) in B.items():
        it = per[k]
        if (it.get('doi') and normdoi(it['doi']) in sd) or (it.get('pmid') and str(it['pmid']) in sp):
            continue
        e = {}
        if it.get('doi'): e['doi'] = it['doi']
        if it.get('pmid'): e['pmid'] = str(it['pmid'])
        e.update({'titel': it['titel'], 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(e); nieuw += 1
        if e.get('doi'): sd.add(normdoi(e['doi']))
        if e.get('pmid'): sp.add(e['pmid'])
    with open('pipeline/gezien.json', 'w') as f:
        json.dump(g, f, ensure_ascii=False, indent=1)
        f.write('\n')
    from collections import Counter
    print('wijzigingen:', wijz)
    print('besluiten:', len(B), 'nieuw in gezien:', nieuw, dict(Counter(v[1] for v in B.values())))


if __name__ == '__main__':
    main()
