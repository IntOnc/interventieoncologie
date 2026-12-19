#!/usr/bin/env python3
"""Omvang per pagina: houdt de zichtbare tekst behapbaar.

Schrijft data/omvang.json met per kaart (Nederlands) de omvang per onderdeel en welke grenzen
overschreden zijn. De rondes cureren pagina's die over een grens gaan (zie redactiegids,
"Cureren: behapbaar blijven"). Geen netwerk.
"""
import json, os, re
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GRENS = {'bl_woorden': 120, 'results': 6, 'crit': 5, 'lim': 5, 'alts': 5, 'sterk': 3,
         'vgl_sam_woorden': 60, 'sterk_woorden': 45, 'vgl_res_woorden': 30, 'zichtbaar_woorden': 900}

def woorden(x):
    return len(re.sub(r'<[^>]+>', ' ', x if isinstance(x, str) else json.dumps(x, ensure_ascii=False)).split())

def main():
    c = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))
    uit = {'grenzen': GRENS, 'kaarten': {}}
    for k, kaart in c['cards'].items():
        d = kaart['nl']
        m = {'bl_woorden': woorden(d.get('bl', '')), 'results': len(d.get('results', [])),
             'crit': len(d.get('crit', [])), 'lim': len(d.get('lim', [])), 'alts': len(d.get('alts', [])),
             'sterk': len((d.get('sterk') or {}).get('punten', [])),
             'sterk_woorden': max([woorden(x) for x in (d.get('sterk') or {}).get('punten', [])] or [0]),
             'vgl_sam_woorden': max([woorden(v) for v in (d.get('vgl_sam') or {}).values()] or [0]),
             'vgl_res_woorden': max([woorden(v) for v in (d.get('vgl_res') or {}).values()] or [0])}
        m['zichtbaar_woorden'] = sum(woorden(d.get(f, '')) for f in ('bl', 'results', 'crit', 'lim', 'alts', 'vgl_sam')) \
            + woorden([p for p in (d.get('sterk') or {}).get('punten', [])])
        over = [g for g, v in GRENS.items() if m[g] > v]
        uit['kaarten'][k] = dict(m, over=over)
    uit['te_groot'] = sorted([k for k, v in uit['kaarten'].items() if v['over']],
                             key=lambda k: -len(uit['kaarten'][k]['over']))
    json.dump(uit, open(os.path.join(ROOT, 'data', 'omvang.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(len(uit['te_groot']), 'van', len(c['cards']), 'pagina\'s over een grens')

if __name__ == '__main__':
    main()
