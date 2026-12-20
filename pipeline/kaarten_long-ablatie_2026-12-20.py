#!/usr/bin/env python3
"""Kaartenronde 2026-12-20, werker 1: long-ablatie. Herdraaibaar (idempotent)."""
import json, os, re

R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATUM = '2026-12-20'
K = 'long-ablatie'
TMP = '/tmp/claude-0/-home-claude-interventieoncologie/cd351973-43ef-5e1d-9de3-24ba5e190732/scratchpad/w1tmp/nieuw_long.json'


def laad(p):
    with open(os.path.join(R, p), encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, d):
    pad = os.path.join(R, p)
    nl_eind = open(pad, encoding='utf-8').read().endswith('\n')
    with open(pad, 'w', encoding='utf-8') as f:
        json.dump(d, f, ensure_ascii=False, indent=1)
        if nl_eind:
            f.write('\n')


def norm(u):
    return re.sub(r'^https?://(www\.|dx\.)?', '', u.lower()).rstrip('/')


d = laad('content.json')
nl = d['cards'][K]['nl']
en = d['cards'][K]['en']
tA = set(d['tijdschriften']['A']); tB = set(d['tijdschriften']['B'])
def klasse(j):
    return 'A' if j in tA else ('B' if j in tB else 'C')

# ---------- 1. Nieuwe publicaties (latest) ----------
nieuw = [
    dict(
        titel='Microwave ablation treatment for medically inoperable stage I non-small cell lung cancers: long-term results',
        blad='European Radiology', jaar_nl='2022', jaar_en='2022', url='https://doi.org/10.1007/s00330-022-08615-8', sk=202201,
        bk={'d': 'retro', 'n': 105, 'mc': 1, 'cmp': 0},
        nl='<b>Opzet:</b> multicentrisch retrospectief cohort (2011 tot 2016) van 105 medisch inoperabele patiënten met histologisch bewezen NSCLC stadium I, behandeld met CT-geleide microwave-ablatie; gemiddelde tumordiameter 2,4 cm (0,9 tot 4,0 cm), mediane follow-up 54,8 maanden. <b>Resultaten:</b> totale overleving 99% na 1 jaar, 75,6% na 3 jaar en 54,1% na 5 jaar (mediaan 64,2 maanden); kankerspecifieke overleving na 5 jaar 60,9% en ziektevrije overleving 42,7%. Stadium IB deed het slechter dan IA (mediane overleving 37,3 tegen 89,8 maanden; HR 8,64). <b>Kanttekening:</b> geen vergelijkingsarm; lokale controle staat niet apart in het abstract.',
        en='<b>Design:</b> multicentre retrospective cohort (2011 to 2016) of 105 medically inoperable patients with histologically proven stage I NSCLC treated with CT-guided microwave ablation; mean tumour diameter 2.4 cm (0.9 to 4.0 cm), median follow-up 54.8 months. <b>Results:</b> overall survival 99% at 1 year, 75.6% at 3 years and 54.1% at 5 years (median 64.2 months); 5-year cancer-specific survival 60.9% and disease-free survival 42.7%. Stage IB did worse than IA (median overall survival 37.3 versus 89.8 months; HR 8.64). <b>Caveat:</b> no comparison arm; local control is not reported separately in the abstract.',
        pop={'gmed': 2.4, 'bewijs': ['the mean diameter of all lesions was 2.40 cm (range: 0.9-4.0 cm)']},
    ),
    dict(
        titel='Microwave Ablation of Colorectal Pulmonary Metastases Offers Excellent Local Tumor Control and Can Prolong Time Off Chemotherapy',
        blad='CardioVascular and Interventional Radiology', jaar_nl='2025', jaar_en='2025', url='https://doi.org/10.1007/s00270-025-04036-4', sk=202501,
        bk={'d': 'retro', 'n': 225, 'mc': 0, 'cmp': 0},
        nl='<b>Opzet:</b> retrospectieve single-centerstudie (2011 tot 2021) van 225 patiënten met oligometastatische of oligoprogressieve colorectale longmetastasen; 720 metastasen in 400 microwavesessies, gemiddelde grootte 0,9 cm. <b>Resultaten:</b> lokale tumorprogressievrije overleving 91,9%, 85,9% en 81,5% na 1, 2 en 3 jaar; korter bij tumoren van 1 cm of groter, tegen de pleura en bij een CEA van 10 ng/mL of hoger (alle p<0,001). 74,7% kreeg minstens twee maanden geen chemotherapie; mediane chemotherapievrije overleving 12 maanden, 34,4 tegen 4,0 maanden bij ziekte beperkt tot de long tegen ook daarbuiten (p<0,001). Mediane overleving 47 maanden. <b>Kanttekening:</b> zeer kleine metastasen in een geselecteerde groep; de overleving weerspiegelt vooral de selectie.',
        en='<b>Design:</b> single-centre retrospective study (2011 to 2021) of 225 patients with oligometastatic or oligoprogressive colorectal pulmonary metastases; 720 metastases in 400 microwave sessions, mean size 0.9 cm. <b>Results:</b> local tumour progression-free survival 91.9%, 85.9% and 81.5% at 1, 2 and 3 years; shorter for tumours of 1 cm or larger, pleural-based tumours and CEA of 10 ng/mL or higher (all p<0.001). 74.7% had no chemotherapy for at least two months; median chemotherapy-free survival 12 months, 34.4 versus 4.0 months for lung-only versus additional extrapulmonary disease (p<0.001). Median overall survival 47 months. <b>Caveat:</b> very small metastases in a selected group; survival mainly reflects selection.',
        pop={'gmed': 0.9, 'bewijs': ['Mean treated tumor size was 0.9 cm.']},
    ),
    dict(
        titel='Minimal ablative margin as a key predictor of local tumor progression after percutaneous lung tumor ablation',
        blad='British Journal of Radiology', jaar_nl='okt 2026', jaar_en='Oct 2026', url='https://doi.org/10.1093/bjr/tqag260', sk=202610,
        bk={'d': 'retro', 'n': 71, 'mc': 0, 'cmp': 0},
        nl='<b>Opzet:</b> retrospectieve studie (2011 tot 2022) van 71 patiënten met 88 primaire of secundaire longtumoren, behandeld met RFA, microwave- of cryoablatie; uitkomst lokale tumorprogressie. <b>Resultaten:</b> lokale progressie bij 22% van de tumoren. Een minimale ablatiemarge van 3 mm was de beste grens: lokaal progressievrij na 5 jaar 82% bij een marge van 3 mm of meer tegen 23% daaronder (p<0,001; HR 24,24 voor een marge onder 3 mm). RFA ging samen met meer lokale progressie dan microwave (HR 5,43; 95% BI 1,84 tot 16,05). <b>Kanttekening:</b> kleine retrospectieve reeks; de auteurs noemen de grens van 3 mm een pragmatische schatting die validatie nodig heeft, en het verschil tussen RFA en microwave is niet gerandomiseerd.',
        en='<b>Design:</b> retrospective study (2011 to 2022) of 71 patients with 88 primary or secondary lung tumours treated with RFA, microwave ablation or cryoablation; outcome local tumour progression. <b>Results:</b> local progression in 22% of tumours. A minimal ablative margin of 3 mm was the best cut-off: 5-year local progression-free survival 82% with a margin of 3 mm or more versus 23% below (p<0.001; HR 24.24 for a margin below 3 mm). RFA was associated with more local progression than microwave ablation (HR 5.43; 95% CI 1.84 to 16.05). <b>Caveat:</b> small retrospective series; the authors call the 3 mm threshold a pragmatic estimate needing validation, and the RFA versus microwave difference is not randomised.',
        pop={'geen': True, 'bewijs': ['Seventy-one patients with 88 nodules ablated were included in the analysis']},
    ),
]

