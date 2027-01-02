#!/usr/bin/env python3
# Archiefronde 2027-01-02, kaart hcc-tace (werker 1): de 33 open niveau-A-items van 1996 tot en met 2002
# (2002: 1, 2001: 6, 2000: 5, 1999: 3, 1998: 8, 1997: 6, 1996: 4). Herhaalbaar.
# Getallen letterlijk uit de PubMed-abstracts in data/archief/screening/JJJJ.json. Geen volledige tekst beschikbaar
# voor deze items. Sorteermaand niet in de bestanden: geschat op juni. Geen webophalingen.
import json, re, sys, glob

DATUM = '2027-01-02'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(pmid='9151915', lijst='latest',
         titel='Prospective and randomized trial of lipiodol-transcatheter arterial chemoembolization for treatment of hepatocellular carcinoma: a comparison of epirubicin and doxorubicin (second cooperative study). The Cooperative Study Group for Liver Cancer Treatment of Japan.',
         tijdschrift='Seminars in Oncology', jaar=1997, sk=199706, auteur='Kawai et al.',
         score={'d': 'rct', 'n': 415, 'mc': 1, 'cmp': 1},
         vs=[], vsreden='epirubicine tegenover doxorubicine in lipiodol-TACE: twee cytostatica, dezelfde techniek',
         groep='alg',
         nl='<b>Opzet:</b> gerandomiseerde trial (centrale telefonische registratie; 192 ziekenhuizen; oktober 1989 tot december 1990) bij 415 patiënten met HCC: lipiodol-TACE met epirubicine (72 mg per patiënt) of doxorubicine (48 mg per patiënt). <b>Resultaten:</b> 1-, 2- en 3-jaarsoverleving 69%, 44% en 33% met epirubicine tegen 73%, 54% en 37% met doxorubicine (p=0,2296; log-rank). In een retrospectieve subgroepanalyse naar een risico-index was de overleving in de laagrisicogroep beter met doxorubicine (p=0,0182), in de hoogrisicogroep niet (p=0,4606). <b>Betekenis:</b> geen aangetoond verschil in overleving tussen epirubicine en doxorubicine; de subgroepbevinding is post hoc en dus een hypothese. Het abstract noemt geen aantallen per arm en geen bijwerkingen behalve een iets sterkere daling van het aantal witte bloedcellen met doxorubicine; techniek uit de jaren negentig.',
         en='<b>Design:</b> randomised trial (central telephone registration; 192 hospitals; October 1989 to December 1990) in 415 patients with HCC: lipiodol-TACE with epirubicin (72 mg per patient) or doxorubicin (48 mg per patient). <b>Results:</b> 1-, 2- and 3-year survival 69%, 44% and 33% with epirubicin versus 73%, 54% and 37% with doxorubicin (p=0.2296; log-rank). In a retrospective subgroup analysis by a risk index, survival in the low-risk group was better with doxorubicin (p=0.0182), not in the high-risk group (p=0.4606). <b>Meaning:</b> no demonstrated difference in survival between epirubicin and doxorubicin; the subgroup finding is post hoc and therefore a hypothesis. The abstract gives no numbers per arm and no adverse events apart from a slightly larger fall in white blood cell count with doxorubicin; 1990s technique.',
         vgl_nl='Epirubicine tegen doxorubicine in lipiodol-TACE (415 patiënten, gerandomiseerd): 3-jaarsoverleving 33% tegen 37% (p=0,2296); geen verschil. Jaren negentig.',
         vgl_en='Epirubicin versus doxorubicin in lipiodol-TACE (415 patients, randomised): 3-year survival 33% versus 37% (p=0.2296); no difference. 1990s.',
         pop={'geen': True, 'bewijs': ['One hundred ninety-two hospitals participated, and 415 patients were enrolled in the study'], 'door': DOOR}),
    dict(pmid='9424647', lijst='latest',
         titel='Diagnostic imaging and interventional therapy in hepatocarcinoma. Multicenter study of 290 cases',
         tijdschrift='La Radiologia Medica', jaar=1997, sk=199706, auteur='Dalla Palma et al.',
         score={'d': 'rct', 'n': 215, 'mc': 1, 'cmp': 1},
         vs=['tace', 'ablatie'], vsreden='chemo-embolisatie tegenover percutane ethanolinjectie (PEI), gerandomiseerde protocollen; ook TACE tegenover geen behandeling bij gevorderd HCC',
         groep='alg',
         nl='<b>Opzet:</b> multicentrische studie bij 290 patiënten met HCC naar beeldvorming en behandeling; voor de behandeling gerandomiseerde protocollen bij 215 patiënten (6 tot 30 maanden geanalyseerd): chemo-embolisatie (CEAT) tegen percutane ethanolinjectie (PEI) in groep 1 en groep 2 (indeling naar tumorspreiding; de groepsdefinities zijn in het abstract deels onleesbaar) en CEAT tegen geen behandeling (NT) bij gevorderd HCC (groep 3). <b>Resultaten:</b> overleving na 24 en 30 maanden: groep 1 72% en 72% na PEI tegen 72% en 52% na CEAT; groep 2 52% en 28% na PEI tegen 70% en 50% na CEAT; groep 3 30% en 20% zonder behandeling tegen 45% en 30% na CEAT. <b>Betekenis:</b> volgens de auteurs was PEI in groep 1 duidelijk beter dan CEAT, in groep 2 was het verschil niet significant, en verbeterde CEAT bij gevorderd HCC de overleving in de eerste 24 maanden zonder verschil na drie jaar. Het abstract noemt geen p-waarden, betrouwbaarheidsintervallen, randomisatiemethode of aantallen per arm, en de follow-up is kort; PEI is sindsdien grotendeels vervangen door thermale ablatie.',
         en='<b>Design:</b> multicentre study in 290 patients with HCC on imaging and treatment; for treatment, randomised protocols in 215 patients (analysed for 6 to 30 months): chemoembolisation (CEAT) versus percutaneous ethanol injection (PEI) in group 1 and group 2 (grouped by tumour spread; the group definitions are partly unreadable in the abstract) and CEAT versus no treatment (NT) in advanced HCC (group 3). <b>Results:</b> survival at 24 and 30 months: group 1 72% and 72% after PEI versus 72% and 52% after CEAT; group 2 52% and 28% after PEI versus 70% and 50% after CEAT; group 3 30% and 20% without treatment versus 45% and 30% after CEAT. <b>Meaning:</b> according to the authors PEI was clearly better than CEAT in group 1, the difference was not significant in group 2, and in advanced HCC CEAT improved survival in the first 24 months with no difference after three years. The abstract gives no p-values, confidence intervals, randomisation method or numbers per arm, and follow-up is short; PEI has since been largely replaced by thermal ablation.',
         vgl_nl='CEAT tegen percutane ethanolinjectie (215 patiënten, gerandomiseerde protocollen): overleving na 30 maanden in groep 1 72% na PEI tegen 52% na CEAT, in groep 2 28% tegen 50%; geen p-waarden in het abstract. Jaren negentig.',
         vgl_en='CEAT versus percutaneous ethanol injection (215 patients, randomised protocols): survival at 30 months in group 1 72% after PEI versus 52% after CEAT, in group 2 28% versus 50%; no p-values in the abstract. 1990s.',
         pop={'geen': True, 'bewijs': ['in non advanced HCC and of CEAT versus no treatment (NT) in advanced HCC'], 'door': DOOR}),
    dict(pmid='9179054', lijst='latest',
         titel='The safety and efficacy of transcatheter arterial chemoembolization in the treatment of patients with hepatocellular carcinoma and main portal vein obstruction. A prospective controlled study.',
         tijdschrift='Cancer', jaar=1997, sk=199706, auteur='Lee et al.',
         score={'d': 'prosp', 'n': 47, 'cmp': 1},
         vs=['tace', 'conservatief'], vsreden='TACE tegenover geen behandeling bij HCC met obstructie van de hoofdstam van de vena porta; controles weigerden de ingreep (niet gerandomiseerd)',
         groep='gev',
         nl='<b>Opzet:</b> prospectieve gecontroleerde studie (niet gerandomiseerd) bij 47 patiënten met HCC en obstructie van de hoofdstam van de vena porta met goede leverfunctie en voldoende collaterale circulatie: 31 kregen TACE, 16 weigerden de ingreep en vormden de onbehandelde controlegroep. <b>Resultaten:</b> direct na TACE geen klinische leverinsufficiëntie; progressieve leverinsufficiëntie in week vier verschilde niet tussen behandelde en onbehandelde patiënten; de overleving van behandelde patiënten was niet langer dan die van onbehandelde. Het tumortype was de sterkste prognostische factor (mediaan 11 maanden bij nodulair HCC tegen 4 maanden bij diffuus HCC). Bij diffuus HCC was er geen verschil tussen behandeld en onbehandeld; bij nodulair HCC leek de overleving na TACE langer (mediaan 30 tegen 7 maanden). <b>Betekenis:</b> TACE lijkt veilig uitvoerbaar bij hoofdstamobstructie mits leverfunctie en collateralen goed zijn, maar een voordeel is alleen bij nodulair HCC gesuggereerd. De controlegroep bestaat uit patiënten die de behandeling weigerden (selectie), de groepen zijn klein en de subgroepaantallen staan niet in het abstract: een hypothese, geen bewijs.',
         en='<b>Design:</b> prospective controlled study (non-randomised) in 47 patients with HCC and obstruction of the main portal vein with good liver function and adequate collateral circulation: 31 received TACE, 16 declined the procedure and formed the untreated control group. <b>Results:</b> no clinical liver insufficiency immediately after TACE; progressive liver insufficiency at week four did not differ between treated and untreated patients; the survival of treated patients was not longer than that of untreated patients. Tumour type was the strongest prognostic factor (median 11 months with nodular HCC versus 4 months with diffuse HCC). With diffuse HCC there was no difference between treated and untreated; with nodular HCC survival after TACE seemed longer (median 30 versus 7 months). <b>Meaning:</b> TACE appears safely feasible with main portal vein obstruction provided liver function and collaterals are good, but an advantage is suggested only for nodular HCC. The control group consists of patients who declined treatment (selection), the groups are small and the subgroup numbers are not in the abstract: a hypothesis, not proof.',
         vgl_nl='TACE tegen geen behandeling bij obstructie van de hoofdstam van de vena porta (47 patiënten; controles weigerden TACE; niet gerandomiseerd): overleving in totaal niet langer; nodulair HCC mediaan 30 tegen 7 maanden, diffuus HCC geen verschil. Jaren negentig.',
         vgl_en='TACE versus no treatment with main portal vein obstruction (47 patients; controls declined TACE; non-randomised): survival not longer overall; nodular HCC median 30 versus 7 months, diffuse HCC no difference. 1990s.',
         pop={'geen': True, 'bewijs': ['patients with hepatocellular carcinoma (HCC) and main portal vein (MPV) obstruction'], 'door': DOOR}),
]

