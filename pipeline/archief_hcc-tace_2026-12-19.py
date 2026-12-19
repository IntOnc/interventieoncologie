#!/usr/bin/env python3
# Archiefronde 2026-12-19, kaart hcc-tace (werker 5), open niveau-A-items 2025 (40 hoogst scorende).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2025.json.
import json, re, sys

DATUM = '2026-12-19'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest',
         titel='Ethiodized Oil-based Transarterial Chemoembolization for Hepatocellular Carcinoma: Randomized Clinical Trial of Anhydrous Cisplatin Suspension versus Cisplatin Emulsion',
         tijdschrift='Radiology', jaar=2025, doi='10.1148/radiol.242982', sk=202501, auteur='Yu et al.',
         score={'d': 'rct', 'n': 77, 'mc': 1, 'cmp': 1, 't': 'A'},
         vs=[], vsreden='twee cTACE-bereidingen met cisplatine, geen vergelijking tussen behandelingen',
         nl='<b>Opzet:</b> prospectieve gerandomiseerde trial in drie ziekenhuizen in Hongkong (2016 tot 2023) bij 77 patiënten met HCC: lipiodol-TACE met een watervrije cisplatinesuspensie (4 mL lipiodol met 20 mg cisplatinepoeder) tegen de gebruikelijke waterige cisplatine-emulsie, twee tot drie sessies met 2 maanden ertussen. Primaire eindpunten: complete tumorrespons en ernstige bijwerkingen. <b>Resultaten:</b> complete respons na 6 maanden 90% (35 van 39) versus 47% (18 van 38; p<0,001); ernstige bijwerkingen 2,3% versus 5,2% van de procedures (p=0,21); mediane progressievrije overleving 21,1 versus 10,4 maanden (HR 0,35; p<0,001) en mediane totale overleving 53,3 versus 36,0 maanden (HR 0,32; p=0,004). <b>Betekenis:</b> een sterk signaal dat de bereiding van het cytostaticum in cTACE ertoe doet; wel een kleine trial, overleving was een secundair eindpunt, de respons werd beoordeeld met CT en angiografie tijdens de volgende sessie, en de controle-arm (cisplatine-emulsie) is buiten Azië niet de gangbare cTACE.',
         en='<b>Design:</b> prospective randomised trial in three hospitals in Hong Kong (2016 to 2023) of 77 patients with HCC: ethiodized oil-based TACE with an anhydrous cisplatin suspension (4 mL ethiodized oil with 20 mg cisplatin powder) versus the conventional aqueous cisplatin emulsion, two to three sessions 2 months apart. Primary end points: complete tumour response and severe adverse events. <b>Results:</b> complete response at 6 months 90% (35 of 39) versus 47% (18 of 38; p<0.001); serious adverse events 2.3% versus 5.2% of procedures (p=0.21); median progression-free survival 21.1 versus 10.4 months (HR 0.35; p<0.001) and median overall survival 53.3 versus 36.0 months (HR 0.32; p=0.004). <b>Meaning:</b> a strong signal that the preparation of the cytotoxic agent in cTACE matters; however a small trial, survival was a secondary end point, response was assessed with CT and angiography at the next session, and the control arm (cisplatin emulsion) is not the usual cTACE outside Asia.',
         pop={'geen': True, 'door': DOOR}),
    dict(lijst='latest',
         titel='Efficacy of Transarterial Chemoembolization Combined with Tyrosine Kinase Inhibitors for Hepatocellular Carcinoma: A Systematic Review and Meta-Analysis',
         tijdschrift='Cancers', jaar=2025, doi='10.3390/cancers17132110', sk=202507, auteur='Peng et al.',
         score={'d': 'meta_rct', 'cmp': 1, 't': 'C'},
         vs=['tace+systemisch', 'tace'], vsreden='TACE plus tyrosinekinaseremmer tegen TACE alleen, meta-analyse van RCT\'s',
         nl='<b>Opzet:</b> systematische review en meta-analyse van 14 gerandomiseerde trials die TACE plus een tyrosinekinaseremmer vergeleken met TACE alleen bij HCC, overwegend intermediair stadium; het totale aantal patiënten staat niet in het abstract. <b>Resultaten:</b> langere progressievrije overleving (HR 0,74; 95% BI 0,59 tot 0,93; p=0,01; I² 87%) en hogere objectieve respons (RR 1,29), maar geen significant langere totale overleving (HR 0,84; 95% BI 0,69 tot 1,03; p=0,10; I² 65%) en geen hogere ziektecontrole (RR 1,05). In de subgroep met hepatitis B wel een langere totale overleving (HR 0,67; 95% BI 0,51 tot 0,88), niet bij hepatitis C of zonder virale oorzaak. <b>Betekenis:</b> de meest complete gepoolde analyse van alleen tyrosinekinaseremmers bovenop TACE: winst in progressievrije overleving zonder aangetoonde overlevingswinst; grote heterogeniteit, en de subgroepbevinding bij hepatitis B is hypothesevormend.',
         en='<b>Design:</b> systematic review and meta-analysis of 14 randomised trials comparing TACE plus a tyrosine kinase inhibitor with TACE alone in HCC, mostly intermediate stage; the total number of patients is not given in the abstract. <b>Results:</b> longer progression-free survival (HR 0.74; 95% CI 0.59 to 0.93; p=0.01; I² 87%) and higher objective response (RR 1.29), but no significantly longer overall survival (HR 0.84; 95% CI 0.69 to 1.03; p=0.10; I² 65%) and no higher disease control (RR 1.05). In the hepatitis B subgroup overall survival was longer (HR 0.67; 95% CI 0.51 to 0.88), not in hepatitis C or non-viral disease. <b>Meaning:</b> the most complete pooled analysis of tyrosine kinase inhibitors alone added to TACE: a progression-free survival gain without proven survival benefit; high heterogeneity, and the hepatitis B subgroup finding is hypothesis-generating.',
         vgl_nl='Veertien gerandomiseerde trials: langere progressievrije overleving met een tyrosinekinaseremmer erbij (HR 0,74), maar geen significant langere totale overleving (HR 0,84; 95%-BI 0,69 tot 1,03).',
         vgl_en='Fourteen randomised trials: longer progression-free survival with a tyrosine kinase inhibitor added (HR 0.74), but no significantly longer overall survival (HR 0.84; 95% CI 0.69 to 1.03).',
         pop={'geen': True, 'door': DOOR}),
]

