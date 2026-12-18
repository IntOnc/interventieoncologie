#!/usr/bin/env python3
"""Vult de auteurs-, personen- en institutenbestanden uit OpenAlex.

Draait als GitHub Action (zie .github/workflows/auteurs.yml). Alleen de
standaardbibliotheek. Gebruik:

    python3 pipeline/auteurs.py            # alleen publicaties zonder gegevens
    python3 pipeline/auteurs.py --volledig # alles opnieuw ophalen

Schrijft:
    data/auteurs.json    per publicatie (genormaliseerde URL) de volledige auteurslijst
    data/personen.json   per persoon (OpenAlex-id) naam, ORCID, instituten, publicaties
    data/instituten.json per instituut (OpenAlex-id) naam, ROR, land, publicaties

Instituten worden opgeteld tot hun koepel (de wortel van de OpenAlex-lineage,
bijvoorbeeld de locaties van Amsterdam UMC tot Amsterdam UMC). Wat OpenAlex alleen
als verwant kent, staat in pipeline/instituten-correcties.json:
    {"samenvoegen": {"I_onderdeel": "I_koepel"}, "naam": {"I_koepel": "Weergavenaam"}}

Correcties voor personen staan in pipeline/personen-correcties.json:
    {"samenvoegen": [["A123", "A456"]], "naam": {"A123": "Weergavenaam"}}
Bij samenvoegen gaat alles naar de eerste id van het paar. Profielen met dezelfde
ORCID worden daarnaast automatisch samengevoegd.
"""
import json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
from collections import Counter, defaultdict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = os.path.join(ROOT, 'data')
UA = 'interventieoncologie.nl auteursscript (https://github.com/IntOnc/interventieoncologie)'
GROEP = re.compile(r'\b(group|consortium|investigators|collaborat|study team|network|trialists)\b', re.I)


def sleutel(url):
    return re.sub(r'^(https?://)?(www\.|dx\.)?', '', (url or '').lower()).rstrip('/')


def doi_van(url):
    m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url or '')
    if not m:
        return None
    d = m.group(1).rstrip('/.')
    for staart in ('/full', '/abstract', '/pdf', '/fulltext', '/epdf'):
        if d.lower().endswith(staart):
            d = d[: -len(staart)]
    return d


def lees(pad, standaard):
    try:
        with open(pad, encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        return standaard


def schrijf(pad, data):
    tmp = pad + '.tmp'
    with open(tmp, 'w', encoding='utf-8') as f:
        json.dump(data, f, ensure_ascii=False, indent=1, sort_keys=True)
        f.write('\n')
    os.replace(tmp, pad)


def get_json(url, pogingen=4):
    for i in range(pogingen):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(5 * (i + 1))
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5 * (i + 1))
    return None


def norm_titel(t):
    t = re.sub(r'<[^>]+>', ' ', t or '').lower()
    return re.sub(r'[^a-z0-9]+', ' ', t).strip()


def zoek(pub):
    """Zoekt het OpenAlex-record via DOI, PMID, PMCID of exacte titel."""
    sel = '?select=id,doi,title,publication_year,authorships'
    if pub.get('doi'):
        return haal(pub['doi'])
    if pub.get('pmid'):
        return get_json('https://api.openalex.org/works/pmid:' + pub['pmid'] + sel)
    if pub.get('pmcid'):
        return get_json('https://api.openalex.org/works/pmcid:' + pub['pmcid'] + sel)
    titel = pub.get('titel')
    if titel and len(norm_titel(titel)) > 25:
        q = urllib.parse.quote(re.sub(r'[,:;"]', ' ', re.sub(r'<[^>]+>', '', titel))[:200])
        r = get_json('https://api.openalex.org/works?filter=title.search:' + q + '&per_page=5'
                     + '&select=id,doi,title,publication_year,authorships')
        doel = norm_titel(titel)
        for w in (r or {}).get('results', []):
            kand = norm_titel(w.get('title'))
            if kand == doel or (len(doel) > 40 and (kand.startswith(doel) or doel.startswith(kand))):
                if not pub.get('jaar') or not w.get('publication_year') or abs(w['publication_year'] - pub['jaar']) <= 1:
                    return w
    return None


