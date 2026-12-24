#!/usr/bin/env python3
"""Ophalen: haalt elke nacht de bronnen op waar de Claude-rondes van leven.

Draait als GitHub Action (.github/workflows/ophalen.yml), met vrije internettoegang
en zonder taalmodel. De rondes lezen daarna alleen bestanden uit hun kloon; ze
hoeven zelf geen websites meer op te halen.

Schrijft naar data/bronnen/:
  nieuw.json        nieuwe publicaties (Crossref per tijdschrift, PubMed op onderwerp,
                    OpenAlex voor gevolgde auteurs en instituten), verrijkt met abstract,
                    opzet en vermoedelijke kaarten. Blijft staan tot beoordeeld of 60 dagen oud.
  trials.json       status van elke NCT op de kaarten en in verwacht.json
                    (ClinicalTrials.gov), met wijzigingen en gevonden publicaties.
  abstracts.json    abstracts van alle publicaties op de site en van de beste kandidaten,
                    om getallen te controleren zonder de website van de uitgever.
  richtlijnen.json  (maandag) per richtlijnlink: bereikbaar, titel, jaartallen, en of
                    er iets veranderde sinds de vorige keer.
  integriteit.json  (zondag) teruggetrokken publicaties op de site (OpenAlex/Retraction Watch).
  links.json        (zondag) links op de site die niet meer werken.
  signalen.json     (zaterdag) opkomende tijdschriften en onderwerpen buiten de site,
                    voor de verkenningsronde.
  verslag.json      wat er vannacht is opgehaald, per bron, met fouten.
  historie.json     blijvend per DOI: tijdschrift, groep en routes, om van besluiten te leren.
  verwijzingen.json (zondag) welke site-publicaties elkaar citeren, en waarop richtlijnen steunen.

Kaarten worden op inhoud gekoppeld (TF-IDF over titel, trefwoorden, kernboodschap en
abstracts van de kaart, pipeline/tekst.py). Items die sterk lijken op een publicatie
die al op de site staat krijgen lijkt_op (zelfde cohort, update of dubbele publicatie).

Gebruik: python3 pipeline/ophalen.py [--alles] [--inhalen DAGEN]
  --alles          ook de wekelijkse onderdelen
  --inhalen DAGEN  eenmalig een langere periode ophalen (bijvoorbeeld 365 na een
                   nieuwe bron of een lange storing); items blijven dan tot beoordeeld
"""
import gzip, hashlib, html, json, os, re, sys, time, urllib.parse, urllib.request, urllib.error
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from datetime import date, datetime, timedelta, timezone

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from sneeuwbal import TERMEN, ONCO, OPZET, lees, norm_doi, kort  # noqa: E402
import tekst  # noqa: E402
from trialkoppeling import kaarten_voor  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BRON = os.path.join(ROOT, 'data', 'bronnen')
UA = 'interventieoncologie.nl ophalen (https://github.com/IntOnc/interventieoncologie)'
VANDAAG = date.today()
INHALEN = None  # --inhalen DAGEN: eenmalig een langere periode ophalen
VERSLAG = {'datum': VANDAAG.isoformat(), 'bronnen': {}, 'fouten': []}
RICHTLIJN = re.compile(r'\b(guideline|consensus|standards? of practice|recommendation|position (paper|statement)|'
                       r'expert panel|delphi|practice parameter)', re.I)


# ---------- netwerk ----------
def haal(url, soort='json', pogingen=4, timeout=45, kop=None):
    for i in range(pogingen):
        try:
            h = {'User-Agent': UA, 'Accept-Encoding': 'gzip'}
            h.update(kop or {})
            req = urllib.request.Request(url, headers=h)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
                if r.headers.get('Content-Encoding') == 'gzip':
                    data = gzip.decompress(data)
                if soort == 'json':
                    return json.loads(data)
                if soort == 'tekst':
                    return data.decode('utf-8', 'replace')
                return data
        except urllib.error.HTTPError as e:
            if e.code in (400, 404, 410):
                if e.code == 400:
                    try:
                        body = e.read()[:200].decode('utf-8', 'replace')
                    except Exception:
                        body = ''
                    fout(f'400 bij {url[:120]}: {body}')
                return None
            time.sleep(4 * (i + 1) + (20 if e.code == 429 else 0))
        except Exception:
            time.sleep(4 * (i + 1))
    fout(f'niet gelukt: {url[:160]}')
    return None


def fout(t):
    print('  !', t)
    if len(VERSLAG['fouten']) < 50:
        VERSLAG['fouten'].append(t)


def schrijf(naam, obj, compact=False):
    os.makedirs(BRON, exist_ok=True)
    with open(os.path.join(BRON, naam), 'w', encoding='utf-8') as f:
        if compact:
            json.dump(obj, f, ensure_ascii=False, separators=(',', ':'))
        else:
            json.dump(obj, f, ensure_ascii=False, indent=1)


def schoon(t):
    t = html.unescape(re.sub(r'<[^>]+>', ' ', t or ''))
    return re.sub(r'\s+', ' ', t).strip()


def abstract_uit_index(inv):
    if not inv:
        return ''
    pos = {}
    for w, ps in inv.items():
        for p in ps:
            pos[p] = w
    return ' '.join(pos[i] for i in sorted(pos))


# ---------- site ----------
def site_inventaris(content):
    """URL's, DOI's en NCT's die al op de site staan."""
    dois, urls, ncts = set(), [], defaultdict(set)
    for kid, kaart in content.get('cards', {}).items():
        for lijst_ in ('core', 'latest', 'ongoing', 'guides'):
            for rij in kaart.get('nl', {}).get(lijst_, []):
                url = rij[2] if len(rij) > 2 else ''
                if url:
                    urls.append((kid, lijst_, rij[0], url))
                m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url or '')
                if m:
                    dois.add(m.group(1).lower().rstrip('/.'))
                if lijst_ == 'ongoing':
                    for n in re.findall(r'NCT\d{8}', ' '.join(str(x) for x in rij[:4])):
                        ncts[n].add(kid)
    return dois, urls, ncts


def kaart_hints(content):
    """Per kaart de zoekwoorden uit de index, om nieuwe publicaties aan kaarten te koppelen."""
    hints = {}
    for x in content.get('index', []):
        woorden = set()
        for taal in ('nl', 'en'):
            woorden |= {w for w in re.findall(r'[a-z0-9-]+', (x.get('kw') or {}).get(taal, '').lower()) if len(w) >= 4}
        hints[x['id']] = woorden
    return hints


def raad_kaarten(tekst, hints):
    """Woorden die op weinig kaarten voorkomen (schildklier, desmoid) wegen zwaarder dan algemene (ablatie)."""
    if '_df' not in hints:
        df = Counter(w for ws in hints.values() for w in ws)
        hints['_df'] = df
    df = hints['_df']
    woorden = set(re.findall(r'[a-z0-9-]+', tekst.lower()))
    score = sorted(((sum(1 / df[w] for w in woorden & ws), k) for k, ws in hints.items() if k != '_df'), reverse=True)
    if not score or score[0][0] < 0.4:
        return []
    return [k for s, k in score[:3] if s >= max(0.4, score[0][0] * 0.6)]


def opzet_score(t):
    return sum(p for rx, p in OPZET if rx.search(t or ''))


