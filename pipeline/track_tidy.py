"""Untidy track put right at assembly, by a list (track_tidy.json; Version 508, Brendan, 24 December 2026: "a whole system scan for track duplicates, misleading spurs, unclean junctions"). Called after track_fixes.
tools/track_scan.py finds the places; what is done about each was decided by the printed miles, by whether trains call there, and by eye. Kinds of entry:
  relay     a line put on other points between two of its own: a wye curve that was on file and not used, a run out to a misplaced station or a loose siding and back, a sideways jog between two traces
  lay       a whole line on other track, with its stations (V596)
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

def relay(L, a, b, pts, ha=None, hb=None, tol=30.0, station=None, own=None, est=None, clear=None, segs=None):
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
    if segs: L['segments'] = [dict(owner=o, a=round(ca + x, 1), b=round(min(ca + y, c), 1), **({'est': 1} if q else {})) for o, x, y, q in segs] + L.get('segments', [])      # by metres from a: owner, from, to, dashed
    return True

def put(L, e, lo=-1.0, hi=9e12):
    """the stations of a line moved on to new track: e['sts'], [gid, [lon, lat]] (V596); returns the old places"""
    out = []
    for g, p in e.get('sts', []):
        for s in L['stations']:
            if s['gid'] != g or sum(t['gid'] == g for t in L['stations']) > 1 and not lo - 400 <= s['chain'] <= hi + 400: continue
            out.append((g, (s['lon'], s['lat']), p)); s['lon'], s['lat'] = p; s['chain'] = round(near(L['route'], p, min(max(s['chain'], lo), hi), 30000.0)[1], 1)
    return out

def lay(L, e):
    """a whole line put on other track: its points, its stations, whose track (V596)"""
    c = 0.0; q = None; R = []
    for p in e['pts']:
        if q: c += D(p, q)
        q = p; R.append([p[0], p[1], round(c, 1)])
    k = c / (L['route'][-1][2] or 1); L['route'] = R
    for s in L['stations']: s['chain'] = round(s['chain'] * k, 1)
    L['segments'] = [dict(owner=o, a=x, b=y, **({'est': 1} if q else {})) for o, x, y, q in e['segs']]; L.pop('par', None)
    return put(L, e)

def ends(L, e):
    """a line's end put on other track: from the point 'at' on its route the points 'pts', out to the new end (the station 'st')"""
    d, c = near(L['route'], e['at'], e['h']); start = e['side'] == 'start'
    if d > 34: return False
    if not start:                                                        # turned round, done as a start, turned back
        z = L['route'][-1][2]; flip(L, z); ok = ends(L, dict(e, side='start', h=z - e['h'])); flip(L, L['route'][-1][2]); return ok
    P = [list(e['at'])] + e['pts']; ln = sum(D(a, b) for a, b in zip(P, P[1:])); q = []; s = ln
    for a, b in zip(P, P[1:] + [None]):
        q.append([round(a[0], 6), round(a[1], 6), round(s, 1)])
        if b: s -= D(a, b)
    q[-1][2] = 0.0; d = ln - c; R = L['route']; new = [p for i, p in enumerate(q[::-1]) if i == 0 or p[2] - q[::-1][i - 1][2] > .4]
    L['route'] = new + [[p[0], p[1], round(p[2] + d, 1)] + list(p[3:]) for p in R if p[2] > c + 1]
    f = lambda x: x + d if x >= c else (x / c * ln if c > 0 else 0.0)
    for i, s in enumerate(L['stations']):
        if s['gid'] == e['st'][0] and s['chain'] < c + 60: s['lon'], s['lat'] = e['st'][1]; s['chain'] = 0.0
        else: s['chain'] = round(f(s['chain']), 1)
    for s in L.get('segments', []): s['a'], s['b'] = round(f(s['a']), 1), round(f(s['b']), 1)
    if e.get('own') and ln > 1: L['segments'] = [dict(owner=e['own'], a=0.0, b=round(ln, 1))] + L.get('segments', [])
    if e.get('segs'): L['segments'] = [dict(owner=o, a=round(ln - y, 1), b=round(ln - x, 1), **({'est': 1} if est else {})) for o, x, y, est in e['segs'] for y in [min(y, ln)]] + L.get('segments', [])      # by metres out from 'at': owner, from, to, dashed (Houston Union Station, 31 Dec 2026)
    return True

