"""Lake Ontario boats (Brendan, 5 November 2026), and the Pointe au Baril Island Transport on Georgian Bay (7 November 2026, see below): the Canadian National steamers Toronto - Port Dalhousie (S.S. Dalhousie City and S.S. Northumberland,
meeting the Niagara, St. Catharines & Toronto cars at Port Dalhousie) and the Ontario Car Ferry Co. (CN and Baltimore & Ohio) S.S. Ontario, Cobourg - Genesee
Docks (port of Rochester, N.Y.).

Source: the May 1948 Official Guide, beside the NS&T tables (dmr-sources scans/og1948_cnq/nst_cn_steamers_condensed.png).
Steamers, "Schedule effective May 21 until June 4, inclusive", 32 miles, printed in Daylight Saving time (shown here in standard time, an hour earlier):
leave Port Dalhousie double-dagger 8.30 a.m. (daily except Saturday), ) 11.05, disc 11.05 a.m., k 4.45 (Saturday), disc 6.30, k 10.05 p.m., (May 23 only) 12.00 night;
leave Toronto disc 8.15 a.m., disc 2.00, k 2.00, square 5.45 (Friday, and May 31), k 7.30, disc 9.30 p.m. Signs (the page's footnotes, Brendan): disc Sunday
and May 24 only, ) Monday May 31 only (left out), square Friday and May 31 only, k Saturday only, double dagger daily except Saturday. Crossing 2 h 30 min,
estimated from the Saturday turns (Toronto 2.00, Port Dalhousie 4.45, Toronto 7.30, Port Dalhousie 10.05). Which ship makes which sailing is estimated (two
ships on Sundays). The 12.00 night sailing of May 23 only is left out.
Car ferry, "Ontario Car Ferry Service between Cobourg, Ont., and Genesee Docks (Port of Rochester)", Eastern time: summer service daily June 30 - Sept. 12
(spring: Sunday, Monday, Thursday and Saturday from May 29): Genesee Docks 8.00 a.m., Cobourg 1.00 p.m.; Cobourg 3.00 p.m., Genesee Docks 8.00 p.m.
Points (Brendan): Toronto CN wharf, Port Dalhousie = the CN (Welland Railway) station point, Cobourg CN wharf, Genesee Docks. Water: Brendan's basemap tiles
and the Great Lakes layer (water_east.json, for the United States side). Times shown on the Pacific clock. Run after on_build."""
import csv, json, math, os, re
from shapely.geometry import MultiPolygon, Polygon
from shapely.ops import unary_union
from nrwn_graph import fwd, MI
import sea
from sea import Sea, SEA_VERSION
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); ROOT = os.path.dirname(HERE)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BOX = (-79.50, -77.45, 43.10, 44.05)
PAB_BOX = (-80.60, -80.30, 45.48, 45.64)        # Pointe au Baril, Georgian Bay
MUSK_BOX = (-79.76, -79.33, 44.88, 45.29)       # the Muskoka lakes
CSL_BOX = (-79.50, -73.40, 43.10, 45.62)        # Canada Steamship Lines: Lake Ontario and the St. Lawrence to Montreal
SAG_BOX = (-73.60, -69.55, 45.45, 48.45)        # Canada Steamship Lines: Montreal - Quebec - the Saguenay
NFS_BOX = (-60.40, -58.95, 46.15, 47.65)        # the Cabot Strait: North Sydney - Port aux Basques (Newfoundland Railway steamer)
ESL_BOX = (-71.10, -65.90, 42.25, 43.95)        # the Gulf of Maine: Yarmouth - Boston (Eastern Steamship Lines)
BOF_BOX = (-66.20, -65.60, 44.55, 45.32)        # the Bay of Fundy: Saint John - Digby (C.P.S.S. Princess Helene)
ATL_BOX = (-74.30, -52.40, 40.30, 48.00)        # the Atlantic: New York - Halifax - St. John's (Furness Red Cross Line), St. Pierre (Blue Peter Steamships)
NFL_BOX = (-60.60, -52.40, 46.40, 55.80)        # Newfoundland and Labrador: the Newfoundland Railway coastal boats
GULF_BOX = (-70.00, -55.00, 45.60, 52.60)       # the Gulf of St. Lawrence: the Clarke ships (17 Nov 2026)

