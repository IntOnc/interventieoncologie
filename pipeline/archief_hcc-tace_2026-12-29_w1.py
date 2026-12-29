#!/usr/bin/env python3
# Archiefronde 2026-12-29, kaart hcc-tace (werker 1): 40 open niveau-A-items van 2008 (21), 2007 (15) en 2006 (4).
# Herhaalbaar: elke stap controleert of hij al gedaan is.
# Alle getallen komen letterlijk uit de abstracts in data/archief/screening/2006.json, 2007.json en 2008.json;
# volledige teksten waren voor deze items niet beschikbaar. Sorteersleutel: maand staat niet in de bestanden, dus JJJJ01.
import json, re, sys

DATUM = '2026-12-29'
KAART = 'hcc-tace'
DOOR = 'ronde ' + DATUM


def norm(u):
    u = re.sub(r'^https?://', '', (u or '').lower())
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


PUBS = [
    dict(lijst='latest', groep='b',
         titel='Multicentre randomised phase III trial comparing Tamoxifen alone or with Transarterial Lipiodol Chemoembolisation for unresectable hepatocellular carcinoma in cirrhotic patients (Fédération Francophone de Cancérologie Digestive 9402)',
         tijdschrift='European Journal of Cancer', jaar=2008, doi='10.1016/j.ejca.2008.01.004', sk=200801, auteur='Doffoël et al.',
         score={'d': 'rct3', 'n': 138, 'mc': 1, 'cmp': 1},
         vs=['tace', 'conservatief'], vsreden='TACE met tamoxifen tegenover tamoxifen alleen (palliatieve controle) bij niet-resectabel HCC met cirrose',
         nl='<b>Opzet:</b> multicentrische gerandomiseerde fase III-trial (1995 tot 2002) bij 138 patiënten met HCC en cirrose voor palliatieve behandeling: TACE met lipiodol en tamoxifen tegen tamoxifen alleen; 123 patiënten geschikt voor analyse (62 TACE, 61 tamoxifen). <b>Resultaten:</b> totale overleving na 2 jaar 25% met TACE tegen 22% met tamoxifen (p=0,68); kwaliteit van leven (Spitzer-index) niet verschillend (p=0,70); bij Okuda-stadium I 32% tegen 28% (p=0,58). <b>Betekenis:</b> een negatieve trial: TACE verbeterde overleving noch kwaliteit van leven. Oud (inclusie 1995 tot 2002), met een controlearm met tamoxifen en geen beschrijving van TACE-techniek of selectie in het abstract; naast Llovet en Lo (beide 2002) maakt het bewijs voor een overlevingswinst van TACE zelf minder eenduidig.',
         en='<b>Design:</b> multicentre randomised phase III trial (1995 to 2002) in 138 patients with HCC and cirrhosis for palliative treatment: TACE with lipiodol and tamoxifen versus tamoxifen alone; 123 patients eligible for analysis (62 TACE, 61 tamoxifen). <b>Results:</b> overall survival at 2 years 25% with TACE versus 22% with tamoxifen (p=0.68); quality of life (Spitzer index) not different (p=0.70); in Okuda stage I 32% versus 28% (p=0.58). <b>Meaning:</b> a negative trial: TACE improved neither survival nor quality of life. It is old (enrolment 1995 to 2002), the control arm received tamoxifen, and the abstract does not describe the TACE technique or selection; next to Llovet and Lo (both 2002) it makes the evidence for a survival gain from TACE itself less consistent.',
         vgl_nl='Niet-resectabel HCC met cirrose (RCT, 138 patiënten): totale overleving na 2 jaar 25% met TACE tegen 22% met tamoxifen (p=0,68); geen verschil in kwaliteit van leven; oude trial (1995 tot 2002).',
         vgl_en='Unresectable HCC with cirrhosis (RCT, 138 patients): overall survival at 2 years 25% with TACE versus 22% with tamoxifen (p=0.68); no difference in quality of life; old trial (1995 to 2002).',
         pop={'geen': True, 'bewijs': ['Baseline characteristics were similar: Child-Pugh class A: 70%, alcoholic cirrhosis: 76%, Okuda stage I: 71%, multinodular tumour: 70% and segmental portal vein thrombosis: 10%.'], 'door': DOOR}),
    dict(lijst='latest', groep='alg',
         titel='Ionic versus nonionic contrast media solvents used with an epirubicin-based agent for transarterial chemoembolization of hepatocellular carcinoma',
         tijdschrift='Journal of Vascular and Interventional Radiology', jaar=2008, doi='10.1016/j.jvir.2007.10.021', sk=200801, auteur='Tzeng et al.',
         score={'d': 'rct', 'n': 197, 'cmp': 1},
         vs=[], vsreden='techniekvergelijking binnen TACE (ionisch tegen nonionisch oplosmiddel van de emulsie), geen vergelijkingspaar op de pagina',
         nl='<b>Opzet:</b> gerandomiseerde gecontroleerde trial bij 197 patiënten met inoperabel HCC: TACE met epirubicine in een emulsie met lipiodol, bereid met ionisch (99) of nonionisch (98) contrastmiddel; vooraf een laboratoriumstudie naar de stabiliteit van de emulsie; respons beoordeeld op lipiodolretentie op CT (graad 1 is meer dan 90% retentie); aantal centra niet vermeld in het abstract. <b>Resultaten:</b> CT-controle bij 91 (ionisch) en 87 (nonionisch) patiënten: graad 1 bij 55% (48 van 87) met nonionisch tegen 41% (37 van 91) met ionisch (p=0,02); graad 3 bij 20% tegen 14%; de emulsie met ionisch contrast was minder stabiel; overleving niet verschillend (p=0,94). <b>Betekenis:</b> stabielere emulsie en betere lipiodolretentie met nonionisch contrast, maar geen overlevingswinst; lipiodolretentie is een surrogaateindpunt.',
         en='<b>Design:</b> randomised controlled trial in 197 patients with inoperable HCC: TACE with epirubicin in an emulsion with lipiodol prepared with ionic (99) or nonionic (98) contrast medium; preceded by a laboratory study of emulsion stability; response graded by lipiodol retention on CT (grade 1 is more than 90% retention); number of centres not stated in the abstract. <b>Results:</b> follow-up CT in 91 (ionic) and 87 (nonionic) patients: grade 1 in 55% (48 of 87) with nonionic versus 41% (37 of 91) with ionic (p=0.02); grade 3 in 20% versus 14%; the emulsion with ionic contrast was less stable; survival not different (p=0.94). <b>Meaning:</b> a more stable emulsion and better lipiodol retention with nonionic contrast, but no survival gain; lipiodol retention is a surrogate endpoint.',
         vgl_nl='Niet-resectabel HCC (RCT, 197 patiënten): lipiodolretentie graad 1 bij 55% met nonionisch tegen 41% met ionisch contrast (p=0,02); overleving niet verschillend (p=0,94).',
         vgl_en='Unresectable HCC (RCT, 197 patients): lipiodol retention grade 1 in 55% with nonionic versus 41% with ionic contrast (p=0.02); survival not different (p=0.94).',
         pop={'geen': True, 'bewijs': ['One hundred ninety-seven patients with inoperable HCC were randomized to receive TACE with epirubicin, prepared either with ionic (control group, n = 99) or nonionic (experimental group, n = 98) contrast medium.'], 'door': DOOR}),
]

