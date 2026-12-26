"""Out-and-back track that no train needs, cut at assembly (24 December 2026). Where a line runs up a piece of track and back down the same track, the part beyond the
last station a train calls at there is taken out: ends of old joins between traces, and spurs to a station that has since been put somewhere else (station_moves.py).
The turning point is kept where a train stops on it (Broad Street, Ghent, Tower ...). Plain Python: runs on the deploy machine."""
import bisect, csv, io, math
SIDE, LEAST = 30.0, 50.0
REAL = {'cp_142': (-113.81847, 52.24594)}      # line: where its trains do run past a junction and back (south of Red Deer; Brendan, 26 December 2026)
def dist(a, b): k = math.cos(math.radians(b[1])); return math.hypot((a[0] - b[0]) * k, a[1] - b[1]) * 111195

def find(l):
    """[(lo, hi)]: the chains to cut"""
    R = l['route']; cs = [p[2] for p in R]; end = cs[-1]; out = []
    called = sorted({l['stations'][r[0]]['chain'] for t in l['trips'] for r in t['stops']})
    def at(c):
        i = max(1, min(len(R) - 1, bisect.bisect_left(cs, c))); a, b = R[i - 1], R[i]; t = (c - a[2]) / ((b[2] - a[2]) or 1); return a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])
    i = 1
    while i < len(R) - 1:
        c = cs[i]; i += 1
        if c < 30 or end - c < 30 or dist(at(c - 25), at(c + 25)) > 14: continue
        L = 25.0
        while c - L > 5 and c + L < end - 5 and dist(at(c - L), at(c + L)) < SIDE: L += 12.5
        L -= 12.5
        near = min([abs(s - c) for s in called if abs(s - c) <= L + 20] + [9e9])          # the called station farthest out
        if l['key'] in REAL and dist(at(c), REAL[l['key']]) < 60: continue
        cut = L if near > L else near
        if cut >= LEAST and not (out and c - cut < out[-1][1]): out.append((c - cut, c + cut))
        while i < len(R) - 1 and cs[i] < c + L: i += 1
    return out

def apply(viz, gt=None):
    fix = {}; km = 0.0; big = []
    for l in viz['lines']:
        if not l.get('mainline') or l.get('water') or len(l.get('route') or []) < 4 or not l.get('trips'): continue
        cuts = find(l)
        if not cuts: continue
        R = l['route']; cs = [p[2] for p in R]
        def f(c, cuts=cuts):
            sh = 0.0
            for lo, hi in cuts:
                if c >= hi: sh += hi - lo
                elif c > lo: return round(lo - sh, 1)
                else: break
            return round(c - sh, 1)
        def pt(c):
            i = max(1, min(len(R) - 1, bisect.bisect_left(cs, c))); a, b = R[i - 1], R[i]; t = (c - a[2]) / ((b[2] - a[2]) or 1)
            return [round(a[0] + t * (b[0] - a[0]), 6), round(a[1] + t * (b[1] - a[1]), 6)]
        N = []; k = 0
        for p in R:
            while k < len(cuts) and p[2] > cuts[k][0]:
                if p[2] < cuts[k][1]: break
                lo, hi = cuts[k]; v = max(f(lo), N[-1][2] if N else 0.0); N.append([*pt(lo), v]); N.append([*pt(hi), round(v + 0.1, 1)]); k += 1
            if k < len(cuts) and cuts[k][0] < p[2] < cuts[k][1]: continue
            if not N or f(p[2]) > N[-1][2]: N.append([p[0], p[1], f(p[2])])
        for s in l['stations']:
            for lo, hi in cuts:
                if lo < s['chain'] < hi: s['lon'], s['lat'] = pt(lo)
            s['chain'] = f(s['chain'])
        acc = cs[-1]; l['route'] = N
        for g in l.get('segments', []): g['a'], g['b'] = f(g['a']), f(g['b'])
        l['segments'] = [g for g in l.get('segments', []) if g['b'] > g['a']]
        fix[l['key'].upper()] = (f, acc, l); km += sum(b - a for a, b in cuts) / 1000; big += [(b - a, l['key'], pt(a)) for a, b in cuts]
    if gt and fix and gt.get('trips.txt'):
        def table(fn): return list(csv.reader(io.StringIO(''.join(gt.get(fn, [])))))
        def put(fn, rows): o = io.StringIO(); csv.writer(o, lineterminator='\n').writerows(rows); gt[fn] = o.getvalue().splitlines(keepends=True)
        tr = table('trips.txt'); h = tr[0]; ri, ti, di = h.index('route_id'), h.index('trip_id'), h.index('direction_id'); of = {r[ti]: (r[ri], r[di]) for r in tr[1:] if r and r[ri] in fix}
        st = table('stop_times.txt'); h = st[0]; t2, si = h.index('trip_id'), h.index('shape_dist_traveled')
        for r in st[1:]:
            if r and r[t2] in of and r[si]:
                f, acc, _ = fix[of[r[t2]][0]]; x = float(r[si]); r[si] = f"{(f(x) if of[r[t2]][1] == '0' else f(acc) - f(acc - x)):.1f}"
        put('stop_times.txt', st)
        sh = table('shapes.txt'); out = [sh[0]]; done = set()
        for r in sh[1:]:
            rid, kind = r[0].rsplit('_', 1) if '_' in r[0] else (r[0], '')
            if rid not in fix or kind not in ('OUT', 'IN'): out.append(r); continue
            if r[0] in done: continue
            done.add(r[0]); R = fix[rid][2]['route']; T = R[-1][2]
            for n, q in enumerate(R if kind == 'OUT' else R[::-1]): out.append([r[0], f'{q[1]:.6f}', f'{q[0]:.6f}', str(n), f'{(q[2] if kind == "OUT" else T - q[2]):.1f}'])
        put('shapes.txt', out)
    big.sort(reverse=True)
    return f'{len(big)} out-and-back pieces cut on {len(fix)} lines, {km:.0f} km' + ('; the longest: ' + ', '.join(f'{k} {d / 1000:.1f} km at {p[1]:.3f} {p[0]:.3f}' for d, k, p in big[:12]) if big else '')
