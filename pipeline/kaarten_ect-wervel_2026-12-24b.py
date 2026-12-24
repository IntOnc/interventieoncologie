#!/usr/bin/env python3
# Kaartenronde 2026-12-24 (tweede run), pagina ect-wervel (elektrochemotherapie bij radiotherapie-resistente
# epidurale wervelmetastasen), plus getal_herleiden-taken 21ed820bac, 0087a2a871, d80c8093b8, 3471b064d9
# (desmoid-cryo) en 4910013de7 (ect), en belasting_invullen ect-wervel.
# Herhaalbaar: elke stap controleert of hij al gedaan is; draai opnieuw op verse inhoud na CONFLICTEN.
#
# Bronnen van getallen (letterlijk in de repo-bestanden):
# - Cornelis et al., Cardiovasc Intervent Radiol 2019 (10.1007/s00270-019-02316-4): data/bronnen/abstracts.json
#   ("Two patients underwent percutaneous image-guided electrochemotherapy ... under cone beam computed tomography").
#   Eerste auteur en auteurs (Cornelis FH, Mir LM) uit data/archief/screening/2019.json (PubMed).
# - Deschamps et al., Eur J Cancer 2023 (10.1016/j.ejca.2023.03.012): data/archief/screening/2023.json
#   ("efficacy and safety of percutaneous electrochemotherapy ... Forty consecutive solid tumour patients").
# - Bocchi et al., J Clin Med 2023 (10.3390/jcm12196150): data/archief/screening/2023.json
#   ("Adverse events occurred in 3.4% of patients"); 9,7% uit de volledige tekst volgens pipeline/paginamodel.json.
# - Campanacci et al., Eur J Surg Oncol 2021 (10.1016/j.ejso.2021.05.004): data/bronnen/abstracts.json
#   ("one ECT session in 99 patients, two ECT sessions in 3 patients") voor belasting.json herhaalbaar.
import json, os

os.chdir(os.path.dirname(os.path.abspath(__file__)) + '/..')
DATUM = '2026-12-24'
K = 'ect-wervel'


def laad(p):
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def schrijf(p, o):
    eind = True
    if os.path.exists(p):
        with open(p, 'rb') as f:
            f.seek(-1, 2)
            eind = f.read(1) == b'\n'
    with open(p, 'w', encoding='utf-8') as f:
        json.dump(o, f, ensure_ascii=False, indent=1)
        if eind:
            f.write('\n')


def norm(u):
    u = u.lower().strip()
    for p in ('https://', 'http://'):
        if u.startswith(p):
            u = u[len(p):]
    for p in ('www.', 'dx.'):
        if u.startswith(p):
            u = u[len(p):]
    u = u.rstrip('/')
    if u.startswith('link.springer.com/article/'):
        u = 'doi.org/' + u[len('link.springer.com/article/'):]
    return u


def vervang_lijst(lst, oud, nieuw_):
    for i, s in enumerate(lst):
        if s == nieuw_:
            return True
        if s == oud:
            lst[i] = nieuw_
            return True
    print('NIET GEVONDEN:', str(oud)[:90])
    return False


def vervang_in_rij(lijst, url, idx, oud, nieuw_):
    for r in lijst:
        if norm(r[2]) == norm(url):
            if r[idx] == nieuw_:
                return True
            if r[idx] == oud:
                r[idx] = nieuw_
                return True
    print('NIET GEVONDEN in rij:', url, str(oud)[:80])
    return False


d = laad('content.json')
c = d['cards'][K]
nl, en = c['nl'], c['en']

# ---------- 1. Nieuwe publicatie in latest: Cornelis et al., CVIR 2019 ----------
COR = 'https://link.springer.com/article/10.1007/s00270-019-02316-4'
TIT = 'Percutaneous Image-Guided Electrochemotherapy of Spine Metastases: Initial Experience'
rij_nl = [TIT, 'CardioVascular and Interventional Radiology · 2019', COR,
          '<b>Opzet:</b> eerste ervaring met percutane, beeldgeleide elektrochemotherapie bij 2 patiënten met blastische '
          'wervelmetastasen in de achterwand van lumbale wervellichamen, met epidurale uitbreiding. <b>Resultaten:</b> bij '
          '2 van de 2 patiënten veilig uitgevoerd onder cone-beam-CT, met lokale controle tijdens de follow-up, minder pijn '
          'en minder beperkingen. <b>Betekenis:</b> eerste beschrijving van de percutane toepassing in de wervelkolom; '
          'twee casussen, zonder kwantitatieve uitkomstmaten.',
          201906, 'Cornelis et al.', {"d": "serie", "n": 2, "t": "B"}]