# Tekstwijzigingen (twee): (veld/pad, taal, oud, nieuw)
VGL_K = {
    'nl': ('<span class="irplus">Langere overleving</span> dan symptomatische behandeling in een kleine RCT.',
           '<span class="irplus">Langere overleving</span> dan symptomatische behandeling in een kleine RCT; de FFCD 9402-trial, met tamoxifen als controle, vond geen verschil.'),
    'en': ('<span class="irplus">Longer survival</span> than symptomatic treatment in a small RCT.',
           '<span class="irplus">Longer survival</span> than symptomatic treatment in a small RCT; the FFCD 9402 trial, with tamoxifen as control, found no difference.'),
}
VGL_O = {
    'nl': ('Oliveri et al., Cochrane Database Syst Rev 2011).',
           ' In FFCD 9402 (138 patiënten, tamoxifen als controle) was de 2-jaarsoverleving 25% met TACE tegen 22% (p=0,68; Doffoël et al., Eur J Cancer 2008).'),
    'en': ('Oliveri et al., Cochrane Database Syst Rev 2011).',
           ' In FFCD 9402 (138 patients, tamoxifen as control) 2-year survival was 25% with TACE versus 22% (p=0.68; Doffoël et al., Eur J Cancer 2008).'),
}
VGL_TOP = {
    'nl': ('(Llovet et al.).', ' FFCD 9402 (tamoxifen als controle): 25% tegen 22% (p=0,68; Doffoël et al.).'),
    'en': ('(Llovet et al.).', ' FFCD 9402 (tamoxifen as control): 25% versus 22% (p=0.68; Doffoël et al.).'),
}
RESULTS = {
    'nl': ('alleen niet-gerandomiseerd onderzocht;',
           'vooral niet-gerandomiseerd onderzocht; in één RCT (197 patiënten) gaf een nonionisch oplosmiddel van de epirubicine-lipiodol-emulsie vaker graad 1 lipiodolretentie (55% tegen 41%; p=0,02) zonder verschil in overleving (p=0,94; Tzeng et al., JVIR 2008);'),
    'en': ('studied only non-randomised;',
           'studied mostly non-randomised; in one RCT (197 patients) a nonionic solvent for the epirubicin-lipiodol emulsion more often gave grade 1 lipiodol retention (55% versus 41%; p=0.02) without a difference in survival (p=0.94; Tzeng et al., JVIR 2008);'),
}

