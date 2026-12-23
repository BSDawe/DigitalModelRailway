"""Boston & Maine (Brendan, 18 Dec 2026): Official Guide, May 1948, pages 100 - 107 (tables dated April 25, 1948; private repo scans/og1948_bm/), transcribed in
timetables_bm/ (tools/bm_gen.py writes the CSVs). Track: Brendan's Mississippi Rails Boston__Maine.kmz (tools/bm_import.py -> traces/bm/bm.geojson, own bm), plus the New
York Central's Troy - Albany line already on the map (owner none) for the Troy - Albany legs of Table 6.
Stations: shared with the lines on the map where they are the same station (North Station, Lowell, Nashua, Manchester, Concord, Haverhill, Lawrence, Exeter, Dover, Portland
Union Station, Troy and Albany Union Stations, Springfield); the rest at U.S. Cities points moved onto the track (within 2.5 km), otherwise by printed mileage.
The Maine Central, Central Vermont and CP through trains run as B&M trains here and are handed off at Portland and Concord (handoffs.py at assembly).
Eastern Standard Time, shown on the Pacific clock (three hours earlier)."""
import csv, json, math, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=42 +lat_2=44 +lon_0=-71.5 +lat_0=43 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['bm'] = dict(kind='BX', label='Boston & Maine', own='bm', agency='BM', color='1F4E9C', pfx='BM')
G = json.load(open(os.path.join(HERE, 'traces', 'bm', 'bm.geojson')))
ALLP = [tuple(p) for f in G['features'] for p in f['geometry']['coordinates']]
V = json.load(open(os.path.join(HERE, 'viz_data.json')))
def _slice(key, a, b):
    r = next(L for L in V['lines'] if L['key'] == key)['route']
    i, j = (min(range(len(r)), key=lambda k: (r[k][0] - q[0]) ** 2 + (r[k][1] - q[1]) ** 2) for q in (a, b))
    return r[min(i, j):max(i, j) + 1]
_TA = next(L for L in V['lines'] if L['key'] == 'nycust086')['route']           # Troy - Albany (NYC; the D&H line does not reach Albany Union Station's point)
import build as _build
_ONP = _build.load_part('on_build')['lines_set']                   # on_build's lines as built (before the assembly handoffs cut them)
_TR = _ONP['onrut001']['route']
_CV = _ONP['oncn051n']['route']           # the CV Ambassador line (New York - White River Jct.; from on_build's part, uncut), for the CV's Connecticut River track           # Troy Union Station - the B&M (the Rutland's route)
MAP = {}
for L in list(_ONP.values()) + V['lines']:
    if L['key'].startswith('bm_'): continue
    for s in L['stations']: MAP.setdefault(s['gid'], (s['lon'], s['lat']))
SHARE = {'Boston, Mass.': 'CP_BOSTON_NORTH', 'Lowell, Mass.': 'CP_LOWELL_MASS', 'Nashua (Union Station), N.H.': 'CP_NASHUA_N_H', 'Manchester, N.H.': 'CP_MANCHESTER_N_H',
         'Concord, N.H.': 'CP_CONCORD_N_H', 'Haverhill, Mass.': 'MEC_HAVERHILL_MASS', 'Lawrence, Mass.': 'MEC_LAWRENCE_MASS', 'Exeter, N.H.': 'MEC_EXETER_N_H',
         'Dover, N.H.': 'MEC_DOVER_N_H', 'Portland, Me.': 'MEC_PORTLAND_UNION_ME', 'Troy, N.Y.': 'DH_TROY_N_Y', 'Albany, N.Y.': 'DH_ALBANY_N_Y',
         'Springfield, Mass.': 'CN_SPRINGFIELD_MASS', 'Woodsville, N.H.': 'CP_WOODSVILLE_N_H', 'Plymouth, N.H.': 'CP_PLYMOUTH_N_H',
         'Littleton and Bethlehem, N.H.': 'MEC_LITTLETON_AND_BETHLEHEM_ME', 'Whitefield, N.H.': 'MEC_WHITEFIELD_ME', 'Fabyan-Bretton Woods, N.H.': 'MEC_FABYAN_BRETTON_WOODS_ME',
         'White River Jct., Vt.': 'CP_WHITE_RIVER_JUNCTION_VT', 'Wells River, Vt.': 'CP_WELLS_RIVER_VT',
         'Brattleboro, Vt.': 'CN_BRATTLEBORO_VT', 'Bellows Falls, Vt.': 'CN_BELLOWS_FALLS_VT', 'Windsor, Vt.': 'CN_WINDSOR_VT', 'East Northfield, Mass.': 'CN_EAST_NORTHFIELD_MASS',
         'Worcester, Mass.': 'NYC_WORCESTER_MASS', 'North Bennington, Vt.': 'RUT_NORTH_BENNINGTON_VT',
         'Sanbornville, N.H.': 'MEC_SANBORNVILLE_ME', 'Conway, N.H.': 'MEC_CONWAY_ME', 'North Conway, N.H.': 'MEC_NO_CONWAY_ME',
         'Intervale, N.H.': 'MEC_INTERVALE_ME'}
