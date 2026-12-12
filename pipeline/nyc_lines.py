"""New York Central system in the United States (Brendan, NYC build-out, 11 Dec 2026): track graph and station places for the ab_lines.py machinery. A helper, imported by
nyc_build.py (its own process: the projection is switched here, to a Lambert conformal conic for the East, parallels 37 and 45 N, central meridian 80 W).

Track: traces/nyc/nyc_mw.geojson (tools/nyc_import.py: Mississippi Rails' NYC KMZs, Brendan's), Brendan's terminal tracks (Cleveland Union Terminal Co. and the NYC access
from the east, the B&O into Cincinnati Union Terminal, the Terminal Railroad Association of St. Louis and his Union Station / bridge-side access, the Boston South Station
approach: New Haven property), estimated links (traces/nyc/nyc_links.geojson: dashed), and the track of lines already on the map (the Michigan Central and the main line
Buffalo - New York of on_build, the D&H, the New Haven and others), shared rather than drawn twice.
Stations, in order: a terminal point given by hand (Brendan: Cleveland, Cincinnati, Columbus, Indianapolis, St. Louis, Boston South Station); a station already on the map
(SHARE, or a station with the same id); the end of a KMZ piece named for the place; the town in the U.S. Cities Database (the track nearest the town's point, within 3.5 km);
else by printed mileage. The tables print plain station names with the state in their own column: nyc_build.py sets PROV (name -> state) before each line.
Stop ids: NYC_<NAME>_<ST> in the style of the stations already on the map (NYC_ROCHESTER_N_Y)."""
import csv, json, math, os, re, unicodedata
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=37 +lat_2=45 +lon_0=-80 +lat_0=41 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform
ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800          # Eastern standard time printed: three hours earlier on the Pacific clock
ab_lines.TZ_SHIFT['C'] = -7200
ab_lines.RAILS['nycus'] = dict(kind='t', label='New York Central', own='nyc', agency='NYC', color='3D3D3D', pfx='NYC')
ab_lines.RAILS['dm'] = dict(kind='t', label='Detroit & Mackinac', own='nyc', agency='DM', color='3D3D3D', pfx='DM')    # drawn in NYC grey for now: its own colour for Brendan to pick
SUF = {'NY': 'N_Y', 'MI': 'MICH', 'IL': 'ILL', 'IN': 'IND', 'OH': 'OHIO', 'PA': 'PA', 'MA': 'MASS', 'MO': 'MO', 'WV': 'W_VA', 'KY': 'KY', 'NJ': 'N_J', 'VT': 'VT', 'CT': 'CONN', 'ON': 'ONT'}
PROV = {}                                # name -> state, for the line being built (nyc_build.py)
def canon(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    n = n.replace("'", '').replace('.', '').replace('junction', 'jct').replace('junc', 'jct')
    n = re.sub(r'\bsaint\b', 'st', n); n = n.replace('jcttion', 'jct').replace('jctt', 'jct')
    return re.sub(r'\s+', ' ', n).strip()
base = lambda n: re.sub(r'\s*\(.*?\)\s*', ' ', n).strip()
# one name for a station the tables print in several ways
SAME = {'cleveland (un term)': 'cleveland (union terminal)', 'cleveland (union term)': 'cleveland (union terminal)', 'cleveland': 'cleveland (union terminal)',
        'buffalo (cent term)': 'buffalo (central terminal)', 'buffalo': 'buffalo (central terminal)',
        'chicago (la salle st sta)': 'chicago (la salle st station)', 'saginaw (gen av)': 'saginaw (gen ave)',
        'oswego (o & w)': 'oswego (o & w sta)', 'new york (125th st station)': 'new york (125th street)', '125th street': 'new york (125th street)',
        'new york (cortlandt street)': 'new york (foot cortlandt st)', 'new york (west 42d street)': 'new york (foot west 42d st)',
        'cincinnati': 'cincinnati (union terminal)', 'st louis': 'st louis (union station)', 'indianapolis': 'indianapolis (union station)',
        'columbus': 'columbus (union station)', 'albany': 'albany (union station)', 'boston': 'boston (south station)', 'new york': 'new york (grand central terminal)',
        'peoria': 'peoria (union station)'}
def key(name):
    c = canon(name); c = SAME.get(c, c); st = PROV.get(name, '')
    return c, st
dmsx = lambda d, m, s: d + m / 60 + s / 3600
def _terms():
    out = {}
    for f in json.load(open(os.path.join(HERE, 'traces', 'nyc', 'nyc_terminal_points_brendan.geojson')))['features']:
        out[f['properties']['name']] = tuple(f['geometry']['coordinates'])
    return out
_TP = _terms()
HAND = {('cleveland (union terminal)', 'OH'): (*_TP['Cleveland Union Terminal'], 'Cleveland Union Terminal (Brendan, 11 Dec 2026): an NYC station', 600),
        ('cincinnati (union terminal)', 'OH'): (*_TP['Cincinnati Union Terminal'], 'Cincinnati Union Terminal, joint (Brendan, 11 Dec 2026)', 600),
        ('columbus (union station)', 'OH'): (*_TP['Columbus Union Station'], 'Columbus Union Station, joint NYC and PRR (Brendan, 11 Dec 2026)', 600),
        ('indianapolis (union station)', 'IN'): (*_TP['Indianapolis Union Station'], 'Indianapolis Union Station, NYC and PRR jointly (Brendan, 11 Dec 2026)', 600),
        ('st louis (union station)', 'MO'): (*_TP['St. Louis Union Station'], 'St. Louis Union Station, Terminal Railroad Association (Brendan, 11 Dec 2026)', 600),
        ('boston (south station)', 'MA'): (*_TP['Boston South Station'], 'Boston South Station, Boston Terminal Co. (Brendan, 11 Dec 2026)', 600),
        ('pittsburgh', 'PA'): (-80.0026, 40.4331, 'Pittsburgh, the P&LE station at Smithfield and Carson Streets (Claude, approximate)', 600),
        ('pittsburgh (p&le)', 'PA'): (-80.0026, 40.4331, 'Pittsburgh, the P&LE station at Smithfield and Carson Streets (Claude, approximate)', 600),
        ('peoria (union station)', 'IL'): (-89.5925, 40.6880, 'Peoria Union Station (Peoria & Pekin Union), by the river at the foot of State Street (Claude, approximate)', 1500),
        ('sedgwick ave', 'NY'): (-73.9290, 40.8372, 'Sedgwick Avenue, the Putnam Division terminal by the Harlem River (Claude, approximate)', 800),
        ('new york (foot cortlandt st)', 'NY'): (-74.0135, 40.7105, 'the Cortlandt St. ferry slip, Manhattan (Claude, approximate)', 300),
        ('new york (foot west 42d st)', 'NY'): (-74.0035, 40.7615, 'the West 42d St. ferry slip, Manhattan (Claude, approximate)', 300)}
SHARE = {('new york (grand central terminal)', 'NY'): 'CN_NEW_YORK_GRAND_CENTRAL_N_Y', ('new york (125th street)', 'NY'): 'DH_NEW_YORK_125TH_STREET_N_Y',
         ('albany (union station)', 'NY'): 'DH_ALBANY_N_Y', ('troy', 'NY'): 'DH_TROY_N_Y', ('utica', 'NY'): 'NYC_UTICA_N_Y',
         ('buffalo (central terminal)', 'NY'): 'NYC_BUFFALO_CENTRAL_TERMINAL_N_Y', ('buffalo (terrace station)', 'NY'): 'NYC_BUFFALO_TERRACE_STA_N_Y',
         ('chicago (central station)', 'IL'): 'NYC_CHICAGO_CENTRAL_ILL', ('chicago (la salle st station)', 'IL'): 'NYC_CHICAGO_LA_SALLE_STREET_ILL',
         ('detroit', 'MI'): 'NYC_DETROIT_MICH', ('springfield', 'MA'): 'CN_SPRINGFIELD_MASS', ('niagara falls', 'NY'): 'CN_NIAGARA_FALLS_N_Y',
         ('suspension bridge', 'NY'): 'CN_SUSPENSION_BRIDGE_N_Y', ('jackson', 'MI'): 'NYC_JACKSON_MICH', ('harmon', 'NY'): 'NYC_HARMON_N_Y',
         ('south bend', 'IN'): 'CN_SOUTH_BEND_IND'}   # South Bend Union Station: an NYC station the GTW uses (Brendan, 12 Dec 2026); the GTW builds it first
_MAPX, _MAPN = {}, {}
def _map():
    if not _MAPX:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            if L['key'].startswith('nycus') or L.get('water'): continue
            for s in L['stations']:
                if s.get('gid'): _MAPX.setdefault(s['gid'], (s['lon'], s['lat']))
    return _MAPX
_US = {}
STN = {'Alabama': 'AL', 'Connecticut': 'CT', 'Delaware': 'DE', 'Illinois': 'IL', 'Indiana': 'IN', 'Kentucky': 'KY', 'Maryland': 'MD', 'Massachusetts': 'MA', 'Michigan': 'MI',
       'Missouri': 'MO', 'New Jersey': 'NJ', 'New York': 'NY', 'Ohio': 'OH', 'Pennsylvania': 'PA', 'Vermont': 'VT', 'West Virginia': 'WV', 'Wisconsin': 'WI'}
def _us():
    if not _US:
        for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))):
            _US.setdefault((canon(r['CITY']), r['STATE_CODE']), (float(r['LONGITUDE']), float(r['LATITUDE'])))
    return _US