def flip(L, z):
    L['route'] = [[p[0], p[1], round(z - p[2], 1)] + list(p[3:]) for p in L['route'][::-1]]
    for s in L['stations']: s['chain'] = round(z - s['chain'], 1)
    for s in L.get('segments', []): s['a'], s['b'] = round(z - s['b'], 1), round(z - s['a'], 1)

def place(viz, gid, pos, tol):
    """a station at the point given, on every line that passes within tol metres"""
    n = 0
    for L in viz['lines']:
        for s in L['stations']:
            if s['gid'] != gid or L.get('water'): continue
            e, c = near(L['route'], pos, s['chain'], 2500.0)
            if e <= tol: s['chain'] = round(c, 1); n += 1
            s['lon'], s['lat'] = pos
    return n

def split(viz, e):
    """the trains that do not call at a station up a spur, on a line of their own that keeps to the main line"""
    import copy
    L = next((l for l in viz['lines'] if l['key'] == e['key']), None)
    if not L: return False
    I = [i for i, s in enumerate(L['stations']) if s['gid'] == e['not']]; own = L.get('owner') or L['key']
    go = [t for t in L['trips'] if not any(x[0] in I for x in t['stops'])]; N = copy.deepcopy({k: v for k, v in L.items() if k != 'trips'}); N['key'] = e['new']; N['trips'] = go
    L['trips'] = [t for t in L['trips'] if t not in go]; keep = {}; S = []; seen = {}
    for i, s in enumerate(N['stations']):
        if i in I: continue
        if s['gid'] == e['once'] and s['gid'] in seen: keep[i] = seen[s['gid']]; continue
        keep[i] = seen[s['gid']] = len(S); S.append(s)
    N['stations'] = S
    for t in go:
        for x in t['stops']: x[0] = keep[x[0]]
    N['owner'] = 'none'; N['segments'] = []; ok = relay(N, e['a'], e['b'], e['pts'], e['ha'], e['hb'], own=own); viz['lines'].insert(viz['lines'].index(L) + 1, N); return ok

def restop(viz, gt, e):
    """a line's station that is another station than the one it was taken for: a new id, on the page and in the feed"""
    import csv, io
    L = next(l for l in viz['lines'] if l['key'] == e['key']); n = 0
    for s in L['stations']:
        if s['gid'] == e['old']: s.update(gid=e['gid'], name=e['name'], lon=e['p'][0], lat=e['p'][1]); s.pop('zname', None); s['chain'] = round(near(L['route'], e['p'], s['chain'])[1], 1); n += 1
    if gt and n:
        R = lambda f: list(csv.reader(io.StringIO(''.join(gt[f]))))
        def W(f, rows): o = io.StringIO(); csv.writer(o, lineterminator='\n').writerows(rows); gt[f] = o.getvalue().splitlines(keepends=True)
        s = R('stops.txt'); h = s[0]; r = dict(zip(h, next(x for x in s[1:] if x[h.index('stop_id')] == e['old']))); r.update(stop_id=e['gid'], stop_name=e['name'], stop_lon=str(e['p'][0]), stop_lat=str(e['p'][1])); W('stops.txt', s if any(x[h.index('stop_id')] == e['gid'] for x in s[1:]) else s + [[r[k] for k in h]])
        ids = {t['id'] for t in L['trips']}; s = R('stop_times.txt'); a, b = s[0].index('trip_id'), s[0].index('stop_id')
        for x in s[1:]:
            if x[a] in ids and x[b] == e['old']: x[b] = e['gid']
        W('stop_times.txt', s)
    return n

