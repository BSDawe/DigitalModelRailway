"""Milwaukee Road east of Washington (Brendan, 30 Nov 2026): track graph and station places for the ab_lines.py machinery. A helper, imported by milw_build.py
(it imports gn_lines.py for the projection and the name helpers).

Track: traces/milw/milw_mw.geojson (tools/milw_import.py: Mississippi Rails' Milwaukee Road KMZ east of Spokane, with the Chicago, Terre Haute & Southeastern and the
Minnesota lines abandoned after 1948), Brendan's approach to Chicago Union Station (traces/milw/chicago_union_approach.geojson, own 'union') and his Minneapolis - St. Paul
trace (traces/milw/mpls_stpaul.geojson), the Duluth, South Shore & Atlantic and Mineral Range Champion - Houghton - Calumet (traces/maritimes/dssa.geojson, own 'cp': the
Copper Country trains ran over them), Claude's estimated links (traces/milw/milw_links.geojson) and the track of lines already on the map near the stations the
Milwaukee shares (Spokane, Sioux City).
Stations, in order: a point given by hand (HAND); a station already on the map (SHARE: Chicago Union Station, the Milwaukee Road station at Minneapolis, St. Paul
Union Depot, Spokane Union Station, Sioux City Union Depot, the Soo Line's Pembine and Menasha, the DSS&A's Copper Country stations; and this step's own lines when the
branches are built); the end of a KMZ piece named for the place; the town in the U.S. Cities Database (places/us/us_cities.csv, MIT licence: the track nearest the town's
point, within 3.5 km; left to its mileage when it does not fit its neighbours); else by printed mileage between located neighbours.
Stop ids: MILW_<NAME>_<STATE> (a parenthesis is part of the name: Ottumwa (Sherman St.) is not Ottumwa)."""
import csv, json, math, os, re
import ab_lines, gn_lines
from gn_lines import dms
HERE = os.path.dirname(os.path.abspath(__file__))
STATES = {'Ill.': 'IL', 'Wis.': 'WI', 'Minn.': 'MN', 'Iowa': 'IA', 'S. Dak.': 'SD', 'N. Dak.': 'ND', 'Mont.': 'MT', 'Idaho': 'ID', 'Wash.': 'WA', 'Mo.': 'MO',
          'Ind.': 'IN', 'Mich.': 'MI', 'Neb.': 'NE'}
_RX = re.compile(r'^(.*?),\s*(' + '|'.join(re.escape(k) for k in STATES) + r')$')
def split(name):
    m = _RX.match(name)
    return (m.group(1), STATES[m.group(2)]) if m else (name, '')
