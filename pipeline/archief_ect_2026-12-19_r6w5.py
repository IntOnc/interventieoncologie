#!/usr/bin/env python3
# Archiefronde 2026-12-19, run 22:01, werker 5: kaart ect (elektrochemotherapie).
# Alle open niveau-A-items van de kaart (22 na aftrek van gezien.json), nieuwste jaar eerst.
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json
# (geen volledige tekst beschikbaar in data/archief/volledig/ voor deze items).
# Publicatiemaand nergens in de bestanden te bevestigen: sorteersleutel JJJJ01.
import json, re, sys, glob

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM
K = 'ect'


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties
PUBS = [
    dict(lijst='latest',
         titel='Treatment efficacy with electrochemotherapy: A multi-institutional prospective observational study on 376 patients with superficial tumors',
         tijdschrift='European Journal of Surgical Oncology', jaar=2016, url='https://doi.org/10.1016/j.ejso.2016.06.399',
         sk=201601, auteur='Campana et al.', score={'d': 'prosp', 'n': 376, 'mc': 1, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve multicentrische observationele studie in 10 centra (2008 tot 2013) bij 376 patiënten met oppervlakkige metastasen en tumoren (melanoom 56%, plaveiselcelcarcinoom 11%, kaposisarcoom 11%, mammacarcinoom 8%), 1304 doellaesies met een mediane grootte van 1 cm; meestal intraveneuze bleomycine (93,4%) onder sedatie (64,6%). <b>Resultaten:</b> respons na 60 dagen 88% (complete respons 50%); 1-jaars lokale progressievrije overleving 73,7% (95% BI 68,4 tot 78,3). Een kleine tumor voorspelde complete respons (OR 2,24; p=0,003), langere lokale progressievrije overleving (HR 0,68; p=0,004) en betere patiëntgerapporteerde uitkomsten; huidtoxiciteit graad 3 of hoger (7,8%) was lager bij tumoren kleiner dan 2 cm. <b>Betekenis:</b> grote prospectieve serie die de rol van tumorgrootte onderbouwt; zonder controlegroep, en de elektroden werden maar in 70% volgens de standaardprocedure toegepast.',
         en='<b>Design:</b> prospective multicentre observational study at 10 centres (2008 to 2013) in 376 patients with superficial metastases and tumours (melanoma 56%, squamous cell carcinoma 11%, Kaposi sarcoma 11%, breast carcinoma 8%), 1304 target lesions with a median size of 1 cm; mostly intravenous bleomycin (93.4%) under sedation (64.6%). <b>Results:</b> response at 60 days 88% (complete response 50%); 1-year local progression-free survival 73.7% (95% CI 68.4 to 78.3). Small tumour size predicted complete response (OR 2.24; p=0.003), longer local progression-free survival (HR 0.68; p=0.004) and better patient-reported outcomes; grade 3 or higher skin toxicity (7.8%) was lower in tumours smaller than 2 cm. <b>Meaning:</b> large prospective series supporting the role of tumour size; no control group, and electrodes were applied according to the standard procedure in only 70%.',
         pop={'gmed': 1.0, 'bewijs': ['We registered 1304 target tumors (median size 1 cm).'], 'door': DOOR}),
    dict(lijst='latest',
         titel='European Research on Electrochemotherapy in Head and Neck Cancer (EURECA) project: Results of the treatment of skin cancer',
         tijdschrift='European Journal of Cancer', jaar=2016, url='https://doi.org/10.1016/j.ejca.2016.05.001',
         sk=201601, auteur='Bertino et al.', score={'d': 'prosp', 'n': 105, 'mc': 1, 't': 'B'},
         nl='<b>Opzet:</b> Europese multicentrische prospectieve studie (EURECA) bij 105 patiënten met primaire of recidiverende huidkanker in het hoofd-halsgebied bij wie de standaardbehandeling had gefaald, niet geschikt was of werd geweigerd; 99 evalueerbaar voor respons. <b>Resultaten:</b> 82% had één behandeling nodig, 18% een tweede. Objectieve respons 97% bij basaalcelcarcinoom en 74% bij andere histologie; kleine, primaire en onbehandelde tumoren reageerden beter (p<0,05, univariaat). De kwaliteit van leven verbeterde; na 1 jaar was de overleving 76% en de ziektevrije overleving 89%. <b>Betekenis:</b> onderbouwt ECT bij huidkanker in het hoofd-halsgebied als alternatief wanneer standaardbehandeling niet past; zonder controlegroep en met korte follow-up.',
         en='<b>Design:</b> European multicentre prospective study (EURECA) in 105 patients with primary or recurrent skin cancer of the head and neck area in whom standard treatment had failed, was unsuitable or was declined; 99 evaluable for response. <b>Results:</b> 82% needed one treatment, 18% a second. Objective response 97% for basal cell carcinoma and 74% for other histologies; small, primary and treatment-naive tumours responded better (p<0.05, univariate). Quality of life improved; at 1 year overall survival was 76% and disease-free survival 89%. <b>Meaning:</b> supports ECT for head and neck skin cancer as an alternative when standard treatment is not appropriate; no control group and short follow-up.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Efficacy of skin-directed therapy for cutaneous metastases from advanced cancer: a meta-analysis',
         tijdschrift='Journal of Clinical Oncology', jaar=2014, url='https://doi.org/10.1200/jco.2014.55.4634',
         sk=201401, auteur='Spratt et al.', score={'d': 'meta', 't': 'A'},
         nl='<b>Opzet:</b> meta-analyse van 47 prospectieve studies (1960 tot 2013, 4313 cutane metastasen) naar vijf huidgerichte behandelingen: ECT, fotodynamische therapie, radiotherapie, intralesionale en topicale therapie. <b>Resultaten:</b> over alle behandelingen samen complete respons 35,5% (95% BI 27,6 tot 44,3) en objectieve respons 60,2% (95% BI 50,6 tot 69,0); recidief 9,2%. Melanoom en mammacarcinoom vormden 96,8% van de metastasen, met vergelijkbare objectieve respons (54,5% en 54,0%). Toxiciteit graad 3 of hoger bij minder dan 6% van de patiënten. <b>Betekenis:</b> plaatst ECT naast de andere huidgerichte behandelingen; de respons verschilde sterk tussen de modaliteiten, maar het abstract geeft geen cijfers per modaliteit en er is geen directe vergelijking.',
         en='<b>Design:</b> meta-analysis of 47 prospective studies (1960 to 2013, 4313 cutaneous metastases) of five skin-directed therapies: ECT, photodynamic therapy, radiotherapy, intralesional and topical therapy. <b>Results:</b> across all therapies complete response 35.5% (95% CI 27.6 to 44.3) and objective response 60.2% (95% CI 50.6 to 69.0); recurrence 9.2%. Melanoma and breast carcinoma made up 96.8% of metastases, with similar objective response (54.5% and 54.0%). Grade 3 or higher toxicity in less than 6% of patients. <b>Meaning:</b> places ECT among the other skin-directed therapies; response differed markedly between modalities, but the abstract gives no figures per modality and there is no direct comparison.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='core',
         titel='Randomized controlled study of electrochemotherapy in the local treatment of skin metastases of melanoma',
         tijdschrift='Journal of Cutaneous Medicine and Surgery', jaar=2006, url='https://doi.org/10.2310/7750.2006.00037',
         sk=200601, auteur='Gaudy et al.', score={'d': 'rct', 'n': 12, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> prospectieve studie met interne controle bij 12 patiënten met minstens twee meetbare huidmetastasen van melanoom; per metastase gerandomiseerd tussen intralesionale bleomycine met elektroporatie (ECT) en intralesionale bleomycine alleen; primair eindpunt complete lokale respons per metastase na 12 weken. <b>Resultaten:</b> complete respons 36% (11 van 30) met ECT tegen 8% (2 van 24) met bleomycine alleen (p=0,016); per protocol 74% (17 van 23) tegen 13% (2 van 15) (p=0,017). Alle patiënten ervoeren ongemak tijdens de elektroporatie, lokale pijn bij 9 (75%); geen systemische toxiciteit. <b>Betekenis:</b> gerandomiseerd bewijs dat elektroporatie het effect van bleomycine versterkt; zeer klein en per laesie gerandomiseerd.',
         en='<b>Design:</b> prospective internally controlled study in 12 patients with at least two measurable melanoma skin metastases; each metastasis randomised to intralesional bleomycin with electroporation (ECT) or intralesional bleomycin alone; primary endpoint complete local response per metastasis at week 12. <b>Results:</b> complete response 36% (11 of 30) with ECT versus 8% (2 of 24) with bleomycin alone (p=0.016); per protocol 74% (17 of 23) versus 13% (2 of 15) (p=0.017). All patients reported discomfort during electroporation, local pain in 9 (75%); no systemic toxicity. <b>Meaning:</b> randomised evidence that electroporation enhances the effect of bleomycin; very small and randomised per lesion.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Electrochemotherapy of unresectable cutaneous tumours with reduced dosages of intravenous bleomycin: analysis of 57 patients from the International Network for Sharing Practices of Electrochemotherapy registry',
         tijdschrift='Journal of the European Academy of Dermatology and Venereology', jaar=2017, url='https://doi.org/10.1111/jdv.14708',
         sk=201701, auteur='Rotunno et al.', score={'d': 'retro', 'n': 57, 'cmp': 1, 't': 'C'},
         nl='<b>Opzet:</b> retrospectieve analyse van het prospectieve InspECT-register: 57 patiënten (147 tumoren; melanoom 38,6%, plaveiselcelcarcinoom 22,8%, basaalcelcarcinoom 17,5%) behandeld met een verlaagde dosis intraveneuze bleomycine (7500, 10 000 of 13 500 IU/m2 in plaats van 15 000 IU/m2); melanoompatiënten vergeleken met melanoompatiënten uit het register met de standaarddosis. <b>Resultaten:</b> complete respons na 60 dagen 70,1% per tumor en 57,9% per patiënt; lokale pijn bij 39%, meestal mild. Bij melanoom was de complete respons gelijk met verlaagde en standaarddosis (55%; p=1,00). <b>Betekenis:</b> hypothesevormend voor een lagere dosis bij nierfunctiestoornis of herhaalde behandeling; de auteurs vragen zelf om prospectieve bevestiging (zie de lopende BLESS-studie).',
         en='<b>Design:</b> retrospective analysis of the prospective InspECT registry: 57 patients (147 tumours; melanoma 38.6%, squamous cell carcinoma 22.8%, basal cell carcinoma 17.5%) treated with a reduced dose of intravenous bleomycin (7500, 10 000 or 13 500 IU/m2 instead of 15 000 IU/m2); melanoma patients compared with registry melanoma patients who received the standard dose. <b>Results:</b> complete response at 60 days 70.1% per tumour and 57.9% per patient; local pain in 39%, mostly mild. In melanoma the complete response was the same with reduced and standard dose (55%; p=1.00). <b>Meaning:</b> hypothesis-generating for a lower dose in renal impairment or repeated treatment; the authors themselves call for prospective confirmation (see the ongoing BLESS trial).',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Electrochemotherapy treatment of locally advanced and metastatic soft tissue sarcomas: results of a non-comparative phase II study',
         tijdschrift='World Journal of Surgery', jaar=2014, url='https://doi.org/10.1007/s00268-013-2321-1',
         sk=201401, auteur='Campana et al.', score={'d': 'prosp', 'n': 34, 't': 'C'},
         nl='<b>Opzet:</b> niet-vergelijkende fase II-studie in twee stappen (2006 tot 2012) bij 34 patiënten met lokaal gevorderd of gemetastaseerd weke-delensarcoom, niet geschikt voor standaardbehandeling, met tumoren tot maximaal 3 cm diep; intraveneuze bleomycine 15,000 IU/m2 volgens de standaardprocedure. <b>Resultaten:</b> mediane tumorgrootte 4,0 cm; objectieve respons 92,2% van 71 doellaesies (complete respons 32,3%). Herbehandeling bij 15 patiënten verbeterde de uitkomst niet significant (p=0,205). Lokale controle na 2 jaar 72,5% bij een mediane follow-up van 19,3 maanden. Huidulceratie graad 3 bij 35% en weke-delennecrose bij 23% van de patiënten, poliklinisch te behandelen; de elektroden lagen maar in 47,1% nauwkeurig. <b>Betekenis:</b> lokale controle bij symptomatisch sarcoom, maar met aanzienlijke weefselschade bij grotere en diepere tumoren; klein en zonder controlegroep.',
         en='<b>Design:</b> non-comparative two-stage phase II trial (2006 to 2012) in 34 patients with locally advanced or metastatic soft tissue sarcoma, unsuitable for standard treatment, with tumours at most 3 cm deep; intravenous bleomycin 15,000 IU/m2 according to the standard procedure. <b>Results:</b> median tumour size 4.0 cm; objective response 92.2% of 71 target lesions (complete response 32.3%). Re-treatment in 15 patients did not significantly improve outcome (p=0.205). Local control at 2 years 72.5% at a median follow-up of 19.3 months. Grade 3 skin ulceration in 35% and soft tissue necrosis in 23% of patients, manageable on an outpatient basis; electrode placement was accurate in only 47.1%. <b>Meaning:</b> local control in symptomatic sarcoma, but with considerable tissue damage in larger and deeper tumours; small and without a control group.',
         pop={'gmed': 4.0, 'bewijs': ['Median tumor size was 4.0 cm (range 2-12).'], 'door': DOOR}),
]

AFKORTINGEN = {'Journal of Cutaneous Medicine and Surgery': 'J Cutan Med Surg'}

# ---------------------------------------------------------------- tekstwijzigingen (aanvullingen aan een bestaande zin)
TOEVOEGINGEN = [
    ('lim', 'Bij een groot aantal of grote laesies', 'With a large number or large lesions',
     ' Kleine tumoren reageren beter: in een prospectief multicentrisch cohort (376 patiënten) voorspelde een kleine tumor complete respons (OR 2,24), en huidtoxiciteit graad 3 of hoger (7,8%) was lager bij tumoren kleiner dan 2 cm (Campana et al., Eur J Surg Oncol 2016).',
     ' Small tumours respond better: in a prospective multicentre cohort (376 patients) small tumour size predicted complete response (OR 2.24), and grade 3 or higher skin toxicity (7.8%) was lower in tumours smaller than 2 cm (Campana et al., Eur J Surg Oncol 2016).'),
    ('lim', 'Bleomycine kent een cumulatieve', 'Bleomycin has a cumulative',
     ' In een retrospectieve registeranalyse (57 patiënten met een verlaagde dosis) was de complete respons bij melanoom gelijk aan die met de standaarddosis (55%; p=1,00); prospectieve bevestiging ontbreekt nog (Rotunno et al., J Eur Acad Dermatol Venereol 2017).',
     ' In a retrospective registry analysis (57 patients with a reduced dose) complete response in melanoma equalled that with the standard dose (55%; p=1.00); prospective confirmation is still lacking (Rotunno et al., J Eur Acad Dermatol Venereol 2017).'),
    ('lim', 'De evidence is overwegend', 'The evidence is mostly',
     ' Alleen kleine gerandomiseerde studies tonen dat elektroporatie de werking van intralesionale bleomycine versterkt: complete respons 36% tegen 8% per metastase (12 patiënten; Gaudy et al., J Cutan Med Surg 2006).',
     ' Only small randomised studies show that electroporation enhances intralesional bleomycin: complete response 36% versus 8% per metastasis (12 patients; Gaudy et al., J Cutan Med Surg 2006).'),
    ('results', 'Snelle pijn- en symptoomverlichting', 'Rapid pain and symptom relief',
     ' Bij weke-delensarcomen (34 patiënten, fase II, mediane tumorgrootte 4,0 cm) waren huidulceratie graad 3 (35%) en weke-delennecrose (23%) wel frequent, bij een objectieve respons van 92,2% (Campana et al., World J Surg 2014).',
     ' In soft tissue sarcomas (34 patients, phase II, median tumour size 4.0 cm) grade 3 skin ulceration (35%) and soft tissue necrosis (23%) were frequent, with an objective response of 92.2% (Campana et al., World J Surg 2014).'),
]

# ---------------------------------------------------------------- besluiten (alle 22 open niveau-A-items van ect)
BESLUITEN = {
    # 2017
    '10.1111/jdv.14708': ('opgenomen', 'InspECT-registeranalyse verlaagde dosis bleomycine (57 patiënten, 147 tumoren): complete respons 70,1% per tumor, bij melanoom 55% met verlaagde en standaarddosis (p=1,00); retrospectief, hypothesevormend; past bij de lopende BLESS-studie; latest en zin in lim (bleomycine)'),
    '10.1007/s00405-017-4490-2': ('gezien_archief', 'systematische review 16 studies ECT bij hoofd-hals-plaveiselcelcarcinoom (200 patiënten): alleen bereiken (objectieve respons 0 tot 100%), geen gepoolde schatting; EURECA (Bertino et al. 2016) laat huidkanker in het hoofd-halsgebied prospectief beter zien'),
    # 2016
    '10.1016/j.ejso.2016.06.399': ('opgenomen', 'prospectief multicentrisch cohort 376 patiënten (10 centra, 2008 tot 2013): respons 88%, complete respons 50%, 1-jaars lokale progressievrije overleving 73,7%; kleine tumor voorspelt complete respons (OR 2,24) en minder toxiciteit; mogelijk deels overlap met latere InspECT-analyses (Clover et al. 2020), maar eigen eindpunten (PRO, grootte); latest en zin in lim (grote laesies)'),
    '10.1158/2326-6066.cir-15-0156': ('afgewezen', 'buiten kaart: lokale behandeling bij ipilimumab is radiotherapie of ECT samen, aandeel ECT niet uit het abstract te halen; retrospectief, gecorrigeerde HR 0,56 met 95% BI 0,31 tot 1,01 (p=0,05), confounding by indication'),
    '10.1016/j.ad.2016.08.008': ('afgewezen', 'geen getallen: kwalitatieve systematische review (7 studies) zonder gepoolde uitkomsten'),
    '10.1080/0284186x.2016.1207803': ('afgewezen', 'geen getallen: systematische review 11 studies (72 patiënten) mucosale hoofd-halstumoren zonder responscijfers in het abstract'),
    '10.1016/j.ejca.2016.05.001': ('opgenomen', 'EURECA, prospectief multicentrisch, 105 patiënten met huidkanker in het hoofd-halsgebied: objectieve respons 97% bij basaalcelcarcinoom en 74% bij andere histologie, 1-jaars overleving 76%; eerste prospectieve multicentrische data voor deze indicatie; latest'),
    '10.1002/jso.24287': ('gezien_archief', 'retrospectief multicentrisch, angiosarcoom, slechts 19 patiënten: objectieve respons 63%, complete respons 42%, 1-jaars lokale progressievrije overleving 68%; n kleiner dan 30, zeldzame histologie; brede histologieën beter in InspECT (Clover et al. 2020)'),
    # 2015
    '10.3109/0284186x.2014.992546': ('gezien_archief', 'prospectief InspECT, 121 patiënten: matige (13%) of ernstige (13%) pijn na ECT, voorspeld door pijn vooraf, laesiegrootte, eerdere bestraling en hoge stroom; pijnbeloop beter met bredere uitkomsten in Kunte et al. 2017 en Campana et al. 2022 op de kaart'),
    # 2014
    '10.1200/jco.2014.55.4634': ('opgenomen', 'meta-analyse 47 prospectieve studies huidgerichte behandelingen (4313 metastasen): complete respons 35,5%, objectieve respons 60,2% over alle modaliteiten; plaatst ECT naast radiotherapie en andere lokale opties; geen cijfers per modaliteit in het abstract; latest'),
    '10.1186/s13046-014-0096-3': ('afgewezen', 'buiten kaart: diagnostiek (hoogfrequente echografie tegen PET-CT en thermografie) van in-transitmetastasen vóór ECT, 15 patiënten; geen ECT-uitkomsten'),
    '10.1007/s00268-013-2321-1': ('opgenomen', 'fase II, 34 patiënten weke-delensarcoom: objectieve respons 92,2%, lokale controle 72,5% na 2 jaar, maar huidulceratie graad 3 35% en weke-delennecrose 23%; belangrijke ongunstige veiligheidsuitkomst; latest en zin in results (veiligheid)'),
    # 2013
    '10.3332/ecancer.2013.294': ('afgewezen', 'buiten kaart: enquête EORTC-melanoomgroep over chirurgische praktijk 2003 tot 2005, geen ECT-uitkomsten; automatische opzet rct onjuist'),
    '10.1002/jso.23481': ('gezien_archief', 'prospectieve serie 39 patiënten: objectieve respons 66,6%, beter bij nodi kleiner dan 2 cm; hetzelfde groottepunt beter onderbouwd door Campana et al. 2016 (376 patiënten) en Clover et al. 2020'),
    # 2012
    '10.1007/s10549-012-2095-4': ('gezien_archief', 'fase II, 35 patiënten thoraxwandrecidief na mastectomie: complete respons 54,3%, lokale controle 81% na 3 jaar, nieuwe laesies bij 65,7%; samengevat in de systematische review van Ferioli et al. 2021 en de prospectieve studie in Clin Exp Metastasis 2025 op de kaart'),
    '10.1177/030089161209800305': ('afgewezen', 'zwak bewijs: 15 patiënten met hoofd-halskanker (33 laesies), follow-up 2 tot 20 maanden; EURECA (Bertino et al. 2016) groter en prospectief multicentrisch'),
    # 2011
    '10.1111/j.1524-4725.2011.01951..x': ('afgewezen', 'zwak bewijs: serie van 9 patiënten (complete respons 23%); systematische review zonder gepoolde getallen in het abstract'),
    # 2008
    '10.1245/s10434-008-9976-0': ('gezien_archief', 'prospectief, 14 patiënten met 233 melanoommetastasen: respons 93%, complete respons 58%, lokale controle 74,5% na 2 jaar; n kleiner dan 30; melanoom beter onderbouwd door de meta-analyse van Petrelli et al. 2021 en Kunte et al. 2017'),
    # 2006
    '10.2310/7750.2006.00037': ('opgenomen', 'gerandomiseerd per metastase (12 patiënten, 54 metastasen): complete respons 36% met ECT tegen 8% met bleomycine alleen (p=0,016); klein, maar gerandomiseerd bewijs voor het effect van elektroporatie; core en zin in lim (bewijsniveau). Byrne et al. 2005 toont hetzelfde met een minder heldere opzet'),
    # 2005
    '10.1097/00008390-200502000-00008': ('gezien_archief', 'gerandomiseerde fase II, 19 patiënten, intralesionale bleomycine met of zonder elektroporatie: objectieve respons 78% tegen 32% (p=0,005); hetzelfde effect met heldere eindpunten in Gaudy et al. 2006, nu op de kaart'),
    # 2000
    '10.1097/00008390-200010000-00009': ('afgewezen', 'zwak bewijs: 4 patiënten (55 nodi), vroege parameterstudie'),
    # 1998
    '10.1038/bjc.1998.388': ('gezien_archief', 'historische samenvatting van vijf centra (50 patiënten, 273 evalueerbare tumoren): objectieve respons 85,3%, complete respons 56,4%; vervangen door de ESOPE-studie (Marty et al. 2006) en InspECT op de kaart'),
}

POP_BESTAAND = {
    'doi.org/10.1111/ddg.14699': {'geen': True, 'door': DOOR},
}


def titels_laden():
    titels = {}
    for f in sorted(glob.glob('data/archief/screening/*.json')) + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'):
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
    return titels


def main():
    titels = titels_laden()
    d = json.load(open('content.json'))
    c = d['cards'][K]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        if norm(p['url']) in bestaand:
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, p['url'], p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, p['url'], p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append('pub ' + p['url'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for veld, anker_nl, anker_en, nl, en in TOEVOEGINGEN:
        for taal, anker, tekst in (('nl', anker_nl, nl), ('en', anker_en, en)):
            lst = c[taal][veld]
            idx = [i for i, x in enumerate(lst) if isinstance(x, str) and x.startswith(anker)]
            if not idx:
                sys.exit(f'ANKER NIET GEVONDEN: {K}/{veld}/{taal}: {anker}')
            i = idx[0]
            if tekst.strip() in lst[i]:
                continue
            lst[i] = lst[i].rstrip() + tekst
            wijz.append(f'{K}/{veld}/{taal} aangevuld: {anker}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g if x.get('doi')}
    nieuw = 0
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi, ''), 'datum': DATUM, 'kaart': K, 'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        nieuw += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm(p['url']), p['pop'])
    for u, v in POP_BESTAAND.items():
        pc['pubs'].setdefault(u, v)
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw in gezien:', nieuw)


if __name__ == '__main__':
    main()