USALIAS = {('fonda (fultonville)', 'NY'): ('fonda', 'NY'), ('herkimer (mohawk-ilion)', 'NY'): ('herkimer', 'NY'), ('north ilion (ilion)', 'NY'): ('ilion', 'NY'),
           ('palatine bridge (canajoharie)', 'NY'): ('palatine bridge', 'NY'), ('beaver (rochester)', 'PA'): ('beaver', 'PA'), ('webster (donora)', 'PA'): ('webster', 'PA'),
           ('warsaw (winona lake)', 'IN'): ('warsaw', 'IN'), ('ligonier (wawasee)', 'IN'): ('ligonier', 'IN'), ('milford (wawasee)', 'IN'): ('milford', 'IN'),
           ('edison (mt gilead)', 'OH'): ('edison', 'OH'), ('hobson (middleport-pomeroy)', 'OH'): ('middleport', 'OH'), ('bogota (hackensack)', 'NJ'): ('bogota', 'NJ'),
           ('pittsburgh (p&le)', 'PA'): ('pittsburgh', 'PA'), ('saginaw (gen ave)', 'MI'): ('saginaw', 'MI'), ('oswego (o & w sta)', 'NY'): ('oswego', 'NY'),
           ('oswego (w first st)', 'NY'): ('oswego', 'NY'), ('fulton (o & w sta)', 'NY'): ('fulton', 'NY'), ('auburn (monroe st)', 'NY'): ('auburn', 'NY'),
           ('dobbs ferry', 'NY'): ('dobbs ferry', 'NY'), ('peoria (union station)', 'IL'): ('peoria', 'IL'), ('white plains (north sta)', 'NY'): ('north white plains', 'NY')}