bestaand = {norm(r[2]) for f in ('core', 'latest', 'guides', 'ongoing') for r in nl[f]}
for p in nieuw:
    if norm(p['url']) in bestaand:
        continue
    bk = dict(p['bk']); bk['t'] = klasse(p['blad'])
    nl['latest'].append([p['titel'], f"{p['blad']} · {p['jaar_nl']}", p['url'], p['nl'], p['sk'], None, bk])
    en['latest'].append([p['titel'], f"{p['blad']} · {p['jaar_en']}", p['url'], p['en'], p['sk'], None, dict(bk)])

# Peng is eerste auteur (OpenAlex-record in data/auteurs.json)
for taal in (nl, en):
    for r in taal['latest']:
        if norm(r[2]) == 'doi.org/10.1016/j.acra.2026.03.016' and r[5] is None:
            r[5] = 'Peng et al.'

# n aanvullen waar het abstract het aantal noemt (melding bouw-stubs)
for taal in (nl, en):
    for r in taal['latest']:
        u = norm(r[2])
        if u == 'doi.org/10.3389/fonc.2022.962630' and isinstance(r[6], dict) and 'n' not in r[6]:
            r[6]['n'] = 204  # "204 patients who met our study inclusion criteria"
        if u == 'doi.org/10.1016/j.adro.2021.100707' and isinstance(r[6], dict) and 'n' not in r[6]:
            r[6]['n'] = 2221  # "We identified 2221 patients"

# ---------- 2. Correctie samenvatting Peasley (T1a/T1b verwisseld t.o.v. abstract) ----------
for taal, oud, nieuwtxt in (
    (nl, 'na 5 jaar 77,8% (T1a), 100% (T1b) en 100% (T1c)', 'na 5 jaar 100% (T1a), 77,8% (T1b) en 100% (T1c)'),
    (en, '77.8% (T1a), 100% (T1b) and 100% (T1c)', '100% (T1a), 77.8% (T1b) and 100% (T1c)'),
):
    for r in taal['latest']:
        if norm(r[2]) == 'doi.org/10.1016/j.jvir.2026.109136':
            r[3] = r[3].replace(oud, nieuwtxt)