rij_en = [TIT, 'CardioVascular and Interventional Radiology · 2019', COR,
          '<b>Design:</b> first experience with percutaneous image-guided electrochemotherapy in 2 patients with blastic '
          'spine metastases involving the posterior walls of lumbar vertebral bodies, with epidural extension. '
          '<b>Results:</b> in 2 of 2 patients performed safely under cone-beam CT, with local control during follow-up, '
          'pain relief and less disability. <b>Significance:</b> first description of the percutaneous spinal '
          'application; two cases, without quantitative outcome measures.',
          201906, 'Cornelis et al.', {"d": "serie", "n": 2, "t": "B"}]
bestaand = {norm(r[2]) for L in ('core', 'latest') for r in nl[L]}
if norm(COR) not in bestaand:
    nl['latest'].append(rij_nl)
    en['latest'].append(rij_en)

# tijdschriftnaam voluit (Feddal et al.)
FED = 'https://link.springer.com/article/10.1007/s00270-025-04077-9'
for taal in (nl, en):
    vervang_in_rij(taal['latest'], FED, 1, 'Cardiovasc Intervent Radiol · 2025',
                   'CardioVascular and Interventional Radiology · 2025')

# ---------- 2. Tekstwijzigingen ----------
# (1) sterk.punten[1]: percutane uitvoering bij patiënten onderbouwd met EJC 2023 en Cornelis 2019
vervang_lijst(nl['sterk']['punten'],
    "<b>Percutaan, zonder open operatie</b>: de elektroden gaan via de pedikels onder CT-geleide, zonder laminectomie; in een diermodel bleef het ruggenmerg daarbij zonder blijvende schade (Deschamps et al., Eur Radiol Exp 2025).",
    "<b>Percutaan, zonder open operatie</b>: in de grootste serie (40 patiënten; Deschamps et al., Eur J Cancer 2023) en de eerste casussen (Cornelis et al., Cardiovasc Intervent Radiol 2019); het ruggenmerg bleef in een diermodel zonder blijvende schade (Deschamps et al., Eur Radiol Exp 2025).")
vervang_lijst(en['sterk']['punten'],
    "<b>Percutaneous, without open surgery</b>: the electrodes are placed through the pedicles under CT guidance, without laminectomy; in an animal model the spinal cord showed no lasting damage (Deschamps et al., Eur Radiol Exp 2025).",
    "<b>Percutaneous, without open surgery</b>: in the largest series (40 patients; Deschamps et al., Eur J Cancer 2023) and the first cases (Cornelis et al., Cardiovasc Intervent Radiol 2019); the spinal cord showed no lasting damage in an animal model (Deschamps et al., Eur Radiol Exp 2025).")
for taal in (nl, en):
    br = taal['sterk']['bronnen']
    if not any(b['u'] == COR for b in br):
        br.append({"t": "Cornelis et al., Cardiovasc Intervent Radiol 2019", "u": COR})

# (2) toon: crit[2] "bleek veilig" (conclusie van de auteurs) tot wat het diermodel liet zien
vervang_lijst(nl['crit'],
    "Elektroden via de pedikels te plaatsen onder CT-geleide; deze toegang bleek in een diermodel veilig voor het ruggenmerg (Deschamps et al., Eur Radiol Exp 2025).",
    "Elektroden via de pedikels te plaatsen onder CT-geleide; in een diermodel bleef het ruggenmerg via deze toegang zonder blijvende schade (Deschamps et al., Eur Radiol Exp 2025).")
vervang_lijst(en['crit'],
    "Electrodes can be placed through the pedicles under CT guidance; this access proved safe for the spinal cord in an animal model (Deschamps et al., Eur Radiol Exp 2025).",
    "Electrodes can be placed through the pedicles under CT guidance; in an animal model the spinal cord showed no lasting damage with this access (Deschamps et al., Eur Radiol Exp 2025).")

