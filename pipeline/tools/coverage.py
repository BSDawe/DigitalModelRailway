"""Transcribed but not on the map (Brendan, 22 Dec 2026, after the Lehigh Valley's Flemington Branch): compares every timetable CSV with viz_data.json, station by station and minute by minute.
Prints the files most of whose times are not at that station on the map, and in the other files the train columns that are not. python3 tools/coverage.py"""
import csv, glob, json, re, os
from collections import defaultdict
os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
key = lambda n: re.sub(r'[^a-z]', '', re.sub(r'\bsaint\b', 'st', n.split(',')[0].split('(')[0].lower()))
V = json.load(open('viz_data.json')); S = defaultdict(set)
for L in V['lines']:
    n = [key(s['name']) for s in L['stations']]; z = [key(s.get('zname') or s['name']) for s in L['stations']]
    y = [key(s['name'].split(', ', 1)[1] if ', ' in s['name'] else s.get('city') or s['name']) for s in L['stations']]; w = [key(s.get('city') or s['name']) for s in L['stations']]      # 'Union Station, Atlanta' (V542): by the town too
    for t in L['trips']:
        for st in t['stops']:
            for x in st[1:3]:
                if x is not None: m = int(x // 60) % 1440; [S[q[st[0]]].add(m) for q in (n, z, y, w)]
OFF = {'E': 180, 'C': 120, 'M': 60, 'P': 0, 'A': 240}
def mins(x):
    m = re.search(r'(\d+)\.(\d\d)\s*([ap])', x); return None if not m else int(m[1]) % 12 * 60 + int(m[2]) + (720 if m[3] == 'p' else 0)
whole, part = [], []
for f in sorted(set(glob.glob('*.csv') + glob.glob('timetables_*/*.csv'))):
    if 'raw' in f: continue
    rows = list(csv.reader(l for l in open(f, errors='replace') if l.strip() and l[0] != '#'))
    if not rows or 'station' not in rows[0]: continue
    h = rows[0]; si = h.index('station'); zi = h.index('tz') if 'tz' in h else -1; k0 = max(zi, h.index('prov') if 'prov' in h else 0, si) + 1; hit, tot = defaultdict(int), defaultdict(int); ends = {}
    for r in rows[1:]:
        o = OFF.get(r[zi] if zi >= 0 and zi < len(r) else '', None)
        for c, x in zip(h[k0:], r[k0:]):
            v = mins(x)
            if v is None: continue
            tot[c] += 1; ends.setdefault(c, []).append(r[si].split(',')[0] + ' ' + x.strip()); sh = [o + a for a in (0, 60, -60)] if o is not None else range(0, 301, 60)
            if any((v - a + b) % 1440 in S[key(r[si])] for a in sh for b in (0, 1, -1)): hit[c] += 1
    T, Hh = sum(tot.values()), sum(hit.values())
    if not T: continue
    if Hh / T < .5: whole.append((f, len(tot), round(Hh / T, 2), rows[1][si], rows[-1][si]))
    else:
        for c in tot:
            if hit[c] <= .34 * tot[c]: part.append((f, c, f'{hit[c]}/{tot[c]}', ends[c][0], ends[c][-1]))
print('FILES mostly not on the map', len(whole)); [print(' ', *w) for w in whole]
print('COLUMNS not on the map', len(part)); [print(' ', *p) for p in part]
