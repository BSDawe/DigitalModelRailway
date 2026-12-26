#!/usr/bin/env python3
"""Brendan's traces of missing junction curves (traces/junctions/*.geojson, returned in the junction file) turned into relay entries for track_tidy: every line whose route passes both ends of a trace, but goes another way between them, is put on it.
python3 tools/junction_traces.py [--write]: --write puts the entries (marked 'jt') into tools/track_tidy_extra.json and track_tidy.json in place of the earlier ones from the same traces. Run it on a viz_data.json
assembled WITHOUT those entries (a line already on a trace is left out: 'already there')."""
import glob, json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, H); os.chdir(H)
from track_tidy import D, real
V = json.load(open('viz_data.json')); KY = 111195.0
SKIP = {'J042 trace': ('cprr',)}                    # trace name: line keys left alone
ONLY = {}                    # trace name: only these lines
REACH = {}                   # trace name: how far (m) a trace's end may be from the line (45)
# track already on the map that a line follows between the trace's end and its own route: (points before, points after)
EXT = {'J018 Trace': ([[-118.23186, 34.06163], [-118.23138, 34.06183]], []), 'J119 Trace': ([[-80.97234, 43.36436]], []), 'Missing TRRA connecting track': ([[-90.20141, 38.62248]], [])}
NO_TRAIN = {'J001 Trace South Wye'}      # no train in the tables goes round this side
def passes(R, p, reach):
    """every separate pass of the route by p: (metres off, chain, point)"""
    k = math.cos(math.radians(p[1])); out = []
    for a, b in zip(R, R[1:]):
        if min(a[1], b[1]) > p[1] + .002 or max(a[1], b[1]) < p[1] - .002 or min(a[0], b[0]) > p[0] + .003 or max(a[0], b[0]) < p[0] - .003: continue
        x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0., min(1., ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0.
        q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])); d = D(q, p)
        if d <= reach: out.append((d, a[2] + t * (b[2] - a[2]), q))
    G = []
    for o in sorted(out, key=lambda o: o[1]):
        if G and o[1] - G[-1][-1][1] < 60: G[-1].append(o)
        else: G.append([o])
    return [min(g) for g in G]
def off(p, L):
    k = math.cos(math.radians(p[1])); b = 9e9
    for u, v in zip(L, L[1:]):
        ax, ay, bx, by = (u[0] - p[0]) * k, u[1] - p[1], (v[0] - p[0]) * k, v[1] - p[1]; m = (bx - ax) ** 2 + (by - ay) ** 2; t = max(0., min(1., -(ax * (bx - ax) + ay * (by - ay)) / m)) if m else 0.
        b = min(b, math.hypot(ax + t * (bx - ax), ay + t * (by - ay)) * KY)
    return b
E = []
for fn in sorted(glob.glob('traces/junctions/*.geojson')):
    for f in json.load(open(fn))['features']:
        n = f['properties']['name']; x0, x1 = EXT.get(n, ([], [])); T = [tuple(p[:2]) for p in x0 + f['geometry']['coordinates'] + x1]; ln = sum(D(a, b) for a, b in zip(T, T[1:])); first = True; print(f'{n}: {ln:.0f} m')
        if n in NO_TRAIN: continue
        for L in V['lines']:
            if L.get('water') or not L.get('mainline') or L['key'] in SKIP.get(n, ()) or n in ONLY and L['key'] not in ONLY[n]: continue
            r = REACH.get(n, 45.); A, B = passes(L['route'], T[0], r), passes(L['route'], T[-1], r); c = []
            for a in A:
                for b in B:
                    lo, hi = min(a[1], b[1]), max(a[1], b[1])
                    if hi - lo < 30 or hi - lo > ln + 9000: continue
                    w = max(off(p, T) for p in [q for q in L['route'] if lo < q[2] < hi] or [((a[2][0] + b[2][0]) / 2, (a[2][1] + b[2][1]) / 2)])
                    c.append((hi - lo, w, a, b))
            if not c:
                if len(A) or len(B): print(f"    {L['key']}: only one end ({len(A)}, {len(B)})") if '-v' in sys.argv else None
                continue
            c.sort(key=lambda x: x[0]); s, w, a, b = c[0]; lo, hi = min(a[1], b[1]), max(a[1], b[1])
            st = [(i, S) for i, S in enumerate(L['stations']) if lo + 5 < S['chain'] < hi - 5]; calls = {S['name']: sum(any(x[0] == i for x in t['stops']) for t in L['trips']) for i, S in st}
            print(f"    {L['key']} {L['label']}: now {s:.0f} m, {w:.0f} m off the trace; ends {a[0]:.0f}, {b[0]:.0f} m; stations between {calls}; {len(L['trips'])} trains" + ('  (more passes)' if len(c) > 1 else ''))
            if w < 12: print('        already there'); continue
            fw = a[1] < b[1]; P = [list(p) for p in (T if fw else T[::-1])]; x, y = (a, b) if fw else (b, a)
            E.append(dict(key=L['key'], at=n, why="Brendan's trace, " + os.path.basename(fn), a=[round(v, 6) for v in x[2]], b=[round(v, 6) for v in y[2]], ha=round(lo), hb=round(hi), pts=P, own=(real(L, (lo + hi) / 2) or L['key']) if first else 'none', jt=1)); first = False