# ---------- 1. nieuwe publicaties ----------
def crossref_nieuw(issns, sinds):
    uit = []
    for i in range(0, len(issns), 20):
        blok = issns[i:i + 20]
        f = ','.join([f'from-created-date:{sinds}'] + [f'issn:{x}' for x in blok])
        cursor = '*'
        for _ in range(60 if INHALEN else 10):
            url = ('https://api.crossref.org/works?filter=' + urllib.parse.quote(f, safe=':,-')
                   + '&rows=500&cursor=' + urllib.parse.quote(cursor)
                   + '&select=DOI,title,container-title,ISSN,created,published,abstract,author,type')
            r = haal(url)
            if not r:
                break
            items = r.get('message', {}).get('items', [])
            uit += items
            cursor = r.get('message', {}).get('next-cursor')
            if not items or not cursor:
                break
            time.sleep(1)
        time.sleep(1)
    return uit


def feeds_nieuw():
    """RSS/Atom-feeds uit pipeline/feeds.json. Geeft items met titel, doi (indien te vinden), abstract, link, datum."""
    cfg = lees(os.path.join(ROOT, 'pipeline', 'feeds.json'), {'feeds': []}).get('feeds', [])
    uit, per_feed = [], {}
    for fe in cfg:
        data = haal(fe['url'], soort='bytes', pogingen=2, timeout=30, kop={'Accept': 'application/rss+xml, application/atom+xml, application/xml, text/xml'})
        n = 0
        if data:
            try:
                root = ET.fromstring(data)
            except ET.ParseError:
                fout(f"feed niet leesbaar: {fe['naam']}")
                root = None
            if root is not None:
                for el in root.iter():
                    tag = el.tag.rsplit('}', 1)[-1]
                    if tag not in ('item', 'entry'):
                        continue
                    velden = {}
                    for k in el:
                        kn = k.tag.rsplit('}', 1)[-1].lower()
                        waarde = (k.text or '').strip() or k.attrib.get('href', '')
                        if kn == 'link' and k.attrib.get('href'):
                            waarde = k.attrib['href']
                        velden.setdefault(kn, waarde)
                    titel = schoon(velden.get('title'))
                    if not titel:
                        continue
                    link = velden.get('link') or velden.get('guid') or ''
                    blob = ' '.join([velden.get('doi', ''), velden.get('identifier', ''), link, velden.get('guid', '')])
                    m = re.search(r'(10\.\d{4,9}/[^\s"<>?#&]+)', urllib.parse.unquote(blob))
                    doi = norm_doi(m.group(1).rstrip('.')) if m else None
                    ab = schoon(velden.get('encoded') or velden.get('description') or velden.get('summary') or velden.get('content') or '')
                    if 'Author(s):' in ab or ab.startswith('Publication date'):  # ScienceDirect: kop met datum/bron/auteurs
                        rest = ab.split('Author(s):', 1)[-1]
                        m2 = re.search(r'\b(Purpose|Background|Objectives?|Introduction|Abstract|Aims?|Methods|Rationale)\b', rest)
                        ab = rest[m2.start():] if m2 else ''
                    datum = velden.get('date') or velden.get('pubdate') or velden.get('published') or velden.get('updated') or ''
                    uit.append({'titel': titel, 'doi': doi, 'abstract': ab if len(ab) > 150 else '', 'link': link,
                                'datum': datum[:25], 'issn': fe.get('issn'), 'tijdschrift': fe['naam'].split(' (')[0]})
                    n += 1
        per_feed[fe['naam']] = n
        time.sleep(0.5)
    VERSLAG['bronnen']['feeds_per_blad'] = per_feed
    return uit


def pubmed_nieuw(term, dagen):
    r = haal('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi?db=pubmed&retmode=json&retmax=' + ('9000' if INHALEN else '1000') + ''
             f'&datetype=edat&reldate={dagen}&term=' + urllib.parse.quote(term))
    ids = (r or {}).get('esearchresult', {}).get('idlist', [])
    return pubmed_details(ids)


def pubmed_details(ids):
    uit = {}
    for i in range(0, len(ids), 150):
        x = haal('https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pubmed&retmode=xml&id='
                 + ','.join(ids[i:i + 150]), soort='bytes', timeout=90)
        time.sleep(0.5)
        if not x:
            continue
        try:
            root = ET.fromstring(x)
        except ET.ParseError:
            fout('PubMed-XML onleesbaar')
            continue
        for art in root.iter('PubmedArticle'):
            pmid = art.findtext('.//MedlineCitation/PMID') or ''
            a = art.find('.//Article')
            if a is None:
                continue
            titel = schoon(''.join(a.find('ArticleTitle').itertext()) if a.find('ArticleTitle') is not None else '')
            delen = []
            for t in a.findall('.//Abstract/AbstractText'):
                lab = t.get('Label')
                delen.append((lab + ': ' if lab else '') + schoon(''.join(t.itertext())))
            doi = ''
            for aid in art.findall('.//PubmedData/ArticleIdList/ArticleId'):
                if aid.get('IdType') == 'doi':
                    doi = (aid.text or '').lower().strip()
            typen = [t.text for t in a.findall('.//PublicationTypeList/PublicationType') if t.text]
            jr = a.findtext('.//Journal/JournalIssue/PubDate/Year') or (a.findtext('.//Journal/JournalIssue/PubDate/MedlineDate') or '')[:4]
            auteurs = []
            for au in a.findall('.//AuthorList/Author'):
                n = ' '.join(x for x in (au.findtext('LastName'), au.findtext('Initials')) if x)
                if n:
                    auteurs.append(n)
            uit[pmid] = {'pmid': pmid, 'doi': doi or None, 'titel': titel, 'abstract': ' '.join(delen),
                         'tijdschrift': a.findtext('.//Journal/ISOAbbreviation') or a.findtext('.//Journal/Title'),
                         'issn': a.findtext('.//Journal/ISSN'), 'jaar': jr, 'pubmed_typen': typen, 'auteurs': auteurs}
    return uit


def openalex_per_doi(dois, extra_select=''):
    sel = ('id,doi,title,type,publication_date,publication_year,primary_location,abstract_inverted_index,ids,'
           'cited_by_count,is_retracted,authorships,referenced_works' + extra_select)
    uit = {}
    dois = [d for d in dois if d]
    for i in range(0, len(dois), 50):
        f = 'doi:' + '|'.join(dois[i:i + 50])
        r = haal('https://api.openalex.org/works?per_page=50&select=' + sel + '&filter=' + urllib.parse.quote(f, safe=':|/.-_()'))
        for w in (r or {}).get('results', []):
            uit[norm_doi(w.get('doi'))] = w
        time.sleep(0.15)
    return uit


def openalex_volg(veld, ids, sinds):
    uit = []
    for i in range(0, len(ids), 40):
        f = f'{veld}:' + '|'.join(ids[i:i + 40]) + f',from_publication_date:{sinds}'
        cursor = '*'
        for _ in range(40 if INHALEN else 5):
            r = haal('https://api.openalex.org/works?per_page=200&cursor=' + cursor + '&filter=' + urllib.parse.quote(f, safe=':|,-')
                     + '&select=id,doi,title,type,publication_date,primary_location,ids,authorships')
            if not r:
                break
            uit += r.get('results', [])
            cursor = (r.get('meta') or {}).get('next_cursor')
            if not cursor:
                break
            time.sleep(0.15)
    return uit