AFKORTINGEN = {}

# (pad, taal, oude tekst (deel), nieuwe tekst (deel))
VERVANG = [
    # 1. results: cytostaticum en bereiding in cTACE
    (('results',), 'nl',
     '10,8 versus 8,7 maanden (HR 0,61; p=0,002) (Liu et al., Radiology 2025).',
     '10,8 versus 8,7 maanden (HR 0,61; p=0,002) (Liu et al., Radiology 2025). Ook de bereiding telt mee: in een kleine gerandomiseerde trial uit Hongkong (77 patiënten) gaf cTACE met een watervrije cisplatinesuspensie in lipiodol vaker complete respons na 6 maanden dan de gebruikelijke waterige cisplatine-emulsie (<b>90% versus 47%</b>; p<0,001) en, als secundair eindpunt, een langere mediane totale overleving (53,3 versus 36,0 maanden; HR 0,32; p=0,004) (Yu et al., Radiology 2025).'),
    (('results',), 'en',
     '10.8 versus 8.7 months (HR 0.61; p=0.002) (Liu et al., Radiology 2025).',
     '10.8 versus 8.7 months (HR 0.61; p=0.002) (Liu et al., Radiology 2025). The preparation also matters: in a small randomised trial from Hong Kong (77 patients) cTACE with an anhydrous cisplatin suspension in ethiodized oil gave more complete responses at 6 months than the conventional aqueous cisplatin emulsion (<b>90% versus 47%</b>; p<0.001) and, as a secondary end point, longer median overall survival (53.3 versus 36.0 months; HR 0.32; p=0.004) (Yu et al., Radiology 2025).'),
    # 2. vgl_sam: tyrosinekinaseremmers apart
    (('vgl_sam', 'tace+systemisch|tace'), 'nl',
     'vond wel een langere totale overleving (HR 0,83; Liu et al.).',
     'vond wel een langere totale overleving (HR 0,83; Liu et al.). Beperkt tot tyrosinekinaseremmers vond een meta-analyse van 14 gerandomiseerde trials alleen een langere progressievrije overleving (HR 0,74), zonder significant langere totale overleving (HR 0,84; 95%-BI 0,69 tot 1,03), bij grote heterogeniteit (Peng et al.).'),
    (('vgl_sam', 'tace+systemisch|tace'), 'en',
     'did find longer overall survival (HR 0.83; Liu et al.).',
     'did find longer overall survival (HR 0.83; Liu et al.). Restricted to tyrosine kinase inhibitors, a meta-analysis of 14 randomised trials found only longer progression-free survival (HR 0.74), without significantly longer overall survival (HR 0.84; 95% CI 0.69 to 1.03), with high heterogeneity (Peng et al.).'),
]

