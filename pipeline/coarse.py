"""The start-up track of the hosted site (Brendan, 22 Dec 2026: the page must still load at full size). make_site gives each line a simplified route, loaded at once, and keeps its full
route in a file of its own that the page fetches when the line is in view and the map is zoomed in (needDetail in page_template.html).

simplify(): Douglas-Peucker, but a point's error is its distance from where the simplified route is AT THE SAME MILEAGE, so that a train is never more than TOL out of place, not only
the track. The route points on either side of every station are kept: stations stand exactly where they did.
mixed_runs(): the stretches of a line only mixed trains use that no passenger line's track follows (drawn thinner), worked out here because it needs the full routes (the page still
works it out for itself on the single-file page). Standard library only: runs in the Pages workflow."""
import math, re
TOL = 120.0                                                        # metres
MIN_POINTS = 80                                                    # a shorter route is sent whole
_r = math.pi / 180; _t = lambda p: math.tan(math.pi / 4 + p / 2)
_n = math.log(math.cos(20 * _r) / math.cos(60 * _r)) / math.log(_t(60 * _r) / _t(20 * _r)); _F = math.cos(20 * _r) * _t(20 * _r) ** _n / _n
def _raw(lon, lat): rho = 6371008 * _F / _t(lat * _r) ** _n; th = _n * (lon + 96) * _r; return rho * math.sin(th), rho * math.cos(th)
_o = _raw(-122.5, 49.12)
def P(lon, lat): a, b = _raw(lon, lat); return a - _o[0], b - _o[1]      # the page's projection (LCC in page_template.html)

def simplify(route, chains, xy=None):
    """indices of the points to keep"""
    n = len(route); xy = xy or [P(a, b) for a, b, _ in route]; d = [q[2] for q in route]; keep = {0, n - 1}
    ds = sorted(set(chains)); i = 0
    for c in ds:                                                   # the pair of points the page interpolates a station between (along): the last with d <= c, and the next
        while i + 1 < n - 1 and d[i + 1] <= c: i += 1
        keep.add(i); keep.add(min(i + 1, n - 1))
    fixed = sorted(keep); st = list(zip(fixed, fixed[1:])); T2 = TOL * TOL
    while st:
        a, b = st.pop()
        if b - a < 2: continue
        (x0, y0), (x1, y1) = xy[a], xy[b]; d0 = d[a]; s = (d[b] - d0) or 1; ux, uy = (x1 - x0) / s, (y1 - y0) / s; w = T2; m = -1
        for k in range(a + 1, b):
            e = d[k] - d0; p = xy[k]; ex = x0 + ux * e - p[0]; ey = y0 + uy * e - p[1]; q = ex * ex + ey * ey
            if q > w: w = q; m = k
        if m >= 0: keep.add(m); st.append((a, m)); st.append((m, b))
    return sorted(keep)

_M = re.compile(r'^M\d'); _m = re.compile('mixed', re.I)
def is_mixed_only(L): return bool(L['trips']) and all(_M.match(t.get('num') or '') or _m.search(t.get('num') or '') or _m.search(t.get('name') or '') for t in L['trips'])
def mixed_runs(lines, XY):
    """{line key: [[a, b], ...]} in metres along the line: the stretches drawn thin"""
    track = [L for L in lines if L.get('mainline') and not L.get('water')]; thin = [L for L in track if is_mixed_only(L)]; tk = {L['key'] for L in thin}
    ref = next(L for L in track if len(L['route']) > 2); p, q = XY[ref['key']][:2]; u = math.dist(p, q) / max(1, abs(ref['route'][1][2] - ref['route'][0][2])) or 1
    C, CC = 120 * u, 20000 * u; fl = math.floor; W, G = set(), set()
    for L in thin:
        for x, y in XY[L['key']]:
            i, j = fl(x / CC), fl(y / CC)
            W.update((i + a, j + b) for a in (-1, 0, 1) for b in (-1, 0, 1))
    for L in track:
        if L['key'] in tk: continue
        X = XY[L['key']]; in_ = [(fl(x / CC), fl(y / CC)) in W for x, y in X]
        for i, (x, y) in enumerate(X):
            nx = i + 1 < len(X)
            if not in_[i] and not (nx and in_[i + 1]): continue
            G.add((fl(x / C), fl(y / C)))
            if nx:
                x1, y1 = X[i + 1]; m = math.ceil(math.hypot(x1 - x, y1 - y) / C)
                for k in range(1, m): G.add((fl((x + (x1 - x) * k / m) / C), fl((y + (y1 - y) * k / m) / C)))
    near = lambda x, y: any((fl(x / C) + a, fl(y / C) + b) in G for a in (-1, 0, 1) for b in (-1, 0, 1))
    out = {}
    for L in thin:
        X, R, r = XY[L['key']], L['route'], []
        N = [near(x, y) for x, y in X]; own = [(q[0][0] - 1, q[-1][0] + 260) for q in L.get('par') or []]      # beside another railway on track of its own (parallel.py): thin all the same (V588)
        for i in range(1, len(X)):
            if not any(a <= (R[i - 1][2] + R[i][2]) / 2 <= b for a, b in own) and N[i - 1] and N[i] and near((X[i - 1][0] + X[i][0]) / 2, (X[i - 1][1] + X[i][1]) / 2): continue
            a, b = R[i - 1][2], R[i][2]
            if r and r[-1][1] == a: r[-1][1] = b
            else: r.append([a, b])
        out[L['key']] = r
    return out