ST = {'Mass.': 'MA', 'N.H.': 'NH', 'Me.': 'ME', 'N.Y.': 'NY', 'Vt.': 'VT'}
CITY = {}
for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))):
    if r['STATE_CODE'] in ST.values(): CITY[(r['CITY'].lower(), r['STATE_CODE'])] = (float(r['LONGITUDE']), float(r['LATITUDE']))
def _snap(q):
    kx = math.cos(math.radians(q[1])); p = min(ALLP, key=lambda a: ((a[0] - q[0]) * kx) ** 2 + (a[1] - q[1]) ** 2)
    return p, math.hypot((p[0] - q[0]) * kx * 111320, (p[1] - q[1]) * 110540)
def _split(name):
    m = re.match(r'(.*?)(?: \((.*)\))?, (Mass\.|N\.H\.|Me\.|N\.Y\.|Vt\.)$', name); return (m.group(1), ST[m.group(3)]) if m else (name, '')
NOPT = {'Malden', 'Wilmington', 'Waltham', 'Hoosick Falls', 'Eagle Bridge', 'Johnsonville', 'Beverly', 'Cambridge', 'Littleton', 'Shirley', 'Holyoke', 'Northampton', 'Whately',
        'Williamstown', 'Kennebunk', 'Old Orchard Beach', 'North Berwick', 'Hampton', 'North Billerica', 'Ashland', 'Rumney', 'Sugar Hill', 'Jefferson', 'Randolph', 'Warren', 'Canaan', 'Bradford', 'Charlestown', 'Ashuelot', 'Warner', 'Newbury', 'Hinsdale', 'Somersworth', 'Milton', 'Mt. Whittier', 'Union', 'Ossipee'}   # town points far from (or ambiguous between) lines: by printed mileage
HAND = {'Hamilton and Wenham, Mass.': 'hamilton'}
HANDPT = {'Salem, Mass.': (-70.8962, 42.5244), 'Peabody, Mass.': (-70.9285, 42.5265), 'Wakefield, Mass.': (-71.0756, 42.5020),
          'North Adams, Mass.': (-73.113728, 42.697061), 'Waltham, Mass.': (-71.234847, 42.374425),
          'Claremont Junction, N.H.': (-72.3790, 43.3770), 'Peterboro, N.H.': (-71.9530, 42.8785), 'Rochester, N.H.': (-70.9757, 43.3043),
          'Wakefield Junction, Mass.': (-71.0721225, 42.4981176), 'South Acton, Mass.': (-71.4580, 42.4605),
          'Winchester Highlands, Mass.': (-71.146341, 42.469482)}   # the trace's Wakefield Jct. end; South Acton Claude's   # Claude's approximate points (moved onto the track)   # North Adams Union Station, B&M owner, NYC tenant (Brendan, 18 Dec 2026)     # Salem station (Claude's approximate point, moved onto the track)
def place(name):
    if name in HANDPT: p, d = _snap(HANDPT[name]); return (p[0], p[1], 'hand', 400)
    if name in HAND: n, st = HAND[name], 'MA'; p, d = _snap(CITY[(n, st)]); return (p[0], p[1], 'hand', 400)
    if name in SHARE and SHARE[name] in MAP: q = MAP[SHARE[name]]; return (q[0], q[1], 'hand', 400)
    n, st = _split(name); q = CITY.get((n.lower(), st))
    if not q or n in NOPT: return None
    p, d = _snap(q)
    return (p[0], p[1], 'hand', 400) if d < 2500 else None
ab_lines.EXT_PLACE['bm'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] != 'bm': return _G0(k, d)
        if k[1] in SHARE: return SHARE[k[1]]
        n, st = _split(k[1]); return 'BM_' + re.sub(r'\W+', '_', n.upper()).strip('_') + '_' + st
