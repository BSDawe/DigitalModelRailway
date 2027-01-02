"""The Chesapeake & Ohio's boats (Brendan, 24 Dec 2026; Official Guide, May 1948): the Pere Marquette car ferries across Lake Michigan, Ludington - Manitowoc and Ludington - Milwaukee (page 493, Table 55), and the steamer Norfolk - Newport News, printed with the
trains it meets (page 484, Table 1). Times as printed (Ludington and Virginia Eastern, Wisconsin Central). Not drawn: Ludington - Kewaunee (daily, except Sunday, but no times printed) and Portsmouth - Norfolk (a connection). Ships are not named: "C&O Ferry".
The slips are Claude's, approximate. After ann_ferry_build.py."""
import csv, json, math, os, re
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union, transform
from nrwn_graph import fwd, MI
import sea
from sea import Sea, SEA_VERSION
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); ROOT = os.path.dirname(HERE)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BOXES = [(-88.2, -86.2, 42.7, 44.5), (-76.55, -76.2, 36.75, 37.1)]      # Lake Michigan, Ludington - Milwaukee - Manitowoc; Hampton Roads
_idx = json.load(open(os.path.join(ROOT, 'basemap', 'tiles', 'index.json'))); _PJ = _idx['proj']
_r = math.pi / 180; _R = _PJ['R']; _p1, _p2, _l0 = _PJ['lat1'] * _r, _PJ['lat2'] * _r, _PJ['lon0'] * _r
_t = lambda p: math.tan(math.pi / 4 + p / 2)
_n = math.log(math.cos(_p1) / math.cos(_p2)) / math.log(_t(_p2) / _t(_p1)); _F = math.cos(_p1) * _t(_p1) ** _n / _n
def _raw(lon, lat): rho = _R * _F / _t(lat * _r) ** _n; th = _n * (lon * _r - _l0); return rho * math.sin(th), rho * math.cos(th)
_ox, _oy = _raw(*_PJ['origin'])
def page_xy(lon, lat): x, y = _raw(lon, lat); return x - _ox, y - _oy
def page_ll(x, y):
    X, Y = x + _ox, y + _oy; rho = math.copysign(math.hypot(X, Y), _n); th = math.atan2(X, Y)
    return (th / _n + _l0) / _r, (2 * math.atan((_R * _F / rho) ** (1 / _n)) - math.pi / 2) / _r
