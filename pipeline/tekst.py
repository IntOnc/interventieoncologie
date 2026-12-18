#!/usr/bin/env python3
"""Tekstvergelijking zonder taalmodel: TF-IDF en cosinus, alleen standaardbibliotheek.

Gebruikt om nieuwe publicaties op inhoud aan kaarten te koppelen (in plaats van op
losse trefwoorden) en om publicaties te vinden die sterk lijken op wat al op de
site staat (zelfde cohort, dubbele publicatie).
"""
import json, math, re
from collections import Counter

STOP = set('''the of and in for with a an to on by from at as is are was were be been this that these those or not no
we our their its it than then which who whom whose into between among after before during within without versus vs
patients patient study studies results conclusion conclusions methods background purpose objective objectives aim aims
using used use based compared comparison group groups analysis data clinical treatment treated outcome outcomes rate
rates year years month months median mean significantly significant respectively however also may can could total
included including included underwent performed associated showed shown reported overall two three one higher lower
de het een en van voor met bij op in is zijn of te door naar als dan die dat na tegen niet ook'''.split())


def tokens(t):
    w = [x for x in re.findall(r'[a-z][a-z0-9-]{2,}', (t or '').lower()) if x not in STOP]
    return w + [a + '_' + b for a, b in zip(w, w[1:])]  # ook woordparen: "liver_metastases"


class Index:
    """Bouw op een verzameling documenten; vergelijk daarna losse teksten ermee."""

    def __init__(self, docs):
        self.namen = list(docs)
        tf = {n: Counter(tokens(docs[n])) for n in self.namen}
        df = Counter(w for c in tf.values() for w in c)
        n = max(1, len(self.namen))
        self.idf = {w: math.log((n + 1) / (d + 0.5)) for w, d in df.items()}
        self.vec = {k: self._norm({w: (1 + math.log(f)) * self.idf[w] for w, f in c.items()}) for k, c in tf.items()}

    @staticmethod
    def _norm(v):
        s = math.sqrt(sum(x * x for x in v.values())) or 1.0
        return {w: x / s for w, x in v.items()}

    def vector(self, tekst):
        c = Counter(w for w in tokens(tekst) if w in self.idf)
        return self._norm({w: (1 + math.log(f)) * self.idf[w] for w, f in c.items()})

    def beste(self, tekst, top=3, drempel=0.0):
        v = self.vector(tekst)
        if not v:
            return []
        uit = []
        for k, d in self.vec.items():
            klein, groot = (v, d) if len(v) < len(d) else (d, v)
            s = sum(x * groot.get(w, 0.0) for w, x in klein.items())
            if s >= drempel:
                uit.append((round(s, 3), k))
        return sorted(uit, reverse=True)[:top]


def kaartprofielen(content, abstract_van):
    """Per kaart een tekstprofiel: titel, trefwoorden, kernboodschap en de publicaties op de kaart."""
    idx = {x['id']: x for x in content.get('index', [])}
    docs = {}
    for kid, kaart in content.get('cards', {}).items():
        en = kaart.get('en', {})
        kw = (idx.get(kid, {}).get('kw') or {}).get('en', '')
        delen = [(en.get('title') or '') + ' '] * 6 + [kw + ' '] * 4 + [en.get('bl') or '']
        for l in ('core', 'latest'):
            for rij in en.get(l, []):
                delen.append((rij[0] + ' ') * 2)
                delen.append(abstract_van(rij[2]) or re.sub(r'<[^>]+>', ' ', rij[3] or ''))
        docs[kid] = ' '.join(delen)
    return docs
