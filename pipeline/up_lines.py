"""Union Pacific system (Brendan, 2 Dec 2026): track graph and station places for the ab_lines.py machinery. A helper, imported by up_build.py (its own process: the
projection is switched here, to a Lambert conformal conic for the West, parallels 37 and 45 N, central meridian 108 W).

Track: traces/up/up_mw.geojson (tools/up_import.py: Mississippi Rails' Union Pacific KMZ, with the trackage rights over the Santa Fe, Daggett - San Bernardino - Riverside,
drawn in UP colours for now), and the track of lines already on the map near the stations the UP shares (Spokane, Omaha, Kansas City, the Palouse).
Stations, in order: a point given by hand (HAND: the union stations at Los Angeles, Ogden and Denver, Brendan 2 Dec 2026); a station already on the map (SHARE); the end
of a KMZ piece named for the place; the town in the U.S. Cities Database (the track nearest the town's point, within 3.5 km); else by printed mileage.
Stop ids: UP_<NAME>_<STATE>, so Lincoln, Nebr. is not another Lincoln."""
import csv, json, math, os, re, unicodedata
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=37 +lat_2=45 +lon_0=-108 +lat_0=41 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform
ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['upmw'] = dict(kind='u', label='Union Pacific', own='up', agency='UP', color='C9A227', pfx='UP')
ab_lines.RAILS['spmw'] = dict(kind='SP', label='Southern Pacific', own='sp', agency='SP', color='B22234', pfx='SP')     # the Pacific Electric red (Brendan, 15 Dec 2026; was Black Widow charcoal, 2 Dec 2026)
ab_lines.RAILS['spme'] = dict(ab_lines.RAILS['spmw'])      # the eastbound SP line: its own track (paired track, Donner) and its own stations on the WP track
ab_lines.TZ_SHIFT['D'] = -3600      # California Daylight Saving time, as the SP prints it from Sparks west (Table 15): shown in Pacific Standard time
STATES = {'Ill.': 'IL', 'Nebr.': 'NE', 'Neb.': 'NE', 'Kan.': 'KS', 'Kans.': 'KS', 'Mo.': 'MO', 'Iowa': 'IA', 'Colo.': 'CO', 'Wyo.': 'WY', 'Utah': 'UT', 'Idaho': 'ID', 'Mont.': 'MT',
          'Nev.': 'NV', 'Calif.': 'CA', 'Ore.': 'OR', 'Wash.': 'WA', 'Ariz.': 'AZ'}
_RX = re.compile(r'^(.*?),\s*(' + '|'.join(re.escape(k) for k in STATES) + r')$')
def split(name):
    m = _RX.match(name)
    return (m.group(1), STATES[m.group(2)]) if m else (name, '')
