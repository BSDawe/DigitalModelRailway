"""United States and Cuban steamers from the Official Guide, May 1948 (Brendan's images, 4 Dec 2026):
- Norfolk and Washington, D.C. Steamboat Co. ("The Historic Line"), steamer District of Columbia, Washington - Alexandria - Old Point Comfort - Norfolk, alternate days.
  The advertisement gives May (Washington on odd dates) and June (Washington on even dates). July (Claude): Washington on EVEN dates again, by continuity (June has 30
  days: the June 30 sailing returns from Norfolk July 1 and is back at Washington July 2). Eastern time as printed.
- Hudson River Day Line, New York - Albany and New York - Poughkeepsie, time-table May 22 - October 17, 1948, printed in daylight saving time. Steamers Hendrick Hudson,
  Alexander Hamilton, Robert Fulton, Peter Stuyvesant: which makes which run is not printed, so the boats are unnamed.
- Catalina Island Steamship Line, Wilmington (Catalina Terminal) - Avalon: the line's time table of July 3 - September 12, 1948 (Brendan, 10 Dec 2026), two
  round trips daily and an evening round trip on Monday July 5 and Sunday July 11; Daylight Saving Time as printed.
- Matson Lines, S.S. Lurline, Hawaii passenger service: in the week, from Honolulu July 3 to San Francisco July 8, and from San Francisco July 9 to Honolulu (July 14).
  She sails at 5 p.m. (Brendan, 4 Dec 2026). Drawn to and from the edge of the map's water (the ocean-liner rule); hours at sea at 20 knots (Claude).
- Isle of Pines Steamship Co., Batabano - Nueva Gerona, passengers and freight (March, 1948): Batabano Mon., Wed., Fri. on arrival of the 7.50 p.m. train from Havana,
  Nueva Gerona Sun., Tue., Thu. 8.00 p.m. The Batabano hour and the crossing (8 1/2 hours) ESTIMATED (Claude).
- Eastern Steamship Lines, S.S. Evangeline, 8-day cruises New York (Pier 18, North River) - Bermuda - Nassau - New York, sailing 4.00 p.m. E.D.T. June 18, 28, July 7,
  16 ...: "a day and a night in Bermuda, a day and an evening in Nassau". In the week: the end of the June 28 cruise (Nassau to New York, Tuesday July 6) and the
  July 7 sailing (Bermuda Friday 9 - Saturday 10, Nassau Monday 12). The port days and hours ESTIMATED (Claude, about 16 knots).
- Baltimore Steam Packet Co. ("Old Bay Line"; Brendan, 28 Dec 2026, page 618), steamers City of Norfolk and City of Richmond, Baltimore - Old Point Comfort - Norfolk, nightly each way, printed in daylight saving time. Which ship sails on which night is not printed.
- Peninsular & Occidental Steamship Co. (Brendan, 28 Dec 2026, page 594), S.S. Florida, Miami - Havana, schedule effective April 5, 1948: Miami Mondays and Fridays, Havana Thursdays and Sundays; Eastern Standard Time. She lay in drydock two weeks from about May 14.
- United Fruit Company, Great White Fleet (Brendan, 29 Dec 2026, folder effective June 4, 1948): weekly 17-day cruises New York - Havana - Cristobal - Puerto Barrios - New York; hours of arrival ESTIMATED.
Ports are Claude's approximate points unless noted. Water: the basemap tiles (Brendan's water), lanes by sea.py. Times on the Pacific clock."""
import csv, json, math, os, re
from shapely import STRtree
from shapely.geometry import LineString, MultiPolygon, Polygon
from shapely.ops import unary_union, transform
from nrwn_graph import fwd, MI
import sea
from sea import Sea, SEA_VERSION
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); ROOT = os.path.dirname(HERE)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BOXES = [(-74.10, -73.60, 40.40, 42.70),      # the Hudson and New York harbour
         (-77.10, -75.90, 36.70, 39.40),      # the Potomac and Chesapeake Bay, up to Baltimore
         (-118.60, -118.10, 33.30, 33.80),    # San Pedro Channel
         (-123.20, -122.30, 37.50, 37.95),    # San Francisco Bay and the Golden Gate
         (-83.20, -82.00, 21.60, 22.80),      # the Gulf of Batabano
         (-82.60, -79.80, 23.00, 25.95)]      # the Florida Straits, Miami - Havana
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
_CF = os.path.join(HERE, 'usb_legs.json'); CACHE = json.load(open(_CF)) if os.path.exists(_CF) else {}
def lane(p, q, res, shore=500.0):
    ck = f'{SEA_VERSION}|{p[0]:.5f},{p[1]:.5f}|{q[0]:.5f},{q[1]:.5f}|{res}|{shore}'
    if ck not in CACHE:
        d = math.dist(fwd(*p), fwd(*q)); S = Sea([p, q], res=res, margin=max(8000.0, 0.3 * d), shore=shore); leg, land = S.leg(p, q)
        CACHE[ck] = [[round(x, 6), round(y, 6)] for x, y in leg]
        print(f'   lane {p[0]:.4f},{p[1]:.4f} - {q[0]:.4f},{q[1]:.4f}: over {land * 100:.1f}% land; snaps {S.snap_m(p):.0f} / {S.snap_m(q):.0f} m')
    return [tuple(x) for x in CACHE[ck]]
_UG = list(sea._U.geoms); _UT = STRtree(_UG)
def _thin(P, tol):      # Douglas - Peucker, on projected points; the indices kept
    keep = {0, len(P) - 1}; st = [(0, len(P) - 1)]
    while st:
        i, j = st.pop()
        if j <= i + 1: continue
        (x0, y0), (x1, y1) = P[i], P[j]; L = math.hypot(x1 - x0, y1 - y0) or 1e-9
        d, k = max((abs((x1 - x0) * (P[k][1] - y0) - (y1 - y0) * (P[k][0] - x0)) / L if L > 1 else math.dist(P[k], P[i]), k) for k in range(i + 1, j))
        if d > tol: keep.add(k); st += [(i, k), (k, j)]
    return sorted(keep)
_near = lambda p: any(b[0] <= p[0] <= b[1] and b[2] <= p[1] <= b[3] for b in BOXES)
def _dry(pts):          # metres of a line over land, inside the boxes where the shore is known
    if not _near(pts[0]) or not _near(pts[-1]): return 0.0
    l = LineString([sea.to_xy(*p) for p in pts])
    return l.length - sum(l.intersection(_UG[i]).length for i in _UT.query(l))