ab_lines.EXT_GID = _G()
_FIDN = []   # feature name by add() call (the graph's fid order)
def _feed(add0):
    def add(pts, w, src, own, name=''):
        _FIDN.append(name); add0(pts, w, src, own)
    add(ab_lines._xy([[-73.3542371, 42.902962], [-73.3542296, 42.9029401]]), 1.0, 'b', 'bm')   # the two Hoosick Falls pieces of the trace meet here
    add(ab_lines._xy([[-73.6882412, 42.7343877], [-73.68649, 42.731684]]), 1.0, 'b', 'bm')     # the trace's Troy end to Troy Union Station (Claude's join, about 330 m)
    for f in G['features']:
        if f['properties']['name'] == 'Portland, ME to ME/NH State Line': continue
        if f['properties']['name'] == 'Andover & Wilmington RR': continue   # the main line's old alignment at Andover, abandoned 1848 (Brendan, 19 Dec 2026)
        if f['properties']['name'] == 'Lowell MA to Lawrence MA': continue   # the Lowell & Lawrence, abandoned before 1944 (Brendan, 19 Dec 2026)
        add(ab_lines._xy(f['geometry']['coordinates']), f['properties']['w'], 'b' if f['properties']['w'] <= 1.1 else 't', 'bm', f['properties']['name'])
    add(ab_lines._xy([p[:2] for p in _TA]), 1.0, 'b', 'none')
    add(ab_lines._xy([p[:2] for p in _TR if p[2] < 30000]), 1.0, 'b', 'none')
    # the Central Vermont's own track on the Connecticut River line (White River Jct. - Windsor, Brattleboro - East Northfield), from its Ambassador line: B&M trains
    # run over it; drawn in the CV's colour since the CV lines are cut back at assembly (handoffs.py)
    add(ab_lines._xy([[-71.068764, 42.500305], [-71.0721225, 42.4981176]]), 1.0, 'b', 'bm')   # Wakefield Jct.: the Danvers branch trace's end to the Western Route (370 m, Claude's)
    # the Rutland's New York route between Troy and North Bennington: B&M track (Table 26), the Hoosick Jct. - North Bennington branch missing from the trace
    add(ab_lines._xy([q[:2] for q in _TR if 239000 <= q[2] <= 292800]), 1.0, 'b', 'bm')
    for a, b in ((210.6, 22624.7), (101263.4, 118283.9)):
        pts = [q[:2] for q in _CV if a - 1 <= q[2] <= b + 1]
        if len(pts) > 1: add(ab_lines._xy(pts), 1.0, 'b', 'cn')
# crossings that are not junctions: the ties the graph makes between lines within 150 m are taken out around these points (lon, lat, radius m)
FLYOVER = [(-71.277264, 42.375578, 250, 'Boston to Fitchburg MA', 'North Cambridge Jct to Jefferson MA')]   # Waltham: the Central Massachusetts over the Fitchburg (Brendan, 20 Dec 2026)
def _bm_graph():
    _FIDN.clear()
    G, nodes, tree = ab_lines.make_graph(_feed, tie_end=300, tie_loose=150, tie_each=True)
    import math, numpy as np
    from scipy.spatial import cKDTree
    def names(n): return {_FIDN[a['fid'] - 1] for _, _, a in G.edges(n, data=True) if a.get('src') != 'join' and a.get('fid')}
    for lon, lat, r, na, nb in FLYOVER:
        c = ab_lines._xy([[lon, lat]])[0]; cut = []
        for u, v, a in G.edges(data=True):
            if a.get('src') != 'join' or min(math.dist(u, c), math.dist(v, c)) > r: continue
            nu, nv = names(u), names(v)
            if (na in nu and nb in nv) or (nb in nu and na in nv): cut.append((u, v))
        G.remove_edges_from(cut); print('flyover', na, '/', nb, len(cut), 'ties cut')
    nodes = list(G.nodes)
    return (G, nodes, cKDTree(np.array(nodes)))
ab_lines.EXT_GRAPH['sk:bm'] = _bm_graph
import handoffs
ab_lines.IGNORE_DRAWN |= set(handoffs.HANDOFF) | set(handoffs.MID)   # the MEC / CV / CP lines are cut back to Portland and Concord at assembly: the B&M draws its own track
SKIP = {}   # since Version 425 the Boston legs of the MEC / CV / CP through trains are B&M trains, handed off at Portland and Concord (handoffs.py; Brendan, 18 Dec 2026)
FORCE = (('Whitefield, N.H.', 'Fabyan-Bretton Woods, N.H.'), ('Lowell, Mass.', 'Lawrence, Mass.'), ('Troy, N.Y.', 'Albany, N.Y.'),  ('Melrose, Mass.', 'Reading, Mass.'), ('Durham, N.H.', 'Dover, N.H.'), ('Hamilton and Wenham, Mass.', 'Ipswich, Mass.'),
         ('North Hampton, N.H.', 'Portsmouth, N.H.'), ('Salem, Mass.', 'Danvers, Mass.'))