def nieuwe_publicaties(content, gezien, bronnen, personen, instituten, hints, site_dois, slim):
    pad = os.path.join(BRON, 'nieuw.json')
    oud = lees(pad, {'items': []})
    gezien_doi = {norm_doi(g.get('doi')) for g in gezien if g.get('doi')}
    gezien_titel = {re.sub(r'\W+', '', (g.get('titel') or '').lower())[:80] for g in gezien if g.get('titel')}
    items = {}
    for it in oud.get('items', []):  # bewaren tot beoordeeld of verlopen
        sleutel = it.get('doi') or ('pmid:' + str(it.get('pmid')))
        if it.get('doi') in gezien_doi or it.get('doi') in site_dois:
            continue
        if it.get('eerst_gezien', '9999') < (VANDAAG - timedelta(days=60)).isoformat() and not it.get('inhaal'):
            continue
        items[sleutel] = it

    groep = {}
    for g in ('groep_a', 'groep_b', 'mega'):
        for t in bronnen.get(g, []):
            groep[t['issn']] = g

    def kandidaat(doi, pmid, titel, abstract, tijdschrift, issn, datum, route, extra=None):
        doi = norm_doi(doi) or None
        titel = schoon(titel)
        if not titel or (doi and (doi in site_dois or doi in gezien_doi)):
            return
        if re.sub(r'\W+', '', titel.lower())[:80] in gezien_titel:
            return
        if re.search(r'^(erratum|correction|corrigendum|reply|response to|comment on|retraction)', titel, re.I):
            return
        g = groep.get(issn or '', 'pubmed' if route == 'pubmed' else 'overig')
        tekst = titel + ' ' + (abstract or '')
        if g == 'groep_a':
            if not ONCO.search(tekst):
                return
        elif route in ('pubmed', 'auteur', 'instituut'):
            if not (TERMEN.search(tekst) and ONCO.search(tekst)):
                return
        else:  # groep B en mega: interventieterm in de titel
            if not (TERMEN.search(titel) and ONCO.search(tekst)):
                return
        sleutel = doi or (('pmid:' + str(pmid)) if pmid else 'titel:' + re.sub(r'\W+', '', titel.lower())[:80])
        it = items.get(sleutel)
        if not it:
            it = items[sleutel] = {'doi': doi, 'pmid': pmid or None, 'titel': titel, 'tijdschrift': tijdschrift,
                                   'issn': issn, 'groep': g, 'datum': datum, 'eerst_gezien': VANDAAG.isoformat(),
                                   'routes': [], 'abstract': abstract or '', 'inhaal': bool(INHALEN)}
        if route not in it['routes']:
            it['routes'].append(route)
        for k, v in (extra or {}).items():
            if v and not it.get(k):
                it[k] = v
        if abstract and len(abstract) > len(it.get('abstract') or ''):
            it['abstract'] = abstract
        if pmid and not it.get('pmid'):
            it['pmid'] = pmid

    # Crossref per tijdschrift: alles wat sinds 10 dagen geindexeerd is (overlap vangt late indexering)
    sinds = (VANDAAG - timedelta(days=INHALEN or 10)).isoformat()
    issns = list(groep)
    cr = crossref_nieuw(issns, sinds)
    VERSLAG['bronnen']['crossref'] = len(cr)
    for w in cr:
        issn = next((x for x in w.get('ISSN', []) if x in groep), (w.get('ISSN') or [None])[0])
        d = (w.get('published') or w.get('created') or {}).get('date-parts', [[None]])[0]
        datum = '-'.join(f'{x:02d}' if i else str(x) for i, x in enumerate(d) if x) if d and d[0] else None
        kandidaat(w.get('DOI'), None, (w.get('title') or [''])[0], schoon(w.get('abstract')),
                  (w.get('container-title') or [''])[0], issn, datum, 'tijdschrift')

    # Nieuwsfeeds van de belangrijkste bladen: online first, vaak met abstract (vult ook ontbrekende abstracts aan)
    fd = feeds_nieuw()
    VERSLAG['bronnen']['feeds'] = len(fd)
    op_titel = {re.sub(r'\W+', '', (v.get('titel') or '').lower())[:80]: v for v in items.values()}
    for f in fd:
        bestaand = op_titel.get(re.sub(r'\W+', '', f['titel'].lower())[:80])
        if bestaand and not f['doi']:
            if f['abstract'] and len(f['abstract']) > len(bestaand.get('abstract') or ''):
                bestaand['abstract'] = f['abstract']
            if 'feed' not in bestaand.setdefault('routes', []):
                bestaand['routes'].append('feed')
            continue
        kandidaat(f['doi'], None, f['titel'], f['abstract'], f['tijdschrift'], f['issn'], f['datum'], 'feed',
                  {'link': f['link']})

    # PubMed op onderwerp: vangt ook bladen buiten de lijst
    pm = pubmed_nieuw(bronnen['pubmed_zoekvraag'], INHALEN or 10)
    VERSLAG['bronnen']['pubmed'] = len(pm)
    for p in pm.values():
        kandidaat(p['doi'], p['pmid'], p['titel'], p['abstract'], p['tijdschrift'], p['issn'], p['jaar'], 'pubmed',
                  {'pubmed_typen': p['pubmed_typen'], 'auteurs': p['auteurs'][:3] + p['auteurs'][-1:]})

    # gevolgde auteurs en instituten (OpenAlex, laatste 45 dagen)
    sinds45 = (VANDAAG - timedelta(days=max(45, INHALEN or 0))).isoformat()
    minp = bronnen.get('volg_auteurs_min_pubs', 3)
    volg_a = sorted({pid for pid, p in personen.items() if len(p.get('publicaties', [])) >= minp and not p.get('groep')}
                    | set(bronnen.get('volg_auteurs_extra', [])))
    land, mini = bronnen.get('volg_instituten_land', 'NL'), bronnen.get('volg_instituten_min_pubs', 2)
    volg_i = sorted({iid for iid, v in instituten.items() if v.get('land') == land and len(v.get('publicaties', [])) >= mini}
                    | set(bronnen.get('volg_instituten_extra', [])))
    VERSLAG['bronnen']['volg_auteurs'] = len(volg_a)
    VERSLAG['bronnen']['volg_instituten'] = len(volg_i)
    for veld, ids, route in (('authorships.author.id', volg_a, 'auteur'), ('authorships.institutions.lineage', volg_i, 'instituut')):
        for w in openalex_volg(veld, ids, sinds45):
            src = (w.get('primary_location') or {}).get('source') or {}
            kandidaat(w.get('doi'), (w.get('ids') or {}).get('pmid', '').rsplit('/', 1)[-1] or None, w.get('title'), '',
                      src.get('display_name'), src.get('issn_l'), w.get('publication_date'), route)

    # verrijken via OpenAlex: abstract, type, PMID, citaties, teruggetrokken
    zonder = [it['doi'] for it in items.values() if it.get('doi') and not it.get('openalex')]
    oa = openalex_per_doi(zonder)
    for it in items.values():
        w = oa.get(it.get('doi') or '')
        if not w:
            continue
        it['openalex'] = kort(w.get('id'))
        it['type'] = w.get('type')
        it['datum'] = w.get('publication_date') or it.get('datum')
        it['citaties'] = w.get('cited_by_count')
        if w.get('is_retracted'):
            it['teruggetrokken'] = True
        pm_id = ((w.get('ids') or {}).get('pmid') or '').rsplit('/', 1)[-1]
        if pm_id and not it.get('pmid'):
            it['pmid'] = pm_id
        ab = abstract_uit_index(w.get('abstract_inverted_index'))
        if len(ab) > len(it.get('abstract') or ''):
            it['abstract'] = ab
        if not it.get('auteurs'):
            n = [a.get('author', {}).get('display_name') for a in w.get('authorships', [])]
            it['auteurs'] = [x for x in n[:3] + n[-1:] if x]
        landen = sorted({c for a in w.get('authorships', []) for c in (a.get('countries') or [])})
        if landen:
            it['landen'] = landen
    # abstracts die nog ontbreken via PubMed
    mist = [it['pmid'] for it in items.values() if it.get('pmid') and len(it.get('abstract') or '') < 200]
    for p in pubmed_details(mist).values():
        for it in items.values():
            if it.get('pmid') == p['pmid'] and len(p['abstract']) > len(it.get('abstract') or ''):
                it['abstract'] = p['abstract']

    # site-publicaties die een item citeert (OpenAlex referenced_works)
    for it in items.values():
        w = oa.get(it.get('doi') or '')
        if w:
            refs = {kort(x) for x in w.get('referenced_works') or []}
            it['citeert_site'] = sorted({slim['w_naar'][r] for r in refs if r in slim['w_naar']})
    leer = slim['leer']
    for it in items.values():
        t = it['titel'] + ' ' + it['titel'] + ' ' + (it.get('abstract') or '')
        best = slim['kaarten'].beste(t, top=3)
        it['kaarten'] = [k for sc, k in best if sc >= max(0.06, best[0][0] * 0.6)] if best else []
        it['kaart_scores'] = {k: sc for sc, k in best}
        if not it['kaarten'] and it.get('citeert_site'):
            it['kaarten'] = sorted({k for c in it['citeert_site'] for k in slim['pub_kaarten'].get(c, [])})[:3]
        lijkt = slim['pubs'].beste(t, top=1)
        if lijkt and lijkt[0][0] >= 0.45:
            it['lijkt_op'] = {'publicatie': lijkt[0][1], 'gelijkenis': lijkt[0][0]}
        else:
            it.pop('lijkt_op', None)
        it['opzet'] = opzet_score(t)
        it['richtlijn'] = bool(RICHTLIJN.search(it['titel']))
        # leren: tijdschriften met minstens 15 besluiten wegen mee naar hun opname-aandeel
        lt = (leer.get('tijdschrift') or {}).get(it.get('issn') or '')
        leerpunten = 0
        if lt and lt.get('beoordeeld', 0) >= 15:
            leerpunten = round(6 * (lt['aandeel'] - 0.2), 1)
        it['score'] = round(it['opzet'] + 2 * len(it['routes']) + (3 if it['groep'] == 'groep_a' else 0)
                            + (2 if it['kaarten'] else 0) + (2 if it['richtlijn'] else 0)
                            + 2 * min(len(it.get('citeert_site') or []), 5) + leerpunten
                            - (5 if it['groep'] == 'mega' else 0), 1)
        if len(it.get('abstract') or '') > 4000:
            it['abstract'] = it['abstract'][:4000] + ' …'
    # historie: blijvend per DOI waar een item vandaan kwam, om later van besluiten te leren
    hpad = os.path.join(BRON, 'historie.json')
    hist = lees(hpad, {})
    for it in items.values():
        if it.get('doi'):
            h = hist.setdefault(it['doi'], {'eerst': it['eerst_gezien']})
            h.update({'issn': it.get('issn'), 'tijdschrift': it.get('tijdschrift'), 'groep': it.get('groep'),
                      'routes': sorted(set(h.get('routes', [])) | set(it['routes']))})
    schrijf('historie.json', hist, compact=True)
    lijst_ = sorted(items.values(), key=lambda x: (-x['score'], x.get('eerst_gezien', '')))
    nieuw_vandaag = sum(1 for x in lijst_ if x['eerst_gezien'] == VANDAAG.isoformat())
    VERSLAG['bronnen']['nieuw_vandaag'] = nieuw_vandaag
    VERSLAG['bronnen']['nieuw_open'] = len(lijst_)
    schrijf('nieuw.json', {'bijgewerkt': VANDAAG.isoformat(),
                           'uitleg': 'Nog niet beoordeelde publicaties, hoogste score eerst. Leg elk besluit vast in pipeline/gezien.json; dan verdwijnt het item hier vanzelf.',
                           'items': lijst_})


