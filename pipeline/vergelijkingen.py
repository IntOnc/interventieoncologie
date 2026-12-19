#!/usr/bin/env python3
"""Vergelijkingen: welke behandelingen een studie op de site tegenover elkaar zet, en hoe zuiver.

Geen netwerk, geen taalmodel. Leest content.json (titel en Opzet-deel van de samenvatting,
in beide talen) en data/bronnen/abstracts.json, en schrijft data/vergelijkingen.json:

  {"pubs": {sleutel: {"vs": ["ablatie", "chirurgie"], "kwaliteit": "rct|meta_rct|meta|gecorrigeerd|ongecorrigeerd",
                      "bron": "auto|handmatig"}},
   "modaliteiten": {...labels...}}

De site toont daarmee per kaart een blok Vergelijkende studies, gegroepeerd per paar
modaliteiten, met de zuiverheid van de vergelijking als label. Alleen studies die de
vergelijking zelf maken komen erin (RCT, meta-analyse, cohort met twee armen); een losse
serie naast een losse serie uit een andere studie is geen vergelijking.

Handmatig vastleggen of corrigeren: pipeline/vergelijkingen-correcties.json, per sleutel
(de url zonder https:// en www.) {"vs": ["ablatie", "chirurgie"], "reden": "..."}; een
lege lijst betekent: geen vergelijking tussen behandelingen. Een combinatie schrijf je als
["tace+systemisch", "tace"]: combinatie tegenover de controle-arm.
"""
import json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# volgorde = voorrang bij het kiezen van het paar; subtypen van ablatie apart
MOD = [
    ('ire', r'irreversible electroporation|\bIRE\b|nanoknife|irreversibele elektroporatie'),
    ('histotripsie', r'histotrips'),
    ('cryo', r'cryoablat|cryotherap|cryoablatie|cryo-ablat'),
    ('mwa', r'microwave|\bMWA\b|microgolf'),
    ('rfa', r'radiofrequen|\bRFA\b'),
    ('laser', r'laser ablation|\bLITT\b|laserablatie'),
    ('hifu', r'\bHIFU\b|focused ultrasound'),
    ('ablatie', r'\bablation|\bablative therap|thermal ablat|percutaneous ablat|\bablatie|thermale ablatie|\bLAT\b'),
    ('tare', r'radioemboli|radio-emboli|\bTARE\b|\bSIRT\b|yttrium|\bY-?90\b|holmium|selective internal radiat|selectieve interne radiotherapie'),
    ('tace', r'chemoemboli|chemo-emboli|\bTACE\b|DEB-?TACE|cTACE'),
    ('tae', r'bland emboli|\bTAE\b|transarterial embolization(?! with)|transarteriële embolisatie'),
    ('hai', r'hepatic arterial infusion|\bHAI\b|\bHAIC\b|arterial infusion'),
    ('php', r'percutaneous hepatic perfusion|\bPHP\b|chemosaturation|leverperfusie'),
    ('lvd', r'dual vein emboli|liver venous depriv|\bLVD\b|\bDVE\b|radiation lobectomy'),
    ('pve', r'portal vein emboli|\bPVE\b|vena porta-emboli'),
    ('cement', r'vertebroplast|kyphoplast|cementoplast|vertebroplastiek|kyfoplastiek'),
    ('ect', r'electrochemotherap|elektrochemotherap|\bECT\b'),
    ('drainage', r'percutaneous (transhepatic )?(biliary )?drain|\bPTBD\b|\bPTCD\b|nephrostom|nefrostom'),
    ('endoscopisch', r'endoscop|\bERCP\b|EUS-guided|\bstent(ing)? placement by endoscop|retrograde ureteral'),
    ('gastrostomie', r'gastrostom|\bRIG\b|\bPEG\b'),
    ('pleura', r'indwelling pleural|tunnel+ed pleural|\bIPC\b|pleurodes|talc'),
    ('neurolyse', r'neurolys|plexus block|coeliac|celiac'),
    ('chirurgie', r'resection|hepatectom|nephrectom|metastasectom|lobectom|segmentectom|sublobar|wedge|surgery|surgical|'
                  r'pancreatectom|operati|resectie|chirurg|nefrectomie|lobectomie|hepatectomie|transplant'),
    ('radiotherapie', r'\bSBRT\b|\bSABR\b|stereotactic (body|ablative)|radiotherap|radiation therap|\bEBRT\b|proton|'
                      r'stereotactische radiotherapie|bestraling|radiotherapie|brachytherap'),
    ('systemisch', r'chemotherap|sorafenib|lenvatinib|atezolizumab|bevacizumab|durvalumab|pembrolizumab|immunotherap|'
                   r'systemic therap|systemische therapie|chemotherapie|targeted therap|\bTKI\b|\bICI\b|fluorouracil|'
                   r'FOLFOX|FOLFIRI|oxaliplatin|gemcitabine|capecitabine|melphalan(?! perfus)'),
    ('conservatief', r'conservative|non-?surgical (fracture )?(management|treatment)|medical management|best supportive|'
                     r'sham|placebo|active surveillance|observation|watchful|conservatief|nonsurgical|medication|'
                     r'analgesic|opioid|(conventional |standard )?pain management|usual care|standard care|best alternative care'),
]
ABL = {'ire', 'histotripsie', 'cryo', 'mwa', 'rfa', 'laser', 'hifu', 'ablatie'}
LABEL = {
    'ablatie': ('Ablatie', 'Ablation'), 'rfa': ('RFA', 'RFA'), 'mwa': ('Microwave', 'Microwave'), 'cryo': ('Cryoablatie', 'Cryoablation'),
    'ire': ('IRE', 'IRE'), 'histotripsie': ('Histotripsie', 'Histotripsy'), 'laser': ('Laserablatie', 'Laser ablation'),
    'hifu': ('HIFU', 'HIFU'), 'tare': ('TARE', 'TARE'), 'tace': ('TACE', 'TACE'), 'tae': ('TAE', 'TAE'), 'hai': ('HAI', 'HAI'),
    'php': ('Leverperfusie', 'Hepatic perfusion'), 'pve': ('PVE', 'PVE'), 'lvd': ('Dubbele veneuze embolisatie', 'Dual vein embolisation'), 'cement': ('Cementoplastiek', 'Cementoplasty'),
    'ect': ('ECT', 'ECT'), 'drainage': ('Percutane drainage', 'Percutaneous drainage'), 'endoscopisch': ('Endoscopisch', 'Endoscopic'),
    'gastrostomie': ('Radiologische gastrostomie', 'Radiological gastrostomy'), 'pleura': ('Pleurakatheter of pleurodese', 'Pleural catheter or pleurodesis'),
    'neurolyse': ('Neurolyse', 'Neurolysis'), 'chirurgie': ('Chirurgie', 'Surgery'), 'radiotherapie': ('Radiotherapie / SBRT', 'Radiotherapy / SBRT'),
    'systemisch': ('Systemische therapie', 'Systemic therapy'), 'conservatief': ('Conservatief of sham', 'Conservative or sham'),
    'biopsie': ('Beeldgeleide naaldbiopsie', 'Image-guided needle biopsy'),  # alleen via vergelijkingen-correcties, niet automatisch
    'lymfembolisatie': ('Lymfatische embolisatie', 'Lymphatic embolisation'),  # alleen via vergelijkingen-correcties, niet automatisch
    'pleurakatheter': ('Getunnelde pleurakatheter', 'Indwelling pleural catheter'),  # alleen via vergelijkingen-correcties
    'pleurodese': ('Talkpleurodese', 'Talc pleurodesis'),  # alleen via vergelijkingen-correcties
}
IR = ABL | {'pleurakatheter', 'tare', 'tace', 'tae', 'hai', 'php', 'pve', 'lvd', 'cement', 'ect', 'drainage', 'gastrostomie', 'pleura', 'neurolyse', 'biopsie', 'lymfembolisatie'}
VERSUS = re.compile(r'\b(versus|vs\.?|compared (with|to)|comparison|comparing|or)\b|\btegen(over)?\b|\bvergele', re.I)
EXPLICIET = re.compile(r'\b(versus|vs\.?|compared (with|to)|comparison of|comparing)\b', re.I)
COMBI = re.compile(r'with or without|alone or with|or with|plus|combined with|combined liver||in combination|combination (therapy|with)|adjuvant|add-on|'
                   r'added to|met of zonder|aanvullend|gecombineerd', re.I)