def canon(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower().replace('(', ' ').replace(')', ' ')
    n = n.replace("'", '').replace('.', '').replace('junction', 'jct').replace('junc', 'jct')
    n = re.sub(r'\bsaint\b', 'st', n); n = n.replace('jcttion', 'jct').replace('jctt', 'jct')
    return re.sub(r'\s+', ' ', n).strip()
# ---------------------------------------------------------------- track
BOXES = [(-112.72, -112.47, 45.95, 46.03), (-87.70, -87.62, 41.87, 41.92), (-117.50, -117.30, 47.60, 47.70), (-96.00, -95.80, 41.20, 41.30), (-94.70, -94.50, 39.05, 39.15)]       # Spokane, Omaha - Council Bluffs, Kansas City
def _map_pieces():
    out = []
    for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
        if L['key'].startswith('upmw') or L.get('water') or L.get('ocean'): continue
        c = [p[:2] for p in L['route']]
        for x0, x1, y0, y1 in BOXES:
            cur = []
            for p in c:
                if x0 < p[0] < x1 and y0 < p[1] < y1: cur.append(p)
                elif cur:
                    if len(cur) > 1: out.append(cur)
                    cur = []
            if len(cur) > 1: out.append(cur)
    return out
def _graph():
    def feed(add):
        for f in json.load(open(os.path.join(HERE, 'traces', 'up', 'up_mw.geojson')))['features']:
            pr = f['properties']
            own = 'np' if 'Trackage Rights on NP' in pr.get('folder', '') else None
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', own)
        for f in json.load(open(os.path.join(HERE, 'traces', 'up', 'slc_approach.geojson')))['features']:   # Brendan's Salt Lake City station approach (2 Dec 2026)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
        for f in json.load(open(os.path.join(HERE, 'traces', 'up', 'la_union_access.geojson')))['features']:   # Brendan's UP access to Los Angeles Union Station (2 Dec 2026)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
        for fn in ('cnw_overland.geojson', 'council_bluffs_connector.geojson'):   # the C&NW, Chicago - Council Bluffs (tools/cnw_import.py; Brendan's connector)
            for f in json.load(open(os.path.join(HERE, 'traces', 'cnw', fn)))['features']:
                add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'cnw')
        for fn in ('sp_overland.geojson', 'benicia_bridge.geojson'):     # the Southern Pacific, Ogden - Oakland Pier (tools/sp_import.py; Brendan's Benicia bridge): SP track
            for f in json.load(open(os.path.join(HERE, 'traces', 'sp', fn)))['features']:
                add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'sp')
        for f in json.load(open(os.path.join(HERE, 'traces', 'up', 'up_links.geojson')))['features']:   # short gaps in the KMZ, and estimated links (dashed)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'est' if f['properties'].get('est') else None)
        for f in json.load(open(os.path.join(HERE, 'traces', 'kct', 'kct.geojson')))['features'][:1]:     # the Kansas City Terminal, Armstrong - Union Station: into the station from the west (Brendan, 22 Dec 2026)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'union')
        for c in _map_pieces(): add(ab_lines._xy(c), 1.05, 'b', 'none')
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:upmw'] = _graph()
# The Southern Pacific lines (Table 15), one graph each way (Brendan, 2 Dec 2026). Roseville - Lucin: NTAD (tools/sp_ntad_import.py), with directional running: Weso - Alazon
# westbound on the former SP, eastbound on the former Western Pacific; over Donner eastbound on the 1925 line, westbound through Summit Tunnel No. 1 (Brendan's trace).
# Elsewhere Mississippi Rails' line, but across Great Salt Lake the Lucin Cutoff trestle (Brendan's trace) in place of the later causeway the KMZ follows.
NTAD_W, NTAD_E = -121.2726, -113.8222   # the Mississippi Rails line is left out between these longitudes (NTAD has it: from its west end at Roseville to its east end near Lucin)
CAUSEWAY = (-112.7617, -112.5229)
SAC_CUT = (-121.5049340, -121.4914470, 38.57, 38.60)     # Mississippi Rails points replaced by Brendan's Sacramento station track (traces/sp/sp_sacramento.geojson)
PIER_W = -122.3103                                       # ... and west of here at Oakland Pier by his north and pier tracks (oakland_pier_north, oakland_pier_link, oakland_pier)
def _mr_cut(run):
    """a Mississippi Rails run with the stretches Brendan's Sacramento and Oakland Pier tracks replace cut out, ended exactly at their ends"""
    out = [run]
    if any(SAC_CUT[0] < x < SAC_CUT[1] and SAC_CUT[2] < y < SAC_CUT[3] for x, y in run): out = [r for o in out for r in _clip(o, SAC_CUT[0], SAC_CUT[1])]
    if any(x < PIER_W and 37.80 < y < 37.815 for x, y in run): out = [r for o in out for r in _clip(o, -180.0, PIER_W)]
    return out        # the Mississippi Rails points between the ends of Brendan's trestle trace