NOTOWN = set()
PIECE_END = {('dekalb jct', 'NY'): ('DeKalb Jct to Ogdensburg NY', 0)}                         # the town's point is off the line: by mileage
ANCH = {}
_ST2 = 'NY|MI|IL|IN|OH|PA|MA|MO|WV|KY|NJ|VT|CT|ON|NS|WI'
def _anchors():
    """(canon name, state) -> (lon, lat): the ends of KMZ pieces named "A ST to B ST" (as up_lines._anchors)"""
    if ANCH: return ANCH
    cand = {}
    for f in json.load(open(os.path.join(HERE, 'traces', 'nyc', 'nyc_mw.geojson')))['features']:
        m = re.match(r'^(.+?)\s+to\s+(.+)$', f['properties']['name'])
        if not m: continue
        c = f['geometry']['coordinates']; ends = (tuple(c[0]), tuple(c[-1])); keys = []
        for nm in (m.group(1), m.group(2)):
            nm = nm.strip().rstrip(',')
            if re.search(r'State Line|^\d|\bvia\b|\bPt\b|near |Jct$|Junction', nm, re.I): keys.append(None); continue
            mm = re.match(r'^(.*?),?\s+(' + _ST2 + r')$', nm)
            keys.append((canon(mm.group(1)), mm.group(2)) if mm else None)
        for i, k in enumerate(keys):
            if k: cand.setdefault(k, []).append((ends, i, keys))
    km = lambda a, b: math.hypot((a[0] - b[0]) * 80.0, (a[1] - b[1]) * 111.0)
    for k, L in cand.items():
        if len(L) < 2: continue
        pts = [e for ends, _, _ in L for e in ends]
        n = lambda p: sum(1 for ends, _, _ in L if min(km(p, e) for e in ends) < 2.0)
        best = max(pts, key=n)
        if n(best) > 1:
            t = _us().get(k)
            if t is None or km(best, t) < 8.0: ANCH[k] = best
    for k, (nm, i) in PIECE_END.items():                 # a place named only at a piece's end without its state ("DeKalb Jct")
        for f in json.load(open(os.path.join(HERE, 'traces', 'nyc', 'nyc_mw.geojson')))['features']:
            if f['properties']['name'] == nm: ANCH[k] = tuple(f['geometry']['coordinates'][0 if i == 0 else -1]); break
    for _ in range(3):                                   # a place at the end of one piece only: the end away from the other, known, place
        for k, L in cand.items():
            if k in ANCH or _us().get(k): continue
            for ends, i, keys in L:
                other = keys[1 - i]; o = ANCH.get(other) or (_us().get(other) if other else None)
                if o: ANCH[k] = max(ends, key=lambda e: km(e, o)); break
    for k, L in cand.items():
        if k in ANCH: continue
        t = _us().get(k)
        if t:
            e = min((e for ends, _, _ in L for e in ends), key=lambda e: km(e, t))
            if km(e, t) < 4.0: ANCH[k] = e
    return ANCH
