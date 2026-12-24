"""The river boats beyond the Alaska Railroad: a MODEL fortnight, not a printed timetable (nenana_1948_estimated.txt; Brendan, 20 October and 24 December 2026).
- Steamer Nenana, Alaska Railroad river service, Nenana - Marshall. The Official Guide, May 1948, prints no times: "Tanana and Yukon River Service (Not operated during the Winter months).
  Nenana - Ruby - Galena - Koyukuk - Nulato - Holy Cross - Marshall and intermediate points. Limited passenger service, via Steamer Nenana. Freight service only between Tanana and Fort Yukon."
  Brendan: a 14-day cycle, 17 miles an hour down and 7 up, away on Tuesday 6 July after the train from Fairbanks. Two hours at each landing (Claude).
- Agulleit, Northern Commercial Co., Marshall - St. Michael, meeting the Nenana (Brendan). A 45-foot gasoline boat (Wikipedia, "Steamboats of the Yukon River"), so no steamer.
  Calls Brendan's; their order Claude's, by the river: down through Akulurak Pass to Sheldon Point, back by Alakanuk and Kwiguk, and by Kwikpak and Apoon Passes to Kotlik.
Miles (time is shared out by them): the Alaska Railroad's own table, Nenana - Tanana 192, Galena 366, Holy Cross 642, Marshall 774, Andreafsky (St. Mary's) 839
(alaskarails.org/historical/river, I.C.C. No. 168); between those by the map. Brendan's 858 miles Nenana - Marshall is the figure usually given for the run.
Times: 150th meridian time, as the Alaska Railroad's; two hours are added for the Pacific clock. Water: the basemap tiles, with the lower Yukon and the delta patched in (V501)."""
import csv, json, math, os, re
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union, transform
from nrwn_graph import fwd, MI
import sea
from sea import Sea, SEA_VERSION
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); ROOT = os.path.dirname(HERE)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BOXES = [(-162.6, -148.8, 61.5, 65.4), (-165.3, -161.6, 61.6, 63.8)]      # the Tanana and the Yukon; the delta and Norton Sound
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
_CF = os.path.join(HERE, 'ak_river_legs.json'); CACHE = json.load(open(_CF)) if os.path.exists(_CF) else {}
def lane(p, q, res, shore=500.0):
    ck = f'{SEA_VERSION}|{p[0]:.5f},{p[1]:.5f}|{q[0]:.5f},{q[1]:.5f}|{res}|{shore}'
    if ck not in CACHE:
        d = math.dist(fwd(*p), fwd(*q)); S = Sea([p, q], res=res, margin=max(30000.0, 0.4 * d), shore=shore); leg, land = S.leg(p, q)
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


AK = -2 * H          # 150th meridian time is two hours behind Pacific standard time
def sched(st, route, order, t0, t1, dwell, miles):
    """stops from t0 to t1 (seconds, Alaska time), `dwell` seconds at each landing between, the rest shared out by the miles; to the nearest five minutes"""
    run = (t1 - t0) - dwell * (len(order) - 2); tot = abs(miles[order[-1]] - miles[order[0]]); out = []; t = t0; prev = order[0]; r5 = lambda x: int(round(x / 300)) * 300
    for k, i in enumerate(order):
        t += run * abs(miles[i] - miles[prev]) / tot; prev = i; a = r5(t)
        if 0 < k < len(order) - 1: t += dwell
        b = r5(t) if k < len(order) - 1 else a; out.append([i, a - AK, b - AK, 0])
    print('   ' + '; '.join(f"{st[i]['name']} {DAYS7[((a + AK) // D) % 7][:3]} {ptxt(a + AK)}" for i, a, b, _ in out) + f'   {tot / (run / 3600):.1f} mph'); return out
