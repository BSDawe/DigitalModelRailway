"""Massachusetts Steamship Lines (New Bedford, Martha's Vineyard & Nantucket Line), the summer steamers from Woods Hole (Brendan, 21 Dec 2026: "with the schedule info we have").
Source: the steamer rows of the New Haven's Table 38, New York and Cape Cod (Official Guide, May 1948, April 25, 1948), Eastern Standard Time: the only summer times on file. The line's own page
in the Guide is April 16 - May 21 only, and Table 45's boat times are mostly for May and June: used as a check, not entered.
Days: a sailing is drawn on the days of the week of 5 July 1948 on which the train it is printed with runs (Monday 5 July as the signs give it). It may well have run on other days: not known.
So the New Bedford leg, other sailings and the buses to Edgartown are missing. Ships are not named in the tables. Landing points are Claude's, approximate."""
import csv, json, math, os, re
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union, transform
from nrwn_graph import fwd, MI
import sea
from sea import Sea, SEA_VERSION
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); ROOT = os.path.dirname(HERE)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BOXES = [(-70.80, -69.90, 41.15, 41.65)]      # Vineyard and Nantucket Sounds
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
_CF = os.path.join(HERE, 'msl_legs.json'); CACHE = json.load(open(_CF)) if os.path.exists(_CF) else {}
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

SRC = "New York, New Haven & Hartford Table 38, Official Guide, May 1948 (April 25, 1948; Brendan): the steamers its trains meet; Eastern Standard Time"
DESC = "Massachusetts Steamship Lines, the sailings printed in the New Haven's Table 38, summer 1948. Times on the Pacific clock, three hours earlier than printed."

# ---------------- the landings
WHO = port('Woods Hole', -70.6705, 41.5232, 'Woods Hole steamer wharf, beside the New Haven station (the point APPROXIMATE, Claude).')
VHV = port('Vineyard Haven', -70.6008, 41.4548, "Vineyard Haven steamer wharf, Martha's Vineyard (the point APPROXIMATE, Claude).")
OAK = port('Oak Bluffs', -70.5545, 41.4592, "Oak Bluffs steamer wharf, Martha's Vineyard (the point APPROXIMATE, Claude).")
NTK = port('Nantucket', -70.0955, 41.2862, 'Steamboat Wharf, Nantucket (the point APPROXIMATE, Claude).')
N = (" Massachusetts Steamship Lines, Inc. (New Bedford, Martha's Vineyard & Nantucket Line). Times from the New Haven's Table 38 (Official Guide, May 1948), Eastern Standard Time as printed; drawn on the days the"
     ' connecting train runs. The line\'s own summer timetable is not on file: other sailings are missing.')
def t(tid, svc, d, calls, what): return trip('MSL-' + tid, '', 'Steamer', 'W_' + svc, d, calls, EST, what + N)
r1, s1 = water_route([WHO, OAK, NTK], 100, 200.0)
mkline('msl_n', "Woods Hole – Oak Bluffs – Nantucket (Massachusetts Steamship Lines)", r1, s1, [
    t('N910', '0000010', 0, [(0, None, '9.10a'), (1, '9.55a', '9.55a'), (2, '12.15p', None)], 'Woods Hole 9.10 a.m. to Nantucket 12.15 p.m., with the Night Cape Codder from New York (Saturday morning).'),
    t('N430', '1111111', 0, [(0, None, '4.30p'), (1, '5.15p', '5.15p'), (2, '7.45p', None)], 'Woods Hole 4.30 p.m. to Nantucket 7.45 p.m., with the Day Cape Codder from New York (daily).'),
    t('S615', '1111011', 1, [(2, None, '6.15a'), (1, '8.30a', '8.30a'), (0, '9.15a', None)], 'Nantucket 6.15 a.m. to Woods Hole 9.15 a.m., for the Day Cape Codder to New York (daily except Friday).'),
    t('S100', '1000101', 1, [(2, None, '1.00p'), (1, '3.30p', '3.30p'), (0, '4.15p', None)], 'Nantucket 1.00 p.m. to Woods Hole 4.15 p.m., for the Neptune to New York (Fridays, Sundays and July 5).'),
    t('S230', '1000001', 1, [(2, None, '2.30p'), (1, '5.00p', '5.00p'), (0, '5.45p', None)], 'Nantucket 2.30 p.m. to Woods Hole 5.45 p.m., for the Night Cape Codder to New York (Sundays and July 5).')],
    ['to Nantucket', 'to Woods Hole'], SRC, 'msl', 'MSL', DESC)