# (3) Bocchi et al.: complicatiecijfer tekst (9,7%) naast abstract (3,4%)
BOC = 'https://www.mdpi.com/2077-0383/12/19/6150'
vervang_in_rij(nl['core'], BOC, 3,
    "<b>Opzet:</b> systematische review van 8 studies met 246 patiënten en 250 botlaesies behandeld met ECT, waarvan 20,8% costo-vertebraal gelokaliseerd. <b>Resultaten:</b> complete respons 12%, partiële respons 26,1%, stabiele ziekte 55,5% en progressie 6,4%; VAS daalde van gemiddeld 6,9 naar 2,7 en de complicatiekans was 9,7%. <b>Conclusie:</b> ECT geeft bij botmetastasen zinvolle lokale controle en pijnvermindering; de wervelkolom is technisch het meest omstreden.",
    "<b>Opzet:</b> systematische review van 8 studies met 246 patiënten en 250 botlaesies behandeld met ECT, waarvan 20,8% costo-vertebraal gelokaliseerd. <b>Resultaten:</b> complete respons 12%, partiële respons 26,1%, stabiele ziekte 55,5% en progressie 6,4%; VAS daalde van gemiddeld 6,9 naar 2,7; bijwerkingen bij 3,4% van de patiënten volgens het abstract en een complicatiekans van 9,7% in de tekst. <b>Conclusie:</b> ECT geeft bij botmetastasen zinvolle lokale controle en pijnvermindering; de wervelkolom is technisch het meest omstreden.")
vervang_in_rij(en['core'], BOC, 3,
    "<b>Design:</b> systematic review of 8 studies with 246 patients and 250 bone lesions treated with ECT, of which 20.8% were costo-vertebral. <b>Results:</b> complete response 12%, partial response 26.1%, stable disease 55.5% and progression 6.4%; VAS fell from a mean 6.9 to 2.7 and the complication rate was 9.7%. <b>Conclusion:</b> ECT gives meaningful local control and pain reduction in bone metastases; the spine remains the most contested site technically.",
    "<b>Design:</b> systematic review of 8 studies with 246 patients and 250 bone lesions treated with ECT, of which 20.8% were costo-vertebral. <b>Results:</b> complete response 12%, partial response 26.1%, stable disease 55.5% and progression 6.4%; VAS fell from a mean 6.9 to 2.7; adverse events in 3.4% of patients according to the abstract and a complication rate of 9.7% in the full text. <b>Conclusion:</b> ECT gives meaningful local control and pain reduction in bone metastases; the spine remains the most contested site technically.")

d['bijgewerkt'] = DATUM
schrijf('content.json', d)

# ---------- 3. gezien.json ----------
G = laad('pipeline/gezien.json')
al = {(x.get('doi') or '').lower() for x in G if x.get('doi')}
alp = {str(x.get('pmid')) for x in G if x.get('pmid')}

TITELS = {}
for it in laad('data/bronnen/nieuw.json').get('items', []):
    if it.get('doi'):
        TITELS[it['doi'].lower()] = it['titel']
for ck in laad('data/kandidaten.json').get('kandidaten', []):
    if ck.get('doi'):
        TITELS.setdefault(ck['doi'].lower(), ck['titel'])
for x in laad('data/archief/overzicht.json')['kaarten'].get(K, {}).get('kandidaten', []):
    TITELS.setdefault((x.get('doi') or ('pmid:' + str(x.get('pmid')))).lower(), x['titel'])


def gz(doi, besluit, reden, bron, kaart=K, pmid=None, titel=None):
    if doi and doi.lower() in al:
        return
    if not doi and pmid and str(pmid) in alp:
        return
    t = titel or TITELS.get((doi or ('pmid:' + str(pmid))).lower())
    if not t:
        print('GEEN TITEL:', doi, pmid)
        return
    e = {}
    if doi:
        e["doi"] = doi
    if pmid:
        e["pmid"] = str(pmid)
    e.update({"titel": t, "datum": DATUM, "kaart": kaart, "besluit": besluit, "reden": reden, "bron": bron})
    G.append(e)
    if doi:
        al.add(doi.lower())
    if pmid:
        alp.add(str(pmid))