def canon(n): return gn_lines.canon(n.replace('(', ' ').replace(')', ' '))
ab_lines.RAILS['milwmw'] = dict(kind='m', label='Milwaukee Road', own='milw', agency='MILW', color='B5651D', pfx='MILW')
# ---------------------------------------------------------------- track
BOXES = [(-117.50, -117.30, 47.60, 47.70), (-96.45, -96.35, 42.47, 42.53)]       # Spokane, Sioux City
def _map_pieces():
    out = []
    for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
        if L['key'].startswith('milwmw') or L.get('water') or L.get('ocean'): continue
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
DSSA_BOX = (-88.80, -87.85, 46.45, 47.30)
def _graph():
    def feed(add):
        for f in json.load(open(os.path.join(HERE, 'traces', 'milw', 'milw_mw.geojson')))['features']:
            if f['geometry']['type'] != 'LineString': continue
            c = f['geometry']['coordinates']
            for nm, (a, b) in GONE.items():                                 # a stretch of a piece abandoned before 1948 (by Brendan's word) left out
                if f['properties']['name'] == nm:
                    ia = min(range(len(c)), key=lambda i: abs(c[i][0] - a[0]) + abs(c[i][1] - a[1])); ib = min(range(len(c)), key=lambda i: abs(c[i][0] - b[0]) + abs(c[i][1] - b[1]))
                    ia, ib = min(ia, ib), max(ia, ib)
                    for part in (c[:ia + 1], c[ib:]):
                        if len(part) > 1: add(ab_lines._xy(part), 1.0, 'b', None)
                    break
            else: add(ab_lines._xy(c), 1.0, 'b', None)
        for fn, own in (('chicago_union_approach.geojson', None), ('mpls_stpaul.geojson', None)):   # the approach in Milwaukee colours (Brendan, 30 Nov 2026)
            for f in json.load(open(os.path.join(HERE, 'traces', 'milw', fn)))['features']: add(ab_lines._xy(f['geometry']['coordinates']), 0.95, 'b', own)
        for f in json.load(open(os.path.join(HERE, 'traces', 'maritimes', 'dssa.geojson')))['features']:
            c = f['geometry']['coordinates']
            if f['properties'].get('status') != 'ok' or f['properties'].get('own') != 'cp': continue
            cur = []
            for p in c + [None]:
                if p and DSSA_BOX[0] < p[0] < DSSA_BOX[1] and DSSA_BOX[2] < p[1] < DSSA_BOX[3]: cur.append(p)
                else:
                    if len(cur) > 1: add(ab_lines._xy(cur), 1.0, 'b', 'cp')
                    cur = []
        lk = os.path.join(HERE, 'traces', 'milw', 'milw_links.geojson')
        if os.path.exists(lk):
            for f in json.load(open(lk))['features']:
                pr = f['properties']; add(ab_lines._xy(f['geometry']['coordinates']), pr.get('cost', 1.0), 'b', 'est' if pr.get('est') else pr.get('own'))      # own 'rock': Rock Island track (Cedar Rapids)
        for f in json.load(open(os.path.join(HERE, 'traces', 'milw', 'des_moines_union.geojson')))['features']:   # Des Moines Union Railway (Brendan, 1 Dec 2026)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'union')
        for f in json.load(open(os.path.join(HERE, 'traces', 'milw', 'butte_depot.geojson')))['features']:   # Butte: stub-end depot, in by one leg, out by the other (Brendan, 30 Nov 2026)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'milw')
        for c in _map_pieces(): add(ab_lines._xy(c), 1.05, 'b', 'none')
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:milwmw'] = _graph()
# ---------------------------------------------------------------- places
_CHI = json.load(open(os.path.join(HERE, 'traces', 'milw', 'chicago_union_approach.geojson')))['features'][0]['geometry']['coordinates'][-1]
HAND = {('chicago', 'IL'): (-(87 + 38 / 60 + 20.31 / 3600), 41 + 52 / 60 + 43.49 / 3600, 'Chicago Union Station (Brendan, 30 Nov 2026: 41 52 43.49 N, 87 38 20.31 W)'),
        ('la crosse', 'WI'): (-91.2487, 43.8325, 'La Crosse, the Milwaukee Road station of 1927 (extant), east of the river bridges (Claude, 24 Dec 2026)'),
        ('la crescent', 'MN'): (-91.3004, 43.8298, 'La Crescent, where the line from La Crosse meets the river line (Claude, 24 Dec 2026)'),
        ('austin', 'MN'): (-92.9604, 43.6628, 'Austin, where the lines meet (Claude, 24 Dec 2026)'), ('marquette', 'IA'): (-91.1772, 43.0405, 'Marquette, the end of the pieces (Claude, 24 Dec 2026)'),
        ('western avenue', 'IL'): (-(87 + 41 / 60 + 17.2 / 3600), 41 + 53 / 60 + 21.1 / 3600, 'Western Avenue station, extant (Brendan, 30 Nov 2026: 41 53 21.1 N, 87 41 17.2 W)'),
        ('green island', 'IA'): (-(90 + 19 / 60 + 3.66 / 3600), 42 + 9 / 60 + 13.78 / 3600, 'Green Island (Brendan, 30 Nov 2026: 42 09 13.78 N, 90 19 03.66 W)'),
        ('cedar rapids', 'IA'): (-91.66603247302345, 41.97991051813101, 'Milwaukee Road station, Cedar Rapids (Brendan, 30 Nov 2026)'),
        ('wauwatosa', 'WI'): (-(88 + 0 / 60 + 28.20 / 3600), 43 + 2 / 60 + 56.44 / 3600, 'Wauwatosa: the line westbound trains take out of Milwaukee Union Depot (Brendan, 30 Nov 2026: 43 02 56.44 N, 88 00 28.20 W)'),
        ('champion', 'MI'): (-(87 + 57 / 60 + 48.94 / 3600), 46 + 30 / 60 + 47.67 / 3600, 'Champion Union Depot, Milwaukee Road and DSS&A (Brendan, 30 Nov 2026; estimated)'),
        ('terre haute hulman st', 'IN'): (-(87 + 21 / 60 + 55.57 / 3600), 39 + 27 / 60 + 0.09 / 3600, 'Terre Haute, Hulman Street station (Brendan, 30 Nov 2026)'),
        ('hulman street', 'IN'): (-(87 + 21 / 60 + 55.57 / 3600), 39 + 27 / 60 + 0.09 / 3600, 'Terre Haute, Hulman Street station (Brendan, 30 Nov 2026)'),
        ('bridge jct', 'IN'): (-(87 + 25 / 60 + 25.30 / 3600), 39 + 32 / 60 + 29.08 / 3600, 'Bridge Junction (Brendan, 30 Nov 2026; estimated)'),
        ('milwaukee', 'WI'): (-87.91574976921964, 43.03621097767189, 'Milwaukee Union Depot, Everett Street: the tracks through the train shed (Brendan, 30 Nov 2026; the shed polygon in the Mississippi Rails KMZ)'),
        ('des moines', 'IA'): (-(93 + 37 / 60 + 23.66 / 3600), 41 + 35 / 60 + 2.18 / 3600, 'Des Moines Union Station, Des Moines Union Railway (Brendan, 1 Dec 2026)'),
        ('kansas city', 'MO'): (-94.58572425213069, 39.08571194375291, 'Kansas City Union Station: the end of Brendan\'s Kansas City Terminal piece (Brendan, 30 Nov 2026)'),
        ('butte', 'MT'): (-112.5399266915951, 46.00062753744414, 'Butte Milwaukee depot: the stub end of Brendan\'s depot trace (Brendan, 30 Nov 2026)'),
        ('omaha', 'NE'): (-(95 + 55 / 60 + 42.33 / 3600), 41 + 15 / 60 + 4.40 / 3600, 'Omaha Union Station (Brendan, 30 Nov 2026: 41 15 04.40 N, 95 55 42.33 W)')}