def soft(pts, fixed, tol):      # the corners of a course rounded (Brendan, 30 Dec 2026: "less angular"); the ports stay; no more land than before
    out, at = [pts[0]], {fixed[0]: 0}
    for a, b in zip(fixed, fixed[1:]):
        leg = pts[a:b + 1]; K = _thin([fwd(*p) for p in leg], tol); Q = [leg[0]]
        for i, j in zip(K, K[1:]):
            Q += [leg[j]] if _dry([leg[i], leg[j]]) <= _dry(leg[i:j + 1]) + 30 else leg[i + 1:j + 1]
        for rnd in range(3):
            R = [Q[0]]
            for p, q, r in zip(Q, Q[1:], Q[2:]):
                la, lb = math.dist(fwd(*p), fwd(*q)), math.dist(fwd(*q), fwd(*r)); d = min(0.46 * la, 0.46 * lb, 60000.0) if min(la, lb) > 1 else 0
                while d > 15:
                    u = [q[k] + (p[k] - q[k]) * d / la for k in (0, 1)]; v = [q[k] + (r[k] - q[k]) * d / lb for k in (0, 1)]
                    c = [tuple((1 - t) ** 2 * u[k] + 2 * t * (1 - t) * q[k] + t * t * v[k] for k in (0, 1)) for t in ((0, .5, 1) if rnd < 2 else (0, .2, .4, .6, .8, 1))]
                    if _dry(c) <= _dry([tuple(u), q, tuple(v)]) + 5: R += c; break
                    d *= 0.6
                else: R.append(q)
            Q = R + [Q[-1]]
        for p, q in zip(Q, Q[1:]):          # long stretches keep points, so they bend with the projection
            n = max(1, int(math.dist(fwd(*p), fwd(*q)) / 6000)); out += [(p[0] + (q[0] - p[0]) * k / n, p[1] + (q[1] - p[1]) * k / n) for k in range(1, n + 1)]
        at[b] = len(out) - 1
    return out, at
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
    pts, at = soft(pts, [i for _, i in idx] if idx[-1][1] == len(pts) - 1 else [i for _, i in idx] + [len(pts) - 1], 0.8 * res); route = chain(pts)
    return route, [stn(p, route, at[i]) for p, i in idx]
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

# ---------------- Norfolk and Washington, D.C. Steamboat Co.
WAS = port('Washington (Seventh Street wharf)', -77.0225, 38.8795, 'Norfolk & Washington Steamboat Co. terminal, foot of Seventh Street, S.W., Washington (the point APPROXIMATE, Claude).')
ALX = port('Alexandria', -77.0383, 38.8046, 'Alexandria, Va., the steamboat wharf, foot of King Street (the point APPROXIMATE, Claude).')
OPC = port('Old Point Comfort (Government Wharf)', -76.3065, 37.0010, 'Old Point Comfort (Fortress Monroe), Va., Government Wharf (the point APPROXIMATE, Claude).')
NOR = port('Norfolk (Colley Avenue)', -76.3048, 36.8580, 'Norfolk & Washington Steamboat Co. terminal, foot of Colley Avenue, Norfolk (the point APPROXIMATE, Claude).')
nw_route, nw_st = water_route([WAS, ALX, OPC, NOR], 150, 3000.0)
NWN = (' Steamer District of Columbia, Norfolk and Washington, D.C. Steamboat Co. ("The Historic Line"), schedule on alternate days (Official Guide, May 1948): in May'
       ' from Washington on odd dates, in June on even dates; in July from Washington on even dates and from Norfolk on odd dates (Claude, by continuity from June).'
       ' Eastern time as printed.')
NW = [trip(f'NWSB-S{d0 + 5}', 'District of Columbia', 'Norfolk & Washington steamer', _dsvc(d0), 0, [(0, None, '6.30p'), (1, '7.00p', '7.00p'), (2, '+6.40a', '+6.40a'), (3, '+8.00a', None)],
           EST, f'Steamer District of Columbia: Washington {DAYS7[d0 % 7]} July {d0 + 5} 6.30 p.m. to Norfolk 8.00 a.m.' + NWN, 'District of Columbia', d0) for d0 in (-1, 1, 3, 5)]
NW += [trip(f'NWSB-N{d0 + 5}', 'District of Columbia', 'Norfolk & Washington steamer', _dsvc(d0), 1, [(3, None, '5.45p'), (2, '7.00p', '7.00p'), (1, '+6.30a', '+6.30a'), (0, '+7.00a', None)],
            EST, f'Steamer District of Columbia: Norfolk {DAYS7[d0 % 7]} July {d0 + 5} 5.45 p.m. to Washington 7.00 a.m.' + NWN, 'District of Columbia', d0) for d0 in (0, 2, 4, 6)]
mkline('nwsb', 'Washington – Norfolk (Norfolk & Washington Steamboat Co.)', nw_route, nw_st, NW, ['to Norfolk', 'to Washington'],
       'Norfolk and Washington, D.C. Steamboat Co.: Official Guide, May 1948 (Brendan); Eastern time as printed; the July dates Claude\'s reading', 'nwsb', 'NWSB',
       'Norfolk and Washington, D.C. Steamboat Co., steamer District of Columbia, week of 5 July 1948. Times on the Pacific clock, three hours earlier than the Eastern time printed.')

# ---------------- Hudson River Day Line
W42 = port('New York (West 42nd St. Pier)', -74.0030, 40.7610, 'Hudson River Day Line, West 42nd Street pier, New York (the point APPROXIMATE, Claude).')
W125 = port('New York (West 125th St. Pier)', -73.9600, 40.8185, 'Hudson River Day Line, West 125th Street pier, New York (the point APPROXIMATE, Claude).')
INP = port('Indian Point', -73.9520, 41.2720, 'Indian Point (the Day Line\'s park), N.Y. (the point APPROXIMATE, Claude).')
BMT = port('Bear Mountain', -73.9870, 41.3125, 'Bear Mountain dock, N.Y. (the point APPROXIMATE, Claude).')
WPT = port('West Point', -73.9530, 41.3950, 'West Point, N.Y., the south dock (the point APPROXIMATE, Claude).')
NBG = port('Newburgh', -74.0050, 41.5005, 'Newburgh, N.Y. (the point APPROXIMATE, Claude).')
POU = port('Poughkeepsie', -73.9400, 41.7060, 'Poughkeepsie, N.Y. (the point APPROXIMATE, Claude).')
KPT = port('Kingston Point', -73.9585, 41.9300, 'Kingston Point, N.Y. (the point APPROXIMATE, Claude).')
CAT = port('Catskill', -73.8625, 42.2165, 'Catskill Point, N.Y. (the point APPROXIMATE, Claude).')
HUD = port('Hudson', -73.7950, 42.2530, 'Hudson, N.Y. (the point APPROXIMATE, Claude).')
ALB = port('Albany', -73.7480, 42.6460, 'Albany, N.Y., the Day Line landing (the point APPROXIMATE, Claude).')
hr_route, hr_st = water_route([W42, W125, INP, BMT, WPT, NBG, POU, KPT, CAT, HUD, ALB], 100)
HRN = (' Hudson River Day Line, time-table May 22 to October 17, 1948 (Official Guide, May 1948); the steamers Hendrick Hudson, Alexander Hamilton, Robert Fulton and'
       ' Peter Stuyvesant (which makes which run is not printed). Printed in daylight saving time, shown an hour earlier in standard time.')
SVC = {'daily': 'W_1111111', 'xSun': 'W_1111110', 'Sun': 'W_0000001'}
def hrt(tid, svc, d, calls, what):
    return trip(tid, '', 'Day Line steamer', SVC[svc], d, calls, DST, what + HRN)
