"""Untidy track put right at assembly, by a list (track_tidy.json; Version 508, Brendan, 24 December 2026: "a whole system scan for track duplicates, misleading spurs, unclean junctions"). Called after track_fixes.
tools/track_scan.py finds the places; what is done about each was decided by the printed miles, by whether trains call there, and by eye. Three kinds of entry:
  relay     a line put on other points between two of its own: a wye curve that was on file and not used, a run out to a misplaced station or a loose siding and back, a sideways jog between two traces
  corridor  one railway's track drawn two or three times from different traces: every line that passes both ends is put on the one track
  heal      after that, track that only a moved line had been drawing is drawn by another line that uses it
An entry that no longer fits (a line rebuilt, a new trace) is left alone and reported. Plain Python: runs on the deploy machine."""
import json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); KY = 111195.0
D = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(b[1])), a[1] - b[1]) * KY

def near(R, p, hint=None, reach=4000.0):
    """the route's point nearest p (near the chain hint, where the line passes a place twice): metres off, chain"""
    k = math.cos(math.radians(p[1])); best = (9e9, 0.0); w = 0.02
    for a, b in zip(R, R[1:]):
        if hint is not None and (b[2] < hint - reach or a[2] > hint + reach): continue
        if min(a[1], b[1]) > p[1] + w or max(a[1], b[1]) < p[1] - w or min(a[0], b[0]) > p[0] + w or max(a[0], b[0]) < p[0] - w: continue
        x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0.0, min(1.0, ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0.0
        d = math.hypot((a[0] + t * (b[0] - a[0]) - p[0]) * k, a[1] + t * (b[1] - a[1]) - p[1]) * KY
        if hint is not None: d += abs(a[2] + t * (b[2] - a[2]) - hint) * 1e-3                      # the nearer pass wins
        if d < best[0] - 1e-6: best = (d, a[2] + t * (b[2] - a[2]))
    return best

def relay(L, a, b, pts, ha=None, hb=None, tol=30.0, station=None, own=None, est=None, clear=None):
    R = L['route']; (da, ca), (db, cb) = near(R, a, ha), near(R, b, hb)
    if max(da, db) > tol + 4 or cb - ca < 5: return False
    P = [a] + pts + [b]; new = []; c = ca; q = None
    for p in P:
        if q:
            s = D(p, q)
            if s < 0.5: continue
            c += s
        q = p; new.append([round(p[0], 6), round(p[1], 6), round(c, 1)])
    d = c - cb; f = lambda x: x if x <= ca else x + d if x >= cb else ca + (x - ca) * (c - ca) / (cb - ca)
    L['route'] = [p for p in R if p[2] < ca - 1] + new + [[p[0], p[1], round(p[2] + d, 1)] + list(p[3:]) for p in R if p[2] > cb + 1]
    for s in L['stations']:
        x = s['chain']
        if ca - 1 <= x <= cb + 1:
            if station and s['gid'] == station[0]: s['lon'], s['lat'] = station[1]
            e, y = near(new, (s['lon'], s['lat'])); y = near(L['route'], (s['lon'], s['lat']), x, 6000.0)[1] if e > 60 else y; s['chain'] = round(y, 1)
        else: s['chain'] = round(f(x), 1)
    for s in L.get('segments', []): s['a'], s['b'] = round(f(s['a']), 1), round(f(s['b']), 1)
    if clear: L['segments'] = [s for s in L['segments'] if not (s.get('est') and s['a'] >= ca - 60 and s['b'] <= c + 60)]      # the dashed stretch this takes the place of
    if own: L['segments'] = [dict(owner=own, a=round(ca, 1), b=round(c, 1), **({'est': 1} if est else {}))] + L.get('segments', [])
    return True

def restation(viz, gid, old, new, but):
    """the station moved for the other lines that call there too, where they pass its new place; a line that ended at the old place now ends at the new"""
    n = 0
    for L in viz['lines']:
        if L['key'] == but or L.get('water'): continue
        for i, s in enumerate(L['stations']):
            if s['gid'] != gid or D((s['lon'], s['lat']), old) > 80: continue
            e, c = near(L['route'], new, s['chain'], 1600.0)
            if e > 40: continue
            s['lon'], s['lat'] = new; s['chain'] = round(c, 1); n += 1; R = L['route']
            if i == 0 and c - R[0][2] > 20: L['route'] = [[new[0], new[1], round(c, 1)]] + [p for p in R if p[2] > c + 1]
            elif i == len(L['stations']) - 1 and R[-1][2] - c > 20: L['route'] = [p for p in R if p[2] < c - 1] + [[new[0], new[1], round(c, 1)]]
    return n

def owner(L, c):
    for s in L.get('segments', []):
        if s['a'] <= c <= s['b']: return s['owner'], s.get('est')
    return L.get('owner') or L['key'], None

def real(L, c):
    """whose track, hidden or not"""
    for s in L.get('segments', []):
        if s['owner'] != 'none' and s['a'] <= c <= s['b']: return s['owner']
    return L.get('owner') if L.get('owner') not in (None, 'none') else None

def walk(R, step=20.0):
    for a, b in zip(R, R[1:]):
        n = max(1, int((b[2] - a[2]) / step))
        for j in range(n): t = j / n; yield a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]), a[2] + t * (b[2] - a[2])