GECORRIGEERD = re.compile(r'propensity|matched|match(ing)?\b|IPTW|inverse probability|gematcht|gecorrigeerd|adjusted|'
                          r'instrumental variable|overlap weight|target trial', re.I)


def sleutel(url):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', (url or '').lower()).rstrip('/')


def doi_uit(url):
    m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url or '')
    return m.group(1).lower().rstrip('/.') if m else None


def kaal(t):
    return re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', t or '')).strip()


def opzetdeel(sam):
    m = re.search(r'<b>\s*(?:Opzet|Design)\s*:?\s*</b>(.*?)(?=<b>|$)', sam or '', re.S | re.I)
    return kaal(m.group(1)) if m else ''


def treffers(t):
    """Alle vermeldingen van modaliteiten met hun positie; bij overlap wint de langste."""
    alle = []
    for naam, rx in MOD:
        for m in re.finditer(rx, t or '', re.I):
            alle.append((m.start(), m.end(), naam))
    alle.sort(key=lambda x: (x[0], -(x[1] - x[0])))
    uit, tot = [], -1
    for a, b, n in sorted(alle, key=lambda x: -(x[1] - x[0])):
        if any(a < bb and b > aa for aa, bb, _ in uit):
            continue
        uit.append((a, b, n))
    uit.sort()
    # een route (EUS-geleid, endoscopisch) direct voor een andere behandeling is geen eigen arm
    schoon = []
    for i, (a, b, n) in enumerate(uit):
        if n == 'endoscopisch' and i + 1 < len(uit) and uit[i + 1][0] - b <= 25 and uit[i + 1][2] != 'endoscopisch':
            continue
        schoon.append((a, b, n))
    return schoon