BESLUITEN = {
 '10.1148/radiol.242982': ('opgenomen', 'RCT 3 centra Hongkong (77; screening n 153 onjuist): watervrije cisplatinesuspensie tegen cisplatine-emulsie in cTACE, complete respons 90% tegen 47%, OS 53,3 tegen 36,0 mnd (HR 0,32, secundair); latest en zin in results bij keuze cytostaticum'),
 '10.3390/cancers17132110': ('opgenomen', 'meta-analyse 14 RCT TACE plus TKI tegen TACE: PFS HR 0,74, OS HR 0,84 niet significant; meest complete TKI-specifieke RCT-meta, nuanceert Liu (HR 0,83); latest, zin in vgl_sam en vgl_res. Totaal n niet in abstract'),
 '10.1177/17562848251396424': ('gezien_archief', 'dubbel: meta-analyse van 3 fase 3-trials (EMERALD-1, LEAP-012, TALENTACE), volledig vervat in Trovato et al. (ESMO Gastrointest Oncol 2026, 5 fase 3-trials) en Liu et al. (Liver Cancer 2026, 10 RCT) op de pagina'),
 '10.1159/000546697': ('gezien_archief', 'netwerkmeta 16 RCT eerstelijn gevorderd HCC; TACE plus lenvatinib-schatting (HR 0,41 tegen sorafenib) rust op een trial (LAUNCH), die al op de pagina staat'),
 '10.3389/fimmu.2025.1577614': ('gezien_archief', 'staat al op de pagina (latest, frontiersin-link); alleen nog niet in gezien.json'),
 '10.1186/s12885-025-15449-2': ('afgewezen', 'zwak bewijs: eenarmige proportionele meta-analyse conversie/neoadjuvante therapie, gemengde combinaties (ICI, TKI, TACE of HAIC); geen TACE-specifieke vergelijking'),
 '10.1186/s12967-025-06624-x': ('afgewezen', 'zwak bewijs: kleine open-label RCT (72) met niet-gangbare orale cocktail (thalidomide, carmofur, mylabris) na cTACE; geen plaats in richtlijnen'),
 '10.1097/md.0000000000044332': ('afgewezen', 'zwak bewijs: Bayesiaanse netwerkmeta Chinese patentgeneesmiddelen plus TACE, uitsluitend indirecte vergelijkingen'),
 '10.1007/s00432-025-06233-7': ('afgewezen', 'zwak bewijs: netwerkmeta van 56 overwegend observationele studies over volgorde van behandelingen, alleen SUCRA-rangordes'),
 '10.3892/ol.2025.15206': ('afgewezen', 'buiten kaart: eenarmige meta-analyse immuuntherapie plus radiotherapie bij gevorderd HCC'),
 '10.3389/fmed.2025.1692417': ('gezien_archief', 'netwerkmeta adjuvante therapie na resectie (45 studies); geen TACE-specifieke effectgrootte in abstract; de adjuvante TACE-RCT (Hepatology 2025) staat op de pagina'),
 '10.3389/fimmu.2025.1573834': ('gezien_archief', 'meta-analyse 9 overlappende Chinese PSM-cohorten (2119) TACE plus immuun-doelgerichte therapie tegen alleen systemisch; geen getallen in abstract; LAUNCH en gecorrigeerde multicentercohorten staan op de pagina'),
 '10.1186/s12876-025-04321-z': ('afgewezen', 'prognostische marker (GGT) na TACE, geen vraag over de behandeling'),
 '10.1111/liv.70347': ('afgewezen', 'zwak bewijs: RCT 82 patienten met fucoidan als supplement, surrogaateindpunt (ziektecontrole), geen overleving'),
 '10.1038/s41598-025-25728-4': ('afgewezen', 'zwak bewijs: eencentrum-RCT (210) met envelopmethode, PFS/OS als gemiddelde plus of min SD gerapporteerd; TACE in beide armen, vraag is toevoeging sintilimab'),
 '10.3748/wjg.v31.i31.109630': ('gezien_archief', 'kleine RCT (56) NAC tegen dexamethason bij postembolisatiesyndroom; ondersteunende zorg buiten de kernvraag, consistent met eerdere besluiten (ajco.70127, tcr-2025-1-2815)'),
 '10.1038/s41416-025-03022-4': ('gezien_archief', 'RCT (101) vitamine K bij TACE: ORR 96,0% tegen 82,4%, PFS HR 0,55; surrogaateindpunten, ondersteunende medicatie zonder plaats in richtlijnen'),
 '10.1097/cji.0000000000000566': ('afgewezen', 'dubbel en zwak bewijs: pooling van 76 overwegend eenarmige studies TACE of HAIC plus ICI en angiogeneseremmer; RCT-metas op de pagina zijn sterker'),
 '10.1186/s12876-025-04169-3': ('gezien_archief', 'meta-analyse 5 studies (400) profylactische dexamethason bij postembolisatiesyndroom; ondersteunende zorg buiten de kernvraag, consistent met eerdere besluiten'),
 '10.1186/s12885-025-14879-2': ('afgewezen', 'zwak bewijs: retrospectief tweecentrum (87), DEB-TACE plus donafenib met of zonder HAIC (screening rct onjuist)'),
 '10.4240/wjgs.v17.i10.105360': ('afgewezen', 'zwak bewijs: als gerandomiseerd beschreven studie met ongelijke armen (48 tegen 40, 80 gerandomiseerd tegen 88 ingesloten), OS niet bereikt; methode onduidelijk'),
 '10.1016/j.radonc.2025.111260': ('afgewezen', 'retrospectief, macrovasculaire invasie (buiten indicatie pagina), TACE plus RT tegen kleine niet-gecorrigeerde groepen'),
 '10.3389/fonc.2025.1489450': ('afgewezen', 'prognostisch model (111) na DEB-TACE, geen vraag over de behandeling (screening rct onjuist)'),
 '10.1007/s12672-025-02501-7': ('afgewezen', 'zwak bewijs: cinobufacine (TCM) plus westerse behandeling, surrogaateindpunten; niet TACE-specifiek'),
 '10.1186/s12876-025-03949-1': ('afgewezen', 'prognostische marker (ALRI) na TACE'),
 '10.4251/wjgo.v17.i11.111814': ('afgewezen', 'predictiemodel TACE plus lenvatinib, geen vraag over de behandeling'),
 '10.21037/jgo-2025-431': ('afgewezen', 'zwak bewijs: eenarmige pooling 6 studies (336) TKI plus sintilimab plus TACE'),
 '10.21037/tcr-24-1521': ('afgewezen', 'zwak bewijs: retrospectief eencentrum (174) met predictiemodel, niet gecorrigeerd'),
 '10.3390/diagnostics15111380': ('afgewezen', 'narratieve review intra-arteriele CEUS bij TACE, geen getallen (screening rct onjuist)'),
 '10.1177/17588359251323199': ('afgewezen', 'narratieve review immuuntherapie HCC, buiten kaart (screening rct onjuist)'),
 '10.1159/000546337': ('afgewezen', 'zwak bewijs: 17 overlappende Chinese observationele studies TACE-TKI met of zonder ICI; OS-HR 0,37 onwaarschijnlijk groot, consistent met afwijzing 10.1080/00365521.2025.2479193'),
 '10.21037/hbsn-2025-115': ('gezien_archief', 'meta-analyse 14 studies HAIC tegen TACE bij gevorderd HCC (OS HR 0,51, geen BI in abstract); gevorderd HCC buiten de indicatie van de pagina, hoort bij haic-hcc; RCT HAIC tegen TACE (JNCC 2026) staat op de pagina'),
 '10.1186/s12876-025-03980-2': ('gezien_archief', 'Bayesiaanse netwerkmeta 40 RCT interventionele strategieen, eindpunten DCR en 1/2-jaarsoverleving als OR; TACE plus ablatie staat sterker op de pagina via TORCH (JAMA Oncol 2026) en Peng (JCO 2013)'),
 '10.1016/j.ejso.2025.111178': ('gezien_archief', 'umbrella review 127 meta-analyses; 87,5% van de uitkomsten laag of zeer laag bewijs; geen nieuwe primaire data'),
 '10.20452/wiitm.2025.17931': ('afgewezen', 'zwak bewijs: 5 Chinese studies TACE plus 125I-zaadjes, publicatiebias op ORR en OS, geen effectgroottes in abstract'),
 '10.2147/itt.s543741': ('afgewezen', 'zwak bewijs: eenarmige fase 2 (30), BCLC C'),
 '10.3389/fmed.2025.1567137': ('afgewezen', 'zwak bewijs: netwerkmeta Chinese kruideninjecties plus TACE, immuunmarkers als eindpunt'),
 '10.4103/jcrt.jcrt_1954_24': ('afgewezen', 'zwak bewijs: Chinese materia medica plus TACE, ontstekingsmarkers als eindpunt'),
 '10.1038/s41598-025-23027-6': ('afgewezen', 'buiten indicatie: portatrombose, netwerkmeta 10 observationele studies van triple therapie'),
 '10.1186/s12876-025-03851-w': ('gezien_archief', 'meta-analyse 7 studies ballon-occlusie-TACE, alleen p-waarden voor respons (surrogaat), meer postembolisatiesyndroom; consistent met eerdere besluiten B-TACE'),
}