HR = [hrt('HRDL-N920', 'daily', 0, [(0, None, '9.20a'), (1, '9.40a', '9.40a'), (5, '12.30p', '12.30p'), (6, '1.30p', '1.30p'), (7, '2.25p', '2.25p'), (8, '3.35p', '3.35p'), (9, '3.55p', '3.55p'), (10, '6.15p', None)],
          'New York 9.20 a.m. to Albany 6.15 p.m., daily May 28 - Sept. 12.'),
      hrt('HRDL-N1000x', 'xSun', 0, [(0, None, '10.00a'), (1, '10.20a', '10.20a'), (2, '12.15p', '12.15p'), (3, '12.50p', '12.50p'), (4, '1.10p', '1.10p'), (5, '2.00p', '2.00p'), (6, '3.00p', None)],
          'New York 10.00 a.m. to Poughkeepsie 3.00 p.m., daily May 22 - Oct. 17 (West Point daily except Sunday).'),
      hrt('HRDL-N1000s', 'Sun', 0, [(0, None, '10.00a'), (1, '10.20a', '10.20a'), (2, '12.15p', '12.15p'), (3, '12.50p', '12.50p'), (5, '2.00p', '2.00p'), (6, '3.00p', None)],
          'New York 10.00 a.m. to Poughkeepsie 3.00 p.m., daily May 22 - Oct. 17 (no West Point stop on Sundays).'),
      hrt('HRDL-N830s', 'Sun', 0, [(0, None, '8.30a'), (2, '10.50a', None)], 'New York 8.30 a.m. to Indian Point 10.50 a.m., Sundays May 30 - Aug. 29.'),
      hrt('HRDL-N145s', 'Sun', 0, [(0, None, '1.45p'), (2, '3.50p', '3.50p'), (5, '5.15p', None)], 'New York 1.45 p.m. to Newburgh 5.15 p.m., Sundays May 30 - Sept. 5.'),
      hrt('HRDL-S920', 'daily', 1, [(10, None, '9.20a'), (9, '11.15a', '11.15a'), (8, '11.40a', '11.40a'), (7, '1.00p', '1.00p'), (6, '2.00p', '2.00p'), (5, '2.50p', '2.50p'), (2, '3.50p', '3.50p'), (1, '5.50p', '5.50p'), (0, '6.15p', None)],
          'Albany 9.20 a.m. to New York 6.15 p.m., daily May 29 - Sept. 13.'),
      hrt('HRDL-S400', 'daily', 1, [(6, None, '4.00p'), (5, '4.50p', '4.50p'), (3, '5.45p', '5.45p'), (2, '6.10p', '6.10p'), (1, '8.05p', '8.05p'), (0, '8.30p', None)],
          'Poughkeepsie 4.00 p.m. to New York 8.30 p.m., daily May 22 - Oct. 17 (West Point only in May and from Sept. 14).'),
      hrt('HRDL-S545s', 'Sun', 1, [(5, None, '5.45p'), (2, '7.00p', '7.00p'), (1, '8.50p', '8.50p'), (0, '9.15p', None)], 'Newburgh 5.45 p.m. to New York 9.15 p.m., Sundays May 30 - Sept. 5.')]
mkline('hrdl', 'New York – Albany (Hudson River Day Line)', hr_route, hr_st, HR, ['to Albany', 'to New York'],
       'Hudson River Day Line time-table, May 22 - October 17, 1948: Official Guide, May 1948 (Brendan); daylight time printed, shown in standard time', 'hrdl', 'HRDL',
       'Hudson River Day Line, summer 1948. Times on the Pacific clock, four hours earlier than the daylight saving time printed.')

# ---------------- Catalina Island Steamship Line
WIL = port('Wilmington (Catalina Terminal)', -118.2630, 33.7655, 'Catalina Terminal, foot of Avalon Boulevard, Wilmington (the point APPROXIMATE, Claude); the Pacific Electric boat train from Los Angeles.')
AVA = port('Avalon (Steamer Pier)', -118.3245, 33.3455, 'Steamer Pier, Avalon, Santa Catalina Island (the point APPROXIMATE, Claude).')
ca_route, ca_st = water_route([WIL, AVA], 200)
CAN = (' Catalina Island Steamship Line time table, July 3 - September 12, 1948 (Brendan; eBay listing 287738769598), Daylight Saving Time as printed:'
       ' Wilmington (Catalina Terminal, foot of Avalon Blvd.) - Avalon (Crescent Ave.); the S.S. Avalon and S.S. Catalina (which ship on which sailing is not printed).'
       ' Pacific Electric boat trains from Los Angeles (6th & Main) and Long Beach (Pacific & Ocean).')
CA = [trip('CISL-S1', '', 'Catalina steamer', SVC['daily'], 0, [(0, None, '9.30a'), (1, '11.40a', None)], PDT, 'Wilmington 9.30 a.m. to Avalon 11.40 a.m., daily.' + CAN),
      trip('CISL-S2', '', 'Catalina steamer', SVC['daily'], 0, [(0, None, '10.00a'), (1, '12.15p', None)], PDT, 'Wilmington 10.00 a.m. to Avalon 12.15 p.m., daily.' + CAN),
      trip('CISL-N1', '', 'Catalina steamer', SVC['daily'], 1, [(1, None, '4.30p'), (0, '6.40p', None)], PDT, 'Avalon 4.30 p.m. to Wilmington 6.40 p.m., daily.' + CAN),
      trip('CISL-N2', '', 'Catalina steamer', SVC['daily'], 1, [(1, None, '5.00p'), (0, '7.25p', None)], PDT, 'Avalon 5.00 p.m. to Wilmington 7.25 p.m., daily.' + CAN)]
CA += [trip(f'CISL-SX{d0}', '', 'Catalina steamer', _dsvc(d0), 0, [(0, None, '6.45p'), (1, '8.45p', None)], PDT,
            f'Additional sailing, {DAYS7[d0]} July {d0 + 5}: Wilmington 6.45 p.m. to Avalon 8.45 p.m.' + CAN, None, d0) for d0 in (0, 6)]
CA += [trip(f'CISL-NX{d0}', '', 'Catalina steamer', _dsvc(d0), 1, [(1, None, '9.15p'), (0, '11.25p', None)], PDT,
            f'Additional sailing, {DAYS7[d0]} July {d0 + 5}: Avalon 9.15 p.m. to Wilmington 11.25 p.m.' + CAN, None, d0) for d0 in (0, 6)]
mkline('cisl', 'Wilmington – Avalon (Catalina Island Steamship Line)', ca_route, ca_st, CA, ['to Avalon', 'to Wilmington'],
       'Catalina Island Steamship Line time table, July 3 - September 12, 1948 (Brendan); Daylight Saving Time as printed', 'cisl', 'CISL',
       'Catalina Island Steamship Line, two round trips daily (an evening round trip on Monday July 5 and Sunday July 11), summer 1948.')

# ---------------- Matson Lines, S.S. Lurline
SFM = port('San Francisco (Pier 30/32)', -122.3861576803507, 37.78718226946745, 'Matson Lines, Pier 30/32, the Embarcadero, San Francisco (Brendan, 4 Dec 2026).')
GG = (-122.70, 37.78); EDGE = (-130.70, 35.33)      # outside the Golden Gate; the edge of the map's water on the course for Honolulu (Claude, from the basemap)
_r, _s = water_route([SFM, GG], 200)
_pts = [(p[0], p[1]) for p in _r] + open_sea([GG, EDGE])[1:]; ma_route = chain(soft(_pts, [0, len(_pts) - 1], 160)[0])
ma_st = [dict(_s[0], chain=0.0), dict(name='At sea (for Honolulu)', chain=ma_route[-1][2], lon=EDGE[0], lat=EDGE[1], mile=round(ma_route[-1][2] / MI, 1), lmile=round(ma_route[-1][2] / MI, 1),
         principal=False, kml='', gid=gid(f'At sea {EDGE[0]:.1f} {EDGE[1]:.1f}'), xy=list(EDGE), note='At sea: the edge of the map\'s water on the course for Honolulu; the ship sails on beyond it (or comes in from beyond it).')]