_z = _idx['zmax']; _s = _idx['side'] / 2 ** _z; _polys = []; _seen = set()
for _B in BOXES:
    _xs, _ys = zip(*[page_xy(lon, lat) for lon in _B[:2] for lat in _B[2:]])
    for tx in range(int((min(_xs) - _idx['origin'][0]) // _s), int((max(_xs) - _idx['origin'][0]) // _s) + 1):
        for ty in range(int((min(_ys) - _idx['origin'][1]) // _s), int((max(_ys) - _idx['origin'][1]) // _s) + 1):
            fn = os.path.join(ROOT, 'basemap', 'tiles', str(_z), f'{tx}_{ty}.json')
            if fn in _seen or not os.path.exists(fn): continue
            _seen.add(fn)
            for poly in json.load(open(fn))['w']:
                rings = []
                for ring in poly:
                    x, y = ring[0], ring[1]; pts = [sea.to_xy(*page_ll(x, y))]
                    for i in range(2, len(ring), 2): x += ring[i]; y += ring[i + 1]; pts.append(sea.to_xy(*page_ll(x, y)))
                    if len(pts) >= 3: rings.append(pts)
                if rings:
                    g = Polygon(rings[0], rings[1:]); _polys.append(g if g.is_valid else g.buffer(0))
sea._U = unary_union(_polys)
if sea._U.geom_type == 'Polygon': sea._U = MultiPolygon([sea._U])

def gid(n): return 'PORT_' + re.sub(r'\W+', '_', n.upper()).strip('_')
def port(n, lon, lat, note): return dict(name=n, gid=gid(n), lon=lon, lat=lat, note=note)
_CF = os.path.join(HERE, 'co_legs.json'); CACHE = json.load(open(_CF)) if os.path.exists(_CF) else {}
def lane(p, q, res, shore=500.0):
    ck = f'{SEA_VERSION}|{p[0]:.5f},{p[1]:.5f}|{q[0]:.5f},{q[1]:.5f}|{res}|{shore}'
    if ck not in CACHE:
        d = math.dist(fwd(*p), fwd(*q)); S = Sea([p, q], res=res, margin=max(8000.0, 0.3 * d), shore=shore); leg, land = S.leg(p, q)
        CACHE[ck] = [[round(x, 6), round(y, 6)] for x, y in leg]
        print(f'   lane {p[0]:.4f},{p[1]:.4f} - {q[0]:.4f},{q[1]:.4f}: over {land * 100:.1f}% land; snaps {S.snap_m(p):.0f} / {S.snap_m(q):.0f} m')
    return [tuple(x) for x in CACHE[ck]]
def chain(pts):
    route, acc, prev = [], 0.0, None
    for lon, lat in pts:
        xy = fwd(lon, lat)
        if prev: acc += math.dist(xy, prev)
        prev = xy; route.append([round(lon, 6), round(lat, 6), round(acc, 1)])
    return route
def stn(p, route, i):
    return dict(name=p['name'], chain=route[i][2], lon=route[i][0], lat=route[i][1], mile=round(route[i][2] / MI, 1), lmile=round(route[i][2] / MI, 1), principal=True, kml='',
                gid=p['gid'], xy=[p['lon'], p['lat']], note=p['note'])
def water_route(seq, res, shore=500.0):   # ports (dicts) and waypoints (lon, lat) in order; stations at the ports
    pts = []; idx = []; prev = None
    for p in seq:
        q = (p['lon'], p['lat']) if isinstance(p, dict) else p
        if prev is None: pts.append(q)
        elif prev in CANAL and q in CANAL: pts.append(q)
        else: pts += lane(prev, q, res, shore)[1:] + [q]
        if isinstance(p, dict): idx.append((p, len(pts) - 1))
        prev = q
    route = chain(pts)
    return route, [stn(p, route, i) for p, i in idx]
def open_sea(seq, step=0.05):
    out = [seq[0]]
    for (a, b), (c, d) in zip(seq, seq[1:]):
        n = max(1, int(math.hypot(c - a, d - b) / step)); out += [(a + (c - a) * k / n, b + (d - b) * k / n) for k in range(1, n + 1)]
    return out
def gmi(route, i, j):
    return sum(3958.8 * math.hypot(math.radians(q[0] - p[0]) * math.cos(math.radians((p[1] + q[1]) / 2)), math.radians(q[1] - p[1])) for p, q in zip(route[i:j], route[i + 1:j + 1]))
def hm(txt):
    m = re.match(r'(\d+)\.(\d+)([apn])', txt); h, mn = int(m.group(1)), int(m.group(2))
    if m.group(3) == 'p' and h != 12: h += 12
    if m.group(3) == 'a' and h == 12: h = 0
    return h * 3600 + mn * 60
H = 3600; D = 86400; EST, DST, PDT = 3 * H, 4 * H, 1 * H           # printed Eastern standard / Eastern daylight / Pacific daylight -> the Pacific (standard) clock
def ptxt(t): return f"{t // 3600 % 12 or 12}.{t % 3600 // 60:02d} {'p.m.' if t % 86400 >= 43200 else 'a.m.'}"
def _dsvc(d0): return 'W_' + ''.join('1' if i == d0 % 7 else '0' for i in range(7))
DAYS7 = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
LINES = []; GT_ROWS = []
def mkline(key, label, route, st, trips, labels, src, livery, agency, desc):
    L = dict(key=key, kind='v', label=label, mainline=True, water=True, livery=livery, src=src, owner='cn', route=route, stations=st, dirLabels=labels, segments=[], trips=trips)
    LINES.append(L); GT_ROWS.append((L, agency, desc))
    for t in trips:
        for (i, a, b, _), (j, a2, b2, _) in zip(t['stops'], t['stops'][1:]):
            leg = abs(st[j]['chain'] - st[i]['chain']) / MI; h = (a2 - b) / 3600
            assert h > 0, t['id']
            if not 4 < leg / h < 30: print(f"  {t['id']}: {st[i]['name']} - {st[j]['name']} {leg:.1f} mi in {h:.2f} h = {leg / h:.1f} mph  !! check")
    print(f'{key}: {label}, {route[-1][2] / MI:.1f} mi, {len(trips)} sailings')
def trip(tid, num, name, svc, d, calls, off, note, vessel=None, d0=None):
    """calls: (station index, arrive, leave) as printed ('+' next day, '~' estimated); off: printed time to the Pacific clock"""
    def t(x): return None if x is None else hm(x.lstrip('+~')) - off + (D if '+' in x[:2] else 0)
    stops = []
    for i, a, b in calls:
        a_, b_ = t(a or b), t(b or a); stops.append([i, a_, b_, 0 if (a or b).startswith('~') else 1])
    r = dict(id=tid, num=num, name=name, svc=svc, dir=d, stops=stops, note=note)
    if vessel: r['vessel'] = vessel
    if d0 is not None: r['d0'] = d0
    return r

CANAL = []
SRC = 'Chesapeake & Ohio Railway, Official Guide, May 1948'
DESC = 'Chesapeake & Ohio boats. Times on the Pacific clock, as printed.'
LUD = port('Ludington (C&O dock)', -86.4530, 43.9480, 'The Pere Marquette (C&O) car ferry dock, Ludington (the point APPROXIMATE, Claude).'); MTW = port('Manitowoc', -87.6500, 44.0930, 'Manitowoc car ferry slip (the point APPROXIMATE, Claude).')
MIL = port('Milwaukee (Maple Street)', -87.9030, 43.0102, 'The car ferry slip at the foot of Maple Street (the St. Paul slip), Milwaukee (the point APPROXIMATE, Claude).'); JON = port('Milwaukee (Jones Island)', -87.8960, 43.0215, 'The car ferry slip on Jones Island, Milwaukee (the point APPROXIMATE, Claude).')
NOR = port('Norfolk (C&O pier)', -76.2965, 36.8480, 'The C. & O. steamer landing, Norfolk (the point APPROXIMATE, Claude).'); NEW = port('Newport News (C&O pier)', -76.4350, 36.9700, 'The C. & O. pier at Newport News (the point APPROXIMATE, Claude).')
POR = port('Portsmouth (High Street)', -76.2972, 36.8353, 'The ferry landing at the foot of High Street, Portsmouth, Va. (the point APPROXIMATE, Claude).')     # two of the boats run to and from Portsmouth (the top row of Table 1; Brendan, 2 Jan 2027)
MAY = 'Subject to cancellation, the page says.'
BOATS = [('manitowoc', LUD, MTW, 'Ludington – Manitowoc', [(0, '5.15a', '9.00a', ''), (0, '7.00p', '10.30p', ''), (1, '11.50a', '5.30p', ''), (1, '11.55p', '5.30a', '')]),
         ('milwaukee', LUD, MIL, 'Ludington – Milwaukee (Maple Street)', [(0, '1.00p', '6.30p', ''), (0, '9.00p', '2.30a', ''), (1, '4.00a', '11.30a', ''), (1, '8.15p', '3.45a', '')]),
         ('jones', LUD, JON, 'Ludington – Milwaukee (Jones Island)', [(0, '5.00a', '10.15a', ''), (0, '8.30a', '2.45p', MAY), (1, '11.45a', '7.00p', ''), (1, '7.30p', '3.45a', MAY)]),
         ('norfolk', NOR, NEW, 'Portsmouth – Norfolk – Newport News', [(0, '9.15a', '10.12a', 'Meets No. 47.'), (0, '3.45p', '4.42p', 'Meets No. 41.'), (0, '6.45p', '7.42p', 'Meets No. 43.'), (1, '10.37a', '11.40a', 'From No. 42.'), (1, '3.12p', '4.10p', 'From No. 46.'), (1, '8.37p', '9.35p', 'From No. 48.')])]
for key, A, B, lab, RUNS in BOATS:
    west = key != 'norfolk'; r, s = water_route([A, B] if west else [POR, A, B], 300 if west else 120, 600.0 if west else 200.0); T = []; k0 = 0 if west else 1
    for d, lv, ar, rem in RUNS:
        P, Q = (A, B) if d == 0 else (B, A); off = lambda p: 2 * H if west and p is B else 3 * H
        t0, t1 = hm(lv) - off(P), hm(ar) - off(Q); wk = '1111111'
        while t0 < 0: t0 += D; t1 += D
        while t1 <= t0: t1 += D
        z = lambda p: 'Central' if west and p is B else 'Eastern'; w = lambda x: f"{x[:-1]} {'a.m.' if x[-1] == 'a' else 'p.m.'}"
        T.append(dict(id=f"COF-{key[:4].upper()}{'IO'[d == 0]}{lv.replace('.', '').upper()}", num='C&O Ferry', name='C&O Ferry', svc='W_' + wk, dir=d, stops=[[k0 + (d != 0), t0, t0, 1], [k0 + (d == 0), t1, t1, 1]],
                      note=(f"Chesapeake & Ohio {'car ferry (Pere Marquette District)' if west else 'steamer'}, {P['name']} to {Q['name']}: leaves {w(lv)} {z(P)}, arrives {w(ar)} {z(Q)} standard time as printed. {rem}").strip() + ' Shown in Pacific time.'))
        if not west and lv == '9.15a': T[-1]['stops'].insert(0, [0, hm('8.40a') - 3 * H, hm('8.40a') - 3 * H, 1]); T[-1]['note'] = T[-1]['note'].replace(' Shown in', ' From Portsmouth 8.40 a.m. Shown in')
        if not west and ar == '9.35p': T[-1]['stops'].append([0, hm('10.00p') - 3 * H, hm('10.00p') - 3 * H, 1]); T[-1]['note'] = T[-1]['note'].replace(' Shown in', ' On to Portsmouth, 10.00 p.m. Shown in')
    mkline('cof_' + key, lab + ' (C&O ferry)', r, s, T, ['to ' + B['name'], 'to ' + (A if west else POR)['name']], SRC + (', Table 55' if west else ', Table 1 (November 30, 1947)'), 'cof', 'CO', DESC)
json.dump(CACHE, open(_CF, 'w'))

keys = {L['key'] for L in LINES}
vd['lines'] = [x for x in vd['lines'] if x['key'] not in keys] + LINES
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
# ---------------- GTFS (ferry, route type 4)
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))))
cal = have('calendar.txt'); app('calendar.txt', [[w, *w[2:], '19490616', '19491231'] for w in sorted({t['svc'] for L in LINES for t in L['trips']}) if w not in cal])
AG = {'CO': ('Chesapeake and Ohio Railway', 'https://en.wikipedia.org/wiki/Chesapeake_and_Ohio_Railway')}
COL = {'CO': 'E8B400'}
ah = have('agency.txt')
for a, (n, u) in AG.items():
    if a not in ah: app('agency.txt', [[a, n, u, 'America/Vancouver', 'en', '']])
gseen = have('stops.txt')
for L, ag, desc in GT_ROWS:
    rid = L['key'].upper(); st = L['stations']
    app('routes.txt', [[rid, ag, L['label'], ' – '.join(s['name'] for s in st), 4, COL[ag], '16265C', desc]])
    new = [[s['gid'], s['name'] + ' (steamer landing)', f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    gseen |= {r[0] for r in new}; app('stops.txt', new)
    for t in L['trips']:
        i0, i1 = t['stops'][0][0], t['stops'][-1][0]
        pts_ = [p for p in L['route'] if min(st[i0]['chain'], st[i1]['chain']) - 0.05 <= p[2] <= max(st[i0]['chain'], st[i1]['chain']) + 0.05]
        if i0 > i1: pts_ = pts_[::-1]
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{abs(p[2] - pts_[0][2]):.1f}'] for k, p in enumerate(pts_)])
        app('trips.txt', [[rid, t['svc'], t['id'], st[i1]['name'], t['num'], t['dir'], t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a_), fmt(b_), st[i]['gid'], k, f"{abs(st[i]['chain'] - st[i0]['chain']):.1f}", tp] for k, (i, a_, b_, tp) in enumerate(t['stops'], 1)])
