#!/usr/bin/env python3
"""track_tidy.json from the scan's findings (24 December 2026; the scan's working files are passed on the command line: spur3.json corner.json good.json). A record of how the list was chosen; add new entries to the JSON by hand.
Spurs cut: the line runs straight past (under 35 degrees) and the printed miles fit better without the run in and out, or it is under 500 m and the miles cannot tell; never one the miles support. Junctions are not guessed at."""
import json, math, os, sys
from collections import defaultdict
import numpy as np
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = json.load(open(os.path.join(H, 'viz_data.json')))['lines']; K = {l['key']: l for l in V}; KY = 111195.
spur, corner, good = (json.load(open(f)) for f in sys.argv[1:4])
KEEP = {'Central Terminal, Buffalo', 'Springfield (IT)', 'Paterson City (Straight St.), N.J.', 'Bainoa, Cuba', 'Mercer, Pa.', 'Fredericton (CN)', 'Liverpool', 'Marietta, Ohio', 'Union Station, Albany', 'Broad Street Station, Philadelphia', 'Montague', 'Huberdeau', 'Burley, Idaho', 'Tyler, Tex.', 'St. Thomas (NYC)', 'Red Deer (CN)'}
AR = {}
def arr(k):
    if k not in AR: a = np.array([p[:3] for p in K[k]['route']], float); AR[k] = a[np.r_[True, np.diff(a[:, 2]) > .05]]
    return AR[k]
def at(k, c): R = arr(k); return [round(float(np.interp(c, R[:, 2], R[:, 0])), 6), round(float(np.interp(c, R[:, 2], R[:, 1])), 6)]
D = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1]) * KY
def off(k, p):
    R = arr(k); c = np.arange(R[0, 2], R[-1, 2], 20.); x = (np.interp(c, R[:, 2], R[:, 0]) - p[0]) * math.cos(math.radians(p[1])); y = np.interp(c, R[:, 2], R[:, 1]) - p[1]; d = np.hypot(x, y) * KY; j = int(np.argmin(d)); return d[j], c[j]
G = defaultdict(list)
for l in V:
    if not l.get('water'):
        for s in l['stations']: G[s['gid']].append((l['key'], s['lon'], s['lat']))
ops = []; used = defaultdict(list)
def free(k, a, b): return all(b < x or a > y for x, y in used[k])
def add(k, ca, cb, pts, at_, why, **kw):
    R = arr(k); ca, cb = max(R[0, 2], ca), min(R[-1, 2], cb)
    if not free(k, ca, cb): return False
    used[k].append((ca, cb)); ops.append(dict(key=k, at=at_, why=why, a=at(k, ca), b=at(k, cb), ha=round(ca), hb=round(cb), pts=pts, **kw)); return True
# 1 wye curves that are on file
for g in good:
    for q, k in enumerate(g['x']['keys']):
        P = g['pts']; a, b = off(k, P[0]), off(k, P[-1])
        if max(a[0], b[0]) > 30: print('leg does not fit', k, g['name']); continue
        if a[1] > b[1]: P = P[::-1]; a, b = b, a
        if b[1] - a[1] > 2000: print('leg too long a way', k, g['name']); continue
        o = 'none' if q else None
        if q == 0:
            l = K[k]; m = (a[1] + b[1]) / 2; o = next((s['owner'] for s in l.get('segments', []) if s['a'] <= m <= s['b'] and s['owner'] != 'none'), l.get('owner'))
            if o in (None, 'none'): o = {'on': 'cn'}.get(k[:2], k)
        add(k, a[1] , b[1], [list(p) for p in P[1:-1]], g['name'], 'curve on file: ' + g['file'], own=o)
n1 = len(ops); moved = {}
# 2 runs out and back
for x in sorted(spur, key=lambda x: -x['L']):
    if x['ang'] is None or not x['mainline' if 'mainline' in x else 'main'] or x['station'] in KEEP: continue
    L, c, k = x['L'], x['chain'], x['key']; thru = x['ang'] < 35
    ok = (thru and x['cat'] == 'W' and (L <= 500 or L <= 1300 and x.get('sc') and x['sc'] >= .3)) or (thru and L <= 500 and x['cat'] in 'US') or (L <= 60 and x['cat'] in 'US' and x['off'] > 25)
    if not ok: continue
    ca, cb = c - L - 35, c + L + 35; p, q = at(k, ca), at(k, cb); mid = [round((p[0] + q[0]) / 2, 6), round((p[1] + q[1]) / 2, 6)]; st = None
    s = min(K[k]['stations'], key=lambda s: abs(s['chain'] - c))
    if ca - 1 <= s['chain'] <= cb + 1:
        tw = [t for t in G[s['gid']] if t[0] != k and D((t[1], t[2]), (s['lon'], s['lat'])) > 100 and off(k, (t[1], t[2]))[0] < 40]
        st = [s['gid'], [tw[0][1], tw[0][2]] if tw else mid]
        if tw: print('twin', k, s['name'], tw[0])
        elif s['gid'] in moved and D(moved[s['gid']], mid) < 150: st[1] = moved[s['gid']]
        moved.setdefault(s['gid'], st[1])
    add(k, ca, cb, [], x['station'], f"run out {round(L)} m and back; miles {dict(W='fit better without it', U='cannot tell', S='cannot tell')[x['cat']]}", **(dict(st=st) if st else {}))
n2 = len(ops)
# 3 sideways jogs: the line goes on in the same direction
for z in corner:
    for r in z:
        if r['wide'] > 30: continue
        k, c = r['key'], r['chain']; ca, cb = c - 70, c + 70; more = [y for w in corner for y in w if y['key'] == k and 0 < abs(y['chain'] - c) < 160] if False else []
        P = [at(k, ca), at(k, cb)]; R = arr(k)
        i = [p for p in R if ca < p[2] < cb]; dev = max([abs((p[0] - P[0][0]) * math.cos(math.radians(p[1])) * KY * (P[1][1] - P[0][1]) * KY - (p[1] - P[0][1]) * KY * (P[1][0] - P[0][0]) * math.cos(math.radians(p[1])) * KY) / max(D(*P), 1) for p in i] + [0])
        if D(*P) < 60 or dev > 45: continue
        add(k, ca, cb, [], r['station'], f"jog of {round(dev)} m between traces")
print(n1, 'curves,', n2 - n1, 'spurs,', len(ops) - n2, 'jogs')
IDLE = [{'key': 'nycust061', 'from': 'Richland'}, {'key': 'up_057', 'from': 'Colfax', 'to': 'Tekoa'}]      # printed without a passenger train
ops += json.load(open(os.path.join(H, 'tools', 'track_tidy_extra.json')))          # by hand
json.dump(dict(relay=ops, corridor=json.load(open(sys.argv[4])) if len(sys.argv) > 4 else [], idle=IDLE), open(os.path.join(H, 'track_tidy.json'), 'w'), indent=0)