# Besluiten per PMID: (besluit, reden, [titelankers die op de kaart moeten staan])
B = {}
def b(pmid, besluit, reden, ankers=()):
    B[pmid] = (besluit, reden, list(ankers))

b('18242076', 'opgenomen', 'negatieve multicentrische RCT fase III (138): TACE met tamoxifen tegen tamoxifen alleen, 2-jaarsoverleving 25 tegen 22% (p=0,68); oud, controle tamoxifen; vgl_sam tace tegen conservatief aangepast')
b('18295692', 'opgenomen', 'RCT (197) ionisch tegen nonionisch oplosmiddel bij epirubicine-TACE: meer lipiodolretentie graad 1 (55 tegen 41%; p=0,02), geen verschil in overleving (p=0,94); surrogaateindpunt; techniekregel in results bijgewerkt')
b('18936575', 'gezien_archief', 'eencentrum prospectieve serie downstaging met TACE (76, waarvan 17 getransplanteerd; 18 binnen Milaan): zonder vergelijkingsarm; downstaging voor transplantatie is gedekt door de XXL-studie (Lancet Oncol 2020) op de pagina', ['after tumour downstaging'])
b('17938995', 'gezien_archief', 'eenarmige prospectieve serie DC Bead (71, 3 tot 10 cm): respons en overleving zonder vergelijkingsarm; DEB-TACE is gedekt door PRECISION V (CVIR 2010) en de RCT in CVIR (2009) op de pagina', ['Prospective randomized study of doxorubicin-eluting-bead', 'Prospective Randomized Comparison of Chemoembolization with Doxorubicin-Eluting Beads'])
b('17767468', 'gezien_archief', 'retrospectief eencentrum cohort chemo-infusie (TACI) zonder embolisatie (165, 345 procedures), geen vergelijkingsarm; TACE tegen infusie is gedekt door Takayasu et al. (AJR 2010) en de vergelijkende studies op de pagina', ['Overall survival after transarterial lipiodol infusion', 'Transarterial chemotherapy alone versus transarterial chemoembolization'])
b('16943671', 'gezien_archief', 'RCT (131) postoperatieve TACE met poortaderchemotherapie na resectie: abstract zonder getallen voor de recidiefvrije overleving; adjuvante TACE is gedekt door de RCT in Arch Surg (1998) en de meta-analyse in HPB (2020) op de pagina', ['Postoperative adjuvant chemotherapy after curative resection', 'A systematic review and meta-analysis of adjuvant'])
b('17619218', 'gezien_archief', 'eencentrum cohort preoperatieve TACE voor transplantatie (132 tegen 18 zonder TACE): Child-Pugh-score verschilde tussen groepen (confounding), overlevingsverschil door niet-oncologische sterfte; TACE voor transplantatie is gedekt door de studies in J Gastroenterol Hepatol en Br J Surg op de pagina', ['Transarterial chemoembolization prior to liver transplantation', 'Transarterial chemoembolization of hepatocellular carcinoma before liv'])
b('18057285', 'gezien_archief', 'diagnostische kwaliteit van cone-beam-CT bij TACE (49 patiënten, 52 laesies), geen uitkomst; gedekt door de meta-analyse over cone-beam-CT bij TACE (J Vasc Interv Radiol) op de pagina', ['The Role of Cone-Beam CT in Transcatheter Arterial Chemoembolization'])
# afgewezen
for pm, r in [
    ('19035101', 'zwak bewijs: pseudo-gerandomiseerd (oneven of even ziekenhuisnummer), 65 patiënten, TACE met PEI tegen TACE met hoogfrequente thermotherapie; Chinees'),
    ('18782532', 'buiten IR-vraag: kruidencapsule (Jinlong) na TACE, 48 patiënten, eindpunt interleukinespiegels (surrogaat)'),
    ('18522575', 'zwak bewijs: niet-gerandomiseerde vergelijking van cytoreductieve chirurgie (18) met palliatieve behandeling, selectie; screening rct onjuist'),
    ('18822903', 'buiten IR-vraag: Chinees kruidenrecept na TACE, cellulaire immuunfunctie als uitkomst'),
    ('19707458', 'narratieve review over sorafenib, geen TACE-vraag en geen eigen data; screening rct onjuist'),
    ('18308583', 'narratieve review over conformele radiotherapie, geen eigen data; screening rct onjuist'),
    ('18507107', 'zwak bewijs: RCT van 60 patiënten naar mengmethode van lipiodol met cisplatine, uitkomst is lipiodolaccumulatie (surrogaat)'),
    ('18477802', 'geen kaartvraag: AASLD-richtlijn voor opzet en eindpunten van HCC-trials, geen TACE-uitkomst; screening rct onjuist'),
    ('18718690', 'geen kaartvraag: commentaar op de AASLD-richtlijn voor trialopzet (J Hepatol), geen eigen data; screening rct onjuist'),
    ('18289910', 'narratieve review over radiotherapie bij HCC, geen eigen data; screening rct onjuist'),
    ('18821591', 'narratieve review over moleculair gerichte therapie, geen TACE-vraag; screening rct onjuist'),
    ('18295691', 'buiten kaartvraag: beeldvormende correlatie CT/HA en lipiodolophoping (69 patiënten), geen klinische uitkomst'),
    ('19086281', 'zwak bewijs: koorts na TACE bij 41 patiënten, 73 sessies, geen vergelijkingsarm; risicofactoren zonder interventie'),
    ('19092278', 'buiten kaartvraag: diagnostische waarde van Sonazoid-echografie na TACE (43 tumoren), geen klinische uitkomst'),
    ('18797167', 'zwak bewijs: prospectief niet-gerandomiseerd cohort pravastatine bij TACE (52 tegen 131), selectie en confounding; overlevingsverschil niet bevestigd door een RCT'),
    ('18696150', 'zwak bewijs: voorlopige eenarmige serie HepaSphere (50, 6-maands follow-up bij 31), alleen respons'),
    ('18815459', 'buiten kaartvraag: systemische chemotherapie bij HCC met longmetastasen, retrospectief (68), geen TACE-vergelijking'),
    ('17697548', 'zwak bewijs: Chinese eencentrum RCT thalidomide bij TACE (108), voordeel pas na uitsluiting van patiënten die korter dan 1 maand thalidomide gebruikten; geen intention-to-treat'),
    ('18159005', 'zwak bewijs: Chinese RCT (120) TACE met interstitiële laserthermotherapie tegen TACE met PEI, verouderde controle (PEI), 15 van 120 uitgevallen'),
    ('17708284', 'zwak bewijs: RCT (112) lage tegen conventionele cytostaticadosis, uitkomst alleen leverfunctiemarkers (surrogaat), geen tumor- of overlevingsuitkomst'),
    ('17508235', 'buiten kaartvraag: stralingsdosis huid bij 120 kV tegenover standaard (43 patiënten), techniek zonder klinische uitkomst'),
    ('18478937', 'buiten IR-vraag: thymopentine bij TACE (50), immuunmarkers (CD4) als uitkomst; screening rct onjuist'),
    ('17682827', 'zwak bewijs: beslissingsmodel met 600 virtuele patiënten en aangenomen kansen, geen patiëntdata; screening meta onjuist'),
    ('17449346', 'narratieve review (HCC update), geen eigen data; screening rct onjuist'),
    ('18161933', 'zwak bewijs: RCT (50) partiële miltembolisatie met TACE bij hypersplenisme, uitkomst bloedceltellingen (surrogaat)'),
    ('17296705', 'buiten kaartvraag: contrastecho voor respons na TACE (33 patiënten, 42 procedures), diagnostiek zonder klinische uitkomst'),
    ('17016793', 'buiten kaartvraag: levende tegen postmortale donor levertransplantatie (60), TACE is geen vergelijking; screening prosp onjuist'),
    ('17767067', 'buiten kaartvraag: diagnostische waarde contrastecho tegen CT na niet-chirurgische behandeling (64 laesies), Chinees'),
    ('17673841', 'buiten kaartvraag: anatomische afbakening van leversegmenten 2 en 3 na segmentale TACE'),
    ('16795964', 'buiten kaartvraag: resectabiliteit van HCC (333 patiënten) met literatuuroverzicht; screening meta onjuist'),
    ('16850374', 'narratieve review (Semin Liver Dis) over downstaging voor transplantatie, geen eigen data; screening meta_rct onjuist'),
    ('17416007', 'buiten IR-vraag: ginsenosiden en dexamethason tegen leverschade na TACE (120), laboratoriumuitkomsten'),
]:
    b(pm, 'afgewezen', r)