# ---------- 3. Voordelen van IR: Wilkie-getal corrigeren, kostenpunt inkorten ----------
nl['sterk']['punten'][0] = '<b>Lagere kosten</b>: eerstejaarskosten ongeveer de helft van chirurgie en ruim een vijfde lager dan radiotherapie (stadium I NSCLC, VS; Mukherjee et al., Acad Radiol 2022); bij grondglasnodules ruim 60% goedkoper dan VATS en een 40% kortere opname (China; Han et al., Front Oncol 2022).'
en['sterk']['punten'][0] = '<b>Lower cost</b>: first-year costs about half those of surgery and over a fifth lower than radiotherapy (stage I NSCLC, US; Mukherjee et al., Acad Radiol 2022); in ground-glass nodules over 60% cheaper than VATS and a 40% shorter stay (China; Han et al., Front Oncol 2022).'
nl['sterk']['punten'][1] = '<b>Weefseldiagnose in dezelfde sessie</b>: biopt en ablatie in één ingreep gaven bij 80,3% een definitieve diagnose (Peng et al., Acad Radiol 2026); bij SBRT kreeg in de Amerikaanse veteranenzorg 14,9% geen pathologische bevestiging, per centrum tot 61% (Wilkie et al., Adv Radiat Oncol 2021).'
en['sterk']['punten'][1] = '<b>Tissue diagnosis in the same session</b>: biopsy and ablation in one procedure gave a definitive diagnosis in 80.3% (Peng et al., Acad Radiol 2026); with SBRT in the US Veterans Affairs system, 14.9% had no pathological confirmation, up to 61% per centre (Wilkie et al., Adv Radiat Oncol 2021).'
for taal in (nl, en):
    for b in taal['sterk']['bronnen']:
        if b['u'] == 'https://doi.org/10.1016/j.acra.2026.03.016':
            b['t'] = 'Peng et al., Acad Radiol 2026'

# ---------- 4. Vergelijking ablatie tegenover chirurgie bij NSCLC: ongunstige en grootste gematchte studie erbij ----------
TOE_NL = ' Na matching in de National Cancer Database kortere overleving dan na sublobaire resectie (HR 1,906), ook bij tumoren tot 2 cm (Wu et al., J Thorac Cardiovasc Surg 2020); in een gematcht cohort van 2145 patiënten geen significant verschil in kankerspecifieke overleving, maar met een breed interval (HR 3,09; 95% BI 0,87 tot 11,04; Xu et al., Int J Surg 2025).'
TOE_EN = ' After matching in the National Cancer Database, shorter survival than after sublobar resection (HR 1.906), also for tumours up to 2 cm (Wu et al., J Thorac Cardiovasc Surg 2020); in a matched cohort of 2145 patients no significant difference in cancer-specific survival, but with a wide interval (HR 3.09; 95% CI 0.87 to 11.04; Xu et al., Int J Surg 2025).'
for taal, toe in ((nl, TOE_NL), (en, TOE_EN)):
    g = next(x for x in taal['res_groepen'] if x['id'] == 'nsclc')
    v = g['vgl_sam']['ablatie|chirurgie']
    if 'Wu et al.' not in v['o']:
        v['o'] = v['o'] + toe

# ---------- 5. vgl_res: sleutel Mukherjee gelijk aan de link op de pagina; regel Xu; vgl_pop Xu ----------
for taal in (nl, en):
    vr = taal['vgl_res']
    if 'pubmed.ncbi.nlm.nih.gov/34404607' in vr:
        vr['doi.org/10.1016/j.acra.2021.07.009'] = vr.pop('pubmed.ncbi.nlm.nih.gov/34404607')
nl['vgl_res']['doi.org/10.1097/js9.0000000000004580'] = 'Stadium IA zonder chirurgische contra-indicatie, gematcht: geen significant verschil in progressievrije (HR 2,02) of kankerspecifieke overleving (HR 3,09), met brede intervallen richting resectie.'
en['vgl_res']['doi.org/10.1097/js9.0000000000004580'] = 'Stage IA without surgical contraindication, matched: no significant difference in progression-free (HR 2.02) or cancer-specific survival (HR 3.09), with wide intervals favouring resection.'
for taal in (nl, en):
    taal['vgl_pop']['doi.org/10.1097/js9.0000000000004580'] = 'nsclc'

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 6. Vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
door = f'ronde {DATUM}'
vc['pubs']['doi.org/10.1097/js9.0000000000004580'] = {'vs': ['ablatie', 'chirurgie'], 'reden': 'thermale ablatie tegenover sublobaire resectie (propensity score), niet ablatie plus chirurgie', 'door': door}
vc['pubs']['doi.org/10.1016/j.acra.2021.07.009'] = {'vs': ['ablatie', 'chirurgie'], 'reden': 'SEER-Medicare: ablatie tegenover chirurgie (en radiotherapie), werd niet herkend', 'door': door}
vc['pubs']['doi.org/10.1093/bjr/tqag260'] = {'vs': [], 'reden': 'predictorstudie (ablatiemarge), geen vergelijkende behandelarm', 'door': door}
schrijf('pipeline/vergelijkingen-correcties.json', vc)