# ---------- 2. trials ----------
def trials(content, verwacht, site_ncts):
    pad = os.path.join(BRON, 'trials.json')
    oud = {t['nct']: t for t in lees(pad, {'trials': []}).get('trials', [])}
    ncts = dict(site_ncts)
    for v in (verwacht if isinstance(verwacht, list) else verwacht.get('items', [])):
        for n in re.findall(r'NCT\d{8}', json.dumps(v)):
            ncts.setdefault(n, set()).add((v.get('kaart') if isinstance(v, dict) else None) or 'verwacht')
    # Belangrijke trials van de radar (gerandomiseerd of met NL-centrum, bij een behandelpagina, resultaten nabij of
    # binnen): ook bewaken op statuswijziging, geposte resultaten en publicaties die het NCT-nummer noemen.
    for rt in lees(os.path.join(ROOT, 'data', 'radar.json'), {'trials': []}).get('trials', []):
        if rt.get('kaarten') and (rt.get('gerandomiseerd') or rt.get('nl_centra')) and rt.get('baan') in ('resultaten', 'loopt'):
            for k in rt['kaarten'][:2]:
                ncts.setdefault(rt['nct'], set()).add('radar:' + k)
    lijst_ = sorted(ncts)
    uit = []
    for i in range(0, len(lijst_), 100):
        r = haal('https://clinicaltrials.gov/api/v2/studies?format=json&pageSize=100&filter.ids=' + ','.join(lijst_[i:i + 100]),
                 kop={'Accept': 'application/json'})
        for s in (r or {}).get('studies', []):
            ps = s.get('protocolSection', {})
            st = ps.get('statusModule', {})
            nct = ps.get('identificationModule', {}).get('nctId')
            if not nct:
                continue
            t = {'nct': nct, 'kaarten': sorted(x for x in ncts.get(nct, []) if x),
                 'titel': ps.get('identificationModule', {}).get('briefTitle'),
                 'acroniem': ps.get('identificationModule', {}).get('acronym'),
                 'status': st.get('overallStatus'),
                 'primair_klaar': (st.get('primaryCompletionDateStruct') or {}).get('date'),
                 'klaar': (st.get('completionDateStruct') or {}).get('date'),
                 'laatste_update': (st.get('lastUpdatePostDateStruct') or {}).get('date'),
                 'resultaten_gepost': bool(s.get('hasResults')),
                 'inclusie': (ps.get('designModule', {}).get('enrollmentInfo') or {}).get('count'),
                 'fase': ps.get('designModule', {}).get('phases')}
            o = oud.get(nct) or {}
            wijz = [f'{k}: {o.get(k)} -> {t[k]}' for k in ('status', 'primair_klaar', 'klaar', 'resultaten_gepost')
                    if o and o.get(k) != t[k]]
            t['publicaties'] = o.get('publicaties', [])
            t['wijzigingen'] = (wijz and [{'datum': VANDAAG.isoformat(), 'wat': wijz}] or []) + o.get('wijzigingen', [])[:5]
            t['gewijzigd_sinds_vorige'] = bool(wijz)
            uit.append(t)
        time.sleep(0.5)
    # publicaties die het NCT-nummer noemen (OpenAlex), nieuw ten opzichte van vorige keer
    for t in uit:
        r = haal('https://api.openalex.org/works?per_page=10&search=' + t['nct']
                 + '&select=id,doi,title,publication_date,type&sort=publication_date:desc')
        bekend = {p.get('doi') for p in t['publicaties']}
        for w in (r or {}).get('results', []):
            if w.get('type') in ('erratum', 'paratext', 'peer-review'):
                continue
            d = norm_doi(w.get('doi'))
            if d and d not in bekend:
                t['publicaties'].insert(0, {'doi': d, 'titel': w.get('title'), 'datum': w.get('publication_date'),
                                            'gevonden': VANDAAG.isoformat()})
        t['publicaties'] = t['publicaties'][:10]
        t['nieuwe_publicatie'] = any(p.get('gevonden') == VANDAAG.isoformat() for p in t['publicaties'])
        time.sleep(0.15)
    gevonden = {t['nct'] for t in uit}
    for n in lijst_:
        if n not in gevonden:
            fout(f'{n} niet gevonden op ClinicalTrials.gov')
    VERSLAG['bronnen']['trials'] = len(uit)
    VERSLAG['bronnen']['trials_gewijzigd'] = sum(t['gewijzigd_sinds_vorige'] for t in uit)
    VERSLAG['bronnen']['trials_nieuwe_publicatie'] = sum(t['nieuwe_publicatie'] for t in uit)
    schrijf('trials.json', {'bijgewerkt': VANDAAG.isoformat(), 'trials': uit})


