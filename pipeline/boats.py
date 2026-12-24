"""The boat lines at assembly (24 December 2026), before the other passes:
- off the land: the stretches in boat_fixes.json (made by tools/boats_afloat.py) replace the parts of a boat's way that crossed land on the map's present water;
- true miles (Brendan, 23 December 2026: ripe): most boat steps measured distance on the map projection, 10 to 32 per cent too long in the east. Every
  boat line is measured again on the ground, and its stations' chains, its miles and its GTFS shape distances follow. Times are untouched.
Plain Python: runs on the deploy machine."""
import bisect, csv, hashlib, io, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); MI = 1609.344
def sig(route): return hashlib.sha1(json.dumps([[p[0], p[1]] for p in route]).encode()).hexdigest()[:10]
def dist(a, b):
    k = math.pi / 180; h = math.sin((b[1] - a[1]) * k / 2) ** 2 + math.cos(a[1] * k) * math.cos(b[1] * k) * math.sin((b[0] - a[0]) * k / 2) ** 2
    return 2 * 6371008.8 * math.asin(math.sqrt(h))

def raw_routes():
    """the boat lines as the steps left them (for tools/boats_afloat.py)"""
    import build
    out = {}
    for s in build.STEPS:
        for k, L in ((build.load_part(s['name']) or {}).get('lines_set') or {}).items():
            if L.get('water'): out[k] = dict(route=L['route'], stations=L['stations'])
            else: out.pop(k, None)
    return out

def interp(xs, ys, x):
    if x <= xs[0]: return ys[0]
    if x >= xs[-1]: return ys[-1]
    i = bisect.bisect_right(xs, x); a, b = xs[i - 1], xs[i]
    return ys[i] if b == a else ys[i - 1] + (ys[i] - ys[i - 1]) * (x - a) / (b - a)

def apply(viz, gt):
    p = os.path.join(HERE, 'boat_fixes.json'); F = json.load(open(p)) if os.path.exists(p) else {}; moved = 0; stale = []; maps = {}
    for L in viz.get('lines', []):
        if not L.get('water') or len(L.get('route') or []) < 2: continue
        R = [list(q[:3]) for q in L['route']]; old = [q[2] for q in R]; fx = F.get(L['key'])
        if fx and fx['sig'] != sig(L['route']): stale.append(L['key']); fx = None
        N = []                                                            # new points, each with the old chain it stands for
        def at(c): return [interp(old, [q[0] for q in R], c), interp(old, [q[1] for q in R], c), c]
        i = 0
        for a, b, pts in (fx['fix'] if fx else []):
            while i < len(R) and R[i][2] < a - 0.05: N.append(R[i]); i += 1
            A, B = at(a), at(b); N.append(A); run = [A] + [[x, y, 0] for x, y in pts] + [B]; d = [0.0]
            for u, v in zip(run, run[1:]): d.append(d[-1] + dist(u, v))
            N += [[u[0], u[1], a + (b - a) * q / (d[-1] or 1)] for u, q in zip(run[1:-1], d[1:-1])] + [B]; moved += 1
            while i < len(R) and R[i][2] <= b + 0.05: i += 1
        N += R[i:]; c = 0.0; oc, nc, out = [], [], []
        for j, q in enumerate(N):
            if j: 
                s = dist(N[j - 1], q)
                if s < 0.05 and j < len(N) - 1: continue
                c += s
            out.append([round(q[0], 6), round(q[1], 6), round(c, 1)]); oc.append(q[2]); nc.append(c)
        f = lambda x, oc=oc, nc=nc: round(interp(oc, nc, x), 1)
        for s in L['stations']:
            for m in ('mile', 'lmile'):
                if isinstance(s.get(m), (int, float)) and abs(s[m] * MI - s['chain']) < 0.01 * s['chain'] + 200: s[m] = round(f(s['chain']) / MI, 1)
            s['chain'] = f(s['chain'])
        for g in L.get('segments', []): g['a'], g['b'] = f(g['a']), f(g['b'])
        L['route'] = out; maps[L['key'].upper()] = (f, old[-1], out)
    def table(fn): return list(csv.reader(io.StringIO(''.join(gt.get(fn, [])))))
    def put(fn, rows):
        o = io.StringIO(); w = csv.writer(o, lineterminator='\n'); w.writerows(rows); gt[fn] = o.getvalue().splitlines(keepends=True)
    if gt.get('trips.txt'):
        tr = table('trips.txt'); h = tr[0]; ri, ti, di = h.index('route_id'), h.index('trip_id'), h.index('direction_id'); of = {r[ti]: (r[ri], r[di]) for r in tr[1:] if r and r[ri] in maps}
        st = table('stop_times.txt'); h = st[0]; t2, si = h.index('trip_id'), h.index('shape_dist_traveled')
        for r in st[1:]:
            if r and r[t2] in of and r[si]:
                k, d = of[r[t2]]; f, acc, _ = maps[k]; x = float(r[si]); r[si] = f'{(f(x) if d == "0" else f(acc) - f(acc - x)):.1f}'
        put('stop_times.txt', st)
        sh = table('shapes.txt'); out = [sh[0]]; done = set()
        for r in sh[1:]:
            rid, kind = r[0].rsplit('_', 1) if '_' in r[0] else (r[0], '')
            if rid not in maps or kind not in ('OUT', 'IN'): out.append(r); continue
            if r[0] in done: continue
            done.add(r[0]); R = maps[rid][2]; T = R[-1][2]
            for n, q in enumerate(R if kind == 'OUT' else R[::-1]): out.append([r[0], f'{q[1]:.6f}', f'{q[0]:.6f}', str(n), f'{(q[2] if kind == "OUT" else T - q[2]):.1f}'])
        put('shapes.txt', out)
    return f'{len(maps)} lines measured on the ground, {moved} stretches moved off the land' + (f'; fixes out of date, run tools/boats_afloat.py: {" ".join(stale)}' if stale else '')