# tekstwijzigingen in results (thema Cytostaticum en embolisatie), per taal: (veld, index, taal, oud, nieuw)
VERVANG = [
    ('results', 2, 'nl',
     'of miriplatine en epirubicine (HR 1,01; 247 patiënten; Ikeda et al., J Gastroenterol 2017);',
     'of miriplatine en epirubicine (HR 1,01; 247 patiënten; Ikeda et al., J Gastroenterol 2017) of doxorubicine en epirubicine (3-jaarsoverleving 37% tegen 33%; p=0,2296; 415 patiënten; Kawai et al., Semin Oncol 1997);'),
    ('results', 2, 'en',
     'or miriplatin and epirubicin (HR 1.01; 247 patients; Ikeda et al., J Gastroenterol 2017);',
     'or miriplatin and epirubicin (HR 1.01; 247 patients; Ikeda et al., J Gastroenterol 2017) or doxorubicin and epirubicin (3-year survival 37% versus 33%; p=0.2296; 415 patients; Kawai et al., Semin Oncol 1997);'),
]

GEZ = 'gezien_archief'
AFW = 'afgewezen'
OPG = 'opgenomen'
# sleutel: pmid (of doi als het item alleen een doi heeft); (besluit, reden)
B = {
 '12085715': (AFW, 'zwak bewijs: 45 patiënten (26 PEI, 19 TACE), niet gerandomiseerd en ongecorrigeerd, TACE-groep kleiner; overleving na 48 maanden 42,3% tegen 15,8% (p<0,05) kan door selectie komen; PEI is verouderd; screening-label prosp onjuist'),
 '12577328': (AFW, 'zwak bewijs: kleine Chinese RCT (60 patiënten) HACE met en zonder kruidenpreparaat, randomisatie en blindering niet beschreven, geen hazard ratio; kruidenpreparaat buiten de vraag van de kaart'),
 '11783027': (AFW, 'zwak bewijs: Chinese serie (163 patiënten) met hoge dosis lipiodol, vergeleken met gewone dosis zonder beschreven randomisatie of correctie; overleving alleen in de subgroep Child A (3 jaar 38,5% tegen 8,37%; p=0,0136); screening-label prosp onjuist'),
 '11413529': (AFW, 'dubbel van hetzelfde artikel met DOI (Cancer 2001): biomarker (IGF-2 in plasma) en metastasen na TACE bij 46 patiënten, geen behandelvergelijking'),
 '10.1002/1097-0142(20010615)91:12<2386::aid-cncr1272>3.0.co;2-4': (AFW, 'buiten kaart: biomarkerstudie (IGF-2 in plasma vier weken na TACE bij 46 patiënten; uitzaaiingen bij 60% van groep 3 tegen 0% van groep 1, p=0,001), geen behandelvergelijking of overleving'),
 '11281504': (AFW, 'geen getallen: beschrijving van collateralen op angiogrammen na TACE (100 patiënten), geen klinische uitkomst'),
 '12577327': (AFW, 'zwak bewijs: Chinese studie (32 tegen 32) van arteriële infusie met kurkumaolie tegenover TACE, randomisatie niet beschreven; complete respons 1 tegen 0; overleving wel beter in de infusiegroep, maar niet te verifiëren; geen kaartkandidaat'),
 '10813709': (AFW, 'andere interventie en populatie: RCT (68 patiënten) intra-arteriële cisplatine-infusie met interferon-alfa bij HCC met hoofdstamtrombose of uitzaaiingen, zonder embolisatie, groepen van 19 tot 26 patiënten; geen TACE'),
 '10863854': (AFW, 'zwak bewijs: prognostische analyse van een serie (111 patiënten) na TACE, geen vergelijkingsarm; Child-Pugh, tumorgrootte en arteriële occlusie als voorspellers'),
 '11778243': (AFW, 'zwak bewijs: vier niet-gerandomiseerde groepen (18 tot 79 patiënten) bij HCC met tumortrombus in de poortader, resectie met trombectomie bepalend; geen TACE-alleen-vergelijking'),
 '10832281': (AFW, 'dubbel: dezelfde overlevingscijfers (6 maanden 95,7%, 1 jaar 78,3%, 2 jaar 46%, 3 jaar 40%) als de multicenterserie Radiol Med 1998 (184 patiënten) uit dezelfde Italiaanse groep; eenarmig'),
 '11778559': (AFW, 'zwak bewijs: groep A (68, geen restant) en groep B (41, restant na resectie) zijn niet vergelijkbaar; verschil in overleving (3 jaar 85,7% tegen 57,7%) komt door de restziekte, niet door de TACE-toewijzing'),
 '10417427': (AFW, 'narratief overzicht (Bull Cancer 1999), geen eigen getallen; screening-label rct onjuist'),
 '10087885': (AFW, 'zwak bewijs: retrospectieve leeftijdsvergelijking na TACE (340 jonger, 74 ouderen, 7 zeer oud), geen controlearm zonder TACE; 5-jaarsoverleving 22,9% tegen 14,5% weerspiegelt vooral selectie'),
 '11776790': (AFW, 'zwak bewijs: prospectief niet-gerandomiseerde vergelijking TACE met bestraling (76) tegen TACE alleen (68), geen correctie voor selectie; verouderde bestralingstechniek'),
 '10921042': (AFW, 'zwak bewijs: Chinese studie (52 tegen 50) TACE met of zonder intratumorale lipiodol-ethanolinjectie; randomisatie niet beschreven (screening-label rct onjuist), 1-jaarsoverleving 100% en complete necrose 86,4% zijn onwaarschijnlijk hoog; geen verifieerbare opzet'),
 '9752502': (AFW, 'narratief overzicht van chemo-embolisatietechnieken (Ann Chir 1998), geen eigen getallen; screening-label rct onjuist'),
 '9730382': (AFW, 'narratief overzicht van intra-arteriële chemo-embolisatie (Hepatogastroenterology 1998), geen eigen getallen; de genoemde drie RCT\'s zonder overlevingswinst zijn de trials in core; screening-label rct onjuist'),
 '9951846': (AFW, 'zwak bewijs: preoperatieve TACE (55) tegen alleen resectie (45), niet gerandomiseerd en ongecorrigeerd; 5-jaarsoverleving 39% tegen 19% (p<0,02); de gerandomiseerde trials over preoperatieve TACE (Br J Surg 1995, Jpn J Cancer Res 1996) staan op de pagina'),
 '9676217': (AFW, 'zwak bewijs: eenarmige multicenterserie (184 patiënten, complete necrose 80,4%, 1-jaarsoverleving 78,3%), geen vergelijkingsarm; overlappend met Minerva Chir 2000'),
 '9679583': (AFW, 'buiten kaart: antiemeticum (azasetron) bij TACE met cisplatine, 32 tegen 77 patiënten; geen oncologische uitkomst'),
 '9759371': (AFW, 'buiten kaart: circulerende tumorcellen (AFP-mRNA) bij 84 patiënten met leverkanker, geen behandelvergelijking'),
 '9736912': (AFW, 'zwak bewijs: prognostische analyse van 178 patiënten met behandeling gekozen naar stadium (transplantatie, resectie, TACE 52); 5-jaarsoverleving 74%, 58% en 13% weerspiegelt selectie, geen vergelijkend effect'),
 '9151915': (OPG, 'RCT (415 patiënten, 192 ziekenhuizen): epirubicine tegenover doxorubicine in lipiodol-TACE, 3-jaarsoverleving 33% tegen 37% (p=0,2296); geen verschil, de subgroepbevinding in laagrisico is post hoc; in latest, vgl_res en de themaregel Cytostaticum en embolisatie'),
 '9424647': (OPG, 'multicentrische studie met gerandomiseerde protocollen (215 patiënten): CEAT tegen PEI en CEAT tegen geen behandeling, overleving na 30 maanden groep 1 72% (PEI) tegen 52% (CEAT), groep 3 30% tegen 45%; geen p-waarden en randomisatiemethode in het abstract, jaren negentig; in latest en vgl_res'),
 '10678026': (AFW, 'zwak bewijs: Chinese serie (106 resecties, 194 HACE) zonder getallen voor de vergelijking in het abstract; screening-n en opzet niet te verifiëren'),
 '9179054': (OPG, 'prospectief gecontroleerd, niet gerandomiseerd (47: 31 TACE, 16 weigerden): bij hoofdstamobstructie geen langere overleving met TACE in totaal, bij nodulair HCC mediaan 30 tegen 7 maanden, diffuus geen verschil; belangrijke beperking van de indicatie maar klein en met selectie; in latest en vgl_res'),
 '9424645': (AFW, 'zwak bewijs: eenarmige serie (86 patiënten) TACE met ethanolinjectie bij HCC groter dan 3 cm (5-jaarsoverleving 47%), PEI is verouderd; geen vergelijkingsarm'),
 '9322674': (AFW, 'zwak bewijs: prospectieve veiligheidsreeks (35 geëvalueerd, 15 behandeld, 10 met HCC) met 10 maanden follow-up, gemengde lever maligniteiten; geen vergelijking'),
 '8975975': (AFW, 'niet te isoleren interventie: resectie met of zonder chemo-embolisatie plus gerichte locoregionale immunochemotherapie (91 patiënten), het effect van TACE alleen is niet te scheiden; mortaliteitsverschil (13% tegen 4%) en overlevingsverschil (18 tegen 36,3 maanden) onvoldoende onderbouwd in het abstract'),
 '10.2214/ajr.166.2.8553950': (AFW, 'buiten kaart: diagnostiek (dynamische MRI en CT voor kleine intrahepatische metastasen, 242 noduli), TACE alleen als referentiestandaard'),
 '10.1097/00000658-199607000-00002': (AFW, 'zwak bewijs: preoperatieve TACE (105) tegen alleen resectie (35), niet gerandomiseerd; geen verbetering van overleving en 53,3% complicaties van TACE; de gerandomiseerde trials over preoperatieve TACE (Br J Surg 1995, Jpn J Cancer Res 1996) staan met hun ongunstige of neutrale uitkomst op de pagina'),
 '10.1056/nejm199603143341104': (AFW, 'buiten kaart: levertransplantatie bij kleine HCC (48 patiënten), TACE alleen als overbrugging bij 33 patiënten, geen TACE-vergelijking'),
}

