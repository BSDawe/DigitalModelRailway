"""Terminal approaches drawn on one hand-traced track (applied at assembly, after track_fixes; 18 December 2026).

Every line that starts or ends at one of these terminals has its route between the terminal and the point where it passes the end of one of the
trace's approach tracks replaced by the path over the trace, so all railways share one drawing of the approach. Chains along the rest of the route
are shifted (stations and owner segments with them); stations inside the replaced stretch are mapped along it in proportion. The GTFS shapes keep
the steps' own geometry.

Boston North Station: Brendan's trace (traces/bm/boston_north_brendan.geojson, 18 Dec 2026).
"""
import heapq, json, math, os

HERE = os.path.dirname(os.path.abspath(__file__))
TERMINALS = {'CP_BOSTON_NORTH': os.path.join(HERE, 'traces', 'bm', 'boston_north_brendan.geojson'),
             'NYC_CHICAGO_CENTRAL_ILL': os.path.join(HERE, 'traces', 'ic', 'central_station_steam.geojson')}   # the Big Four and Michigan Central trains on the steam / diesel track, not the electric one (Brendan, 18 Dec 2026)
REACHES = {'NYC_CHICAGO_CENTRAL_ILL': 26000.0}
DRAWN_BY = {'NYC_CHICAGO_CENTRAL_ILL': 'onmc006'}     # this line draws the track; the others do not draw it again
TERM = {'CP_BOSTON_NORTH': (-71.0623418, 42.3658329), 'NYC_CHICAGO_CENTRAL_ILL': (-87.622271, 41.867509)}   # North Station: the station end of Brendan's trace
REACH = 6000.0      # metres of route from the terminal searched for the approach end
NEAR = 80.0         # the route passes an approach end within this distance

def _m(a, b):
    k = math.cos(math.radians((a[1] + b[1]) / 2))
    return math.hypot((a[0] - b[0]) * 111320 * k, (a[1] - b[1]) * 110540)

