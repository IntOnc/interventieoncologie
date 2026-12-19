"""Koppeling van trials aan kaarten op basis van regels, niet op tekstgelijkenis.

Een trial hoort alleen bij een kaart als hij BEIDE deelt:
  1. de techniek (uit de interventies, niet uit de titel van een andere arm), en
  2. de ziekte of het orgaan waar de kaart over gaat.
Liever geen kaart dan een verkeerde kaart. Gebruikt door ophalen.py (radar) en
te testen met: python3 pipeline/trialkoppeling.py  (leest data/radar.json).
"""
import re

R = lambda p: re.compile(p, re.I)

TECH = {
    'RFA': R(r'radio[- ]?frequen\w* (?:ablation|therm)|\bRFA\b|\bRF ablation'),
    'MWA': R(r'micro[- ]?wave|\bMWA\b'),
    'CRYO': R(r'cryo[- ]?(?:ablation|therapy|surgery|ablat|probe)|\bcryo\b|percutaneous cryo'),
    'IRE': R(r'irreversible electroporation|\bIRE\b|nanoknife'),
    'LASER': R(r'laser ablation|focal laser|\bTPLA\b|laser[- ]induced thermotherapy|\bLITT\b'),
    'ABL': R(r'(?<!androgen )(?<!hormone )(?<!hormonal )(?<!marrow )(?<!catheter )\b(?:thermal |percutaneous |local |image[- ]guided |tumou?r )?ablation\b|\bthermoablation|laser ablation'),
    'TACE': R(r'chemo[- ]?embol|\bTACE\b|\bDEB[- ]?TACE|\bcTACE'),
    'TARE': R(r'radio[- ]?embol|\bSIRT\b|\bTARE\b|selective internal radiation|yttrium|\bY[- ]?90\b|\b90[- ]?Y\b|holmium|theraspher|sir[- ]?spher|\bQuiremSpheres'),
    'EMBO': R(r'(?<!chemo)(?<!chemo-)(?<!radio)(?<!radio-)(?<!portal vein )(?<!hepatic vein )\bembol(?:i[sz]ation|otherapy)|\bTAE\b|bland embol|transarterial embol'),
    'PVE': R(r'portal vein embol|\bPVE\b|liver venous deprivation|\bLVD\b|hepatic vein embol|radiation lobectomy'),
    'CEMENT': R(r'vertebroplast|kyphoplast|cementoplast|osteoplast|\bcement(?:ation)?\b'),
    'FIX': R(r'screw fixation|percutaneous (?:screw|fixation)|osteosynthes'),
    'ECT': R(r'electro[- ]?chemotherap|\bECT\b|calcium electroporation'),
    'PHP': R(r'percutaneous hepatic perfusion|chemosaturation|\bPHP\b|isolated hepatic perfusion|hepatic perfusion'),
    'NEURO': R(r'neurolys|c(?:o)?eliac plexus|splanchnic|plexus block'),
    'DRAIN': R(r'drain(?:age)?\b|nephrostom|pleurx|indwelling pleural catheter|tunnel+ed (?:pleural|peritoneal) catheter|paracentes|pleurodes'),
    'STENT': R(r'\bstent'),
    'BILIARY': R(r'biliary (?:drain|stent)|\bPTBD\b|\bPTCD\b|endobiliary|percutaneous transhepatic'),
    'BIOP': R(r'\bbiops'),
    'GAST': R(r'gastrostom|\bPEG\b|\bRIG\b|\bPRG\b'),
    'SCLERO': R(r'scleros|sclerotherap'),
    # technieken zonder eigen kaart: wel herkennen, zodat ze als 'weesonderwerp' opvallen
    'HAI': R(r'hepatic arter\w* infusion|\bHAIC?\b|infusion pump|\bFUDR\b|floxuridine'),
    'HIFU': R(r'\bHIFU\b|high[- ]intensity focused|(?<!histotripsy )focused ultrasound'),
    'HISTO': R(r'histotrips'),
    'LITT': R(r'laser (?:interstitial|ablation|induced)|\bLITT\b'),
    'BRACHY': R(r'brachytherap|seed implant|iodine-125 seed|\b125I\b'),
    'INJ': R(r'intratumou?ral injection|percutaneous ethanol|\bPEI\b|alcohol ablation'),
}
NIET_IR_ABL = R(r'radio[- ]?active iodine|radioiodine|\bRAI\b|I[- ]?131|remnant ablation|\bHIFU\b|focused ultrasound|transurethral|endoscopic|bronchoscop|laser interstitial|\bLITT\b|ablative radiotherapy|ablation radiotherap|stereotactic (?:central )?ablati|\bSABR\b|\bSBRT\b')
ABLATIE = {'RFA', 'MWA', 'CRYO'}  # 'ABL' (ablatie zonder techniek) telt voor deze