# ---------------- water: the basemap tiles (page projection) back to lon/lat, and water_east.json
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
_z = _idx['zmax']; _s = _idx['side'] / 2 ** _z; _polys = []
for _B in (BOX, PAB_BOX, MUSK_BOX, CSL_BOX, SAG_BOX, NFS_BOX, ESL_BOX, BOF_BOX, ATL_BOX, NFL_BOX, GULF_BOX):
  _xs, _ys = zip(*[page_xy(lon, lat) for lon in _B[:2] for lat in _B[2:]])
  for tx in range(int((min(_xs) - _idx['origin'][0]) // _s), int((max(_xs) - _idx['origin'][0]) // _s) + 1):
      for ty in range(int((min(_ys) - _idx['origin'][1]) // _s), int((max(_ys) - _idx['origin'][1]) // _s) + 1):
          fn = os.path.join(ROOT, 'basemap', 'tiles', str(_z), f'{tx}_{ty}.json')
          if not os.path.exists(fn): continue
          for poly in json.load(open(fn))['w']:
              rings = []
              for ring in poly:
                  x, y = ring[0], ring[1]; pts = [sea.to_xy(*page_ll(x, y))]
                  for i in range(2, len(ring), 2): x += ring[i]; y += ring[i + 1]; pts.append(sea.to_xy(*page_ll(x, y)))
                  if len(pts) >= 3: rings.append(pts)
              if rings:
                  g = Polygon(rings[0], rings[1:]); _polys.append(g if g.is_valid else g.buffer(0))
for poly in json.load(open(os.path.join(HERE, 'water_east.json'))):
    rings = []
    for r in poly:
        lon, lat = r[0], r[1]; pts = [(lon / 1e4, lat / 1e4)]
        for i in range(2, len(r), 2): lon += r[i]; lat += r[i + 1]; pts.append((lon / 1e4, lat / 1e4))
        rings.append(pts)
    if not any(B[0] - 0.5 <= x <= B[1] + 0.5 and B[2] - 0.5 <= y <= B[3] + 0.5 for B in (BOX, PAB_BOX, MUSK_BOX, CSL_BOX, SAG_BOX) for x, y in rings[0]): continue
    g = Polygon([sea.to_xy(*p) for p in rings[0]], [[sea.to_xy(*p) for p in h] for h in rings[1:]]); _polys.append(g if g.is_valid else g.buffer(0))
# canals the basemap lacks (Brendan, 7 Nov 2026: the Port Carling canal failed to make the water file): the locks between the Indian River ends
from shapely.geometry import LineString
for _c in ([(-79.5742, 45.1212), (-79.5752, 45.1203), (-79.5770, 45.1197), (-79.5790, 45.1190)],):
    _polys.append(LineString([sea.to_xy(*p) for p in _c]).buffer(30))
sea._U = unary_union(_polys)
if sea._U.geom_type == 'Polygon': sea._U = MultiPolygon([sea._U])

# ---------------- ports (Brendan's points)
def dms(t):   # 45°04'13.36"N 79°29'38.27"W -> lon, lat
    a = [float(x) for x in re.findall(r"[\d.]+", t)]; return -(a[3] + a[4] / 60 + a[5] / 3600), a[0] + a[1] / 60 + a[2] / 3600
def gid(n): return 'PORT_' + re.sub(r'\W+', '_', n.upper()).strip('_')
def port(n, lon, lat, note): return dict(name=n, gid=gid(n), lon=lon, lat=lat, note=note)
TOR = port('Toronto (C.N.R. Wharf)', -79.37373709478712, 43.64070298018153, 'Canadian National wharf, Toronto harbour (Brendan)')
PDH = port('Port Dalhousie (C.N.R.)', -79.2625135, 43.2029713, 'Port Dalhousie: the CN (Welland Railway) station point, by the harbour; the NS&T cars at Lakeside Park, steps away (Brendan)')
COB = port('Cobourg (C.N.R. Wharf)', -78.1658271688718, 43.95537172092824, 'Canadian National wharf, Cobourg harbour (Brendan)')
PAB = port('Pointe au Baril (Government Wharf)', -80.37897617850626, 45.59492455033443, 'Government Wharf, Pointe au Baril, Georgian Bay; Canadian Pacific station 2 miles inland (Brendan)')
SKE = port('Skerryvore', -80.38790250561203, 45.54048159737791, 'Skerryvore, Georgian Bay (Brendan)')
BEL = port('Bellevue', -80.50219116470214, 45.55749629211946, 'Bellevue, Georgian Bay (Brendan)')
OJI = port('Ojibway', -80.45691208451146, 45.53595001144631, 'Ojibway (the Ojibway Hotel), Georgian Bay (Brendan)')
MUSKOKA_NOTE = 'Muskoka Lakes Navigation Co. steamer landing (Brendan)'
def mport(n, t): lon, lat = dms(t); return port(n, lon, lat, MUSKOKA_NOTE)
MWF = dict(name='Muskoka Wharf', gid='CN_MUSKOKA_WHARF', lon=-79.391368, lat=44.920517, note='Muskoka Wharf, Gravenhurst: the Canadian National wharf station (Brendan)')
BALA = dict(name='Bala', gid='CP_BALA', lon=-79.613611, lat=45.013662, note='Bala: the Canadian Pacific station (Brendan)')
BEA = mport('Beaumaris', '45°04\'13.36"N 79°29\'38.27"W'); PCA = mport('Port Carling', '45°07\'14.04"N 79°34\'33.37"W')
WIN = mport('Windermere', '45°09\'48.22"N 79°33\'01.95"W'); WIG = mport('Wigwassan', '45°10\'16.59"N 79°34\'18.98"W')
RMU = mport('Royal Muskoka', '45°11\'23.77"N 79°35\'51.70"W'); MIN = mport('Minett', '45°09\'54.59"N 79°38\'47.16"W')
ROS = mport('Rosseau', '45°15\'15.01"N 79°38\'24.43"W'); ELG = mport('Elgin House', '45°06\'33.00"N 79°37\'49.42"W')
NAP = mport('Natural Park', '45°12\'52.78"N 79°41\'22.70"W')
CSLN = 'Canada Steamship Lines landing (Brendan)'
TCS = port('Toronto (Canada Steamship Lines)', *dms('43°38\'22.81"N 79°22\'33.44"W'), 'Canada Steamship Lines dock, foot of Yonge Street, Toronto (Brendan)')
QUE = port('Queenston', *dms('43°09\'56.73"N 79°03\'08.39"W'), 'Queenston dock, Niagara River: the coaches to Niagara Falls (Brendan)')
NOTL = port('Niagara-on-the-Lake', *dms('43°15\'21.93"N 79°03\'44.43"W'), CSLN)
ROC = port('Rochester (Municipal Dock)', *dms('43°15\'19.39"N 77°36\'25.42"W'), 'Municipal Dock, Rochester, N.Y. (Brendan)')
KGN = port('Kingston', *dms('44°13\'39.77"N 76°28\'45.88"W'), CSLN)
ALX = port('Alexandria Bay', *dms('44°20\'18.89"N 75°55\'10.10"W'), 'Alexandria Bay, N.Y., Thousand Islands (Brendan)')
BRK = port('Brockville', *dms('44°35\'11.79"N 75°40\'57.14"W'), 'Brockville wharf (Brendan)')
PRE = port('Prescott Dock', *dms('44°42\'38.80"N 75°30\'34.68"W'), 'Prescott Dock: lake and rapids steamers change here; the Canadian Pacific dock (Brendan)')
CORN = port('Cornwall', *dms('45°00\'41.29"N 74°44\'19.48"W'), 'Cornwall, on the Cornwall Canal (Brendan)')
MTV = port('Montreal (Victoria Pier)', *dms('45°30\'33.91"N 73°32\'46.08"W'), 'Victoria Pier, Montreal harbour (Brendan)')
SOR = port('Sorel', *dms('46°02\'45.11"N 73°07\'08.22"W'), CSLN)
TRV = dict(name='Three Rivers (Ferry Wharf)', gid='TSL_THREE_RIVERS_FERRY_WHARF', lon=-72.538617, lat=46.340631, note='Three Rivers: the ferry wharf (Brendan)')
QFW = dict(name='Quebec (Ferry Wharf)', gid='QLF_QUEBEC_FERRY_WHARF', lon=-71.201614, lat=46.811832, note='Quebec: the ferry wharf (Brendan)')
MUR = port('Murray Bay', *dms('47°37\'24.64"N 70°08\'19.76"W'), CSLN)
SIM = port('St. Simeon', *dms('47°50\'23.96"N 69°52\'23.00"W'), CSLN)
TAD = port('Tadoussac', *dms('48°08\'21.41"N 69°43\'36.59"W'), CSLN)
BAG = port('Bagotville (St. Alphonse)', *dms('48°20\'41.44"N 70°52\'36.48"W'), 'St. Alphonse wharf, Bagotville, on the Saguenay (Brendan)')
GEN = port('Genesee Docks (Rochester)', -77.61655318811175, 43.22746248913674, 'Genesee Docks, Port of Rochester, N.Y., on the Genesee River (Brendan)')

# ---------------- lanes (cache lo_legs.json)
_CF = os.path.join(HERE, 'lo_legs.json'); CACHE = json.load(open(_CF)) if os.path.exists(_CF) else {}
def lane(p, q, res, shore=500.0):
    ck = f'{SEA_VERSION}|{p[0]:.5f},{p[1]:.5f}|{q[0]:.5f},{q[1]:.5f}|{res}' + ('' if shore == 500.0 else f'|{shore}')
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
def water_line(a, b, res, via=()):
    seq = [(a['lon'], a['lat'])] + list(via) + [(b['lon'], b['lat'])]; pts = [seq[0]]
    for p, q in zip(seq, seq[1:]): pts += lane(p, q, res)[1:] + [q]
    route = chain(pts)
    st = [dict(name=p['name'], chain=route[i][2], lon=route[i][0], lat=route[i][1], mile=round(route[i][2] / MI, 1), lmile=round(route[i][2] / MI, 1), principal=True, kml='',
               gid=p['gid'], xy=[p['lon'], p['lat']], note=p['note']) for p, i in ((a, 0), (b, len(route) - 1))]
    return route, st
pd_route, pd_st = water_line(TOR, PDH, 120, [(-79.3600, 43.6375), (-79.3445, 43.6325), (-79.3380, 43.6260)])   # out of Toronto harbour by the Eastern Gap (the water layer lacks the Toronto Islands)
cf_route, cf_st = water_line(COB, GEN, 200)
def water_path(ports, res):   # several landings in order along one lane
    pts = [(ports[0]['lon'], ports[0]['lat'])]; idx = [0]
    for a, b in zip(ports, ports[1:]):
        q = (b['lon'], b['lat']); pts += lane((a['lon'], a['lat']), q, res)[1:] + [q]; idx.append(len(pts) - 1)
    route = chain(pts)
    st = [dict(name=p['name'], chain=route[i][2], lon=route[i][0], lat=route[i][1], mile=round(route[i][2] / MI, 1), lmile=round(route[i][2] / MI, 1), principal=True, kml='',
               gid=p['gid'], xy=[p['lon'], p['lat']], note=p['note']) for p, i in zip(ports, idx)]
    return route, st
json.dump(CACHE, open(_CF, 'w'))

# ---------------- times
def hm(txt):
    m = re.match(r'(\d+)\.(\d+)([ap])', txt); h, mn = int(m.group(1)), int(m.group(2))
    if m.group(3) == 'p' and h != 12: h += 12
    if m.group(3) == 'a' and h == 12: h = 0
    return h * 3600 + mn * 60
DST, EST = 4 * 3600, 3 * 3600          # printed daylight time: an hour to standard, three more to the Pacific clock; printed Eastern (standard): three
SVC = {'xSun': 'W_1111110', 'Sun': 'W_0000001', 'xSat': 'W_1111101', 'Sat': 'W_0000010', 'Fri': 'W_0000100', 'daily': 'W_1111111'}
DAYS = {'xSun': 'daily except Sunday', 'Sun': 'Sunday (and May 24)', 'xSat': 'daily except Saturday', 'Sat': 'Saturday', 'Fri': 'Friday (and May 31)', 'daily': 'daily'}
CROSS = 150 * 60
def ptxt(t): return f"{t // 3600 % 12 or 12}.{t % 3600 // 60:02d} {'p.m.' if t % 86400 >= 43200 else 'a.m.'}"
_s = (' Canadian National steamer service Toronto - Port Dalhousie (32 miles), May 21 to June 4, 1948 (Official Guide); for the NS&T cars to St. Catharines at Port'
      ' Dalhousie. Printed in Daylight Saving time; the crossing (2 h 30 min) and the ship on each sailing estimated.')
STEAM = [  # (from, leave as printed, days, vessel, sign as printed)
    ('P', '8.30a', 'xSat', 'Dalhousie City', 'double dagger'), ('P', '11.05a', 'Sun', 'Northumberland', 'disc'), ('P', '4.45p', 'Sat', 'Dalhousie City', 'k'),
    ('P', '6.30p', 'Sun', 'Dalhousie City', 'disc'), ('P', '10.05p', 'Sat', 'Dalhousie City', 'k'),
    ('T', '8.15a', 'Sun', 'Northumberland', 'disc'), ('T', '2.00p', 'Sun', 'Dalhousie City', 'disc'), ('T', '2.00p', 'Sat', 'Dalhousie City', 'k'),
    ('T', '5.45p', 'Fri', 'Dalhousie City', 'square'), ('T', '7.30p', 'Sat', 'Dalhousie City', 'k'), ('T', '9.30p', 'Sun', 'Northumberland', 'disc')]
LINES = []
def mkline(key, label, route, st, trips, labels, src, livery):
    LINES.append(dict(key=key, kind='v', label=label, mainline=True, water=True, livery=livery, src=src, owner='cn', route=route, stations=st, dirLabels=labels, segments=[], trips=trips))
    print(f'{key}: {label}, {route[-1][2] / MI:.1f} mi, {len(trips)} sailings')
T = []
for k, (fr, lv, dy, ves, sg) in enumerate(STEAM):
    d = 0 if fr == 'T' else 1; t = hm(lv) - DST; i0, i1 = (0, 1) if d == 0 else (1, 0)
    a, b = pd_st[i0]['name'], pd_st[i1]['name']
    T.append(dict(id=f'LOPD-{fr}{lv.replace(".", "")}{dy}', num=ves, name='C.N. steamer', svc=SVC[dy], dir=d, vessel=ves, stops=[[i0, t, t, 1], [i1, t + CROSS, t + CROSS, 0]],
                  note=f'S.S. {ves}: {a} {ptxt(hm(lv) - 3600)} standard time ({lv[:-1]} {"a.m." if lv[-1] == "a" else "p.m."} daylight time as printed, sign {sg}: {DAYS[dy]}) to {b}.' + _s))
mkline('lopd', 'Toronto – Port Dalhousie (C.N. steamers)', pd_route, pd_st, T, ['to Port Dalhousie', 'to Toronto'],
       'Canadian National steamer service, Toronto - Port Dalhousie: the May 1948 Official Guide (Brendan); daylight time printed, shown in standard time', 'cnss')
_f = (' Ontario Car Ferry Co. (Canadian National and Baltimore & Ohio), summer service daily June 30 - Sept. 12, 1948 (spring: Sun., Mon., Thu. and Sat. from May 29).'
      ' Printed in Eastern time; carries railway cars and passengers.')
CF = [dict(id='LOCF-N', num='Ontario', name='Car ferry', svc=SVC['daily'], dir=1, vessel='Ontario', stops=[[1, hm('8.00a') - EST, hm('8.00a') - EST, 1], [0, hm('1.00p') - EST, hm('1.00p') - EST, 1]],
           note='S.S. Ontario: Genesee Docks (port of Rochester, N.Y.) 8.00 a.m. to Cobourg 1.00 p.m.' + _f),
      dict(id='LOCF-S', num='Ontario', name='Car ferry', svc=SVC['daily'], dir=0, vessel='Ontario', stops=[[0, hm('3.00p') - EST, hm('3.00p') - EST, 1], [1, hm('8.00p') - EST, hm('8.00p') - EST, 1]],
           note='S.S. Ontario: Cobourg 3.00 p.m. to Genesee Docks (port of Rochester, N.Y.) 8.00 p.m.' + _f)]
mkline('locf', 'Cobourg – Genesee Docks (Ontario Car Ferry Co.)', cf_route, cf_st, CF, ['to Rochester', 'to Cobourg'],
       'Ontario Car Ferry Co. (CN and B&O), Cobourg - Genesee Docks: the May 1948 Official Guide (Brendan); Eastern time as printed', 'cnss')
for L in LINES:
    for t in L['trips']:
        if len(t['stops']) != 2: continue
        (i, a, b, _), (j, a2, b2, _) = t['stops']; leg = abs(L['stations'][j]['chain'] - L['stations'][i]['chain']) / MI; h = (a2 - b) / 3600
        assert a >= 0 and a2 > b, t['id']
        if not 7 < leg / h < 18: print(f"  {t['id']}: {leg:.1f} mi in {h:.2f} h = {leg / h:.1f} mph  !! check")
# ---------------- Pointe au Baril Island Transport (Fred G. Barned), CP guide boat schedule, June 1 - Sept. 6 (Brendan, 7 Nov 2026)
# Printed in Eastern Standard time, like CP Table 58 (the 3.45 p.m. boat leaves after train 25, Pointe au Baril 3.29 p.m.).
# TWO BOATS (Brendan: "Skerryvore and Bellevue are quite far apart, they've got to be different boats"): both leave Pointe au Baril together;
# the Skerryvore boat runs out to Skerryvore (45 minutes); the other runs Bellevue - Ojibway and back to Pointe au Baril (the Sunday evening
# "Lv Bellevue 6.30" read as its Bellevue call, arrive and leave 6.30). "Leaving times not shown are by appointment": the Skerryvore boat's
# return is estimated (leaves 15 minutes after arriving, 45 minutes back). The May tri-weekly service (Tue, Thu, Sat after train 25) is outside the summer week.
_p = (' Pointe au Baril Island Transport, operated by Fred G. Barned: June 1 to Sept. 6, 1948 (Canadian Pacific guide). Printed in Eastern Standard time;'
      ' meets the Canadian Pacific trains at Pointe au Baril. Leaving times not shown are by appointment. Two boats leave Pointe au Baril together (Brendan).')
sk_route, sk_st = water_path([PAB, SKE], 25)
oj_route, oj_st = water_path([PAB, BEL, OJI, PAB], 25)
PABT = [  # (days, leave PaB, Skerryvore, Bellevue, Ojibway ar, Ojibway lv, PaB ar)
    ('xSun', '6.30a', '7.15a', '7.15a', '7.45a', '8.00a', '9.00a'),
    ('Sun', '7.30a', '8.15a', '8.15a', '8.45a', '9.00a', '9.45a'),
    ('xSun', '3.45p', '4.30p', '4.45p', '5.00p', '6.00p', '7.30p'),
    ('Sun', '5.30p', '6.15p', '6.30p', '7.00p', '7.15p', '8.30p')]
SK, OJ = [], []
for dy, a0, sk, be, oa, ol, pa in PABT:
    t0, t1, t2, t3, t4, t6 = (hm(x) - EST for x in (a0, sk, be, oa, ol, pa)); tag = a0.replace('.', ''); r0 = t1 + 15 * 60
    SK.append(dict(id=f'PABS-{tag}{dy}', num='Skerryvore boat', name='Island boat', svc=SVC[dy], dir=0, vessel='', stops=[[0, t0, t0, 1], [1, t1, t1, 1]],
                   note=f'Island boat: Pointe au Baril {ptxt(t0 + EST)} to Skerryvore {ptxt(t1 + EST)} ({DAYS[dy]}).' + _p))
    SK.append(dict(id=f'PABS-R{tag}{dy}', num='Skerryvore boat', name='Island boat', svc=SVC[dy], dir=1, vessel='', stops=[[1, r0, r0, 0], [0, r0 + 2700, r0 + 2700, 0]],
                   note=f'Island boat: Skerryvore back to Pointe au Baril ({DAYS[dy]}), times estimated: the return is by appointment.' + _p))
    OJ.append(dict(id=f'PABO-{tag}{dy}', num='Ojibway boat', name='Island boat', svc=SVC[dy], dir=0, vessel='',
                   stops=[[0, t0, t0, 1], [1, t2, t2, 1], [2, t3, t4, 1], [3, t6, t6, 1]],
                   note=f'Island boat: Pointe au Baril {ptxt(t0 + EST)} to Bellevue {ptxt(t2 + EST)} and Ojibway {ptxt(t3 + EST)}, back to Pointe au Baril {ptxt(t6 + EST)} ({DAYS[dy]}).' + _p))
mkline('pabs', 'Pointe au Baril – Skerryvore (Island Transport)', sk_route, sk_st, SK, ['to Skerryvore', 'to Pointe au Baril'],
       'Pointe au Baril Island Transport (Fred G. Barned): the Canadian Pacific guide boat schedule, June 1 - Sept. 6 (Brendan); Eastern Standard time as printed', 'pab')
mkline('pabo', 'Pointe au Baril – Bellevue – Ojibway (Island Transport)', oj_route, oj_st, OJ, ['round the islands', 'to Pointe au Baril'],
       'Pointe au Baril Island Transport (Fred G. Barned): the Canadian Pacific guide boat schedule, June 1 - Sept. 6 (Brendan); Eastern Standard time as printed', 'pab')
# ---------------- Muskoka Lakes Navigation Co. (Brendan, 7 Nov 2026). Eastern Standard time as printed (both tables), three hours to the Pacific clock.
# CN, Official Guide April 1948 Table 126 (dmr-sources og1948_on/cn126b.png): Muskoka Wharf - Beaumaris - Port Carling - Wigwassan - Royal Muskoka.
#   Summer columns: down 7.30 a.m. (g: daily ex Sun; Sundays an hour later, June 20 - Sept. 12) and 2.00 p.m. (the 55-53 column, from June 26; the 41
#   column's 1.45 p.m. is June 14 - 24 only, left out); up Royal Muskoka 8.30 a.m. and 3.10 p.m. (daily ex Sun), 3.45 p.m. Sundays (156 column).
# CP 1948 timetable (marine/on_muskoka_lakes_1948.csv, scans/on1948/08.png), from Bala. READING (Claude, to confirm): the dagger (daily ex Sun) falls
#   exactly on Elgin House and Natural Park, the Lake Joseph landings: a Lake Joseph boat, daily ex Sunday, meets the Bala boats at Minett (11.10 a.m.,
#   3.40, 5.50 and 8.20); the two Bala boats run daily: Bala 7.30 a.m. - Rosseau 12.00, back 2.00 p.m. - Bala 7.00; Bala 2.00 p.m. - Rosseau 7.30, back
#   7.30 a.m. - Bala 11.40. Misprint read: Beaumaris "3.30 p.m." on the 2.00 p.m. boat from Rosseau (the Bala - Beaumaris time of the other boat) -> 5.30
#   estimated, between Port Carling 5.00 and Bala 7.00. The 7.30 a.m. from Bala does not call at Beaumaris (it passes).
MLNOTE = ' Muskoka Lakes Navigation Co. steamer, summer 1948. Printed in Eastern Standard time.'
def mtrips(pfx, st_names, rows, dy, d, src_note, num='Muskoka steamer'):
    out = []
    for r in rows:
        stops = []
        for k, x in enumerate(r):
            if x is None: continue
            a, b = (x if isinstance(x, tuple) else (x, x)); f = 0 if a.startswith('~') else 1
            ta, tb = hm(a.lstrip('~')) - EST, hm(b.lstrip('~')) - EST; stops.append([k if d == 0 else len(r) - 1 - k, ta, tb, f])
        first = next(x for x in r if x is not None); first = first[1] if isinstance(first, tuple) else first
        names = [st_names[k] for k, x in enumerate(r) if x is not None]
        out.append(dict(id=f'{pfx}-{"DU"[d]}{first.lstrip("~").replace(".", "")}{dy}', num=num, name='Muskoka steamer', svc=SVC[dy], dir=d, vessel='', stops=stops,
                        note=f'{names[0]} {ptxt(hm(first.lstrip("~")))} to {names[-1]} ({DAYS[dy]}), calling at ' + ', '.join(names[1:-1]) + '.' + src_note + MLNOTE))
    return out
# CN: Muskoka Wharf, Beaumaris, Port Carling, Wigwassan, Royal Muskoka
cn_route, cn_st = water_path([MWF, BEA, PCA, WIG, RMU], 40)
CNM = ' Canadian National Table 126 (Official Guide, April 1948): meets the CN trains at Muskoka Wharf.'
CN_N = [s['name'] for s in cn_st]
M = (mtrips('MLCN', CN_N, [('7.30a', '8.40a', '9.35a', '10.15a', '10.30a'), ('2.00p', '3.20p', '4.05p', '4.55p', '5.15p')], 'xSun', 0, CNM)
     + mtrips('MLCN', CN_N, [('8.30a', '9.40a', '10.35a', '11.15a', '11.30a')], 'Sun', 0, CNM + ' On Sunday an hour later than the weekday boat.')
     + mtrips('MLCN', CN_N[::-1], [('8.30a', '8.50a', '9.45a', '10.30a', '11.45a'), ('3.10p', '3.20p', '4.00p', '5.00p', '6.10p')], 'xSun', 1, CNM)
     + mtrips('MLCN', CN_N[::-1], [('3.45p', '4.00p', '4.35p', '5.25p', '6.45p')], 'Sun', 1, CNM + ' Sundays June 27 - Aug. 29, and Mondays Aug. 2 and Sept. 6.'))
mkline('mlcn', 'Muskoka Wharf – Royal Muskoka (Muskoka Lakes steamers)', cn_route, cn_st, M, ['to Royal Muskoka', 'to Muskoka Wharf'],
       'Muskoka Lakes Navigation Co.: CN Table 126, Official Guide April 25, 1948 (Brendan); Eastern Standard time as printed', 'mln')
# CP: Bala, Beaumaris, Port Carling, Windermere, Wigwassan, Royal Muskoka, Minett, Rosseau
bp_route, bp_st = water_path([BALA, BEA, PCA, WIN, WIG, RMU, MIN, ROS], 40)
CPM = ' Canadian Pacific timetable 1948: meets the CP trains at Bala.'
BP_N = [s['name'] for s in bp_st]
M = (mtrips('MLCP', BP_N, [('7.30a', None, '9.40a', '10.30a', '10.40a', '10.50a', '11.10a', '12.00p'), ('2.00p', '3.30p', '4.30p', '5.10p', '5.15p', '5.30p', '5.50p', '7.30p')], 'daily', 0,
             CPM + ' Lake Joseph passengers change at Minett (except Sunday).')
     + mtrips('MLCP', BP_N[::-1], [('2.00p', '3.40p', '4.00p', '4.15p', '4.30p', '5.00p', '~5.30p', '7.00p'), ('7.30a', '8.20a', '8.45a', '9.00a', '9.10a', '10.00a', '10.40a', '11.40a')], 'daily', 1,
             CPM + ' Lake Joseph passengers join at Minett (except Sunday). The 2.00 p.m. boat: Beaumaris printed 3.30 p.m., read 5.30 (estimated).'))
mkline('mlcp', 'Bala – Rosseau (Muskoka Lakes steamers)', bp_route, bp_st, M, ['to Rosseau', 'to Bala'],
       'Muskoka Lakes Navigation Co.: Canadian Pacific timetable 1948 (Brendan); Eastern Standard time as printed', 'mln')
# Lake Joseph boat: Minett, Elgin House, Natural Park (daily ex Sunday)
lj_route, lj_st = water_path([MIN, ELG, NAP], 40)
LJN = [s['name'] for s in lj_st]
LJM = ' Canadian Pacific timetable 1948: the Lake Joseph landings, daily except Sunday; reading (Claude): a Lake Joseph boat meeting the Bala boats at Minett.'
M = (mtrips('MLJ', LJN, [('11.10a', None, '1.05p'), ('5.50p', '6.05p', None)], 'xSun', 0, LJM)
     + mtrips('MLJ', LJN[::-1], [('2.00p', '3.10p', '3.40p'), (None, '7.45a', '8.20a')], 'xSun', 1, LJM))
mkline('mlj', 'Minett – Elgin House – Natural Park (Lake Joseph steamer)', lj_route, lj_st, M, ['to Natural Park', 'to Minett'],
       'Muskoka Lakes Navigation Co.: Canadian Pacific timetable 1948 (Brendan); Eastern Standard time as printed; Lake Joseph boat a reading', 'mln')
# ---------------- Canada Steamship Lines, Sailing Schedules Season 1948 (Brendan, 7 Nov 2026; dmr-sources scans/marine/csl_1948_*.png). Eastern Standard
# time as printed, three hours to the Pacific clock. Ports: Brendan's points. The Niagara Falls - Queenston motor coach (Canada Coach Lines) is a bus: not drawn.
def water_route(seq, res, shore=500.0):   # ports (dicts) and waypoints (lon, lat) in order; stations at the ports
    pts = []; idx = []; prev = None
    for p in seq:
        q = (p['lon'], p['lat']) if isinstance(p, dict) else p
        if prev is None: pts.append(q)
        else: pts += lane(prev, q, res, shore)[1:] + [q]
        if isinstance(p, dict): idx.append((p, len(pts) - 1))
        prev = q
    route = chain(pts)
    return route, [dict(name=p['name'], chain=route[i][2], lon=route[i][0], lat=route[i][1], mile=round(route[i][2] / MI, 1), lmile=round(route[i][2] / MI, 1), principal=True, kml='',
                        gid=p['gid'], xy=[p['lon'], p['lat']], note=p['note']) for p, i in idx]
GAP = [(-79.3600, 43.6375), (-79.3445, 43.6325), (-79.3380, 43.6260)]   # the Eastern Gap (the water lacks the Toronto Islands)
SVC.update({'MoFr': 'W_1111100', 'SaSu': 'W_0000011', 'SaMoWe': 'W_1010010', 'SuTuTh': 'W_0101001'})
DAYS.update({'MoFr': 'Monday to Friday', 'SaSu': 'Saturday and Sunday (and July 1, Aug. 2, Sept. 6)', 'SaMoWe': 'Saturday, Monday and Wednesday', 'SuTuTh': 'Sunday, Tuesday and Thursday'})
CSLN_ = ' Canada Steamship Lines, season 1948. Printed in Eastern Standard time.'
CSL_BOAT = {'CSQT': 'Cayuga', 'CSLK': 'Kingston', 'CSRP': 'Rapids Prince', 'CSSG': 'Bateaux Blancs'}
def ctrip(pfx, st, d, dy, calls, note):   # calls: (station index, arrive, leave); '+' = next day, '~' = estimated
    def t(x): return hm(x.lstrip('+~')) - EST + (86400 if x.startswith('+') else 0)
    stops = [[i, t(a), t(b), 0 if a.startswith('~') else 1] for i, a, b in calls]
    i0, i1 = calls[0][0], calls[-1][0]
    return dict(id=f'{pfx}-{"DU"[d]}{calls[0][2].lstrip("+~").replace(".", "")}{dy}', num=CSL_BOAT[pfx], name='C.S.L. steamer', svc=SVC[dy], dir=d, vessel=CSL_BOAT[pfx], stops=stops,
                note=f"{st[i0]['name']} {ptxt(t(calls[0][2]) + EST)} to {st[i1]['name']} ({DAYS[dy]})." + note + CSLN_)
# Toronto - Niagara-on-the-Lake - Queenston
qt_route, qt_st = water_route([TCS] + GAP + [NOTL, QUE], 80)
QN = ' The Cayuga was on this run in 1949. Queenston - Toronto steamer, with the Canada Coach Lines motor coach to and from Niagara Falls.'
M = []
for dy, rows in (('MoFr', [('7.15a', '9.20a', '9.55a'), ('5.00p', '7.00p', '7.35p')]), ('SaSu', [('7.15a', '9.20a', '9.55a'), ('1.00p', '3.15p', '3.50p'), ('8.30p', '10.30p', '11.05p')])):
    for a, b, c in rows: M.append(ctrip('CSQT', qt_st, 0, dy, [(0, a, a), (1, b, b), (2, c, c)], QN + (' June 12 to Sept. 11.' if a == '8.30p' else '')))
for dy, rows in (('MoFr', [('10.05a', '10.40a', '12.40p'), ('7.40p', '8.20p', '10.20p')]), ('SaSu', [('10.05a', '10.40a', '12.40p'), ('5.30p', '6.05p', '8.05p'), ('11.15p', None, '+1.50a')])):
    for a, b, c in rows: M.append(ctrip('CSQT', qt_st, 1, dy, [(2, a, a)] + ([(1, b, b)] if b else []) + [(0, c, c)], QN + (' June 12 to Sept. 11; no call at Niagara-on-the-Lake.' if a == '11.15p' else '')))
mkline('csqt', 'Toronto – Queenston (Canada Steamship Lines)', qt_route, qt_st, M, ['to Queenston', 'to Toronto'],
       'Canada Steamship Lines, Sailing Schedules season 1948 (Brendan); Eastern Standard time as printed', 'csl')
# the lake steamer: Toronto - Rochester - Kingston - Alexandria Bay - Brockville - Prescott Dock
lk_route, lk_st = water_route([TCS] + GAP + [ROC, KGN, ALX, BRK, PRE], 150)
LN = ' The Kingston was on this run in 1949. Toronto - Rochester - 1000 Islands - Prescott - Montreal: the lake steamer; eastbound passengers change at Prescott Dock to the rapids steamer, westbound passengers come up from Montreal by Canadian National special train (Montreal 8.50 a.m., Prescott Dock 11.40 a.m.).'
M = [ctrip('CSLK', lk_st, 0, 'SaMoWe', [(0, '1.30p', '1.30p'), (1, '8.00p', '8.45p'), (2, '+2.40a', '+3.10a'), (3, '+5.20a', '+5.20a'), (5, '+7.30a', '+7.30a')],
           LN + ' May 29, then June 2 to Sept. 18. Does not stop at Brockville eastbound.'),
     ctrip('CSLK', lk_st, 1, 'SuTuTh', [(5, '12.00p', '12.00p'), (4, '1.00p', '1.00p'), (3, '2.35p', '2.35p'), (2, '4.50p', '5.00p'), (1, '11.30p', '11.50p'), (0, '+6.45a', '+6.45a')],
           LN + ' May 31 to Sept. 20; arrives Toronto Monday, Wednesday and Friday.')]
mkline('cslk', 'Toronto – Rochester – 1000 Islands – Prescott (Canada Steamship Lines)', lk_route, lk_st, M, ['to Prescott', 'to Toronto'],
       'Canada Steamship Lines, Sailing Schedules season 1948 (Brendan); Eastern Standard time as printed', 'csl')
# the rapids steamer, downstream only: Prescott Dock - Cornwall - Montreal (Victoria Pier)
SOULANGES = [(-74.210, 45.245), (-74.185, 45.275), (-74.155, 45.298), (-74.090, 45.302), (-74.030, 45.310), (-73.975, 45.322), (-73.930, 45.345)]   # the old river past Coteau, the Cedars and the Cascades (not the Beauharnois power canal)
rp_route, rp_st = water_route([PRE, CORN] + SOULANGES + [MTV], 60)
RN = (' The rapids steamer, downstream only: shoots the Galops, Rapide du Plat and Long Sault rapids (nine miles) and the Lachine Rapids (a drop of 56 feet);'
      ' westbound passengers go back by Canadian National special train. May 30, then June 3 to Sept. 19.')
M = [ctrip('CSRP', rp_st, 0, 'SuTuTh', [(0, '7.45a', '7.45a'), (1, '11.15a', '11.15a'), (2, '6.30p', '6.30p')], RN)]
mkline('csrp', 'Prescott – Montreal: the rapids (Canada Steamship Lines)', rp_route, rp_st, M, ['to Montreal', 'to Prescott'],
       'Canada Steamship Lines, Sailing Schedules season 1948 (Brendan); Eastern Standard time as printed', 'csl')
# Montreal - Quebec - Murray Bay - Tadoussac - the Saguenay (Brendan, 7 Nov 2026), daily both ways, two nights' sailing each way (two ships each way)
sg_route, sg_st = water_route([MTV, SOR, TRV, QFW, MUR, SIM, TAD, BAG], 120)
SN = ' One of the Bateaux Blancs, the white fleet of Saguenay steamers. Montreal - Quebec - Murray Bay - Tadoussac - Saguenay: daily from late May to late September.'
M = [ctrip('CSSG', sg_st, 0, 'daily', [(0, '6.45p', '6.45p'), (1, '9.45p', '9.45p'), (2, '+12.15a', '+12.15a'), (3, '+5.30a', '+7.30a'), (4, '+12.00p', '+1.00p'), (5, '+2.30p', '+2.30p'),
                                       (6, '+4.30p', '+5.30p'), (7, '+9.15p', '+9.15p')], SN),
     ctrip('CSSG', sg_st, 1, 'daily', [(7, '6.00a', '6.00a'), (6, '9.35a', '9.50a'), (5, '11.50a', '11.50a'), (4, '1.10p', '1.25p'), (3, '6.00p', '6.30p'), (2, '11.30p', '11.30p'),
                                       (1, '+2.15a', '+2.15a'), (0, '+7.00a', '+7.00a')], SN)]
# Bateaux Blancs named (Brendan, 10 Dec 2026): the daily service is a three-day round (Montreal 6.45 p.m. day 0 - Bagotville 9.15 p.m. day 1; Bagotville 6.00 a.m.
# day 2 - Montreal 7.00 a.m. day 3), so three ships: St. Lawrence, Tadoussac and Quebec (the Richelieu ran the weekly cruise). A fixed rotation, Claude's assignment
# (as the CP Princesses in boats_build.py): dated trips, one a day each way, d0 = the day it leaves, counted from Monday 5 July.
def _dsv(d0): return 'W_' + ''.join('1' if i == d0 % 7 else '0' for i in range(7))
SG_POOL = ['St. Lawrence', 'Tadoussac', 'Quebec']
SG_NOTE = (' Ship named on a reading of the timetable: the daily service needs three ships in a three-day round, the St. Lawrence, Tadoussac and Quebec (the Richelieu ran'
           ' the weekly cruise; Maritime History of the Great Lakes). Which ship sailed on which day is not printed: the rotation is Claude\'s assignment and could be in another order.')
_W = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']
def _sg_date(t, d0, ship):
    t = dict(t); t['id'] = t['id'].replace('daily', f'd{d0 + 5}'); t['d0'] = d0; t['svc'] = _dsv(d0); t['num'] = t['vessel'] = ship
    t['note'] = t['note'].replace('(daily).', f'({_W[d0 % 7]} July {d0 + 5}).') + SG_NOTE; return t
M = [_sg_date(M[0], d, SG_POOL[d % 3]) for d in range(-1, 7)] + [_sg_date(M[1], d, SG_POOL[(d - 2) % 3]) for d in range(-1, 7)]
mkline('cssg', 'Montreal – Quebec – the Saguenay (Canada Steamship Lines)', sg_route, sg_st, M, ['to the Saguenay', 'to Montreal'],
       'Canada Steamship Lines, Sailing Schedules season 1948 (Brendan); Eastern Standard time as printed', 'csl')
# S.S. Richelieu, the weekly Saguenay cruise (Brendan, 10 Dec 2026): Canada Steamship Lines 1948 fold-out "Day-by-Day Program" (eBay listing 960210247659).
# Mon - Sun, the map's week exactly: out (Montreal - Chicoutimi, Mon - Tue) and back (Chicoutimi - Montreal, Wed - Sun) as two dated trips, lying at the wharves
# between legs. Times as printed, read as Eastern Standard like the C.S.L. sailing schedule; "according to tide" and "afternoon" times at Chicoutimi, and the
# Monday arrival at Quebec, are estimated (~). The way out passes Ha Ha Bay and Murray Bay without calling (only the way back calls there).
CHI = port('Chicoutimi', -71.0590, 48.4290, 'Chicoutimi wharf, on the Saguenay (the point APPROXIMATE, Claude)')
rc_route, rc_st = water_route([MTV, QFW, MUR, TAD, BAG, CHI], 120)
RCN = (' S.S. Richelieu, the Canada Steamship Lines weekly six-day Saguenay cruise (1948 Day-by-Day Program; Brendan). Montreal Monday 9.30 a.m. - Quebec - the lower'
       ' St. Lawrence - the Saguenay - Chicoutimi - Ha Ha Bay - Tadoussac - Murray Bay - Quebec (Saturday: side trip by land to Ste. Anne de Beaupre) - Montreal Sunday 5.00 a.m.')
def _rt(tid, d0, d, calls, what):
    def t(x, k): return hm(x.lstrip('~')) - EST + k * 86400
    stops = [[i, t(a, ka), t(b, kb), 0 if a.startswith('~') or b.startswith('~') else 1] for i, (a, ka), (b, kb) in calls]
    return dict(id=tid, d0=d0, num='Richelieu', name='C.S.L. steamer', svc=_dsv(d0), dir=d, vessel='Richelieu', stops=stops, note=what + RCN + CSLN_)
M = [_rt('CSRC-OUT', 0, 0, [(0, ('9.30a', 0), ('9.30a', 0)), (1, ('~8.30p', 0), ('9.00p', 0)), (3, ('1.00p', 1), ('1.00p', 1)), (5, ('~4.30p', 1), ('~4.30p', 1))],
         'Out: Montreal Monday July 5 9.30 a.m., Quebec 9.00 p.m.; Tuesday the lower St. Lawrence in the morning, into the Saguenay at Tadoussac 1.00 p.m. (no call printed), Chicoutimi in the afternoon (estimated).'),
     _rt('CSRC-BACK', 2, 1, [(5, ('~9.00a', 0), ('~9.00a', 0)), (4, ('~11.00a', 0), ('~11.00a', 0)), (3, ('6.00p', 0), ('1.00p', 1)), (2, ('6.00p', 1), ('11.45a', 2)),
                            (1, ('5.00p', 2), ('5.00p', 3)), (0, ('5.00a', 4), ('5.00a', 4))],
         'Back: Chicoutimi Wednesday July 7 (according to tide; estimated), the circuit of Ha Ha Bay (Bagotville, no call printed), Tadoussac 6.00 p.m.; Thursday Tadoussac 1.00 p.m.,'
         ' Murray Bay 6.00 p.m.; Friday Murray Bay 11.45 a.m., Quebec 5.00 p.m.; Saturday at Quebec (Ste. Anne de Beaupre by land), leaving 5.00 p.m.; Montreal Sunday 5.00 a.m.')]
mkline('csrc', 'The Saguenay cruise, S.S. Richelieu (Canada Steamship Lines)', rc_route, rc_st, M, ['to the Saguenay', 'to Montreal'],
       'Canada Steamship Lines, Richelieu cruise Day-by-Day Program, 1948 (Brendan); Eastern Standard time as printed (read so)', 'csl')


# North Sydney - Port aux Basques, the Newfoundland Railway steamer (Official Guide, April 25, 1948, CN page 1115; Brendan, 8 Nov 2026: a Newfoundland Railway service,
# from the end of the North Sydney track to his Port aux Basques point, where the railway ends too). North Sydney sails Sat., Tues., Thurs. 8.30 p.m. Atlantic, Port aux
# Basques 6.00 a.m. Newfoundland time (Atlantic + 30 min.); back Wed., Fri. 9.00 p.m. and Mon. 10.00 a.m. Newfoundland time, North Sydney 5.30 a.m. / 6.30 p.m. Atlantic.
def _gid_of(key, name):
    for L_ in vd['lines']:
        if L_['key'] == key:
            for s_ in L_['stations']:
                if s_['name'] == name: return s_['gid']
NSY = port('North Sydney', -60.2456, 46.2091, 'North Sydney: the end of the North Sydney track (Brendan, 8 Nov 2026), with the Canadian National trains.')
PAQ = port('Port aux Basques', -59.1423107, 47.5807910, "Port aux Basques terminal (Brendan's point, 8 Nov 2026), with the Newfoundland Railway trains.")
NSY['gid'] = _gid_of('oncn005', 'North Sydney') or NSY['gid']; PAQ['gid'] = _gid_of('onnfr001', 'Port-aux-Basques') or PAQ['gid']
ns_route, ns_st = water_route([NSY, PAQ], 150)
SVC.update({'SaTuTh': 'W_0101010', 'WeFr': 'W_0010100', 'Mo': 'W_1000000'}); DAYS.update({'SaTuTh': 'Saturday, Tuesday and Thursday', 'WeFr': 'Wednesday and Friday', 'Mo': 'Monday'})
NN = (' Newfoundland Railway steamer across the Cabot Strait, connecting with the Canadian National trains at North Sydney and the Newfoundland Railway at Port aux Basques.'
      ' Printed in Newfoundland summer time, an hour later than the standard time shown, at Port aux Basques; times of the CN Newfoundland folder of May 1949, days as in the Official Guide of April 1948. The ship on the run was generally the S.S. Cabot Strait (Brendan).')
def _ns(d, dy, a, b, txt): return dict(id=f'NFSS-{"DU"[d]}{dy}', num='Cabot Strait', name='Newfoundland Railway steamer', svc=SVC[dy], dir=d, vessel='Cabot Strait',   # Brendan, 16 Nov 2026: "would generally have been the Cabot Strait" (was unnamed, 9 Nov)
                                      
                                       stops=[[0 if d == 0 else 1, a, a, 1], [1 if d == 0 else 0, b, b, 1]], note=txt + NN)
# 16 Nov 2026 (Brendan: the Newfoundland timetable rebuilt on the summer schedule): the steamer's summer times from the CN Newfoundland folder of May 8, 1949, which
# keeps the days of the April 1948 Official Guide page (North Sydney Tues., Thurs., Sat.; Port aux Basques Wed., Fri. evening and Monday morning) and meets the
# summer trains: Nos. 1 and 3 into Port aux Basques, No. 2 out. Newfoundland summer time at Port aux Basques (Atlantic + 1 1/2 h).
_NTS = 4 * 3600 + 5400
NS = [_ns(0, 'SaTuTh', hm('7.30p') - 4 * 3600, 86400 + hm('5.30a') - _NTS, 'North Sydney Tues., Thurs. and Sat. 7.30 p.m. (Atlantic time) to Port aux Basques 5.30 a.m. (printed in Newfoundland summer time) Wed., Fri. and Sun., for express No. 2 at 9.00 a.m.'),
      _ns(1, 'WeFr', hm('9.00p') - _NTS, 86400 + hm('4.30a') - 4 * 3600, 'Port aux Basques Wed. and Fri. 9.00 p.m. (printed in Newfoundland summer time; from foreign express No. 1, in at 6.40 p.m.) to North Sydney 4.30 a.m. Thurs. and Sat.'),
      _ns(1, 'Mo', hm('9.30a') - _NTS, hm('5.00p') - 4 * 3600, 'Port aux Basques Monday 9.30 a.m. (printed in Newfoundland summer time; from the Overland Limited, in at 8.50 a.m.) to North Sydney 5.00 p.m.')]
mkline('nfss', 'North Sydney – Port aux Basques (Newfoundland Railway steamer)', ns_route, ns_st, NS, ['to Port aux Basques', 'to North Sydney'],
       'Newfoundland Railway steamer, North Sydney - Port aux Basques: CN folder "Lines in Newfoundland", May 8, 1949 (summer times); days as CN page 1115, Official Guide, April 25, 1948 (Brendan)', 'nfr')

# Yarmouth - Boston, Eastern Steamship Lines (CN Table 9, Official Guide, April 25, 1948, page 1115; Brendan, 8 Nov 2026: his Yarmouth point). The Official Guide's ESL page
# (Brendan, 9 Nov 2026): S.S. Yarmouth; Boston (Central Wharf) 4.30 p.m. EDT, due 8.30 a.m. EDT = CN's 3.30 / 7.30 Eastern standard; Yarmouth (Evangeline Wharf). Central Wharf (Brendan: yes).
# June 3 - Sept. 26: Yarmouth Tues., Thurs., Sun. 6.30 p.m. Atlantic time, Boston 7.30 a.m. Eastern time (taken as standard, Atlantic - 1 h); June 2 - Sept. 24: Boston
# Mon., Wed., Fri. 3.30 p.m. Eastern, Yarmouth 7.30 a.m. Atlantic. The May 28 / 31 sailings are outside the modelled week.
YAR = port('Yarmouth (Evangeline Wharf)', -66.1222985749302, 43.83735336117989, "Evangeline Wharf, Yarmouth, N.S. (Brendan's Evangeline Pier point, 10 Nov 2026, approximate), with the Dominion Atlantic and Canadian National boat trains.")
BOS = port('Boston (Central Wharf)', -71.0497, 42.3593, "Central Wharf, Boston (Official Guide; Brendan, 9 Nov 2026; the point APPROXIMATE, the next wharf north of India Wharf), Eastern Steamship Lines.")
YAR['gid'] = _gid_of('oncp900', 'Evangeline Wharf') or YAR['gid']
es_route, es_st = water_route([YAR, BOS], 150)
SVC.update({'TuThSu': 'W_0101001', 'MoWeFr': 'W_1010100'}); DAYS.update({'TuThSu': 'Tuesday, Thursday and Sunday', 'MoWeFr': 'Monday, Wednesday and Friday'})
EN = ' S.S. Yarmouth, Eastern Steamship Lines, direct overnight service June 2 - Sept. 26, 1948. Times as CN Table 9 prints them (Atlantic at Yarmouth, Eastern standard at Boston); the Eastern Steamship Lines page gives Boston in daylight time: leave 4.30 p.m., due 8.30 a.m. EDT.'
ES = [dict(id='ESL-DTuThSu', num='Yarmouth', name='Eastern Steamship Lines', svc=SVC['TuThSu'], dir=0, vessel='Yarmouth', stops=[[0, hm('6.30p') - 4 * 3600, hm('6.30p') - 4 * 3600, 1], [1, 86400 + hm('7.30a') - 3 * 3600, 86400 + hm('7.30a') - 3 * 3600, 1]],
           note='Yarmouth Tues., Thurs. and Sun. 6.30 p.m. (June 3 - Sept. 26) to Boston (Central Wharf) 7.30 a.m.' + EN),
      dict(id='ESL-UMoWeFr', num='Yarmouth', name='Eastern Steamship Lines', svc=SVC['MoWeFr'], dir=1, vessel='Yarmouth', stops=[[1, hm('3.30p') - 3 * 3600, hm('3.30p') - 3 * 3600, 1], [0, 86400 + hm('7.30a') - 4 * 3600, 86400 + hm('7.30a') - 4 * 3600, 1]],
           note='Boston (Central Wharf) Mon., Wed. and Fri. 3.30 p.m. (June 2 - Sept. 24) to Yarmouth 7.30 a.m.' + EN)]
mkline('esl', 'Yarmouth – Boston (Eastern Steamship Lines)', es_route, es_st, ES, ['to Boston', 'to Yarmouth'],
       'Eastern Steamship Lines, Yarmouth - Boston: CN Table 9, Official Guide, April 25, 1948 (Brendan); Atlantic / Eastern time as printed', 'esl')

# Saint John - Digby, Canadian Pacific Steamships (Brendan, 10 Nov 2026: CP public timetable, April 1948). S.S. Princess Helene, daily except Sunday:
# Saint John 7.30 a.m. - Digby 10.30 a.m.; Digby 3.15 p.m. - Saint John 6.00 p.m., Atlantic time. In dry dock April 25 - May 18 (outside the modelled week).
SJW = port('Saint John (Long Wharf)', -66.068242, 45.273589, "Long Wharf, Saint John, N.B. (Brendan's point, 10 Nov 2026), Canadian Pacific Bay of Fundy steamer.")
DGW = port('Digby (wharf)', -65.752175, 44.626581, "Digby wharf, N.S. (Brendan's point, 10 Nov 2026), with the Dominion Atlantic trains at Digby.")
bf_route, bf_st = water_route([SJW, DGW], 150)
BN = ' S.S. Princess Helene, Canadian Pacific Bay of Fundy service, daily except Sunday (CP public timetable, April 1948). Times printed in Atlantic time. The boat was in dry dock April 25 - May 18, 1948.'
BF = [dict(id='CPSS-BOF-D', num='Princess Helene', name='Canadian Pacific Steamships', svc=SVC['xSun'], dir=0, vessel='Princess Helene', stops=[[0, hm('7.30a') - 4 * 3600, hm('7.30a') - 4 * 3600, 1], [1, hm('10.30a') - 4 * 3600, hm('10.30a') - 4 * 3600, 1]],
           note='Saint John 7.30 a.m. to Digby 10.30 a.m.' + BN),
      dict(id='CPSS-BOF-U', num='Princess Helene', name='Canadian Pacific Steamships', svc=SVC['xSun'], dir=1, vessel='Princess Helene', stops=[[1, hm('3.15p') - 4 * 3600, hm('3.15p') - 4 * 3600, 1], [0, hm('6.00p') - 4 * 3600, hm('6.00p') - 4 * 3600, 1]],
           note='Digby 3.15 p.m. to Saint John 6.00 p.m.' + BN)]
mkline('cpbof', 'Saint John – Digby (Princess Helene)', bf_route, bf_st, BF, ['to Digby', 'to Saint John'],
       'Canadian Pacific Steamships, Saint John - Digby: CP public timetable, April 1948 (Brendan); Atlantic time as printed', 'cpss')
# ---------------- Ocean steamers to Newfoundland (Brendan, 13 Nov 2026: The Daily News, St. John's, 2 - 5 July 1948). Neither sails weekly: shown by the
# real dates of the map's week (Monday 5 - Sunday 11 July 1948; 'd0' = the day the sailing starts, counted from Monday 5 July), as the Alaska boats.
# ALL TIMES ESTIMATED (the advertisements give dates only): about 12.5 knots for the Furness ships, 10 for the Atlantic Charter, over the drawn lanes; St. John's in
# Newfoundland daylight time (Atlantic + 1.5 h), New York in daylight time (= Atlantic standard). Port points APPROXIMATE (Claude).
NYP = port('New York (Pier 96, North River)', -73.9945, 40.7716, 'Pier No. 96, North River, foot of West 56th Street, New York (Furness Red Cross Line; the point APPROXIMATE, Claude).')
HFX = port('Halifax (Furness Withy)', -63.5655, 44.6430, 'Halifax harbour, Furness, Withy & Co. agents, Water Street (the point APPROXIMATE, Claude).')
SJN = port("St. John's (harbour)", -52.7085, 47.5650, "St. John's harbour, Water Street wharves (Harvey & Co., agents; the point APPROXIMATE, Claude).")
SPM = port('St. Pierre', -56.1745, 46.7800, 'St. Pierre harbour, St. Pierre and Miquelon (the point APPROXIMATE, Claude).')
fr_route, fr_st = water_route([NYP, HFX, SJN], 500, 8000.0)   # 500 m cells; keep well off the shore (8 km band costs extra) in the open sea
bp_route, bp_st = water_route([SJN, SPM, NSY, HFX], 500, 8000.0)
H = 3600; D = 86400; PAC_A = 4 * H; PAC_N = 5 * H + 1800; PAC_NY = 4 * H   # local (Atlantic standard, Newfoundland daylight = Atlantic + 1.5 h in summer (CN Newfoundland folder, May 1949), New York daylight) to the Pacific clock
def _dsvc(d0): return 'W_' + ''.join('1' if i == d0 % 7 else '0' for i in range(7))
FRN = (' Furness Red Cross Line (Furness, Withy & Co.), New York - Halifax - St. John\'s, passengers and freight; the Fort Amherst and Fort Townshend'
       ' each make the round trip about every three and a half weeks (The Daily News, St. John\'s, 2 - 5 July 1948). Times ESTIMATED: the sailings are advertised by date only.')
FR = [dict(id='FRC-TOWNSHEND-N', d0=-2, num='Fort Townshend', name='Furness Red Cross Line', svc=_dsvc(-2), dir=0, vessel='Fort Townshend',
           stops=[[1, 16 * H - PAC_A, 16 * H - PAC_A, 0], [2, 2 * D + 12 * H - PAC_N, 2 * D + 12 * H - PAC_N, 0]],
           note='S.S. Fort Townshend: Halifax Saturday July 3 to St. John\'s, due Monday July 5 (as advertised; the hours estimated. She actually arrived 9 a.m. Monday, The Daily News, July 6).' + FRN),
      dict(id='FRC-TOWNSHEND-S', d0=2, num='Fort Townshend', name='Furness Red Cross Line', svc=_dsvc(2), dir=1, vessel='Fort Townshend',
           stops=[[2, 11 * H - PAC_N, 11 * H - PAC_N, 0], [1, 2 * D + 16 * H + 1800 - PAC_A, 3 * D + 10 * H - PAC_A, 0], [0, 5 * D + 18 * H - PAC_NY, 5 * D + 18 * H - PAC_NY, 0]],
           note='S.S. Fort Townshend: St. John\'s Wednesday July 7 for Halifax (Friday 9) and New York (Monday 12).' + FRN),
      dict(id='FRC-AMHERST-S', d0=-2, num='Fort Amherst', name='Furness Red Cross Line', svc=_dsvc(-2), dir=1, vessel='Fort Amherst',
           stops=[[1, 10 * H - PAC_A, 10 * H - PAC_A, 0], [0, 2 * D + 18 * H - PAC_NY, 2 * D + 18 * H - PAC_NY, 0]],
           note='S.S. Fort Amherst: sailed St. John\'s June 30 at 11 a.m.; Halifax Saturday July 3 to New York Monday July 5. Next sailing from New York July 17.' + FRN)]
mkline('frc', "New York – Halifax – St. John's (Furness Red Cross Line)", fr_route, fr_st, FR, ["to St. John's", 'to New York'],
       "Furness Red Cross Line, New York - Halifax - St. John's: advertisements and shipping news, The Daily News, St. John's, 2 - 5 July 1948 (Brendan); times estimated", 'frc')
# Fort Amherst, New York - Bermuda - New York between her July 5 arrival and July 17 sailing (Brendan, 13 Nov 2026: "Bermuda can be on the map"; The Daily News, July 3
# and 6: "en route Bermuda"). Dates and times ESTIMATED (Claude): about 12.5 knots; Bermuda on Atlantic standard time (= New York daylight time).
# Brendan, 15 Nov 2026: ocean ships "sail to the edge of the water file and then disappear" (the Bermuda trip cut there, 17 Nov 2026; to Hamilton since 1 Dec 2026).
def open_sea(seq, step=0.05):   # straight courses between points (open sea beyond the lanes), densified
    out = [seq[0]]
    for (a, b), (c, d) in zip(seq, seq[1:]):
        n = max(1, int(math.hypot(c - a, d - b) / step)); out += [(a + (c - a) * k / n, b + (d - b) * k / n) for k in range(1, n + 1)]
    return out
def gmi(route, i, j):   # ground miles along a route between two point indexes (the chain is in the map projection, which stretches)
    return sum(3958.8 * math.hypot(math.radians(q[0] - p[0]) * math.cos(math.radians((p[1] + q[1]) / 2)), math.radians(q[1] - p[1])) for p, q in zip(route[i:j], route[i + 1:j + 1]))
def edge_line(ports, out, res=500, shore=8000.0, edge_name='At sea'):
    """ports (dicts, and waypoints) by lanes, then straight out to the edge of the water layer at `out` (found from the basemap, Claude):
    the stations are the ports and the edge point, last"""
    route, st = water_route(ports, res, shore)
    pts = [(p[0], p[1]) for p in route] + open_sea([(route[-1][0], route[-1][1]), out])[1:]
    route = chain(pts); last = len(route) - 1
    for s_ in st: s_['chain'] = route[min(range(len(route)), key=lambda i: abs(route[i][0] - s_['lon']) + abs(route[i][1] - s_['lat']))][2]
    st.append(dict(name=edge_name, chain=route[last][2], lon=out[0], lat=out[1], mile=round(route[last][2] / MI, 1), lmile=round(route[last][2] / MI, 1), principal=False, kml='',
                   gid=gid(edge_name + f' {out[0]:.1f} {out[1]:.1f}'), xy=list(out), note=edge_name + ': the edge of the map\'s water; the ship sails on beyond it (or comes in from beyond it).'))
    return route, st
def ri(route, st, k): return min(range(len(route)), key=lambda i: abs(route[i][2] - st[k]['chain']))
BDA = port('Hamilton, Bermuda (No. 1 Dock)', -64.78596181954445, 32.29186871618858, 'No. 1 Dock, Front Street, Hamilton, Bermuda (Brendan, 1 Dec 2026)')
# Bermuda on the map since Brendan's new water (V281; Brendan, 1 Dec 2026). The steamer lanes' water (sea.py) has no Bermuda, so the run is drawn by hand
# (Claude): New York harbour by the lanes, open sea to the sea buoy off St. David's, in by the Narrows and the North Channel inside the reefs, round the west end
# into the Great Sound and by Two Rock Passage to Hamilton (the course checked against the basemap water; approximate).
BDA_WAY = [(-64.62, 32.48), (-64.62, 32.40), (-64.645, 32.395), (-64.72, 32.41), (-64.80, 32.40), (-64.85, 32.38), (-64.86, 32.33), (-64.83, 32.30), (-64.80, 32.29)]
_r, _s = water_route([NYP, (-73.80, 40.45)], 500, 8000.0)
bd_route = chain([(p[0], p[1]) for p in _r] + open_sea([(_r[-1][0], _r[-1][1]), BDA_WAY[0]])[1:] + open_sea(BDA_WAY + [(BDA['lon'], BDA['lat'])], 0.005)[1:])
bd_st = [dict(_s[0], chain=0.0), dict(name=BDA['name'], chain=bd_route[-1][2], lon=BDA['lon'], lat=BDA['lat'], mile=round(bd_route[-1][2] / MI, 1), lmile=round(bd_route[-1][2] / MI, 1),
              principal=True, kml='', gid=BDA['gid'], xy=[BDA['lon'], BDA['lat']], note=BDA['note'])]
_bd_h = gmi(bd_route, 0, len(bd_route) - 1) / 14.4   # 12.5 knots; Bermuda on Atlantic standard time (= New York daylight time)
FB = [dict(id='FRC-AMHERST-BDA-S', d0=2, num='Fort Amherst', name='Furness Red Cross Line', svc=_dsvc(2), dir=0, vessel='Fort Amherst',
           stops=[[0, 15 * H - PAC_NY, 15 * H - PAC_NY, 0], [1, 15 * H - PAC_NY + round(_bd_h * H), 15 * H - PAC_NY + round(_bd_h * H), 0]],
           note='S.S. Fort Amherst: New York Wednesday July 7 for Hamilton, Bermuda. Dates and times ESTIMATED (Claude: 12.5 knots): The Daily News gives only "en route Bermuda", back at New York to sail July 17 for Halifax and St. John\'s.' + FRN)]
mkline('frb', 'New York – Bermuda (Furness Red Cross Line, Fort Amherst)', bd_route, bd_st, FB, ['to Bermuda', 'to New York'],
       "Furness Red Cross Line, S.S. Fort Amherst: shipping news, The Daily News, St. John's, 3 - 6 July 1948 (Brendan); dates and times estimated", 'frc')
# Panama Line (Panama Railroad Steamship Co.; Brendan, 1 Dec 2026, from the Panama Railroad advertisement): "4 1/2 day service from New York every Wednesday for
# Colon, Panama City, Cristobal, Balboa ... Steamships Ancon, Cristobal, Panama". Drawn: the sailings of Wednesday June 30 (at Cristobal Monday July 5) and July 7 (in the
# Caribbean at the week's end); hours, piers and course Claude's (Windward Passage). Which ship sails which week is not known, so the ships are unnamed. The northbound
# sailings are not advertised in the piece on hand: not drawn.
PLP = port('New York (Panama Line pier)', -74.0108, 40.7487, 'Panama Line pier, North River, New York (the point APPROXIMATE, Claude).')
CRB = port('Cristobal (Panama Line pier)', -79.9035, 9.3555, 'Cristobal, Canal Zone: the Panama Line pier (the point APPROXIMATE, Claude); the Panama Railroad at Colon beside it.')
PL_WAY = [(-74.0, 39.5), (-74.6, 36.3), (-74.2, 32.0), (-73.0, 27.0), (-73.25, 23.0), (-74.0, 20.6), (-74.05, 19.8), (-75.0, 17.5), (-79.0, 11.0), (-79.88, 9.42), (-79.905, 9.385)]
_r, _s = water_route([PLP, (-73.80, 40.45)], 500, 8000.0)
pl_route = chain([(p[0], p[1]) for p in _r] + open_sea([(_r[-1][0], _r[-1][1])] + PL_WAY + [(CRB['lon'], CRB['lat'])], 0.05)[1:])
pl_st = [dict(_s[0], chain=0.0), dict(name=CRB['name'], chain=pl_route[-1][2], lon=CRB['lon'], lat=CRB['lat'], mile=round(pl_route[-1][2] / MI, 1), lmile=round(pl_route[-1][2] / MI, 1),
              principal=True, kml='', gid=CRB['gid'], xy=[CRB['lon'], CRB['lat']], note=CRB['note'])]
PLN = (' Panama Line (Panama Railroad Steamship Co.), New York - Cristobal, every Wednesday, 4 1/2 days (advertisement, Brendan); the Ancon, Cristobal and Panama.'
       ' Times ESTIMATED (New York 4 p.m. daylight time; Cristobal 4 1/2 days later); the northbound sailings not drawn.')
PL = [dict(id=f'PANL-S{d0 + 5}', d0=d0, num='', name='Panama Line', svc=_dsvc(d0), dir=0,
           stops=[[0, 16 * H - PAC_NY, 16 * H - PAC_NY, 0], [1, 16 * H - PAC_NY + 108 * H, 16 * H - PAC_NY + 108 * H, 0]],
           note=f'Panama Line steamer: New York Wednesday {dt} for Cristobal.' + PLN) for d0, dt in ((-5, 'June 30'), (2, 'July 7'))]
mkline('panl', 'New York – Cristobal (Panama Line)', pl_route, pl_st, PL, ['to Cristobal', 'to New York'],
       'Panama Line advertisement (with the Panama Railroad time-table of February 3, 1946; Brendan); dates and times estimated', 'panl')
BPN = (' M.V. Atlantic Charter, Blue Peter Steamships Ltd. (Montreal Shipping Co.), St. John\'s - St. Pierre - North Sydney - Halifax, passengers and freight;'
       ' a round trip every 12 days, sailing from St. John\'s June 26, July 9, July 20, Aug. 1 ... (The Daily News, St. John\'s, July 1948). Times ESTIMATED: the sailings are advertised by date only.')
BP = [dict(id='BPS-CHARTER-N', d0=-2, num='Atlantic Charter', name='Blue Peter Steamships', svc=_dsvc(-2), dir=1, vessel='Atlantic Charter',
           stops=[[3, 12 * H - PAC_A, 12 * H - PAC_A, 0], [2, D + 19 * H + 1800 - PAC_A, 2 * D + 8 * H - PAC_A, 0], [1, 3 * D + 8 * H - PAC_A, 3 * D + 10 * H - PAC_A, 0],
                  [0, 4 * D + 14 * H + 1800 - PAC_N, 4 * D + 14 * H + 1800 - PAC_N, 0]],
           note='M.V. Atlantic Charter: Halifax Saturday July 3, North Sydney (Sunday 4 - Monday 5), St. Pierre (Tuesday 6; the call a reading, Claude) to St. John\'s, due Wednesday July 7.' + BPN),
      dict(id='BPS-CHARTER-S', d0=4, num='Atlantic Charter', name='Blue Peter Steamships', svc=_dsvc(4), dir=0, vessel='Atlantic Charter',
           stops=[[0, 17 * H - PAC_N, 17 * H - PAC_N, 0], [1, D + 18 * H + 1800 - PAC_A, D + 22 * H - PAC_A, 0], [3, 4 * D + 6 * H - PAC_A, 4 * D + 6 * H - PAC_A, 0]],
           note='M.V. Atlantic Charter: St. John\'s Friday July 9 for St. Pierre (Saturday 10) and Halifax (Tuesday 13; leaves Halifax July 13 for North Sydney and St. John\'s, due July 19).' + BPN)]
mkline('bps', "St. John's – St. Pierre – North Sydney – Halifax (Blue Peter Steamships)", bp_route, bp_st, BP, ['to Halifax', "to St. John's"],
       "Blue Peter Steamships, M.V. Atlantic Charter: advertisement, The Daily News, St. John's, July 1948 (Brendan); times estimated", 'bps')

# ---------------- Clarke Steamship Co. (North American coastal service; the ocean liners are in ocean_build.py, Brendan, 17 Nov 2026)
PAC_E = 3 * H
LINER_LINES = []
def at(day, hhmm, off):   # day 0 = Monday 5 July 1948; local time with off = Pacific + off -> Pacific seconds from Monday 0.00
    return day * D + hm(hhmm) - off
def ltrip(tid, ves, name, d, calls, note):
    d0 = math.floor((calls[0][2] - 3 * H) / D)
    return dict(id=tid, d0=d0, num=ves, name=name, svc=_dsvc(d0), dir=d, vessel=ves, stops=[[i, a - d0 * D, b - d0 * D, tp] for i, a, b, tp in calls], note=note)
def run(route, st, i, j, mph): return round(gmi(route, min(ri(route, st, i), ri(route, st, j)), max(ri(route, st, i), ri(route, st, j))) / mph * H)
def liner_line(key, label, route, st, trips, labels, src, livery, agency, desc):
    mkline(key, label, route, st, trips, labels, src, livery); LINER_LINES.append((LINES[-1], agency, desc))
QBC = port("Quebec (Wolfe's Cove)", -71.2372, 46.7889, "Wolfe's Cove, Quebec: the ocean liners' berth (the point APPROXIMATE, Claude).")
CHT = port('Charlottetown', -63.1235, 46.2310, 'Charlottetown harbour, P.E.I. (the point APPROXIMATE, Claude).')
BELLE = [(-69.65, 47.90), (-68.55, 48.62), (-66.50, 49.35), (-64.20, 49.95), (-61.50, 50.15), (-59.00, 50.85), (-56.80, 51.38), (-55.20, 51.82)]
# Clarke Steamship Co.: Island Connector, advertised for passengers (Brendan): Charlottetown July 8 for St. John's, due July 11, sailing July 11 for Montreal
# (The Daily News, July 6 - 9; she left Montreal July 2: Foreign Trade).
CLN = ' Clarke Steamship Co., passengers and freight (The Daily News, St. John\'s, July 1948). Hours ESTIMATED (about 10 knots).'
ic_route, ic_st = water_route([CHT, (-62.95, 46.08), (-61.60, 45.98), (-60.30, 46.95), (-56.40, 46.45), (-53.35, 46.55), (-52.55, 47.25), SJN], 500, 2000.0)
IC_d = at(3, '8.00p', PAC_A); IC_a = IC_d + run(ic_route, ic_st, 0, 1, 11.5)
IC = [ltrip('CLK-ISLCON-E', 'Island Connector', 'Clarke steamship', 0, [[0, IC_d, IC_d, 0], [1, IC_a, IC_a, 0]],
            'S.S. Island Connector: Charlottetown Thursday July 8 for St. John\'s, due Sunday July 11.' + CLN)]
liner_line('clkc', "Charlottetown – St. John's (Clarke Steamship Co., Island Connector)", ic_route, ic_st, IC, ["to St. John's", 'to Charlottetown'],
           "The Daily News, St. John's, 6 - 9 July 1948 (Brendan); hours estimated", 'clk', 'CLK', 'Clarke Steamship Co., Charlottetown - St. John\'s, week of 5 July 1948. Times estimated, on the Pacific clock.')
im_route, im_st = water_route([SJN, (-52.55, 47.25), (-53.35, 46.55), (-56.40, 46.45), (-59.90, 47.20), (-62.80, 48.90)] + BELLE[2::-1] + [QBC, MTV], 500, 2000.0)
IM_d = max(IC_a + 6 * H, at(6, '10.00p', PAC_N)); IM_a = IM_d + run(im_route, im_st, 0, 2, 11.5)
IM = [ltrip('CLK-ISLCON-W', 'Island Connector', 'Clarke steamship', 0, [[0, IM_d, IM_d, 0], [1, IM_a - run(im_route, im_st, 1, 2, 11.5), IM_a - run(im_route, im_st, 1, 2, 11.5) + H, 0], [2, IM_a + H, IM_a + H, 0]],
            'S.S. Island Connector: St. John\'s Sunday July 11 for Montreal (sailing date as advertised; the hour ESTIMATED); next leaving Montreal July 23.' + CLN)]
liner_line('clkm', "St. John's – Quebec – Montreal (Clarke Steamship Co., Island Connector)", im_route, im_st, IM, ['to Montreal', "to St. John's"],
           "The Daily News, St. John's, 9 July 1948 (Brendan); hours estimated", 'clk', 'CLK', 'Clarke Steamship Co., St. John\'s - Montreal, week of 5 July 1948. Times estimated, on the Pacific clock.')

# ---------------- Newfoundland Railway coastal boats, week of 5 July 1948 (Brendan, 13 - 15 Nov 2026)
# Brendan: these boats had no schedule, so they alone are drawn from REPORTED POSITIONS: The Daily News, St. John's, "Steamship movements" and
# the Newfoundland Railway notices, 2 - 13 July 1948 (nfld/steamship_movements.md). Each voyage's ports and order: the CN folder "Lines in
# Newfoundland", May 1949, Steamship Service (nfld/coastal_routes.py; Englee added to the Kyle's Labrador run, where she was reported).
# Ports: Canadian Geographical Names (nfld/coastal_ports.csv, nfld/geocode_ports.py). Times at the reported calls are as reported (or the
# reported day, the hour estimated); every other call is put in between by distance along the lane, and before the first / after the last
# report at 8 miles an hour with calls (Claude: ESTIMATED). Times kept on Newfoundland daylight time (Pacific + 5 1/2 hours) here.
import sys as _sys
_sys.path.insert(0, os.path.join(HERE, 'nfld')); from coastal_routes import ROUTES as NFR_ROUTES
NFP = {(r['route'], r['port']): (float(r['lon']), float(r['lat']), r['how']) for r in csv.DictReader(open(os.path.join(HERE, 'nfld', 'coastal_ports.csv')))}
def nfp(route, name):
    lon, lat, how = NFP[(route, name)]; mi_ = dict((q[1], q[0]) for q in NFR_ROUTES[route][1]).get(name)
    return dict(name=name, gid='NF_' + re.sub(r'\W+', '_', name.upper()).strip('_') + f'_{lat:.2f}'.replace('.', '_'), lon=lon, lat=lat,
                note=f'{name}: steamer call, Newfoundland Railway coastal service' + (f' (mile {mi_} on the 1949 folder\'s list)' if mi_ is not None else '') + f'. The point: {how}.')
def nfseq(route, rev=False, skip=(), frm=None, to=None):
    ps = NFR_ROUTES[route][1][::-1] if rev else NFR_ROUTES[route][1]
    names = [q[1] for q in ps if not (set(q[2:]) & set(skip))]
    if frm: names = names[names.index(frm):]
    if to: names = names[:names.index(to) + 1]
    return [SJN if (n == "St. John's") else nfp(route, n) for n in names]
CB = nfp('battle_harbour', 'Corner Brook')
PAMOUR = port('Point Amour (passing)', -56.8585, 51.4595, 'Point Amour lighthouse, Strait of Belle Isle: where the Northern Ranger was reported passing (not a call; the point Claude).')
NFR_RATE = 8.0
# drawn as major stops (Brendan, 15 Nov 2026: "connections, termini, and just known significant points like Carbonear or Corner Brook"):
# the railway connections, the ends of the runs, and the larger towns (Claude's pick); every other outport a minor stop
NF_MAJOR = {"St. John's (harbour)", 'Argentia', 'Lewisporte', 'Corner Brook', 'Port aux Basques', 'North Sydney',
            'Hopedale', 'Isle Valen', 'Shoe Cove', 'Fogo', "Cook's Hr.", 'Grand Bank',
            'Carbonear', 'Catalina', 'Twillingate', 'St. Anthony', 'Battle Harbour', 'Cartwright', 'Burin', 'Marystown', 'Fortune', 'Hr. Breton', 'Burgeo'}
NFR_NOTE = (' Newfoundland Railway coastal boat. Drawn from reported positions (The Daily News, St. John\'s, July 1948, transcribed by Brendan), not a timetable;'
            ' the other calls and their times are ESTIMATED, in between by distance (ports and their order from the CN Newfoundland folder of May 1949).')
NFL_LINES = []
def nf_voyage(key, label, seq, sails, labels, res=300):
    """sails: [(trip id, vessel, {port index: (arrive h, leave h)}, note)], hours from Monday 5 July 0.00 Newfoundland time"""
    route, st = water_route(seq, res)
    for s_ in st: s_['principal'] = s_['name'] in NF_MAJOR
    trips = []
    for tid, ves, anc, note in sails:
        # true (ground) miles along the lane: the chain is in the map projection, which stretches distances this far north
        gm, acc = {}, 0.0
        for k, p in enumerate(route):
            if k: q = route[k - 1]; acc += 3958.8 * math.hypot(math.radians(p[0] - q[0]) * math.cos(math.radians((p[1] + q[1]) / 2)), math.radians(p[1] - q[1]))
            gm[p[2]] = acc
        c = [gm[min(gm, key=lambda x: abs(x - s['chain']))] for s in st]; n = len(st)
        known = sorted(anc)
        tt = [None] * n
        for i in known: a, d = anc[i]; tt[i] = [a if a is not None else d, d if d is not None else a]
        for i in range(n):
            if tt[i]: continue
            lo = max((k for k in known if k < i), default=None); hi = min((k for k in known if k > i), default=None)
            if lo is not None and hi is not None:
                f = (c[i] - c[lo]) / (c[hi] - c[lo]); t = tt[lo][1] + f * (tt[hi][0] - tt[lo][1])
            elif hi is not None: t = tt[hi][0] - (c[hi] - c[i]) / NFR_RATE - 0.5 * (hi - i)
            else: t = tt[lo][1] + (c[i] - c[lo]) / NFR_RATE + 0.5 * (i - lo)
            tt[i] = [t, t]
        d0 = math.floor((tt[0][1] - 5.5) / 24)
        sec = lambda h: int(round((h - 5.5 - 24 * d0) * 3600 / 60)) * 60
        stops = [[i, sec(tt[i][0]), sec(tt[i][1]), 1 if i in anc else 0] for i in range(n)]
        trips.append(dict(id=tid, d0=d0, num=ves, name='Newfoundland Railway', svc=_dsvc(d0), dir=0, vessel=ves, stops=stops, note=note + NFR_NOTE))
    mkline(key, label, route, st, trips, labels, "Newfoundland Railway coastal boats: The Daily News, St. John's, 2 - 13 July 1948 (Brendan); CN Newfoundland folder, May 1949", 'nfr')
    NFL_LINES.append(LINES[-1])
D_ = 24
# S.S. Kyle, Labrador service: sailed St. John's 4 p.m. Saturday July 3; left Englee 6.15 a.m. Monday 5; stormbound at St. Anthony (reports of July 7 and 8);
# left Cartwright 6.45 p.m. Thursday 8, outward. On to Hopedale and back south (ESTIMATED).
_lab = nfseq('labrador'); _lab.insert(next(k for k, p in enumerate(_lab) if p['name'] == 'Twillingate') + 1, nfp('cooks_harbour', 'Englee'))
_ix = lambda seq, n: next(k for k, p in enumerate(seq) if p['name'] == n)
nf_voyage('nfkyo', "St. John's – Labrador, outward (S.S. Kyle)", _lab,
  [('NFR-KYLE-OUT', 'Kyle', {0: (None, -32), _ix(_lab, 'Englee'): (None, 6.25), _ix(_lab, 'St. Anthony'): (12, 52), _ix(_lab, 'Cartwright'): (None, 90.75)},
    'S.S. Kyle, Labrador service, outward: sailed St. John\'s 4 p.m. Saturday July 3; left Englee 6.15 a.m. Monday 5; stormbound at St. Anthony (July 6 - 7; leaving estimated); left Cartwright 6.45 p.m. Thursday 8; to Hopedale (estimated).')],
  ['to Labrador', ''])
_labi = nfseq('labrador', rev=True, skip=('out',))
nf_voyage('nfkyi', "Labrador – St. John's, inward (S.S. Kyle)", _labi,
  [('NFR-KYLE-IN', 'Kyle', {0: (None, 6 * D_ + 6)}, 'S.S. Kyle, Labrador service, inward from Hopedale: leaving Sunday July 11 (ESTIMATED from the Cartwright report).')],
  ["to St. John's", ''])
# S.S. Northern Ranger: left Corner Brook the evening of Wednesday July 7 for regular ports to St. John's; passed Point Amour 1 p.m. Thursday 8, inward.
_nr = [CB, PAMOUR] + nfseq('cooks_harbour', rev=True)
nf_voyage('nfnr', "Corner Brook – Strait of Belle Isle – St. John's (S.S. Northern Ranger)", _nr,
  [('NFR-NRANGER', 'Northern Ranger', {0: (None, 2 * D_ + 20), 1: (3 * D_ + 13, 3 * D_ + 13)},
    'S.S. Northern Ranger: left Corner Brook the evening of Wednesday July 7 (8 p.m. estimated) after the express, for regular ports to St. John\'s; passed Point Amour 1 p.m. Thursday 8, inward; then the Cook\'s Harbour - St. John\'s ports (estimated).')],
  ["to St. John's", ''])
# S.S. Burgeo, South Coast service, westbound: fogbound at St. Lawrence (July 2 - 3); left Jersey Harbour 9.20 a.m. Monday July 5; left Cape La Hune 2.45 p.m. Tuesday 6;
# at Port aux Basques for the Saturday express connection (she starts back after the week).
_bu = nfseq('south_coast')   # the whole run from Argentia (Brendan, 15 Nov 2026: include the run's ports not reached in the week)
nf_voyage('nfbur', 'South Coast, Argentia – Port aux Basques (S.S. Burgeo)', _bu,
  [('NFR-BURGEO-W', 'Burgeo', {_ix(_bu, 'St. Lawrence'): (-66, -30), _ix(_bu, 'Jersey Hr.'): (None, 9 + 20 / 60), _ix(_bu, 'Cape La Hune'): (None, D_ + 14.75)},
    'S.S. Burgeo, South Coast service, westbound: from Argentia (about Thursday July 1, estimated); fogbound at St. Lawrence July 2 - 3 (leaving Saturday 3 estimated); left Jersey Harbour 9.20 a.m. Monday July 5; left Cape La Hune 2.45 p.m. Tuesday 6; to Port aux Basques, for the connection with Saturday\'s express.')],
  ['to Port aux Basques', ''])
# S.S. Burgeo back east: the Saturday July 10 local express (Port aux Basques 9.45 p.m. Sunday) "will make connection at Port aux Basques with S.S. Burgeo for
# South Coast and Fortune Bay" (Newfoundland Railway notices, July 8 and 9): sailing estimated 11 p.m. Sunday 11.
nf_voyage('nfbue', 'South Coast, Port aux Basques – Argentia (S.S. Burgeo)', nfseq('south_coast', rev=True, skip=('west',)),
  [('NFR-BURGEO-E', 'Burgeo', {0: (None, 6 * D_ + 23)},
    'S.S. Burgeo, South Coast and Fortune Bay service, eastbound: from Port aux Basques on the arrival of Saturday\'s local express (in 9.45 p.m. Sunday July 11; sailing 11 p.m. ESTIMATED), for regular ports to Argentia.')],
  ['to Argentia', ''])
# S.S. Bar Haven, Placentia Bay, Bay Run: the Monday July 5 morning train to Argentia connected; left Sound Island 11.50 a.m. Tuesday 6, outward; back to Argentia (estimated).
_bh = nfseq('placentia_bay')
nf_voyage('nfbho', 'Placentia Bay, Bay Run, outward (S.S. Bar Haven)', _bh,
  [('NFR-BARHAVEN-OUT', 'Bar Haven', {0: (None, 15), _ix(_bh, 'Sound Island'): (None, D_ + 11 + 50 / 60)},
    'S.S. Bar Haven, Placentia Bay, Bay Run: from Argentia after the Monday July 5 morning train (3 p.m. estimated); left Sound Island 11.50 a.m. Tuesday 6, outward.')],
  ['to Isle Valen', ''])
nf_voyage('nfbhi', 'Placentia Bay, Bay Run, inward (S.S. Bar Haven)', nfseq('placentia_bay', rev=True, skip=('out',)),
  [('NFR-BARHAVEN-IN', 'Bar Haven', {0: (None, 2 * D_ + 7)}, 'S.S. Bar Haven, Placentia Bay, Bay Run, inward to Argentia (ESTIMATED: leaving Isle Valen Wednesday July 7); her West Side run began Monday July 12.')],
  ['to Argentia', ''])
# S.S. Springdale: Green Bay from Lewisporte Sunday July 4; left Springdale 9 a.m. Monday 5, outward; left Little Bay 3.30 p.m. Tuesday 6, inward; Notre Dame Bay from Lewisporte
# Thursday 8 (the folder's day); left Fogo 10.30 a.m. Friday 9, inward; Green Bay again Sunday 11 (the folder's day). Next: Lewisporte Wednesday 14 (railway notice).
_gb = nfseq('green_bay')
nf_voyage('nfgbo', 'Green Bay, outward (S.S. Springdale)', _gb,
  [('NFR-SPRINGDALE-GB1-OUT', 'Springdale', {0: (None, -16), _ix(_gb, 'Springdale'): (None, 9)},
    'S.S. Springdale, Green Bay service: from Lewisporte Sunday July 4 after the Saturday local express\'s connection (in 6.20 a.m.; 8 a.m. estimated); left Springdale 9 a.m. Monday 5, outward.'),
   ('NFR-SPRINGDALE-GB2-OUT', 'Springdale', {0: (None, 6 * D_ + 8)},
    'S.S. Springdale, Green Bay service: from Lewisporte Sunday July 11 after the Saturday local express\'s connection (Newfoundland Railway notice, July 9; in 6.20 a.m.; 8 a.m. estimated).')],
  ['to Shoe Cove', ''])
_gbi = nfseq('green_bay', rev=True, skip=('out',))
nf_voyage('nfgbi', 'Green Bay, inward (S.S. Springdale)', _gbi,
  [('NFR-SPRINGDALE-GB1-IN', 'Springdale', {0: (None, D_ + 8.5), _ix(_gbi, 'Little Bay'): (None, D_ + 15.5)},
    'S.S. Springdale, Green Bay service, inward: leaving Shoe Cove Tuesday July 6 (estimated); left Little Bay 3.30 p.m. Tuesday 6, inward; to Lewisporte.')],
  ['to Lewisporte', ''])
nf_voyage('nfndo', 'Notre Dame Bay, outward (S.S. Springdale)', nfseq('notre_dame', skip=('in',)),
  [('NFR-SPRINGDALE-ND-OUT', 'Springdale', {0: (None, 3 * D_ + 8)}, 'S.S. Springdale, Notre Dame Bay service: from Lewisporte Thursday July 8, after Wednesday\'s local express\'s connection (Newfoundland Railway notice, July 7; in 6.20 a.m.; 8 a.m. estimated).')],
  ['to Fogo', ''])
nf_voyage('nfndi', 'Notre Dame Bay, inward (S.S. Springdale)', nfseq('notre_dame', rev=True),
  [('NFR-SPRINGDALE-ND-IN', 'Springdale', {0: (None, 4 * D_ + 10.5)}, 'S.S. Springdale, Notre Dame Bay service: left Fogo 10.30 a.m. Friday July 9, inward to Lewisporte.')],
  ['to Lewisporte', ''])
# S.S. Glencoe, St. John's - Lewisporte: sailing from St. John's 10 a.m. Thursday July 8; left St. Brendan's 7 p.m. Friday 9, outward.
_gl = nfseq('lewisporte')
nf_voyage('nfgl', "St. John's – Lewisporte (S.S. Glencoe)", _gl,
  [('NFR-GLENCOE-OUT', 'Glencoe', {0: (None, 3 * D_ + 10), _ix(_gl, "St. Brendan's"): (None, 4 * D_ + 19)},
    'S.S. Glencoe, St. John\'s - Lewisporte service: sailed St. John\'s 10 a.m. Thursday July 8 for regular ports to Lewisporte; left St. Brendan\'s 7 p.m. Friday 9, outward.')],
  ['to Lewisporte', ''])
# S.S. Codroy: special trip Corner Brook - North Sydney, leaving Wednesday July 7; back at Corner Brook for Monday's (July 12) express (the return ESTIMATED).
NF_RATE_SAVE = NFR_RATE; NFR_RATE = 11.0
nf_voyage('nfcod', 'Corner Brook – North Sydney, special trip (S.S. Codroy)', [CB, NSY],
  [('NFR-CODROY-S', 'Codroy', {0: (None, 2 * D_ + 18)}, 'S.S. Codroy: special trip from Corner Brook to North Sydney, leaving Wednesday July 7 (6 p.m. estimated; arrival estimated).'),
   ], ['to North Sydney', ''])
nf_voyage('nfcodr', 'North Sydney – Corner Brook (S.S. Codroy)', [NSY, CB],
  [('NFR-CODROY-N', 'Codroy', {0: (None, 4 * D_ + 19.5)}, 'S.S. Codroy: back from North Sydney to Corner Brook (ESTIMATED: leaving Friday July 9), for the Battle Harbour sailing with Monday\'s express, July 12.')],
  ['to Corner Brook', ''])
NFR_RATE = NF_RATE_SAVE
keys = {L['key'] for L in LINES}
vd['lines'] = [x for x in vd['lines'] if x['key'] not in keys] + LINES
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))

# ---------------- GTFS (ferry, route type 4)
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))))
cal = have('calendar.txt'); app('calendar.txt', [[w, *w[2:], '19490616', '19491231'] for w in sorted({t['svc'] for L in LINES for t in L['trips']}) if w not in cal])
if 'PABIT' not in have('agency.txt'): app('agency.txt', [['PABIT', 'Pointe au Baril Island Transport (Fred G. Barned)', 'https://en.wikipedia.org/wiki/Pointe_au_Baril', 'America/Vancouver', 'en', '']])
if 'CSL' not in have('agency.txt'): app('agency.txt', [['CSL', 'Canada Steamship Lines', 'https://en.wikipedia.org/wiki/Canada_Steamship_Lines', 'America/Vancouver', 'en', '']])
if 'MLN' not in have('agency.txt'): app('agency.txt', [['MLN', 'Muskoka Lakes Navigation and Hotel Co.', 'https://en.wikipedia.org/wiki/Muskoka_Lakes_Navigation_Company', 'America/Vancouver', 'en', '']])
if 'ESL' not in have('agency.txt'): app('agency.txt', [['ESL', 'Eastern Steamship Lines', 'https://en.wikipedia.org/wiki/Eastern_Steamship_Lines', 'America/Vancouver', 'en', '']])
if 'FRC' not in have('agency.txt'): app('agency.txt', [['FRC', 'Furness Red Cross Line (Furness, Withy & Co.)', 'https://en.wikipedia.org/wiki/Furness_Withy', 'America/Vancouver', 'en', '']])
if 'BPS' not in have('agency.txt'): app('agency.txt', [['BPS', 'Blue Peter Steamships Ltd.', 'https://en.wikipedia.org/wiki/Montreal_Shipping_Company', 'America/Vancouver', 'en', '']])
for _a in (['CLK', 'Clarke Steamship Company', 'https://en.wikipedia.org/wiki/Clarke_Steamship_Company'],):
    if _a[0] not in have('agency.txt'): app('agency.txt', [_a + ['America/Vancouver', 'en', '']])