def haal(doi, pogingen=4):
    url = ('https://api.openalex.org/works/doi:' + urllib.parse.quote(doi, safe='/')
           + '?select=id,doi,publication_year,authorships')
    for i in range(pogingen):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            if e.code in (429, 500, 502, 503, 504):
                time.sleep(5 * (i + 1))
                continue
            raise
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5 * (i + 1))
    return None


def kort(oa_id):
    return (oa_id or '').rsplit('/', 1)[-1] or None


def haal_instituut(iid, pogingen=4):
    url = ('https://api.openalex.org/institutions/' + iid
           + '?select=id,display_name,ror,country_code,type,lineage,geo')
    for i in range(pogingen):
        try:
            req = urllib.request.Request(url, headers={'User-Agent': UA})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 404:
                return None
            time.sleep(5 * (i + 1))
        except (urllib.error.URLError, TimeoutError):
            time.sleep(5 * (i + 1))
    return None


def vul_cache(auteurs, cache):
    nodig = set()
    for rec in auteurs.values():
        for a in rec.get('auteurs', []):
            for i in a.get('instituten', []):
                nodig.add(i['id'])
                nodig.update(i.get('lineage') or [])
    nieuw = 0
    while True:
        open_ = [x for x in nodig if x and x not in cache]
        if not open_:
            break
        for iid in open_:
            r = haal_instituut(iid)
            if r:
                cache[iid] = {'naam': r.get('display_name'), 'ror': (r.get('ror') or '').replace('https://ror.org/', '') or None,
                              'land': r.get('country_code'), 'type': r.get('type'),
                              'stad': (r.get('geo') or {}).get('city'),
                              'lineage': [kort(x) for x in (r.get('lineage') or [])]}
                nodig.update(cache[iid]['lineage'])
            else:
                cache[iid] = {'naam': None, 'lineage': [iid]}
            nieuw += 1
            time.sleep(0.15)
    return nieuw


def koepel(iid, cache, corr):
    gezien = set()
    while iid and iid not in gezien:
        gezien.add(iid)
        if iid in corr.get('samenvoegen', {}):
            iid = corr['samenvoegen'][iid]
            continue
        lin = [x for x in (cache.get(iid, {}).get('lineage') or []) if x != iid]
        # de wortel is het voorouderinstituut dat zelf geen ouder meer heeft
        wortel = None
        for x in lin:
            if len([y for y in (cache.get(x, {}).get('lineage') or []) if y != x]) == 0:
                wortel = x
                break
        if wortel and wortel != iid:
            iid = wortel
            continue
        break
    return iid


def publicaties(content):
    uit = {}
    for kaart_id, kaart in content.get('cards', {}).items():
        for lijst in ('core', 'latest'):
            for rij in kaart.get('nl', {}).get(lijst, []):
                url = rij[2] if len(rij) > 2 else ''
                if not url:
                    continue
                k = sleutel(url)
                rec = uit.setdefault(k, {'kaarten': set()})
                rec['kaarten'].add(kaart_id)
                if 'doi' in rec or 'pmid' in rec or 'pmcid' in rec or 'titel' in rec:
                    continue
                doi = doi_van(url)
                pii = re.search(r'/(s\d{4}-\d{3}[\dx]\(\d{2}\)\d{5}-[\dx])', url, re.I)
                pmid = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', url) or re.search(r'ncbi\.nlm\.nih\.gov/pubmed/(\d+)', url)
                pmc = re.search(r'(pmc\d+)', url, re.I)
                if doi:
                    rec['doi'] = doi
                elif pii:
                    rec['doi'] = '10.1016/' + pii.group(1).upper()
                elif pmid:
                    rec['pmid'] = pmid.group(1)
                elif pmc:
                    rec['pmcid'] = pmc.group(1).upper()
                else:
                    rec['titel'] = rij[0]
                    m = re.search(r'(19|20)\d{2}', rij[1] or '')
                    rec['jaar'] = int(m.group(0)) if m else None
    return uit