VET = 'diermodel: veterinaire studie, geen patiënten'
LAB = 'diermodel: in-vitro- of diermodelonderzoek, geen patiënten'
CASUS = 'case report'
NIEUW = [
    ('10.1016/j.jvir.2026.108857', 'afgewezen', 'diermodel: IRE bij geïmplanteerde wervel­tumoren in 3 honden'.replace('\u00ad', '')),
    ('10.1055/a-2820-0900', 'afgewezen', 'zwak bewijs: narratief overzicht van spinale interventies zonder eigen data'),
    ('10.1016/j.bas.2026.105975', 'afgewezen', 'diermodel: cryoablatie met epidurale scheiding bij beagles en fantoom'),
    ('10.1016/j.bioelechem.2026.109372', 'afgewezen', LAB),
    ('10.21873/invivo.14499', 'afgewezen', VET),
    ('10.2460/javma.26.05.0387', 'afgewezen', VET),
    ('10.1530/eor-2026-0089', 'afgewezen', 'zwak bewijs: chirurgisch narratief overzicht zonder eigen data; geen ECT'),
    ('10.1007/s12032-026-03493-2', 'afgewezen', LAB),
    ('10.2460/javma.26.08.0662', 'afgewezen', VET),
    ('10.3389/fcell.2026.1860536', 'afgewezen', LAB),
    ('10.3390/ijms27104523', 'afgewezen', LAB),
    ('10.1016/j.biopha.2026.119283', 'afgewezen', LAB),
    ('10.1111/vop.70129', 'afgewezen', VET),
    ('10.2460/javma.26.06.0439', 'afgewezen', 'diermodel: veterinair narratief overzicht met 4 honden en katten'),
    ('10.3389/fvets.2026.2013499', 'afgewezen', VET),
    ('10.25259/sni_1025_2026', 'afgewezen', 'case report: agressieve wervelhemangiomen, geen oncologie'),
    ('10.3389/fvets.2026.1902206', 'afgewezen', VET),
    ('10.2460/javma.26.07.0557', 'afgewezen', VET),
    ('10.2460/javma.26.06.0510', 'afgewezen', VET),
    ('10.2460/javma.26.06.0528', 'afgewezen', VET),
    ('10.3791/71239', 'afgewezen', 'geen getallen: methodeprotocol voor simulatie van het elektrisch veld (9 procedures), geen klinische uitkomstmaten'),
    ('10.1111/vco.70087', 'afgewezen', VET),
    ('10.1038/s41598-026-59069-7', 'afgewezen', VET),
    ('10.1016/j.tvjl.2026.106755', 'afgewezen', VET),
    ('10.1016/j.bioorg.2026.110035', 'afgewezen', LAB),
    ('10.1093/jscr/rjag135', 'afgewezen', 'case report: wervelhemangioom'),
    ('10.3390/vetsci13030241', 'afgewezen', VET),
    ('10.1080/01652176.2026.2648249', 'afgewezen', VET),
    ('10.1016/j.bioelechem.2026.109263', 'afgewezen', LAB),
    ('10.1055/a-2790-5191', 'afgewezen', 'case report: wervelhemangiomen'),
    ('10.7759/cureus.100441', 'afgewezen', 'case report: osteoporotische fractuur, geen oncologie'),
    ('10.3390/cancers18010090', 'afgewezen', LAB),
    ('10.3390/cancers18010127', 'afgewezen', LAB),
    ('10.1007/s44343-026-00032-8', 'afgewezen', 'case report: ECT bij retroperitoneaal neuroblastoom, niet spinaal'),
    ('10.1186/s12917-026-05605-6', 'afgewezen', VET),
    ('10.7759/cureus.102717', 'afgewezen', CASUS),
    ('10.1002/vms3.71294', 'afgewezen', VET),
    ('10.1080/02688697.2026.2743521', 'afgewezen', 'case report: wervelhemangioom'),
    ('10.3389/fsurg.2026.1841067', 'afgewezen', CASUS),
    ('10.1111/vop.70241', 'afgewezen', VET),
    ('10.3389/fvets.2026.1850098', 'afgewezen', VET),
    ('10.1016/j.jormas.2026.102889', 'afgewezen', 'case report: tonsillair sarcoom, niet spinaal'),
    ('10.3389/fvets.2026.1756592', 'afgewezen', VET),
    ('10.3389/fonc.2026.1931013', 'afgewezen', 'case report: wervelmetastase van HCC, chirurgie, geen IR'),
]
for doi, b, r in NIEUW:
    gz(doi, b, r, 'nieuw')