def zet(c, pad, taal, waarde=None):
    obj = c[taal]
    for p in pad[:-1]:
        obj = obj[p]
    if waarde is None:
        return obj[pad[-1]]
    obj[pad[-1]] = waarde


def main():
    titels = {}
    for it in json.load(open('data/archief/screening/2025.json'))['items']:
        if (it.get('doi') or '').lower() in BESLUITEN:
            titels.setdefault(it['doi'].lower(), it['titel'].rstrip('.'))
    d = json.load(open('content.json'))
    c = d['cards'][KAART]
    wijz = []

    bestaand = {norm(r[2]) for k in ('guides', 'core', 'latest', 'ongoing') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        if norm(url) not in bestaand:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], p['score']])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], p['score']])
            wijz.append('pub ' + p['doi'])
        if p.get('vgl_nl'):
            c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
            c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
    for k, v in AFKORTINGEN.items():
        d['afkortingen'].setdefault(k, v)

    for pad, taal, oud, nieuw in VERVANG:
        cur = zet(c, pad, taal)
        if isinstance(cur, str):
            if nieuw in cur:
                continue
            if oud not in cur:
                sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
            zet(c, pad, taal, cur.replace(oud, nieuw, 1))
        else:
            if any(nieuw in x for x in cur if isinstance(x, str)):
                continue
            for i, x in enumerate(cur):
                if isinstance(x, str) and oud in x:
                    cur[i] = x.replace(oud, nieuw, 1)
                    break
            else:
                sys.exit(f'ANKER NIET GEVONDEN: {pad}/{taal}: {oud[:60]}')
        wijz.append(f'{"/".join(pad)}/{taal}')

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    for doi, (besluit, reden) in BESLUITEN.items():
        if doi.lower() in al:
            continue
        g.append({'doi': doi, 'titel': titels.get(doi.lower(), ''), 'datum': DATUM, 'kaart': KAART,
                  'besluit': besluit, 'reden': reden, 'bron': 'archief'})
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    # bestaande publicatie op de pagina zonder correctie: narratief overzicht, geen groottecriterium
    pc['pubs'].setdefault('cancertreatmentreviews.com/article/s0305-7372(18)30194-4/pdf', {'geen': True, 'door': DOOR})
    json.dump(pc, open('pipeline/populatie-correcties.json', 'w'), ensure_ascii=False, indent=1)

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(BESLUITEN))


if __name__ == '__main__':
    main()