def verwerk(werk):
    auteurs = []
    for a in werk.get('authorships') or []:
        au = a.get('author') or {}
        naam = au.get('display_name') or ''
        orcid = (au.get('orcid') or '').replace('https://orcid.org/', '') or None
        inst = []
        for i in a.get('institutions') or []:
            if i.get('id'):
                inst.append({
                    'id': kort(i['id']),
                    'naam': i.get('display_name'),
                    'ror': (i.get('ror') or '').replace('https://ror.org/', '') or None,
                    'land': i.get('country_code'),
                    'type': i.get('type'),
                    'lineage': [kort(x) for x in (i.get('lineage') or [])],
                })
        auteurs.append({
            'id': kort(au.get('id')),
            'naam': naam,
            'orcid': orcid,
            'positie': a.get('author_position'),
            'corresponderend': bool(a.get('is_corresponding')),
            'groep': bool(GROEP.search(naam)) and not orcid,
            'instituten': inst,
            'affiliatie_tekst': a.get('raw_affiliation_strings') or [],
        })
    return {'openalex': kort(werk.get('id')), 'jaar': werk.get('publication_year'), 'auteurs': auteurs}


def aliassen(auteurs, correcties):
    """Welke OpenAlex-auteur-id's dezelfde persoon zijn.

    Eerst de handmatige correcties; daarna automatisch: id's met dezelfde ORCID
    gaan samen naar het id met de meeste publicaties op de site.
    """
    alias = {}
    for paar in correcties.get('samenvoegen', []):
        for ander in paar[1:]:
            alias[ander] = paar[0]
    per_orcid, aantal = defaultdict(set), Counter()
    for rec in auteurs.values():
        for a in rec.get('auteurs', []):
            if a.get('id'):
                aantal[a['id']] += 1
                if a.get('orcid'):
                    per_orcid[a['orcid']].add(a['id'])
    auto = 0
    for ids in per_orcid.values():
        ids = {alias.get(i, i) for i in ids}
        if len(ids) > 1:
            doel = max(ids, key=lambda i: (aantal[i], i in alias.values(), i))
            for i in ids - {doel}:
                alias[i] = doel
                auto += 1
    for k, v in list(alias.items()):  # ketens platslaan
        while v in alias and alias[v] != v:
            v = alias[v]
        alias[k] = v
    print(f'{auto} auteursprofielen automatisch samengevoegd op ORCID')
    return alias


def bouw_indexen(auteurs, pubs, correcties, cache, icorr, alias):
    namen = correcties.get('naam', {})
    personen, instituten = {}, {}
    for k, rec in auteurs.items():
        jaar = rec.get('jaar')
        kaarten = sorted(pubs.get(k, {}).get('kaarten', []))
        for a in rec.get('auteurs', []):
            pid = alias.get(a.get('id'), a.get('id'))
            if pid:
                p = personen.setdefault(pid, {'naam': a['naam'], 'varianten': [], 'orcid': None,
                                              'groep': a['groep'], 'instituten': {}, 'publicaties': [], 'kaarten': []})
                if a['naam'] and a['naam'] != p['naam'] and a['naam'] not in p['varianten']:
                    p['varianten'].append(a['naam'])
                p['orcid'] = p['orcid'] or a['orcid']
                if k not in p['publicaties']:
                    p['publicaties'].append(k)
                for kid in kaarten:
                    if kid not in p['kaarten']:
                        p['kaarten'].append(kid)
            gedaan = set()
            for i in a.get('instituten', []):
                kid_ = koepel(i['id'], cache, icorr)
                if kid_ in gedaan:
                    if i['id'] not in instituten[kid_]['leden']:
                        instituten[kid_]['leden'].append(i['id'])
                    onder = cache.get(i['id'], {}).get('naam') or i['naam']
                    if i['id'] != kid_ and onder and onder not in instituten[kid_]['onderdelen']:
                        instituten[kid_]['onderdelen'].append(onder)
                    continue
                gedaan.add(kid_)
                meta = cache.get(kid_, {})
                if pid:
                    jaren = p['instituten'].setdefault(kid_, [])
                    if jaar and jaar not in jaren:
                        jaren.append(jaar)
                inst = instituten.setdefault(kid_, {'naam': icorr.get('naam', {}).get(kid_) or meta.get('naam') or i['naam'],
                                                    'ror': meta.get('ror') or i['ror'], 'land': meta.get('land') or i['land'],
                                                    'stad': meta.get('stad'), 'type': meta.get('type') or i['type'],
                                                    'onderdelen': [], 'leden': [], 'publicaties': [], 'kaarten': [], 'personen': []})
                if i['id'] not in inst['leden']:
                    inst['leden'].append(i['id'])
                if i['id'] != kid_:
                    onder = cache.get(i['id'], {}).get('naam') or i['naam']
                    if onder and onder not in inst['onderdelen']:
                        inst['onderdelen'].append(onder)
                if k not in inst['publicaties']:
                    inst['publicaties'].append(k)
                for kid in kaarten:
                    if kid not in inst['kaarten']:
                        inst['kaarten'].append(kid)
                if pid and pid not in inst['personen']:
                    inst['personen'].append(pid)
    for pid, nieuw in namen.items():
        if pid in personen:
            personen[pid]['naam'] = nieuw
    for coll in (personen, instituten):
        for v in coll.values():
            for veld in ('publicaties', 'kaarten', 'personen', 'varianten', 'onderdelen', 'leden'):
                if veld in v:
                    v[veld].sort()
    return personen, instituten


