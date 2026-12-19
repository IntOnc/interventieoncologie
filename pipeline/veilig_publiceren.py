#!/usr/bin/env python3
"""Veilig publiceren als er meerdere rondes tegelijk lopen.

Gebruik (vanuit de root van de kloon, na je eigen wijzigingen):
    python3 pipeline/veilig_publiceren.py "Commitboodschap"

Wat het doet:
1. Legt je wijzigingen vast in een lokale commit (als dat nog niet gebeurd is).
2. Haalt origin/main op. Is main intussen veranderd door een andere ronde, dan
   voegt het per veld samen (drieweg: gemeenschappelijke basis, jouw versie,
   de versie op main):
   - alleen jij wijzigde een veld   -> jouw versie
   - alleen de ander wijzigde het   -> versie van de ander
   - allebei, verschillend          -> CONFLICT: de versie op main blijft staan
     en het veld wordt gemeld. Jouw wijziging gaat dan NIET verloren zonder
     melding: herhaal je wijziging voor die velden op de verse inhoud.
   Literatuurrijen worden per URL samengevoegd, lijsten met objecten per
   doi/id/nct, zodat twee rondes die elk een artikel toevoegen allebei blijven.
3. Bouwt de afgeleide bestanden opnieuw (bouw-offline.js, bouw-stubs.js),
   controleert dat content.json geldig is, en pusht. Tot drie pogingen.

Uitvoer eindigt met een regel "RESULTAAT: gepubliceerd" of "RESULTAAT: mislukt",
en bij conflicten met "CONFLICTEN:" gevolgd door één regel per veld.
Een ronde mag nooit `git pull --rebase -X theirs`, `--force` of een merge met
-X gebruiken; die kunnen het werk van een andere ronde stil overschrijven.
"""
import json, subprocess, sys, time, os, re

ROOT = subprocess.run(['git', 'rev-parse', '--show-toplevel'], capture_output=True, text=True).stdout.strip() or '.'
os.chdir(ROOT)
GEGENEREERD_BOUW = ['node bouw-offline.js', 'node bouw-stubs.js']
WEG = object()  # sleutel bestaat niet
AFGELEID = {'interventieoncologie-offline.html', 'sitemap.xml', 'robots.txt', 'wijzigingen.json'}


def afgeleid(p):
    """Bestanden die bouw-offline.js en bouw-stubs.js opnieuw maken."""
    return p in AFGELEID or (p.endswith('/index.html') and p != 'index.html')


def git(*a, check=True):
    r = subprocess.run(['git', *a], capture_output=True, text=True)
    if check and r.returncode:
        raise RuntimeError('git %s: %s' % (' '.join(a), r.stderr.strip()))
    return r.stdout


def toon(ref, pad):
    r = subprocess.run(['git', 'show', '%s:%s' % (ref, pad)], capture_output=True)
    return None if r.returncode else r.stdout


def norm_url(u):
    u = (u or '').strip().lower()
    u = re.sub(r'^https?://', '', u)
    u = re.sub(r'^(www\.|dx\.)', '', u)
    return u.rstrip('/')


def sleutel(x):
    """Sleutel voor een lijstelement, of None als het niet herkenbaar is."""
    if isinstance(x, list) and len(x) >= 3 and isinstance(x[2], str) and ('/' in x[2] or '.' in x[2]):
        return 'u:' + norm_url(x[2])
    if isinstance(x, dict):
        for k in ('doi', 'id', 'nct', 'url', 'u', 'pmid'):
            if isinstance(x.get(k), str) and x[k]:
                return k + ':' + (norm_url(x[k]) if k in ('url', 'u', 'doi') else x[k])
    return None


def lijst_sleutelbaar(*ls):
    for l in ls:
        if not isinstance(l, list):
            return False
        ks = [sleutel(x) for x in l]
        if any(k is None for k in ks) or len(set(ks)) != len(ks):
            return False
    return True