_mh = round(gmi(ma_route, 0, len(ma_route) - 1) / 23.0 * H)       # 20 knots
MAN = (' Matson Lines, Hawaii passenger service (Official Guide, May 1948): sailings on the advertised dates at 5 p.m. (Brendan); hours at sea ESTIMATED at 20 knots'
       ' (Claude). Drawn to the edge of the map\'s water and from it.')
_arr = 3 * D + 8 * H            # Thursday July 8: from Honolulu Saturday July 3, 5 p.m. Hawaii time (7.30 p.m. Pacific standard), 2,091 nautical miles at 20 knots: about 8 a.m. Pacific standard
_dep = 4 * D + 17 * H - PDT     # Friday July 9, 5 p.m. California daylight time
def _dd(t): return t // D
MA = [dict(id='MATSON-LURLINE-E', num='Lurline', name='Matson liner', d0=_dd(_arr - _mh), svc=_dsvc(_dd(_arr - _mh)), dir=1, vessel='Lurline',
           stops=[[1, _arr - _mh - D * _dd(_arr - _mh), _arr - _mh - D * _dd(_arr - _mh), 0], [0, _arr - D * _dd(_arr - _mh), _arr - D * _dd(_arr - _mh), 0]],
           note='S.S. Lurline: from Honolulu Saturday July 3 to San Francisco Thursday July 8 (arrival hour estimated).' + MAN),
      dict(id='MATSON-LURLINE-W', num='Lurline', name='Matson liner', d0=4, svc=_dsvc(4), dir=0, vessel='Lurline',
           stops=[[0, _dep - 4 * D, _dep - 4 * D, 1], [1, _dep - 4 * D + _mh, _dep - 4 * D + _mh, 0]],
           note='S.S. Lurline: San Francisco Friday July 9, 5 p.m., for Honolulu (due Wednesday July 14).' + MAN)]
mkline('matson', 'San Francisco – Honolulu (Matson Lines, Lurline)', ma_route, ma_st, MA, ['to Honolulu', 'to San Francisco'],
       'Matson Lines sailing list, Official Guide, May 1948 (Brendan); 5 p.m. sailings (Brendan); hours at sea estimated', 'matson', 'MATSON',
       'Matson Lines, S.S. Lurline, sailings of the week of 5 July 1948. Times on the Pacific (standard) clock; hours at sea estimated.')

# ---------------- Isle of Pines Steamship Co.
BAT = port('Batabano', -82.2960, 22.6840, 'Surgidero de Batabano, Cuba: the United Railways of Havana station and the steamer wharf (the point APPROXIMATE, Claude).')
NGE = port('Nueva Gerona', -82.8020, 21.8920, 'Nueva Gerona, Isle of Pines, on the Las Casas river (the point APPROXIMATE, Claude).')
ip_route, ip_st = water_route([BAT, NGE], 250)
IPN = (' Isle of Pines Steamship Co., passengers and freight (Official Guide, May 1948; table of March, 1948): Batabano Mondays, Wednesdays and Fridays on arrival of the'
       ' 7.50 p.m. train from Havana; Nueva Gerona Sundays, Tuesdays and Thursdays 8.00 p.m. The Batabano hour (9.30 p.m.) and the crossing (8 1/2 hours) ESTIMATED (Claude).'
       ' Cuban (Eastern standard) time.')
SVC.update({'MoWeFr': 'W_1010100', 'SuTuTh': 'W_0101001'})
IP = [trip('IOP-S', '', 'Isle of Pines steamer', SVC['MoWeFr'], 0, [(0, None, '~9.30p'), (1, '~+6.00a', None)], EST, 'Batabano (after the 7.50 p.m. train from Havana) to Nueva Gerona, Mondays, Wednesdays and Fridays.' + IPN),
      trip('IOP-N', '', 'Isle of Pines steamer', SVC['SuTuTh'], 1, [(1, None, '8.00p'), (0, '~+4.30a', None)], EST, 'Nueva Gerona 8.00 p.m. to Batabano, Sundays, Tuesdays and Thursdays.' + IPN)]
mkline('iop', 'Batabano – Nueva Gerona (Isle of Pines Steamship Co.)', ip_route, ip_st, IP, ['to Nueva Gerona', 'to Batabano'],
       'Isle of Pines Steamship Co., Official Guide, May 1948 (Brendan); hours estimated', 'iop', 'IOP',
       'Isle of Pines Steamship Co., Batabano - Nueva Gerona, 1948. Times on the Pacific clock; the Batabano hour and the crossing estimated.')
# ---------------- Eastern Steamship Lines, S.S. Evangeline cruises (Brendan, 4 Dec 2026: the Official Guide ESL page)
NY18 = port('New York (Pier 18, North River)', -74.0135, 40.7115, 'Pier 18, North River, New York: Eastern Steamship Lines (the point APPROXIMATE, Claude).')
BDA = dict(name='Hamilton, Bermuda (No. 1 Dock)', gid='PORT_HAMILTON_BERMUDA_NO_1_DOCK', lon=-64.78596181954445, lat=32.29186871618858, note='No. 1 Dock, Front Street, Hamilton, Bermuda (Brendan, 1 Dec 2026)')
NAS = port('Nassau (Prince George Wharf)', -77.3430, 25.0795, 'Prince George Wharf, Nassau, Bahamas (the point APPROXIMATE, Claude).')
BDA_WAY = [(-64.62, 32.48), (-64.62, 32.40), (-64.645, 32.395), (-64.72, 32.41), (-64.80, 32.40), (-64.85, 32.38), (-64.86, 32.33), (-64.83, 32.30), (-64.80, 32.29)]   # as lo_build.py (the Fort Amherst)
NEP = [(-76.80, 25.75), (-77.10, 25.35), (-77.36, 25.095)]          # the Northeast Providence Channel into Nassau harbour (Claude)
_r, _s = water_route([NY18, (-73.80, 40.45)], 200, 2000.0)
_ny = [(p[0], p[1]) for p in _r]
_pts = _ny + open_sea([_ny[-1], BDA_WAY[0]])[1:] + open_sea(BDA_WAY + [(BDA['lon'], BDA['lat'])], 0.005)[1:]
_ib = len(_pts) - 1
BDA_OUT = [(-64.60, 32.34), (-64.70, 32.24), (-64.88, 32.18), (-65.10, 32.12)]          # out by the same channel, then round the east and south of the islands (Claude)
_pts += open_sea([(BDA['lon'], BDA['lat'])] + BDA_WAY[:0:-1], 0.005)[1:] + open_sea([BDA_WAY[1]] + BDA_OUT + NEP + [(NAS['lon'], NAS['lat'])])[1:]
_in = len(_pts) - 1
_pts += open_sea([(NAS['lon'], NAS['lat'])] + NEP[::-1] + [_ny[-1]])[1:] + _ny[::-1][1:]
_pts, _to = soft(_pts, [0, _ib, _in, len(_pts) - 1], 160); _ib, _in = _to[_ib], _to[_in]; ev_route = chain(_pts)
ev_st = [stn(NY18, ev_route, 0), stn(BDA, ev_route, _ib), stn(NAS, ev_route, _in), stn(NY18, ev_route, len(ev_route) - 1)]
EVN = (' S.S. Evangeline, Eastern Steamship Lines, 8-day cruises New York - Bermuda - Nassau - New York (Official Guide, May 1948): sailings 4.00 p.m. E.D.T. June 18, 28,'
       ' July 7, 16, 26 ...; "a day and a night in Bermuda, a day and an evening in Nassau". Port days and hours ESTIMATED (Claude, about 16 knots).')
