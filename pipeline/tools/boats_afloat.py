#!/usr/bin/env python3
"""Keep the boats off the land (Brendan's error scan, 24 December 2026). The boat steps found their ways over older, coarser water than the map now draws,
so many cut capes and islands. This reads viz_data.json and the finest basemap tiles, finds each stretch of a boat line on land, and looks for a way
round by water near it; the results go to boat_fixes.json, which boats.py puts in at assembly.

  python3 tools/boats_afloat.py            all boat lines (a few minutes); prints what was moved and what could not be
  python3 tools/boats_afloat.py KEY ...    only these lines (the others' fixes are kept)

Run it again after a boat step or the water changes. A fix is tied to the line's route by a hash (sig): a line whose route has changed is left as it is until this is run."""
import json, math, os, sys
from functools import lru_cache
import numpy as np
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), 'basemap')]
import build_tiles as bt, boats
from shapely import contains_xy, prepare
from shapely.geometry import Polygon
from shapely.ops import unary_union
from skimage.graph import MCP_Geometric
idx = json.load(open(os.path.join(bt.OUT, 'index.json'))); X0, Y0 = idx['origin']; Z = idx['zmax']; S = idx['side'] / 2 ** Z; NAMES = set(idx['tiles'][str(Z)])

@lru_cache(None)
def tile(tx, ty):
    n = f'{tx}_{ty}'
    if n not in NAMES: return None
    g = []
    for q in json.load(open(os.path.join(bt.OUT, str(Z), n + '.json')))['w']:
        r = [np.cumsum(np.array(a).reshape(-1, 2), axis=0) for a in q]; p = Polygon(r[0], r[1:]); g.append(p if p.is_valid else p.buffer(0))
    if not g: return None
    u = unary_union(g); prepare(u); return u
def water(xy):
    k = np.floor((xy - [X0, Y0]) / S).astype(int); out = np.zeros(len(xy), bool)
    for t in {tuple(q) for q in np.unique(k, axis=0)}:
        m = (k[:, 0] == t[0]) & (k[:, 1] == t[1]); u = tile(int(t[0]), int(t[1]))
        if u is not None: out[m] = contains_xy(u, xy[m, 0], xy[m, 1])
    return out
def inverse(xy):                                                         # projected metres to lon, lat (Newton steps from the page's own forward projection)
    q = np.column_stack([np.full(len(xy), -90.0), np.full(len(xy), 45.0)])
    for _ in range(30):
        f = np.column_stack(bt.P(q[:, 0], q[:, 1])) - xy; e = 1e-4
        a = (np.column_stack(bt.P(q[:, 0] + e, q[:, 1])) - xy - f) / e; b = (np.column_stack(bt.P(q[:, 0], q[:, 1] + e)) - xy - f) / e
        det = a[:, 0] * b[:, 1] - a[:, 1] * b[:, 0]
        q = q - np.column_stack([(f[:, 0] * b[:, 1] - f[:, 1] * b[:, 0]) / det, (a[:, 0] * f[:, 1] - a[:, 1] * f[:, 0]) / det])
        if np.abs(f).max() < 0.5: break
    return q
def dense(xy, step):
    o = [xy[:1]]
    for a, b in zip(xy[:-1], xy[1:]):
        n = max(1, int(math.ceil(np.hypot(*(b - a)) / step))); o.append(a + (b - a) * (np.arange(1, n + 1)[:, None] / n))
    return np.vstack(o)
length = lambda xy: float(np.hypot(*np.diff(xy, axis=0).T).sum()) if len(xy) > 1 else 0.0
def on_land(xy, step=40): d = dense(xy, step); return float((~water(d)).sum()) * step