def samenvoegen(basis, wij, zij, pad, conflicten):
    if wij == zij:
        return wij
    if wij == basis:
        return zij
    if zij == basis:
        return wij
    # beide gewijzigd, verschillend
    if all(isinstance(x, dict) or x is WEG for x in (basis, wij, zij)) and isinstance(wij, dict) and isinstance(zij, dict):
        b = basis if isinstance(basis, dict) else {}
        uit = {}
        for k in list(zij.keys()) + [k for k in wij.keys() if k not in zij]:
            v = samenvoegen(b.get(k, WEG), wij.get(k, WEG), zij.get(k, WEG), pad + [str(k)], conflicten)
            if v is not WEG:
                uit[k] = v
        return uit
    b_lijst = basis if isinstance(basis, list) else []
    if isinstance(wij, list) and isinstance(zij, list) and lijst_sleutelbaar(b_lijst, wij, zij):
        B = {sleutel(x): x for x in b_lijst}
        W = {sleutel(x): x for x in wij}
        Z = {sleutel(x): x for x in zij}
        uit = []
        for x in zij:  # volgorde van main aanhouden
            k = sleutel(x)
            v = samenvoegen(B.get(k, WEG), W.get(k, WEG), x, pad + [k], conflicten)
            if v is not WEG:
                uit.append(v)
        for x in wij:  # nieuw bij ons, niet bij hen
            k = sleutel(x)
            if k in Z:
                continue
            v = samenvoegen(B.get(k, WEG), x, WEG, pad + [k], conflicten)
            if v is not WEG:
                uit.append(v)
        return uit
    if isinstance(wij, list) and isinstance(zij, list):
        # Lijsten zonder unieke sleutel (bijv. gezien.json, waar één doi bij meerdere kaarten kan
        # horen): samenvoegen als verzameling. Wat wij toevoegden komt erbij, wat wij weghaalden
        # gaat eruit, de rest volgt main.
        try:
            d = lambda x: json.dumps(x, sort_keys=True, ensure_ascii=False)
            B = set(map(d, b_lijst)); W = set(map(d, wij)); Z = set(map(d, zij))
            weg = B - W
            uit = [x for x in zij if d(x) not in weg]
            gezien = set(map(d, uit))
            for x in wij:
                k = d(x)
                if k not in B and k not in gezien:
                    uit.append(x); gezien.add(k)
            return uit
        except TypeError:
            pass
    conflicten.append('/'.join(pad))
    return zij


def tekst_samenvoegen(pad, basis, wij, zij, conflicten):
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        fs = []
        for naam, inh in (('wij', wij), ('basis', basis), ('zij', zij)):
            p = os.path.join(d, naam)
            open(p, 'wb').write(inh or b'')
            fs.append(p)
        r = subprocess.run(['git', 'merge-file', '-p', *fs], capture_output=True)
        if r.returncode == 0:
            return r.stdout
    conflicten.append(pad + ' (heel bestand; versie op main aangehouden)')
    return zij


def poging(boodschap):
    git('fetch', '-q', 'origin', 'main')
    eigen = git('rev-parse', 'HEAD').strip()
    main = git('rev-parse', 'origin/main').strip()
    basis = git('merge-base', eigen, main).strip()
    if basis == main:
        return eigen, []  # main is niet veranderd: gewoon pushen
    gewijzigd = [p for p in git('diff', '--name-only', basis, eigen).split('\n') if p]
    zij_gewijzigd = set(p for p in git('diff', '--name-only', basis, main).split('\n') if p)
    conflicten = []
    git('checkout', '-q', '--detach', main)
    for p in gewijzigd:
        b, w, z = toon(basis, p), toon(eigen, p), toon(main, p)
        if afgeleid(p):
            continue  # wordt hieronder opnieuw gebouwd
        if p not in zij_gewijzigd:
            nieuw = w
        elif p.endswith('.json') and w is not None and z is not None:
            try:
                jb = json.loads(b) if b else WEG
                jw, jz = json.loads(w), json.loads(z)
            except ValueError:
                nieuw = tekst_samenvoegen(p, b, w, z, conflicten)
            else:
                jm = samenvoegen(jb, jw, jz, [p], conflicten)
                stijl = dict(ensure_ascii=False, indent=1) if b'\n ' in (w or b'')[:200] else dict(ensure_ascii=False, separators=(',', ':'))
                nieuw = (json.dumps(jm, **stijl) + ('\n' if w.endswith(b'\n') else '')).encode()
        else:
            nieuw = tekst_samenvoegen(p, b, w, z, conflicten)
        if nieuw is None:
            if os.path.exists(p):
                os.remove(p)
        else:
            os.makedirs(os.path.dirname(p) or '.', exist_ok=True)
            open(p, 'wb').write(nieuw)
    json.load(open('content.json'))  # geldig?
    for c in GEGENEREERD_BOUW:
        subprocess.run(c, shell=True, capture_output=True)
    git('add', '-A')
    if git('status', '--porcelain'):
        git('commit', '-qm', boodschap + ' (samengevoegd met gelijktijdige wijzigingen)')
    return git('rev-parse', 'HEAD').strip(), conflicten


def main():
    boodschap = sys.argv[1] if len(sys.argv) > 1 else 'Rondewijziging'
    git('add', '-A')
    if git('status', '--porcelain'):
        git('commit', '-qm', boodschap)
    alle_conflicten = []
    for i in range(3):
        try:
            sha, conflicten = poging(boodschap)
            alle_conflicten += conflicten
            r = subprocess.run(['git', 'push', '-q', 'origin', sha + ':refs/heads/main'], capture_output=True, text=True)
            if r.returncode == 0:
                print('RESULTAAT: gepubliceerd', sha[:7])
                break
            print('push geweigerd, nieuwe poging:', r.stderr.strip()[:200])
        except Exception as e:  # noqa
            print('fout:', e)
        time.sleep(30)
    else:
        print('RESULTAAT: mislukt')
        sys.exit(1)
    if alle_conflicten:
        print('CONFLICTEN:')
        for c in dict.fromkeys(alle_conflicten):
            print('  ' + c)
        print('Herhaal je wijziging voor deze velden op de verse inhoud en publiceer opnieuw.')


if __name__ == '__main__':
    main()