AST = DST                       # Bermuda: Atlantic standard time = Eastern daylight time
EV = [dict(id='ESL-EVANGELINE-0628', num='Evangeline', name='Eastern Steamship Lines', d0=-2, svc=_dsvc(-2), dir=1, vessel='Evangeline',
           stops=[[2, 24 * H - EST, 24 * H - EST, 0], [3, 3 * D + 12 * H - DST, 3 * D + 12 * H - DST, 0]],
           note='S.S. Evangeline, the June 28 cruise: Nassau Saturday night July 3 (estimated) to New York Tuesday July 6 (estimated).' + EVN),
      dict(id='ESL-EVANGELINE-0707', num='Evangeline', name='Eastern Steamship Lines', d0=2, svc=_dsvc(2), dir=0, vessel='Evangeline',
           stops=[[0, 16 * H - DST, 16 * H - DST, 1], [1, 2 * D + 8 * H - AST, 3 * D + 12 * H - AST, 0], [2, 5 * D + 8 * H - EST, 5 * D + 8 * H - EST, 0]],
           note='S.S. Evangeline, the July 7 cruise: New York Wednesday 4.00 p.m. E.D.T.; Bermuda Friday 9 - Saturday 10; Nassau Monday 12 (estimated).' + EVN)]
mkline('esle', 'New York – Bermuda – Nassau cruises (Eastern Steamship Lines, Evangeline)', ev_route, ev_st, EV, ['to Bermuda and Nassau', 'to New York'],
       'Eastern Steamship Lines, Official Guide, May 1948 (Brendan); sailing dates and New York hour as printed, the rest estimated', 'esl', 'ESL',
       'Eastern Steamship Lines, S.S. Evangeline, New York - Bermuda - Nassau cruises, week of 5 July 1948. Times on the Pacific clock; all but the New York sailing hour estimated.')
# ---------------- Baltimore Steam Packet Co. (the Old Bay Line)
BAL = port('Baltimore (Light Street)', -76.6112, 39.2815, 'Baltimore Steam Packet Co. wharf, Light Street, foot of Barre, Baltimore (the point APPROXIMATE, Claude).')
NOB = port('Norfolk (Old Bay Line)', -76.2965, 36.8455, 'Old Bay Line wharf, Norfolk (the point APPROXIMATE, Claude).')
ob_route, ob_st = water_route([BAL, OPC, NOB], 200, 4000.0)
OBN = (' Baltimore Steam Packet Co. ("Old Bay Line"), steamers City of Norfolk and City of Richmond, daily, including Sundays (Official Guide, May 1948; which ship sails on which night is not printed).'
       ' Printed in daylight saving time, shown an hour earlier in standard time.')
OB = [trip('OBL-S', '', 'Old Bay Line steamer', SVC['daily'], 0, [(0, None, '6.30p'), (1, '+5.30a', '+5.30a'), (2, '+6.30a', None)], DST, 'Baltimore 6.30 p.m. to Norfolk 6.30 a.m., daily.' + OBN),
      trip('OBL-N', '', 'Old Bay Line steamer', SVC['daily'], 1, [(2, None, '6.30p'), (1, '7.30p', '7.30p'), (0, '+6.30a', None)], DST, 'Norfolk 6.30 p.m. to Baltimore 6.30 a.m., daily.' + OBN)]
mkline('obl', 'Baltimore – Norfolk (Old Bay Line)', ob_route, ob_st, OB, ['to Norfolk', 'to Baltimore'],
       'Baltimore Steam Packet Co. (Old Bay Line): Official Guide, May 1948 (Brendan); daylight time printed, shown in standard time', 'obl', 'OBL',
       'Baltimore Steam Packet Company, the Old Bay Line, 1948. Times on the Pacific clock, four hours earlier than the daylight saving time printed.')

# ---------------- Cape Charles - Norfolk: the Pennsylvania's own steamer and the Virginia Ferry Corporation (Official Guide, May 1948, page 311; transcribed at the head of timetables_prr/src/p311_312_delmarva.txt; Brendan, 2 Jan 2027: both)
CCH = dict(name='Cape Charles, Va.', gid='PRR_CAPE_CHARLES_VA', lon=-76.018853, lat=37.265403, note='Cape Charles, Va.: the Pennsylvania station and the ferry terminal beside it, as in 1948 (Brendan, 2 Jan 2027).')
NBA = dict(name='Norfolk (C&O pier)', gid='PORT_NORFOLK_C_O_PIER', lon=-76.2965, lat=36.8480, note='The landing at the foot of Brooke Avenue, Norfolk, a joint station of the C. & O. and the Pennsylvania (the point APPROXIMATE, Claude).')
LCK = port('Little Creek', -76.1800, 36.909803, 'Little Creek, Va., the Virginia Ferry Corporation terminal (Brendan, 2 Jan 2027, from Wikipedia); bus to Norfolk.')
pc_route, pc_st = water_route([CCH, OPC, NBA], 150, 1500.0)
PCN = (' The Pennsylvania Railroad\'s own steamer Cape Charles - Old Point Comfort - Norfolk, daily, printed with the trains it meets (Official Guide, May 1948, Table 78). Eastern standard time as printed.'
       ' The ship, the Elisha Lee, is not named there: she was on the run in 1948 but for repairs, by the P.R.R. chronology of the P.R.R. Technical & Historical Society.')
PC = [trip(f'PRRS-{i}', 'Elisha Lee', 'PRR steamer', SVC['daily'], d, c, EST, w + PCN, 'Elisha Lee') for i, d, c, w in (
      ('S1', 0, [(0, None, '6.55a'), (1, '8.55a', '8.55a'), (2, '9.45a', None)], 'Cape Charles 6.55 a.m. to Norfolk 9.45 a.m., from The Cavalier (No. 469).'),
      ('S2', 0, [(0, None, '3.55p'), (1, '5.55p', '5.55p'), (2, '6.50p', None)], 'Cape Charles 3.55 p.m. to Norfolk 6.50 p.m., from the Del-Mar-Va Express (No. 455).'),
      ('N1', 1, [(2, None, '10.20a'), (1, '11.20a', '11.20a'), (0, '1.20p', None)], 'Norfolk 10.20 a.m. to Cape Charles 1.20 p.m., for the Del-Mar-Va Express (No. 454).'),
      ('N2', 1, [(2, None, '7.45p'), (1, '8.40p', '8.40p'), (0, '10.40p', None)], 'Norfolk 7.45 p.m. to Cape Charles 10.40 p.m., for The Cavalier (No. 468).'))]
