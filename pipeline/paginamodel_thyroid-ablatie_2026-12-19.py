#!/usr/bin/env python3
"""Inhaalslag paginamodel: thyroid-ablatie (2026-12-19, werker 5). Herhaalbaar: zet velden op een vaste waarde.

Alle getallen komen uit de abstracts in data/bronnen/abstracts.json of data/archief/screening/JJJJ.json; de
complicatie- en opnamecijfers van Xie et al. (Front Endocrinol 2026) zijn nagelezen in de volledige tekst op
frontiersin.org (tabel 2 en 5). Verwijzingen naar auteurs met meer publicaties op deze pagina (Yan, Lee, Jing, Li)
staan als tijdschrift en jaar; waar dat niet eenduidig is (Eur Radiol 2025, Int J Hyperthermia 2026) staat tussen
achternaam en 'et al.' een harde spatie, zodat de site de link via auteur plus tijdschrift en jaar legt.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = lambda *a: os.path.join(ROOT, *a)
DATUM = '2026-12-19'
KID = 'thyroid-ablatie'
NB = '\u00a0'


def laad(p):
    return json.load(open(P(p), encoding='utf-8'))


def sla(p, d, compact=False):
    with open(P(p), 'w', encoding='utf-8') as f:
        if compact:
            json.dump(d, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(d, f, ensure_ascii=False, indent=1)
            f.write('\n')


def sl(u):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', u.lower()).rstrip('/')


# ---------- URL's van de publicaties op de pagina ----------
U = dict(
    lisurg='https://jamanetwork.com/journals/jamasurgery/fullarticle/2810897',
    yanoto='https://doi.org/10.1001/jamaoto.2024.3229',
    zheng='https://pubs.rsna.org/doi/10.1148/radiol.220661',
    jingrad='https://link.springer.com/article/10.1007/s00330-024-11326-x',
    cho='https://link.springer.com/article/10.1007/s00330-021-07808-x',
    choi='https://doi.org/10.1089/thy.2019.0707',
    suh='https://doi.org/10.1089/thy.2015.0545',
    yanthy='https://doi.org/10.1089/thy.2021.0100',
    leethy='https://doi.org/10.1089/thy.2024.0098',
    ye='https://doi.org/10.1080/02656736.2025.2602514',
    gatta='https://doi.org/10.1007/s12020-025-04519-x',
    wang='https://link.springer.com/article/10.1007/s00330-026-12724-z',
    xie='https://www.frontiersin.org/journals/endocrinology/articles/10.3389/fendo.2026.1852967/full',
    zhou='https://www.nature.com/articles/s41598-026-40119-z',
    vandijk='https://doi.org/10.1001/jamaoto.2025.4670',
    dou='https://doi.org/10.1016/j.mayocpiqo.2026.100696',
    jingep='https://doi.org/10.1016/j.eprac.2026.02.004',
    jingijh='https://doi.org/10.1080/02656736.2026.2639806',
    feng='https://doi.org/10.1097/js9.0000000000004411',
    yaner='https://doi.org/10.1007/s00330-024-11286-2',
    liu='https://doi.org/10.1093/oncolo/oyaf170',
    lirad='https://doi.org/10.1016/j.acra.2025.05.052',
    toraih='https://doi.org/10.1016/j.suronc.2024.102180',
    ohta='https://pubmed.ncbi.nlm.nih.gov/42311839/',
    yanijs='https://doi.org/10.1097/js9.0000000000001595',
    zhao='https://pubs.rsna.org/doi/10.1148/radiol.230459',
    zhang='https://doi.org/10.3389/fendo.2022.907195',
    wei='https://pubs.rsna.org/doi/10.1148/radiol.212313',
    ma='https://doi.org/10.1089/thy.2017.0558',
)

c = laad('content.json')
k = c['cards'][KID]
nl, en = k['nl'], k['en']

# controle: alle URL's staan op de pagina
op = {sl(r[2]) for L in ('core', 'latest', 'ongoing') for r in nl[L]}
for n_, u in U.items():
    assert sl(u) in op, n_

# ---------- auteurs aanvullen (PubMed-auteurslijst in data/archief/screening) ----------
AUT = {U['zhou']: 'Zhou et al.', U['wang']: 'Wang et al.'}
for t in (nl, en):
    for L in ('core', 'latest'):
        for r in t[L]:
            if r[2] in AUT and len(r) > 5 and not r[5]:
                r[5] = AUT[r[2]]

GL = {
    'cons': 'https://pubs.rsna.org/doi/10.1148/radiol.240347',
    'eta': 'https://etj.bioscientifica.com/view/journals/etj/10/3/ETJ516469.xml',
    'ata': 'https://journals.sagepub.com/doi/10.1177/10507256251390877',
    'etab': 'https://etj.bioscientifica.com/view/journals/etj/9/4/ETJ508484.xml',
}

T = {}
# ======================================================================== NEDERLANDS
T['nl'] = dict(
    lay=2,
    naam_kort='Ablatie',
    grade='Bewijs: geen RCT; meta-analyses van observationele vergelijkingen en grote gematchte cohorten, vrijwel allemaal uit China',
    date='Herzien: 19 dec 2026 · v2.0',
    bl=('Bij laag-risico papillair schildkliercarcinoom tot 1 cm is echogeleide thermale ablatie een erkende optie naast active surveillance en chirurgie.\n\n'
        'In meta-analyses van observationele vergelijkingen verschilde het recidief niet significant van chirurgie (OR 1,41; Gatta et al., Endocrine 2026), '
        'maar in de meeste gematchte cohorten lag de progressie numeriek iets hoger na ablatie. Bij T1b verdwijnt de tumor minder vaak en is de aanbeveling zwakker. '
        'Bij recidief in de halsklieren is ablatie een alternatief voor heroperatie. Een gerandomiseerde vergelijking ontbreekt.'),
    sterk={
        'punten': [
            '<b>Minder complicaties dan chirurgie</b>: OR 0,26 in een meta-analyse van 15 studies (Gatta et al., Endocrine 2026); bij recidief in de hals 11,3% tegen 45,1% na heroperatie (Xie et al., Front Endocrinol 2026). Permanente heesheid en hypoparathyreoïdie alleen na resectie (Radiology 2024).',
            '<b>Dagbehandeling, lagere kosten, schildklier behouden</b>: opname 0 tegen 4,0 dagen, kosten ruim 15% lager dan lobectomie (China; Int J Surg 2024); in een Canadees model goedkoper en effectiever dan chirurgie (Ont Health Technol Assess Ser 2026). Geen substitutie na tien jaar (Eur Radiol 2026).',
            '<b class="kant">Kanttekening</b>: het complicatievoordeel is niet overal aangetoond: majeure complicaties 5,4% tegen 6,3% (p=0,75; Radiology 2022) en vergelijkbare complicaties in een prospectief cohort (p=0,08; Mayo Clin Proc Innov Qual Outcomes 2026). Active surveillance vermijdt elke ingreep.',
        ],
        'bronnen': [
            {'t': 'Gatta et al., Endocrine 2026 (meta-analyse tegen chirurgie)', 'u': U['gatta']},
            {'t': 'Xie et al., Front Endocrinol 2026 (heroperatie)', 'u': U['xie']},
            {'t': 'Zhao et al., Radiology 2024 (multifocaal, resectie)', 'u': U['zhao']},
            {'t': 'Yan et al., Int J Surg 2024 (opname en kosten)', 'u': U['yanijs']},
            {'t': 'Ontario Health 2026 (kostenmodel)', 'u': U['ohta']},
            {'t': 'Wang et al., Eur Radiol 2026 (schildklierfunctie na tien jaar)', 'u': U['wang']},
            {'t': 'Wei et al., Radiology 2022 (majeure complicaties)', 'u': U['wei']},
            {'t': 'Dou et al., Mayo Clin Proc Innov Qual Outcomes 2026 (prospectief)', 'u': U['dou']},
        ],
        'kort': [
            ['Minder complicaties', 'OR 0,26 tegen chirurgie (meta-analyse, 15 studies)'],
            ['Dagbehandeling', 'opname 0 tegen 4,0 dagen na lobectomie'],
            ['Lagere kosten', 'ruim 15% lager dan lobectomie (China)'],
        ],
    },
    crit=[
        'Papillair carcinoom <b>T1N0M0</b>, het best bij T1a (tot 1 cm), zonder agressief subtype, extrathyreoïdale uitbreiding of klier- of afstandsmetastasen (JAMA Surg 2024).',
        'Ligging met voldoende afstand tot nervus recurrens, trachea en oesofagus; behandeling door een ervaren arts (Yan' + NB + 'et al., Eur Radiol 2025).',
        '<b>Recidief in de halsklieren</b> bij chirurgisch risico of na eerdere halsklierdissectie, vooral bij hooguit 3 klieren kleiner dan 2 cm (Ye et al., Int J Hyperthermia 2026).',
    ],
    lim=[
        '<b>T1b</b> (1 tot 2 cm): de tumor verdween minder vaak, 71,4% tegen 99,4% bij T1a (JAMA Otolaryngol Head Neck Surg 2024).',
        '<b>Multifocaal of T2</b>: buiten de gangbare indicatie; multifocaliteit voorspelde lokale progressie (HR 2,27; JAMA Surg 2024).',
        '<b>Geen resectiepreparaat</b>: geen definitieve stadiëring; bij 12 later geopereerde patiënten had iedereen resttumor (Ma et al., Thyroid 2018).',
    ],
    results=[
        '<b>Lokale controle</b>: ziektevrije overleving 95,7% na 8 jaar in een RFA-cohort van 1613 patiënten (JAMA Surg 2024) en 93,9% na 10 jaar bij 179 patiënten (JAMA Otolaryngol Head Neck Surg 2024); lokaal recidief na 5 jaar 2% (Li et al., Acad Radiol 2025).',
        '<b>T1a tegen T1b</b>: complete verdwijning 99,4% tegen 71,4% (JAMA Otolaryngol Head Neck Surg 2024); in een meta-analyse van 9787 tumoren 89,2% tegen 58,8% (Korean J Radiol 2026).',
        '<b>Kandidaten voor active surveillance</b>: cumulatieve progressie 3,1% na mediaan 30 maanden bij 100 patiënten, prospectief en zonder controlegroep (Thyroid 2024).',
        '<b>Risicofactoren</b>: subcapsulaire ligging binnen 2 mm (HR 3,36) en multifocaliteit (HR 2,27) (JAMA Surg 2024); in een multicentrisch microcarcinoomcohort was subcapsulaire ligging geen risicofactor (HR 1,3; Jing' + NB + 'et al., Int J Hyperthermia 2026).',
        '<b>Recidief in de hals</b>: verdwijning van de klier 87,6% na microwave tot 58,4% na ethanol, indirect vergeleken (Toraih et al., Surg Oncol 2024); majeure complicaties 4,0%, bij centrale klieren 12,0% (Zhang et al., Front Endocrinol 2022).',
        '<b>Veiligheid</b>: complicaties 2,0%, majeur 0,4% (JAMA Surg 2024); gepoold majeur 0,7% (Choi et al., Thyroid 2020).',
    ],
    alts=[
        ['Active surveillance', 'Bij T1a de eerste overweging volgens ATA 2025; geen ingreep, wel regelmatige echografie. Patiënten rapporteerden een gelijke of betere kwaliteit van leven dan na chirurgie (van Dijk et al., JAMA Otolaryngol Head Neck Surg 2026).'],
        ['Lobectomie of thyreoïdectomie', 'De standaard bij grotere, multifocale of agressieve tumoren en bij klier- of afstandsmetastasen; geeft definitieve stadiëring.'],
        ['Halsklierdissectie (heroperatie)', 'Standaard bij recidief in de halsklieren, zeker bij grotere of talrijke klieren.'],
        ['Radioactief jodium', 'Bij jodiumgevoelige rest- of recidiefziekte; ablatie is vooral bedoeld voor jodiumrefractaire halsrecidieven.'],
        ['Percutane ethanolablatie', 'Genoemd bij recidief halsklierziekte (ATA 2025); niet aanbevolen voor het primaire microcarcinoom (ETA en CIRSE 2021).'],
    ],
    res_noot='Er is geen gerandomiseerde vergelijking met chirurgie of active surveillance. Vrijwel alle vergelijkingen komen uit Chinese centra, deels van dezelfde groepen met overlappende patiënten, en de follow-up is kort voor een tumor die zelden groeit.',
    gl_kort={
        GL['cons']: 'Aanbevolen als een van de eerstelijnsbehandelingen bij T1aN0M0 (sterke aanbeveling, hoge bewijskracht) en als alternatief bij T1bN0M0 als de patiënt active surveillance en chirurgie afwijst of niet operabel is (matige aanbeveling). Laesie ten minste 0,5 cm van nervus recurrens, trachea en oesofagus; levenslange hormoonsubstitutie is niet nodig. Gerandomiseerde vergelijkingen met chirurgie ontbreken.',
        GL['eta']: 'Overweeg thermale ablatie bij laag-risico microcarcinoom bij chirurgisch risico, korte levensverwachting, comorbiditeit of onwil tot chirurgie of active surveillance (zwakke aanbeveling, matige bewijskracht); laser, RFA en microwave zijn gelijkwaardig, ethanol en HIFU niet aanbevolen. Bij jodiumrefractaire halsrecidieven een alternatief voor halsklierdissectie bij chirurgisch risico (zwakke aanbeveling).',
        GL['ata']: 'Percutane ablatie van T1a is een alternatief voor chirurgie bij geselecteerde patiënten na bespreking van voor- en nadelen, met active surveillance als eerste overweging. Ethanolablatie en RFA zijn een alternatief bij recidief of restziekte bij hoog risico op complicaties van heroperatie.',
        GL['etab']: 'Gaat over benigne noduli: ablatie van maligne noduli, primair of gemetastaseerd, valt buiten deze richtlijn.',
    },
    vgl_sam={
        'ablatie|chirurgie': 'Geen RCT. Meta-analyses van observationele studies vonden geen significant verschil in recidief (OR 1,41; Gatta et al., Endocrine 2026) en minder complicaties na ablatie (OR 0,26). In gematchte cohorten lag de progressie meestal numeriek hoger na ablatie (4,7% tegen 3,4%; Int J Surg 2024). Bij recidief in de hals: complicaties 11,3% tegen 45,1% (Xie et al., Front Endocrinol 2026).',
        'mwa|rfa': 'Eén gematchte retrospectieve studie vond geen verschil: progressie 3,3% na RFA tegen 3,7% na microwave (p=0,793), complicaties 1,4% tegen 1,9% (Yan' + NB + 'et al., Eur Radiol 2025). Dit berust op één studie.',
    },
    res_groepen=[
        {'id': 't1', 'titel': 'Laag-risico T1N0M0, vooral T1a',
         'regels': [
             {'m': 'Ziektevrije overleving na 8 jaar (RFA)', 'g': '95,7%', 'b': '1613 patiënten; complete verdwijning 85,3% (JAMA Surg 2024)'},
             {'m': 'Ziektevrije overleving na 10 jaar', 'g': '93,9%', 'b': '179 patiënten, vier centra; progressie 6,1% (JAMA Otolaryngol Head Neck Surg 2024)'},
             {'m': 'Lokaal recidief na 5 jaar (meta-analyse)', 'g': '2%', 'b': '6 studies, 2229 patiënten (Li et al., Acad Radiol 2025); geen recidief in 3 studies met 207 patiënten (Cho et al., Eur Radiol 2021)'},
             {'m': 'Progressie bij kandidaten voor active surveillance', 'g': '3,1%', 'b': '100 patiënten, prospectief, mediaan 30 maanden, zonder controlegroep (Thyroid 2024)'},
         ],
         'vgl_sam': {'ablatie|chirurgie': {
             'k': 'Geen significant verschil in recidief tegenover chirurgie in meta-analyses van observationele studies, met <span class="irplus">minder complicaties</span>; in de meeste cohorten iets meer progressie na ablatie.',
             'l': 'Recidief OR 1,41 (95% BI 0,87 tot 2,29; Gatta et al., Endocrine 2026) en OR 1,17 (95% BI 0,67 tot 2,02; Feng et al., Int J Surg 2025). Progressie 4,7% tegen 3,4% na mediaan 96,5 maanden (Int J Surg 2024) en 2,48% tegen 1,14% in een prospectief cohort (Mayo Clin Proc Innov Qual Outcomes 2026).',
             'b': '<span class="irplus">Complicaties OR 0,26</span> (Gatta et al., Endocrine 2026) en 0,7% tegen 5,2% (Int J Surg 2024), maar majeure complicaties 5,4% tegen 6,3% (Radiology 2022). Opname 0 tegen 4,0 dagen, kosten ruim 15% lager (China; Int J Surg 2024).',
             'f': 'Betere kwaliteit van leven na 3 tot 6 maanden, niet meer na 12 maanden (van Dijk et al., JAMA Otolaryngol Head Neck Surg 2026); minder littekenproblemen (Zhou et al., Sci Rep 2026).',
             'n': 'Geen RCT: meta-analyses van observationele studies en gematchte cohorten, vrijwel allemaal uit China en deels met overlappende patiënten.'}}},
        {'id': 'buiten', 'titel': 'T1b, T2 en multifocaal',
         'regels': [
             {'m': 'Complete verdwijning bij T1b', 'g': '71,4%', 'b': 'Tegen 99,4% bij T1a (JAMA Otolaryngol Head Neck Surg 2024); 58,8% tegen 89,2% in een meta-analyse (Korean J Radiol 2026)'},
             {'m': 'Multifocaliteit en lokale progressie', 'g': 'HR 2,27', 'b': 'RFA-cohort van 1613 patiënten (JAMA Surg 2024)'},
         ],
         'vgl_sam': {'ablatie|chirurgie': {
             'k': 'Bij multifocale en T2-tumoren numeriek meer progressie na ablatie, zonder significant verschil in kleine gematchte cohorten.',
             'p': '5-jaars progressievrije overleving 77,2% tegen 83,1% bij multifocale tumoren (p=0,36; Zhao et al., Radiology 2024) en 86,4% tegen 89,6% bij T2 (p=0,37; Liu et al., Oncologist 2025).',
             'b': 'Permanente heesheid (2,2%) en hypoparathyreoïdie (4,0%) alleen na resectie (Zhao et al., Radiology 2024); bij T2 heesheid 12,7% na ablatie tegen 8,7% (Liu et al., Oncologist 2025).',
             'n': 'Twee retrospectieve gematchte studies met korte follow-up, buiten de gangbare indicatie.'}}},
        {'id': 'recidief', 'titel': 'Recidief in de halsklieren',
         'regels': [
             {'m': 'Verdwijning van de klier (meta-analyse, 1061 klieren)', 'g': '87,6%', 'b': 'Na microwave, 72,1% na RFA; indirecte vergelijking (Toraih et al., Surg Oncol 2024)'},
             {'m': 'Majeure complicaties bij centrale klieren', 'g': '12,0%', 'b': 'Over alle klieren 4,0%; 18 studies, 321 patiënten (Zhang et al., Front Endocrinol 2022)'},
             {'m': 'Complete verdwijning na RFA en ethanol', 'g': '68,8% en 53,4%', 'b': 'Niet significant verschillend; 10 studies, 270 patiënten (Suh et al., Thyroid 2016)'},
         ],
         'vgl_sam': {'ablatie|chirurgie': {
             'k': 'Lokaal recidief gelijk aan heroperatie, met <span class="irplus">minder complicaties</span> in een gematchte studie.',
             'l': '5,6% tegen 7,0% (p=1,000) bij klieren naast de zenuw (Xie et al., Front Endocrinol 2026); geen verschil na 36 maanden (Ye et al., Int J Hyperthermia 2026).',
             'b': '<span class="irplus">Complicaties 11,3% tegen 45,1%</span>, permanente heesheid 2,8% tegen 7,0%, opname 1,07 tegen 10,24 dagen (Xie et al., Front Endocrinol 2026); in de tweede studie vergelijkbare complicaties (alle p&gt;0,7; Ye et al., Int J Hyperthermia 2026).',
             'n': 'Twee retrospectieve studies, één gematcht; follow-up twee tot drie jaar.'}}},
        {'id': 'veilig', 'titel': 'Veiligheid en techniek',
         'regels': [
             {'m': 'Complicaties na RFA', 'g': '2,0%', 'b': 'Majeur 0,4%; 1613 patiënten (JAMA Surg 2024)'},
             {'m': 'Subcapsulaire ligging binnen 2 mm', 'g': 'HR 3,36', 'b': 'Voor lokale progressie (JAMA Surg 2024); geen risicofactor in een microcarcinoomcohort, HR 1,3 (Jing' + NB + 'et al., Int J Hyperthermia 2026)'},
             {'m': 'Progressie met en zonder kapselinvasie', 'g': '2% tegen 1%', 'b': 'Microwave, prospectief, 461 deelnemers (Zheng et al., Radiology 2023)'},
             {'m': 'Resttumor bij later geopereerde patiënten', 'g': '12 van 12', 'b': 'Geselecteerde serie; kliermetastasen bij 8 van 12 (Ma et al., Thyroid 2018)'},
         ],
         'vgl_sam': {'mwa|rfa': {
             'k': 'Geen verschil tussen RFA en microwave in progressie of complicaties.',
             'l': 'Progressie 3,3% na RFA tegen 3,7% na microwave (p=0,793) (Yan' + NB + 'et al., Eur Radiol 2025).',
             'b': 'Complicaties 1,4% tegen 1,9% (p=1,000) (Yan' + NB + 'et al., Eur Radiol 2025).',
             'n': 'Dit berust op één gematchte retrospectieve studie; de microwavegroep was veel kleiner.'}}},
    ],
    vgl_res={
        U['yanthy']: 'Na matching (332 per groep, mediaan 48,3 maanden) lokale progressie 3,3% na RFA tegen 1,8% na lobectomie (p=0,209); <span class="irplus">complicaties 0% tegen 4,5%</span>, opname 0 tegen 7,0 dagen.',
        U['ye']: 'Geen verschil in recidief na 36 maanden (p=0,54) en vergelijkbare complicaties (alle p&gt;0,7); kortere ingreep en opname en lagere kosten na ablatie. Niet gecorrigeerd voor selectie.',
        U['gatta']: '15 studies, 5583 patiënten: lokaal recidief OR 1,41 (95% BI 0,87 tot 2,29), niet significant; <span class="irplus">complicaties OR 0,26</span>; opname 5,19 dagen korter.',
        U['wang']: 'Eén centrum, 10 jaar volledige follow-up: geen significant verschil in progressievrije overleving; permanente complicaties alleen na resectie. Groepsgroottes en p-waarden staan niet in het abstract.',
        U['xie']: '71 gematchte paren, klieren naast de zenuw: lokaal recidief 5,6% tegen 7,0% (p=1,000); <span class="irplus">complicaties 11,3% tegen 45,1%</span>; permanente heesheid 2,8% tegen 7,0%.',
        U['zhou']: '150 per groep: beide groepen bereikten binnen twee jaar de kwaliteit van leven van de referentiepopulatie; <span class="irplus">minder littekenproblemen</span> en betere psychologische scores na RFA.',
        U['vandijk']: '13 studies, 242 ablatiepatiënten: betere kwaliteit van leven dan na chirurgie na 3 tot 6 maanden, niet meer na 12 maanden (lage zekerheid); active surveillance scoorde consequent beter dan chirurgie.',
        U['dou']: 'Prospectief, toewijzing na overleg, 444 tegen 439: progressie 2,48% tegen 1,14%; non-inferioriteit niet eenduidig aangetoond. Complicaties vergelijkbaar (p=0,08); kortere opname en lagere kosten.',
        U['jingep']: '519 gematchte paren, subcapsulair: progressie 4,0% tegen 2,7% en 5-jaars progressievrije overleving 95,8% tegen 97,2% (niet significant); <span class="irplus">complicaties 0,4% tegen 2,1%</span> (p=0,01).',
        U['feng']: '8 meta-analyses, 7025 patiënten: recidief OR 1,17 (95% BI 0,67 tot 2,02), niet significant; <span class="irplus">complicaties OR 0,43</span>; bewijs matig tot laag, mediaan 25 maanden.',
        U['yaner']: 'Na matching progressie 3,3% na RFA tegen 3,7% na microwave (p=0,793) en complicaties 1,4% tegen 1,9%; ook bij T1a en T1b afzonderlijk geen verschil.',
        U['liu']: '63 tegen 126 gematcht: progressie 11,1% tegen 7,9% (p=0,59) en heesheid 12,7% tegen 8,7% (p=0,444), numeriek ongunstiger na ablatie; te klein om een verschil uit te sluiten.',
        U['yanijs']: 'Mediaan 96,5 maanden: progressie 4,7% tegen 3,4% (p=0,307), niet significant; <span class="irplus">complicaties 0,7% tegen 5,2%</span>, opname 0 tegen 4,0 dagen.',
        U['zhao']: 'Multifocaal, 229 tegen 453: 5-jaars progressievrije overleving 77,2% tegen 83,1% (p=0,36), korte follow-up; permanente heesheid en hypoparathyreoïdie alleen na resectie.',
        U['wei']: 'Progressie 4,0% tegen 4,0% (T1b 6,8% tegen 5,0%); majeure complicaties 5,4% tegen 6,3% (p=0,75); permanente heesheid alleen na resectie (1,7%).',
        U['jingrad']: '183 gematchte paren, paratracheaal: progressie 3,3% tegen 2,2% (p=0,79); complicaties 1,1% tegen 3,3% (p=0,28); <span class="irplus">opname 0 tegen 6,0 dagen</span>.',
    },
)

# ======================================================================== ENGLISH
T['en'] = dict(
    lay=2,
    naam_kort='Ablation',
    grade='Evidence: no RCT; meta-analyses of observational comparisons and large matched cohorts, almost all from China',
    date='Reviewed: 19 Dec 2026 · v2.0',
    bl=('In low-risk papillary thyroid carcinoma up to 1 cm, ultrasound-guided thermal ablation is a recognised option alongside active surveillance and surgery.\n\n'
        'In meta-analyses of observational comparisons, recurrence did not differ significantly from surgery (OR 1.41; Gatta et al., Endocrine 2026), '
        'but in most matched cohorts progression was numerically slightly higher after ablation. In T1b the tumour disappears less often and the recommendation is weaker. '
        'In recurrent nodal disease of the neck, ablation is an alternative to reoperation. A randomised comparison is lacking.'),
    sterk={
        'punten': [
            '<b>Fewer complications than surgery</b>: OR 0.26 in a meta-analysis of 15 studies (Gatta et al., Endocrine 2026); in recurrent neck disease 11.3% versus 45.1% after reoperation (Xie et al., Front Endocrinol 2026). Permanent hoarseness and hypoparathyroidism only after resection (Radiology 2024).',
            '<b>Day case, lower cost, thyroid preserved</b>: hospital stay 0 versus 4.0 days, costs over 15% lower than lobectomy (China; Int J Surg 2024); in a Canadian model less costly and more effective than surgery (Ont Health Technol Assess Ser 2026). No replacement after ten years (Eur Radiol 2026).',
            '<b class="kant">Caveat</b>: the complication advantage is not shown everywhere: major complications 5.4% versus 6.3% (p=0.75; Radiology 2022) and similar complications in a prospective cohort (p=0.08; Mayo Clin Proc Innov Qual Outcomes 2026). Active surveillance avoids any procedure.',
        ],
        'bronnen': [
            {'t': 'Gatta et al., Endocrine 2026 (meta-analysis versus surgery)', 'u': U['gatta']},
            {'t': 'Xie et al., Front Endocrinol 2026 (reoperation)', 'u': U['xie']},
            {'t': 'Zhao et al., Radiology 2024 (multifocal, resection)', 'u': U['zhao']},
            {'t': 'Yan et al., Int J Surg 2024 (hospital stay and cost)', 'u': U['yanijs']},
            {'t': 'Ontario Health 2026 (cost model)', 'u': U['ohta']},
            {'t': 'Wang et al., Eur Radiol 2026 (thyroid function after ten years)', 'u': U['wang']},
            {'t': 'Wei et al., Radiology 2022 (major complications)', 'u': U['wei']},
            {'t': 'Dou et al., Mayo Clin Proc Innov Qual Outcomes 2026 (prospective)', 'u': U['dou']},
        ],
        'kort': [
            ['Fewer complications', 'OR 0.26 versus surgery (meta-analysis, 15 studies)'],
            ['Day case', 'hospital stay 0 versus 4.0 days after lobectomy'],
            ['Lower cost', 'over 15% lower than lobectomy (China)'],
        ],
    },
    crit=[
        'Papillary carcinoma <b>T1N0M0</b>, best in T1a (up to 1 cm), without aggressive subtype, extrathyroidal extension or nodal or distant metastases (JAMA Surg 2024).',
        'Location with sufficient distance from the recurrent laryngeal nerve, trachea and oesophagus; treatment by an experienced physician (Yan' + NB + 'et al., Eur Radiol 2025).',
        '<b>Recurrence in the neck nodes</b> with surgical risk or after previous neck dissection, especially with at most 3 nodes smaller than 2 cm (Ye et al., Int J Hyperthermia 2026).',
    ],
    lim=[
        '<b>T1b</b> (1 to 2 cm): the tumour disappeared less often, 71.4% versus 99.4% in T1a (JAMA Otolaryngol Head Neck Surg 2024).',
        '<b>Multifocal or T2</b>: outside the usual indication; multifocality predicted local progression (HR 2.27; JAMA Surg 2024).',
        '<b>No resection specimen</b>: no definitive staging; among 12 patients operated on later, every one had residual tumour (Ma et al., Thyroid 2018).',
    ],
    results=[
        '<b>Local control</b>: disease-free survival 95.7% at 8 years in an RFA cohort of 1613 patients (JAMA Surg 2024) and 93.9% at 10 years in 179 patients (JAMA Otolaryngol Head Neck Surg 2024); local recurrence at 5 years 2% (Li et al., Acad Radiol 2025).',
        '<b>T1a versus T1b</b>: complete disappearance 99.4% versus 71.4% (JAMA Otolaryngol Head Neck Surg 2024); in a meta-analysis of 9787 tumours 89.2% versus 58.8% (Korean J Radiol 2026).',
        '<b>Candidates for active surveillance</b>: cumulative progression 3.1% after a median of 30 months in 100 patients, prospective and without a control group (Thyroid 2024).',
        '<b>Risk factors</b>: subcapsular location within 2 mm (HR 3.36) and multifocality (HR 2.27) (JAMA Surg 2024); in a multicentre microcarcinoma cohort subcapsular location was not a risk factor (HR 1.3; Jing' + NB + 'et al., Int J Hyperthermia 2026).',
        '<b>Recurrence in the neck</b>: node disappearance 87.6% after microwave to 58.4% after ethanol, compared indirectly (Toraih et al., Surg Oncol 2024); major complications 4.0%, 12.0% for central nodes (Zhang et al., Front Endocrinol 2022).',
        '<b>Safety</b>: complications 2.0%, major 0.4% (JAMA Surg 2024); pooled major 0.7% (Choi et al., Thyroid 2020).',
    ],
    alts=[
        ['Active surveillance', 'The first consideration in T1a according to ATA 2025; no procedure, but regular ultrasound. Patients reported equal or better quality of life than after surgery (van Dijk et al., JAMA Otolaryngol Head Neck Surg 2026).'],
        ['Lobectomy or thyroidectomy', 'The standard for larger, multifocal or aggressive tumours and for nodal or distant metastases; provides definitive staging.'],
        ['Neck dissection (reoperation)', 'Standard for recurrence in the neck nodes, especially with larger or numerous nodes.'],
        ['Radioactive iodine', 'For iodine-avid residual or recurrent disease; ablation is mainly intended for iodine-refractory neck recurrences.'],
        ['Percutaneous ethanol ablation', 'Mentioned for recurrent nodal disease (ATA 2025); not recommended for primary microcarcinoma (ETA and CIRSE 2021).'],
    ],
    res_noot='There is no randomised comparison with surgery or active surveillance. Almost all comparisons come from Chinese centres, partly from the same groups with overlapping patients, and follow-up is short for a tumour that rarely grows.',
    gl_kort={
        GL['cons']: 'Recommended as one of the first-line treatments for T1aN0M0 (strong recommendation, high-quality evidence) and as an alternative for T1bN0M0 when the patient declines active surveillance and surgery or is ineligible for surgery (moderate recommendation). Lesion at least 0.5 cm from the recurrent laryngeal nerve, trachea and oesophagus; lifelong hormone replacement is not needed. Randomised comparisons with surgery are lacking.',
        GL['eta']: 'Consider thermal ablation for low-risk microcarcinoma in patients with surgical risk, short life expectancy, comorbidity or unwillingness to undergo surgery or active surveillance (weak recommendation, moderate-quality evidence); laser, RFA and microwave are equivalent, ethanol and HIFU not recommended. For iodine-refractory neck recurrences an alternative to neck dissection in patients with surgical risk (weak recommendation).',
        GL['ata']: 'Percutaneous ablation of T1a is an alternative to surgery in selected patients after discussing benefits and harms, with active surveillance as the first consideration. Ethanol ablation and RFA are an alternative for recurrent or persistent disease in patients at high risk of complications from reoperation.',
        GL['etab']: 'Concerns benign nodules: ablation of malignant nodules, primary or metastatic, is outside the scope of this guideline.',
    },
    vgl_sam={
        'ablatie|chirurgie': 'No RCT. Meta-analyses of observational studies found no significant difference in recurrence (OR 1.41; Gatta et al., Endocrine 2026) and fewer complications after ablation (OR 0.26). In matched cohorts progression was mostly numerically higher after ablation (4.7% versus 3.4%; Int J Surg 2024). In recurrent neck disease: complications 11.3% versus 45.1% (Xie et al., Front Endocrinol 2026).',
        'mwa|rfa': 'One matched retrospective study found no difference: progression 3.3% after RFA versus 3.7% after microwave (p=0.793), complications 1.4% versus 1.9% (Yan' + NB + 'et al., Eur Radiol 2025). This rests on a single study.',
    },
    res_groepen=[
        {'id': 't1', 'titel': 'Low-risk T1N0M0, mainly T1a',
         'regels': [
             {'m': 'Disease-free survival at 8 years (RFA)', 'g': '95.7%', 'b': '1613 patients; complete disappearance 85.3% (JAMA Surg 2024)'},
             {'m': 'Disease-free survival at 10 years', 'g': '93.9%', 'b': '179 patients, four centres; progression 6.1% (JAMA Otolaryngol Head Neck Surg 2024)'},
             {'m': 'Local recurrence at 5 years (meta-analysis)', 'g': '2%', 'b': '6 studies, 2229 patients (Li et al., Acad Radiol 2025); no recurrence in 3 studies with 207 patients (Cho et al., Eur Radiol 2021)'},
             {'m': 'Progression in candidates for active surveillance', 'g': '3.1%', 'b': '100 patients, prospective, median 30 months, no control group (Thyroid 2024)'},
         ],
         'vgl_sam': {'ablatie|chirurgie': {
             'k': 'No significant difference in recurrence versus surgery in meta-analyses of observational studies, with <span class="irplus">fewer complications</span>; most cohorts show slightly more progression after ablation.',
             'l': 'Recurrence OR 1.41 (95% CI 0.87 to 2.29; Gatta et al., Endocrine 2026) and OR 1.17 (95% CI 0.67 to 2.02; Feng et al., Int J Surg 2025). Progression 4.7% versus 3.4% after a median of 96.5 months (Int J Surg 2024) and 2.48% versus 1.14% in a prospective cohort (Mayo Clin Proc Innov Qual Outcomes 2026).',
             'b': '<span class="irplus">Complications OR 0.26</span> (Gatta et al., Endocrine 2026) and 0.7% versus 5.2% (Int J Surg 2024), but major complications 5.4% versus 6.3% (Radiology 2022). Hospital stay 0 versus 4.0 days, costs over 15% lower (China; Int J Surg 2024).',
             'f': 'Better quality of life at 3 to 6 months, no longer at 12 months (van Dijk et al., JAMA Otolaryngol Head Neck Surg 2026); fewer scar problems (Zhou et al., Sci Rep 2026).',
             'n': 'No RCT: meta-analyses of observational studies and matched cohorts, almost all from China and partly with overlapping patients.'}}},
        {'id': 'buiten', 'titel': 'T1b, T2 and multifocal',
         'regels': [
             {'m': 'Complete disappearance in T1b', 'g': '71.4%', 'b': 'Versus 99.4% in T1a (JAMA Otolaryngol Head Neck Surg 2024); 58.8% versus 89.2% in a meta-analysis (Korean J Radiol 2026)'},
             {'m': 'Multifocality and local progression', 'g': 'HR 2.27', 'b': 'RFA cohort of 1613 patients (JAMA Surg 2024)'},
         ],
         'vgl_sam': {'ablatie|chirurgie': {
             'k': 'In multifocal and T2 tumours numerically more progression after ablation, without a significant difference in small matched cohorts.',
             'p': '5-year progression-free survival 77.2% versus 83.1% in multifocal tumours (p=0.36; Zhao et al., Radiology 2024) and 86.4% versus 89.6% in T2 (p=0.37; Liu et al., Oncologist 2025).',
             'b': 'Permanent hoarseness (2.2%) and hypoparathyroidism (4.0%) only after resection (Zhao et al., Radiology 2024); in T2 hoarseness 12.7% after ablation versus 8.7% (Liu et al., Oncologist 2025).',
             'n': 'Two retrospective matched studies with short follow-up, outside the usual indication.'}}},
        {'id': 'recidief', 'titel': 'Recurrence in the neck nodes',
         'regels': [
             {'m': 'Node disappearance (meta-analysis, 1061 nodes)', 'g': '87.6%', 'b': 'After microwave, 72.1% after RFA; indirect comparison (Toraih et al., Surg Oncol 2024)'},
             {'m': 'Major complications for central nodes', 'g': '12.0%', 'b': 'Across all nodes 4.0%; 18 studies, 321 patients (Zhang et al., Front Endocrinol 2022)'},
             {'m': 'Complete disappearance after RFA and ethanol', 'g': '68.8% and 53.4%', 'b': 'Not significantly different; 10 studies, 270 patients (Suh et al., Thyroid 2016)'},
         ],
         'vgl_sam': {'ablatie|chirurgie': {
             'k': 'Local recurrence equal to reoperation, with <span class="irplus">fewer complications</span> in a matched study.',
             'l': '5.6% versus 7.0% (p=1.000) for nodes adjacent to the nerve (Xie et al., Front Endocrinol 2026); no difference at 36 months (Ye et al., Int J Hyperthermia 2026).',
             'b': '<span class="irplus">Complications 11.3% versus 45.1%</span>, permanent hoarseness 2.8% versus 7.0%, hospital stay 1.07 versus 10.24 days (Xie et al., Front Endocrinol 2026); in the second study similar complications (all p&gt;0.7; Ye et al., Int J Hyperthermia 2026).',
             'n': 'Two retrospective studies, one matched; follow-up two to three years.'}}},
        {'id': 'veilig', 'titel': 'Safety and technique',
         'regels': [
             {'m': 'Complications after RFA', 'g': '2.0%', 'b': 'Major 0.4%; 1613 patients (JAMA Surg 2024)'},
             {'m': 'Subcapsular location within 2 mm', 'g': 'HR 3.36', 'b': 'For local progression (JAMA Surg 2024); not a risk factor in a microcarcinoma cohort, HR 1.3 (Jing' + NB + 'et al., Int J Hyperthermia 2026)'},
             {'m': 'Progression with and without capsular invasion', 'g': '2% versus 1%', 'b': 'Microwave, prospective, 461 participants (Zheng et al., Radiology 2023)'},
             {'m': 'Residual tumour in patients operated on later', 'g': '12 of 12', 'b': 'Selected series; nodal metastases in 8 of 12 (Ma et al., Thyroid 2018)'},
         ],
         'vgl_sam': {'mwa|rfa': {
             'k': 'No difference between RFA and microwave in progression or complications.',
             'l': 'Progression 3.3% after RFA versus 3.7% after microwave (p=0.793) (Yan' + NB + 'et al., Eur Radiol 2025).',
             'b': 'Complications 1.4% versus 1.9% (p=1.000) (Yan' + NB + 'et al., Eur Radiol 2025).',
             'n': 'This rests on one matched retrospective study; the microwave group was much smaller.'}}},
    ],
    vgl_res={
        U['yanthy']: 'After matching (332 per group, median 48.3 months) local progression 3.3% after RFA versus 1.8% after lobectomy (p=0.209); <span class="irplus">complications 0% versus 4.5%</span>, hospital stay 0 versus 7.0 days.',
        U['ye']: 'No difference in recurrence at 36 months (p=0.54) and similar complications (all p&gt;0.7); shorter procedure and stay and lower costs after ablation. Not adjusted for selection.',
        U['gatta']: '15 studies, 5583 patients: local recurrence OR 1.41 (95% CI 0.87 to 2.29), not significant; <span class="irplus">complications OR 0.26</span>; hospital stay 5.19 days shorter.',
        U['wang']: 'Single centre, 10 years of complete follow-up: no significant difference in progression-free survival; permanent complications only after resection. Group sizes and p-values are not in the abstract.',
        U['xie']: '71 matched pairs, nodes adjacent to the nerve: local recurrence 5.6% versus 7.0% (p=1.000); <span class="irplus">complications 11.3% versus 45.1%</span>; permanent hoarseness 2.8% versus 7.0%.',
        U['zhou']: '150 per group: both groups reached the quality of life of the reference population within two years; <span class="irplus">fewer scar problems</span> and better psychological scores after RFA.',
        U['vandijk']: '13 studies, 242 ablation patients: better quality of life than after surgery at 3 to 6 months, no longer at 12 months (low certainty); active surveillance consistently scored better than surgery.',
        U['dou']: 'Prospective, allocation after consultation, 444 versus 439: progression 2.48% versus 1.14%; non-inferiority not clearly shown. Similar complications (p=0.08); shorter stay and lower costs.',
        U['jingep']: '519 matched pairs, subcapsular: progression 4.0% versus 2.7% and 5-year progression-free survival 95.8% versus 97.2% (not significant); <span class="irplus">complications 0.4% versus 2.1%</span> (p=0.01).',
        U['feng']: '8 meta-analyses, 7025 patients: recurrence OR 1.17 (95% CI 0.67 to 2.02), not significant; <span class="irplus">complications OR 0.43</span>; moderate to low quality evidence, median 25 months.',
        U['yaner']: 'After matching progression 3.3% after RFA versus 3.7% after microwave (p=0.793) and complications 1.4% versus 1.9%; no difference in T1a and T1b separately either.',
        U['liu']: '63 versus 126 matched: progression 11.1% versus 7.9% (p=0.59) and hoarseness 12.7% versus 8.7% (p=0.444), numerically worse after ablation; too small to exclude a difference.',
        U['yanijs']: 'Median 96.5 months: progression 4.7% versus 3.4% (p=0.307), not significant; <span class="irplus">complications 0.7% versus 5.2%</span>, hospital stay 0 versus 4.0 days.',
        U['zhao']: 'Multifocal, 229 versus 453: 5-year progression-free survival 77.2% versus 83.1% (p=0.36), short follow-up; permanent hoarseness and hypoparathyroidism only after resection.',
        U['wei']: 'Progression 4.0% versus 4.0% (T1b 6.8% versus 5.0%); major complications 5.4% versus 6.3% (p=0.75); permanent hoarseness only after resection (1.7%).',
        U['jingrad']: '183 matched pairs, paratracheal: progression 3.3% versus 2.2% (p=0.79); complications 1.1% versus 3.3% (p=0.28); <span class="irplus">hospital stay 0 versus 6.0 days</span>.',
    },
)

POP = {'t1': ['yanthy', 'gatta', 'wang', 'zhou', 'vandijk', 'dou', 'jingep', 'feng', 'yanijs', 'wei', 'jingrad'],
       'buiten': ['liu', 'zhao'], 'recidief': ['xie', 'ye'], 'veilig': ['yaner']}

for taal, t in (('nl', nl), ('en', en)):
    v = T[taal]
    for f in ('lay', 'naam_kort', 'grade', 'date', 'bl', 'sterk', 'crit', 'lim', 'results', 'alts', 'res_noot',
              'gl_kort', 'vgl_sam', 'res_groepen'):
        t[f] = v[f]
    t['vgl_res'] = {sl(u): x for u, x in v['vgl_res'].items()}
    t['vgl_pop'] = {sl(U[n_]): g for g, ns in POP.items() for n_ in ns}
    t.pop('nl_regel', None)  # geen Nederlandse richtlijn op de pagina

# pos: g kort, l leeg (crit en lim dekken de grens), v blijft als bron
c['pos'][KID]['nl']['g'] = 'Bij T1aN0M0 een eerstelijnsoptie volgens het internationale consensus (2024), bij T1b een alternatief; ETA en CIRSE (2021) voorzichtiger, bij chirurgisch risico of onwil; ATA 2025 legt bij T1a de nadruk op active surveillance.'
c['pos'][KID]['en']['g'] = 'In T1aN0M0 a first-line option per the international consensus (2024), in T1b an alternative; ETA and CIRSE (2021) more cautious, for surgical risk or unwillingness; ATA 2025 emphasises active surveillance in T1a.'
c['pos'][KID]['nl']['l'] = ''
c['pos'][KID]['en']['l'] = ''

c['bijgewerkt'] = DATUM
sla('content.json', c)

# ---------- vergelijkingen-correcties ----------
vc = laad('pipeline/vergelijkingen-correcties.json')
DOOR = 'paginamodel ' + DATUM
for u, vs, reden in [
    (U['jingrad'], ['ablatie', 'chirurgie'], 'thermale ablatie tegenover partiële thyreoïdectomie (niet automatisch herkend)'),
    (U['yaner'], ['mwa', 'rfa'], 'RFA tegenover microwave-ablatie (automatisch fout herkend als combinatie)'),
    (U['yanijs'], ['ablatie', 'chirurgie'], 'thermale ablatie tegenover lobectomie (automatisch fout herkend als combinatie)'),
    (U['vandijk'], ['ablatie', 'chirurgie'], 'kwaliteit van leven na ablatie, active surveillance en chirurgie (automatisch fout herkend als RFA plus chirurgie)'),
]:
    vc['pubs'][sl(u)] = {'vs': vs, 'reden': reden, 'door': DOOR}
sla('pipeline/vergelijkingen-correcties.json', vc)

# ---------- paginamodel.json en nagelopen.json ----------
NOTITIES = (
    'Richtlijnen: geen van de vier richtlijnpagina\'s was te openen (Radiology-consensus, ETA/CIRSE 2021, ATA 2025 en ETA 2020 benigne; '
    'ophalen geweigerd, richtlijnen.json meldt ze ook als onbereikbaar); gl_kort steunt op de bestaande, concrete standpunten in guides; '
    'standpunt en datum niet bijgewerkt. Het erratum bij de consensus is niet nagetrokken. Geen Nederlandse richtlijn op de pagina, dus geen nl_regel; '
    'de NL-richtlijn schildkliercarcinoom zou nagelezen moeten worden op een uitspraak over ablatie. '
    'Getallen Xie et al. (Front Endocrinol 2026: permanente heesheid 2,8% tegen 7,0%, complicaties 11,3% tegen 45,1%, opname 1,07 tegen 10,24 dagen) staan niet in het abstract; '
    'nagelezen in de volledige tekst op frontiersin.org (tabel 2 en 5; de opnameduur komt uit tabel 2, mogelijk voor matching). '
    'Voordelencheck: onderbouwd zijn complicaties (Gatta, Feng, Yan Int J Surg 2024, Xie), opname en dagbehandeling (Yan Int J Surg 2024, Jing Eur Radiol 2025), '
    'kosten (Yan Int J Surg 2024, China, ruim 15% lager; Jing Eur Radiol 2025; Ontario HTA 2026, Canadees model: RFA goedkoper en effectiever dan chirurgie), '
    'behoud van schildklierfunctie (Wang Eur Radiol 2026), kwaliteit van leven op korte termijn (van Dijk, Zhou). Kanttekening: geen verschil in majeure complicaties (Wei Radiology 2022) '
    'en vergelijkbare complicaties in het prospectieve cohort (Dou) en bij heroperatie (Ye); active surveillance zonder ingreep. '
    'Niet te onderbouwen met vergelijkende getallen: verdoving (lokaal tegen algeheel staat niet in de abstracts), herstel en terugkeer naar werk, herhaalbaarheid (alleen Cho: 4 van 5 nieuwe tumoren opnieuw geableerd, niet vergelijkend). '
    'Niet meer zichtbaar (staan in de literatuur): Gland Surgery 2024 (abstract niet in de repo, archief noemt n=19 tegen 68 op de pagina: samenvatting controleren). '
    'Mogelijk ontbrekende sleutelstudies: Chen et al., Endocrine 2022 (doi 10.1007/s12020-022-02991-3, meta-analyse kosten en complicaties ablatie tegen chirurgie) en '
    'He et al., Endocr Pract 2026 (doi 10.1016/j.eprac.2026.11.017, meta-analyse active surveillance of ablatie tegen chirurgie, met littekenlast in het voordeel van surveillance). '
    'Opzet 2: lay 2 met vier groepen (laag-risico T1N0M0; T1b, T2 en multifocaal; recidief in de halsklieren; veiligheid en techniek), vgl_sam als object voor ablatie|chirurgie (drie groepen) en mwa|rfa; '
    'correcties in vergelijkingen-correcties.json voor Jing Eur Radiol 2025, Yan Eur Radiol 2025, Yan Int J Surg 2024 en van Dijk 2026. Auteurs aangevuld: Zhou (Sci Rep 2026), Wang (Eur Radiol 2026). '
    'JAMA Surgery 2024 (Li et al.) bewust zonder auteur gelaten: anders linkt "Li et al., Acad Radiol 2025" naar het verkeerde artikel. Bij auteurs met meer publicaties (Yan, Lee, Jing) staat de verwijzing als tijdschrift en jaar; '
    'voor Yan Eur Radiol 2025 en Jing Int J Hyperthermia 2026 met een harde spatie voor et al. (site linkt dan via auteur plus tijdschrift en jaar).'
)
pm = laad('pipeline/paginamodel.json')
for p in pm['paginas']:
    if p['id'] == KID:
        p.update(status='af', datum=DATUM, notities=NOTITIES, voordelen=True, opzet2=True)
sla('pipeline/paginamodel.json', pm)

ng = laad('pipeline/nagelopen.json')
ng[KID] = DATUM
sla('pipeline/nagelopen.json', ng)
print('klaar')
