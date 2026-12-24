#!/usr/bin/env python3
"""The whole map scanned for untidy track (Brendan, 24 December 2026). Run: python3 tools/track_scan.py [viz.json] > list; writes tools/out/track_scan.json. Needs numpy, scipy.
  back    a line runs out and back over the same track (station off the main line, wrong leg, missing wye): place, length, the station there, how many of the line's trains call
  corner  a sharp corner no train could take (over 55 degrees within 80 m): two traces that meet without the curve between them
  double  one railway's track drawn twice, 14 to 90 m apart, for 400 m or more
  end     drawn track that stops short: another track within 150 m ahead (gap), or nothing and no station (loose)
  empty   drawn track no train runs on, 300 m or more"""
import json, math, os, sys
from collections import defaultdict
import numpy as np
from scipy.spatial import cKDTree
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = json.load(open(next((a for a in sys.argv[1:] if a.endswith('.json')), os.path.join(HERE, 'viz_data.json'))))['lines']
KY = 111195.0; ERA = 6371000.0
LL = [l for l in V if not l.get('water') and l.get('kind') != 'v' and len(l.get('route') or []) > 1]
def xyz(P): a = np.radians(P); return np.column_stack([np.cos(a[:, 1]) * np.cos(a[:, 0]), np.cos(a[:, 1]) * np.sin(a[:, 0]), np.sin(a[:, 1])]) * ERA
def sample(l, step):
    R = np.array([p[:3] for p in l['route']], float); keep = np.r_[True, np.diff(R[:, 2]) > 0.05]; R = R[keep]; c = np.arange(R[0, 2], R[-1, 2] + .1, step); return np.column_stack([np.interp(c, R[:, 2], R[:, 0]), np.interp(c, R[:, 2], R[:, 1]), c])
def owner(l, C):
    o = np.full(len(C), l.get('owner') or l['key'], object); done = np.zeros(len(C), bool)
    for s in l.get('segments', []):
        m = (C >= s['a']) & (C <= s['b']) & ~done; o[m] = s['owner'] + ('~' if s.get('est') else ''); done |= m
    return o
def station(l, c): s = min(l['stations'], key=lambda s: abs(s['chain'] - c)); return s, abs(s['chain'] - c)
def calls(l): 
    n = defaultdict(int)
    for t in l['trips']:
        for r in t['stops']: n[r[0]] += 1
    return n
out = defaultdict(list); STEP = 20.0
A, OW, LN, CH, DX = [], [], [], [], []; CP = []
for i, l in enumerate(LL):
    P = sample(l, STEP); 
    if len(P) < 8: continue
    k = math.cos(math.radians(P[:, 1].mean())); X = np.column_stack([P[:, 0] * k * KY, P[:, 1] * KY]); n = calls(l); nt = len(l['trips'])
    # headings over 40 m before and after
    a = X[2:-2] - X[:-4]; b = X[4:] - X[2:-2]; la, lb = np.hypot(*a.T), np.hypot(*b.T); turn = np.degrees(np.arccos(np.clip((a * b).sum(1) / np.maximum(la * lb, 1e-6), -1, 1)))
    bad = np.where((la > 5) & (lb > 5) & (turn > 55))[0] + 2; g = []
    for j in bad:
        if g and j - g[-1][-1] <= 6: g[-1].append(j)
        else: g.append([j])
    for q in g:
        j = max(q, key=lambda j: turn[j - 2]); c = P[j, 2]; T = turn[j - 2]
        if c < 60 or P[-1, 2] - c < 60: continue
        # run back over the same track?
        m = 1
        while j - m > 0 and j + m < len(X) - 1 and np.hypot(*(X[j - m] - X[j + m])) < 22: m += 1
        s, off = station(l, c); idx = l['stations'].index(s); rec = dict(key=l['key'], label=l['label'], lon=round(P[j, 0], 5), lat=round(P[j, 1], 5), chain=round(c), station=s['name'], gid=s['gid'], off=round(off), call=n.get(idx, 0), trips=nt, main=bool(l.get('mainline')))
        if T > 150 or m > 4: out['back'].append(dict(rec, length=round(m * STEP)))
        elif l.get('mainline'): out['corner'].append(dict(rec, turn=round(T)))
    o = owner(l, P[:, 2]); cov = np.zeros(len(P), bool)
    for t in l['trips']:
        cc = [l['stations'][r[0]]['chain'] for r in t['stops']]; cov |= (P[:, 2] >= min(cc) - 30) & (P[:, 2] <= max(cc) + 30)
    CP.append(P[cov, :2]); d = o != 'none'
    h = np.zeros_like(X); h[1:-1] = X[2:] - X[:-2]; h[0], h[-1] = X[1] - X[0], X[-1] - X[-2]; h /= np.maximum(np.hypot(*h.T), 1e-6)[:, None]
    A.append(P[d, :2]); OW.append(o[d]); LN.append(np.full(d.sum(), i)); CH.append(P[d, 2]); DX.append(h[d])
    # drawn runs' ends
    e = np.flatnonzero(np.diff(np.r_[0, d.astype(int), 0]))
    for u, w in zip(e[::2], e[1::2] - 1):
        if (w - u) * STEP < 60: continue
        for j, sg in ((u, -1), (w, 1)): out['_ends'].append((i, j, sg, P[j, 0], P[j, 1], P[j, 2], *(h[j] * sg), o[j]))