def by_anchors(route, st, known):
    """miles of the stations: printed ones as given, the others between them by the route"""
    idx = {s['name']: s['chain'] for s in st}; g = [0.0]
    for p, q in zip(route, route[1:]): g.append(g[-1] + 3958.8 * math.hypot(math.radians(q[0] - p[0]) * math.cos(math.radians((p[1] + q[1]) / 2)), math.radians(q[1] - p[1])))
    at = {}; j = 0
    for s in st: j = next(i for i in range(j, len(route)) if route[i][2] >= s['chain'] - .05); at[s['name']] = g[j]
    ks = [n for n in at if n in known]; out = []
    for s in st:
        n = s['name']
        if n in known: out.append(float(known[n])); continue
        a = [k for k in ks if at[k] <= at[n]][-1]; b = [k for k in ks if at[k] > at[n]][0]
        out.append(known[a] + (known[b] - known[a]) * (at[n] - at[a]) / (at[b] - at[a]))
    print('   miles on the map / used: ' + '; '.join(f"{s['name']} {at[s['name']]:.0f} / {m:.0f}" for s, m in zip(st, out)))
    for s, m in zip(st, out): s['mile'] = s['lmile'] = round(m, 1)
    return out
def dated(tid, num, name, d, stops, note, d0):
    return dict(id=tid, num=num, name=name, svc=_dsvc(d0), dir=d, stops=[[i, a - d0 * D, b - d0 * D, k] for i, a, b, k in stops], note=note, vessel=num, d0=d0)
AR = 'Alaska Railroad river landing'
def P(n, lat, lon, what=AR):
    """a landing: the town's point, moved to the nearest water of the map"""
    k = f'at|{lat},{lon}'
    if k not in CACHE:
        S = Sea([(lon, lat)], res=60, margin=9000.0); r, c = S.cell((lon, lat)); x, y = sea.to_ll(S.x0 + (c + .5) * 60, S.y1 - (r + .5) * 60); CACHE[k] = [round(x, 6), round(y, 6)]
        print(f'   {n}: {S.snap_m((lon, lat)):.0f} m to the water')
    return port(n, *CACHE[k], what + ' (the point approximate)')

# ---------------- the Nenana
NEN = P('Nenana (river landing)', 64.5655, -149.0935, 'Alaska Railroad river landing, beside the Nenana station')
MAR = P('Marshall', 61.8797, -162.0811, 'Marshall: Alaska Railroad river landing, the end of the Nenana\'s run; the Northern Commercial Co. boat for St. Michael meets her here')
R1 = [NEN, P('Minto', 64.8872, -149.1747, 'Minto (now Old Minto): ' + AR), P('Tanana', 65.1719, -152.0789), P('Ruby', 64.7394, -155.4869), P('Galena', 64.7333, -156.9275), P('Koyukuk', 64.8803, -157.7011),
      P('Nulato', 64.7194, -158.1031), P('Kaltag', 64.3272, -158.7219), P('Anvik', 62.6561, -160.2067), P('Holy Cross', 62.1994, -159.7714), P('Russian Mission', 61.7850, -161.3203), MAR]
r1, s1 = water_route(R1, 120, 600.0)
m1 = by_anchors(r1, s1, {'Nenana (river landing)': 0, 'Tanana': 192, 'Galena': 366, 'Holy Cross': 642, 'Marshall': 774})
NN = (' Alaska Railroad river service, a MODEL sailing: the Official Guide, May 1948, prints "Limited passenger service, via Steamer Nenana" and no times. Brendan\'s 14-day round trip; the hours'
      ' estimated, with two hours at each landing. The next sailing is 20 July. 150th meridian time, two hours behind Pacific.')
S1 = sched(s1, r1, list(range(12)), 1 * D + 16 * H, 4 * D + int(14.5 * H), 2 * H, m1)
S2 = sched(s1, r1, list(range(11, -1, -1)), 5 * D + 8 * H, 11 * D + int(6.5 * H), 2 * H, m1)
mkline('arrv', 'Nenana – Tanana – Ruby – Holy Cross – Marshall', r1, s1, [
    dated('ARR-NENANA-D', 'Nenana', 'Marshall boat', 0, S1, 'Steamer Nenana, downriver: Nenana Tuesday 6 July 4.00 p.m., after the train from Fairbanks (10.40 a.m.), Marshall Friday 9 July 2.30 p.m.' + NN, 1),
    dated('ARR-NENANA-U', 'Nenana', 'Nenana boat', 1, S2, 'Steamer Nenana, upriver: Marshall Saturday 10 July 8.00 a.m., Nenana Friday 16 July 6.30 a.m., in time for the evening train to Fairbanks.' + NN, 5)],
    ['to Marshall', 'to Nenana'], 'Alaska Railroad, Tanana and Yukon River Service: Official Guide, May 1948 (the route and the boat); the schedule a model (Brendan), not a printed timetable', 'arrv', 'ARR',
    'Alaska Railroad river service, steamer Nenana, a model sailing in the week of 5 July 1948. Times on the Pacific clock, two hours later than 150th meridian time.')