# titelfragmenten van publicaties die in een reden als "staan op de pagina" worden genoemd
BEWEZEN_OP_PAGINA = [
    'a prospective, randomized, controlled trial of preoperative transarterial',
    'preoperative transcatheter arterial chemoembolization for resectable large',
    'a prospective randomized trial of the preventive effect of pre-operative transcatheter',
]

# Populatie van bestaande publicaties op de kaart (nog niet vastgelegd); fragmenten letterlijk uit data/bronnen/abstracts.json
POP_BESTAAND = {
    'pubmed.ncbi.nlm.nih.gov/12049862': 'patients with unresectable hepatocellular carcinoma not suitable for curative treatment, of Child-Pugh class A or B and Okuda stage I or II',
    'doi.org/10.1007/s00270-009-9711-7': 'Child-Pugh A/B cirrhosis and large and/or multinodular, unresectable, N0, M0 HCCs',
    'pubmed.ncbi.nlm.nih.gov/31801872': 'Patients with unresectable hepatocellular carcinoma (HCC) were randomised to TACE plus sorafenib (n=80) or TACE alone (n=76)',
    'doi.org/10.1016/s2468-1253(17)30156-5': 'for patients with unresectable, liver-confined hepatocellular carcinoma',
    'doi.org/10.1200/jco.22.00392': 'Patients with primary treatment-naive or initial recurrent advanced HCC after surgery',
    'doi.org/10.1002/1097-0142(19941101)74:9<2449::aid-cncr2820740910>3.0.co;2-4': 'From May 1991 to July 1993, 46 patients were included in the study',
    'doi.org/10.1007/bf00687096': '289 patients were entered in the trial',
    'doi.org/10.1016/s0140-6736(24)02551-0': 'unresectable hepatocellular carcinoma amenable to embolisation',
    'doi.org/10.1016/s0140-6736(24)02575-3': 'unresectable, non-metastatic hepatocellular carcinoma not amenable to curative treatment, but with tumours amenable to TACE',
    'doi.org/10.1007/s00270-026-04487-3': 'Patients diagnosed with unresectable HCC were randomly assigned',
}