def detour(a, b, span, wide):
    """the way by water from a to b (projected), on a grid about them; land may be crossed at a high price, so there is always an answer"""
    lo = np.minimum(a, b) - span * wide - 600; hi = np.maximum(a, b) + span * wide + 600; res = max(40.0, float((hi - lo).max()) / 420)
    nx, ny = (np.ceil((hi - lo) / res).astype(int) + 1); gx, gy = np.meshgrid(lo[0] + np.arange(nx) * res, lo[1] + np.arange(ny) * res)
    w = water(np.column_stack([gx.ravel(), gy.ravel()])).reshape(ny, nx)
    near = w.copy(); 
    for ax in (0, 1):
        for d in (1, -1): near &= np.roll(w, d, ax)
    cost = np.where(w, np.where(near, 1.0, 1.8), 60.0)
    c = lambda p: tuple(np.clip(np.round((p - lo) / res).astype(int)[::-1], 0, [ny - 1, nx - 1]))
    m = MCP_Geometric(cost); m.find_costs([c(a)], [c(b)]); p = np.array(m.traceback(c(b)))
    q = np.vstack([a, np.column_stack([lo[0] + p[1:-1, 1] * res, lo[1] + p[1:-1, 0] * res]), b])
    out = [0]; i = 0                                                      # pulled straight where the straight way is by water
    while i < len(q) - 1:
        j = len(q) - 1
        while j > i + 1 and (length(q[[i, j]]) > 0 and on_land(q[[i, j]], res / 2) > on_land(q[i:j + 1], res / 2) + res * .4): j = i + max(1, (j - i) // 2)
        out.append(j); i = j
    return q[out]

def fix_line(L):
    r = np.array([p[:3] for p in L['route']], float); xy = bt.proj_coords(r[:, :2]); step = 50.0
    cum = np.concatenate([[0], np.cumsum(np.hypot(*np.diff(xy, axis=0).T))]); D = np.arange(0, cum[-1] + step, step).clip(0, cum[-1])
    P = np.column_stack([np.interp(D, cum, xy[:, k]) for k in (0, 1)]); wet = water(P); ch = np.interp(D, cum, r[:, 2]); n = len(P)
    ends = sorted({int(np.argmin(np.abs(ch - s['chain']))) for s in L['stations']}); fixes = []; left = []; i = 0; before = float((~wet).sum()) * step
    while i < n:
        if wet[i]: i += 1; continue
        j = i
        while j + 1 < n and (not wet[j + 1] or not wet[j + 1:j + 12].all()): j += 1        # runs with less than 600 m of water between are one
        # a station inside or at the edge of the run holds the line: work on the part between stations
        cuts = [e for e in ends if i - 1 <= e <= j + 1]; parts = []; s = i
        for e in cuts + [None]:
            t = e if e is not None else j
            if t > s: parts.append((s, t))
            s = t
        for s, t in parts:
            if (t - s) * step < 250: continue
            a, b = s, t; k = max(20, (t - s) // 3); lo = max([e for e in ends if e <= s], default=0); hi = min([e for e in ends if e >= t], default=n - 1)
            a = max(lo, s - k); b = min(hi, t + k)
            old = P[a:b + 1]; ol = on_land(old); best = None
            for wide in (0.5, 1.2, 2.5):
                q = detour(P[a], P[b], max(length(old), 800.0), wide); nl = on_land(q)
                if best is None or nl < best[0] - 200: best = (nl, q)
                if nl < 150: break
            nl, q = best
            if nl <= ol * 0.5 and length(q) < 4 * length(old) + 3000: fixes.append((a, b, q)); 
            if nl > 400: left.append((round(nl), [round(float(v), 3) for v in inverse(P[(s + t) // 2][None])[0]]))
        i = j + 1
    out = []; last = -1
    for a, b, q in sorted(fixes, key=lambda f: f[0]):
        if a < last: 
            if b <= last: continue
            a = last; q = np.vstack([P[a], q[1:]])
        ll = inverse(q[1:-1]) if len(q) > 2 else np.zeros((0, 2)); out.append([round(float(ch[a]), 1), round(float(ch[b]), 1), [[round(float(u), 6), round(float(v), 6)] for u, v in ll]]); last = b
    return before, out, left

if __name__ == '__main__':
    V = json.load(open(os.path.join(HERE, 'viz_data.json'))); fp = os.path.join(HERE, 'boat_fixes.json'); F = json.load(open(fp)) if os.path.exists(fp) else {}
    raw = boats.raw_routes(); want = sys.argv[1:]; keep = {}
    for L in V['lines']:
        if not L.get('water'): continue
        k = L['key']
        if want and k not in want:
            if k in F: keep[k] = F[k]
            continue
        L = {**L, **raw.get(k, {})}
        before, fx, left = fix_line(L)
        if fx: keep[k] = dict(sig=boats.sig(L['route']), fix=fx)
        if fx or left: print(f"{k:14s} {before / 1000:6.1f} km on land; {len(fx)} stretches moved" + (f"; still on land: {left}" if left else ''), flush=True)
    json.dump(keep, open(fp, 'w'), separators=(',', ':')); print(len(keep), 'lines in boat_fixes.json')