def gid(name):
    c, st = key(name)
    if (c, st) in SHARE: return SHARE[(c, st)]
    return 'NYC_' + re.sub(r'\W+', '_', c.upper().replace('&', ' AND ')).strip('_') + (('_' + SUF.get(st, st)) if st else '')
def place(name, gk='sk:nycus'):
    c, st = key(name)
    if (c, st) in HAND: h = HAND[(c, st)]; return (h[0], h[1], 'hand', h[3])
    m = _map().get(gid(name))
    if m: return (m[0], m[1], 'map', 300)
    b = canon(base(c)) if '(' in c else c
    a = _anchors().get((b, st))
    if a and (b, st) not in NOTOWN: return (a[0], a[1], 'piece end', 1500)
    if (c, st) in NOTOWN: return None
    t = _us().get(USALIAS.get((c, st), (b, st)))
    if t:
        G, nodes, tree = ab_lines.graph(gk); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    return None
ab_lines.EXT_PLACE['nycus'] = place
def dm_place(name):
    p = place(name)
    if p: return p
    t = _us().get(key(name))
    return (t[0], t[1], 'town', 5000) if t else None      # no D&M track on file: the town's point (a straight estimate to it)
ab_lines.EXT_PLACE['dm'] = dm_place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] == 'dm':
            c, st = key(k[1])
            if (c, st) == ('bay city', 'MI'): return gid(k[1])
            return 'DM_' + re.sub(r'\W+', '_', c.upper()).strip('_') + '_MICH'
        return gid(k[1]) if k[0] == 'nycus' else _G0(k, d)
ab_lines.EXT_GID = _G()
# ---------------------------------------------------------------- track
BOX = (-92.0, -69.0, 36.0, 46.5)
MAPOWN = {'nyc', 'dh', 'rut', 'nh', 'bm', 'prr', 'lv', 'union', 'thb'}   # not the interurbans (the IT's McKinley Bridge, the South Shore: Brendan, 12 Dec 2026)     # the railways whose track on the map the NYC lines may share
def _map_pieces():
    out = []
    for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
        if L['key'].startswith('nycus') or L.get('water') or L.get('ocean') or L.get('kind') == 'v' or L.get('owner') not in MAPOWN: continue
        c = [p[:2] for p in L['route']]; cur = []
        x0, x1, y0, y1 = BOX
        for p in c:
            if x0 < p[0] < x1 and y0 < p[1] < y1: cur.append(p)
            elif cur:
                if len(cur) > 1: out.append(cur)
                cur = []
        if len(cur) > 1: out.append(cur)
    return out