mkline('prrs', 'Cape Charles – Old Point Comfort – Norfolk (PRR steamer)', pc_route, pc_st, PC, ['to Norfolk', 'to Cape Charles'],
       'Pennsylvania Railroad steamer: Official Guide, May 1948, Table 78 (April 25, 1948)', 'prrf', 'PRR',
       'The Pennsylvania Railroad steamer Cape Charles - Norfolk, 1948. Times on the Pacific clock, three hours earlier than the Eastern standard time printed.')
vf_route, vf_st = water_route([CCH, LCK], 150, 1500.0)
VFN = (' Virginia Ferry Corporation, Cape Charles - Little Creek, daily, 1 hour 45 minutes; bus between Little Creek and Norfolk (Official Guide, May 1948, Pennsylvania Railroad Table 79). Eastern standard time as printed.'
       ' Which ship made which sailing is not printed.')
VF = []
for d, ts in ((0, '3.00a 5.45a 7.15a 8.45a 10.15a 11.45a 1.15p 2.45p 4.15p 5.45p 7.15p 8.45p 10.15p 11.45p'), (1, '3.30a 5.00a 6.30a 8.00a 9.30a 11.00a 12.30p 2.00p 3.30p 5.00p 6.30p 8.00p 9.30p 11.00p')):
    for x in ts.split():
        e = hm(x) + 6300; ar = f"{(e // 3600 - 1) % 12 + 1}.{e % 3600 // 60:02d}{'p' if e % D >= 43200 else 'a'}"; ar = ('+' if e >= D else '') + ar
        add = ' An additional sailing, printed without its arrival (estimated).' if x == '3.30a' else ''; a, b = (0, 1) if d == 0 else (1, 0)
        VF.append(trip(f"VFC-{'SN'[d]}{hm(x) // 60:04d}", '', 'Virginia Ferry steamer', SVC['daily'], d, [(a, None, x), (b, ('~' if add else '') + ar, None)], EST, f"{('Cape Charles', 'Little Creek')[d]} {x[:-1]} {x[-1]}.m. to {('Little Creek', 'Cape Charles')[d]}." + add + VFN))
mkline('vfc', 'Cape Charles – Little Creek (Virginia Ferry Corporation)', vf_route, vf_st, VF, ['to Little Creek', 'to Cape Charles'],
       'Virginia Ferry Corporation: Official Guide, May 1948, Pennsylvania Railroad Table 79', 'vfc', 'VFC',
       'Virginia Ferry Corporation, Cape Charles - Little Creek, 1948. Times on the Pacific clock, three hours earlier than the Eastern standard time printed.')
# ---------------- Norfolk harbour: the ferries printed with trains (Brendan, 2 Jan 2027: the ones that have times). The Guide gives the hour at Norfolk and the train's hour across the water; the boat's own hour there is estimated.
NCP = port('Norfolk (Commercial Place)', -76.2915, 36.8443, 'The Portsmouth ferry landing, foot of Commercial Place, Norfolk (the point APPROXIMATE, Claude).')
PHS = port('Portsmouth (High Street)', -76.2972, 36.8353, 'The ferry landing at the foot of High Street, Portsmouth, Va. (the point APPROXIMATE, Claude).')
NSF = port('Norfolk (Southern Railway ferry)', -76.2985, 36.8515, 'The Southern Railway ferry landing, Norfolk (the point APPROXIMATE, Claude).')
PPT = dict(name='Pinners Point, Va.', gid='SOU_PINNERS_POINT_VA', lon=-76.312716, lat=36.853373, note='Pinners Point, Va.: the Southern Railway terminal and its ferry.')
np_route, np_st = water_route([NCP, PHS], 60, 100.0)
NPN = (' The ferry Norfolk - Portsmouth, as the Seaboard Air Line prints it with its trains (Official Guide, May 1948, pages 605 and 606): the hour at Norfolk as printed, the hour at Portsmouth ESTIMATED (Claude). Only the boats printed with trains are shown; others ran between them. Eastern standard time.')
NP = [trip(f'NPF-{i}', 'Ferry', 'Norfolk - Portsmouth ferry', SVC['daily'], d, c, EST, w + NPN) for i, d, c, w in (
      ('S1', 0, [(0, None, '9.40a'), (1, '~9.52a', None)], 'Norfolk 9.40 a.m., for Seaboard No. 13, Portsmouth 10.00 a.m.'), ('S2', 0, [(0, None, '4.50p'), (1, '~5.02p', None)], 'Norfolk 4.50 p.m., for Seaboard No. 17, Portsmouth 5.10 p.m.'),
      ('N1', 1, [(1, None, '~10.23a'), (0, '10.35a', None)], 'From Seaboard No. 18, Portsmouth 10.20 a.m., to Norfolk 10.35 a.m.'), ('N2', 1, [(1, None, '~7.18p'), (0, '7.30p', None)], 'From Seaboard No. 14, Portsmouth 7.15 p.m., to Norfolk 7.30 p.m.'))]
mkline('npf', 'Norfolk – Portsmouth (ferry, with the Seaboard trains)', np_route, np_st, NP, ['to Portsmouth', 'to Norfolk'], 'Seaboard Air Line Railroad: Official Guide, May 1948, pages 605 and 606', 'npf', 'NPF',
       'The ferry Norfolk - Portsmouth, the sailings printed with the Seaboard trains, 1948. Times on the Pacific clock, three hours earlier than the Eastern standard time printed.')
sf_route, sf_st = water_route([NSF, PPT], 60, 100.0)
SFN = (' Southern Railway ferry Norfolk - Pinners Point (Official Guide, May 1948, Table 5, January 18, 1948): the hour at Norfolk as printed, the hour at Pinners Point ESTIMATED (Claude). Eastern standard time.')
SF = [trip('SOUF-S', 'Southern Ferry', 'Southern Ferry', SVC['daily'], 0, [(0, None, '7.00p'), (1, '~7.12p', None)], EST, 'Norfolk 7.00 p.m., for No. 3, Pinners Point 7.20 p.m.' + SFN),
      trip('SOUF-N', 'Southern Ferry', 'Southern Ferry', SVC['daily'], 1, [(1, None, '~8.18a'), (0, '8.30a', None)], EST, 'From No. 4, Pinners Point 8.05 a.m., to Norfolk 8.30 a.m.' + SFN)]
mkline('souf', 'Norfolk – Pinners Point (Southern ferry)', sf_route, sf_st, SF, ['to Pinners Point', 'to Norfolk'], 'Southern Railway, Official Guide, May 1948 (Table 5)', 'souf', 'SOU',
       'The Southern Railway ferry Norfolk - Pinners Point, 1948. Times on the Pacific clock, three hours earlier than the Eastern standard time printed.')
# ---------------- Peninsular & Occidental Steamship Co., S.S. Florida
MIA = port('Miami (Municipal Pier No. 2)', -80.1845, 25.7800, 'Municipal Pier No. 2, Miami, Fla. (the point APPROXIMATE, Claude).')
HAV = port('Havana (Arsenal wharf)', -82.3512, 23.1305, 'Espigon del Arsenal, Havana, by the Central Station (the point APPROXIMATE, Claude).')
fl_route, fl_st = water_route([MIA, (-80.1300, 25.7610), (-80.0600, 25.6500), (-80.0700, 25.3000), (-80.2500, 24.9500), (-80.7500, 24.5800), (-82.3650, 23.1650), HAV], 250)
FLN = (' S.S. Florida, Peninsular & Occidental Steamship Co., spring and summer schedule effective April 5, 1948 (Official Guide, May 1948): Miami Mondays and Fridays 6.00 p.m., Havana Tuesdays and Saturdays 8.00 a.m.;'
       ' Havana Thursdays and Sundays 6.00 p.m., Miami Fridays and Mondays 8.30 a.m. Eastern Standard Time as printed. The course drawn is Claude\'s, outside the Florida reef.')