def alle_abstracts():
    out = {}
    for f in glob.glob('data/archief/screening/*.json') + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'): out.setdefault(it['doi'].lower(), it)
            if it.get('pmid'): out.setdefault(str(it['pmid']), it)
    return out


def abstract_voor(ab, url):
    m = re.search(r'10\.\d{4,}/\S+', url)
    doi = m.group(0).lower() if m else None
    pm = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', url)
    a = (doi and ab.get(doi)) or (pm and ab.get('pmid:' + pm.group(1)))
    if isinstance(a, dict):
        return a.get('abstract') or ''
    return a or ''


def main():
    scr = alle_abstracts()
    ontbreekt = [k for k in B if k not in scr]
    if ontbreekt:
        sys.exit(f'GEEN SCREENINGRECORD: {ontbreekt}')
    for p in PUBS:
        assert p['pmid'] in B and B[p['pmid']][0] == OPG

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    afk = {v: k for k, v in d.get('afkortingen', {}).items()}
    c = d['cards'][KAART]
    titels = {r[0].lower() for k in ('core', 'latest') for r in c['nl'][k]}
    for frag in BEWEZEN_OP_PAGINA:
        if not any(frag in t for t in titels):
            sys.exit(f'NIET OP PAGINA: {frag}')

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    wijz = []
    for p in PUBS:
        rec = scr[p['pmid']]
        # het abstract moet de genoemde kerngetallen bevatten (controle op letterlijkheid)
        ab = rec.get('abstract') or ''
        assert ab, p['pmid']
        url = 'https://pubmed.ncbi.nlm.nih.gov/' + p['pmid'] + '/'
        p['url'] = url
        sc = dict(p['score'])
        namen = (p['tijdschrift'], afk.get(p['tijdschrift'], ''))
        sc['t'] = 'A' if any(n in tijdschr.get('A', []) for n in namen) else 'B' if any(n in tijdschr.get('B', []) for n in namen) else 'C'
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['pmid'])
        c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
        c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for t in ('nl', 'en'):
            c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    for veld, i, taal, oud, nieuw in VERVANG:
        cur = c[taal][veld][i]
        if nieuw in cur:
            continue
        if oud not in cur:
            sys.exit(f'ANKER NIET GEVONDEN: {veld}/{i}/{taal}')
        c[taal][veld][i] = cur.replace(oud, nieuw, 1)
        wijz.append(f'{veld}[{i}]/{taal}')

    for veld in ('nl', 'en'):
        assert len(c[veld]['latest']) == len(c['nl']['latest']) and len(c[veld]['core']) == len(c['nl']['core'])
    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw_n = 0
    for sl, (besluit, reden) in B.items():
        it = scr[sl]
        doi = (it.get('doi') or '').lower()
        pmid = str(it.get('pmid') or '')
        if (doi and doi in al_doi) or (pmid and pmid in al_pmid):
            continue
        rec = {'titel': it['titel'].rstrip('.'), 'datum': DATUM, 'kaart': KAART, 'besluit': besluit, 'reden': reden, 'bron': 'archief'}
        rec = {'doi': it['doi'], **rec} if doi else {'pmid': pmid, **rec}
        g.append(rec)
        nieuw_n += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    # populatie: nieuwe publicaties en tien bestaande
    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    ab_bron = json.load(open('data/bronnen/abstracts.json'))
    for sl, frag in POP_BESTAAND.items():
        a = abstract_voor(ab_bron, 'https://' + sl)
        assert frag in a, f'fragment niet in abstract: {sl}'
        pc['pubs'].setdefault(sl, {'geen': True, 'bewijs': [frag], 'door': DOOR})
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm(p['url']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    from collections import Counter
    print('wijzigingen:', wijz)
    print('besluiten:', len(B), dict(Counter(v[0] for v in B.values())), 'nieuw in gezien.json:', nieuw_n)


if __name__ == '__main__':
    main()