# ---------- 7. Populatie ----------
pc = laad('pipeline/populatie-correcties.json')
for p in nieuw:
    x = dict(p['pop']); x['door'] = door
    pc['pubs'][norm(p['url'])] = x
pc['pubs']['doi.org/10.1016/j.jvir.2026.108595'] = {'geen': True, 'bewijs': ['A total of 1,041 patients were enrolled and divided into a BPF group (n = 15) and a control group (n = 1,026)'], 'door': door}
schrijf('pipeline/populatie-correcties.json', pc)

# ---------- 8. Belasting ----------
b = laad('pipeline/belasting.json')
bk = b['kaarten'].setdefault(K, {})
bk['herhaalbaar'] = {'waarde': 'ja', 'toelichting': 'van 8 patiënten met een lokaal recidief werden er 6 opnieuw geableerd zonder later recidief; de auteurs noemen ablatie herhaalbaar (Peasley et al., J Vasc Interv Radiol 2026)', 'bron': 'https://doi.org/10.1016/j.jvir.2026.109136'}
bk['opname'] = {'waarde': '2-3 nachten', 'toelichting': 'gemiddelde opname 2,6 dagen na ablatie van colorectale longmetastasen tegen 5,1 na chirurgie (Karam et al., J Surg Oncol 2022)', 'bron': 'https://doi.org/10.1002/jso.27108'}
for veld in ('verdoving', 'herstel'):
    bk.setdefault(veld, {'waarde': None, 'toelichting': '', 'bron': None})
schrijf('pipeline/belasting.json', b)

# ---------- 9. Taken ----------
ta = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in ta}
taken = [
    ('78942dde1e', 'getal 42% staat in het abstract van He et al., Acad Radiol 2024 (5-jaarsoverleving 42%), de eerste bron in de regel; geen fout'),
    ('eaf53e5603', 'getal 99% staat in het abstract van Peng et al., JVIR 2023 (1-year OS 99.0%), de eerste bron in de regel; geen fout'),
    ('957d652901', '27732 staat als "27 732" en 0,69 als "P = .69" in het abstract'),
    ('ee9b9a7774', '148 en 145 staan uitgeschreven in het abstract ("One hundred forty-eight", "One hundred forty-five")'),
    ('50da0d8ed3', '0,33, 0,38 en 0,77 staan als "P = .33", "P = .38", "P = .77" in het abstract'),
    ('f85f6385eb', 'RMB 21.465 en 54.314 zijn afgerond uit 21,464.98 en 54,314.36 in het abstract'),
    ('eb418c5820', '29% tot 65% staat in de inleiding van de volledige tekst (PMC8361048, eerdere single-institution series); Voordelen-punt herschreven naar de abstractgetallen 14,9% en per centrum tot 61%'),
    ('ce71004efe', '0,043 staat als "P = .043" en 111 als "One hundred and eleven" in het abstract'),
    ('6e7316e511', '0,023, 0,025 en 0,048 staan als "P = .023/.025/.048" en 70 als "Seventy patients" in het abstract'),
    ('011aeec3d8', 'herhaalbaar en opname ingevuld met bron op de pagina; verdoving en herstel: geen bron op de pagina die het letterlijk noemt'),
    ('4174127a95', 'afgewezen: consensus zonder concrete aanbevelingen in het abstract; volledige tekst niet gelezen (uitgesteld)'),
    ('4f92e8cb93', 'afgewezen: congresabstract-update van BOOSTER; het volledige artikel staat al op de pagina'),
    ('ee49edb0da', 'afgewezen: SBRT plus nivolumab, geen ablatie (buiten IR)'),
    ('dd27328108', 'niet beoordeeld voor long-ablatie: scoping review over kinderen, past eerder bij sarcoom-lokaal'),
    ('1dbbac7ffa', 'afgewezen: review stadium III NSCLC, geen ablatie'),
    ('ebeec14bc5', 'afgewezen: zwak bewijs, 37 patiënten single-center'),
    ('539e83f584', 'afgewezen: review bronchoscopische cryotherapie, geen percutane ablatie'),
    ('2fbbbcc2d9', 'afgewezen: zwak bewijs, 21 patiënten'),
    ('fb7394bf40', 'afgewezen: SBRT tegenover chirurgie, geen ablatie-arm (buiten IR)'),
    ('755f8b49e4', 'afgewezen: SBRT plus nivolumab, geen ablatie (buiten IR)'),
    ('947ce00652', 'afgewezen: zwak bewijs, 71 patiënten, vergelijking tussen OMD-categorieën'),
    ('b743a75ad5', 'afgewezen: narratief overzicht'),
    ('b1f45f2a5e', 'afgewezen: bronchoscopische cryotherapie, translationeel'),
    ('1dc7bd97b4', 'afgewezen: congresabstract SBRT bij tachtigplussers, geen ablatie'),
]
for i, r in taken:
    if i not in klaar:
        ta.append({'id': i, 'datum': DATUM, 'reden': r})
