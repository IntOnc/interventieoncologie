"""Snelle voorcontrole voor de dagelijkse scan: is er sinds de vorige scan iets nieuws om te beoordelen?
Drukt NODIG of NIETS af, met de redenen. Kost geen modelwerk; de scan stopt bij NIETS direct (zie rondes/dagelijks.md)."""
import json, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def lees(p, d):
    try:
        with open(os.path.join(ROOT, p), encoding='utf-8') as f:
            return json.load(f)
    except Exception:
        return d


vorige = (lees('pipeline/status.json', {}).get('rondes', {}).get('dagelijks') or {}).get('datum', '0000-00-00')
gezien = lees('pipeline/gezien.json', [])
gz = {str(g.get('doi') or '').lower() for g in (gezien if isinstance(gezien, list) else gezien.get('items', [])) if isinstance(g, dict)}
redenen = []
nieuw = [i for i in lees('data/bronnen/nieuw.json', {'items': []}).get('items', [])
         if (i.get('eerst_gezien') or '') >= vorige and not i.get('inhaal') and str(i.get('doi') or '').lower() not in gz]
if nieuw:
    redenen.append(f'{len(nieuw)} nieuwe publicaties sinds {vorige}')
tr = lees('data/bronnen/trials.json', {'trials': []}).get('trials', [])
sig = [t['nct'] for t in tr if t.get('nieuwe_publicatie') or t.get('gewijzigd_sinds_vorige')]
if sig:
    redenen.append(f'{len(sig)} trialsignalen ({", ".join(sig[:5])})')
taken = lees('data/taken.json', {'taken': []}).get('taken', [])
p1 = [t for t in taken if t.get('prioriteit') == 1 and t.get('soort') in ('teruggetrokken', 'trial_resultaat', 'nieuwe_publicatie', 'kandidaat')]
if p1:
    redenen.append(f'{len(p1)} taken met prioriteit 1')
print('NODIG' if redenen else 'NIETS', '·', '; '.join(redenen) or f'niets nieuws sinds {vorige}')
sys.exit(0)