gz('10.1007/s10585-013-9601-x', 'afgewezen', 'diermodel: ECT bij botmetastasen in ratten', 'kandidaten')

ARCHIEF = [
    ('10.1016/j.ejca.2023.03.012', None, 'gezien_archief', 'dubbel: staat al in core (ejcancer.com-link, Deschamps et al., Eur J Cancer 2023); cijfers nagelopen tegen het abstract'),
    ('10.3389/fonc.2022.986123', None, 'afgewezen', 'buiten IR: radiogeïnduceerde sarcomen, ECT bij 2 van 7 patiënten zonder uitkomst; niet spinaal'),
    ('10.3390/curroncol29030139', None, 'gezien_archief', 'dubbel: staat al in core (mdpi-link, Campanacci et al., Curr Oncol 2022)'),
    ('10.2217/fon.13.235', None, 'afgewezen', 'zwak bewijs: overzichtsartikel zonder eigen data, huid en viscerale ECT'),
    ('10.7785/tcrt.2012.500224', None, 'afgewezen', 'case report: intraoperatieve ECT van één levermetastase, niet spinaal'),
    ('10.1089/bioe.2025.0004', None, 'afgewezen', VET),
    ('10.1638/2023-0132', None, 'afgewezen', VET),
    ('10.1007/s00270-024-03879-7', None, 'afgewezen', 'zwak bewijs: narratief overzicht pijnbehandeling botmetastasen; de pagina heeft al twee overzichtsartikelen over ECT'),
    ('10.3390/diagnostics14090936', None, 'gezien_archief', 'dubbel: staat al in latest (mdpi-link, Angelini et al., Diagnostics 2024)'),
    ('10.3390/cancers14215412', None, 'afgewezen', 'geen getallen: numerieke optimalisatie van elektrodeposities, geen patiënten'),
    ('10.1111/jdv.17406', None, 'afgewezen', 'case report: huidcarcinoom, niet spinaal'),
    ('10.5455/ovj.2021.v11.i3.8', None, 'afgewezen', VET),
    ('10.1038/s41598-020-77743-2', None, 'afgewezen', LAB),
    ('10.1007/s00590-019-02446-y', None, 'afgewezen', 'zwak bewijs: algemeen overzicht botmetastasen zonder eigen data'),
    ('10.1007/s11864-019-0626-5', None, 'afgewezen', 'zwak bewijs: overzicht palliatie huidkanker, niet spinaal'),
    ('10.1177/1533034618770253', None, 'afgewezen', 'geen getallen: numerieke haalbaarheidsstudie transpediculaire ECT, geen behandelde patiënten'),
    ('10.1016/s0020-1383(17)30659-9', None, 'afgewezen', 'buiten IR: koolstofvezelpennen in tumorchirurgie, geen ECT'),
    ('10.1701/2332.25066', None, 'afgewezen', 'zwak bewijs: Italiaans overzicht ECT bij huidtumoren'),
    ('10.1097/brs.0000000000001125', None, 'wacht_op_index', 'abstract ontbreekt (Gasbarrini et al., Spine 2015, vermoedelijk casus); ophalen niet mogelijk in deze ronde'),
    ('10.1007/s11517-012-0991-8', None, 'afgewezen', 'zwak bewijs: technisch overzicht zonder patiëntuitkomsten'),
    ('10.1109/iembs.2011.6090165', None, 'afgewezen', 'zwak bewijs: congresoverzicht preklinische en klinische ervaring'),
    (None, '17987793', 'afgewezen', VET),
    ('10.1007/s10916-005-7979-y', None, 'afgewezen', 'buiten IR: technische beschrijving pulsgenerator, geen patiënten'),
    (None, '17385827', 'afgewezen', 'historisch (2004): vergelijking van twee pulsprotocollen bij huidtumoren, achterhaald door de ESOPE-procedurestandaard; niet spinaal'),
]
for doi, pmid, b, r in ARCHIEF:
    gz(doi, b, r, 'archief', pmid=pmid)

