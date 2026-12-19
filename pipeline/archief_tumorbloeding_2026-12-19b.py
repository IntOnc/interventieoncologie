#!/usr/bin/env python3
# Archiefronde 2026-12-19 (tweede run), kaart tumorbloeding (werker 1). Herhaalbaar: elke stap controleert of hij al gedaan is.
# De open niveau-A-items die bij een andere kaart horen zijn tegen die kaart beoordeeld (kaart-id in gezien.json).
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/JJJJ.json.
import json, re, sys

DATUM = '2026-12-19'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


# ---------------------------------------------------------------- publicaties (kaart, lijst, ...)
PUBS = [
    dict(kaart='biopsie', lijst='latest',
         titel='Systematic Review and Meta-analysis on Renal Tumor Biopsy: Accuracy, Safety, and Impact on Clinical Decision-making',
         tijdschrift='European Urology', jaar=2026, doi='10.1016/j.eururo.2026.07.002', sk=202601, auteur='Mjaess et al.',
         score={'d': 'meta', 't': 'A'},
         nl='<b>Opzet:</b> systematische review en meta-analyse van 103 studies naar percutane biopsie van een niertumor, met diagnostische accuratesse, veiligheid en invloed op het beleid; risico op bias beoordeeld met QUADAS-2. <b>Resultaten:</b> diagnostische opbrengst 90%; sensitiviteit voor maligniteit 99% en specificiteit 85%; concordantie met de chirurgische pathologie 96% voor benigne tegen maligne en 89% voor het histologische subtype, maar 64% (vierdelige) en 78% (tweedelige) voor de graad. Complicaties 3%, Clavien-Dindo graad 3 of hoger onder 1%, bloeding bij 1% (slechts twee patiënten hadden embolisatie nodig); naaldtractzaaiing werd in één studie gerapporteerd, met een gepoolde kans van 0%. De biopsie veranderde het beleid bij 39% en voorkwam een actieve behandeling bij 28%. <b>Betekenis:</b> de grootste gepoolde analyse van nierbiopsie, met veiligheid en beleidsimpact; de meeste studies waren retrospectief met een hoog risico op bias, vooral door patiëntselectie, en het aantal patiënten staat niet in het abstract.',
         en='<b>Design:</b> systematic review and meta-analysis of 103 studies of percutaneous renal tumour biopsy, covering diagnostic accuracy, safety and impact on management; risk of bias assessed with QUADAS-2. <b>Results:</b> diagnostic yield 90%; sensitivity for malignancy 99% and specificity 85%; concordance with surgical pathology 96% for benign versus malignant and 89% for histological subtype, but 64% (four-tier) and 78% (two-tier) for grade. Complications 3%, Clavien-Dindo grade 3 or higher below 1%, bleeding in 1% (only two patients needed embolisation); tract seeding was reported in one study, with a pooled proportion of 0%. Biopsy changed management in 39% and avoided active treatment in 28%. <b>Meaning:</b> the largest pooled analysis of renal mass biopsy, including safety and impact on management; most studies were retrospective with a high risk of bias, mainly from patient selection, and the number of patients is not given in the abstract.',
         pop={'geen': True, 'door': DOOR}),
    dict(kaart='biopsie', lijst='latest',
         titel='Factors associated with success of image-guided tumour biopsies: Results from a prospective molecular triage study (MOSCATO-01)',
         tijdschrift='European Journal of Cancer', jaar=2016, doi='10.1016/j.ejca.2016.02.006', sk=201601, auteur='Tacher et al.',
         score={'d': 'prosp', 'n': 334, 't': 'B'},
         nl='<b>Opzet:</b> prospectieve moleculaire triagestudie (MOSCATO-01, 2011 tot 2014): van 460 ingesloten patiënten kregen 334 een beeldgeleide naaldbiopsie van de primaire tumor (38) of van een metastase (296), vooral in lever, long en lymfeklier; onderzocht werd welke factoren samenhangen met de tumorcellulariteit. <b>Resultaten:</b> mediane tumorcellulariteit 50% (IQR 30 tot 70%); moleculaire analyse geslaagd bij 291 van 334 (87%). De cellulariteit nam toe met het aantal monsters (p&lt;0,0001) en was hoger bij contrastechogeleide biopsie (p&lt;0,02), en lager in bot dan in lever of long; naalddikte, laesiegrootte, necrose op beeldvorming en lopende chemotherapie hingen er niet mee samen. Complicaties bij 18 patiënten (5%): pneumothorax bij 10 en bloeding bij 8, van wie 3 embolisatie nodig hadden. <b>Betekenis:</b> prospectieve onderbouwing dat meerdere monsters de moleculaire opbrengst verhogen en dat de naalddikte minder bepalend is; het abstract splitst de mislukte analyses niet uit naar oorzaak.',
         en='<b>Design:</b> prospective molecular triage study (MOSCATO-01, 2011 to 2014): of 460 enrolled patients, 334 underwent image-guided needle biopsy of the primary tumour (38) or a metastasis (296), mainly in liver, lung and lymph node; factors associated with tumour cellularity were analysed. <b>Results:</b> median tumour cellularity 50% (IQR 30 to 70%); molecular analysis successful in 291 of 334 (87%). Cellularity increased with the number of samples (p&lt;0.0001) and was higher with contrast-enhanced ultrasound guidance (p&lt;0.02), and lower in bone than in liver or lung; needle size, lesion size, necrosis on imaging and ongoing chemotherapy were not associated with it. Complications in 18 patients (5%): pneumothorax in 10 and haemorrhage in 8, of whom 3 required embolisation. <b>Meaning:</b> prospective support that multiple samples raise molecular yield and that needle size matters less; the abstract does not break down failed analyses by cause.',
         pop={'geen': True, 'door': DOOR}),
    dict(kaart='histotripsie', lijst='latest',
         titel='Complications and safety of histotripsy for liver tumours: A narrative review',
         tijdschrift='Clinical Imaging', jaar=2026, doi='10.1016/j.clinimag.2026.110994', sk=202601, auteur='Temperley et al.',
         score={'d': 'review', 't': 'C'},
         nl='<b>Opzet:</b> overzichtsartikel over de veiligheid van histotripsie van levertumoren (PubMed, Embase, Scopus en Web of Science, bijgewerkt tot oktober 2026), kwalitatief samengevat omdat het bewijs klein, heterogeen en grotendeels eenarmig is. <b>Inhoud:</b> bespreekt de complicaties uit de pivotal trial, het cohort na de markttoelating en multicentrische series. Het belangrijkste signaal voor ernstige schade is vasculair: pseudoaneurysma en bloeding, soms met embolisatie of fataal, dat in gepoolde analyses onderbelicht blijft; tumorzaaiing werd niet gevonden. <b>Betekenis:</b> nuttig voor wie histotripsie invoert of patiënten voorlicht: weinig ernstige complicaties, maar niet zonder ernstige schade; de auteurs pleiten ervoor prospectief vast te stellen wie vroege beeldvorming na de ingreep nodig heeft en alle complicaties te registreren.',
         en='<b>Design:</b> narrative review of the safety of hepatic histotripsy (PubMed, Embase, Scopus and Web of Science, updated to October 2026), synthesised qualitatively because the evidence is small, heterogeneous and largely single-arm. <b>Content:</b> covers complications from the pivotal trial, the post-market cohort and multicentre series. The main signal for severe harm is vascular: pseudoaneurysm and haemorrhage, sometimes requiring embolisation or fatal, which is under-represented in pooled analyses; no tumour seeding was found. <b>Meaning:</b> useful for those introducing histotripsy or counselling patients: few major complications, but not free of serious harm; the authors call for prospectively defining who needs early post-procedural imaging and for recording all complications.',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {'Clinical Imaging': 'Clin Imaging', 'European Urology': 'Eur Urol', 'European Journal of Cancer': 'Eur J Cancer'}

# ---------------------------------------------------------------- tekstwijzigingen: zin toevoegen aan een resultaatregel
# (kaart, taal, begin van de regel, toe te voegen tekst)
AANVULLEN = [
    ('biopsie', 'nl', 'Nier: core-biopsie had in een systematische review van 21 cohorten',
     ' Een grotere meta-analyse van 103 overwegend retrospectieve studies vond een diagnostische opbrengst van 90%, een sensitiviteit van 99% en een specificiteit van 85%, <b>3%</b> complicaties met bloeding bij 1% (twee patiënten met embolisatie) en een beleidswijziging na de biopsie bij 39% (Mjaess et al., Eur Urol 2026).'),
    ('biopsie', 'en', 'Kidney: in a systematic review of 21 cohorts',
     ' A larger meta-analysis of 103 mostly retrospective studies found a diagnostic yield of 90%, a sensitivity of 99% and a specificity of 85%, <b>3%</b> complications with bleeding in 1% (two patients needing embolisation) and a change in management after biopsy in 39% (Mjaess et al., Eur Urol 2026).'),
    ('biopsie', 'nl', '<b>Moleculaire adequaatheid is de nieuwe beperkende factor.</b>',
     ' In de prospectieve MOSCATO-01-studie (334 patiënten met een beeldgeleide biopsie) slaagde de moleculaire analyse bij 87% en nam de tumorcellulariteit toe met het aantal monsters (p&lt;0,0001), terwijl de naalddikte er niet mee samenhing (Tacher et al., Eur J Cancer 2016).'),
    ('biopsie', 'en', '<b>Molecular adequacy is the new limiting factor.</b>',
     ' In the prospective MOSCATO-01 study (334 patients with an image-guided biopsy) molecular analysis succeeded in 87% and tumour cellularity increased with the number of samples (p&lt;0.0001), whereas needle size was not associated with it (Tacher et al., Eur J Cancer 2016).'),
]

# ---------------------------------------------------------------- gezien.json: (doi of None, pmid, kaart, besluit, reden)
BESLUITEN = [
 ('10.1016/j.eururo.2026.07.002', '42498608', 'biopsie', 'opgenomen', 'hoort bij biopsie, niet bij tumorbloeding: meta-analyse 103 studies nierbiopsie (opbrengst 90%, sensitiviteit 99%, complicaties 3%, bloeding 1%, beleidswijziging 39%); groter dan Stokes et al. (BJU Int 2025, 21 cohorten); latest en resultaatregel nier aangevuld'),
 ('10.1007/s00261-026-05859-6', '42972079', 'adrenal-ablatie', 'gezien_archief', 'hoort bij adrenal-ablatie: narratieve review over biopsie, veneuze sampling, ablatie en embolisatie bij bijnierziekte, grotendeels benigne en functionele indicaties, zonder eigen getallen; screening als rct onjuist; de meta-analyses op adrenal-ablatie (JVIR 2020, Videosurgery 2022) en Xie et al. (Eur Radiol 2026) geven het bewijs'),
 ('10.1016/j.clinimag.2026.110994', '43019855', 'histotripsie', 'opgenomen', 'hoort bij histotripsie: narratieve review veiligheid hepatische histotripsie, vasculair schadesignaal (pseudoaneurysma, bloeding); als overzichtsartikel in latest zonder eigen getallen; de primaire multicentrische serie met 139 patienten staat niet in het archief (signalering)'),
 ('10.1016/j.jvir.2022.04.032', '35504435', 'cca-biliair', 'afgewezen', 'hoort bij cca-biliair (PTBD), niet effusie-drainage: zwak bewijs, case-controlanalyse in gemengde benigne en maligne populatie, risicomodel zonder onderscheidend vermogen (AUC 0,56) en inconsistente rapportage (OR -5,5)'),
 ('10.5173/ceju.2022.125', '36381158', 'rcc-ablatie', 'gezien_archief', 'hoort bij rcc-ablatie: kleine single-center serie cryotherapie (67), gemengde toegang, recidief 22,5%; grotere prospectieve en vergelijkende studies en meta-analyses (Radiology 2020, Lancet Oncol 2025) op rcc-ablatie'),
 ('10.1007/s00261-021-03182-w', '34169336', 'rcc-ablatie', 'afgewezen', 'hoort bij rcc-ablatie (iatrogene bloeding na cryoablatie, geen tumorbloeding): zwak bewijs, 23 gematchte paren, alleen nierfunctie'),
 ('10.2147/ott.s186721', '30863100', 'ire-pancreas', 'gezien_archief', 'hoort bij ire-pancreas: single-center serie (54), niet gerandomiseerde vergelijking IRE met en zonder chemotherapie; PANFIRE-2 (Radiology 2019) en Martin et al. (Ann Surg 2015, 200) laten het beter zien'),
 (None, '28673383', 'wervel-embolisatie', 'gezien_archief', 'hoort bij wervel-embolisatie: samenvatting van proefschrift zonder getallen; de onderliggende RCT (Clausen et al., JVIR 2015) staat al op wervel-embolisatie'),
 ('10.1007/s00117-016-0202-y', '28130580', 'rcc-ablatie', 'afgewezen', 'geen getallen: narratief overzicht (Duits), screening als rct onjuist'),
 ('10.18632/oncotarget.14281', '28036272', 'hcc-tace', 'afgewezen', 'zwak bewijs: 30 patienten, gemengd HCC en metastasen, alleen respons na 1 maand'),
 ('10.1016/j.ejca.2016.02.006', '27017289', 'biopsie', 'opgenomen', 'hoort bij biopsie: prospectief MOSCATO-01 (334 biopsieen), moleculaire analyse geslaagd bij 87%, cellulariteit stijgt met aantal monsters (p<0,0001), complicaties 5%; latest en resultaatregel moleculaire adequaatheid aangevuld'),
 ('10.1186/s12894-015-0118-2', '26710923', None, 'afgewezen', 'geen kaart: angiomyolipoom van de nier (benigne); IPD-analyse met meer reinterventies na embolisatie'),
 ('10.1148/radiol.2015141153', '26053308', 'long-ablatie', 'gezien_archief', 'hoort bij long-ablatie: kleine fase II (33 patienten) RFA met meerdere elektroden; grotere prospectieve studies (RAPTURE, Lancet Oncol 2008) en RCT op long-ablatie'),
 ('10.1371/journal.pone.0111657', '25365519', 'biopsie', 'gezien_archief', 'hoort bij biopsie: niche (miltbiopsie bij verdenking lymfoom, 39 patienten); bloedingsrisico na miltbiopsie staat er via Weilert et al. (BMC Med Imaging 2026)'),
 ('10.1136/neurintsurg-2012-010542', '23268473', 'wervel-embolisatie', 'afgewezen', 'geen getallen: retrospectieve serie Onyx-embolisatie, overwegend meningeomen en paragangliomen, zonder bloedverlies of vergelijking'),
 ('10.1017/s0022215109992726', '20067650', None, 'afgewezen', 'geen kaart: juveniel angiofibroom (benigne); bovendien klein (23)'),
 ('10.1089/end.2010.0223', '20919915', None, 'afgewezen', 'geen kaart: angiomyolipoom van de nier (benigne), actieve surveillance'),
 (None, '20517264', None, 'afgewezen', 'geen kaart: beschrijvende serie interventies rond levertransplantatie, geen uitkomstmaten'),
 ('10.1097/iop.0b013e318192a27e', '19273921', None, 'afgewezen', 'geen oncologie: benigne intraossaal hemangioom, casuistiek met literatuuroverzicht'),
 ('10.2298/aci0904209m', '20420022', None, 'afgewezen', 'geen oncologie: myomen'),
 ('10.1016/j.juro.2008.09.014', '19012908', None, 'afgewezen', 'buiten IR: laparoscopische partiele nefrectomie'),
 ('10.1007/s00330-008-0933-x', '18389249', None, 'afgewezen', 'geen kaart: endovasculaire fiduciaalmarkers voor stereotactische radiotherapie; bovendien klein (25)'),
 ('10.1111/j.1464-410x.2008.08113.x', '19007376', None, 'afgewezen', 'buiten IR: autologe vaccinatie niercelcarcinoom'),
 ('10.1016/j.eururo.2008.04.025', '18440125', None, 'afgewezen', 'geen kaart: embolisatie van angiomyolipoom van de nier (benigne)'),
 ('10.1111/j.1365-2036.2007.03351.x', '17555421', None, 'afgewezen', 'geen oncologie: endoscopische behandeling van fundusvarices'),
 ('10.1080/00365540600993285', '17366025', None, 'afgewezen', 'geen oncologie: endocarditis'),
 ('10.1164/rccm.200609-1362oc', '17332480', None, 'afgewezen', 'geen oncologie: cryptogene hemoptoe'),
 (None, '17507893', 'tumorbloeding', 'gezien_archief', 'retrospectief (73) palliatieve nierembolisatie met enbucrilaat bij niercelcarcinoom, hematurie verdwenen bij alle behandelde patienten, migratie van embolisatiemateriaal 10%; de meta-analyse van Wright et al. (Abdom Radiol 2022) op de pagina laat het beter zien; screening als prospectief onjuist'),
 ('10.1001/archsurg.141.2.191', '16490898', 'tumorbloeding', 'gezien_archief', 'systematische review geruptureerd HCC tot 2004 met alleen spreidingen; de meta-analyses van Ma et al. (Iran J Radiol 2023) en Wang et al. (Front Oncol 2022) op de pagina laten het beter zien'),
 ('10.1111/j.1464-410x.2006.06653.x', '17166242', None, 'afgewezen', 'geen kaart: nierarterie-embolisatie met gemengde indicaties, vooral preoperatief; screening als rct onjuist'),
 ('10.1097/01.rvi.0000231953.91787.af', '16923975', None, 'afgewezen', 'geen oncologie: myomen'),
 ('10.1259/bjr/33521596', '17038412', 'hcc-tace', 'afgewezen', 'zwak bewijs: retrospectieve selectie van 50 patienten TACE plus 3D-radiotherapie, ouder tijdperk; de meta-analyse van RCTs (Cancer 2025) staat op hcc-tace'),
 ('10.1007/s00270-004-0227-x', '15959698', 'tumorbloeding', 'gezien_archief', 'prospectief (70) BAE met microsferen, niet maligniteitsspecifiek; BAE in het algemeen staat beter op de pagina via CIRSE 2022 en de meta-analyse van Tao et al. (6032)'),
 ('10.1007/s00117-004-1035-7', '15048557', 'rcc-ablatie', 'afgewezen', 'geen getallen: narratief overzicht (Duits), screening als rct onjuist'),
 ('10.1016/j.jvs.2003.10.036', '14718809', None, 'afgewezen', 'geen oncologie: EVAR'),
 ('10.1007/s00270-003-0147-1', '15383854', 'wervel-embolisatie', 'afgewezen', 'zwak bewijs: niet-gerandomiseerde vergelijking van embolisatiemiddelen (49), bloedverlies afgeleid uit Hb-daling'),
 ('10.1007/s00330-003-1990-9', '14564470', 'hcc-ablatie', 'gezien_archief', 'hoort bij hcc-ablatie: complicatieserie RFA met expandeerbare naald (166) uit 2003; ouder tijdperk, complicaties van ablatie staan op hcc-ablatie'),
 (None, '12525583', None, 'afgewezen', 'geen oncologie: DIPS bij portale hypertensie'),
 ('10.2214/ajr.180.6.1801577', '12760924', None, 'afgewezen', 'geen oncologie: hemoptoe bij benigne oorzaken (1 van 76 longcarcinoom)'),
 ('10.1055/s-2003-45270', '14655084', 'tumorbloeding', 'afgewezen', 'zwak bewijs: gemengde indicaties, slechts 8 patienten met hematurie, geen uitkomst per indicatie'),
]


def main():
    titels = {}
    import glob
    for f in sorted(glob.glob('data/archief/screening/*.json')) + ['data/archief/gemist.json']:
        for it in json.load(open(f))['items']:
            if it.get('doi'):
                titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
            if it.get('pmid'):
                titels.setdefault('pmid:' + str(it['pmid']), it['titel'].rstrip('.'))

    d = json.load(open('content.json'))
    wijz = []
    for p in PUBS:
        c = d['cards'][p['kaart']]
        bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
        url = 'https://doi.org/' + p['doi']
        if norm(url) in bestaand or any(r[0].lower() == p['titel'].lower() for k in ('core', 'latest') for r in c['nl'][k]):
            continue
        venue = f"{p['tijdschrift']} · {p['jaar']}"
        c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
        c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
        wijz.append(p['kaart'] + ' pub ' + p['doi'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for kaart, taal, begin, extra in AANVULLEN:
        lst = d['cards'][kaart][taal]['results']
        idx = [i for i, x in enumerate(lst) if isinstance(x, str) and x.startswith(begin)]
        if not idx:
            sys.exit(f'ANKER NIET GEVONDEN: {kaart}/results/{taal}: {begin[:60]}')
        i = idx[0]
        if extra.strip() in lst[i]:
            continue
        lst[i] = lst[i].rstrip() + extra
        wijz.append(f'{kaart}/results/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al_doi = {(x.get('doi') or '').lower() for x in g}
    al_pmid = {str(x.get('pmid')) for x in g if x.get('pmid')}
    n = 0
    for doi, pmid, kaart, besluit, reden in BESLUITEN:
        if (doi and doi.lower() in al_doi) or (pmid and pmid in al_pmid):
            continue
        rec = {}
        if doi:
            rec['doi'] = doi
        rec['pmid'] = pmid
        rec.update({'titel': titels.get((doi or '').lower()) or titels.get('pmid:' + pmid, ''), 'datum': DATUM, 'kaart': kaart,
                    'besluit': besluit, 'reden': reden, 'bron': 'archief'})
        g.append(rec); n += 1
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    # bestaande publicaties op biopsie, nagekeken in data/bronnen/abstracts.json: geen groottecriterium voor insluiting
    for u in ['link.springer.com/article/10.1007/s00330-016-4357-8', 'journals.plos.org/plosone/article?id=10.1371/journal.pone.0323695',
              'link.springer.com/article/10.1007/s00330-022-09011-y', 'doi.org/10.3390/cancers13225659',
              'doi.org/10.1016/j.ejrad.2026.113344', 'link.springer.com/article/10.1007/s00330-024-10663-1',
              'link.springer.com/article/10.1007/s00270-026-04407-5', 'link.springer.com/article/10.1007/s44343-025-00015-1',
              'link.springer.com/article/10.1007/s00270-017-1861-4']:
        pc['pubs'].setdefault(u, {'geen': True, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN), 'nieuw vastgelegd:', n)
    from collections import Counter
    print(Counter(b[3] for b in BESLUITEN))


if __name__ == '__main__':
    main()