schrijf('pipeline/taken-afgehandeld.json', ta)

# ---------- 10. Gezien ----------
g = laad('pipeline/gezien.json')
gd = {(x.get('doi') or '').lower() for x in g}
def zie(doi, titel, besluit, reden, bron):
    if doi.lower() in gd:
        return
    g.append({'doi': doi, 'titel': titel, 'datum': DATUM, 'kaart': K, 'besluit': besluit, 'reden': reden, 'bron': bron})
    gd.add(doi.lower())

beslist = {
    '10.4103/jcrt.jcrt_1705_25': ('uitgesteld', 'consensus; aanbevelingen niet in abstract, volledige tekst niet gelezen'),
    '10.1200/jco.2026.44.16_suppl.8563': ('afgewezen', 'dubbel: congres-update BOOSTER, artikel staat op pagina (PFS 28,1 tegen 12,8 mnd, HR 0,31)'),
    '10.1016/j.ijrobp.2025.12.021': ('afgewezen', 'buiten IR: SBRT plus nivolumab'),
    '10.1200/edbk-26-518252': ('afgewezen', 'review, stadium III, geen ablatie'),
    '10.3390/medsci14020272': ('afgewezen', 'zwak bewijs: 37 patiënten single-center'),
    '10.1080/1750743x.2026.2651072': ('afgewezen', 'review, bronchoscopische cryotherapie'),
    '10.22575/interventionalradiology.2025-0050': ('afgewezen', 'zwak bewijs: 21 patiënten'),
    '10.1016/j.jvir.2026.108145': ('wacht_op_index', 'congresabstract zonder tekst'),
    '10.1016/j.jvir.2026.108344': ('wacht_op_index', 'congresabstract zonder tekst'),
    '10.25259/ajir_3_2026': ('afgewezen', 'technische innovatie zonder uitkomstmaten'),
    '10.1016/j.jvir.2026.108346': ('wacht_op_index', 'congresabstract zonder tekst; mogelijk dezelfde groep als Peasley 2026'),
    '10.1016/j.jvir.2026.108316': ('wacht_op_index', 'congresabstract zonder tekst'),
    '10.1200/jco-26-00399': ('afgewezen', 'buiten IR: SBRT tegenover chirurgie zonder ablatie-arm'),
    '10.1016/j.ejrad.2025.112645': ('afgewezen', 'zwak bewijs: nieuw apparaat, mediane follow-up 6 maanden'),
    '10.1016/j.ijrobp.2026.06.010': ('afgewezen', 'buiten IR: SBRT plus nivolumab'),
    '10.1016/j.clinimag.2026.110949': ('afgewezen', 'zwak bewijs: 71 patiënten, geen behandelvergelijking'),
    '10.1080/07853890.2025.2612393': ('afgewezen', 'zwak bewijs: vergelijking van timing systemische therapie zonder randomisatie'),
    '10.4274/dir.2026.264575': ('afgewezen', 'beeldvormingsinterpretatie, geen uitkomsten'),
    '10.3748/wjg.v32.i2.114727': ('afgewezen', 'narratief overzicht'),
    '10.1016/j.jvir.2026.108345': ('wacht_op_index', 'congresabstract zonder tekst'),
    '10.1016/j.ejrad.2026.112655': ('afgewezen', 'pilotstudie robotnavigatie'),
    '10.1245/s10434-026-19504-5': ('afgewezen', 'dubbel: zelfde cohort als Fan et al. (KRAS), staat op pagina'),
    '10.1111/1754-9485.70072': ('afgewezen', 'zwak bewijs: 8 patiënten'),
    '10.1016/j.lungcan.2026.109446': ('afgewezen', 'beeldvorming na ablatie, geen klinische uitkomst'),
    '10.4329/wjr.124658': ('afgewezen', 'beeldvormingsmodel'),
    '10.1016/j.cryobiol.2026.105697': ('afgewezen', 'zwak bewijs: 68 sessies, alleen pijnscore'),
    '10.1002/cnr2.70550': ('afgewezen', 'zwak bewijs: 48 patiënten, mediane follow-up 9,7 maanden'),
    '10.21037/jtd-2025-aw-2172': ('afgewezen', 'bibliometrie'),
    '10.1111/1759-7714.70253': ('afgewezen', 'zwak bewijs: 77 patiënten single-center'),
    '10.3390/cancers18111793': ('afgewezen', 'bronchoscopische cryotherapie, translationeel'),
    '10.21037/tlcr-2026-0532': ('afgewezen', 'buiten IR: SBRT-beeldvorming'),
    '10.1016/j.annonc.2025.10.674': ('afgewezen', 'trial-in-progress-abstract, geen resultaten'),
    '10.1016/j.annonc.2026.08.3018': ('afgewezen', 'buiten IR: radiotherapie'),
    '10.1016/j.jtho.2026.105348': ('afgewezen', 'buiten IR: radiotherapie'),
    '10.1016/j.jtocrr.2026.100983': ('afgewezen', 'zwak bewijs: 6 patiënten, bronchoscopische PEF'),
    '10.3779/j.issn.1009-3419.2026.102.11': ('afgewezen', 'review ctDNA'),
    '10.1016/j.xjon.2025.101548': ('afgewezen', 'zwak bewijs: 14 patiënten, tussentijds'),
    '10.1016/j.chest.2025.10.038': ('afgewezen', 'case report'),
    '10.1245/s10434-026-19632-y': ('afgewezen', 'visual abstract, dubbel'),
    '10.1016/j.ijrobp.2026.10.053': ('afgewezen', 'consensus over SBRT bij gemuteerd NSCLC, geen ablatie'),
    '10.1093/bjr/tqag260': ('opgenomen', 'ablatiemarge 3 mm en lokale progressie; latest'),
    '10.1016/j.jtocrr.2026.101045': ('afgewezen', 'bronchoscopische MWA, technische analyse'),
    '10.1016/j.rxeng.2026.501792': ('afgewezen', 'zwak bewijs: 25 laesies'),
    '10.1016/j.jvir.2026.108999': ('afgewezen', 'technische predictor pneumothorax, geen behandeluitkomst'),
    '10.1016/j.nucmedbio.2026.109658': ('afgewezen', 'diermodel'),
    '10.1007/s10439-026-04260-0': ('afgewezen', 'preklinisch'),
    '10.3760/cma.j.cn112152-20251229-00642': ('afgewezen', 'Chinese consensus, tekst niet te verifiëren'),
    '10.17294/2330-0698.2143': ('afgewezen', 'narratieve review; drie overzichten max, primaire studies al op pagina'),
    '10.21037/cco-25-114': ('afgewezen', 'narratieve review'),
    '10.1016/j.crad.2026.107278': ('afgewezen', 'zwak bewijs: 40 patiënten'),
    '10.4103/jcrt.jcrt_1047_24': ('afgewezen', 'zwak bewijs: vergelijking enkele tegen meerdere sessies, geselecteerd'),
    '10.3390/diagnostics15243248': ('afgewezen', 'case series bronchoscopische MWA'),
    '10.3389/fimmu.2026.1898208': ('afgewezen', 'buiten IR'),
    '10.3389/fimmu.2026.1767345': ('afgewezen', 'zwak bewijs: nested case-control, immunologie'),
    '10.3390/cancers18030381': ('afgewezen', 'zwak bewijs: 14 patiënten, mesothelioom'),
    '10.3389/fonc.2026.1981772': ('afgewezen', 'methodologisch kader, geen uitkomsten'),
    '10.1016/j.lungcan.2026.109732': ('afgewezen', 'buiten IR'),
    '10.1200/jco-26-01859': ('afgewezen', 'editorial'),
    '10.1016/j.ijrobp.2026.06.2294': ('afgewezen', 'buiten IR'),
    '10.1016/j.ijrobp.2026.06.2114': ('wacht_op_index', 'congresabstract HDR-brachyablatie zonder tekst'),
    '10.1016/j.jtho.2026.105042': ('afgewezen', 'buiten IR'),
    '10.1016/j.lungcan.2026.108975': ('afgewezen', 'buiten IR: SABR tegenover chirurgie'),
    '10.1016/j.lungcan.2026.109143': ('afgewezen', 'buiten IR: SABR'),
    '10.1183/13993003/erj.38.suppl_55.p2756': ('afgewezen', 'congresabstract 2011, zwak bewijs'),
    '10.1183/13993003/erj.38.suppl_55.p2813': ('afgewezen', 'congresabstract 2011, zwak bewijs'),
    '10.1183/13993003/erj.38.suppl_55.p3698': ('afgewezen', 'congresabstract 2011, zwak bewijs'),
    '10.1183/13993003/erj.42.suppl_57.p458': ('afgewezen', 'buiten IR: segmentectomie'),
    '10.1183/13993003/erj.44.suppl_58.1931': ('afgewezen', 'congresabstract 2014, zwak bewijs'),
    '10.21037/qims-2026-0574': ('afgewezen', 'buiten IR'),
    '10.1186/s12911-026-03695-8': ('afgewezen', 'buiten IR'),
    '10.1172/jci189034': ('afgewezen', 'diermodel'),
    '10.3389/fsurg.2026.1946668': ('afgewezen', 'zwak bewijs: single-center hybride techniek'),
    '10.1007/s13534-026-00588-7': ('afgewezen', 'buiten IR'),
    '10.1016/j.isci.2026.117406': ('afgewezen', 'radiomics, geen behandeluitkomst'),
    '10.1126/scitranslmed.aee1083': ('afgewezen', 'buiten IR'),
    '10.1038/s41590-026-02607-2': ('afgewezen', 'buiten IR'),
    '10.1016/j.ijrobp.2026.07.056': ('afgewezen', 'buiten IR'),
    '10.1016/j.pdpdt.2026.105593': ('afgewezen', 'buiten IR: fotodynamische therapie'),
    '10.21037/jtd-2026-1-0299': ('afgewezen', 'case series PEF'),
    '10.21037/tlcr-2026-0279': ('afgewezen', 'buiten IR'),
    '10.1158/1078-0432.ccr-25-3847': ('afgewezen', 'translationeel'),
    '10.21037/jtd-2026-1-0345': ('afgewezen', 'buiten IR: lokalisatie voor resectie'),
    '10.1007/s00464-026-12753-1': ('afgewezen', 'buiten IR: lokalisatie voor resectie'),
    '10.4103/jcrt.jcrt_1815_25': ('afgewezen', 'zwak bewijs: 24 patiënten'),
    '10.1158/2767-9764.crc-25-0698': ('afgewezen', 'buiten IR'),
    '10.3389/fmed.2026.1791023': ('afgewezen', 'zwak bewijs: single-session hybride, kleine reeks'),
    '10.3389/fmed.2026.1804711': ('afgewezen', 'narratieve review'),
    '10.1200/jco-25-01958': ('afgewezen', 'review'),
    '10.1097/md.0000000000048529': ('afgewezen', 'buiten IR: radiotherapie met hyperthermie'),
    '10.1186/s12935-026-04283-6': ('afgewezen', 'buiten IR'),
    '10.1186/s40644-026-01038-4': ('afgewezen', 'twijfel: mediane overleving 23 tot 24 maanden bij stadium I onwaarschijnlijk, korte follow-up, niet gecorrigeerd'),
    '10.1016/j.ijbiomac.2026.152078': ('afgewezen', 'buiten IR'),
    '10.1186/s12885-026-15929-z': ('afgewezen', 'zwak bewijs: 94 patiënten, heterogeen, korte follow-up'),
    '10.1016/j.tranon.2026.102753': ('afgewezen', 'buiten IR'),
    '10.3390/biomedicines14030733': ('afgewezen', 'buiten IR'),
    '10.1007/s13402-026-01192-8': ('afgewezen', 'buiten IR'),
    '10.1002/advs.202521931': ('afgewezen', 'preklinisch'),
    '10.1186/s12880-026-02179-5': ('afgewezen', 'radiomics, geen behandeluitkomst'),
    '10.21037/tlcr-2025-996': ('afgewezen', 'hybride RFA-VATS, patiëntgerapporteerde uitkomsten, niet gecorrigeerd'),
    '10.1016/j.dmd.2025.100221': ('afgewezen', 'buiten IR'),
    '10.1097/md.0000000000046418': ('afgewezen', 'case report'),
    '10.1016/j.radonc.2026.111553': ('afgewezen', 'buiten IR: SABR'),
    '10.1111/1759-7714.70401': ('afgewezen', 'buiten IR: lokalisatie voor resectie'),
    '10.3389/fsurg.2026.1878957': ('afgewezen', 'review chirurgie'),
    '10.1016/j.neo.2026.101371': ('afgewezen', 'buiten IR'),
    '10.2147/ppa.s608120': ('afgewezen', 'kwalitatieve studie, geen getallen'),
    '10.3390/diseases14060195': ('afgewezen', 'review lokalisatie'),
    '10.21037/qims-2026-1-0231': ('afgewezen', 'buiten IR'),
    '10.1007/s11701-026-03502-6': ('afgewezen', 'buiten IR'),
    '10.64898/2025.12.03.692242': ('afgewezen', 'preprint, buiten IR'),
    '10.3389/fonc.2026.1766544': ('afgewezen', 'buiten IR: radiotherapie'),
    '10.3389/fonc.2026.1869239': ('afgewezen', 'narratieve review'),
    '10.3390/cancers18203284': ('afgewezen', 'narratieve review complicaties'),
    '10.3389/fonc.2026.1750853': ('afgewezen', 'zwak bewijs: 42 patiënten in de onderzoeksgroep'),
    '10.3389/fonc.2025.1719433': ('afgewezen', 'buiten IR'),
    '10.3389/fonc.2026.1886848': ('afgewezen', 'buiten IR'),
    '10.3389/fradi.2026.1815270': ('afgewezen', 'case report'),
    '10.1155/crh/1198642': ('afgewezen', 'case report'),
    '10.3389/fmed.2026.1972087': ('afgewezen', 'case report'),
    '10.3389/fonc.2026.1832498': ('afgewezen', 'case report'),
    '10.3389/fonc.2026.1991309': ('afgewezen', 'case report'),
    '10.1080/02656736.2026.2620735': None,  # sarcoom-lokaal laten beoordelen
    '10.1007/s00247-026-06700-4': None,
    '10.3389/fmed.2026.2003484': ('afgewezen', 'narratief beslismodel metastasectomie'),
    '10.1093/bjr/tqag088': None,
    '10.1016/j.jvir.2026.108988': None,
}
titels = {}
if os.path.exists(TMP):
    for x in json.load(open(TMP)):
        titels[x['doi'].lower()] = x['titel']