gz('10.1007/s00270-019-02316-4', 'opgenomen',
   'eerste percutane spinale ECT (2 patiënten, cone-beam-CT, lokale controle en pijnvermindering); stond al op vertebroplastiek en wervel-ablatie, ontbrak op ect-wervel; latest en sterk.punten bijgewerkt',
   'archief', pmid='31440783', titel=TIT + '.')
schrijf('pipeline/gezien.json', G)

# ---------- 4. taken-afgehandeld.json ----------
TA = laad('pipeline/taken-afgehandeld.json')
klaar = {x['id'] for x in TA}
for i, r in [
    ('21ed820bac', "Regel klopt: de getallen staan letterlijk in de abstracts van de andere bronnen die de regel noemt (data/bronnen/abstracts.json). Kurtz et al. (CRYODESMO-01, Eur J Cancer 2021, 10.1016/j.ejca.2020.10.035): '50 pts were enrolled', 'The rate of non-progressing disease at +12 months was 86% [confidence level (CI) 95% 73-94%]', 'median tumour largest diameter was 89 mm'. Vora et al. (PLOS One 2021, 10.1371/journal.pone.0261657): 'progression free survival rate at 1 year was 84.5% ... and 78.0% at 3 years'. De koppeling pakte alleen de laatste bron (Bouhamama et al.), wiens 89%, 74% en 68% ook letterlijk in diens abstract staan."),
    ('0087a2a871', "Regel klopt: 87,5% staat letterlijk in het abstract van Vora et al. (PLOS One 2021, 10.1371/journal.pone.0261657): 'decrease in visual analogue scale (VAS) > = 3 for those with VAS > = 3 before treatment for 2 studies was 87.5%'; 96,7% in het abstract van Auloge et al. (Int J Clin Oncol 2021, 10.1007/s10147-021-01887-y): 'Pain reduction was obtained for 96.7%'. De 40 tot 66,7% van Cazzato et al. (de gekoppelde bron) staat in diens abstract."),
    ('d80c8093b8', "Regel klopt: 4,2% staat letterlijk in het abstract van Vora et al. (PLOS One 2021, 10.1371/journal.pone.0261657): 'pooled proportion of major and minor complications was 4.2%'; 22% in het abstract van Kurtz et al. (Eur J Cancer 2021, 10.1016/j.ejca.2020.10.035): 'grade 3-4 in 22% and no Grade 5 toxicity'. De 13,3 tot 30% en 2,4 tot 6,7% van Cazzato et al. staan in diens abstract."),
    ('3471b064d9', "Regel klopt: '25' (leeftijd 25 jaar of jonger) staat letterlijk in het abstract van Mandel et al. (Ann Surg Oncol 2022, PMID 34269943, data/bronnen/abstracts.json): 'tumor size > 5 cm, age ≤ 25 years, or locally recurrent disease'. HR 7,307 staat in het abstract van Bouhamama et al. (PMID 37182669), de gekoppelde bron."),
    ('4910013de7', "Regel klopt: 85%, 70% en 987 staan letterlijk in het abstract van Clover et al. (InspECT, Eur J Cancer 2020, 10.1016/j.ejca.2020.06.020, data/bronnen/abstracts.json): 'Nine hundred eighty-seven patients', 'The overall response (OR) rate was 85% (complete response [CR]: 70%'. De gekoppelde bron Morley et al. (Eur J Surg Oncol 2019) levert de 82,2%, 46,6% en 29 studies, die in diens abstract staan."),
    ('00a20fbade', "belasting.json ect-wervel: herhaalbaar 'ja' met letterlijke bron (Campanacci et al., Eur J Surg Oncol 2021: 'two ECT sessions in 3 patients', botmetastasen in het algemeen). Opname, verdoving en herstel bewust leeg: geen abstract in de repo noemt ze voor de wervel; algehele anesthesie staat volgens de pagina in de volledige tekst van Deschamps et al., Br J Radiol 2025, maar die pagina kon deze ronde niet worden geopend (WebFetch geweigerd)."),
    ('14ea2e1ecc', "Bewust zo gelaten: geen nieuwere klinische studie naar ECT van de wervel gevonden in nieuw.json, kandidaten.json, het archief en WebSearch (alleen diermodellen, een methodeprotocol in J Vis Exp 2026 en overzichten, alle beoordeeld in gezien.json). Cornelis et al. (CVIR 2019) toegevoegd; nieuwste sorteersleutel blijft 202509."),
    ('1ade77767b', "Joint Bone Spine 2026 (10.1016/j.jbspin.2026.106076) is vandaag al afgewezen in gezien.json (breed narratief overzicht zonder eigen data); voor ect-wervel geen reden om af te wijken: de pagina heeft al twee overzichtsartikelen over ECT (Br J Radiol 2025, Cardiovasc Intervent Radiol 2025)."),
    ('6b0c0996f4', "Zelfde publicatie als taak 1ade77767b (Joint Bone Spine 2026): afgewezen als breed narratief overzicht zonder eigen data."),
    ('6e78f6d689', "J Am Vet Med Assoc 2026 (10.2460/javma.26.06.0439) afgewezen in gezien.json: veterinair narratief overzicht met 4 dieren, geen patiënten."),
    ('1a2437dff6', "Reports (MDPI) 2026 (10.3390/reports9020172) staat al in gezien.json als afgewezen (case report)."),
]:
    if i not in klaar:
        TA.append({"id": i, "datum": DATUM, "reden": r})