def _sp_graph(d):
    def feed(add):
        T = lambda *a: json.load(open(os.path.join(HERE, 'traces', *a)))['features']
        for f in T('sp', 'sp_overland.geojson'):
            run = []
            for p in f['geometry']['coordinates'] + [None]:
                if p is not None and not (NTAD_W < p[0] < NTAD_E) and not (CAUSEWAY[0] < p[0] < CAUSEWAY[1] and 41.1 < p[1] < 41.3): run.append(p); continue
                if len(run) > 1:
                    for r in _mr_cut(run): add(ab_lines._xy(r), 1.0, 'b', 'sp')
                run = []
        for fn in ('benicia_bridge.geojson', 'lucin_trestle.geojson', 'sp_sacramento.geojson', 'oakland_pier.geojson', 'oakland_pier_north.geojson', 'oakland_pier_link.geojson'):
            for f in T('sp', fn): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'sp')
        for f in T('sp', 'sp_ntad.geojson'):
            if f['properties']['dir'] in ('b', d): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'n', f['properties']['own'])
        if d == 'e':
            for f in T('sp', 'wp_carlin.geojson') + T('sp', 'wp_elko.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'wp')
        if d == 'w':
            for f in T('sp', 'sp_elko.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'sp')
            for f in T('sp', 'summit_tunnel_1.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'sp')
        for f in T('sp', 'sp_links.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'est' if f['properties'].get('est') else 'sp')
        for f in T('up', 'up_links.geojson'):        # Ogden
            if not f['properties'].get('est'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
        for f in T('up', 'up_mw.geojson'):           # the UP at Ogden, to Union Station
            c = f['geometry']['coordinates']
            if any(-112.1 < x < -111.9 and 41.15 < y < 41.3 for x, y in c): add(ab_lines._xy(c), 1.0, 'b', 'up')
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:spw'] = _sp_graph('w')
ab_lines.EXT_GRAPH['sk:spe'] = _sp_graph('e')
# ---------------------------------------------------------------- places
dmsx = lambda d, m, s: d + m / 60 + s / 3600
HAND = {
        ('menan', 'ID'): (-112.0020, 43.7240, 'Menan: where the pieces from Ucon and to Egin meet (Claude, 24 Dec 2026)'), ('iona', 'ID'): (-111.9240, 43.5180, 'Iona, on the branch from Orvin (Claude, 24 Dec 2026, approximate)'),
        ('kansas city', 'KS'): (-94.616594, 39.090520, 'Kansas City, Kan.: a stop of its own in Table 6, on the Kansas City Terminal two printed miles from Union Station (Claude, 22 Dec 2026, approximate)', 300),
        ('garfield', 'UT'): (-112.18828, 40.72876, 'on the Leamington Cutoff (via Tooele) by printed miles from Salt Lake City (Claude, 7 Dec 2026: the through trains ran this way, Brendan)'),
        ('warner', 'UT'): (-112.33703, 40.51079, 'on the Leamington Cutoff (via Tooele) by printed miles from Salt Lake City (Claude, 7 Dec 2026: the through trains ran this way, Brendan)'),
        ('stockton', 'UT'): (-112.3669, 40.44452, 'on the Leamington Cutoff (via Tooele) by printed miles from Salt Lake City (Claude, 7 Dec 2026: the through trains ran this way, Brendan)'),
        ('st. john', 'UT'): (-112.41176, 40.35125, 'on the Leamington Cutoff (via Tooele) by printed miles from Salt Lake City (Claude, 7 Dec 2026: the through trains ran this way, Brendan)'),
        ('faust', 'UT'): (-112.38317, 40.16607, 'on the Leamington Cutoff (via Tooele) by printed miles from Salt Lake City (Claude, 7 Dec 2026: the through trains ran this way, Brendan)'),
        ('lofgreen', 'UT'): (-112.2981, 40.0168, 'on the Leamington Cutoff (via Tooele) by printed miles from Salt Lake City (Claude, 7 Dec 2026: the through trains ran this way, Brendan)'),
        ('passenger line', 'UT'): (-111.9302087, 40.7494154, 'the Passenger line, Salt Lake City (Mississippi Rails piece): the through trains run south of the station onto it (Brendan, 7 Dec 2026)'),
        ('los angeles', 'CA'): (-118.23525, 34.05515, 'Los Angeles Union Passenger Terminal (Brendan, 2 Dec 2026)'),
        ('ogden', 'UT'): (-111.979722, 41.220833, 'Ogden Union Station, UP and SP jointly (Brendan, 2 Dec 2026)'),
        ('salt lake city', 'UT'): (-dmsx(111, 54, 12.84), dmsx(40, 46, 9.73), 'Salt Lake City, Union Pacific station (Brendan, 2 Dec 2026: 40 46 9.73 N, 111 54 12.84 W)'),
        ('wells', 'NV'): (-dmsx(114, 57, 47.76), dmsx(41, 6, 43.72), 'Wells, the Southern Pacific depot (Brendan, 2 Dec 2026: 41 6 43.72 N, 114 57 47.76 W; the Central Pacific trace there is off, Brendan to correct)', 2500),
        ('golconda', 'NV'): (-117.4925, 40.957, 'Golconda (the town; the U.S. Cities point is 13 km east)', 1500),
        ('norden', 'CA'): (-120.3577, 39.3173, 'Norden, at the summit where the 1925 line (eastbound) leaves the line through Summit Tunnel No. 1 (westbound) (Claude: the U.S. Cities point is 4 km west)', 300),
        ('colfax', 'CA'): (-120.9530, 39.0992, 'Colfax, the SP depot, now the Amtrak station (Claude, 1 Jan 2027: the town point is a mile south)', 300),
        ('newcastle', 'CA'): (-121.1345, 38.8760, 'Newcastle, in the town by the double-track tunnel (Claude, 1 Jan 2027, approximate: the U.S. Cities point is a mile east)', 300),
        ('alazon', 'NV'): (-115.0284896, 41.1335577, 'Alazon, the east end of the paired track, where the eastbound (former WP) track joins (NTAD)', 300),
        ('davis', 'CA'): (-121.737733, 38.543093, 'Davis, Southern Pacific station on the main line beside the depot at 2nd and H Streets, by the Woodland branch junction (Brendan, 2 Dec 2026; the depot is the Amtrak station today)'),
        ('oakland pier', 'CA'): (-(122 + 19 / 60 + 49.43 / 3600), 37 + 48 / 60 + 31.76 / 3600, 'Oakland Pier station, Southern Pacific (Brendan, 3 Dec 2026: 37 48 31.76 N, 122 19 49.43 W)'),
        ('sacramento', 'CA'): (-(121 + 30 / 60 + 1.88 / 3600), 38 + 35 / 60 + 3.42 / 3600, 'Sacramento, the SP station (Brendan, 3 Dec 2026: 38 35 3.42 N, 121 30 1.88 W)', 300),
        ('denver', 'CO'): (-dmsx(105, 0, 2.24), dmsx(39, 45, 12.88), 'Denver Union Station, Denver Union Terminal Railway (Brendan, 2 Dec 2026: 39 45 12.88 N, 105 00 02.24 W)')}
# Auburn, Calif.: a station on each line (1 Jan 2027). Westbound: the SP depot of 1902 on the original line, 601 Lincoln Way (38 54.146 N, 121 3.961 W, Historical Marker Database).
# Eastbound: the Harriman line at Nevada Street, where the Amtrak station is today (38.903725 N, 121.083353 W).
AUBURN = {False: (-121.06602, 38.90243), True: (-121.083353, 38.903725)}
SHARE = {('chicago', 'IL'): 'CP_CHICAGO', ('omaha', 'NE'): 'MILW_OMAHA_NE', ('kansas city', 'MO'): 'MILW_KANSAS_CITY_MO', ('spokane', 'WA'): 'WA_SPOKANE_UNION_STATION', ('butte', 'MT'): 'BUTTE_UNION_MT', ('pendleton', 'OR'): 'UP_PENDLETON',
         ('portland', 'OR'): 'PORTLAND_UNION_STATION', ('colfax', 'WA'): 'UP_COLFAX', ('tekoa', 'WA'): 'UP_TEKOA', ('seattle', 'WA'): 'WA_SEATTLE_UNION_STATION'}
_MAPX = {}
def _map():
    if not _MAPX:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            for s in L['stations']:
                if s.get('gid'): _MAPX.setdefault(s['gid'], (s['lon'], s['lat']))
    return _MAPX
_US = {}
def _us():
    if not _US:
        for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))):
            _US.setdefault((canon(r['CITY']), r['STATE_CODE']), (float(r['LONGITUDE']), float(r['LATITUDE'])))
    return _US
ALIAS = {('coalmont', 'WY'): ('coalmont', 'CO'), ('w yellowstone', 'MT'): ('west yellowstone', 'MT')}   # names as the KMZ spells them
USALIAS = {('malad', 'ID'): ('malad city', 'ID'), ('brigham', 'UT'): ('brigham city', 'UT'),
           ('w yellowstone', 'MT'): ('west yellowstone', 'MT')}
BADANCH = {('burley', 'ID'), ('oakley', 'ID')}       # "Burley ID to Oakley ID" runs from Oakley: the pieces' names are out of order
NOTOWN = {('milliken', 'CO'), ('lemoyne', 'NE'), ('deeth', 'NV')}   # the town's point is off the 1948 line (Lemoyne: the line moved for Lake McConaughy): by mileage
FAR = {('st joseph', 'MO')}                          # St. Joseph, Mo.: no UP track across the river in the KMZ (it ends at Elwood, Kan.): a straight estimate to the town
ANCH = {}
_ST2 = '|'.join(sorted(set(STATES.values())))
def _anchors():
    """(canon name, state) -> (lon, lat): the ends of KMZ pieces named "A ST to B ST" (as milw_lines._anchors)"""
    if ANCH: return ANCH
    cand = {}
    for f in json.load(open(os.path.join(HERE, 'traces', 'up', 'up_mw.geojson')))['features']:
        m = re.match(r'^(.+?)\s+to\s+(.+)$', f['properties']['name'])
        if not m: continue
        c = f['geometry']['coordinates']; ends = (tuple(c[0]), tuple(c[-1])); keys = []
        for nm in (m.group(1), m.group(2)):
            nm = nm.strip().rstrip(',')
            if re.search(r'State Line|^\d|\bvia\b|\bPt\b|near ', nm, re.I): keys.append(None); continue
            mm = re.match(r'^(.*?),?\s+(' + _ST2 + r')$', nm)
            k = (canon(mm.group(1)), mm.group(2)) if mm else (canon(nm), '')
            keys.append(ALIAS.get(k, k))
        if keys[0] and keys[1]:
            if keys[0][1] == '' and keys[1][1]: keys[0] = (keys[0][0], keys[1][1])
            if keys[1][1] == '' and keys[0][1]: keys[1] = (keys[1][0], keys[0][1])
        for i, k in enumerate(keys):
            if k: cand.setdefault(k, []).append((ends, i, keys))
    km = lambda a, b: math.hypot((a[0] - b[0]) * 85.0, (a[1] - b[1]) * 111.0)
    seed = {}
    for k, h in HAND.items(): seed[k] = tuple(h[:2])
    for k in cand:
        g = SHARE.get(k)
        if g and g in _map(): seed[k] = _map()[g]
    for k, L in cand.items():
        if k in seed or len(L) < 2: continue
        pts = [e for ends, _, _ in L for e in ends]
        n = lambda p: sum(1 for ends, _, _ in L if min(km(p, e) for e in ends) < 2.0)
        best = max(pts, key=n)
        if n(best) > 1: ANCH[k] = best
    known = lambda k: seed.get(k) or ANCH.get(k) or _us().get(USALIAS.get(k, k))
    for _ in range(4):
        for k, L in cand.items():
            if k in ANCH or k in seed: continue
            for ends, i, keys in L:
                other = keys[1 - i]; o = known(other) if other else None
                if o: ANCH[k] = max(ends, key=lambda e: km(e, o)); break
            else:
                t = _us().get(USALIAS.get(k, k))
                if t:
                    e = min((e for ends, _, _ in L for e in ends), key=lambda e: km(e, t))
                    if km(e, t) < 4.0: ANCH[k] = e
    for k, v in seed.items(): ANCH.setdefault(k, v)
    return ANCH
SP_ST = {('wells', 'NV'), ('reno', 'NV'), ('truckee', 'CA'), ('sacramento', 'CA'), ('oakland pier', 'CA')}   # Southern Pacific stations (ids SP_..., for the SP lines to come)
def gid(name):
    n, st = split(name); c = canon(n)
    if (c, st) == ('council bluffs', 'IA'): return 'CNW_COUNCIL_BLUFFS_IA'       # the C&NW station (the Milwaukee's is MILW_COUNCIL_BLUFFS_IA)
    if (c, st) in SP_ST: return 'SP_' + re.sub(r'\W+', '_', c.upper()).strip('_') + '_' + st
    return SHARE.get((c, st)) or 'UP_' + re.sub(r'\W+', '_', c.upper()).strip('_') + (('_' + st) if st else '')
PAIRED = {'deeth', 'halleck', 'elko', 'carlin', 'palisade', 'beowawe', 'north battle mountain', 'golconda'}   # Weso - Alazon: eastbound trains on the WP track stop at the WP depot (Carlin: Brendan's WP trace through the town)
def place(name, gk='sk:upmw', east=False):
    n, st = split(name); c = canon(n)
    if east and st == 'NV' and c in PAIRED:          # the WP depot: the eastbound (WP) track nearest the SP station (the westbound line, built first)
        t = _map().get('SP_' + re.sub(r'\W+', '_', c.removeprefix('north ').upper()).strip('_') + '_' + st)
        if t:
            G, nodes, tree = ab_lines.graph(gk); d, i = tree.query(ab_lines.fwd(*t))
            if d <= 10000: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'hand', 200)
        return None
    if (c, st) == ('auburn', 'CA') and gk in ('sk:spw', 'sk:spe'): return (*AUBURN[east], 'hand', 300)
    if (c, st) in HAND: h = HAND[(c, st)]; return (h[0], h[1], 'hand', h[3] if len(h) > 3 else 700)
    m = _map().get(ab_lines.EXT_GID.get(('spmw', name)) if gk in ('sk:spw', 'sk:spe') else gid(name))    # the eastbound SP line: the westbound line's stations
    if m: return (m[0], m[1], 'map', 300)
    a = None if (c, st) in BADANCH else (_anchors().get((c, st)) or _anchors().get((c, '')))
    if a: return (a[0], a[1], 'piece end', 1500)
    if (c, st) in NOTOWN: return None
    t = _us().get(USALIAS.get((c, st), (c, st)))
    if t and (c, st) in FAR: return (t[0], t[1], 'town', 5000)
    if t:
        G, nodes, tree = ab_lines.graph(gk); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    return None
ab_lines.EXT_PLACE['upmw'] = place
ab_lines.EXT_PLACE['spmw'] = lambda n: place(n, 'sk:spw')
ab_lines.EXT_PLACE['spme'] = lambda n: place(n, 'sk:spe', True)
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] in ('spmw', 'spme'):
            n, st = split(k[1]); c = canon(n)
            if k[0] == 'spme' and st == 'NV' and c in PAIRED: return 'WP_' + re.sub(r'\W+', '_', c.upper()).strip('_') + '_' + st     # the Western Pacific depot
            if (c, st) == ('auburn', 'CA') and k[0] == 'spme': return 'SP_AUBURN_NEVADA_STREET_CA'
            if (c, st) == ('ogden', 'UT'): return gid(k[1])      # Ogden Union Station
            return 'SP_' + re.sub(r'\W+', '_', c.upper()).strip('_') + '_' + st
        return gid(k[1]) if k[0] == 'upmw' else _G0(k, d)