def schrijf_web(auteurs, personen, instituten, cache, icorr, alias):
    """Compact bestand voor de site: data/web.json."""
    pubs = {}
    for k, rec in auteurs.items():
        rij = []
        for a in rec.get('auteurs', []):
            ks = []
            for i in a.get('instituten', []):
                kid_ = koepel(i['id'], cache, icorr)
                if kid_ in instituten and kid_ not in ks:
                    ks.append(kid_)
            aid = alias.get(a.get('id'), a.get('id')) or ''
            rij.append([aid, (personen.get(aid) or {}).get('naam') or a.get('naam') or '', ks])
        pubs[k] = rij
    pers = {pid: [p['naam'], p.get('orcid') or '', sorted(p['instituten'], key=lambda x: -max(p['instituten'][x] or [0])),
                  len(p['publicaties']), p['kaarten']] for pid, p in personen.items()}
    inst = {}
    for iid, v in instituten.items():
        top = sorted(v['personen'], key=lambda x: -len(personen.get(x, {}).get('publicaties', [])))
        inst[iid] = {'n': v['naam'], 's': v.get('stad') or '', 'l': v.get('land') or '', 'o': v['onderdelen'],
                     'p': v['publicaties'], 'k': v['kaarten'], 'a': top}
    with open(os.path.join(DATA, 'web.json'), 'w', encoding='utf-8') as f:
        json.dump({'pubs': pubs, 'pers': pers, 'inst': inst}, f, ensure_ascii=False, separators=(',', ':'))


def main():
    volledig = '--volledig' in sys.argv
    os.makedirs(DATA, exist_ok=True)
    content = lees(os.path.join(ROOT, 'content.json'), {})
    pubs = publicaties(content)
    pad = os.path.join(DATA, 'auteurs.json')
    auteurs = lees(pad, {})
    auteurs = {k: v for k, v in auteurs.items() if k in pubs}  # weg van de site: weg hier
    te_doen = [k for k in pubs if volledig or k not in auteurs]
    print(f'{len(pubs)} publicaties, {len(te_doen)} op te halen')
    gelukt = mis = 0
    for n, k in enumerate(te_doen, 1):
        werk = zoek(pubs[k])
        if werk and werk.get('authorships') is not None:
            auteurs[k] = verwerk(werk)
            gelukt += 1
        else:
            mis += 1
        time.sleep(0.15)
        if n % 50 == 0:
            print(f'  {n}/{len(te_doen)}')
            schrijf(pad, auteurs)
    schrijf(pad, auteurs)
    correcties = lees(os.path.join(ROOT, 'pipeline', 'personen-correcties.json'), {})
    icorr = lees(os.path.join(ROOT, 'pipeline', 'instituten-correcties.json'), {})
    cpad = os.path.join(DATA, 'instituten-cache.json')
    cache = {} if volledig else lees(cpad, {})
    nieuw = vul_cache(auteurs, cache)
    schrijf(cpad, cache)
    print(f'{nieuw} instituutsrecords opgehaald')
    alias = aliassen(auteurs, correcties)
    personen, instituten = bouw_indexen(auteurs, pubs, correcties, cache, icorr, alias)
    schrijf(os.path.join(DATA, 'personen.json'), personen)
    schrijf(os.path.join(DATA, 'instituten.json'), instituten)
    schrijf_web(auteurs, personen, instituten, cache, icorr, alias)
    print(f'klaar: {gelukt} opgehaald, {mis} niet gevonden in OpenAlex; '
          f'{len(auteurs)} publicaties, {len(personen)} personen, {len(instituten)} instituten')


if __name__ == '__main__':
    main()