for doi, v in beslist.items():
    if v is None:
        continue
    zie(doi, titels.get(doi.lower(), ''), v[0], v[1], 'nieuw')

archief = {
    '10.1007/s00330-022-08615-8': ('Microwave ablation treatment for medically inoperable stage I non-small cell lung cancers: long-term results.', 'opgenomen', 'MWA stadium I, 5-jaarsoverleving 54,1%; latest'),
    '10.1007/s00270-025-04036-4': ('Microwave Ablation of Colorectal Pulmonary Metastases Offers Excellent Local Tumor Control and Can Prolong Time Off Chemotherapy.', 'opgenomen', 'MWA colorectale longmetastasen, 225 patiënten; latest'),
    '10.1097/js9.0000000000004385': ('Long-term outcomes of ablation versus surgery in patients with colorectal carcinoma pulmonary oligometastases: a single-center, retrospective cohort study.', 'gezien_archief', 'vergelijking zonder correctie voor verschillen (96 patiënten); gelijke 5-jaarsoverleving 59,9% tegen 58,7%'),
    '10.1186/s12893-026-04183-6': ('Cryoablation versus thoracoscopic resection in the local management of pulmonary metastatic lesions: a single-center comparative study.', 'afgewezen', 'zwak bewijs: 15 cryoablaties, alleen perioperatief'),
    '10.1007/s00270-025-03984-1': ('Radiofrequency Ablation Versus Thoracoscopic Sublobar Resection for the Treatment of Pulmonary Ground Glass Nodules: A Retrospective Observational Study.', 'gezien_archief', 'niet gecorrigeerd, 71 patiënten, geen events'),
    '10.1111/1759-7714.12842': ('Comparison between computed tomography-guided percutaneous microwave ablation and thoracoscopic lobectomy for stage I non-small cell lung cancer.', 'afgewezen', 'zwak bewijs: niet gecorrigeerd, 2 jaar follow-up'),
    '10.3390/curroncol32060303': ('Ablative Techniques for Lung Metastases: Patient Selection and Outcomes Following Treatment with Stereotactic Radiotherapy or Radiofrequency Ablation.', 'gezien_archief', 'sterk verschillende populaties; PFS korter na RFA (7,9 tegen 12,5 mnd), overleving gelijk; Gits et al. dekt de vergelijking'),
    '10.1016/j.diii.2020.09.006': ('Radiofrequency ablation versus surgical resection for the treatment of oligometastatic lung disease.', 'gezien_archief', 'niet gecorrigeerd; abstract in bestand onvolledig'),
    '10.1007/s10147-014-0741-z': ('Comparison of therapeutic results from radiofrequency ablation and stereotactic body radiotherapy in solitary lung tumors measuring 5 cm or smaller.', 'gezien_archief', 'klein (48 tegen 47), niet gecorrigeerd'),
    '10.1016/j.jvir.2022.04.019': ('Microwave Ablation versus Stereotactic Body Radiotherapy for Stage I Non-Small Cell Lung Cancer: A Cost-Effectiveness Analysis.', 'gezien_archief', 'modelstudie; kostenpunt al onderbouwd met patiëntdata'),
    '10.1016/j.jvir.2022.12.013': ('Factors Associated with Hospital Length of Stay and Adverse Events following Percutaneous Ablation of Lung Tumors.', 'gezien_archief', 'predictoren opnameduur, geen vergelijking'),
    '10.1016/j.jvir.2007.12.441': ('Repeat radiofrequency ablation for local progression of lung tumors: does it have a role in local tumor control?', 'gezien_archief', 'historisch (2008); herhaalbaarheid al onderbouwd door Peasley 2026'),
    '10.1016/j.jvir.2012.12.016': ('Cost and effectiveness of radiofrequency ablation versus limited surgical resection for stage I non-small-cell lung cancer in elderly patients: is less more?', 'gezien_archief', 'klein, niet gecorrigeerd; Kwan 2014 gematcht staat op pagina'),
    '10.2214/ajr.25.33549': ('Associations of Pleural Puncture Angle and Other Factors With Major Adverse Events After Thermal Lung Tumor Ablation: A Two-Center Study.', 'gezien_archief', 'technische predictoren; majeure complicaties 9% van sessies'),
}
for doi, (t, bes, red) in archief.items():
    zie(doi, t, bes, red, 'archief')
schrijf('pipeline/gezien.json', g)
print('klaar')
