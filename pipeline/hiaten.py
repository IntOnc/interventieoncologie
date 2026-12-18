#!/usr/bin/env python3
"""Hiaten: bewijskaart per kaart als grondstof voor de kennishiatenanalyse.

PRIVÉ: schrijf de uitvoer NOOIT in het repo (het repo is openbaar). Gebruik:
    python3 pipeline/hiaten.py /tmp/hiaten.json

Per kaart:
  - vergelijkingen: per paar behandelingen het sterkste bewijs op de site (RCT, meta,
    gecorrigeerd, ongecorrigeerd), aantal studies en het jaar van de nieuwste;
  - archief: aantal publicaties per opzet, en hoeveel cohorten er sinds de laatste
    meta-analyse zijn verschenen (een review die verouderd is of ontbreekt);
  - lopende trials uit data/radar.json (een vraag die al onderzocht wordt is geen hiaat);
  - de alternatieven die de kaart zelf noemt (welke vergelijkingen klinisch voor de hand liggen).

De Claude-ronde (privé, maandelijks) maakt hiervan, op het niveau van een hoogleraar
interventieradiologie, een lijst kennishiaten voor Kenneth.
"""
import json, os, re, sys
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RANG = {'meta_rct': 0, 'rct': 1, 'meta': 2, 'gecorrigeerd': 3, 'ongecorrigeerd': 4}


def lees(p, s):
    try:
        return json.load(open(os.path.join(ROOT, p), encoding='utf-8'))
    except (FileNotFoundError, json.JSONDecodeError):
        return s


def sleutel(url):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', (url or '').lower()).rstrip('/')


def main(uitpad):
    if os.path.abspath(uitpad).startswith(ROOT):
        sys.exit('Weiger: de hiatenanalyse is privé en mag niet in het repo.')
    content = lees('content.json', {})
    vgl = lees('data/vergelijkingen.json', {}).get('pubs', {})
    arch = lees('data/archief/overzicht.json', {}).get('kaarten', {})
    radar = lees('data/radar.json', {}).get('trials', [])
    uit = {}
    for kid, kaart in content.get('cards', {}).items():
        nl = kaart['nl']
        paren = defaultdict(list)
        jaren_meta = []
        for l in ('core', 'latest'):
            for r in nl.get(l, []):
                jaar = int(r[4]) // 100 if isinstance(r[4], int) and r[4] > 190000 else None
                v = vgl.get(sleutel(r[2]))
                if v:
                    paren[' vs '.join(v['vs'])].append({'titel': r[0][:120], 'kwaliteit': v['kwaliteit'], 'jaar': jaar})
                s = r[6] if len(r) > 6 and isinstance(r[6], dict) else {}
                if s.get('d') in ('meta', 'meta_rct') and jaar:
                    jaren_meta.append(jaar)
        a = arch.get(kid, {})
        laatste_meta = max(jaren_meta) if jaren_meta else None
        cohorten_sinds = sum(n for j, n in (a.get('per_jaar') or {}).items() if laatste_meta and int(j) > laatste_meta) if laatste_meta else None
        uit[kid] = {
            'titel': nl.get('title'),
            'alternatieven': [x[0] for x in nl.get('alts', [])],
            'vergelijkingen': {p: {'sterkste': min(its, key=lambda x: RANG[x['kwaliteit']])['kwaliteit'],
                                   'sterkste_rang': min(RANG[x['kwaliteit']] for x in its),
                                   'aantal': len(its), 'nieuwste': max((x['jaar'] or 0) for x in its),
                                   'studies': sorted(its, key=lambda x: RANG[x['kwaliteit']])[:4]} for p, its in paren.items()},
            'laatste_meta_op_site': laatste_meta,
            'archief': {'totaal': a.get('totaal'), 'per_opzet': a.get('per_opzet'), 'publicaties_na_laatste_meta': cohorten_sinds,
                        'rct_meta_niet_op_site': a.get('rct_meta_niet_op_site'),
                        'sterkste_ontbrekend': [x['titel'][:120] + f" ({x['jaar']}, {x['opzet']})" for x in (a.get('kandidaten') or [])[:8]]},
            'lopende_trials': [{'nct': t['nct'], 'acroniem': t.get('acroniem'), 'titel': t['titel'][:120], 'baan': t['baan'],
                                'gerandomiseerd': t['gerandomiseerd'], 'nl': bool(t['nl_centra'] or t['nl_leiding'])}
                               for t in radar if kid in (t.get('kaarten') or [])[:1]][:12],
        }
    with open(uitpad, 'w', encoding='utf-8') as f:
        json.dump(uit, f, ensure_ascii=False, indent=1)
    print(f'{len(uit)} kaarten -> {uitpad}')


if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else '/tmp/hiaten.json')
