"""Lehigh Valley (Brendan, 21 Dec 2026): Official Guide, May 1948, Tables 1 (main line, westward and eastward), 2 (Hazleton Branch), 3 (Auburn and Ithaca Branch) and 5 (Cortland
Branch, mixed), all dated April 25, 1948 (Brendan's images; private repo scans/og1948_lv/), transcribed in timetables_lv/ (tools/lv_gen.py writes the CSVs).
Track: the Lehigh Valley bank file traces/maritimes/lv.geojson (tools/mar_import_lv.py from Brendan's Mississippi Rails Lehigh_Valley.kmz; with the N.Y.C. Niagara Falls
pieces and Brendan's Niagara traces), the Pennsylvania Railroad's Northeast Corridor in New Jersey and New York (traces/maritimes/nec.geojson, own prr: Penn Station - Newark),
Brendan's Hunter connector (the Lehigh Valley Connection at Newark, traces/lv/brendan_hunter_connection.json, own prr; Brendan, 21 Dec 2026), and the CN Maple Leaf line's
route Suspension Bridge - Niagara Falls - Buffalo (on_build), with the owners it is drawn in.
Stations: shared with the lines on the map where they are the same station (Pennsylvania Station, New York; Buffalo L.V. station; Depew; Niagara Falls; Suspension Bridge);
Newark (Pennsylvania Station) a PRR station at its point (PRR_NEWARK_N_J); the rest at U.S. Cities points moved onto the track (within 2.5 km), otherwise by printed mileage.
The Maple Leaf (Nos. 7 / 8) runs New York - Depew - Buffalo; through passengers change at Depew to the CN Maple Leaf (Buffalo L.V. - Depew - Suspension Bridge,
on_build), whose Niagara Falls and Suspension Bridge times Table 1 prints in the No. 7 / 8 columns (Brendan, 21 Dec 2026: the Depew exchange is a change of trains).
Eastern Standard Time, shown on the Pacific clock (three hours earlier)."""
import csv, json, math, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=40 +lat_2=43 +lon_0=-76.5 +lat_0=41.5 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['lv'] = dict(kind='LH', label='Lehigh Valley', own='lv', agency='LV', color='A3262A', pfx='LV')
LVG = json.load(open(os.path.join(HERE, 'traces', 'maritimes', 'lv.geojson')))
NEC = json.load(open(os.path.join(HERE, 'traces', 'maritimes', 'nec.geojson')))
ROCH = json.load(open(os.path.join(HERE, 'traces', 'lv', 'brendan_rochester_court_st.json')))   # Brendan: into Court Street station
HUNTER = json.load(open(os.path.join(HERE, 'traces', 'lv', 'brendan_hunter_connection.json')))
def _skip(f):   # an unnamed spur at Clark - Garwood (40.6338 N, 74.3129 W) that the trains were taking (Brendan, 21 Dec 2026): left out
    c = f['geometry']['coordinates'][0]; return abs(c[0] + 74.3122) < 2e-4 and abs(c[1] - 40.6360) < 2e-4
# four ties tools/mar_import_lv.py made that are not in the file (Brendan, 21 Dec 2026): 296 North Towanda spur - main line; 308, 399, 400 between the branches
# north of Wilkes-Barre (the trains take "Wilkes-Barre existing" to Pittston)
_DROP = {296, 308, 399, 400}
LVG['features'] = [f for i, f in enumerate(LVG['features']) if not _skip(f) and i not in _DROP]
PRR = [f for f in NEC['features'] if f['properties']['own'] == 'prr' and any(-74.35 < c[0] < -73.95 and 40.55 < c[1] < 40.80 for c in f['geometry']['coordinates'])]
ALLP = [tuple(p[:2]) for f in LVG['features'] + PRR + ROCH['features'] if f['properties'].get('status', 'ok') == 'ok' and f['properties']['own'] in ('lv', 'prr') for p in f['geometry']['coordinates']]
import build as _build
_ONP = _build.load_part('on_build')['lines_set']
_ML = _ONP['oncn079n']           # the CN Maple Leaf line as built (uncut): Suspension Bridge - Niagara Falls - Depew - Buffalo
MAP = {}
for L in _ONP.values():
    for s in L['stations']: MAP.setdefault(s['gid'], (s['lon'], s['lat']))