def apply(viz):
    p = os.path.join(HERE, 'track_tidy.json')
    if not os.path.exists(p): return 'no list'
    T = json.load(open(p)); K = {L['key']: L for L in viz['lines']}; n = m = 0; miss = []; spots = []
    for e in sorted(T['relay'], key=lambda e: -e['hb']):                         # from the far end of each line back, so that the chains given stay good
        L = K.get(e['key'])
        if not L: miss.append(e['key']); continue
        old = next(((s['lon'], s['lat']) for s in L['stations'] if e.get('st') and s['gid'] == e['st'][0] and e['ha'] - 60 <= s['chain'] <= e['hb'] + 60), None)
        ok = relay(L, e['a'], e['b'], e['pts'], e['ha'], e['hb'], station=e.get('st'), own=e.get('own'), est=e.get('est'), clear=e.get('clear')); n += ok; spots.append(e['a'])
        if ok and old: restation(viz, e['st'][0], old, e['st'][1], e['key']); spots.append(old)
        if not ok: miss.append(f"{e['key']} {e['at']}")
    for e in T['corridor']:
        P = e['pts']; ln = sum(D(a, b) for a, b in zip(P, P[1:])); first = True
        for L in sorted(viz['lines'], key=lambda L: L['key'] != e['by']):
            if L.get('water') or not L.get('mainline'): continue
            (da, ca), (db, cb) = near(L['route'], P[0]), near(L['route'], P[-1])
            if max(da, db) > e.get('tol', 30) or abs(abs(cb - ca) - ln) > .08 * ln + 60: continue
            q = P if ca < cb else P[::-1]
            own = real(L, (ca + cb) / 2)
            if own != e['own']: continue
            relay(L, q[0], q[-1], q[1:-1], min(ca, cb), max(ca, cb), tol=e.get('tol', 30), own=e['own'] if first else 'none'); first = False; m += 1
        spots += [P[0], P[len(P) // 2], P[-1]]
    spots += idle(viz, T); h = heal(viz, spots)
    return f"{n} relaid, {m} lines on {len(T['corridor'])} one-track corridors, {h} pieces drawn again" + (f"; !! no longer fit: {', '.join(miss[:12])} ({len(miss)})" if miss else '')

def heal(viz, spots, reach=2500.0):
    """hidden track near the places changed that nothing draws any more: drawn by the first line that uses it"""
    cell = lambda x, y: (int(x * 250), int(y * 330)); near_ = {}
    for s in spots:
        for i in range(-9, 10):
            for j in range(-9, 10): near_[(int(s[0] * 250) + i, int(s[1] * 330) + j)] = 1
    G = {}; S = []
    for L in viz['lines']:
        if L.get('water') or not L.get('mainline'): continue
        W = [q for q in walk(L['route']) if cell(q[0], q[1]) in near_]
        if not W: continue
        S.append((L, W))
        for q in W:
            if owner(L, q[2])[0] != 'none': G.setdefault(cell(q[0], q[1]), []).append(q)
    def drawn(q):
        x, y = cell(q[0], q[1])
        return any(D(q, r) < 26 for i in (-1, 0, 1) for j in (-1, 0, 1) for r in G.get((x + i, y + j), ()))
    n = 0
    for L, W in S:
        run = []; runs = []
        for q in W:
            if owner(L, q[2])[0] == 'none' and not drawn(q) and not any(s.get('idle') and s['a'] <= q[2] <= s['b'] for s in L['segments']):
                if run and q[2] - run[-1][2] > 70: runs.append(run); run = []
                run.append(q)
        if run: runs.append(run)
        for r in runs:
            if r[-1][2] - r[0][2] < 60: continue
            own = real(L, r[len(r) // 2][2])
            if not own: continue
            L['segments'] = [dict(owner=own, a=round(r[0][2] - 25, 1), b=round(r[-1][2] + 25, 1))] + L['segments']; n += 1
            for q in r: G.setdefault(cell(q[0], q[1]), []).append(q)
    return n

def idle(viz, T):
    """track in a line's route that its table prints without a train (Richland - Oswego, Colfax - Tekoa): not drawn; returns points along it, for heal"""
    K = {L['key']: L for L in viz['lines']}; out = []
    for e in T.get('idle', []):
        L = K.get(e['key']); c = {s['name']: s['chain'] for s in L['stations']} if L else {}
        if e['from'] not in c: print('  !! track_tidy idle', e['key'], e['from'], 'not found'); continue
        lo = c[e['from']]; hi = c[e['to']] if e.get('to') else L['route'][-1][2]; out += [(q[0], q[1]) for q in walk(L['route'], 1500.0) if lo < q[2] < hi]
        if e.get('to'): L['segments'] = [dict(owner='none', idle=True, a=round(lo + 1, 1), b=round(hi - 1, 1))] + L.get('segments', [])
        else: L['route'] = [q for q in L['route'] if q[2] <= lo + 1]; L['segments'] = [dict(s, b=min(s['b'], L['route'][-1][2])) for s in L.get('segments', []) if s['a'] < L['route'][-1][2]]
    return out

def join(viz, reach=500.0):
    """last of all: where a line leaves another's track its own drawing starts only once the two are 30 - 90 m apart; it is carried back along its own route until it meets the other, so that junctions close up"""
    cell = lambda x, y: (int(x * 250), int(y * 330)); E = []; need = set()
    M = [L for L in viz['lines'] if not L.get('water') and L.get('mainline') and L.get('segments')]
    at = lambda R, c: next(((a[0] + (c - a[2]) / (b[2] - a[2]) * (b[0] - a[0]), a[1] + (c - a[2]) / (b[2] - a[2]) * (b[1] - a[1])) for a, b in zip(R, R[1:]) if a[2] <= c <= b[2] and b[2] > a[2]), None)
    for L in M:
        lo, hi = L['route'][0][2], L['route'][-1][2]
        for c in sorted({x for s in L['segments'] for x in (s['a'], s['b']) if lo + 20 < x < hi - 20}):
            u, w = owner(L, c - 12), owner(L, c + 12)
            if (u[0] == 'none') == (w[0] == 'none'): continue
            g, o = (1, u) if w[0] == 'none' else (-1, w)                          # direction of the hidden side
            p = at(L['route'], c)
            if not p: continue
            E.append((L, c, g, o)); x, y = cell(*p); need |= {(x + i, y + j) for i in range(-3, 4) for j in range(-3, 4)}
    G = {}
    for L in viz['lines']:
        if L.get('water') or not L.get('mainline'): continue
        for a, b in zip(L['route'], L['route'][1:]):
            m = max(1, int((b[2] - a[2]) / 150))
            if m == 1 and cell(a[0], a[1]) not in need: continue
            for j in range(m):
                s, t = j / m, (j + 1) / m; p = (a[0] + s * (b[0] - a[0]), a[1] + s * (b[1] - a[1])); q = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])); k = cell(*p); c = a[2] + (s + t) / 2 * (b[2] - a[2])
                if k in need and owner(L, c)[0] != 'none': G.setdefault(k, []).append((p, q, L['key'], c))
    def gap(p, key, c):
        x, y = cell(*p); k = math.cos(math.radians(p[1])); best = 9e9
        for i in (-1, 0, 1):
            for j in (-1, 0, 1):
                for a, b, kk, cc in G.get((x + i, y + j), ()):
                    if kk == key and abs(cc - c) < 700: continue
                    u, v = (b[0] - a[0]) * k, b[1] - a[1]; m = u * u + v * v; t = max(0.0, min(1.0, ((p[0] - a[0]) * k * u + (p[1] - a[1]) * v) / m)) if m else 0.0
                    best = min(best, math.hypot((a[0] + t * u / k - p[0]) * k, a[1] + t * v - p[1]) * KY)
        return best
    n = 0; tot = 0.0
    for L, c, g, o in E:
        R = L['route']; p = at(R, c); d0 = gap(p, L['key'], c)
        if d0 < 9 or d0 > 160: continue
        best = (d0, c); x = c
        while abs(x - c) < reach and R[0][2] < x < R[-1][2]:
            x += 10 * g; q = at(R, x)
            if not q or owner(L, x)[0] != 'none': break
            d = gap(q, L['key'], x)
            if d < best[0]: best = (d, x)
            if d < 5 or d > d0 + 60: break
        if best[0] > 14 or best[0] > d0 - 6: continue
        s = dict(owner=o[0], a=round(min(c, best[1]) - 1, 1), b=round(max(c, best[1]) + 1, 1))
        if o[1]: s['est'] = o[1]
        L['segments'] = [s] + L['segments']; n += 1; tot += abs(best[1] - c)
    return n, round(tot / 1000, 1)