LEVER = r'liver|hepatic|hepato|\bCRLM\b|\blever'
KAART = {
    # kaart: (technieken, vereiste ziekte/orgaan, uitsluiten)
    'crc-ablatie': ({'RFA', 'MWA', 'CRYO', 'IRE', 'ABL'}, [r'colorectal|colon|rectal|bowel|\bCRC\b|\bCRLM\b', LEVER], None),
    'crc-tare': ({'TARE'}, [r'colorectal|colon|rectal|bowel|\bCRC\b|\bCRLM\b'], None),
    'crc-ire': ({'IRE'}, [r'colorectal|colon|rectal|\bCRC\b|\bCRLM\b', LEVER], None),
    'hcc-ablatie': ({'RFA', 'MWA', 'CRYO', 'IRE', 'ABL'}, [r'hepatocellular|\bHCC\b|liver cancer|hepatoma|primary liver'], None),
    'hcc-tace': ({'TACE'}, [r'hepatocellular|\bHCC\b|liver cancer|hepatoma|primary liver'], None),
    'haic-hcc': ({'HAI'}, [r'hepatocellular|\bHCC\b|liver cancer|hepatoma|primary liver'], None),
    'hcc-tare': ({'TARE'}, [r'hepatocellular|\bHCC\b|liver cancer|hepatoma|primary liver'], None),
    'net-embolisatie': ({'EMBO', 'TACE', 'TARE'}, [r'neuroendocrine|\bNET\b|carcinoid', LEVER], None),
    'cca-ablatie': ({'RFA', 'MWA', 'ABL'}, [r'cholangiocarc|biliary tract (?:cancer|carcinoma)|bile duct (?:cancer|carcinoma)|\bCCA\b|\biCCA\b'], r'endobiliary|intraductal|biliary (?:drain|stent)'),
    'cca-arterieel': ({'TARE', 'TACE'}, [r'cholangiocarc|biliary tract (?:cancer|carcinoma)|\bCCA\b|\biCCA\b'], None),
    'cca-biliair': ({'BILIARY', 'STENT', 'DRAIN', 'RFA', 'ABL'}, [r'biliary obstruction|jaundice|bile duct obstruction|biliary stricture|hilar|perihilar|malignant biliary|cholangio|ampull'], None),
    'pve': ({'PVE'}, [LEVER + r'|hepatectom|resection'], None),
    'bc-lever': ({'RFA', 'MWA', 'ABL', 'TACE', 'TARE'}, [r'breast', LEVER], None),
    'bc-cryo': ({'CRYO', 'ABL'}, [r'breast'], LEVER + r'|metasta'),
    'prostaat-ablatie': ({'CRYO', 'IRE', 'LASER', 'ABL'}, [r'prostat'], r'metasta|transurethral|transrectal|\bHIFU\b|high[- ]intensity focused|TULSA|benign prostatic|hyperplasia|\bBPH\b|embolizat'),
    'histotripsie': ({'HISTO'}, [LEVER + r'|hepatocellular|\bHCC\b'], None),
    'rcc-ablatie': ({'CRYO', 'RFA', 'MWA', 'ABL', 'HISTO'}, [r'renal|kidney|\bRCC\b|nephr'], r'renal denervation|vertebr|spin(?:e|al)\b|bone metasta'),
    'long-ablatie': ({'RFA', 'MWA', 'CRYO', 'ABL'}, [r'lung|pulmonary|\bN?SCLC\b'], r'bronchoscop|endobronch|vertebr|spin(?:e|al)\b|pleural embolis|pneumothora|air leak'),
    'adrenal-ablatie': ({'RFA', 'MWA', 'CRYO', 'ABL'}, [r'adrenal'], None),
    'ire-pancreas': ({'IRE'}, [r'pancrea'], None),
    'thyroid-ablatie': ({'RFA', 'MWA', 'ABL'}, [r'thyroid'], r'radio[- ]?active iodine|radioiodine|\bRAI\b|I[- ]?131|remnant ablation|low[- ]iodine|vertebr|spin(?:e|al)\b'),
    'desmoid-cryo': ({'CRYO', 'ABL'}, [r'desmoid|aggressive fibromatosis'], None),
    'sarcoom-lokaal': ({'RFA', 'MWA', 'CRYO', 'ABL'}, [r'sarcoma'], r'kaposi|desmoid'),
    'vertebroplastiek': ({'CEMENT'}, [r'vertebr|spin|myeloma|compression fracture'], None),
    'wervel-ablatie': ({'RFA', 'CRYO', 'MWA', 'ABL'}, [r'vertebr|spin'], None),
    'wervel-embolisatie': ({'EMBO'}, [r'vertebr|spin'], None),
    'ect-wervel': ({'ECT'}, [r'vertebr|spin|bone'], None),
    'ect': ({'ECT'}, [r'cutaneous|skin|subcutaneous|melanoma|basal cell|squamous'], r'vertebr|spin'),
    'bot-ablatie': ({'RFA', 'MWA', 'CRYO', 'ABL'}, [r'bone|skeletal|osseous|pelvi|acetabul|osteolytic|osteoid'], r'vertebr|spin'),
    'bot-consolidatie': ({'CEMENT', 'FIX'}, [r'bone|skeletal|osseous|pelvi|acetabul|sacr|femor|femur|osteolytic|pathologic(?:al)? fracture'], r'vertebr|spin|kyphopl'),
    'leverperfusie': ({'PHP'}, [r'melanoma|uveal|ocular|liver|hepatic'], None),
    'neurolyse': ({'NEURO'}, [r'pain|pancrea|abdominal'], None),
    'effusie-drainage': ({'DRAIN'}, [r'pleural effusion|ascites|malignant effusion|peritoneal'], None),
    'urineweg-drainage': ({'DRAIN', 'STENT'}, [r'ureter|hydronephros|urinary obstruction|nephrostom'], r'bricker|ileal conduit'),
    'conduit-enkelj': ({'DRAIN', 'STENT'}, [r'bricker|ileal conduit|urinary diversion'], None),
    'vcs-stent': ({'STENT'}, [r'superior vena cava|\bSVC'], None),
    'tumorbloeding': ({'EMBO'}, [r'bleed|haemorrhag|hemorrhag|hemoptys|haemoptys|hematuria'], None),
    'biopsie': ({'BIOP'}, [r'biops', r'percutaneous|image[- ]guided|CT[- ]guided|ultrasound[- ]guided|core needle'], r'liquid biopsy|sentinel|bone marrow|endoscop|bronchoscop|EBUS|transrectal|prostate biopsy|tumou?r[- ]infiltrating|\bTIL\b|harvest|procurement|autologous'),
    'gastrostomie': ({'GAST'}, [r'gastrostom|head and neck|dysphag|oesophag|esophag'], None),
    'lymfe-interventies': ({'EMBO', 'DRAIN'}, [r'chyl|lymph(?:atic)? leak|thoracic duct'], None),
    'lymfocele': ({'DRAIN', 'SCLERO'}, [r'lymphocel'], None),
}