r2, s2 = water_route([WHO, VHV], 60, 150.0)
mkline('msl_v', 'Woods Hole – Vineyard Haven (Massachusetts Steamship Lines)', r2, s2, [
    t('V830', '0000010', 0, [(0, None, '8.30a'), (1, '9.15a', None)], 'Woods Hole 8.30 a.m. to Vineyard Haven 9.15 a.m., with the Night Cape Codder from New York (Saturday morning).'),
    t('V400', '1111111', 0, [(0, None, '4.00p'), (1, '4.45p', None)], 'Woods Hole 4.00 p.m. to Vineyard Haven 4.45 p.m., with the Day Cape Codder from New York (daily).'),
    t('V930', '0000100', 0, [(0, None, '9.30p'), (1, '10.15p', None)], 'Woods Hole 9.30 p.m. to Vineyard Haven 10.15 p.m., with the Neptune from New York (Fridays).'),
    t('W715', '1111111', 1, [(1, None, '7.15a'), (0, '8.00a', None)], 'Vineyard Haven 7.15 a.m. to Woods Hole 8.00 a.m., for the Day Cape Codder to New York (daily).'),
    t('W300', '1000101', 1, [(1, None, '3.00p'), (0, '3.45p', None)], 'Vineyard Haven 3.00 p.m. to Woods Hole 3.45 p.m., for the Neptune to New York (Fridays, Sundays and July 5).'),
    t('W815', '1000001', 1, [(1, None, '8.15p'), (0, '9.00p', None)], 'Vineyard Haven 8.15 p.m. to Woods Hole 9.00 p.m., for the Night Cape Codder to New York (Sundays and July 5).')],
    ['to Vineyard Haven', 'to Woods Hole'], SRC, 'msl', 'MSL', DESC)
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
AG = {'MSL': ('Massachusetts Steamship Lines', 'https://en.wikipedia.org/wiki/The_Steamship_Authority')}
COL = {'MSL': '3B5B78'}
ah = have('agency.txt')
for a, (n, u) in AG.items():
    if a not in ah: app('agency.txt', [[a, n, u, 'America/Vancouver', 'en', '']])
gseen = have('stops.txt')
for L, ag, desc in GT_ROWS:
    rid = L['key'].upper(); st = L['stations']
    app('routes.txt', [[rid, ag, L['label'], ' – '.join(s['name'] for s in st), 4, COL[ag], 'FFFFFF', desc]])
    new = [[s['gid'], s['name'] + ' (steamer landing)', f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    gseen |= {r[0] for r in new}; app('stops.txt', new)
    for t in L['trips']:
        i0, i1 = t['stops'][0][0], t['stops'][-1][0]
        pts_ = [p for p in L['route'] if min(st[i0]['chain'], st[i1]['chain']) - 0.05 <= p[2] <= max(st[i0]['chain'], st[i1]['chain']) + 0.05]
        if i0 > i1: pts_ = pts_[::-1]
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{abs(p[2] - pts_[0][2]):.1f}'] for k, p in enumerate(pts_)])
        app('trips.txt', [[rid, t['svc'], t['id'], st[i1]['name'], t['num'], t['dir'], t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a_), fmt(b_), st[i]['gid'], k, f"{abs(st[i]['chain'] - st[i0]['chain']):.1f}", tp] for k, (i, a_, b_, tp) in enumerate(t['stops'], 1)])