def early(viz, gt):
    """before the stations are named: trains that use another railway's station than the one their table was laid to (track_tidy.json, 'early': the D. W. & P. at the Omaha depot, Duluth; Brendan, 30 Dec 2026)"""
    p = os.path.join(HERE, 'track_tidy.json'); n = []
    for e in (json.load(open(p)) if os.path.exists(p) else {}).get('early', []):
        L = next((l for l in viz['lines'] if l['key'] == e['end']['key']), None)
        if L and ends(L, e['end']) and restop(viz, gt, e['restop']): n.append(e['restop']['gid'])
        else: n.append('!! ' + e['end']['key'])
    return n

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

def apply(viz, gt=None):
    p = os.path.join(HERE, 'track_tidy.json')
    if not os.path.exists(p): return 'no list'
    T = json.load(open(p)); K = {L['key']: L for L in viz['lines']}; n = m = 0; miss = []; spots = []
    for e in sorted(T['relay'], key=lambda e: -e['hb']):                         # from the far end of each line back, so that the chains given stay good
        L = K.get(e['key'])
        if not L: miss.append(e['key']); continue
        old = next(((s['lon'], s['lat']) for s in L['stations'] if e.get('st') and s['gid'] == e['st'][0] and e['ha'] - 60 <= s['chain'] <= e['hb'] + 60), None)
        ok = relay(L, e['a'], e['b'], e['pts'], e['ha'], e['hb'], station=e.get('st'), own=e.get('own'), est=e.get('est'), clear=e.get('clear'), segs=e.get('segs')); n += ok; spots.append(e['a'])
        if ok and e.get('sts'):
            c = near(L['route'], e['a'], e['ha'])[1]
            for g, p, q in put(L, e, c, c + sum(D(x, y) for x, y in zip([e['a']] + e['pts'], e['pts'] + [e['b']]))): restation(viz, g, p, q, e['key']); spots.append(p)
        if ok and old: restation(viz, e['st'][0], old, e['st'][1], e['key']); spots.append(old)
        if not ok: miss.append(f"{e['key']} {e['at']}")
    for e in T.get('lay', []):
        if e['key'] not in K: miss.append('lay ' + e['key']); continue
        for g, p, q in lay(K[e['key']], e): spots += [p, q]
        spots += e['pts'][::6]; n += 1
    J = T.get('returns', {})                                                     # Brendan's answers to the junction file (V558; tools/junction_traces.py)
    for e in J.get('split', []):
        if not split(viz, e): miss.append('split ' + e['key'])
        spots += [e['a'], e['b']]
    for e in J.get('ends', []) + T.get('ends', []):
        if e['key'] not in K or not ends(K[e['key']], e): miss.append('end ' + e['key'])
        elif e.get('sts'): put(K[e['key']], e)
        spots += [e['at'], *e.get('was', []), *e['pts'][::4]]
    for e in J.get('restop', []): restop(viz, gt, e)
    for g, p, tol in J.get('place', []) + T.get('place', []):
        if not place(viz, g, p, tol): miss.append('station ' + g)
    if gt and J:
        import csv, io
        s = list(csv.reader(io.StringIO(''.join(gt['stops.txt'])))); h = s[0]; P = {g: p for g, p, _ in J.get('place', []) + T.get('place', [])} | {e['st'][0]: e['st'][1] for e in J.get('ends', []) + T.get('ends', [])} | {g: p for e in T['relay'] + T.get('lay', []) for g, p in e.get('sts', [])}
        for x in s[1:]:
            if x[h.index('stop_id')] in P: x[h.index('stop_lon')], x[h.index('stop_lat')] = map(str, P[x[h.index('stop_id')]])
        o = io.StringIO(); csv.writer(o, lineterminator='\n').writerows(s); gt['stops.txt'] = o.getvalue().splitlines(keepends=True)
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
        if d0 < 9 or d0 > 450: continue          # (160 before V582: Little Rock stood open by 330 m)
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