# ---------- 3. abstracts ----------
def abstracts(site_urls, extra_dois):
    pad = os.path.join(BRON, 'abstracts.json')
    oud = lees(pad, {})
    dois = set(extra_dois)
    pmids = set()
    for _, l, _, url in site_urls:
        if l == 'guides':
            continue
        m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url)
        if m:
            dois.add(m.group(1).lower().rstrip('/.'))
        m = re.search(r'pubmed\.ncbi\.nlm\.nih\.gov/(\d+)', url)
        if m:
            pmids.add(m.group(1))
    nodig = sorted(d for d in dois if d not in oud)
    oa = openalex_per_doi(nodig)
    for d, w in oa.items():
        ab = abstract_uit_index(w.get('abstract_inverted_index'))
        oud[d] = {'titel': w.get('title'), 'abstract': ab, 'bron': 'openalex' if ab else '',
                  'pmid': ((w.get('ids') or {}).get('pmid') or '').rsplit('/', 1)[-1] or None}
    mist = {v['pmid']: k for k, v in oud.items() if v.get('pmid') and len(v.get('abstract') or '') < 200}
    mist.update({p: 'pmid:' + p for p in pmids if 'pmid:' + p not in oud})
    for p in pubmed_details(sorted(mist)).values():
        k = mist.get(p['pmid'])
        if not k:
            continue
        oud.setdefault(k, {'titel': p['titel'], 'pmid': p['pmid']})
        if len(p['abstract']) > len(oud[k].get('abstract') or ''):
            oud[k]['abstract'] = p['abstract']
            oud[k]['bron'] = 'pubmed'
    VERSLAG['bronnen']['abstracts'] = sum(1 for v in oud.values() if v.get('abstract'))
    VERSLAG['bronnen']['abstracts_zonder'] = sum(1 for v in oud.values() if not v.get('abstract'))
    schrijf('abstracts.json', oud, compact=True)


# ---------- 4. richtlijnen (wekelijks) ----------
def richtlijnen(site_urls):
    pad = os.path.join(BRON, 'richtlijnen.json')
    oud = {r['url']: r for r in lees(pad, {'links': []}).get('links', [])}
    uit = []
    gezien = set()
    for kid, l, titel, url in site_urls:
        if l != 'guides' or url in gezien:
            continue
        gezien.add(url)
        r = {'url': url, 'kaarten': [], 'titel_site': titel}
        tekst = haal(url, soort='tekst', pogingen=2, timeout=30, kop={'Accept': 'text/html,application/pdf'})
        o = oud.get(url, {})
        if tekst is None:
            r.update({'bereikbaar': False, 'paginatitel': o.get('paginatitel'), 'hash': o.get('hash'), 'jaren': o.get('jaren')})
        else:
            pt = re.search(r'<title[^>]*>(.*?)</title>', tekst, re.I | re.S)
            body = schoon(re.sub(r'<(script|style|nav|footer|header)[^>]*>.*?</\1>', ' ', tekst, flags=re.I | re.S))
            jaren = sorted({int(j) for j in re.findall(r'\b(20[0-3]\d)\b', body[:20000])})
            versie = re.findall(r'(?:version|versie|update[d]?)\s*[:.]?\s*(\d{1,2}(?:\.\d+)?|20\d\d)', body[:20000], re.I)
            r.update({'bereikbaar': True, 'paginatitel': schoon(pt.group(1))[:200] if pt else None,
                      'hash': hashlib.sha1(body[:20000].encode()).hexdigest()[:12],
                      'jaren': jaren[-5:], 'versies': sorted(set(versie))[-5:]})
        r['gewijzigd'] = bool(o) and tekst is not None and (
            o.get('paginatitel') != r.get('paginatitel') or (max(r.get('jaren') or [0]) > max(o.get('jaren') or [0])))
        r['hash_anders'] = bool(o) and o.get('hash') != r.get('hash')
        r['gecontroleerd'] = VANDAAG.isoformat()
        uit.append(r)
        time.sleep(0.3)
    for r in uit:
        r['kaarten'] = sorted({kid for kid, l, _, url in site_urls if url == r['url']})
    VERSLAG['bronnen']['richtlijnen'] = len(uit)
    VERSLAG['bronnen']['richtlijnen_gewijzigd'] = sum(r['gewijzigd'] for r in uit)
    schrijf('richtlijnen.json', {'bijgewerkt': VANDAAG.isoformat(),
                                 'uitleg': "gewijzigd: paginatitel anders of een nieuwer jaartal op de pagina. hash_anders alleen is meestal ruis (dynamische pagina's).",
                                 'links': uit})


