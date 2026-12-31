"""Two railways side by side are both drawn (Brendan, 22 December 2026: the Wabash disappeared beside the Illinois Terminal west of Decatur).

The line builders do not draw track twice: a stretch within 20 m of track already drawn is marked owner 'none'. That also hid a railway running beside
another one. Here, at assembly, such a stretch is drawn again where its own railway's track is not drawn there and the other railway's lies clearly apart:
at least RUN metres long, half of it APART m away or more and nine tenths of it NEAR m or more (track really shared comes from one trace and matches to a
metre or two; the same track from two traces wanders across). A shorter stretch counts too where the line's own track is drawn at both its ends (V588).
Beside an interurban, which never shared, 2.5 m is enough. SKIP: paired track.
Lines so close cover each other at most zooms, so each line of the restored railway gets 'par', [distance, metres right (+) or left (-) of the other
track, taper 0 - 1] every STEP m along the pair; the page moves track and trains up to 3 px to that side when the real distance is less than that."""
import math
from doubles import _gaps
RUN, APART, NEAR, STEP = 800, 8.0, 4.0, 250
INTER = {'it'}
SKIP = {frozenset(('wp', 'sp'))}                                      # the Western Pacific - Southern Pacific paired track, Weso - Alazon
GUEST = {'monon_lv': 30800.0, 'erie_002': 32300.0}      # line: to this distance it is a guest on another railway's dashed track (the C. & W. I.), drawn by its sister line: not to be drawn again
KY = 111195.0; C = 0.004
cell = lambda x, y: (int(x // C), int(y // C))

def _at(R, a, b, step):
    """points every step m on a route between chainages a and b: lon, lat, chainage, direction (east, north)"""
    out = []; c = a; i = 0
    while c <= b and i < len(R) - 1:
        p, q = R[i], R[i + 1]
        if q[2] <= c and i < len(R) - 2: i += 1; continue
        l = (q[2] - p[2]) or 1; f = min(1, max(0, (c - p[2]) / l)); k = math.cos(math.radians(p[1]))
        out.append((p[0] + f * (q[0] - p[0]), p[1] + f * (q[1] - p[1]), c, (q[0] - p[0]) * k, q[1] - p[1])); c += step
    return out

def _owner(L, d):
    """as the page: the first segment that covers the point"""
    for s in L.get('segments', []):
        if s['a'] <= d <= s['b']: return 'est' if s.get('est') else s['owner']
    return L.get('owner') or L['key']

def _own(L, d):
    """whose track the line runs on, hidden or not"""
    for s in L.get('segments', []):
        if s['owner'] != 'none' and s['a'] <= d <= s['b']: return 'est' if s.get('est') else s['owner']
    return L.get('owner')

class _Drawn:
    def __init__(self, want): self.want, self.G = want, {}
    def add(self, R, a, b, owner, key):
        for p, q in zip(R, R[1:]):
            if q[2] <= a or p[2] >= b or owner is None: continue
            u, v = max(a, p[2]), min(b, q[2]); l = (q[2] - p[2]) or 1; f = lambda c: (p[0] + (q[0] - p[0]) * (c - p[2]) / l, p[1] + (q[1] - p[1]) * (c - p[2]) / l)
            P, Q = f(u), f(v); n = int(max(abs(P[0] - Q[0]), abs(P[1] - Q[1])) / 0.003) + 1
            for c in {cell(P[0] + (Q[0] - P[0]) * j / n, P[1] + (Q[1] - P[1]) * j / n) for j in range(n + 1)}:
                if c in self.want: self.G.setdefault(c, []).append((P, Q, owner, key))
    def near(self, p, far):
        """owner -> (distance, metres right of it along p's direction)"""
        kx = KY * math.cos(math.radians(p[1])); x, y = cell(p[0], p[1]); best = {}
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for a, b, o, _ in self.G.get((x + i, y + j), ()):
                    ax, ay, bx, by = (a[0] - p[0]) * kx, (a[1] - p[1]) * KY, (b[0] - p[0]) * kx, (b[1] - p[1]) * KY
                    l = (bx - ax) ** 2 + (by - ay) ** 2; t = max(0, min(1, -(ax * (bx - ax) + ay * (by - ay)) / l)) if l else 0
                    ex, ey = ax + t * (bx - ax), ay + t * (by - ay); d = math.hypot(ex, ey)
                    if d < best.get(o, (far,))[0]:
                        h = math.hypot(p[3], p[4]) or 1; best[o] = (d, -(ex * p[4] - ey * p[3]) / h)   # right of travel (east, north) is (north, -east)
        return best

def _runs(P, gap):
    out = []
    for p in P:
        if out and p[2] - out[-1][-1][2] <= gap: out[-1].append(p)
        else: out.append([p])
    return out

def apply(viz):
    LL = [L for L in viz['lines'] if L.get('mainline') and not L.get('water')]
    hid = {L['key']: [p for s in L.get('segments', []) if s['owner'] == 'none' for p in _at(L['route'], s['a'], s['b'], 100.0)] for L in LL}
    want = {(x + i, y + j) for P in hid.values() for p in P for x, y in [cell(p[0], p[1])] for i in (-1, 0, 1) for j in (-1, 0, 1)}
    D = _Drawn(want)
    for L in LL:
        cuts = sorted({L['route'][0][2], L['route'][-1][2]} | {c for s in L.get('segments', []) for c in (s['a'], s['b'])})
        for a, b in zip(cuts, cuts[1:]):
            o = _owner(L, (a + b) / 2)
            if o not in ('none', 'est', 'water'): D.add(L['route'], a, b, o, L['key'])
    rep = {}; pairs = {('rock', 'nyc')}                               # drawn by its own step (ri_build): only moved aside here
    for L in LL:
        found = []
        for p in hid[L['key']]:
            if p[2] < GUEST.get(L['key'], 0): continue
            own = _own(L, p[2]); b = D.near(p, 40.0)
            if own in ('est', None) or own in b and b[own][0] < 20: continue
            b = {o: v for o, v in b.items() if o != own}
            if not b: continue
            o = min(b, key=lambda x: b[x][0])
            if frozenset((own, o)) not in SKIP: found.append((own, o, p[2], b[o][0]))
        for pr in sorted({(f[0], f[1]) for f in found}):
            for r in _runs([f for f in found if (f[0], f[1]) == pr], 250):   # 250: another railway crossing the pair does not cut it in two
                e = sorted(f[3] for f in r); a, b = r[0][2] - 60, r[-1][2] + 60; m = e[len(e) // 2]
                side = lambda d: any(x['owner'] == pr[0] and x['a'] <= d <= x['b'] for x in L['segments']) and _owner(L, d) == pr[0]
                if (b - a < RUN and not (b - a >= 200 and side(a - 150) and side(b + 150))) or not (m >= 2.5 if set(pr) & INTER else m >= APART and e[len(e) // 10] >= NEAR): continue
                new = []
                for s in L['segments']:
                    if s['owner'] != 'none' or s['b'] <= a or s['a'] >= b: new.append(s); continue
                    if s['a'] < a: new.append(dict(s, b=round(a, 1)))
                    if s['b'] > b: new.append(dict(s, a=round(b, 1)))
                L['segments'] = new; D.add(L['route'], a, b, pr[0], L['key']); pairs.add(pr); rep[pr] = rep.get(pr, 0) + b - a
    for L in LL:                                                      # slits left between a restored stretch and the next: up to 150 m hidden between two pieces of the line's own track
        S = L.get('segments') or []; keep = []
        for x in S:
            if x['owner'] == 'none' and x['b'] - x['a'] <= 150:
                u, v = _owner(L, x['a'] - 1), _owner(L, x['b'] + 1)
                if u == v == _own(L, (x['a'] + x['b']) / 2) and u not in ('none', 'est', None) and any(p == u for p, _ in pairs): continue
            keep.append(x)
        if len(keep) < len(S): L['segments'] = keep
    n = 0
    for L in LL:                                                      # the sideways nudge
        L.pop('par', None); mine = {o for o in {s['owner'] for s in L.get('segments', [])} | {L.get('owner')} if any(o == a for a, _ in pairs)}
        if not mine: continue
        out = []
        for a, o in sorted(q for q in pairs if q[0] in mine):
            if (o, a) in pairs and o < a: continue                     # of two railways only one is moved
            P = []
            for p in _at(L['route'], L['route'][0][2], L['route'][-1][2], float(STEP)):
                if cell(p[0], p[1]) not in want or _own(L, p[2]) != a: continue
                h = D.near(p, 100.0).get(o)
                if h: P.append((p[0], p[1], p[2], h[1]))
            for r in _runs(P, 1000):
                x, y = r[0][2], r[-1][2]
                if y - x >= 2000: out.append([[round(p[2]), round(p[3], 1), round(min(1, (p[2] - x) / 750, (y - p[2]) / 750), 2)] for p in r])
        if out: L['par'] = sorted(out); n += 1
    for L in viz['lines']:                                            # set by the line's own step (the H.&M. beside the Pennsylvania, Grove Street - Journal Square)
        h = L.pop('par_hand', None)
        if h: L['par'] = sorted((L.get('par') or []) + h); n += 1
    return rep, n
