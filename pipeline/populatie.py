#!/usr/bin/env python3
"""Onderzochte populatie per studie: welke tumorgrootte en welk aantal laesies zaten in de studie?

Doel: op de site laten zien welke studies een bepaalde situatie hebben onderzocht en waar het
bewijs ophoudt. Dit is een zoekhulp in de literatuur, geen advies voor een patiënt.

Bron per publicatie: titel, de samenvatting op de site en het abstract (data/bronnen/abstracts.json).
We leggen alleen vast wat er letterlijk staat (insluitcriterium of gerapporteerde spreiding), met
het tekstfragment erbij als bewijs. Handmatige vastlegging in pipeline/populatie-correcties.json
gaat voor (zelfde sleutel; "door": wie/wanneer). Schrijft data/populatie.json.
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
G = r'(\d{1,2}(?:[.,]\d)?)'
EENH = r'\s?-?\s?(cm|mm)\b'
WOORD = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10,
         'een': 1, 'één': 1, 'twee': 2, 'drie': 3, 'vier': 4, 'vijf': 5}
TUMOR = r'(?:tumou?rs?|nodules?|lesions?|metasta\w+|HCCs?|laesies|tumoren|haarden)'
MAXP = [r'(?:≤|<=|⩽|up to|no (?:larger|greater|more) than|smaller than|less than|<|not exceeding|maximum (?:diameter|size)(?: of)?|tot(?: en met)?|kleiner dan|maximaal)\s?' + G + EENH,
        G + EENH + r'\s?or (?:less|smaller)']
MINP = [r'(?:≥|>=|>|larger than|greater than|more than|exceeding|at least|groter dan)\s?' + G + EENH]
BEREIK = [G + r'\s?(?:-|–|to|tot)\s?' + G + EENH, r'between\s' + G + r'\s?(?:cm|mm)?\s?and\s' + G + EENH]
MED = [r'(?:median|mean|average|mediane|gemiddelde)[^.;]{0,45}?(?:size|diameter|grootte)[^.;\d]{0,25}?' + G + EENH,
       r'(?:size|diameter)[^.;\d]{0,12}?(?:median|mean)[^.;\d]{0,10}?' + G + EENH]
AANTAL = [r'(?:≤|<=|up to|no more than|fewer than|maximum of|at most|maximaal|tot)\s?(\d{1,2}|' + '|'.join(WOORD) + r')\s(?:or fewer\s)?' + TUMOR,
          r'(\d{1,2}|' + '|'.join(WOORD) + r')\sor (?:fewer|less)\s' + TUMOR]
SOLITAIR = r'\b(?:solitary|single|solitaire?)\s' + TUMOR
GEEN_TUMOR = re.compile(r'margin|needle|electrode|antenna|probe|distance|from the|within|safety|ablation zone|catheter|bead|particle|microspher|cement|ml\b|gauge', re.I)


def cm(waarde, eenheid):
    v = float(waarde.replace(',', '.'))
    v = v / 10 if eenheid.lower() == 'mm' else v
    return round(v, 1) if 0.3 <= v <= 20 else None


def omgeving(t, m, breedte=70):
    return t[max(0, m.start() - breedte): m.end() + 40]


def uit_tekst(t):
    t = re.sub(r'<[^>]+>', ' ', t or '')
    t = re.sub(r'\s+', ' ', t)
    uit, bewijs = {}, []

    def tumor_context(m):
        o = omgeving(t, m)
        return re.search(TUMOR + r'|size|diameter|HCC|carcinoma|grootte|cm\)', o, re.I) and not GEEN_TUMOR.search(t[max(0, m.start() - 25): m.end() + 12])

    for p in BEREIK:
        for m in re.finditer(p, t, re.I):
            a, b = cm(m.group(1), m.group(3)), cm(m.group(2), m.group(3))
            if a and b and a < b and tumor_context(m) and not re.search(r'range|IQR|interquartile|spreiding', omgeving(t, m, 25), re.I):
                uit.setdefault('gmin', a); uit.setdefault('gmax', b); bewijs.append(omgeving(t, m).strip())
    for p in MAXP:
        for m in re.finditer(p, t, re.I):
            v = cm(m.group(1), m.group(2))
            if v and tumor_context(m):
                uit['gmax'] = max(uit.get('gmax', 0), v) if 'gmax' in uit and 'gmin' not in uit else uit.get('gmax', v)
                bewijs.append(omgeving(t, m).strip())
    for p in MINP:
        for m in re.finditer(p, t, re.I):
            v = cm(m.group(1), m.group(2))
            if v and tumor_context(m) and 'gmin' not in uit and v < uit.get('gmax', 99):
                uit['gmin'] = v; bewijs.append(omgeving(t, m).strip())
    for p in MED:
        m = re.search(p, t, re.I)
        if m and cm(m.group(1), m.group(2)):
            uit['gmed'] = cm(m.group(1), m.group(2)); bewijs.append(omgeving(t, m, 30).strip()); break
    for p in AANTAL:
        m = re.search(p, t, re.I)
        if m:
            w = m.group(1).lower()
            n = WOORD.get(w) or (int(w) if w.isdigit() else None)
            if n and n <= 20:
                uit['nmax'] = n; bewijs.append(omgeving(t, m, 30).strip()); break
    if 'nmax' not in uit and re.search(SOLITAIR, t, re.I) and not re.search(r'multiple|multifocal|multinodular|or (?:two|three|\d)', t, re.I):
        uit['nmax'] = 1
    if uit:
        uit['bewijs'] = bewijs[:3]
    return uit


def norm(u):
    return re.sub(r'/$', '', re.sub(r'^dx\.', '', re.sub(r'^www\.', '', re.sub(r'^https?://', '', (u or '').lower()))))


def main():
    c = json.load(open(os.path.join(ROOT, 'content.json'), encoding='utf-8'))
    pad = os.path.join(ROOT, 'data', 'bronnen', 'abstracts.json')
    abstr = json.load(open(pad, encoding='utf-8')) if os.path.exists(pad) else {}
    cpad = os.path.join(ROOT, 'pipeline', 'populatie-correcties.json')
    corr = json.load(open(cpad, encoding='utf-8')).get('pubs', {}) if os.path.exists(cpad) else {}
    uit, n = {}, 0
    for cid, card in c['cards'].items():
        for kind in ('core', 'latest'):
            for p in card['nl'].get(kind, []):
                n += 1
                k = norm(p[2])
                if k in corr:
                    if not corr[k].get('geen'):
                        uit[k] = {**{x: y for x, y in corr[k].items() if x != 'door'}, 'bron': 'handmatig'}
                    continue
                m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', p[2] or '')
                a = (abstr.get(m.group(1).lower()) or {}).get('abstract', '') if m else ''
                # titel en abstract (insluitcriteria) gaan voor; de site-samenvatting als aanvulling
                r = uit_tekst(p[0] + '. ' + a) or {}
                r2 = uit_tekst(p[3])
                for veld in ('gmin', 'gmax', 'gmed', 'nmax'):
                    if veld not in r and veld in r2:
                        r[veld] = r2[veld]; r.setdefault('bewijs', []).extend(r2.get('bewijs', [])[:1])
                if any(v in r for v in ('gmax', 'gmin', 'gmed', 'nmax')):
                    r['bron'] = 'auto'
                    uit[k] = r
    with open(os.path.join(ROOT, 'data', 'populatie.json'), 'w', encoding='utf-8') as f:
        json.dump({'uitleg': 'gmin/gmax = onderzochte tumorgrootte in cm (insluitcriterium), gmed = gerapporteerde mediaan of gemiddelde, '
                             'nmax = maximaal aantal laesies. bron auto = uit titel/abstract gehaald, handmatig = nagekeken.',
                   'pubs': uit}, f, ensure_ascii=False, separators=(',', ':'))
    print(f'{n} publicaties, populatie bekend bij {len(uit)}; met grootte {sum(1 for v in uit.values() if "gmax" in v or "gmed" in v)}, met aantal {sum(1 for v in uit.values() if "nmax" in v)}')


if __name__ == '__main__':
    main()