# Cleveland (Brendan, 12 Dec 2026): the passenger trains run into the Union Terminal on his traces (west from Linndale, east by the access beside the Nickel Plate and
# the Cleveland Short Line to Collinwood), not along the old Lake Shore lakefront east of downtown: that end of the LS&MS piece is cut off at Collinwood, and the
# Big Four's "Cleveland abandoned" piece (Union Terminal north to the lakefront) is left out
CUTOFF = {'Cleveland OH to OH/PA State Line': (-81.58015, 41.56089)}
# trackage rights (Brendan's rule, 7 Dec 2026: drawn in the owner's colour): the owner named in the KMZ piece's description (Brendan, 12 Dec 2026: Kensington - Kankakee is IC)
RIGHTS = [(r'Illinois Central', 'ic'), (r'Pennsylvania|PRR', 'prr'), (r'B&OSW|B&O|Buffalo Rochester', 'bo'), (r'Delaware & Hudson', 'dh'), (r'Hocking Valley', 'co')]
def _rights(note):
    if not re.search(r'trackage rights', note or '', re.I): return None
    for pat, own in RIGHTS:
        if re.search(pat, note.split('rights', 1)[1] if 'rights' in note else note): return own
    return None                                          # (the Lake Erie & Western, Nickel Plate by 1948: no colour on the map yet)
AIRLINE = {'Jackson MI to Three Rivers MI', 'Niles cutoff'}   # the Michigan Central's Air Line (Niles - Three Rivers - Jackson): out of passenger service in 1948 (Brendan, 12 Dec 2026); trains take the main line by Kalamazoo
def _cut_lakefront(name, c):
    if name == 'Cleveland abandoned' or name in AIRLINE: return None
    if name not in CUTOFF: return c
    p = CUTOFF[name]
    i = min(range(len(c)), key=lambda k: (c[k][0] - p[0]) ** 2 + (c[k][1] - p[1]) ** 2)
    return c[i:]                                                   # Collinwood ... the state line
EADS = {'14th St to Eads Bridge', 'Eads Bridge to Relay'}   # filed with the TRRA's abandoned track, but the NYC's St. Louis trains used them: Relay, the Eads Bridge and the downtown tunnel to 14th Street (Brendan, 12 Dec 2026)
def _graph():
    def feed(add):
        T = lambda *a: json.load(open(os.path.join(HERE, 'traces', *a)))['features']
        for f in T('nyc', 'nyc_mw.geojson'):
            c = _cut_lakefront(f['properties']['name'], f['geometry']['coordinates'])
            if c is None: continue
            add(ab_lines._xy(c), 1.1 if f['properties'].get('ab') else 1.0, 'b', _rights(f['properties']['note']))
        for f in T('nyc', 'cleveland_cut_tracks.geojson'):        # Brendan: the Cleveland Union Terminals Co. tracks and the NYC access from the east (an NYC station)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
        for f in T('nyc', 'cincinnati_bo_access.geojson'):        # Brendan: into Cincinnati Union Terminal over the B&O
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'bo')
        for f in T('nyc', 'trra_stlouis.geojson'):                # Brendan: the Terminal Railroad Association of St. Louis
            if f['properties']['name'] in EADS: add(ab_lines._xy(f['geometry']['coordinates']), 0.7, 'b', 'union')
            elif not f['properties'].get('abandoned'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'union')
        for f in T('nyc', 'boston_south_station_approach_brendan.geojson'):   # New Haven property
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'nh')
        p = os.path.join(HERE, 'traces', 'nyc', 'nyc_links.geojson')
        if os.path.exists(p):
            for f in json.load(open(p))['features']:
                add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'est' if f['properties'].get('est') else f['properties'].get('own'))
        for c in _map_pieces(): add(ab_lines._xy(c), 1.05, 'b', 'none')
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:nycus'] = _graph()