SVC.update({'MoFr': 'W_1000100', 'ThSu': 'W_0001001'})
FL = [trip('PNO-S', 'Florida', 'P. & O. steamer', SVC['MoFr'], 0, [(0, None, '6.00p'), (1, '+8.00a', None)], EST, 'Miami 6.00 p.m. to Havana 8.00 a.m., Mondays and Fridays.' + FLN, 'Florida'),
      trip('PNO-N', 'Florida', 'P. & O. steamer', SVC['ThSu'], 1, [(1, None, '6.00p'), (0, '+8.30a', None)], EST, 'Havana 6.00 p.m. to Miami 8.30 a.m., Thursdays and Sundays.' + FLN, 'Florida')]
mkline('pno', 'Miami – Havana (Peninsular & Occidental Steamship Co., Florida)', fl_route, fl_st, FL, ['to Havana', 'to Miami'],
       'Peninsular & Occidental Steamship Co., Official Guide, May 1948 (Brendan), schedule effective April 5, 1948', 'pno', 'PNO',
       'Peninsular & Occidental Steamship Co., S.S. Florida, Miami - Havana, summer 1948. Times on the Pacific clock, three hours earlier than the Eastern Standard Time printed.')
# ---------------- United Fruit Company, the Great White Fleet (Brendan, 29 Dec 2026)
NY3 = port('New York (Pier 3, North River)', -74.0172, 40.7068, 'Pier 3, North River, New York: United Fruit Company (the point APPROXIMATE, Claude).')
UHA = port('Havana (United Fruit)', -82.3478, 23.1368, 'Havana, Cuba: the United Fruit steamers (the point APPROXIMATE, Claude).')
UCR = port('Cristobal (United Fruit)', -79.9060, 9.3520, 'Cristobal, Canal Zone: the United Fruit steamers (the point APPROXIMATE, Claude); the Panama Railroad at Colon beside it.')
UPB = port('Puerto Barrios (pier)', -88.6035, 15.7365, 'Puerto Barrios, Guatemala: the railway pier (the point APPROXIMATE, Claude); the International Railways of Central America beside it.')
_xy = lambda p: (p['lon'], p['lat'])
COAST = [(-73.90, 39.00), (-74.80, 35.00), (-78.00, 32.00), (-79.90, 29.00), (-79.65, 26.80), (-79.75, 25.20), (-80.60, 24.35)]     # off the coast and through the Florida Straits (courses Claude's)
HMO = [(-82.3650, 23.1650), (-82.3560, 23.1465), (-82.3470, 23.1420)]             # Havana harbour mouth
BARR = [(-87.40, 16.50), (-88.15, 15.99), (-88.55, 16.00), (-88.68, 15.97), (-88.68, 15.88), (-88.62, 15.76)]     # into the Bay of Amatique
_r, _s = water_route([NY3, (-73.80, 40.45)], 200, 2000.0); _ny = [(q[0], q[1]) for q in _r]; _pts = list(_ny); _at = []
for _way, _p in ((COAST + HMO, UHA), (HMO[::-1] + [(-84.50, 23.05), (-85.30, 21.90), (-84.70, 21.20), (-82.50, 18.50), (-80.90, 14.00), (-80.30, 11.00), (-79.92, 9.50), (-79.915, 9.385)], UCR),
                 ([(-79.915, 9.385), (-79.92, 9.50), (-81.30, 13.90), (-82.00, 16.30), (-84.50, 16.90)] + BARR, UPB)):
    _pts += open_sea([_pts[-1]] + _way + [_xy(_p)])[1:]; _at.append(len(_pts) - 1)
_pts += open_sea([_pts[-1]] + BARR[::-1] + [(-86.00, 18.00), (-85.40, 21.80), (-84.50, 23.20), (-82.50, 23.75)] + COAST[::-1] + [_ny[-1]])[1:] + _ny[::-1][1:]
_pts, _to = soft(_pts, [0] + _at + [len(_pts) - 1], 160); _at = [_to[i] for i in _at]
uf_route = chain(_pts); uf_st = [stn(NY3, uf_route, 0)] + [stn(_p, uf_route, _i) for _p, _i in zip((UHA, UCR, UPB), _at)] + [stn(NY3, uf_route, len(uf_route) - 1)]
CST = 2 * H
UFN = (' United Fruit Company, Great White Fleet, 17-day cruises from New York every Friday (folder effective June 4, 1948): New York (Pier 3, North River) Friday noon; Havana Monday p.m. to Wednesday 5 p.m.;'
       ' Cristobal Saturday a.m. to Sunday 1 a.m.; Puerto Barrios Tuesday a.m. to Wednesday 7 p.m.; New York Monday p.m. Arrivals are printed only as a.m. or p.m.: the hours here (7 a.m., 2 p.m.) ESTIMATED (Claude).'
       ' New York in daylight saving time. The ship is not named.')
_UF = [(0, None, 12 * H - DST), (1, 3 * D + 14 * H - EST, 5 * D + 17 * H - EST), (2, 8 * D + 7 * H - EST, 9 * D + 1 * H - EST), (3, 11 * D + 7 * H - CST, 12 * D + 19 * H - CST), (4, 17 * D + 14 * H - DST, None)]     # from the Friday
def uft(sail, dt, i0, i1):      # the calls i0..i1 of the cruise that left New York on day `sail` (0 = Monday July 5)
    c = _UF[i0:i1 + 1]; k = c[0][2] // D; st_ = []
    for n, (i, a, b) in enumerate(c):
        a_ = b if n == 0 or a is None else a; b_ = a if n == len(c) - 1 or b is None else b
        st_.append([i, a_ - k * D, b_ - k * D, 1 if n == 0 else 0])
    return dict(id=f'UFC-{dt[0]}', num='', name='Great White Fleet', d0=sail + k, svc=_dsvc(sail + k), dir=0, stops=st_, note=f'The cruise from New York of Friday {dt[1]}.' + UFN)
UF = [uft(-17, ('0618', 'June 18'), 3, 4), uft(-10, ('0625', 'June 25'), 2, 4), uft(-3, ('0702', 'July 2'), 0, 3), uft(4, ('0709', 'July 9'), 0, 1)]
mkline('ufc', 'New York – Havana – Cristobal – Puerto Barrios (United Fruit Company)', uf_route, uf_st, UF, ['New York – Havana – Cristobal – Puerto Barrios – New York', 'to New York'],
       'United Fruit Company, Great White Fleet folder effective June 4, 1948 (Brendan; eBay listing 287628051294); hours of arrival estimated', 'ufc', 'UFC',
       'United Fruit Company, Great White Fleet, weekly 17-day cruises from New York, 1948. Times on the Pacific clock; hours of arrival estimated.')