def modaliteiten(t):
    """Modaliteiten in volgorde van eerste vermelding."""
    uit = []
    for _, _, n in treffers(t):
        if n == 'ablatie' and any(x in ABL for x in uit):
            continue
        if n not in uit:
            uit.append(n)
    if 'ablatie' in uit and len([x for x in uit if x in ABL]) > 1:
        uit.remove('ablatie')
    return uit


def rond_versus(t):
    """Het paar direct links en rechts van 'versus' of 'compared with'."""
    m = EXPLICIET.search(t or '')
    if not m:
        return None
    tr = treffers(t)
    links = [n for a, b, n in tr if b <= m.start()]
    rechts = [n for a, b, n in tr if a >= m.end()]
    if links and rechts:
        l, r = links[-1], rechts[0]
        if l != r and not (l in ABL and r in ABL and 'ablatie' in (l, r)):
            return l, r
    return None


def alleen(tekst):
    """Welke modaliteit 'alleen' de controle-arm is (chemotherapy alone, chemotherapie alleen)."""
    for m in re.finditer(r'(.{0,60})\b(alone|only|alleen|monotherap\w*)\b', tekst or '', re.I):
        mods = modaliteiten(m.group(1))
        if mods:
            return mods[-1]
    return None


def combi_label(basis, ander):
    """'tace+systemisch': de IR-behandeling eerst."""
    paar_ = sorted([basis, ander], key=lambda x: (x not in IR, x))
    return paar_[0] + '+' + paar_[1]


def paar(titel, opzet_nl, opzet_en):
    """Het paar behandelingen dat de studie zelf tegenover elkaar zet, of None.

    1. 'A plus B versus A alone': combinatie tegenover de controle-arm.
    2. 'A versus B': de termen direct rond 'versus'.
    3. 'A with or without B', 'B alone or with A', 'A combined with B': combinatie; de
       controle-arm is wat 'alone' heet, anders de IR-behandeling bij een middel erbij.
    4. Hetzelfde in het Opzet-deel van de samenvatting.
    """
    if re.search(r'\b(dosimetry|dose|technique|approach)\b', titel or '', re.I) and len(modaliteiten(titel)) < 2:
        return None
    for tekst in (titel, opzet_en, opzet_nl):
        if not tekst:
            continue
        m = EXPLICIET.search(tekst)
        if m:
            links = modaliteiten(tekst[:m.start()])
            rechts = modaliteiten(tekst[m.end():])
            rv = rond_versus(tekst)
            if rv and len(links) >= 2 and COMBI.search(tekst[:m.start()]) and rv[1] in links:
                ander = [x for x in links if x != rv[1]][0]
                return [combi_label(rv[1], ander), rv[1]]
            if rv and len(rechts) >= 2 and COMBI.search(tekst[m.end():]) and rv[0] in rechts:
                ander = [x for x in rechts if x != rv[0]][0]
                return [combi_label(rv[0], ander), rv[0]]
            if rv:
                return sorted(rv, key=lambda x: (x not in IR, x))
        if COMBI.search(tekst):
            mods = [x for x in modaliteiten(tekst) if x != 'conservatief']
            if len(mods) == 2:
                ctrl = alleen(tekst) or alleen(opzet_en) or alleen(opzet_nl)
                if ctrl not in mods:
                    ir = [x for x in mods if x in IR]
                    ctrl = ir[0] if len(ir) == 1 else mods[0]
                ander = [x for x in mods if x != ctrl][0]
                return [combi_label(ctrl, ander), ctrl]
        if VERSUS.search(tekst):
            mods = modaliteiten(tekst)
            if len(mods) >= 2:
                ir = [x for x in mods if x in IR]
                anders = [x for x in mods if x not in IR]
                if ir and anders:
                    return [ir[0], anders[0]]
    return None


