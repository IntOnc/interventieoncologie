#!/usr/bin/env python3
# Archiefronde 2026-12-31, werker 2: 40 grensgevallen uit data/archief/grens.json (groep "opzet onbekend" met
# kaarthint; "sterke opzet" en "n rond de grens" waren al afgewerkt). Nieuwste jaar eerst: 15 items uit 2026
# (allemaal preklinisch, AI of overzicht: geen kaart) en 25 klinisch relevante items uit 2024 en 2025.
# Twee opnames (rcc-ablatie: claimsdata ablatie tegen partiele nefrectomie; hcc-ablatie: percutane tegen
# chirurgische microwave-ablatie), alleen in latest; geen tekstwijzigingen.
# Herhaalbaar: items die al in gezien.json staan worden overgeslagen, een rij die al op de kaart staat wordt niet
# opnieuw toegevoegd. Alle getallen komen letterlijk uit de abstracts in data/archief/grens.json.
import json, re, sys

DATUM = '2026-12-31'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


ZWAK = 'zwak bewijs: '
PRE = 'geen kaart: preklinisch of computationeel onderzoek, '

PUBS = [
    dict(kaart='rcc-ablatie', pmid='41128035',
         url='https://doi.org/10.23736/s2724-6051.25.06447-x',
         titel='Open and minimally-invasive partial nephrectomy or thermal ablation for localized renal tumors in the United States: insurance claims data on perioperative outcomes and healthcare costs',
         tijdschrift='Minerva Urology and Nephrology', jaar=2025, sk=202501, auteur='Del Giudice et al.',
         score={'d': 'retro', 'n': 24045, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse van Amerikaanse verzekeringsdata (Marketscan, 2007 tot 2021) van 24.045 patiënten met een niermassa die partiële nefrectomie (85,7%) of thermale ablatie kregen; vergelijking gecorrigeerd voor patiëntkenmerken (adjusted odds ratio). <b>Resultaten:</b> ablatie gaf minder complicaties (aOR 0,56; 95% BI 0,50 tot 0,63) en lagere ziekenhuiskosten (aOR 0,23; 95% BI 0,20 tot 0,26); alleen wondcomplicaties verschilden niet (aOR 0,65; 95% BI 0,41 tot 1,02); na ablatie vaker een tweede ingreep (aHR 1,25; 95% BI 1,05 tot 1,49), volgens de auteurs mogelijk door meer recidieven. <b>Betekenis:</b> grote, praktijknabije vergelijking van complicaties en kosten; niet gerandomiseerd, dus indicatiebias is mogelijk, en oncologische uitkomsten zijn niet beoordeeld.',
         en='<b>Design:</b> retrospective analysis of US insurance claims data (Marketscan, 2007 to 2021) of 24,045 patients with a renal mass who underwent partial nephrectomy (85.7%) or thermal ablation; comparison adjusted for patient characteristics (adjusted odds ratio). <b>Results:</b> ablation was associated with fewer complications (aOR 0.56; 95% CI 0.50 to 0.63) and lower hospital costs (aOR 0.23; 95% CI 0.20 to 0.26); only wound-related complications did not differ (aOR 0.65; 95% CI 0.41 to 1.02); a second procedure was more frequent after ablation (aHR 1.25; 95% CI 1.05 to 1.49), possibly due to more recurrences according to the authors. <b>Meaning:</b> large, real-world comparison of complications and costs; not randomised, so confounding by indication is possible, and oncological outcomes were not assessed.',
         pop={'geen': True, 'bewijs': ['Patients aged ≥18 with renal mass diagnosis, who underwent PN/TA in 2007-2021, were identified in the MerativeTM Marketscan® Research Commercial and Medicare databases.'], 'door': DOOR}),
    dict(kaart='hcc-ablatie', pmid='40338135',
         url='https://doi.org/10.1002/wjs.12612',
         titel='Laparoscopic and Percutaneous Microwave Ablation for Hepatocellular Carcinoma-An Institutional Analysis of Complimentary Therapeutic Modalities',
         tijdschrift='World Journal of Surgery', jaar=2025, sk=202501, auteur='McKay et al.',
         score={'d': 'retro', 'n': 107, 'mc': 0, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse in één centrum (St Vincent\'s Hospital Melbourne, augustus 2011 tot april 2023): 140 microwave-ablaties bij 107 patiënten met HCC, 51 percutaan en 56 chirurgisch (waarvan 53 laparoscopisch), mediane follow-up 37,1 maanden. <b>Resultaten:</b> lokaal recidief 31,4% na percutane tegen 10,7% na chirurgische ablatie (p=0,016); de techniek was een voorspeller van lokaal recidief (chirurgisch: HR 0,22; 95% BI 0,08 tot 0,65); ernstige complicaties (Clavien-Dindo III of hoger) verschilden niet (p=0,404); ziektevrije overleving 3,0 tegen 1,7 jaar (p=0,36); 5-jaars totale overleving 0,64 (95% BI 0,54 tot 0,77). <b>Betekenis:</b> bij percutane ablatie vaker lokaal recidief; de chirurgische groep had een hoger BCLC-stadium en meer laesies, en de studie is klein en niet gerandomiseerd, dus de selectie van patiënten voor beide routes kan de uitkomst deels bepalen.',
         en='<b>Design:</b> single-centre retrospective analysis (St Vincent\'s Hospital Melbourne, August 2011 to April 2023): 140 microwave ablations in 107 patients with HCC, 51 percutaneous and 56 surgical (of which 53 laparoscopic), median follow-up 37.1 months. <b>Results:</b> local recurrence 31.4% after percutaneous versus 10.7% after surgical ablation (p=0.016); technique predicted local recurrence (surgical: HR 0.22; 95% CI 0.08 to 0.65); major complications (Clavien-Dindo III or higher) did not differ (p=0.404); disease-free survival 3.0 versus 1.7 years (p=0.36); 5-year overall survival 0.64 (95% CI 0.54 to 0.77). <b>Meaning:</b> more local recurrence after percutaneous ablation; the surgical group had a higher BCLC stage and more lesions, and the study is small and not randomised, so selection of patients for each route may partly explain the outcome.',
         pop={'geen': True, 'bewijs': ['140 microwave ablations occurred in 107 patients with a median follow-up of 37.1 months (range 2.4-105.9 months).'], 'door': DOOR}),
]

# sleutel pmid -> (kaart, besluit, reden)
BESLUITEN = {
 # 2026: allemaal geen klinische IR-studie
 '40819526': (None, 'afgewezen', PRE + 'neuraal netwerk voor segmentatie van schildkliernodi op echo (diagnostiek, geen ablatie)'),
 '41331992': (None, 'afgewezen', PRE + 'narratief overzicht van natuurproducten bij leverkanker'),
 '41643265': (None, 'afgewezen', PRE + 'immuunevasie via CD56 en Siglec-7 bij heldercellig niercelcarcinoom'),
 '42019072': (None, 'afgewezen', PRE + 'PET/CT-netwerk voor diagnose en prognose van longkanker'),
 '42064086': (None, 'afgewezen', PRE + 'ACSL4, ferroptose en immuuntherapie bij HCC (overzicht, geen interventie)'),
 '42064607': (None, 'afgewezen', PRE + 'thallium-201 en Auger-elektronen, celdosimetrie'),
 '42229773': (None, 'afgewezen', PRE + 'voorspelling van eiwit-ligandbinding (geneesmiddelontwikkeling)'),
 '42313595': (None, 'afgewezen', PRE + 'voorspelling van geneesmiddel-doelwitaffiniteit'),
 '42414712': (None, 'afgewezen', PRE + 'transfer learning voor histologie van maagkanker'),
 '42441444': (None, 'afgewezen', PRE + 'multiple instance learning voor digitale pathologie'),
 '42520737': (None, 'afgewezen', PRE + 'multi-omics stratificatie van kanker'),
 '42632199': (None, 'afgewezen', PRE + 'synthese van tetrazoolderivaten als tubuline-remmers'),
 '42873211': (None, 'afgewezen', PRE + 'ARID2-verlies en kynurenine-AhR-route bij CTNNB1-gemuteerd HCC'),
 '42881192': (None, 'afgewezen', PRE + 'MAP2 en celplasticiteit bij HCC'),
 '41330308': (None, 'afgewezen', PRE + 'fotodynamische nanodeeltjes tegen drijvende longkankercellen (celkweek)'),
 # 2025 en 2024: opgenomen
 '41128035': ('rcc-ablatie', 'opgenomen', 'grote verzekeringsdata-analyse (24.045 patiënten, gecorrigeerd): ablatie tegen partiële nefrectomie geeft minder complicaties (aOR 0,56) en lagere kosten (aOR 0,23) maar vaker een tweede ingreep (aHR 1,25); vult de kosten- en herbehandelingsvergelijking aan, alleen in latest, geen tekstwijziging'),
 '40338135': ('hcc-ablatie', 'opgenomen', 'percutane tegen chirurgische microwave-ablatie bij HCC (107 patiënten, eencentrisch, retrospectief): lokaal recidief 31,4% tegen 10,7% (p=0,016), ongunstig voor de percutane route maar met selectieverschil (chirurgische groep hoger BCLC-stadium en meer laesies); alleen in latest, geen tekstwijziging'),
 # gezien_archief
 '39914826': ('hcc-ablatie', 'gezien_archief', 'MWA tegen resectie bij HCC (178 patiënten, 134 MWA tegen 44 resectie, mediane follow-up 2,0 jaar, niet gecorrigeerd, geen verschil in lokaal recidief, HR 0,61 met breed interval): RCT (2006, percutane lokale ablatie tegen partiële hepatectomie) en meta-analyse van RCT\'s RFA tegen resectie (2018) staan al in core, plus meerdere recente vergelijkende cohorten in latest'),
 '39285520': ('hcc-tare', 'gezien_archief', 'multistate-analyse van TARE als downstaging naar levertransplantatie (214 patiënten, 43,9% respons, 22,8% getransplanteerd): de downstagingreeksen Y90 in Hepatology 2026 en segmentale radio-embolisatie in JVIR 2026 staan al in latest'),
 '41086227': ('hcc-ablatie', 'gezien_archief', 'RFA bij HCC tot 3 cm bij 80-plussers tegen jongere patiënten (518 patiënten, 136 van 80 jaar of ouder; mediane totale overleving 80 tegen 123 maanden), eencentrisch en retrospectief: de oudere-patiëntenvergelijkingen (resectie tegen RFA bij ouderen, 2024; cryoablatie bij ouderen, RCT 2022) staan al op de kaart'),
 '40722504': ('hcc-ablatie', 'gezien_archief', 'RFA onder echo-, CT- of gecombineerde geleiding (553 patiënten, 982 sessies): groepen verschillen in tumorgrootte en aantal, geen verschil in overleving; de gerandomiseerde vergelijking van fusion-beeldvorming en CEUS bij thermale ablatie (2019) staat al in latest'),
 '41169857': ('hcc-tace', 'gezien_archief', 'eenarmige serie CT-geleide RFA met gelijktijdige TACE (142 patiënten, 186 procedures; 3-jaars lokaal-recidiefvrije overleving 57,5%, nabloeding bij 17 van 186): de RCT RFA met of zonder TACE (2013, core) en de fase III-trial TACE plus thermale ablatie (2026) staan al op de kaart'),
 '40130060': ('bot-ablatie', 'gezien_archief', 'MWA met percutane osteoplastiek bij platte-botmetastasen (45 patiënten, retrospectief, zonder vergelijking): de studie MWA plus osteoplastiek bij palliatie (2024) en de systematische review beeldgestuurde ablatie bij pijnlijke botmetastasen (2024) staan al in latest'),
 '40950273': ('long-ablatie', 'gezien_archief', 'PD-1-remmer met argon-helium-cryoablatie tegen PD-1-remmer alleen bij NSCLC (108 patiënten, 56 tegen 52, retrospectief, surrogaateindpunten respons en tumormarkers): de RCT ablatie plus immuuntherapie tegen immuuntherapie alleen bij oligoprogressie (2025) staat al in latest'),
 '40405530': ('thyroid-ablatie', 'gezien_archief', 'ethanolablatie van lymfekliermetastasen bij papillair schildkliercarcinoom, voorspellers van respons (75 patiënten, mediane follow-up 119 maanden): de meta-analyse van percutane thermische en chemische ablatie (2024) en de meta-analyse RFA en ethanolablatie bij lokaal recidief (2016) staan al op de kaart'),
 # afgewezen, wel kaarthint
 '40317144': ('hcc-tace', 'afgewezen', ZWAK + 'TACE met één percutane ethanolinjectie bij HCC dicht bij diafragma, galblaas, darm of galwegen (62 patiënten, drie centra, eenarmig, retrospectief); eindpunt volledige ablatie na 2 maanden (80,6%)'),
 '40239634': ('crc-ire', 'afgewezen', ZWAK + 'enquête onder 64 clinici over IRE bij colorectale levermetastasen (meningen, geen patiëntuitkomsten)'),
 '40280831': ('rcc-ablatie', 'afgewezen', ZWAK + 'percutane thermale ablatie bij lokaal recidief na partiële nefrectomie (27 patiënten, eenarmig, retrospectief); n kleiner dan 30'),
 '39984913': ('hcc-ablatie', 'afgewezen', ZWAK + 'cTACE plus IRE (12 patiënten) tegen cTACE plus RFA (15) bij HCC, retrospectief, geen significante verschillen; n kleiner dan 30'),
 '40054338': ('hcc-ablatie', 'afgewezen', ZWAK + 'haalbaarheidsstudie MRI-geleide RFA van kleine HCC onzichtbaar op niet-gecontrasteerde MRI (53 patiënten, technische effectiviteit 98%), eenarmig en zonder lokale-controle-uitkomst'),
 '40937452': ('cca-ablatie', 'afgewezen', 'narratief minioverzicht van percutane thermische en niet-thermische ablatie bij intrahepatisch cholangiocarcinoom, geen eigen getallen'),
 '39514246': ('hcc-ablatie', 'afgewezen', ZWAK + 'risicofactoren voor complicaties na thermische ablatie van HCC met elastografie (218 patiënten, 291 sessies, eencentrisch, geen vergelijking); complicaties bij 52,8%, ernstig bij 6,9%'),
 '40072765': ('hcc-ablatie', 'afgewezen', ZWAK + 'serummarkers (NLR, AFP-L3) voor intrahepatisch recidief na RFA (112 patiënten, eencentrisch, prognostisch)'),
 '41039895': ('hcc-tace', 'afgewezen', ZWAK + 'ALBI-graad als voorspeller van sterfte na TACE (251 patiënten, prognostische factoren, geen vergelijkingsarm)'),
 '39995334': ('hcc-tace', 'afgewezen', ZWAK + 'voorspellers van suboptimale overleving na herhaalde TACE (300 patiënten, retrospectief, prognostisch, vergelijking met sorafenib of ondersteunende zorg niet gecorrigeerd voor selectie)'),
 '40596669': ('hcc-tace', 'afgewezen', ZWAK + 'ctDNA-sequencing als biomarker na TACE (97 patiënten, prognostische biomarker, geen behandelvergelijking)'),
 '39678102': ('long-ablatie', 'afgewezen', 'case report: korte rapportage van een ablatietechniek bij sclerodermie-geassocieerde interstitiële longziekte, geen cijfers'),
 '39817142': ('hcc-ablatie', 'afgewezen', 'editorial bij een studie naar HAIC met camrelizumab en apatinib plus MWA, geen eigen getallen'),
 '39579146': ('ect', 'afgewezen', 'narratief overzicht van reversibele elektroporatie, geen eigen getallen voor de kaart'),
}


def schrijf(obj, pad, nl=True):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        if nl:
            f.write('\n')


def main():
    items = {}
    for it in json.load(open('data/archief/grens.json'))['items']:
        if it.get('pmid') and str(it['pmid']) in BESLUITEN:
            items.setdefault(str(it['pmid']), it)
    ontbreekt = [k for k in BESLUITEN if k not in items]
    if ontbreekt:
        sys.exit(f'NIET IN grens.json: {ontbreekt}')

    # controle: elke in een gezien_archief-reden genoemde publicatie moet echt in core of latest staan
    d = json.load(open('content.json'))
    controle = {
        'hcc-ablatie': ['prospective randomized trial comparing percutaneous local ablative therapy and partial hepatectomy',
                         'Radiofrequency Ablation versus Hepatic Resection for Small Hepatocellular Carcinoma: Systematic',
                         'Comparison of Surgical Resection and Radiofrequency Ablation in Elderly',
                         'Efficacy and safety of percutaneous cryoablation for elderly',
                         'Fusion imaging techniques and contrast-enhanced ultrasound'],
        'hcc-tace': ['Radiofrequency Ablation With or Without Transcatheter Arterial Chemoembolization',
                      'Transarterial Chemoembolization Plus Thermal Ablation in Unresectable'],
        'hcc-tare': ['Outcomes of Y90-radioembolization as downstaging', 'Rates of Successful Bridging or Downstaging'],
        'bot-ablatie': ['microwave ablation combined with percutaneous osteoplasty', 'Image-Guided Energy Ablation for Palliation'],
        'long-ablatie': ['Ablation plus immunotherapy versus immunotherapy alone'],
        'thyroid-ablatie': ['Comparative efficacy, safety, and oncological outcomes of percutaneous thermal and chemical',
                             'Efficacy and Safety of Radiofrequency and Ethanol Ablation for Treating Locally Recurrent'],
    }
    for k, zinnen in controle.items():
        c = d['cards'][k]['nl']
        tt = [r[0] for f in ('core', 'latest') for r in c[f]]
        for z in zinnen:
            if not any(z.lower() in t.lower() for t in tt):
                sys.exit(f'REDEN NIET GEDEKT: {k}: {z}')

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

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    schrijf(pc, 'pipeline/populatie-correcties.json')

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    nieuw = overgeslagen = 0
    for pmid, (kaart, besluit, reden) in BESLUITEN.items():
        it = items[pmid]
        doi = (it.get('doi') or '').lower() or None
        if (doi and doi in al_doi) or pmid in al_pmid:
            overgeslagen += 1
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        rec['pmid'] = pmid
        titel = re.sub(r'^\[(.*)\]\.?$', r'\1', it['titel']).rstrip('.')
        rec.update({'titel': titel, 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('opnames toegevoegd:', wijz)
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw, 'overgeslagen:', overgeslagen)


if __name__ == '__main__':
    main()