ab_lines.EXT_GID = _G()
# ---------------------------------------------------------------- a zone change at midnight
# UP No. 105 at Huntington, Ore.: arr. 12.20 a.m. Mountain time, lve. 11.30 p.m. Pacific time. ab_lines.trips_of counts the departure a day after the arrival, so the
# train would stand there 24 hours (Brendan's screenshot, 2 Dec 2026). Here a stand or run of more than 20 hours is taken back a day, with every later time.
_trips_of = ab_lines.trips_of
def _trips_fixed(spec, *a, **k):
    out = _trips_of(spec, *a, **k)
    if spec.get('rail') != 'upmw': return out
    for t in out:
        s = t['stops']; prev = None
        for j, st in enumerate(s):
            for f in (1, 2):
                if prev is not None and st[f] - prev > 20 * 3600:
                    for q in s[j:]:
                        for g in (1, 2):
                            if q is not st or g >= f: q[g] -= 86400
                prev = st[f]
    return out
ab_lines.trips_of = _trips_fixed
# ---------------------------------------------------------------- the Western Pacific (Brendan, 2 Dec 2026)
# Official Guide, May 1948 (table of July 6, 1947): San Francisco (ferry) - Oakland Pier (the SP's: WP trains used it in 1948, Brendan) - Sacramento - Portola - Winnemucca -
# Salt Lake City, and the Loyalton Branch. Track: tools/wp_import.py (Mississippi Rails). Weso - Alazon (paired track): as the SP trains, eastbound on the former WP track
# (NTAD TRACK 2, Brendan's Carlin trace, the WP Elko original line), westbound on the SP (NTAD TRACK 1, Brendan's Elko trace): the Guide prints SP station names for the
# westbound trains there. Oakland: the SP's Mississippi Rails line from the WP to Oakland Pier.
ab_lines.RAILS['wpmw'] = dict(kind='WP', label='Western Pacific', own='wp', agency='WP', color='EE7F2D', pfx='WP')
ab_lines.RAILS['wpme'] = dict(ab_lines.RAILS['wpmw'])
PAIR_W, PAIR_E = -117.6958307, -115.0284896     # the Weso crossover (NTAD 342476) and the east end of TRACK 2 at Alazon
OAK_BOX = (-122.345, -122.265, 37.79, 37.83)
def _clip(l, a, b):
    runs, cur = [], []
    for i, p in enumerate(l):
        if i:
            q = l[i - 1]
            for x in (a, b):
                if (q[0] - x) * (p[0] - x) < 0:
                    t = (x - q[0]) / (p[0] - q[0]); m = [x, q[1] + t * (p[1] - q[1])]
                    if a < q[0] < b: cur = [m]
                    else: cur.append(m); runs.append(cur); cur = []
        if not (a < p[0] < b): cur.append(p)
    runs.append(cur)
    return [r for r in runs if len(r) > 1]