def bewijs_aanvullen(d, pc, n_max=10):
    """Voeg een letterlijk bewijsfragment toe aan bestaande hcc-tace-publicaties met alleen {'geen': true}."""
    ab = json.load(open('data/bronnen/abstracts.json'))
    c = d['cards'][KAART]['nl']
    gedaan = []
    for l in ('core', 'latest'):
        for r in c[l]:
            u = norm(r[2])
            e = pc.get(u)
            if not e or e.get('bewijs') or not u.startswith('doi.org/'):
                continue
            rec = ab.get(u[8:])
            tekst = (rec or {}).get('abstract') if isinstance(rec, dict) else rec
            if not tekst:
                continue
            zinnen = re.split(r'(?<=[.!?])\s+', tekst)
            kand = [z for z in zinnen if re.search(r'unresectable|inoperable|intermediate|BCLC|eligible|were enrolled|were randomi[sz]ed', z) and 40 <= len(z) <= 300]
            if not kand:
                continue
            frag = kand[0].strip()
            assert frag in tekst
            e['bewijs'] = [frag]
            e['door'] = DOOR
            gedaan.append(u)
            if len(gedaan) >= n_max:
                return gedaan
    return gedaan


def main():
    o = json.load(open('data/archief/overzicht.json'))
    recs = o['kaarten'][KAART]['kandidaten']
    byp = {str(it['pmid']): it for it in recs if it.get('pmid')}
    alle = []
    for pm, (bes, reden, ank) in B.items():
        it = byp.get(pm)
        if not it:
            sys.exit('GEEN OVERZICHTSRECORD: ' + pm)
        alle.append((it, bes, reden, ank))
    assert len(alle) == 40, len(alle)

    d = json.load(open('content.json'))
    tijdschr = d.get('tijdschriften', {})
    c = d['cards'][KAART]
    wijz = []

    # controle: elke in een gezien_archief-reden genoemde publicatie staat in core of latest
    titels = [r[0] for k in ('core', 'latest') for r in c['nl'][k]]
    for it, bes, reden, ank in alle:
        for a in ank:
            if not any(a.lower() in t.lower() for t in titels):
                sys.exit('ANKER NIET OP KAART: %s (%s)' % (a, it['pmid']))

    bestaand = {norm(r[2]) for t in ('nl', 'en') for k in ('guides', 'core', 'latest', 'ongoing') for r in c[t][k]}
    bestaande_titels = {r[0].lower().rstrip('.') for k in ('core', 'latest') for r in c['nl'][k]}
    for p in PUBS:
        url = 'https://doi.org/' + p['doi']
        sc = dict(p['score'])
        sc['t'] = 'A' if p['tijdschrift'] in tijdschr.get('A', []) else 'B' if p['tijdschrift'] in tijdschr.get('B', []) else 'C'
        if norm(url) not in bestaand and p['titel'].lower() not in bestaande_titels:
            venue = f"{p['tijdschrift']} · {p['jaar']}"
            c['nl'][p['lijst']].append([p['titel'], venue, url, p['nl'], p['sk'], p['auteur'], sc])
            c['en'][p['lijst']].append([p['titel'], venue, url, p['en'], p['sk'], p['auteur'], sc])
            wijz.append('pub ' + p['doi'])
        c['nl']['vgl_res'].setdefault(norm(url), p['vgl_nl'])
        c['en']['vgl_res'].setdefault(norm(url), p['vgl_en'])
        for t in ('nl', 'en'):
            c[t]['vgl_pop'].setdefault(norm(url), p['groep'])

    # tekstwijziging 1: vergelijking TACE tegen conservatief (res_groepen b + overzichtsregel)
    for t in ('nl', 'en'):
        ok = False
        for g in c[t]['res_groepen']:
            v = g.get('vgl_sam', {}).get('tace|conservatief')
            if not isinstance(v, dict):
                continue
            ok = True
            if 'FFCD' in v['o']:
                continue
            oud, nieuw = VGL_K[t]
            assert oud in v['k'], 'k niet gevonden ' + t
            v['k'] = v['k'].replace(oud, nieuw, 1)
            oud, extra = VGL_O[t]
            assert oud in v['o'], 'o niet gevonden ' + t
            v['o'] = v['o'].replace(oud, oud + extra, 1)
            wijz.append('vgl_sam/' + t)
        assert ok
        top = c[t]['vgl_sam']
        if 'FFCD' not in top['tace|conservatief']:
            oud, extra = VGL_TOP[t]
            assert oud in top['tace|conservatief']
            top['tace|conservatief'] = top['tace|conservatief'].replace(oud, oud + extra, 1)

    # tekstwijziging 2: results, techniekregel
    for t in ('nl', 'en'):
        oud, nieuw = RESULTS[t]
        i = next((k for k, s in enumerate(c[t]['results']) if oud in s or nieuw in s), None)
        if i is None:
            sys.exit('ANKER NIET GEVONDEN results ' + t)
        if nieuw in c[t]['results'][i]:
            continue
        c[t]['results'][i] = c[t]['results'][i].replace(oud, nieuw, 1)
        wijz.append('results/' + t)

    d['bijgewerkt'] = DATUM
    json.dump(d, open('content.json', 'w'), ensure_ascii=False, indent=1)

    g = json.load(open('pipeline/gezien.json'))
    al = {(x.get('doi') or '').lower() for x in g} | {'pmid:' + str(x['pmid']) for x in g if x.get('pmid')}
    for it, bes, reden, ank in alle:
        doi = (it.get('doi') or '')
        if (doi and doi.lower() in al) or ('pmid:' + str(it.get('pmid'))) in al:
            continue
        rec = {'titel': (it.get('titel') or '').rstrip('.'), 'datum': DATUM, 'kaart': KAART,
               'besluit': bes, 'reden': reden, 'bron': 'archief'}
        if doi:
            rec['doi'] = doi
        if it.get('pmid'):
            rec['pmid'] = str(it['pmid'])
        g.append(rec)
    json.dump(g, open('pipeline/gezien.json', 'w'), ensure_ascii=False, indent=1)

    pc = json.load(open('pipeline/populatie-correcties.json'))
    for p in PUBS:
        pc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), p['pop'])
    gedaan = bewijs_aanvullen(d, pc['pubs'])
    with open('pipeline/populatie-correcties.json', 'w') as f:
        json.dump(pc, f, ensure_ascii=False, indent=1); f.write('\n')

    vc = json.load(open('pipeline/vergelijkingen-correcties.json'))
    for p in PUBS:
        vc['pubs'].setdefault(norm('https://doi.org/' + p['doi']), {'vs': p['vs'], 'reden': p['vsreden'], 'door': DOOR})
    with open('pipeline/vergelijkingen-correcties.json', 'w') as f:
        json.dump(vc, f, ensure_ascii=False, indent=1); f.write('\n')

    print('wijzigingen:', len(wijz)); [print(' ', w) for w in wijz]
    print('besluiten:', len(alle), 'bewijs aangevuld bestaand:', len(gedaan))


if __name__ == '__main__':
    main()