def kwaliteit(d, tekst):
    if d in ('rct', 'rct3'):
        return 'rct'
    if d == 'meta_rct':
        return 'meta_rct'
    if d == 'meta':
        return 'meta'
    return 'gecorrigeerd' if GECORRIGEERD.search(tekst or '') else 'ongecorrigeerd'


def main():
    content = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))
    try:
        ab = json.load(open(os.path.join(ROOT, 'data', 'bronnen', 'abstracts.json'), encoding='utf-8'))
    except FileNotFoundError:
        ab = {}
    corr = {}
    try:
        corr = json.load(open(os.path.join(ROOT, 'pipeline', 'vergelijkingen-correcties.json'), encoding='utf-8')).get('pubs', {})
    except FileNotFoundError:
        pass
    pubs, tel = {}, {'gezien': 0, 'vergelijkend': 0, 'handmatig': 0}
    for kid, kaart in content.get('cards', {}).items():
        for l in ('core', 'latest'):
            nl, en = kaart.get('nl', {}).get(l, []), kaart.get('en', {}).get(l, [])
            for i, rij in enumerate(nl):
                tel['gezien'] += 1
                s = rij[6] if len(rij) > 6 and isinstance(rij[6], dict) else {}
                if s.get('d') == 'review':
                    continue
                k = sleutel(rij[2])
                if k in corr:
                    s = dict(s, vs=corr[k].get('vs', []))
                if 'vs' in s:
                    if s['vs']:
                        tel['handmatig'] += 1
                        abstr = (ab.get(doi_uit(rij[2]) or '') or {}).get('abstract') or ''
                        pubs[k] = {'vs': s['vs'], 'kwaliteit': kwaliteit(s.get('d'), rij[3] + ' ' + abstr), 'bron': 'handmatig'}
                    continue
                if s.get('cmp') == 0:
                    continue
                en_rij = en[i] if i < len(en) else rij
                if not s.get('cmp') and not EXPLICIET.search(rij[0]):
                    continue  # vergelijking onbekend: alleen bij een expliciete vergelijking in de titel
                p = paar(rij[0], opzetdeel(rij[3]), opzetdeel(en_rij[3]))
                if not p:
                    continue
                abstr = (ab.get(doi_uit(rij[2]) or '') or {}).get('abstract') or ''
                pubs[k] = {'vs': p, 'kwaliteit': kwaliteit(s.get('d'), rij[3] + ' ' + en_rij[3] + ' ' + abstr), 'bron': 'auto'}
                tel['vergelijkend'] += 1
    os.makedirs(os.path.join(ROOT, 'data'), exist_ok=True)
    with open(os.path.join(ROOT, 'data', 'vergelijkingen.json'), 'w', encoding='utf-8') as f:
        json.dump({'uitleg': 'Per publicatie het paar behandelingen dat de studie zelf vergelijkt, en de zuiverheid: rct, meta_rct, '
                             'meta, gecorrigeerd (propensity, matching, weging) of ongecorrigeerd. Automatisch uit titel en opzet; '
                             'handmatig vastleggen met "vs" in de bewijsgegevens van de rij.',
                   'modaliteiten': {k: {'nl': v[0], 'en': v[1], 'ir': k in IR} for k, v in LABEL.items()},
                   'kwaliteit': {'rct': {'nl': 'gerandomiseerd', 'en': 'randomised', 'rang': 1},
                                 'meta_rct': {'nl': 'meta-analyse van RCT\'s', 'en': 'meta-analysis of RCTs', 'rang': 0},
                                 'meta': {'nl': 'meta-analyse', 'en': 'meta-analysis', 'rang': 2},
                                 'gecorrigeerd': {'nl': 'gecorrigeerd cohort', 'en': 'adjusted cohort', 'rang': 3},
                                 'ongecorrigeerd': {'nl': 'ongecorrigeerd: selectie kan het verschil verklaren',
                                                    'en': 'unadjusted: selection may explain the difference', 'rang': 4}},
                   'pubs': pubs}, f, ensure_ascii=False, separators=(',', ':'))
    print(tel, len(pubs))


if __name__ == '__main__':
    main()
