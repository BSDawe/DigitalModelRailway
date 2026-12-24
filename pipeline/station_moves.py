"""Stations moved along their line at assembly (24 December 2026):
1. to their towns: station_moves.json, made by tools/town_moves.py (small towns of the United States where the printed miles left the station more than about a
   mile out). An entry holds only while the station still stands where it stood when the list was made (within 300 m); run the tool again after a step changes.
2. one place for one station: a station (one id) that two tables put at two places on the same track, 300 m or more apart, is put at one of them on both: the
   one moved in 1 or given by hand if there is one, else where the most trains call.
The track and the times are untouched. Plain Python: runs on the deploy machine."""
import bisect, csv, io, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); APART, NEAR = 300.0, 60.0
def dist(a, b): k = math.cos(math.radians((a[1] + b[1]) / 2)); return math.hypot((a[0] - b[0]) * k, a[1] - b[1]) * 111195
def nearest(R, q, c0, lim=0.05):
    """the place on the route nearest q: (chain, metres off); of several about as near, the one closest to chain c0"""
    k = math.cos(math.radians(q[1])); near = []
    for a, b in zip(R, R[1:]):
        if min(abs(a[0] - q[0]), abs(b[0] - q[0])) > lim and (a[0] - q[0]) * (b[0] - q[0]) > 0: continue
        if min(abs(a[1] - q[1]), abs(b[1] - q[1])) > lim and (a[1] - q[1]) * (b[1] - q[1]) > 0: continue
        dx, dy = (b[0] - a[0]) * k, b[1] - a[1]; l2 = dx * dx + dy * dy
        t = 0.0 if not l2 else max(0.0, min(1.0, ((q[0] - a[0]) * k * dx + (q[1] - a[1]) * dy) / l2))
        near.append((math.hypot((a[0] - q[0]) * k + t * dx, a[1] + t * dy - q[1]) * 111195, a[2] + t * (b[2] - a[2])))
    if not near: return None
    m = min(near)[0]; d, c = min((x for x in near if x[0] < m + 150), key=lambda x: abs(x[1] - c0)); return c, d
def at(R, cs, c):
    i = max(1, min(len(R) - 1, bisect.bisect_left(cs, c))); a, b = R[i - 1], R[i]; t = max(0, min(1, (c - a[2]) / ((b[2] - a[2]) or 1)))
    return round(a[0] + t * (b[0] - a[0]), 6), round(a[1] + t * (b[1] - a[1]), 6)

def apply(viz, gt=None, list_=None):
    p = os.path.join(HERE, 'station_moves.json'); M = {}
    for m in (list_ if list_ is not None else json.load(open(p)) if os.path.exists(p) else []): M.setdefault((m[0], m[1]), []).append(m)
    moved = {}; keys = {}; n = [0, 0]; old = 0; said = []
    def put_at(l, s, c, cs):
        s['chain'] = round(c, 1); s['lon'], s['lat'] = at(l['route'], cs, c); moved[s['gid']] = (s['lon'], s['lat']); keys[l['key'].upper()] = l
    fixed = {}
    for l in viz['lines']:
        if not any(k[0] == l['key'] for k in M): continue
        cs = [q[2] for q in l['route']]; todo = []
        for s in l['stations']:
            for m in M.get((l['key'], s['gid']), []):
                if dist((s['lon'], s['lat']), m[2:4]) < 300:
                    b = nearest(l['route'], m[4:6], s['chain'])
                    if b and b[1] < 150: todo.append((s, b[0], m)); break
            else: old += (l['key'], s['gid']) in M
        new = {id(s): c for s, c, _ in todo}; S = sorted(l['stations'], key=lambda s: s['chain']); ch = [new.get(id(s), s['chain']) for s in S]
        if any(b < a for a, b in zip(ch, ch[1:])): said.append(l['key'] + ' out of order: left'); continue
        for s, c, m in todo: put_at(l, s, c, cs); fixed.setdefault(s['gid'], (s['lon'], s['lat'])); n[0] += 1
    G = {}
    for l in viz['lines']:
        if l.get('mainline') and not l.get('water'):
            calls = {}
            for t in l['trips']:
                for r in t['stops']: calls[r[0]] = calls.get(r[0], 0) + 1
            for i, s in enumerate(l['stations']): G.setdefault(s['gid'], []).append((l, s, calls.get(i, 0)))
    for gid, v in G.items():
        if len(v) < 2 or max(dist((a[1]['lon'], a[1]['lat']), (v[0][1]['lon'], v[0][1]['lat'])) for a in v) < APART: continue
        P = []                                                           # the places, with their weight
        for l, s, c in v:
            for q in P:
                if dist(q[0], (s['lon'], s['lat'])) < 100: q[1] += c; break
            else: P.append([(s['lon'], s['lat']), c + 1])
        if gid in fixed:
            for q in P: q[1] += 1e6 * (dist(q[0], fixed[gid]) < 100)
        P.sort(key=lambda q: -q[1])
        for l, s, c in v:
            if dist((s['lon'], s['lat']), P[0][0]) < APART: continue
            cs = [q[2] for q in l['route']]; b = nearest(l['route'], P[0][0], s['chain'])
            if not b or b[1] > NEAR: continue                              # another track: two places it is
            lo = max((x['chain'] for x in l['stations'] if x['chain'] < s['chain']), default=-1); hi = min((x['chain'] for x in l['stations'] if x['chain'] > s['chain']), default=9e9)
            if not lo + 100 < b[0] < hi - 100: said.append(f"{l['key']} {s['name']}: {dist((s['lon'], s['lat']), P[0][0]) / 1000:.1f} km, past the next station"); continue
            if s['chain'] < 1 or s['chain'] > cs[-1] - 1: continue           # the end of a line stays
            put_at(l, s, b[0], cs); n[1] += 1
    if gt and gt.get('stops.txt') and keys:
        def table(fn): return list(csv.reader(io.StringIO(''.join(gt.get(fn, [])))))
        def put(fn, rows): o = io.StringIO(); csv.writer(o, lineterminator='\n').writerows(rows); gt[fn] = o.getvalue().splitlines(keepends=True)
        sp = table('stops.txt')
        for r in sp[1:]:
            if r and r[0] in moved: r[2], r[3] = f'{moved[r[0]][1]:.6f}', f'{moved[r[0]][0]:.6f}'
        put('stops.txt', sp)
        tr = table('trips.txt'); h = tr[0]; ri, ti, di = h.index('route_id'), h.index('trip_id'), h.index('direction_id'); of = {r[ti]: (r[ri], r[di]) for r in tr[1:] if r and r[ri] in keys}
        st = table('stop_times.txt'); h = st[0]; t2, g2, si = h.index('trip_id'), h.index('stop_id'), h.index('shape_dist_traveled'); C = {k: ({s['gid']: s['chain'] for s in l['stations']}, l['route'][-1][2]) for k, l in keys.items()}
        for r in st[1:]:
            if r and r[t2] in of and r[si]:
                m, L = C[of[r[t2]][0]]
                if r[g2] in m: r[si] = f"{(m[r[g2]] if of[r[t2]][1] == '0' else L - m[r[g2]]):.1f}"
        put('stop_times.txt', st)
    return f'{n[0]} to their towns, {n[1]} to the one place of a station two tables put apart' + (f'; {old} entries of station_moves.json out of date (tools/town_moves.py)' if old else '') + (f'; {len(said)} left: ' + '; '.join(said) if said else '')