if 'PANL' not in have('agency.txt'): app('agency.txt', [['PANL', 'Panama Line (Panama Railroad Steamship Co.)', 'https://en.wikipedia.org/wiki/Panama_Railroad', 'America/Vancouver', 'en', '']])
if 'OCF' not in have('agency.txt'): app('agency.txt', [['OCF', 'Ontario Car Ferry Company (Canadian National and Baltimore & Ohio)', 'https://en.wikipedia.org/wiki/SS_Ontario_No._1', 'America/Vancouver', 'en', '']])
gseen = have('stops.txt')
_PDESC = 'Island boat, June 1 - Sept. 6, 1948. Times on the Pacific clock, three hours earlier than the Eastern Standard time printed.'
_MDESC = 'Muskoka Lakes Navigation Co. steamer, summer 1948. Times on the Pacific clock, three hours earlier than the Eastern Standard time printed.'
for L, ag, desc in ((LINES[0], 'CN', 'Canadian National steamers, May 21 - June 4, 1948. Times on the Pacific clock (printed in Eastern Daylight Saving time).'),
                    (LINES[1], 'OCF', 'S.S. Ontario, summer service. Times on the Pacific clock, three hours earlier than the Eastern time printed.'),
                    (LINES[2], 'PABIT', _PDESC), (LINES[3], 'PABIT', _PDESC), (LINES[4], 'MLN', _MDESC), (LINES[5], 'MLN', _MDESC), (LINES[6], 'MLN', _MDESC),
                    *((L_, 'CSL', 'Canada Steamship Lines, season 1948. Times on the Pacific clock, three hours earlier than the Eastern Standard time printed.') for L_ in LINES[7:11]),
                    (LINES[11], 'NFR', 'Newfoundland Railway steamer, North Sydney - Port aux Basques. Times on the Pacific clock (printed in Atlantic time at North Sydney, Newfoundland time at Port aux Basques).'),
                    (LINES[12], 'ESL', 'Eastern Steamship Lines, Yarmouth - Boston. Times on the Pacific clock (printed in Atlantic time at Yarmouth, Eastern time at Boston).'),
                    (LINES[13], 'CP', 'Canadian Pacific Steamships, Bay of Fundy service, Saint John - Digby. Times on the Pacific clock, four hours earlier than the Atlantic time printed.'),
                    (LINES[14], 'FRC', 'Furness Red Cross Line, New York - Halifax - St. John\'s, sailings of the week of 5 July 1948. Times estimated, on the Pacific clock.'),
                    (LINES[15], 'FRC', 'Furness Red Cross Line, S.S. Fort Amherst, New York - Bermuda, week of 5 July 1948. Dates and times estimated, on the Pacific clock.'),
                    (next(L_ for L_ in LINES if L_['key'] == 'panl'), 'PANL', 'Panama Line (Panama Railroad Steamship Co.), New York - Cristobal, sailings of June 30 and July 7, 1948. Dates and times estimated, on the Pacific clock.'),
                    (next(L_ for L_ in LINES if L_['key'] == 'bps'), 'BPS', 'Blue Peter Steamships, M.V. Atlantic Charter, sailings of the week of 5 July 1948. Times estimated, on the Pacific clock.'),
                    *((L_, 'NFR', 'Newfoundland Railway coastal boat, week of 5 July 1948, from reported positions; times estimated, on the Pacific clock.') for L_ in NFL_LINES),
                    *LINER_LINES):
    rid = L['key'].upper(); st = L['stations']
    app('routes.txt', [[rid, ag, L['label'], ' – '.join(s['name'] for s in st), 4, {'PABIT': '8B4A2B', 'MLN': '1F4E79', 'CSL': 'D93A1C', 'CP': '7A1E2C', 'FRC': '9E1B1B', 'BPS': '1F4F9A', 'CUN': 'B5121B', 'USL': '1B365D', 'CLK': '2E6B4F', 'PANL': '3B6E8F'}.get(ag, '2F6B44'), 'FFFFFF', desc]])
    new = [[s['gid'], s['name'] + ' (steamer landing)', f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    gseen |= {r[0] for r in new}; app('stops.txt', new)
    for t in L['trips']:
        i0, i1 = t['stops'][0][0], t['stops'][-1][0]
        pts_ = [p for p in L['route'] if min(st[i0]['chain'], st[i1]['chain']) - 0.05 <= p[2] <= max(st[i0]['chain'], st[i1]['chain']) + 0.05]
        if i0 > i1: pts_ = pts_[::-1]
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{abs(p[2] - pts_[0][2]):.1f}'] for k, p in enumerate(pts_)])
        app('trips.txt', [[rid, t['svc'], t['id'], st[i1]['name'], t['num'], t['dir'], t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a_), fmt(b_), st[i]['gid'], k, f"{abs(st[i]['chain'] - st[i0]['chain']):.1f}", tp] for k, (i, a_, b_, tp) in enumerate(t['stops'], 1)])