def _net(path):
    lines = [[tuple(p) for p in f['geometry']['coordinates']] for f in json.load(open(path))['features']]
    # T-junctions: a line end that falls on another line's interior becomes a vertex there
    for i, L in enumerate(lines):
        for e in (L[0], L[-1]):
            for j, M in enumerate(lines):
                if i == j or min(_m(e, M[0]), _m(e, M[-1])) < 15: continue
                best = None
                for k in range(len(M) - 1):
                    a, b = M[k], M[k + 1]; dx, dy = b[0] - a[0], b[1] - a[1]
                    t = max(0, min(1, ((e[0] - a[0]) * dx + (e[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
                    q = (a[0] + t * dx, a[1] + t * dy); d = _m(e, q)
                    if best is None or d < best[0]: best = (d, k, q)
                if best and best[0] < 25:
                    M.insert(best[1] + 1, e)
    G = {}                                           # plain adjacency (the deploy has no networkx)
    def add(a, b):
        if a != b: G.setdefault(a, {})[b] = _m(a, b); G.setdefault(b, {})[a] = _m(a, b)
    for L in lines:
        for a, b in zip(L, L[1:]): add(a, b)
    nodes = list(G)
    for a in nodes:                                  # ends that meet within a few metres
        for b in nodes:
            if a < b and _m(a, b) < 15 and b not in G[a]: add(a, b)
    ends = [n for n in G if len(G[n]) == 1]
    return G, ends

def _path(G, a, b):
    d, prev, q = {a: 0.0}, {}, [(0.0, a)]
    while q:
        c, u = heapq.heappop(q)
        if u == b: break
        if c > d[u]: continue
        for v, w in G[u].items():
            if c + w < d.get(v, 1e18): d[v] = c + w; prev[v] = u; heapq.heappush(q, (c + w, v))
    out = [b]
    while out[-1] != a: out.append(prev[out[-1]])
    return out[::-1]

def apply(viz):
    done = []
    for gid, path in TERMINALS.items():
        G, ends = _net(path)
        for L in viz.get('lines', []):
            st = L.get('stations') or []; r = L.get('route') or []
            hits = [s for s in st if s.get('gid') == gid]
            if len(r) < 3 or L['key'] == DRAWN_BY.get(gid): continue
            term = TERM[gid]                         # the station at the trace's terminal end, for every line (a route may reach it without the station: through track)
            for at_start in (True, False):
                if at_start and _m(r[0], term) > 300: continue
                if not at_start and _m(r[-1], term) > 300: continue
                R = r if at_start else [[p[0], p[1], r[-1][2] - p[2]] for p in reversed(r)]
                # the approach end the route passes farthest out (within REACH of the terminal)
                pick = None
                for i in range(len(R) - 1):
                    if R[i][2] - R[0][2] > REACHES.get(gid, REACH): break
                    a, b = R[i], R[i + 1]
                    for e in ends:
                        if _m(e, term) < 300: continue
                        k = math.cos(math.radians(e[1])); dx, dy = (b[0] - a[0]) * k, b[1] - a[1]
                        t = max(0.0, min(1.0, (((e[0] - a[0]) * k) * dx + (e[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1)))
                        q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
                        if _m(q, e) < NEAR: pick = (i, e, q, a[2] + t * (b[2] - a[2]))
                if not pick: continue
                i, e, q, cq = pick
                R = R[:i + 1] + [[q[0], q[1], cq]] + R[i + 1:]; i += 1
                t0 = term
                way = _path(G, t0, e)
                new = list(way) + [tuple(R[i][:2])]
                ch = [R[0][2]]
                for a, b in zip(new, new[1:]): ch.append(ch[-1] + _m(a, b))
                c0, c1, n1 = R[0][2], R[i][2], ch[-1]
                newR = [[p[0], p[1], round(c, 1)] for p, c in zip(new[:-1], ch[:-1])] + [[p[0], p[1], round(p[2] - c1 + n1, 1)] for p in R[i:]]
                def mp(c):                          # old chain (in R's direction) -> new
                    if c <= c0: return c
                    if c <= c1: return c0 + (c - c0) * (n1 - c0) / ((c1 - c0) or 1)
                    return c - c1 + n1
                if at_start:
                    f = mp; L['route'] = newR
                else:
                    tot, ntot = r[-1][2], newR[-1][2]
                    f = lambda c, tot=tot, ntot=ntot: ntot - mp(tot - c)
                    L['route'] = [[p[0], p[1], round(ntot - p[2], 1)] for p in reversed(newR)]
                for s in st:
                    if 'chain' in s: s['chain'] = round(f(s['chain']), 1)
                for sg in L.get('segments', []):
                    a, b = f(sg['a']), f(sg['b']); sg['a'], sg['b'] = round(min(a, b), 1), round(max(a, b), 1)
                if gid in DRAWN_BY: L.setdefault('segments', []).insert(0, {'owner': 'none', 'a': 0.0, 'b': round(n1, 1)} if at_start else {'owner': 'none', 'a': round(ntot - n1, 1), 'b': ntot})
                for s in hits: s['lon'], s['lat'] = term
                done.append(L['key'])
    return done

# A line ending a short way from a union station it shares: its route carried on to the station (a straight piece, the last few hundred metres).
EXTEND = {'nycust091': 'BM_NORTH_ADAMS_MA'}    # NYC Table 91 into North Adams Union Station (B&M; Brendan, 18 Dec 2026)

def extend(viz):
    done = []
    for L in viz.get('lines', []):
        gid = EXTEND.get(L['key'])
        if not gid: continue
        r = L['route']; st = [s for s in L['stations'] if s.get('gid') == gid]
        if not st: continue
        own = [s for M in viz['lines'] if M is not L for s in M['stations'] if s.get('gid') == gid]
        if not own: continue
        p = (own[0]['lon'], own[0]['lat'])            # the owning railway's point for the station
        for at_end in (True, False):
            q = r[-1] if at_end else r[0]
            d = _m(q, p)
            if not (5 < d < 400): continue
            if at_end:
                r.append([p[0], p[1], round(r[-1][2] + d, 1)])
                for s in st: s['chain'] = r[-1][2]; s['lon'], s['lat'] = p
            else:
                for x in r: x[2] = round(x[2] + d, 1)
                for s in L['stations']: s['chain'] = round(s['chain'] + d, 1)
                for sg in L.get('segments', []): sg['a'] = round(sg['a'] + d, 1); sg['b'] = round(sg['b'] + d, 1)
                r.insert(0, [p[0], p[1], 0.0])
                for s in st: s['chain'] = 0.0; s['lon'], s['lat'] = p
            done.append(L['key']); break
    return done

# Stations whose earlier point was some hundred metres short of the building: lines that ended there are carried on (V540). Denver: the tracks behind Union Station; Salt Lake City: the Rio Grande depot, 300 South, on the Rio Grande's station track
STATIONS = {'ATSF_TULSA_OK': [(-95.984322, 36.161189), (-95.98455, 36.16000), (-95.98560, 36.15895), (-95.990954, 36.157001)], 'UP_DENVER_CO': [(-104.994913, 39.757822), (-104.9972, 39.7560), (-105.0005, 39.7535)], 'WP_SALT_LAKE_CITY_UT': [(-111.905513, 40.766894), (-111.90549, 40.76649), (-111.90545, 40.76397), (-111.905443, 40.762647)]}
STATION_OWN = {'ATSF_TULSA_OK': 'atsf', 'UP_DENVER_CO': 'union', 'WP_SALT_LAKE_CITY_UT': None}          # None: another line draws it (the Rio Grande's)
def stations(viz):
    done = []; drawn = set()
    for L in viz['lines']:
        for gid, W in STATIONS.items():
            S = [s for s in L['stations'] if s['gid'] == gid]; r = L['route']
            if not S or not r or len(r[0]) < 3: continue
            for end in (0, -1):
                if _m(r[end], W[0]) > 40: continue
                n = [0.0]
                for a, b in zip(W, W[1:]): n.append(n[-1] + _m(a, b))
                own = STATION_OWN[gid] if gid not in drawn and STATION_OWN[gid] else 'none'; drawn.add(gid); d = round(n[-1], 1)
                if end: c = r[-1][2]; r += [[p[0], p[1], round(c + x, 1)] for p, x in zip(W[1:], n[1:])]; seg = dict(owner=own, a=c, b=round(c + d, 1)); at = c + d
                else:
                    for p in r: p[2] = round(p[2] + d, 1)
                    for s in L['stations']: s['chain'] = round(s['chain'] + d, 1)
                    for g in L.get('segments', []): g['a'] = round(g['a'] + d, 1); g['b'] = round(g['b'] + d, 1)
                    r[:0] = [[p[0], p[1], round(d - x, 1)] for p, x in zip(W[::-1], n[::-1])][:-1]; seg = dict(owner=own, a=0.0, b=d); at = 0.0
                L.setdefault('segments', []).insert(0, seg)
                for s in S: s['lon'], s['lat'] = W[-1]; s['chain'] = round(at, 1)
                done.append(L['key']); break
    return done

# Washington (Brendan, 23 Dec 2026): one line in, from the B. & O. / Pennsylvania junction (C Tower) to Union Station, for every railway, in the joint colour (the Washington Terminal Company's track, owned by the two).
# A route may run through the station (the B. & O.'s trains reverse there): each side of it is done.
WASHINGTON = ('CN_WASHINGTON_UNION_D_C', [(-77.0023, 38.9081), (-77.0026, 38.9073), (-77.0037, 38.9042), (-77.0042, 38.9027), (-77.0044, 38.9019), (-77.0046, 38.9011), (-77.0055, 38.8987), (-77.0058, 38.8983), (-77.006271, 38.897568)])
def washington(viz):
    gid, W = WASHINGTON; done = []; wl = [0.0]
    for a, b in zip(W, W[1:]): wl.append(wl[-1] + _m(a, b))
    n = wl[-1]
    for L in viz.get('lines', []):
        for side in (0, 1):                                                   # 0: the way in, by chain; 1: the way out
            s = next((s for s in L.get('stations') or [] if s.get('gid') == gid), None); r = L.get('route') or []
            if not s or len(r) < 3: break
            cs = s['chain']; near = [p for p in r if (cs - 1900 < p[2] < cs - 300 if side == 0 else cs + 300 < p[2] < cs + 1900)]
            if not near: continue
            j = min(near, key=lambda p: _m(p, W[0]))
            if _m(j, W[0]) > 90: continue
            cj = j[2]; old = abs(cs - cj); new = _m(j, W[0]) + n; e = new - old   # the stretch grows by e
            f = (lambda c: c if c <= cj else c + e if c >= cs else cj + (c - cj) * new / old) if side == 0 else (lambda c: c if c <= cs else c + e if c >= cj else cs + (c - cs) * new / old)
            if side == 0: mid = [[*p, round(cj + new - n + w, 1)] for p, w in zip(W, wl)]; R = [p for p in r if p[2] <= cj] + mid + [[p[0], p[1], round(f(p[2]), 1)] for p in r if p[2] > cs + 1]
            else: mid = [[*p, round(cs + n - w, 1)] for p, w in zip(W[::-1], wl[::-1])]; R = [p for p in r if p[2] < cs - 1] + mid + [[p[0], p[1], round(f(p[2]), 1)] for p in r if p[2] >= cj]
            L['route'] = R
            for x in L['stations']: x['chain'] = round(f(x['chain']), 1)
            for g in L.get('segments') or []: g['a'], g['b'] = round(f(g['a']), 1), round(f(g['b']), 1)
            s['lon'], s['lat'] = W[-1]
            a, b = sorted((s['chain'], mid[0][2] if side == 0 else mid[-1][2])); L.setdefault('segments', []).insert(0, dict(owner='none' if done else 'union', a=a, b=b)); done.append(L['key'])
    return done

LA_GID, LA_JCT = 'UP_LOS_ANGELES_CA', (-118.230580, 34.061950)      # Los Angeles: from where the lines come together to the Union Station it is joint track (Brendan, 26 December 2026)
def los_angeles(viz):
    done = []
    for L in viz.get('lines', []):
        r = L.get('route') or []
        if L.get('water') or not L.get('mainline') or len(r) < 3: continue
        for s in [s for s in L['stations'] if s.get('gid') == LA_GID]:
            best = None
            for a, b in zip(r, r[1:]):
                if abs(a[2] - s['chain']) > 1500: continue
                k = math.cos(math.radians(34.06)); x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y
                t = max(0., min(1., ((LA_JCT[0] - a[0]) * k * x + (LA_JCT[1] - a[1]) * y) / m)) if m else 0.
                d = _m((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), LA_JCT)
                if best is None or d < best[0]: best = (d, a[2] + t * (b[2] - a[2]))
            if not best or best[0] > 40: continue
            lo, hi = sorted((s['chain'], best[1])); L.setdefault('segments', []).insert(0, dict(owner='none' if done else 'union', a=round(lo - 5, 1), b=round(hi, 1))); done.append(L['key'])
    return done