LINES = [('t006w', 'Boston – Fitchburg – Greenfield – Troy – Albany', 'to Troy'), ('t006e', 'Albany – Troy – Greenfield – Fitchburg – Boston', 'to Boston'),
         ('t007w', 'Boston – Lowell – Nashua – Concord', 'to Concord'), ('t007e', 'Concord – Nashua – Lowell – Boston', 'to Boston'),
         ('t007ws', 'Boston – Lowell – Concord (Sundays)', 'to Concord'), ('t007es', 'Concord – Lowell – Boston (Sundays)', 'to Boston'),
         ('t008w', 'Boston – Haverhill – Dover – Portland', 'to Portland'), ('t008e', 'Portland – Dover – Haverhill – Boston', 'to Boston'),
         ('t011w', 'Boston – Salem – Portsmouth – Portland', 'to Portland'), ('t011e', 'Portland – Portsmouth – Salem – Boston', 'to Boston'),
         ('t012w', 'Boston – Lynn – Salem – Beverly', 'outbound'), ('t012e', 'Beverly – Salem – Lynn – Boston', 'to Boston'),
         ('t014', 'Boston – Salem – Danvers', 'to Danvers'), ('t014e', 'Danvers – Salem – Boston', 'to Boston'),
         ('t017w', 'Springfield – Northampton – Greenfield', 'to Greenfield'), ('t017e', 'Greenfield – Northampton – Springfield', 'to Springfield'),
         ('t036', 'Boston – Beverly – Gloucester – Rockport', 'to Rockport'), ('t036e', 'Rockport – Gloucester – Beverly – Boston', 'to Boston'),
         ('t037', 'Lawrence – Derry – Manchester', 'to Manchester'), ('t037e', 'Manchester – Derry – Lawrence – Boston', 'to Lawrence'),
         ('t038', 'Concord – Manchester – Rockingham – Portsmouth', 'to Portsmouth'), ('t038e', 'Portsmouth – Rockingham – Manchester – Concord', 'to Concord'),
         ('t019', 'Concord – Laconia – Plymouth – Woodsville', 'to Woodsville'), ('t019e', 'Woodsville – Plymouth – Laconia – Concord', 'to Concord'),
         ('t019b', 'Woodsville – Littleton – Whitefield – Berlin', 'to Berlin'), ('t019be', 'Berlin – Whitefield – Littleton – Woodsville', 'to Woodsville'),
         ('t019f', 'Woodsville – Littleton – Whitefield – Fabyan', 'to Fabyan'), ('t019fe', 'Fabyan – Whitefield – Littleton – Woodsville', 'to Woodsville'),
         ('t019g', 'Woodsville – Whitefield – Lancaster', 'to Lancaster'), ('t019ge', 'Lancaster – Whitefield – Woodsville', 'to Woodsville'),
         ('t022', 'Concord – Franklin – Lebanon – White River Jct.', 'to White River Jct.'), ('t022e', 'White River Jct. – Lebanon – Franklin – Concord', 'to Concord'),
         ('t016', 'Springfield – Brattleboro – Bellows Falls – White River Jct.', 'to White River Jct.'), ('t016e', 'White River Jct. – Bellows Falls – Brattleboro – Springfield', 'to Springfield'),
         ('t016b', 'White River Jct. – Wells River – Woodsville', 'to Woodsville'), ('t016be', 'Woodsville – Wells River – White River Jct.', 'to White River Jct.'),
         ('t020', 'East Northfield – Hinsdale – Keene', 'to Keene'), ('t020e', 'Keene – Hinsdale – East Northfield', 'to East Northfield'),
         ('t023', 'Concord – Newport – Claremont Junction', 'to Claremont Junction'), ('t023e', 'Claremont Junction – Newport – Concord', 'to Concord'),
         ('t026', 'Troy – Eagle Bridge – North Bennington', 'to North Bennington'), ('t026e', 'North Bennington – Eagle Bridge – Troy', 'to Troy'),
         ('t027', 'Worcester – Gardner – Winchendon – Peterboro', 'to Peterboro'), ('t027e', 'Peterboro – Winchendon – Gardner – Worcester', 'to Worcester'),
         ('t028', 'Boston – Fitchburg – Keene – Bellows Falls – White River Jct.', 'to White River Jct.'), ('t028e', 'White River Jct. – Bellows Falls – Keene – Fitchburg – Boston', 'to Boston'),
         ('t030', 'Worcester – Ayer – Lowell – Lawrence', 'to Lowell'), ('t030e', 'Lawrence – Lowell – Ayer – Worcester', 'to Worcester'),
         ('t284e', 'Worcester – Lowell – Dover – Portland', 'to Portland'), ('t284w', 'Portland – Dover – Lowell – Worcester', 'to Worcester'), ('t284p', 'Lowell – Concord – Plymouth', 'to Plymouth'), ('t284pe', 'Plymouth – Concord – Lowell', 'to Lowell'),
         ('t033', 'Boston – Dover – Rochester – Sanbornville – Conway – Intervale', 'to Intervale'), ('t033e', 'Intervale – Conway – Sanbornville – Rochester – Dover – Boston', 'to Boston'),
         ('t033w', 'Rochester – Sanbornville – Wolfeboro', 'to Wolfeboro'), ('t033we', 'Wolfeboro – Sanbornville', 'to Sanbornville'),
         # the B&M's April 1949 public timetable, for lines the May 1948 Guide prints no schedule for (Brendan, 18 Dec 2026)
         ('n038', 'Boston – Wakefield Jct. – Danvers – Topsfield', 'to Topsfield'), ('n038e', 'Topsfield – Danvers – Wakefield Jct. – Boston', 'to Boston'),
         ('n039e', 'Marblehead – Salem – Boston', 'to Boston'),
         ('n041', 'Boston – Saugus – Lynn', 'to Lynn'), ('n041e', 'Lynn – Saugus – Boston', 'to Boston'),
         ('n042', 'Boston – Medford', 'to Medford'), ('n042e', 'Medford – Boston', 'to Boston'),
         ('n049', 'Boston – Lynn – Swampscott – Marblehead', 'to Marblehead'), ('n049e', 'Marblehead – Swampscott – Lynn – Boston', 'to Boston'),
         ('n066', 'Boston – Arlington – Lexington – Bedford', 'to Bedford'), ('n066e', 'Bedford – Lexington – Arlington – Boston', 'to Boston'),
         ('n067', 'Boston – Winchester – Stoneham', 'to Stoneham'), ('n067e', 'Stoneham – Winchester – Boston', 'to Boston'),
         ('n076', 'Boston – Waltham – Hudson – Clinton – Lancaster', 'to Lancaster'), ('n076e', 'Lancaster – Clinton – Hudson – Waltham – Boston', 'to Boston'),
         ('n077', 'South Acton – Maynard', 'to Maynard'), ('n077e', 'Maynard – South Acton', 'to South Acton')]
