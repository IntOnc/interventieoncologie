#!/usr/bin/env python3
# Weekronde richtlijnen 2026-12-28.
# Links: drie link_kapot-taken opgelost (ESMO pancreas, ESMO kankerpijn, IBJU-meta-analyse urineweg-drainage).
# Prostaat: EAU 2026 (hoofdstuk behandeling, 2026-editie, aanbevelingen 6.3.2.f en 6.3.3.c ongewijzigd nagelezen),
#   ESMO-richtlijn gelokaliseerd prostaatcarcinoom (Ann Oncol 2026) toegevoegd aan guides + gl_kort.
# HCC: IHPBA 2026 (HPB) toegevoegd aan guides + gl_kort van hcc-ablatie en hcc-tace (tekst volgt het abstract).
# Tekstwijzigingen: prostaat crit, prostaat lim, gl_kort ESMO prostaat, gl_kort IHPBA hcc-ablatie, gl_kort IHPBA hcc-tace (5).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
import json, re

DATUM = '2026-12-28'
DOOR = 'ronde richtlijnen ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


def schrijf(obj, pad):
    with open(pad, 'w') as f:
        json.dump(obj, f, ensure_ascii=False, indent=1)
        f.write('\n')


LINKS = {
    'https://www.esmo.org/guidelines/gastrointestinal-cancers/pancreatic-cancer': 'https://doi.org/10.1016/j.annonc.2023.08.009',
    'https://www.esmo.org/guidelines/guidelines-by-topic/esmo-supportive-and-palliative-care-clinical-practice-guidelines': 'https://esmo.org/guidelines/supportive-and-palliative-care/cancer-pain',
    'https://doi.org/10.1590/S1677-5538.IBJU.2022.0225': 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9747026/',
}

ESMO_PCA_URL = 'https://doi.org/10.1016/j.annonc.2025.12.009'
ESMO_PCA_TITEL = 'Local and locoregional prostate cancer: ESMO Clinical Practice Guideline for diagnosis, treatment and follow-up'
ESMO_PCA_NL = ('<b>Bron:</b> de ESMO-richtlijn voor gelokaliseerd en locoregionaal prostaatcarcinoom (Walz et al., Ann Oncol 2026). '
               '<b>Standpunt:</b> er zijn geen prospectieve gerandomiseerde studies die focale ablatie vergelijken met radicale prostatectomie of radiotherapie, '
               'dus focale ablatie alleen binnen een klinische studie of prospectief register; salvage-ablatie (zoals HIFU of cryotherapie) of salvage-prostatectomie kan worden aanbevolen bij een biochemisch recidief met hoog risico [III, B]. '
               '<b>Betekenis:</b> ESMO sluit aan bij de EAU: focale ablatie als primaire behandeling nog niet buiten studieverband, wel een plaats als salvage.')
ESMO_PCA_EN = ('<b>Source:</b> the ESMO guideline for local and locoregional prostate cancer (Walz et al., Ann Oncol 2026). '
               '<b>Position:</b> no prospective randomised studies have compared focal ablation with radical prostatectomy or radiotherapy, '
               'so focal ablation only within a clinical trial or prospective registry; salvage ablation (such as HIFU or cryotherapy) or salvage prostatectomy can be recommended for high-risk biochemical recurrence [III, B]. '
               '<b>Meaning:</b> ESMO is in line with the EAU: focal ablation as primary treatment not yet outside trials, but with a place as salvage.')
ESMO_PCA_GL_NL = 'Focale ablatie alleen binnen een klinische studie of prospectief register, omdat gerandomiseerde vergelijkingen met prostatectomie of radiotherapie ontbreken. Salvage-ablatie of salvage-prostatectomie kan worden aanbevolen bij een biochemisch recidief met hoog risico [III, B].'
ESMO_PCA_GL_EN = 'Focal ablation only within a clinical trial or prospective registry, because randomised comparisons with prostatectomy or radiotherapy are lacking. Salvage ablation or salvage prostatectomy can be recommended for high-risk biochemical recurrence [III, B].'