GONE = {'Grimes IA to Boone IA': ((-93.8246, 41.7961), (-93.8129, 41.8742))}   # Granger - Madrid, due north, abandoned 1943: the 1948 trains ran by Woodward and the main line (Brendan, 1 Dec 2026)
SHARE = {('bovill', 'ID'): 'WIM_BOVILL',   # the WI&M station, Milwaukee trains on trackage (Brendan, 30 Nov 2026)
         ('chicago', 'IL'): 'GN_CHICAGO_IL', ('champion', 'MI'): 'CP_CHAMPION_MICH', ('minneapolis', 'MN'): 'CP_MINNEAPOLIS', ('st paul', 'MN'): 'CP_ST_PAUL', ('spokane', 'WA'): 'WA_SPOKANE_UNION_STATION',
         ('sioux city', 'IA'): 'GN_SIOUX_CITY_IA', ('pembine', 'WI'): 'CP_PEMBINE_WIS', ('menasha', 'WI'): 'CP_MENASHA_WIS',
         ('michigamme', 'MI'): 'CP_MICHIGAMME_MICH', ('nestoria', 'MI'): 'CP_NESTORIA_MICH', ('lanse', 'MI'): 'CP_LANSE_MICH', ('houghton', 'MI'): 'CP_HOUGHTON_MICH',
         ('hancock', 'MI'): 'CP_HANCOCK_MICH', ('calumet', 'MI'): 'CP_CALUMET_MICH'}
_MAPX = {}
def _map():
    if not _MAPX:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            for s in L['stations']: _MAPX.setdefault(s['gid'], (s['lon'], s['lat']))
    return _MAPX
_US = {}
def _us():
    if not _US:
        for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))):
            _US.setdefault((canon(r['CITY']), r['STATE_CODE']), (float(r['LONGITUDE']), float(r['LATITUDE'])))
    return _US
ALIAS = {('lacrosse', 'WI'): ('la crosse', 'WI'), ('medota', 'MN'): ('mendota', 'MN'), ('prairie du chein', 'WI'): ('prairie du chien', 'WI'),
         ('savannah', 'IL'): ('savanna', 'IL'), ('kittridge', 'IL'): ('kittredge', 'IL'), ('north milwakee', ''): ('north milwaukee', 'WI'),
         ('coeuer dalene', 'ID'): ('coeur dalene', 'ID'), ('flandreau', 'ND'): ('flandreau', 'SD'), ('menominee', 'WI'): ('menominee', 'MI')}
USALIAS = {('lanse', 'MI'): ('l anse', 'MI'), ('st maries', 'ID'): ('saint maries', 'ID'), ('st paul', 'MN'): ('saint paul', 'MN'), ('st clair', 'MN'): ('saint clair', 'MN'),
           ('st charles', 'MN'): ('saint charles', 'MN'), ('mt olive', 'IN'): ('mount olive', 'IN'), ('st olaf', 'IA'): ('saint olaf', 'IA'), ('st regis', 'MT'): ('saint regis', 'MT'),
           ('de forest', 'WI'): ('deforest', 'WI'), ('lacrosse', 'WI'): ('la crosse', 'WI'), ('st joe', 'ID'): ('saint joe', 'ID'), ('terre haute hulman st', 'IN'): ('terre haute', 'IN'), ('seymour jct', 'IN'): ('seymour', 'IN'), ('maple avenue', 'IN'): ('terre haute', 'IN')}