schrijf('pipeline/taken-afgehandeld.json', TA)

# ---------- 5. belasting.json ----------
B = laad('pipeline/belasting.json')
bk = B['kaarten'][K]
if not bk['herhaalbaar'].get('waarde'):
    bk['herhaalbaar'] = {"waarde": "ja",
                         "toelichting": "bij botmetastasen in het algemeen: \"one ECT session in 99 patients, two ECT sessions in 3 patients\" (Campanacci et al., Eur J Surg Oncol 2021); voor de wervel zelf geen gegevens",
                         "bron": "https://doi.org/10.1016/j.ejso.2021.05.004"}
schrijf('pipeline/belasting.json', B)

# ---------- 6. populatie-correcties.json ----------
P = laad('pipeline/populatie-correcties.json')
door = 'ronde ' + DATUM
for u in [
    'link.springer.com/article/10.1007/s00270-019-02316-4',
    'ejcancer.com/article/s0959-8049(23)00148-x/fulltext',
    'academic.oup.com/bjr/article/98/1170/828/7997703',
    'mdpi.com/2077-0383/12/19/6150',
    'mdpi.com/1718-7729/29/3/139',
    'doi.org/10.1007/s00268-016-3627-6',
    'doi.org/10.1016/j.ejso.2021.05.004',
    'link.springer.com/article/10.1007/s00270-025-04077-9',
    'mdpi.com/2075-4418/14/9/936/htm',
    'link.springer.com/article/10.1186/s41747-025-00607-9',
    'doi.org/10.1002/jso.27247',
]:
    if u not in P['pubs']:
        P['pubs'][u] = {"geen": True, "door": door}
schrijf('pipeline/populatie-correcties.json', P)

# ---------- 7. paginamodel.json: notitie voordelencheck ----------
PM = laad('pipeline/paginamodel.json')
NOOT = (" 24-12-2026 (kaartenronde, tweede run): Cornelis et al., Cardiovasc Intervent Radiol 2019 toegevoegd en in "
        "'Percutaan' van de voordelen verwerkt; Gasbarrini et al., Spine 2015 wacht op abstract. Bocchi: 3,4% (abstract) en 9,7% "
        "(tekst) beide in de samenvatting. Voordelencheck herhaald: opnameduur, verdoving (alleen Br J Radiol 2025, pagina niet te "
        "openen), herstel, kosten, tijd tot systemische therapie en dagbehandeling nog steeds niet met een tweede bron te onderbouwen; "
        "geen vergelijkende studie tegenover herbestraling of chirurgie.")
for x in PM['paginas']:
    if x.get('id') == K and '24-12-2026 (kaartenronde, tweede run)' not in x.get('notities', ''):
        x['notities'] = x.get('notities', '') + NOOT
schrijf('pipeline/paginamodel.json', PM)
print('klaar')