# ---------------- the Agulleit
NC = 'Northern Commercial Co. landing'
KWIKPAK = page_ll(-1401200, -2500800); APOON = page_ll(-1378000, -2532300)
STM = P('St. Mary\'s', 62.0534, -163.1779, 'St. Mary\'s (Andreafsky), on the Andreafsky River: ' + NC)
R2 = [MAR, P('Pilot Station', 61.9389, -162.8750, NC), STM, P('Akulurak', 62.5522, -164.5528, 'Akulurak, St. Mary\'s Mission: ' + NC), P('Sheldon Point', 62.5317, -164.8486, NC), P('Alakanuk', 62.6889, -164.6153, NC),
      P('Kwiguk', 62.7575, -164.5230, NC), KWIKPAK, APOON, P('Kotlik', 63.0330, -163.5563, NC), P('St. Michael', 63.4781, -162.0392, NC)]
r2, s2 = water_route(R2, 60, 200.0)
_t2 = [0.0]
for i in range(len(s2) - 1):
    a, b = (next(k for k, q in enumerate(r2) if q[2] >= s2[j]['chain'] - .05) for j in (i, i + 1)); _t2.append(_t2[-1] + gmi(r2, a, b))
print('   miles on the map: ' + '; '.join(f"{s['name']} {m:.0f}" for s, m in zip(s2, _t2)))
for s, m in zip(s2, _t2): s['mile'] = s['lmile'] = round(m, 1)
river = _t2[-2]; sea_ = _t2[-1] - river; L15 = 1.5 * H; n = len(s2) - 2
down = river / 12 * H + sea_ / 9 * H + n * L15; up = river / 7 * H + sea_ / 9 * H + n * L15
AN = (' Northern Commercial Co. boat meeting the steamer Nenana at Marshall (Brendan), a MODEL sailing: no timetable is on file. About 12 miles an hour down the river, 7 up, 9 at sea, and an hour and a half at each'
      ' landing (Claude); the order of the landings by the river. The Agulleit was a 45-foot gasoline boat. 150th meridian time, two hours behind Pacific.')
half = lambda x: int(round(x / 1800)) * 1800
def eff(up_):      # the sea leg counted in river miles at the river's speed
    v = 7 if up_ else 12; return _t2[:-1] + [river + sea_ * v / 9]
D0 = 4 * D + 20 * H; U1 = 4 * D + 10 * H; D1 = half(D0 + down); U0 = half(U1 - up)
A1 = sched(s2, r2, list(range(len(s2))), D0, D1, L15, eff(False)); A2 = sched(s2, r2, list(range(len(s2) - 1, -1, -1)), U0, U1, L15, eff(True))
_w = lambda t: f"{DAYS7[(t // D) % 7]} {t // D + 5} July {'noon' if t % D == 12 * H else ptxt(t)}"
mkline('ncc', 'Marshall – Kwiguk – Kotlik – St. Michael', r2, s2, [
    dated('NCC-AGULLEIT-U', 'Agulleit', 'Marshall boat', 1, A2, f'Agulleit, upriver: St. Michael {_w(U0)}, Marshall {_w(U1)}, before the Nenana comes in.' + AN, U0 // D),
    dated('NCC-AGULLEIT-D', 'Agulleit', 'St. Michael boat', 0, A1, f'Agulleit, downriver: Marshall {_w(D0)}, after the Nenana\'s arrival at 2.30 p.m., St. Michael {_w(D1)}'.rstrip('.') + '.' + AN, D0 // D)],
    ['to St. Michael', 'to Marshall'], 'Northern Commercial Co., Marshall - St. Michael, in connection with the steamer Nenana: a model (Brendan), not a printed timetable', 'ncc', 'NCC',
    'Northern Commercial Co. boat Agulleit, a model sailing in the week of 5 July 1948. Times on the Pacific clock, two hours later than 150th meridian time.')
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
AG = {'NCC': ('Northern Commercial Company', 'https://en.wikipedia.org/wiki/Northern_Commercial_Company')}
COL = {'ARR': '26706A', 'NCC': '6A3D8F'}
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
