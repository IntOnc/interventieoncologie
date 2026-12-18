"""Signalen voor het splitsen van een behandelpagina of het afsplitsen van een opkomende behandeling.

Per pagina telt dit script welke techniekfamilies voorkomen in de publicaties op de pagina en in de
open archiefkandidaten (niveau A en B). Twee soorten signalen:
  - meerdere_behandelingen: de pagina dekt meer dan één techniekfamilie en een tweede familie heeft
    een eigen, flinke literatuur (zoals ablatie tegenover cement en schroeven bij botmetastasen);
  - opkomend: een techniekfamilie die niet bij de pagina hoort, groeit binnen de literatuur van de
    pagina (zoals histotripsie of HAIC bij HCC).
Het is een signaal, geen besluit: de verkenningsronde beoordeelt het en maakt hooguit een concept
dat pas live gaat na akkoord van Kenneth. Schrijft data/splitsing.json.
"""
import json, os, re, sys
from collections import Counter, defaultdict
from datetime import date

HIER = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HIER)
sys.path.insert(0, HIER)
from trialkoppeling import technieken, KAART  # noqa: E402

FAMILIE = {'RFA': 'thermische ablatie', 'MWA': 'thermische ablatie', 'CRYO': 'thermische ablatie', 'ABL': 'thermische ablatie',
           'LITT': 'laserablatie', 'HIFU': 'HIFU', 'HISTO': 'histotripsie', 'IRE': 'IRE', 'ECT': 'elektrochemotherapie',
           'TACE': 'TACE', 'TARE': 'TARE', 'EMBO': 'embolisatie', 'PVE': 'PVE', 'HAI': 'HAI(C)', 'BRACHY': 'brachytherapie/seeds',
           'INJ': 'ethanol/injectie', 'CEMENT': 'cementoplastiek', 'FIX': 'schroeffixatie', 'PHP': 'leverperfusie',
           'NEURO': 'neurolyse', 'DRAIN': 'drainage en stent', 'STENT': 'drainage en stent', 'BILIARY': 'drainage en stent', 'BIOP': 'biopsie',
           'GAST': 'gastrostomie', 'SCLERO': 'sclerotherapie'}
NU = date.today().year


def fam(titel):
    t = technieken(titel or '')
    return {FAMILIE[x] for x in t if x in FAMILIE}


def main():
    c = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))
    o = json.load(open(os.path.join(ROOT, 'data', 'archief', 'overzicht.json'), encoding='utf-8'))['kaarten']
    uit = {}
    for k, kaart in c['cards'].items():
        eigen = {FAMILIE[x] for x in (KAART.get(k, (set(),))[0]) if x in FAMILIE}
        items = []
        for lst in ('core', 'latest'):
            for p in kaart['nl'].get(lst, []):
                m = re.search(r'\b(19|20)\d\d\b', p[1] or '')
                items.append({'titel': p[0], 'jaar': int(m.group(0)) if m else 0, 'sterk': False, 'bron': 'pagina'})
        for x in (o.get(k) or {}).get('kandidaten', []):
            if x.get('niveau') in ('A', 'B'):
                items.append({'titel': x['titel'], 'jaar': x.get('jaar') or 0,
                              'sterk': x.get('opzet') in ('rct', 'meta_rct', 'meta', 'gecorrigeerd'), 'bron': 'archief'})
        tel, recent, sterk = Counter(), Counter(), Counter()
        for it in items:
            for f in fam(it['titel']):
                tel[f] += 1
                recent[f] += it['jaar'] >= NU - 3
                sterk[f] += it['sterk']
        n = len(items) or 1
        signalen = []
        binnen = [f for f in tel if f in eigen]
        if len(binnen) >= 2:
            hoofd = max(binnen, key=lambda f: tel[f])
            for f in binnen:
                if f != hoofd and tel[f] >= 15 and tel[f] / n >= 0.2:
                    signalen.append({'soort': 'meerdere_behandelingen', 'familie': f, 'naast': hoofd, 'aantal': tel[f],
                                     'aandeel': round(tel[f] / n, 2), 'sterk': sterk[f]})
        for f in tel:
            if f not in eigen and tel[f] >= 10 and recent[f] / tel[f] >= 0.5 and sterk[f] >= 2:
                signalen.append({'soort': 'opkomend', 'familie': f, 'aantal': tel[f], 'laatste_3_jaar': recent[f], 'sterk': sterk[f]})
        uit[k] = {'publicaties': len(items), 'families': dict(tel.most_common()), 'signalen': signalen}
    out = {'bijgewerkt': date.today().isoformat(),
           'uitleg': 'Per pagina de techniekfamilies in de literatuur (pagina plus open archiefkandidaten A/B). '
                     'Signaal "meerdere_behandelingen": een tweede familie op de pagina met een eigen flinke literatuur. '
                     'Signaal "opkomend": een familie die niet bij de pagina hoort maar groeit, met RCT\'s of meta-analyses. '
                     'De verkenningsronde beoordeelt de signalen; een splitsing gaat pas live na akkoord van Kenneth.',
           'paginas': uit}
    json.dump(out, open(os.path.join(ROOT, 'data', 'splitsing.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in uit.items():
        for s in v['signalen']:
            print(k, s)


if __name__ == '__main__':
    main()
