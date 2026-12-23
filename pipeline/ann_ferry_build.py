"""The Ann Arbor Railroad's Lake Michigan car ferries (a Wabash subsidiary; Brendan, 22 Dec 2026): "Approximate schedule of boats between all ports", Official Guide, May 1948, transcribed in tools/aa_gen.py (BOATS). Leaving times as printed
(Eastern at Frankfort, Central elsewhere); arrivals estimated from the printed running time, "5 to 6 hours, except Manistique 7": Kewaunee 5, Manitowoc and Menominee 6. The 5.30 p.m. boats for Menominee and for Marinette, across the river
from each other, are drawn as one, to Menominee, by the Sturgeon Bay ship canal (hand line). Ships are not named: "Ann Arbor Ferry". Landing points are Claude's, approximate, but for the Boat Landing (the end of the track)."""
import csv, json, math, os, re
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union, transform
from nrwn_graph import fwd, MI
import sea
from sea import Sea, SEA_VERSION
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); ROOT = os.path.dirname(HERE)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BOXES = [(-88.2, -85.9, 43.8, 46.1)]      # northern Lake Michigan and Green Bay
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
_CF = os.path.join(HERE, 'annf_legs.json'); CACHE = json.load(open(_CF)) if os.path.exists(_CF) else {}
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

import sys; sys.path.insert(0, os.path.join(HERE, 'tools'))
from aa_gen import BOATS
SRC = 'Ann Arbor Railroad steamships, approximate schedule, Official Guide, May 1948'
DESC = "Ann Arbor Railroad car ferries across Lake Michigan. Times on the Pacific clock; arrivals estimated from the printed running times."
FFT = dict(port('Frankfort (Boat Landing)', -86.2420, 44.6280, "The Ann Arbor's boat landing at Frankfort (the end of the railway's track)."), gid='ANN_FRANKFORT_BOAT_LANDING_MI')
KEW = port('Kewaunee', -87.5005, 44.4605, "Kewaunee car ferry slip (the point APPROXIMATE, Claude)."); MTW = port('Manitowoc', -87.6500, 44.0930, "Manitowoc car ferry slip (the point APPROXIMATE, Claude).")
MNQ = port('Manistique', -86.2470, 45.9490, "Manistique car ferry slip (the point APPROXIMATE, Claude)."); MNM = port('Menominee', -87.6080, 45.1040, "Menominee car ferry slip (the point APPROXIMATE, Claude); the boats serve Marinette, Wis., too.")
CANAL = [(-87.3090, 44.7930), (-87.3170, 44.8010), (-87.3400, 44.8180), (-87.3620, 44.8260), (-87.3790, 44.8370), (-87.3950, 44.8580), (-87.4250, 44.8950), (-87.4450, 44.9150)]
DAYS = {'daily': '1111111', 'ex Sun': '1111110'}; RUN = {'Kewaunee': 5, 'Manitowoc': 6, 'Menominee': 6, 'Manistique': 7}
for key, P, via in (('kewaunee', KEW, []), ('manitowoc', MTW, []), ('manistique', MNQ, []), ('menominee', MNM, CANAL)):
    r, s = water_route([FFT] + via + [P], 300, 600.0); T = []
    for a, b, d, lv, z in BOATS:
        if P['name'] not in (a, b): continue
        out = a == 'Frankfort'; t0 = hm(lv) - (3 * H if z == 'E' else 2 * H); t1 = t0 + RUN[P['name']] * H; wk = DAYS[d]
        if t0 < 0: t0 += D; t1 += D; wk = wk[1:] + wk[0]
        note = (f"Ann Arbor Railroad car ferry, {a} to {b}, leaves {lv[:-1]} {'a.m.' if lv[-1] == 'a' else 'p.m.'} {'Eastern' if z == 'E' else 'Central'} standard time as printed; arrival estimated from the printed running time (5 to 6 hours, Manistique 7). "
                                  "The Guide calls the schedule approximate. Shown in Pacific time." + (' Also for Marinette, Wis., printed at the same time.' if b == 'Menominee' else ''))
        T.append(dict(id=f"ANNF-{key[:4].upper()}{'O' if out else 'I'}{lv.replace('.', '').upper()}", num='Ann Arbor Ferry', name='Ann Arbor Ferry', svc='W_' + wk, dir=0 if out else 1, stops=[[0 if out else 1, t0, t0, 1], [1 if out else 0, t1, t1, 0]], note=note))
    mkline('annf_' + key, f"Frankfort – {P['name']} (Ann Arbor Railroad ferry)", r, s, T, ['to ' + P['name'], 'to Frankfort'], SRC, 'annf', 'ANN', DESC)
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
AG = {'ANN': ('Ann Arbor Railroad', 'https://en.wikipedia.org/wiki/Ann_Arbor_Railroad_(1895%E2%80%931976)')}
COL = {'ANN': 'A3262A'}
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