def _cols(stem):
    cols = [l.split()[1][4:] for l in open(os.path.join(HERE, 'timetables_bm', 'bm_' + stem + '.csv')) if l.startswith('#train')]
    return [c for c in cols if not any(c == s for s in SKIP.get(stem, ()))] if stem in SKIP else None
SRC = 'Boston & Maine, Official Guide, May 1948 (tables dated April 25, 1948)'
SRC49 = 'Boston & Maine public timetable, April 24, 1949 (Wikimedia Commons), standing in for 1948 where the May 1948 Official Guide prints no schedule'
SPECS = [dict(key='bm_' + stem, rail='bm', graph='sk:bm', legs=[dict(csv=os.path.join('timetables_bm', 'bm_' + stem + '.csv'))], dirs=[d, d], short='B&M', label='Boston & Maine',
              long=lg, src=(SRC49 if stem.startswith('n') else SRC), cols=_cols(stem), shift=-10800, tzrows=True, tznote=' Eastern Standard Time printed; shown in Pacific time, three hours earlier.',
              names={}, notes={}, via=(), noplace=(), force=FORCE, ends=True, realends=True) for stem, lg, d in LINES]
if __name__ == '__main__':
    if os.environ.get('BM_DRY'):
        for s in SPECS:
            if os.environ['BM_DRY'] in ('1', s['key']):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', s['key'], e)
    else:
        vp = os.path.join(HERE, 'viz_data.json')
        V['lines'] = [L for L in V['lines'] if not L['key'].startswith('bm_')]; open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'BM' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['BM', 'Boston and Maine Railroad', 'https://en.wikipedia.org/wiki/Boston_and_Maine_Railroad', 'America/Vancouver', 'en', ''])