# ---------------- Moore-McCormack Lines, the Good Neighbor Fleet (Brendan, 30 Dec 2026: the brochure of January 1948): every second Friday from New York, 38 days, Rio de Janeiro, Santos, Montevideo, Buenos Aires,
# Santos, Rio, Trinidad (Wednesday 2 a.m. - 5 p.m.), New York Monday 7 a.m. The S.S. Brazil sailed on Friday June 4, 1948 (Brooklyn Eagle, June 20, 1948), so she calls at Trinidad on Wednesday July 7. The other two ships are off the map all week.
NYM = port('New York (Pier 32, North River)', -74.0130, 40.7262, 'Pier 32, North River, New York: Moore-McCormack Lines (the point APPROXIMATE, Claude).')
POS = port('Port of Spain', -61.5300, 10.6450, 'Port of Spain, Trinidad: the Moore-McCormack steamers (the point APPROXIMATE, Claude).')
EDG = (-60.0500, 10.8500)       # the edge of the map's water on the course from Rio de Janeiro
_in = [(-60.55, 10.98), (-61.00, 10.95), (-61.50, 10.86), (-61.78, 10.72), (-61.66, 10.66)]; _out = [(-61.66, 10.66), (-61.80, 10.73), (-62.30, 12.50), (-63.20, 16.50), (-63.80, 18.35), (-66.60, 21.50), (-67.60, 26.00), (-70.80, 34.50)]
_r, _s = water_route([NYM, (-73.80, 40.45)], 200, 2000.0); _ny = [(q[0], q[1]) for q in _r]
_pts = open_sea([EDG] + _in + [(POS['lon'], POS['lat'])], 0.01); _k = len(_pts) - 1
_pts += open_sea([(POS['lon'], POS['lat'])] + _out + [_ny[-1]])[1:] + _ny[::-1][1:]
_pts, _to = soft(_pts, [0, _k, len(_pts) - 1], 160); mm_route = chain(_pts); _k = _to[_k]
mm_st = [dict(name='At sea (from Rio de Janeiro)', chain=0.0, lon=EDG[0], lat=EDG[1], mile=0.0, lmile=0.0, principal=False, kml='', gid=gid('At sea off Trinidad'), xy=list(EDG), note="At sea: the edge of the map's water on the course from Rio de Janeiro; the ship comes in from beyond it."),
         stn(POS, mm_route, _k), stn(NYM, mm_route, len(mm_route) - 1)]
_ma = 2 * H - DST + D; _mt = _ma - round(gmi(mm_route, 0, _k) / 20.0 * H)       # Trinidad time: as New York's daylight time; from Tuesday; 17 knots
MM = [dict(id='MML-BRAZIL-0604', num='Brazil', name='Good Neighbor Fleet', d0=1, svc=_dsvc(1), dir=0, vessel='Brazil', stops=[[0, _mt, _mt, 0], [1, _ma, D + 17 * H - DST, 1], [2, 6 * D + 7 * H - DST, 6 * D + 7 * H - DST, 0]],
           note='S.S. Brazil, the 38-day cruise from New York of Friday June 4: from Rio de Janeiro (Wednesday June 30, 2 a.m.); Trinidad Wednesday July 7, 2 a.m. to 5 p.m.; New York Monday July 12, about 7 a.m. Moore-McCormack Lines, the Good Neighbor Fleet to South America, every second Friday (brochure, January 1948). The hour at the edge of the map is estimated; New York in daylight saving time.')]
mkline('mml', 'New York – Rio de Janeiro – Buenos Aires – Trinidad (Moore-McCormack Lines)', mm_route, mm_st, MM, ['to Trinidad and New York', ''],
       'Moore-McCormack Lines brochure, January 1948 (Brendan; eBay listing 327515108276)', 'mml', 'MML', 'Moore-McCormack Lines, S.S. Brazil, northbound by Trinidad to New York, week of 5 July 1948. Times on the Pacific clock.')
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
AG = {'MML': ('Moore-McCormack Lines', 'https://en.wikipedia.org/wiki/Moore-McCormack'),
      'UFC': ('United Fruit Company', 'https://en.wikipedia.org/wiki/United_Fruit_Company'),
      'NWSB': ('Norfolk and Washington, D.C. Steamboat Company', 'https://en.wikipedia.org/wiki/Norfolk_and_Washington_Steamboat_Company'),
      'HRDL': ('Hudson River Day Line', 'https://en.wikipedia.org/wiki/Hudson_River_Day_Line'),
      'CISL': ('Catalina Island Steamship Line', 'https://en.wikipedia.org/wiki/SS_Catalina'),
      'MATSON': ('Matson Lines', 'https://en.wikipedia.org/wiki/Matson,_Inc.'),
      'PRR': ('Pennsylvania Railroad', 'https://en.wikipedia.org/wiki/Pennsylvania_Railroad'), 'NPF': ('Norfolk - Portsmouth ferry', 'https://en.wikipedia.org/wiki/Elizabeth_River_Ferry'), 'SOU': ('Southern Railway', 'https://en.wikipedia.org/wiki/Southern_Railway_(U.S.)'), 'VFC': ('Virginia Ferry Corporation', 'https://en.wikipedia.org/wiki/Little_Creek-Cape_Charles_Ferry'),
      'OBL': ('Baltimore Steam Packet Company', 'https://en.wikipedia.org/wiki/Baltimore_Steam_Packet_Company'),
      'PNO': ('Peninsular & Occidental Steamship Company', 'https://en.wikipedia.org/wiki/Peninsular_and_Occidental_Steamship_Company'),
      'IOP': ('Isle of Pines Steamship Company', 'https://en.wikipedia.org/wiki/Isla_de_la_Juventud')}
COL = {'PRR': '7C3030', 'VFC': '2A6B73', 'NPF': '2A6B73', 'SOU': '1F6B3A', 'MML': '2F6B4A', 'UFC': 'A87A12', 'OBL': 'A63A2A', 'PNO': '1F4E79', 'ESL': '7A2430', 'NWSB': '2E5E3E', 'HRDL': '7A5C12', 'CISL': '1F6F8B', 'MATSON': '2B5C9E', 'IOP': '8B3A62'}
ah = have('agency.txt')
for a, (n, u) in AG.items():
    if a not in ah: app('agency.txt', [[a, n, u, 'America/Vancouver', 'en', '']])
gseen = have('stops.txt')
for L, ag, desc in GT_ROWS:
    rid = L['key'].upper(); st = L['stations']
    app('routes.txt', [[rid, ag, L['label'], ' – '.join(s['name'] for s in st), 4, COL[ag], 'FFFFFF', desc]])
    new = [[s['gid'], s['name'] + ('' if s['gid'].startswith(('PRR_', 'SOU_')) else ' (steamer landing)'), f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    gseen |= {r[0] for r in new}; app('stops.txt', new)
    for t in L['trips']:
        i0, i1 = t['stops'][0][0], t['stops'][-1][0]
        pts_ = [p for p in L['route'] if min(st[i0]['chain'], st[i1]['chain']) - 0.05 <= p[2] <= max(st[i0]['chain'], st[i1]['chain']) + 0.05]
        if i0 > i1: pts_ = pts_[::-1]
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{abs(p[2] - pts_[0][2]):.1f}'] for k, p in enumerate(pts_)])
        app('trips.txt', [[rid, t['svc'], t['id'], st[i1]['name'], t['num'], t['dir'], t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a_), fmt(b_), st[i]['gid'], k, f"{abs(st[i]['chain'] - st[i0]['chain']):.1f}", tp] for k, (i, a_, b_, tp) in enumerate(t['stops'], 1)])