SHARE = {'New York (Pennsylvania Station), N.Y.': 'CN_NEW_YORK_PENNSYLVANIA_N_Y', 'Buffalo, N.Y.': 'CN_BUFFALO_LEHIGH_VALLEY_N_Y', 'Depew, N.Y.': 'CN_DEPEW_N_Y',
         'Niagara Falls, N.Y.': 'CN_NIAGARA_FALLS_N_Y', 'Suspension Bridge, N.Y.': 'CN_SUSPENSION_BRIDGE_N_Y', 'Newark (Pennsylvania Station), N.J.': 'PRR_NEWARK_N_J'}
ST = {'N.Y.': 'NY', 'N.J.': 'NJ', 'Pa.': 'PA'}
CITY = {}
for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))):
    if r['STATE_CODE'] in ST.values(): CITY[(r['CITY'].lower(), r['STATE_CODE'])] = (float(r['LONGITUDE']), float(r['LATITUDE']))
def _snap(q):
    kx = math.cos(math.radians(q[1])); p = min(ALLP, key=lambda a: ((a[0] - q[0]) * kx) ** 2 + (a[1] - q[1]) ** 2)
    return p, math.hypot((p[0] - q[0]) * kx * 111320, (p[1] - q[1]) * 110540)
def _split(name):
    m = re.match(r'(.*?)(?: \((.*)\))?, (N\.Y\.|N\.J\.|Pa\.)$', name); return (m.group(1), ST[m.group(3)]) if m else (name, '')
NOPT = {'Lansing', 'Etna', 'Spencer'}   # the town points are off the stations (Lansing station at mile 12.2, Etna 2.9 mi before Freeville): by printed mileage
HANDPT = {'Newark (Pennsylvania Station), N.J.': (-74.1644, 40.7347),   # Newark Penn Station
          # Claude's points on the L.V. track (no U.S. Cities point, or the city point nearer another line): junctions where the branch meets the main line, terminals
          'Flemington Junction, N.J.': (-74.83949, 40.53173), 'Easton, Pa.': (-75.20603, 40.68721), 'Mauch Chunk, Pa.': (-75.7340, 40.8665),
          'Wilkes-Barre, Pa.': (-75.8852, 41.2396), 'Ithaca, N.Y.': (-76.5100, 42.4400), 'East Ithaca, N.Y.': (-76.4736, 42.4430),
          'Rochester Junction, N.Y.': (-77.59383, 42.98352), 'Rochester, N.Y.': (-77.608231, 43.153447),
          'Van Etten, N.Y.': (-76.55363, 42.19616),
          'Allentown, Pa.': (-75.4643, 40.6040), 'Hillside, N.J.': (-74.217000, 40.696711),
          'Towanda, Pa.': (-76.442208, 41.783400), 'Slatington, Pa.': (-75.6048, 40.7524), 'Tunkhannock, Pa.': (-75.949921, 41.536667),
          'Flemington, N.J.': (-74.8611, 40.5142)}   # the end of the Flemington Branch (Claude)   # Brendan's points (21 Dec 2026); Rochester Court Street too   # Allentown, Hillside: Brendan's points (21 Dec 2026)   # Allentown L.V. station (Brendan, 21 Dec 2026)   # on the main line (the village point is nearer the Elmira branch)
def place(name):
    if name in HANDPT: p, d = _snap(HANDPT[name]); return (p[0], p[1], 'hand', 400)
    if name in SHARE and SHARE[name] in MAP: q = MAP[SHARE[name]]; return (q[0], q[1], 'hand', 400)
    n, st = _split(name); q = CITY.get((n.lower(), st))
    if not q or n in NOPT: return None
    p, d = _snap(q)
    return (p[0], p[1], 'hand', 400) if d < 2500 else None
ab_lines.EXT_PLACE['lv'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] != 'lv': return _G0(k, d)
        if k[1] in SHARE: return SHARE[k[1]]
        n, st = _split(k[1]); return 'LV_' + re.sub(r'\W+', '_', n.upper()).strip('_') + '_' + st