# ---------- 5. integriteit en links (wekelijks) ----------
def integriteit(site_dois, site_urls=()):
    oa = openalex_per_doi(sorted(site_dois))
    # citatienetwerk binnen de site, en waarop richtlijnen met een DOI steunen
    site_w = {kort(w.get('id')) for w in oa.values()}
    verw = {'site': {}, 'richtlijnen': {}}
    for d, w in oa.items():
        refs = [kort(x) for x in w.get('referenced_works') or []]
        verw['site'][kort(w.get('id'))] = sorted(set(refs) & site_w)
    gl = {u for _, l, _, u in site_urls if l == 'guides'}
    gdois = {doi: u for u in gl for doi in [norm_doi((re.search(r'(10\.\d{4,9}/[^\s?#"]+)', u) or [None])[0] or '')] if doi}
    for d, w in openalex_per_doi(sorted(gdois)).items():
        verw['richtlijnen'][gdois.get(d, d)] = sorted({kort(x) for x in w.get('referenced_works') or []} & site_w)
    schrijf('verwijzingen.json', verw, compact=True)
    terug = [{'doi': d, 'titel': w.get('title')} for d, w in oa.items() if w.get('is_retracted')]
    VERSLAG['bronnen']['teruggetrokken'] = len(terug)
    # klopt de titel op de site bij de bron? (vangt verwisselde of verzonnen verwijzingen)
    import difflib
    nt = lambda t: re.sub(r'[^a-z0-9 ]', '', re.sub(r'<[^>]+>', '', (t or '').lower())).strip()
    afwijkend, onvindbaar = [], []
    for kid, l, titel, url in site_urls:
        if l not in ('core', 'latest'):
            continue
        m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url)
        d = norm_doi(m.group(1)) if m else None
        if d and d in oa:
            r_ = difflib.SequenceMatcher(None, nt(titel), nt(oa[d].get('title'))).ratio()
            if r_ < 0.6:
                afwijkend.append({'kaart': kid, 'url': url, 'titel_site': titel, 'titel_bron': oa[d].get('title'), 'gelijkenis': round(r_, 2)})
        elif not d and 'clinicaltrials.gov' not in url:
            r = haal('https://api.crossref.org/works?rows=3&select=DOI,title&query.bibliographic=' + urllib.parse.quote(re.sub(r'<[^>]+>', '', titel)[:250]))
            time.sleep(0.3)
            best = max([difflib.SequenceMatcher(None, nt(titel), nt((w.get('title') or [''])[0])).ratio()
                        for w in (r or {}).get('message', {}).get('items', [])] or [0])
            if best < 0.8:
                onvindbaar.append({'kaart': kid, 'url': url, 'titel_site': titel, 'beste_gelijkenis': round(best, 2)})
    VERSLAG['bronnen']['titel_afwijkend'] = len(afwijkend)
    VERSLAG['bronnen']['titel_onvindbaar'] = len(onvindbaar)
    schrijf('integriteit.json', {'bijgewerkt': VANDAAG.isoformat(), 'gecontroleerd': len(oa),
                                 'niet_in_openalex': sorted(set(site_dois) - set(oa))[:200], 'teruggetrokken': terug,
                                 'titel_afwijkend': afwijkend, 'titel_onvindbaar': onvindbaar})


def links(site_urls):
    pad = os.path.join(BRON, 'links.json')
    oud = {r['url']: r for r in lees(pad, {'kapot': []}).get('kapot', [])}
    kapot, gezien = [], set()
    for kid, l, titel, url in site_urls:
        if url in gezien or not url.startswith('http'):
            continue
        gezien.add(url)
        code = None
        try:
            req = urllib.request.Request(url, method='GET', headers={'User-Agent': 'Mozilla/5.0 (linkcontrole interventieoncologie.nl)'})
            with urllib.request.urlopen(req, timeout=25) as r:
                code = r.status
        except urllib.error.HTTPError as e:
            code = e.code
        except Exception:
            code = 0
        if code in (404, 410, 0):
            o = oud.get(url, {})
            kapot.append({'url': url, 'kaart': kid, 'lijst': l, 'titel': titel, 'code': code,
                          'sinds': o.get('sinds', VANDAAG.isoformat()), 'keer': o.get('keer', 0) + 1})
        time.sleep(0.2)
    VERSLAG['bronnen']['links_gecontroleerd'] = len(gezien)
    VERSLAG['bronnen']['links_kapot'] = len(kapot)
    schrijf('links.json', {'bijgewerkt': VANDAAG.isoformat(),
                           'uitleg': 'Alleen 404/410 of geen verbinding. Pas bij keer>=2 als echt kapot behandelen; 403 en 429 (botblokkades) worden niet gemeld.',
                           'kapot': kapot})


# ---------- 6. signalen voor de verkenning (zaterdag) ----------
SIGNAALTERMEN = ['interventional oncology', 'percutaneous ablation tumor', 'microwave ablation cancer', 'cryoablation tumor',
                 'irreversible electroporation cancer', 'histotripsy', 'transarterial chemoembolization',
                 'radioembolization', 'hepatic arterial infusion', 'vertebroplasty metastases',
                 'image-guided intratumoral', 'portal vein embolization', 'electrochemotherapy',
                 'locoregional therapy cancer', 'percutaneous palliative cancer']


def signalen(content, bronnen):
    sinds = (VANDAAG - timedelta(days=365)).isoformat()
    gevolgd = {t['issn'] for g in ('groep_a', 'groep_b', 'mega') for t in bronnen.get(g, [])}
    bladen, onderwerpen = Counter(), Counter()
    namen = {}
    for term in SIGNAALTERMEN:
        basis = ('https://api.openalex.org/works?search=' + urllib.parse.quote(term)
                 + f'&filter=from_publication_date:{sinds},type:article')
        for veld, teller in (('primary_location.source.id', bladen), ('topics.id', onderwerpen)):
            r = haal(basis + '&group_by=' + veld)
            for g in (r or {}).get('group_by', []):
                k = kort(g.get('key'))
                if k and k != 'unknown':
                    teller[k] += g.get('count', 0)
                    namen[k] = g.get('key_display_name')
            time.sleep(0.2)
    # ISSN en kenmerken van de bladen, om gevolgde bladen eruit te halen
    top = [k for k, _ in bladen.most_common(80)]
    info = {}
    for i in range(0, len(top), 50):
        r = haal('https://api.openalex.org/sources?per_page=50&select=id,display_name,issn_l,issn,is_in_doaj,type,works_count,host_organization_name'
                 '&filter=openalex_id:' + '|'.join(top[i:i + 50]))
        for x in (r or {}).get('results', []):
            info[kort(x['id'])] = x
    nieuwe_bladen = []
    for k in top:
        x = info.get(k, {})
        if not x or x.get('type') != 'journal' or set(x.get('issn') or []) & gevolgd or x.get('issn_l') in gevolgd:
            continue
        nieuwe_bladen.append({'openalex': k, 'naam': x.get('display_name'), 'issn_l': x.get('issn_l'),
                              'treffers_12m': bladen[k], 'doaj': x.get('is_in_doaj'), 'uitgever': x.get('host_organization_name'),
                              'artikelen_totaal': x.get('works_count')})
    nieuw = lees(os.path.join(BRON, 'nieuw.json'), {}).get('items', [])
    zonder = [{'titel': it['titel'], 'doi': it.get('doi'), 'tijdschrift': it.get('tijdschrift'), 'opzet': it.get('opzet')}
              for it in nieuw if not it.get('kaarten')][:60]
    VERSLAG['bronnen']['signalen_bladen'] = len(nieuwe_bladen)
    schrijf('signalen.json', {'bijgewerkt': VANDAAG.isoformat(), 'termen': SIGNAALTERMEN,
                              'uitleg': 'Treffers in OpenAlex over de afgelopen 12 maanden op brede IR-oncologietermen. '
                                        'tijdschriften: bladen buiten pipeline/bronnen.json, meeste treffers eerst. '
                                        'onderwerpen: OpenAlex-topics. zonder_kaart: open items in nieuw.json die bij geen kaart passen.',
                              'tijdschriften': nieuwe_bladen[:30],
                              'onderwerpen': [{'topic': k, 'naam': namen.get(k), 'treffers_12m': n} for k, n in onderwerpen.most_common(40)],
                              'zonder_kaart': zonder})