# Brede uitsluitingen: geen percutane tumorbehandeling, of een goedaardige of andere indicatie.
ABLATIEKAARTEN = {'crc-ablatie', 'crc-ire', 'hcc-ablatie', 'cca-ablatie', 'bc-lever', 'bc-cryo', 'rcc-ablatie', 'long-ablatie',
                  'adrenal-ablatie', 'ire-pancreas', 'thyroid-ablatie', 'desmoid-cryo', 'sarcoom-lokaal', 'wervel-ablatie',
                  'bot-ablatie'}
NIET_PERCUTAAN = R(r'endoscopic ultrasound|\bEUS\b|EUS[- ]guided|endoscopic (?:radio|ablation|hemithyroid|thyroid)|endoluminal|bronchoscop|'
                   r'transurethral|transrectal|transperineal|transbronch|intra[- ]?operative|excision followed by|adjunct to (?:breast[- ]conserving )?(?:breast )?(?:lumpectomy|surgery|excision)|photodynamic|\\bPDT\\b')
PIJN = R(r'nerve block|intercostal|cryoneuro|cryo[- ]?analges|neurolys|ganglion|post[- ]?operative pain|an(?:a)?esthe|analges|'
         r'lidocaine|bupivacaine|pilonid')
PROSTAAT_LOKAAL = R(r'prostat')
METASTASE = R(r'metasta|bone|skelet|osseous')
GOEDAARDIG = {
    'thyroid-ablatie': (R(r'benign|nodul|goit(?:er|re)|cyst'), R(r'carcinom|cancer|malignan|\bPTC\b|papillary|microcarcinoma')),
    'bc-cryo': (R(r'fibroadenom|benign'), R(r'carcinom|cancer|malignan')),
    'bot-ablatie': (R(r'osteoid osteom|thyroid nodul'), R(r'metasta|myeloma|malignan')),
    'adrenal-ablatie': (R(r'aldosteron|adenoma|cushing'), R(r'metasta|carcinom|malignan')),
}
ANDERE_BLOEDING = R(r'varic|\bTIPS\b|portal hypertension')