BADANCH = {('rapid city', 'SD'), ('chamberlain', 'SD')}              # two pieces named alike ("Chamberlain SD to Rapid City SD", "... abandoned"): the anchors go wrong
NOTOWN = {('amana', 'IA'), ('williamsburg', 'IA'), ('arnolds park', 'IA'), ('milford', 'IA'), ('okoboji', 'IA')}  # the town's point is off the line: by mileage
FAR = {('terre haute hulman st', 'IN'), ('terre haute', 'IN'), ('seymour jct', 'IN'), ('chaseburg', 'WI'), ('north lake', 'WI'), ('granville', 'WI'), ('maple avenue', 'IN')}
ALONG = {('brampton', 'ND'): ('Harlem ND to Andover SD', -1, 43.0)}    # no piece named for it: so many printed miles along the piece from its end (-1: the last point)
def _along(piece, end, miles):
    c = next(f['geometry']['coordinates'] for f in json.load(open(os.path.join(HERE, 'traces', 'milw', 'milw_mw.geojson')))['features'] if f['properties']['name'] == piece)
    c = c[::-1] if end == -1 else c; d = 0.0
    for a, b in zip(c, c[1:]):
        d += math.hypot((b[0] - a[0]) * 75.0 * math.cos(math.radians(a[1])) / math.cos(math.radians(46)), (b[1] - a[1]) * 111.0) / 1.609
        if d >= miles: return (b[0], b[1], 'piece end', 300)
    return (c[-1][0], c[-1][1], 'piece end', 300)
ANCH = {}
def _anchors():
    """(canon name, state) -> (lon, lat): the ends of KMZ pieces named "A ST to B ST" (as gn_lines._anchors)"""
    if ANCH: return ANCH
    cand = {}
    for f in json.load(open(os.path.join(HERE, 'traces', 'milw', 'milw_mw.geojson')))['features']:
        if f['geometry']['type'] != 'LineString': continue
        m = re.match(r'^(.+?)\s+to\s+(.+)$', f['properties']['name'])
        if not m: continue
        c = f['geometry']['coordinates']; ends = (tuple(c[0]), tuple(c[-1])); keys = []
        for nm in (m.group(1), m.group(2)):
            nm = nm.strip().rstrip(',')
            if re.search(r'State Line|^\d|\bvia\b', nm, re.I): keys.append(None); continue
            mm = re.match(r'^(.*?),?\s+(MN|ND|SD|MT|ID|WI|IA|IL|WA|MO|IN|MI|NE)$', nm)
            k = (canon(mm.group(1)), mm.group(2)) if mm else (canon(nm), '')
            keys.append(ALIAS.get(k, k))
        if keys[0] and keys[1]:
            if keys[0][1] == '' and keys[1][1]: keys[0] = (keys[0][0], keys[1][1])
            if keys[1][1] == '' and keys[0][1]: keys[1] = (keys[1][0], keys[0][1])
        for i, k in enumerate(keys):
            if k: cand.setdefault(k, []).append((ends, i, keys))
    km = lambda a, b: math.hypot((a[0] - b[0]) * 75.0, (a[1] - b[1]) * 111.0)
    seed = {}
    for k, h in HAND.items(): seed[k] = h[:2]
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
            else:                                                         # one piece: the end nearer the town of that name
                t = _us().get(USALIAS.get(k, k))
                if t:
                    e = min((e for ends, _, _ in L for e in ends), key=lambda e: km(e, t))
                    if km(e, t) < 4.0: ANCH[k] = e
    for k, v in seed.items(): ANCH.setdefault(k, v)
    return ANCH
def gid(name):
    n, st = split(name); c = canon(n)
    return SHARE.get((c, st)) or 'MILW_' + re.sub(r'\W+', '_', c.upper()).strip('_') + (('_' + st) if st else '')
def place(name):
    n, st = split(name); c = canon(n)
    if (c, st) in HAND: h = HAND[(c, st)]; return (h[0], h[1], 'hand', 700 if 'Brendan' in h[2] or 'polygon' in h[2] else 2500)
    m = _map().get(gid(name))
    if m: return (m[0], m[1], 'map', 300)
    if (c, st) in ALONG: return _along(*ALONG[(c, st)])
    a = None if (c, st) in BADANCH else (_anchors().get((c, st)) or _anchors().get((c, '')))
    if a: return (a[0], a[1], 'piece end', 1500)
    if (c, st) in NOTOWN: return None
    t = _us().get(USALIAS.get((c, st), (c, st)))
    if t and (c, st) in FAR: return (t[0], t[1], 'town', 5000)          # an end station far from its town's point (or no track there: a straight estimate to the town)
    if t:                                                                 # a town's point: the nearest track within 3.5 km (the mileage check drops a wrong one)
        G, nodes, tree = ab_lines.graph('sk:milwmw'); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    return None
ab_lines.EXT_PLACE['milwmw'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return gid(k[1]) if k[0] == 'milwmw' else _G0(k, d)
ab_lines.EXT_GID = _G()