IHPBA_URL = 'https://doi.org/10.1016/j.hpb.2026.08.2009'
IHPBA_TITEL = 'IHPBA 2026 global guideline for the management of hepatocellular carcinoma in resource-constrained healthcare settings'
IHPBA = {
    'hcc-ablatie': (
        ('<b>Bron:</b> mondiale richtlijn van de IHPBA voor zorgsystemen met beperkte middelen. '
         '<b>Standpunt:</b> leverresectie is de aanbevolen eerste keus bij een solitair HCC met behouden leverfunctie en bij tot 3 laesies van ≤3 cm; '
         'RFA en microwave gelden als gelijkwaardig en kunnen worden ingezet als resectie niet beschikbaar is; ethanolinjectie alleen bij kleine laesies als thermale ablatie ontbreekt. '
         '<b>Betekenis:</b> geschreven voor settings met beperkte middelen en daardoor minder direct toepasbaar in Nederland.'),
        ('<b>Source:</b> global IHPBA guideline for resource-constrained healthcare settings. '
         '<b>Position:</b> liver resection is the recommended treatment of choice for single HCC with preserved liver function and for up to 3 lesions ≤3 cm; '
         'radiofrequency and microwave ablation are regarded as equivalent and can be used if resection is not available; ethanol injection only for small lesions if thermal ablation is not available. '
         '<b>Meaning:</b> written for resource-constrained settings and therefore less directly applicable in the Netherlands.'),
        'Resectie is de eerste keus bij een solitair HCC met behouden leverfunctie en tot 3 laesies van ≤3 cm; RFA en microwave zijn gelijkwaardig en een optie als resectie niet beschikbaar is. Geschreven voor zorgsystemen met beperkte middelen.',
        'Resection is the treatment of choice for single HCC with preserved liver function and up to 3 lesions ≤3 cm; radiofrequency and microwave ablation are equivalent and an option if resection is not available. Written for resource-constrained healthcare systems.'),
    'hcc-tace': (
        ('<b>Bron:</b> mondiale richtlijn van de IHPBA voor zorgsystemen met beperkte middelen. '
         '<b>Standpunt:</b> TACE en TAE kunnen worden gebruikt bij intermediair HCC; atezolizumab-bevacizumab is de aanbevolen eerstelijns systemische therapie, met sorafenib of lenvatinib als dat geen optie is. '
         '<b>Betekenis:</b> TAE staat hier als optie naast TACE; geschreven voor settings met beperkte middelen.'),
        ('<b>Source:</b> global IHPBA guideline for resource-constrained healthcare settings. '
         '<b>Position:</b> TACE and TAE can be used for intermediate-stage HCC; atezolizumab-bevacizumab is the recommended first-line systemic therapy, with sorafenib or lenvatinib if that is not an option. '
         '<b>Meaning:</b> TAE is listed as an option alongside TACE; written for resource-constrained settings.'),
        'TACE en TAE kunnen worden gebruikt bij intermediair HCC. Geschreven voor zorgsystemen met beperkte middelen.',
        'TACE and TAE can be used for intermediate-stage HCC. Written for resource-constrained healthcare systems.'),
}

TEKST = [  # (kaart, taal, veld, oud, nieuw)
    ('prostaat-ablatie', 'nl', 'crit', 'registers (EAU 2025).', 'registers (EAU 2026).'),
    ('prostaat-ablatie', 'en', 'crit', 'registries (EAU 2025).', 'registries (EAU 2026).'),
    ('prostaat-ablatie', 'nl', 'lim', '(EAU 2025, sterke aanbeveling)', '(EAU 2026, sterke aanbeveling)'),
    ('prostaat-ablatie', 'en', 'lim', '(EAU 2025, strong recommendation)', '(EAU 2026, strong recommendation)'),
]