# ---------- 7. trial radar ----------
RADAR_INTR = ('ablation OR radiofrequency OR microwave OR cryoablation OR irreversible electroporation OR histotripsy OR '
              'embolization OR chemoembolization OR radioembolization OR selective internal radiation OR yttrium-90 OR '
              'holmium-166 OR TACE OR TARE OR hepatic arterial infusion OR vertebroplasty OR kyphoplasty OR cementoplasty OR '
              'electrochemotherapy OR percutaneous hepatic perfusion OR portal vein embolization OR neurolysis OR '
              'percutaneous OR image-guided OR interventional radiology')
RADAR_COND = 'cancer OR neoplasm OR carcinoma OR tumor OR metastases OR sarcoma OR malignant'
NL_INST = re.compile(r'Netherlands|Dutch|Antoni van Leeuwenhoek|NKI|Erasmus|Radboud|UMC|Leiden|Amsterdam|Utrecht|Groningen|'
                     r'Maastricht|Nijmegen|Rotterdam|Isala|Catharina|Rijnstate|Haga|Jeroen Bosch|Medisch Spectrum|St\.? Antonius|'
                     r'Zuyderland|OLVG|Meander|Amphia|Albert Schweitzer|Franciscus|Noordwest|Hollandse Proton|HOVON|BOOG|DCCG|DPCG|IKNL', re.I)


def radar(content, site_ncts, slim):
    statussen = 'NOT_YET_RECRUITING,RECRUITING,ENROLLING_BY_INVITATION,ACTIVE_NOT_RECRUITING,COMPLETED'
    basis = ('https://clinicaltrials.gov/api/v2/studies?format=json&pageSize=200&query.intr=' + urllib.parse.quote(RADAR_INTR)
             + '&query.cond=' + urllib.parse.quote(RADAR_COND) + '&filter.overallStatus=' + statussen
             + '&filter.advanced=' + urllib.parse.quote('AREA[StudyType]INTERVENTIONAL AND AREA[LastUpdatePostDate]RANGE[2021-01-01,MAX]'))
    studies, token = [], None
    for _ in range(40):
        r = haal(basis + ('&pageToken=' + token if token else ''), kop={'Accept': 'application/json'})
        if not r:
            break
        studies += r.get('studies', [])
        token = r.get('nextPageToken')
        if not token:
            break
        time.sleep(0.5)
    nu = VANDAAG.isoformat()
    over12 = (VANDAAG + timedelta(days=365)).isoformat()
    terug24 = (VANDAAG - timedelta(days=730)).isoformat()
    oud = {t['nct']: t for t in lees(os.path.join(ROOT, 'data', 'radar.json'), {'trials': []}).get('trials', [])}
    uit, detail = [], {}
    for st in studies:
        ps = st.get('protocolSection', {})
        idm, sm, dm = ps.get('identificationModule', {}), ps.get('statusModule', {}), ps.get('designModule', {})
        arms = ps.get('armsInterventionsModule', {})
        ivs = arms.get('interventions', [])
        iv_tekst = ' '.join((i.get('name') or '') + ' ' + (i.get('description') or '')[:300] for i in ivs)
        titel = idm.get('officialTitle') or idm.get('briefTitle') or ''
        if not TERMEN.search(iv_tekst + ' ' + idm.get('briefTitle', '')):
            continue
        status = sm.get('overallStatus')
        prim = (sm.get('primaryCompletionDateStruct') or {}).get('date') or ''
        if status == 'COMPLETED' and (not prim or prim < terug24):
            continue
        if status == 'NOT_YET_RECRUITING':
            baan = 'binnenkort'
        elif status in ('RECRUITING', 'ENROLLING_BY_INVITATION'):
            baan = 'open'
        elif status == 'COMPLETED' or prim <= over12:
            baan = 'resultaten'
        else:
            baan = 'loopt'
        locs = ps.get('contactsLocationsModule', {}).get('locations', [])
        landen = sorted({l.get('country') for l in locs if l.get('country')})
        nl = sorted({l.get('facility') for l in locs if l.get('country') == 'Netherlands' and l.get('facility')})
        spons = ps.get('sponsorCollaboratorsModule', {})
        lead = (spons.get('leadSponsor') or {}).get('name') or ''
        nl_lead = bool(nl or 'Netherlands' in landen) and bool(NL_INST.search(lead))
        conds = ps.get('conditionsModule', {}).get('conditions', [])
        tekst = titel + ' ' + ' '.join(conds) + ' ' + iv_tekst
        # koppeling op regels (techniek EN ziekte), TF-IDF alleen als volgorde bij gelijkspel
        arm_tekst = ' '.join((a.get('label') or '') + ' ' + (a.get('description') or '') for a in arms.get('armGroups', []))
        iv_vol = ' '.join((i.get('name') or '') + ' ' + (i.get('description') or '') for i in ivs) + ' ' + arm_tekst
        tfidf = dict((k, sc) for sc, k in slim['kaarten'].beste(tekst, top=60))
        kaarten = kaarten_voor(titel + ' ' + (idm.get('briefTitle') or ''), conds, iv_vol,
                               ' '.join(ps.get('conditionsModule', {}).get('keywords', [])),
                               geldig=set(c['id'] for c in content.get('index', [])), score=lambda k: tfidf.get(k, 0))
        ontwerp = dm.get('designInfo', {})
        nct = idm.get('nctId')
        laatste = (sm.get('lastUpdatePostDateStruct') or {}).get('date') or ''
        t = {'nct': nct, 'acroniem': idm.get('acronym'), 'titel': idm.get('briefTitle'), 'status': status, 'baan': baan,
             'fase': '/'.join(p.replace('PHASE', 'fase ').replace('EARLY_', 'vroeg ').replace('NA', 'n.v.t.') for p in (dm.get('phases') or [])),
             'gerandomiseerd': ontwerp.get('allocation') == 'RANDOMIZED', 'inclusie': (dm.get('enrollmentInfo') or {}).get('count'),
             'start': (sm.get('startDateStruct') or {}).get('date'), 'primair_klaar': prim, 'laatste_update': laatste,
             'verouderd': bool(laatste and laatste < (VANDAAG - timedelta(days=730)).isoformat()),
             'resultaten_gepost': bool(st.get('hasResults')), 'aandoeningen': conds[:4],
             'interventies': [i.get('name') for i in ivs][:5], 'sponsor': lead, 'landen': landen, 'nl_centra': nl[:8],
             'nl_leiding': nl_lead, 'kaarten': kaarten, 'op_kaart': nct in site_ncts,
             'eerst_gezien': (oud.get(nct) or {}).get('eerst_gezien', nu)}
        uit.append(t)
        if kaarten:
            detail[nct] = trial_detail(ps, locs)
    volgorde = {'open': 0, 'binnenkort': 1, 'resultaten': 2, 'loopt': 3}
    uit.sort(key=lambda t: (volgorde[t['baan']], not t['nl_leiding'], not t['nl_centra'], not t['gerandomiseerd'], t['primair_klaar'] or '9999'))
    VERSLAG['bronnen']['radar'] = len(uit)
    VERSLAG['bronnen']['radar_studies_bekeken'] = len(studies)
    with open(os.path.join(ROOT, 'data', 'radar.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': VANDAAG.isoformat(), 'banen': dict(Counter(t['baan'] for t in uit)), 'trials': uit},
                  f, ensure_ascii=False, separators=(',', ':'))
    # Uitgebreide gegevens per trial die bij een behandelpagina hoort; de site laadt dit pas bij openklikken.
    with open(os.path.join(ROOT, 'data', 'trials-detail.json'), 'w', encoding='utf-8') as f:
        json.dump({'bijgewerkt': VANDAAG.isoformat(), 'trials': detail}, f, ensure_ascii=False, separators=(',', ':'))