# stations at Brendan's points (26 December 2026): Ghent on the main line; Summit Street, Toledo, a through station at the bridge; Brodie without backing
M = [[-73.61877, 42.32665], [-73.618718, 42.327011], [-73.61864, 42.32727], [-73.61834, 42.32796]]
for k in ('nycust087', 'nycust087r'):
    E.append(dict(key=k, at='Ghent, N.Y.', why='the station is on the main line (Brendan)', a=[-73.61879, 42.32605], b=[-73.61791, 42.32874], ha=200292, hb=205920, pts=M, own='nyc' if k == 'nycust087' else 'none', st=['NYC_GHENT_N_Y', [-73.618718, 42.327011]], jt=1))
E += [{'key': 'mer', 'at': 'Brodie, B.C.', 'why': 'no backing into the station: reachable from both tracks (Brendan)', 'a': [-120.94, 49.81388], 'b': [-120.94138, 49.81392], 'ha': 6318, 'hb': 6471, 'pts': [[-120.94064, 49.8138], [-120.94112, 49.81385]], 'own': 'none', 'jt': 1}, {'key': 'prr_089', 'at': 'Summit Street Station, Toledo', 'why': 'a through station coming off the bridge, no wye (Brendan); the curve by Claude', 'a': [-83.51791, 41.65995], 'b': [-83.52232, 41.65234], 'ha': 90497, 'hb': 92941, 'pts': [[-83.51915, 41.6595], [-83.52045, 41.65905], [-83.52125, 41.65876], [-83.521879, 41.658482], [-83.52238, 41.65808], [-83.52272, 41.65745], [-83.52283, 41.6567], [-83.52274, 41.6556]], 'own': 'prr', 'st': ['PRR_TOLEDO_SUMMIT_STREET_STATION_OH', [-83.521879, 41.658482]], 'jt': 1}]
E += [{'key': 'atsf_001', 'at': 'Los Angeles (Santa Fe)', 'why': 'the curve into Union Station beside the S.P. on its north side (Brendan)', 'a': [-118.23078, 34.06193], 'b': [-118.22513, 34.06794], 'ha': 863, 'hb': 1890, 'pts': [[-118.230582, 34.06195], [-118.229166, 34.062223], [-118.228699, 34.062255], [-118.228347, 34.062301], [-118.228106, 34.06237], [-118.227965, 34.062423], [-118.227834, 34.062486], [-118.227679, 34.062577], [-118.227519, 34.062701], [-118.227392, 34.06285], [-118.2273, 34.062992], [-118.227143, 34.063242], [-118.226949, 34.063659], [-118.226206, 34.065495]], 'own': 'atsf', 'jt': 1}, {'key': 'atsf_002', 'at': 'Los Angeles (Santa Fe)', 'why': 'the curve into Union Station beside the S.P. on its north side (Brendan)', 'a': [-118.23078, 34.06193], 'b': [-118.22513, 34.06794], 'ha': 863, 'hb': 1890, 'pts': [[-118.230582, 34.06195], [-118.229166, 34.062223], [-118.228699, 34.062255], [-118.228347, 34.062301], [-118.228106, 34.06237], [-118.227965, 34.062423], [-118.227834, 34.062486], [-118.227679, 34.062577], [-118.227519, 34.062701], [-118.227392, 34.06285], [-118.2273, 34.062992], [-118.227143, 34.063242], [-118.226949, 34.063659], [-118.226206, 34.065495]], 'own': 'none', 'jt': 1}, {'key': 'atsf_003', 'at': 'Los Angeles (Santa Fe)', 'why': 'the curve into Union Station beside the S.P. on its north side (Brendan)', 'a': [-118.23078, 34.06193], 'b': [-118.22513, 34.06794], 'ha': 863, 'hb': 1890, 'pts': [[-118.230582, 34.06195], [-118.229166, 34.062223], [-118.228699, 34.062255], [-118.228347, 34.062301], [-118.228106, 34.06237], [-118.227965, 34.062423], [-118.227834, 34.062486], [-118.227679, 34.062577], [-118.227519, 34.062701], [-118.227392, 34.06285], [-118.2273, 34.062992], [-118.227143, 34.063242], [-118.226949, 34.063659], [-118.226206, 34.065495]], 'own': 'none', 'jt': 1}, {'key': 'co_001', 'at': 'Summit Street, Toledo', 'why': 'the same curve as prr_089', 'a': [-83.52232, 41.65234], 'b': [-83.51791, 41.65995], 'ha': 1230413, 'hb': 1231480, 'pts': [[-83.52274, 41.6556], [-83.52283, 41.6567], [-83.52272, 41.65745], [-83.52238, 41.65808], [-83.521879, 41.658482], [-83.52125, 41.65876], [-83.52045, 41.65905], [-83.51915, 41.6595]], 'own': 'none', 'jt': 1}]      # Los Angeles, the C. & O. at Toledo
print(len(E), 'entries')
if '--write' in sys.argv:
    for p, g in (('tools/track_tidy_extra.json', lambda j: j), ('track_tidy.json', lambda j: j['relay'])):
        j = json.load(open(p)); r = g(j); r[:] = [e for e in r if not e.get('jt')] + E; json.dump(j, open(p, 'w'), indent=0 if 'extra' in p else None, ensure_ascii=False)