# besluiten voor de items met richtlijn: true in nieuw.json
NK = 'geen kaart: '
B = {
    '10.1016/j.jvir.2026.109000': ('desmoid-cryo', 'afgewezen', 'geen aanbeveling: SIR-onderzoeksconsensus over cryoablatie bij kinderen, alleen onderzoeksprioriteiten'),
    '10.1007/s11864-026-01422-z': ('desmoid-cryo', 'uitgesteld', 'narratieve review over ablatie bij desmoid; kandidaat-overzichtsartikel voor de studieronde, referenties nog niet nagelopen'),
    '10.1016/j.jvir.2026.109153': (None, 'afgewezen', 'geen richtlijn: commentaar over IR-vertegenwoordiging in NCCN-panels'),
    '10.1002/joa3.70284': (None, 'afgewezen', 'geen oncologie'),
    '10.1590/s0004-2803.24612025-099': (None, 'afgewezen', 'buiten IR: narratieve review over IPMN'),
    '10.1136/thorax-2025-223933': (None, 'afgewezen', 'geen oncologie'),
    '10.3390/cancers18182997': (None, 'afgewezen', 'buiten IR: radiotherapie bij NSCLC'),
    '10.1016/j.jogoh.2026.103312': (None, 'afgewezen', 'buiten IR'),
    '10.1093/bjs/znag053': (None, 'afgewezen', 'buiten IR: chirurgische consensus presacrale tumoren'),
    '10.1016/j.jvir.2026.108927': (None, 'afgewezen', 'geen oncologie: stralingsbescherming'),
    '10.1002/bco2.70322': (None, 'afgewezen', 'buiten IR'),
    '10.1016/j.hpb.2026.08.2009': ('hcc-ablatie', 'opgenomen', 'IHPBA-richtlijn 2026 voor zorgsystemen met beperkte middelen; guides en gl_kort van hcc-ablatie en hcc-tace'),
    '10.1590/0102-672020260000035e1964': (None, 'afgewezen', 'buiten IR: Braziliaanse consensus over diagnostiek en stadiering van HCC'),
    '10.4103/jcrt.jcrt_1737_24': (None, 'afgewezen', NK + 'Chinese consensus over jodium-125-zaadjes bij retroperitoneale kliermetastasen, techniekbeschrijving'),
    '10.1016/j.fjurol.2026.103183': (None, 'afgewezen', 'buiten IR: AFU-richtlijn UTUC'),
    '10.3332/ecancer.2025.1999': (None, 'afgewezen', 'buiten IR'),
    '10.1007/s11547-026-02255-4': (None, 'afgewezen', 'buiten IR: CT-aanvraag en verslaglegging'),
    '10.1007/s00059-026-05405-6': (None, 'afgewezen', 'geen oncologie'),
    '10.1016/j.jogoh.2026.103333': (None, 'afgewezen', 'buiten IR'),
    '10.1016/j.jogoh.2026.103314': (None, 'afgewezen', 'buiten IR'),
    '10.1016/j.ijgc.2026.104980': (None, 'afgewezen', 'buiten IR'),
    '10.1055/a-2948-4729': (None, 'afgewezen', 'buiten IR: endoscopisch curriculum'),
    '10.1016/j.adro.2026.102154': (None, 'afgewezen', 'buiten IR'),
    '10.1016/j.jscai.2026.105455': (None, 'afgewezen', 'geen oncologie: stralingsbescherming'),
    '10.1016/j.jcin.2026.06.011': (None, 'afgewezen', 'geen oncologie: stralingsbescherming'),
    '10.3760/cma.j.cn112138-20260318-00156': ('ire-pancreas', 'afgewezen', 'zwak bewijs: Chinese operationele consensus over gecombineerde cryo-thermale ablatie met een nationaal systeem, geen getallen'),
    '10.1007/s00120-026-02877-6': (None, 'afgewezen', 'buiten IR: antibioticaprofylaxe'),
    '10.3174/ajnr.a9280': (None, 'afgewezen', 'geen oncologie'),
    '10.1093/neuonc/noag130': (None, 'afgewezen', NK + 'beeldvormingsrichtlijn LITT bij hersenmetastasen'),
    '10.1093/eurheartj/ehag350': (None, 'afgewezen', 'geen oncologie'),
    '10.3760/cma.j.cn112138-20250904-00522': (None, 'afgewezen', 'zwak bewijs: algemene Chinese consensus over MR-geleide interventies'),
    '10.1038/s41746-025-02251-4': (None, 'afgewezen', 'geen oncologie: segmentatiealgoritme'),
    '10.1200/jco.2026.44.2_suppl.44': (None, 'afgewezen', 'buiten IR: epidemiologie'),
    '10.1200/jco.2026.44.16_suppl.e15686': (None, 'afgewezen', 'buiten IR: epidemiologie'),
    '10.1016/j.annonc.2025.12.009': ('prostaat-ablatie', 'opgenomen', 'ESMO-richtlijn gelokaliseerd prostaatcarcinoom (Ann Oncol 2026), volledige tekst nagelezen; guides en gl_kort'),
    '10.31083/rcm46334': (None, 'afgewezen', 'geen oncologie'),
    '10.1002/ccr3.73771': (None, 'afgewezen', 'case report'),
}


def vervang_overal(obj, oud, nieuw):
    if isinstance(obj, dict):
        return {(nieuw if k == oud else k): vervang_overal(v, oud, nieuw) for k, v in obj.items()}
    if isinstance(obj, list):
        return [vervang_overal(v, oud, nieuw) for v in obj]
    if isinstance(obj, str) and obj == oud:
        return nieuw
    return obj