def uitgesloten(k, alles):
    if k in ABLATIEKAARTEN or k in ('hcc-tace', 'hcc-tare', 'crc-tare', 'cca-arterieel', 'net-embolisatie', 'pve', 'leverperfusie',
                                    'effusie-drainage', 'lymfocele', 'lymfe-interventies', 'tumorbloeding', 'vcs-stent'):
        if k == 'prostaat-ablatie':
            pass
        elif NIET_PERCUTAAN.search(alles) and not re.search(r'percutan|radiolog|CT[- ]guided|image[- ]guided|transthoracic', alles, re.I):
            return True
    if k != 'neurolyse' and PIJN.search(alles):
        return True
    if re.search(r'health education|self[- ]care|nursing intervention|educational|mobile app|telemonitor', alles[:600], re.I):
        return True
    if k in ABLATIEKAARTEN and re.search(r'hyperthermi', alles, re.I):
        return True
    if k not in ('prostaat-ablatie', 'biopsie', 'bot-ablatie', 'wervel-ablatie', 'wervel-embolisatie', 'vertebroplastiek', 'ect-wervel',
                 'urineweg-drainage', 'conduit-enkelj', 'lymfocele', 'lymfe-interventies') \
            and PROSTAAT_LOKAAL.search(alles) and not METASTASE.search(alles):
        return True
    if k in GOEDAARDIG:
        goed, kwaad = GOEDAARDIG[k]
        kop = alles[:400]
        if goed.search(alles) and not kwaad.search(alles):
            return True
        if re.search(r'\bbenign', kop, re.I):
            return True
    if k == 'tumorbloeding' and ANDERE_BLOEDING.search(alles):
        return True
    if k == 'cca-biliair' and re.search(r'endoscop|\bEUS\b', alles, re.I) and not re.search(r'percutan|radiolog', alles, re.I):
        return True
    if k == 'gastrostomie' and re.search(r'endoscopic gastro|\bPEG\b', alles, re.I) and \
            not re.search(r'radiolog|fluoroscop|\bRIG\b|\bPRG\b', alles, re.I):
        return True
    return False


_KAART = {k: (t, [R(p) for p in eis], R(uit) if uit else None) for k, (t, eis, uit) in KAART.items()}


def technieken(iv_tekst):
    t = {code for code, rx in TECH.items() if rx.search(iv_tekst)}
    if 'PVE' in t:
        t.discard('EMBO')
    # 'ablatie' die geen percutane IR-ablatie is
    if 'ABL' in t and not (t & {'RFA', 'MWA', 'CRYO', 'IRE'}) and NIET_IR_ABL.search(iv_tekst):
        t.discard('ABL')
    return t


def kaarten_voor(titel, aandoeningen, iv_tekst, trefwoorden='', geldig=None, score=None):
    """titel: officiële + korte titel; aandoeningen: lijst; iv_tekst: namen en beschrijvingen
    van de interventies. Geeft maximaal twee kaart-ids, de best passende eerst."""
    # techniek alleen uit de interventies zelf: een titel als 'na resectie of ablatie'
    # maakt van een geneesmiddelstudie nog geen ablatiestudie
    tech = technieken(iv_tekst)
    if not tech:
        return []
    alles = ' '.join([titel, ' '.join(aandoeningen), trefwoorden, iv_tekst])
    # de ziekte moet in titel, aandoeningen of trefwoorden staan: een beschrijving van de interventie noemt vaak
    # andere ziektebeelden (eerdere studies, uitsluitingen) en leidde tot verkeerde koppelingen
    ziekte_tekst = ' '.join([titel, ' '.join(aandoeningen), trefwoorden])
    uit = []
    for k, (kt, eisen, uitsl) in _KAART.items():
        if geldig is not None and k not in geldig:
            continue
        eff = set(tech)
        if 'ABL' in eff:
            eff |= ABLATIE
        if not (kt & eff):
            continue
        if not all(rx.search(ziekte_tekst) for rx in eisen):
            continue
        if uitsl and uitsl.search(alles):
            continue
        if uitgesloten(k, alles):
            continue
        if k == 'biopsie' and not re.search(r'biops', titel, re.I):
            continue
        # specifieke techniek weegt zwaarder dan 'ablatie' in het algemeen
        spec = len(kt & tech - {'ABL'})
        uit.append((spec, score(k) if score else 0, k))
    uit.sort(reverse=True)
    return [k for _, _, k in uit[:2]]


if __name__ == '__main__':
    import json, os, collections
    ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    r = json.load(open(os.path.join(ROOT, 'data', 'radar.json')))
    tel = collections.Counter()
    for t in r['trials']:
        k = kaarten_voor(t.get('titel') or '', t.get('aandoeningen', []), ' '.join(t.get('interventies', [])))
        tel[k[0] if k else '-'] += 1
        if t.get('nl_leiding') or t.get('nl_centra'):
            print(t['nct'], k, '|', (t.get('titel') or '')[:70], '|', '; '.join(t.get('interventies', []))[:80])
    print(tel.most_common())
