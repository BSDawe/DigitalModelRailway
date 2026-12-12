"""Splice period track into a Mississippi Rails piece where the KMZ has a later alignment (Brendan's traces). Used by tools/nyc_import.py and tools/mar_import_mc.py, and run on its own
to patch traces/nyc/nyc_mw.geojson and traces/maritimes/mc.geojson in place:  python3 tools/period_fixes.py
- Oneida, N.Y. (Brendan, 12 Dec 2026): the main line through the city; the KMZ follows the 1966 bypass."""
import json, math, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIXES = [('Utica NY to Syracuse NY', os.path.join(HERE, 'traces', 'nyc', 'oneida_1948_brendan.geojson'))]
def _d(a, b): return math.hypot((a[0] - b[0]) * 81.3, (a[1] - b[1]) * 111.3)
def splice(name, coords):
    """coords of the piece called name (or ending in ': name') with each fix's line put in place of the stretch between its two ends; unchanged if already spliced"""
    out = coords
    for nm, fn in FIXES:
        if not (name == nm or name.endswith(': ' + nm)): continue
        fix = json.load(open(fn))['features'][0]['geometry']['coordinates']
        if any(_d(c, fix[len(fix) // 2]) < 0.005 for c in out): continue
        i = min(range(len(out)), key=lambda k: _d(out[k], fix[0])); j = min(range(len(out)), key=lambda k: _d(out[k], fix[-1]))
        f = fix if i <= j else fix[::-1]; i, j = min(i, j), max(i, j)
        z = len(out[0]) > 2
        out = out[:i] + [list(p[:2]) + ([0] if z else []) for p in f] + out[j + 1:]
    return out
if __name__ == '__main__':
    for fn in (os.path.join(HERE, 'traces', 'nyc', 'nyc_mw.geojson'), os.path.join(HERE, 'traces', 'maritimes', 'mc.geojson')):
        G = json.load(open(fn)); n = 0
        for f in G['features']:
            if f['geometry']['type'] != 'LineString': continue
            c = splice(f['properties'].get('name', ''), f['geometry']['coordinates'])
            if c is not f['geometry']['coordinates']: f['geometry']['coordinates'] = c; n += 1
        json.dump(G, open(fn, 'w')); print(fn, n, 'pieces spliced')