def main():
    d = json.load(open('content.json'))
    for oud, nieuw in LINKS.items():
        d = vervang_overal(d, oud, nieuw)
        for f in ('auteurs', 'instituten', 'landen'):
            if norm(oud) in d[f]:
                d[f].setdefault(norm(nieuw), d[f].pop(norm(oud)))
    c = d['cards']

    p = c['prostaat-ablatie']
    for lang in ('nl', 'en'):
        for g in p[lang]['guides']:
            if g[0] == 'EAU Guidelines on Prostate Cancer: Treatment' and g[1] == 'EAU · 2025':
                g[1] = 'EAU · 2026'; g[4] = 202603
    if norm(ESMO_PCA_URL) not in {norm(r[2]) for r in p['nl']['guides']}:
        for lang, t in (('nl', ESMO_PCA_NL), ('en', ESMO_PCA_EN)):
            p[lang]['guides'].insert(1, [ESMO_PCA_TITEL, 'Annals of Oncology · 2026', ESMO_PCA_URL, t, 202512, 'Walz et al.'])
        print('ESMO prostaat toegevoegd')
    p['nl']['gl_kort'].setdefault(ESMO_PCA_URL, ESMO_PCA_GL_NL)
    p['en']['gl_kort'].setdefault(ESMO_PCA_URL, ESMO_PCA_GL_EN)

    for kaart, (nl, en, gnl, gen) in IHPBA.items():
        k = c[kaart]
        if norm(IHPBA_URL) not in {norm(r[2]) for r in k['nl']['guides']}:
            for lang, t in (('nl', nl), ('en', en)):
                k[lang]['guides'].append([IHPBA_TITEL, 'HPB · 2026', IHPBA_URL, t, 202609])
            print('IHPBA toegevoegd aan', kaart)
        k['nl'].setdefault('gl_kort', {}).setdefault(IHPBA_URL, gnl)
        k['en'].setdefault('gl_kort', {}).setdefault(IHPBA_URL, gen)

    for kaart, lang, veld, oud, nieuw in TEKST:
        lst = c[kaart][lang][veld]
        for i, s in enumerate(lst):
            if oud in s:
                lst[i] = s.replace(oud, nieuw); print('tekst', kaart, lang, veld)

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    for pad in ('pipeline/populatie-correcties.json', 'pipeline/vergelijkingen-correcties.json'):
        pc = json.load(open(pad))
        for oud, nieuw in LINKS.items():
            if norm(oud) in pc['pubs']:
                pc['pubs'].setdefault(norm(nieuw), pc['pubs'].pop(norm(oud)))
        for u in (ESMO_PCA_URL, IHPBA_URL):
            if 'populatie' in pad:
                pc['pubs'].setdefault(norm(u), {'geen': True, 'door': DOOR})
            else:
                pc['pubs'].setdefault(norm(u), {'vs': [], 'reden': 'richtlijn zonder eigen vergelijking', 'door': DOOR})
        schrijf(pc, pad)

    n = json.load(open('data/bronnen/nieuw.json'))
    items = {(i.get('doi') or '').lower(): i for i in (n['items'] if isinstance(n, dict) else n) if i.get('doi')}
    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g}
    nieuw = 0
    for doi, (kaart, besluit, reden) in B.items():
        if doi in al:
            continue
        it = items.get(doi, {})
        rec = {'doi': doi}
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        rec.update({'titel': (it.get('titel') or '').rstrip('.'), 'datum': DATUM, 'kaart': kaart, 'besluit': besluit, 'reden': reden, 'bron': 'nieuw'})
        g.append(rec); nieuw += 1
    schrijf(g, 'pipeline/gezien.json')
    print('gezien nieuw', nieuw)

    st = json.load(open('pipeline/status.json'))
    st['rondes']['richtlijnen'] = {
        'datum': DATUM, 'geslaagd': True, 'venster_van': '2026-12-18', 'venster_tot': DATUM,
        'bekeken': 88 + len(B), 'opgenomen': 2, 'tekstwijzigingen': 5,
        'toelichting': ('richtlijnen.json (stand 2026-12-21, niet vannacht ververst) en 37 richtlijn-items uit nieuw.json verwerkt. '
                        'Links hersteld: ESMO pancreas (DOI), ESMO kankerpijn, IBJU-meta-analyse (PMC). '
                        'prostaat-ablatie: EAU 2026 nagelezen (aanbevelingen ongewijzigd, jaartal bijgewerkt), ESMO 2026 toegevoegd. '
                        'hcc-ablatie en hcc-tace: IHPBA 2026 toegevoegd. '
                        'Signalering: EASL HCC 2025 (doi 10.1016/j.jhep.2024.08.028) vervangt 2018 op hcc-ablatie, hcc-tace, hcc-tare en pve, '
                        'maar volledige tekst niet bereikbaar, dus nog niet vervangen. AUA renal mass: geen nieuwe versie (2021). '
                        'Niet bereikbaar: journal-of-hepatology.eu, uroweb-samenvatting, NICE, CIRSE, SIR, NCCN niet gecontroleerd.'),
    }
    with open('pipeline/status.json', 'w') as f:
        json.dump(st, f, ensure_ascii=False, indent=2)


if __name__ == '__main__':
    main()