ab_lines.EXT_GID = _G()
def _feed(add):
    for f in LVG['features']:
        p = f['properties']
        if p.get('status', 'ok') != 'ok': continue
        add(ab_lines._xy([c[:2] for c in f['geometry']['coordinates']]), p.get('cost', 1.0), 'b', p['own'] if not p.get('est') else 'est')
    for f in PRR: add(ab_lines._xy([c[:2] for c in f['geometry']['coordinates']]), f['properties'].get('cost', 1.0), 'b', 'prr')
    for f in ROCH['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'lv')
    for f in HUNTER['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'prr')   # the Lehigh Valley Connection at Hunter (Brendan: PRR track)
    # the Maple Leaf's route Suspension Bridge - Niagara Falls - Buffalo, with its owners (the CN line is cut back to Suspension Bridge at assembly)
    R = _ML['route']; segs = _ML.get('segments', [])
    def own(c):
        for s in segs:
            if s['a'] <= c <= s['b']: return s['owner']
        return _ML['owner']
    run, cur = [], None
    for q in R:
        if q[2] < 70300: continue
        o = own(q[2])
        if o != cur and run:
            add(ab_lines._xy(run + [q[:2]]), 1.0, 'b', cur if cur != 'cn' else 'nyc'); run = []
        cur = o; run.append(q[:2])
    if len(run) > 1: add(ab_lines._xy(run), 1.0, 'b', cur if cur != 'cn' else 'nyc')
ab_lines.EXT_GRAPH['sk:lv'] = lambda: ab_lines.make_graph(_feed, tie_end=300, tie_loose=150, tie_each=True)
import handoffs
ab_lines.IGNORE_DRAWN |= set(handoffs.HANDOFF) | set(handoffs.MID)
FORCE = (('Sayre, Pa.', 'Geneva, N.Y.'), ('Newark (Pennsylvania Station), N.J.', 'Hillside, N.J.'), ('Hillside, N.J.', 'Newark (Pennsylvania Station), N.J.'),
         ('Romulus, N.Y.', 'Geneva, N.Y.'), ('Van Etten, N.Y.', 'Spencer, N.Y.'), ('Spencer, N.Y.', 'Van Etten, N.Y.'), ('East Ithaca, N.Y.', 'Freeville, N.Y.'), ('Freeville, N.Y.', 'East Ithaca, N.Y.'), ('Geneva, N.Y.', 'Romulus, N.Y.'), ('Buffalo, N.Y.', 'Niagara Falls, N.Y.'), ('Depew, N.Y.', 'Buffalo, N.Y.'), ('Niagara Falls, N.Y.', 'Buffalo, N.Y.'),
         ('Buffalo, N.Y.', 'Depew, N.Y.'))
LINES = [('t001w', 'New York – Bethlehem – Wilkes-Barre – Ithaca – Geneva – Buffalo', 'to Buffalo'),
         ('t001e', 'Buffalo – Geneva – Ithaca – Wilkes-Barre – Bethlehem – New York', 'to New York'),
         ('t001wm', 'New York – Bethlehem – Wilkes-Barre – Geneva – Buffalo (The Maple Leaf)', 'to Buffalo'),
         ('t001em', 'Buffalo – Geneva – Wilkes-Barre – Bethlehem – New York (The Maple Leaf)', 'to New York'),
         ('t001r', 'Rochester Junction – Rochester', 'to Rochester'), ('t001re', 'Rochester – Rochester Junction', 'to Rochester Junction'),
         ('t002', 'Lehighton – Mauch Chunk – Hazleton (Hazleton Branch)', 'to Hazleton'), ('t002e', 'Hazleton – Mauch Chunk – Lehighton (Hazleton Branch)', 'to Lehighton'),
         ('t003', 'Ithaca – Auburn (Auburn and Ithaca Branch)', 'to Auburn'), ('t003e', 'Auburn – Ithaca (Auburn and Ithaca Branch)', 'to Ithaca'),
         ('t001f', 'Flemington – Flemington Junction (Flemington Branch)', 'to Flemington Junction'), ('t001fe', 'Flemington Junction – Flemington (Flemington Branch)', 'to Flemington'),
         ('t005', 'East Ithaca – Cortland – Canastota (Cortland Branch)', 'to Canastota'), ('t005e', 'Canastota – Cortland – East Ithaca (Cortland Branch)', 'to East Ithaca')]
SRC = 'Lehigh Valley, Official Guide, May 1948 (tables dated April 25, 1948)'
SPECS = [dict(key='lv_' + stem, rail='lv', graph='sk:lv', legs=[dict(csv=os.path.join('timetables_lv', 'lv_' + stem + '.csv'))], dirs=[d, d], short='LV', label='Lehigh Valley',
              long=lg, src=SRC, cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time printed; shown in Pacific time, three hours earlier.',
              names={}, notes={}, via=(), noplace=(), force=FORCE, ends=True, realends=True) for stem, lg, d in LINES]
if __name__ == '__main__':
    if os.environ.get('LV_DRY'):
        for s in SPECS:
            if os.environ['LV_DRY'] in ('1', s['key']):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', s['key'], e)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp))
        V['lines'] = [L for L in V['lines'] if not L['key'].startswith('lv_')]; open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'LV' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['LV', 'Lehigh Valley Railroad', 'https://en.wikipedia.org/wiki/Lehigh_Valley_Railroad', 'America/Vancouver', 'en', ''])