def _wp_graph(d):
    def feed(add):
        T = lambda *a: json.load(open(os.path.join(HERE, 'traces', *a)))['features']
        for f in T('wp', 'wp_main.geojson'):
            for r in _clip(f['geometry']['coordinates'], PAIR_W, PAIR_E): add(ab_lines._xy(r), 1.0, 'b', None)
        for f in T('sp', 'sp_ntad.geojson'):              # the paired track, as the SP lines use it
            c = f['geometry']['coordinates']; p = f['properties']
            if p['dir'] in ('b', d) and all(PAIR_W - 0.0002 <= x <= PAIR_E + 0.008 for x, y in c): add(ab_lines._xy(c), 1.0, 'n', p['own'] if p['own'] != 'wp' else None)
        for fn in (('wp_carlin.geojson', 'wp_elko.geojson') if d == 'e' else ('sp_elko.geojson',)):
            for f in T('sp', fn): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', None if d == 'e' else 'sp')
        for fn in ('oakland_pier.geojson', 'oakland_pier_link.geojson'):
            for f in T('sp', fn): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'sp')
        for f in T('wp', 'wp_oakland_pier_connection.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', None)
        for f in T('wp', 'wp_links.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'est' if f['properties'].get('est') else None)
        x0, x1, y0, y1 = OAK_BOX
        for f in T('sp', 'sp_overland.geojson'):           # Oakland: the SP to Oakland Pier
            run = []
            for p in f['geometry']['coordinates'] + [None]:
                if p is not None and x0 < p[0] < x1 and y0 < p[1] < y1: run.append(p); continue
                if len(run) > 1:
                    for r in _mr_cut(run): add(ab_lines._xy(r), 1.0, 'b', 'sp')
                run = []
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:wpw'] = _wp_graph('w')
ab_lines.EXT_GRAPH['sk:wpe'] = _wp_graph('e')
WP_HAND = {('oakland 3rd washington', 'CA'): (-(122 + 16 / 60 + 38.23 / 3600), 37 + 47 / 60 + 50.06 / 3600, 'Oakland, the WP station (Brendan, 3 Dec 2026: 37 47 50.06 N, 122 16 38.23 W)', 300),
           ('sacramento', 'CA'): (-(121 + 28 / 60 + 50.36 / 3600), 38 + 34 / 60 + 34.59 / 3600, 'Sacramento, the WP station (Brendan, 3 Dec 2026: 38 34 34.59 N, 121 28 50.36 W)', 500),
           ('salt lake city', 'UT'): (-111.9048, 40.7618, 'Salt Lake City, the Rio Grande (D&RGW and WP) depot (Claude, approximate)', 1500)}
WP_SP_WEST = {'comus', 'valmy', 'battle mountain', 'argenta', 'shoshone', 'golconda', 'beowawe', 'palisade', 'carlin', 'elko', 'halleck', 'deeth'}   # westbound on the SP: SP stations
_wpk = lambda c: c.upper().replace(' ', '_')
def _wpc(name):
    n, st = split(name); return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', canon(n))).strip(), st
def wp_gid(rail, name):
    c, st = _wpc(name)
    if (c, st) == ('oakland pier', 'CA'): return 'SP_OAKLAND_PIER_CA'
    if c in ('weso', 'alazon') or (rail == 'wpmw' and c in WP_SP_WEST): return 'SP_' + _wpk(c) + '_' + st
    return 'WP_' + _wpk(c) + '_' + st
def wp_place(rail, name):
    gk = 'sk:wpw' if rail == 'wpmw' else 'sk:wpe'; c, st = _wpc(name)
    if (c, st) in WP_HAND: h = WP_HAND[(c, st)]; return (h[0], h[1], 'hand', h[3])
    m = _map().get(wp_gid(rail, name))
    if m: return (m[0], m[1], 'map', 300)
    t = HAND[('wells', 'NV')][:2] if (c, st) == ('wells', 'NV') else _us().get((c, st))
    if t:
        G, nodes, tree = ab_lines.graph(gk); dd, i = tree.query(ab_lines.fwd(*t))
        if dd <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    return None
ab_lines.EXT_PLACE['wpmw'] = lambda n: wp_place('wpmw', n)
ab_lines.EXT_PLACE['wpme'] = lambda n: wp_place('wpme', n)
_G1 = ab_lines.EXT_GID.get
class _GW(_G):
    def get(self, k, d=None):
        return wp_gid(k[0], k[1]) if k[0] in ('wpmw', 'wpme') else _G.get(self, k, d)
ab_lines.EXT_GID = _GW()