def _kap(s, n):
    s = re.sub(r'\s+', ' ', (s or '')).strip()
    return s if len(s) <= n else s[:n].rsplit(' ', 1)[0] + ' …'


def trial_detail(ps, locs):
    """Onderzoeksvraag, opzet, eindpunten en centra uit de registratie (alleen publieke gegevens, geen contactpersonen)."""
    idm, dm = ps.get('identificationModule', {}), ps.get('designModule', {})
    dsm = ps.get('descriptionModule', {})
    om = ps.get('outcomesModule', {})
    arms = ps.get('armsInterventionsModule', {}).get('armGroups', [])
    el = ps.get('eligibilityModule', {})
    di = dm.get('designInfo', {}) or {}
    mask = (di.get('maskingInfo') or {}).get('masking')
    nl = sorted({(l.get('facility') or '') + (', ' + l['city'] if l.get('city') else '')
                 for l in locs if l.get('country') == 'Netherlands' and l.get('facility')})
    return {
        'officieel': idm.get('officialTitle'),
        'samenvatting': _kap(dsm.get('briefSummary'), 700),
        'primair': [[_kap(o.get('measure'), 200), _kap(o.get('timeFrame'), 60)] for o in (om.get('primaryOutcomes') or [])[:3]],
        'secundair_n': len(om.get('secondaryOutcomes') or []),
        'armen': [[_kap(a.get('label'), 80), (a.get('type') or '').replace('_', ' ').lower(), _kap(a.get('description'), 220)] for a in arms[:4]],
        'model': (di.get('interventionModel') or '').replace('_', ' ').lower(),
        'blindering': (mask or '').lower() if mask and mask != 'NONE' else '',
        'leeftijd': [el.get('minimumAge'), el.get('maximumAge')],
        'nl_centra': nl,
        'centra_n': len(locs),
    }


def slimme_context(content):
    """Tekstprofielen per kaart en per site-publicatie, OpenAlex-id's van de site, en de leerstatistiek."""
    ab = lees(os.path.join(BRON, 'abstracts.json'), {})
    auteurs = lees(os.path.join(ROOT, 'data', 'auteurs.json'), {})

    def abstract_van(url):
        m = re.search(r'(10\.\d{4,9}/[^\s?#"]+)', url or '')
        return (ab.get(m.group(1).lower().rstrip('/.')) or {}).get('abstract') if m else None
    pubs, pub_kaarten, w_naar = {}, defaultdict(set), {}
    for kid, kaart in content.get('cards', {}).items():
        for l in ('core', 'latest'):
            for rij in kaart.get('en', {}).get(l, []):
                k = re.sub(r'^(https?://)?(www\.|dx\.)?', '', (rij[2] or '').lower()).rstrip('/')
                pubs[k] = rij[0] + ' ' + rij[0] + ' ' + (abstract_van(rij[2]) or '')
                pub_kaarten[k].add(kid)
                w = (auteurs.get(k) or {}).get('openalex')
                if w:
                    w_naar[w] = k
    return {'kaarten': tekst.Index(tekst.kaartprofielen(content, abstract_van)), 'pubs': tekst.Index(pubs),
            'pub_kaarten': {k: sorted(v) for k, v in pub_kaarten.items()}, 'w_naar': w_naar,
            'leer': lees(os.path.join(ROOT, 'data', 'leerstatistiek.json'), {})}


def main():
    global INHALEN
    alles = '--alles' in sys.argv
    if '--inhalen' in sys.argv:
        INHALEN = int(sys.argv[sys.argv.index('--inhalen') + 1])
    content = lees(os.path.join(ROOT, 'content.json'), {})
    gezien = lees(os.path.join(ROOT, 'pipeline', 'gezien.json'), [])
    verwacht = lees(os.path.join(ROOT, 'pipeline', 'verwacht.json'), [])
    bronnen = lees(os.path.join(ROOT, 'pipeline', 'bronnen.json'), {})
    personen = lees(os.path.join(ROOT, 'data', 'personen.json'), {})
    instituten = lees(os.path.join(ROOT, 'data', 'instituten.json'), {})
    site_dois, site_urls, site_ncts = site_inventaris(content)
    hints = kaart_hints(content)
    slim = slimme_context(content)
    stappen = [('nieuw', lambda: nieuwe_publicaties(content, gezien, bronnen, personen, instituten, hints, site_dois, slim)),
               ('trials', lambda: trials(content, verwacht, site_ncts))]
    kand = lees(os.path.join(ROOT, 'data', 'kandidaten.json'), {}).get('kandidaten', [])[:100]
    stappen.append(('abstracts', lambda: abstracts(site_urls, [c['doi'] for c in kand if c.get('doi')])))
    wd = VANDAAG.weekday()
    if alles or wd == 0 or not os.path.exists(os.path.join(BRON, 'richtlijnen.json')):
        stappen.append(('richtlijnen', lambda: richtlijnen(site_urls)))
    if alles or wd == 6 or not os.path.exists(os.path.join(BRON, 'links.json')):
        stappen.append(('integriteit', lambda: integriteit(site_dois, site_urls)))
        stappen.append(('links', lambda: links(site_urls)))
    stappen.append(('radar', lambda: radar(content, site_ncts, slim)))
    if alles or wd == 5 or not os.path.exists(os.path.join(BRON, 'signalen.json')):
        stappen.append(('signalen', lambda: signalen(content, bronnen)))
    alleen = sys.argv[sys.argv.index('--alleen') + 1].split(',') if '--alleen' in sys.argv else None
    if alleen:
        stappen = [(n, f) for n, f in stappen if n in alleen]
    for naam, f in stappen:
        t0 = time.time()
        print(f'== {naam}')
        try:
            f()
        except Exception as e:  # een kapotte bron mag de rest niet tegenhouden
            fout(f'{naam}: {type(e).__name__}: {e}')
        VERSLAG['bronnen'][f'{naam}_seconden'] = round(time.time() - t0)
    VERSLAG['tijd'] = datetime.now(timezone.utc).isoformat(timespec='minutes')
    schrijf('verslag-' + '-'.join(alleen) + '.json' if alleen else 'verslag.json', VERSLAG)
    print(json.dumps(VERSLAG, ensure_ascii=False, indent=1))


if __name__ == '__main__':
    main()