A = np.vstack(A); OW = np.concatenate(OW); LN = np.concatenate(LN); CH = np.concatenate(CH); DX = np.vstack(DX); T3 = xyz(A); tree = cKDTree(T3); ctree = cKDTree(xyz(np.vstack(CP)))
print(len(A), 'points of drawn track', file=sys.stderr)
code = {o: k for k, o in enumerate(sorted(set(OW)))}; OC = np.array([code[o.rstrip('~')] if o.rstrip('~') in code else code[o] for o in OW])
d, _ = ctree.query(T3, distance_upper_bound=70)
for i in np.unique(LN):
    w = np.flatnonzero((LN == i) & ~np.isfinite(d)); g = []
    for j in w:
        if g and CH[j] - CH[g[-1][-1]] <= 60: g[-1].append(j)
        else: g.append([j])
    for q in g:
        if len(q) * STEP >= 300: j = q[len(q) // 2]; l = LL[i]; s, off = station(l, CH[j]); out['empty'].append(dict(key=l['key'], label=l['label'], lon=round(A[j, 0], 5), lat=round(A[j, 1], 5), length=round(len(q) * STEP), station=s['name'], off=round(off), owner=OW[j], a=[round(x, 5) for x in A[q[0]]], b=[round(x, 5) for x in A[q[-1]]]))
# doubles: nearest other drawn point of the same owner beyond 14 m, parallel, with nothing nearer on an identical trace
hit = np.zeros(len(A)); other = np.full(len(A), -1)
for s0 in range(0, len(A), 200000):
    sl = slice(s0, min(len(A), s0 + 200000)); N = tree.query_ball_point(T3[sl], 90)
    for q, nb in enumerate(N):
        j = s0 + q; nb = np.array(nb); nb = nb[(OC[nb] == OC[j]) & ((LN[nb] != LN[j]) | (np.abs(CH[nb] - CH[j]) > 600))]
        if not len(nb): continue
        par = np.abs((DX[nb] * DX[j]).sum(1)) > .97; nb = nb[par]
        if not len(nb): continue
        v = A[nb] - A[j]; kx = math.cos(math.radians(A[j, 1])) * KY; per = np.abs(v[:, 0] * kx * DX[j, 1] - v[:, 1] * KY * DX[j, 0]); al = np.abs(v[:, 0] * kx * DX[j, 0] + v[:, 1] * KY * DX[j, 1]); ok = al < 16
        if not ok.any(): continue
        z = np.argmax(np.where(ok, per, -1)); 
        if per[z] > 14: hit[j] = per[z]; other[j] = LN[nb[z]]
for i in np.unique(LN):
    w = np.flatnonzero((LN == i) & (hit > 0)); g = []
    for j in w:
        if g and CH[j] - CH[g[-1][-1]] <= 100: g[-1].append(j)
        else: g.append([j])
    for q in g:
        if len(q) * STEP < 400: continue
        j = q[len(q) // 2]; l = LL[i]; s, off = station(l, CH[j]); os_ = sorted({LL[x]['key'] for x in other[q]}); out['double'].append(dict(key=l['key'], label=l['label'], main=bool(l.get('mainline')), owner=OW[j], other=os_[:4], lon=round(A[j, 0], 5), lat=round(A[j, 1], 5), length=round(len(q) * STEP), apart=round(float(np.median(hit[q]))), station=s['name'], off=round(off)))
E3 = out.pop('_ends'); st = np.array([(s['lon'], s['lat']) for l in LL for s in l['stations']]); stree = cKDTree(xyz(st)); eg = defaultdict(list)
for i, j, sg, lo, la, c, hx, hy, ow in E3:
    p = xyz(np.array([[lo, la]]))[0]; nb = np.array(tree.query_ball_point(p, 160)); nb = nb[(LN[nb] != i) | (np.abs(CH[nb] - c) > 400)]; l = LL[i]; ds = stree.query(p)[0]
    dn = np.min(np.linalg.norm(T3[nb] - p, axis=1)) if len(nb) else 1e9
    if dn <= 26 or ds < 60: continue
    s, off = station(l, c); out['end'].append(dict(key=l['key'], label=l['label'], main=bool(l.get('mainline')), kind='gap' if dn < 160 else 'loose', to=round(dn) if dn < 1e8 else None, lon=round(lo, 5), lat=round(la, 5), station=s['name'], off=round(off), owner=ow, last=c < 30 or l['route'][-1][2] - c < 30))
os.makedirs(os.path.join(HERE, 'tools', 'out'), exist_ok=True); json.dump(out, open(os.path.join(HERE, 'tools', 'out', 'track_scan.json'), 'w'), default=str)
for k, x in out.items(): print(k, len(x), 'on', len({(round(r['lon'], 2), round(r['lat'], 2)) for r in x}), 'places')
