"""Southern Pacific system lines (Brendan, 3 Dec 2026): track and places for sp_build.py, on the machinery of ab_lines.py and the helpers of up_lines.py.
Track (graph 'sk:spsys'): tools/sp_system_import.py (Mississippi Rails' whole SP KMZ, 1948 lines), the Overland pieces used by up_build (sp_overland, NTAD westbound and
both-ways pieces, Summit Tunnel No. 1, Benicia bridge, Reno link), and Brendan's pieces: Sacramento station track, Oakland Pier tracks, the Dallas spur, the MKT Waxahachie -
Dallas line (into Dallas Union Terminal), the IC approach to New Orleans Union Station, the Santa Fe approach to Fort Worth Union Station, and the NTAD Salton Sea reroute, the Southern Pacific of Mexico (MexList, traces/spm), the NTAD Bayshore Cutoff (the Colma line cut out), the San Jose downtown bypass and station track, the Castroville - Monterey
connection, the South Pacific Coast line Newark - San Jose - Los Gatos and the Los Altos line Monta Vista - Vasona (both Mississippi Rails pieces the import left out). Track already on the map near the shared stations
(Portland, Los Angeles, Oakland) is added at a small penalty (BOXES).
Stations: ids SP_<name>_<state>; the shared terminals keep their existing ids (Los Angeles Union Passenger Terminal, Portland Union Station). Points: by hand (HAND), else a
station already on the map with the same id, else the U.S. Cities town point snapped to the track (3.5 km), else by printed mileage."""
import json, os, re
import ab_lines, up_lines
from up_lines import canon, _us, _map
HERE = os.path.dirname(os.path.abspath(__file__))
up_lines.STATES.update({'Tex.': 'TX', 'La.': 'LA', 'N. Mex.': 'NM', 'B.C.': 'BC', 'Mex.': 'BC', 'Son.': 'SON', 'Sin.': 'SIN', 'Nay.': 'NAY', 'Jal.': 'JAL'})
up_lines._RX = re.compile(r'^(.*?),\s*(' + '|'.join(re.escape(k) for k in up_lines.STATES) + r')$')
split = up_lines.split
ab_lines.RAILS['spsys'] = dict(kind='SP', label='Southern Pacific', own='sp', agency='SP', color='B22234', pfx='SP')
dms = lambda d, m, s: d + m / 60 + s / 3600
HAND = {('tucson', 'AZ'): (-110.9662, 32.2230, 'Tucson, the SP depot on Toole Avenue, used by the El Paso & Southwestern trains too from November 1924 (Claude, 1 Jan 2027; the town point had gone to the E.P.&S.W. track)', 500),
        ('vail', 'AZ'): (-110.7120, 32.0480, 'Vail, on the SP\'s own track (Claude, 1 Jan 2027, approximate)', 600), ('pantano', 'AZ'): (-110.58623, 31.99995, 'Pantano, on the SP\'s own track, by the miles (Claude, 1 Jan 2027)', 600),
        ('mescal', 'AZ'): (-110.42941, 31.99166, 'Mescal, where the SP and the E.P.&S.W. meet (Claude, 1 Jan 2027)', 300), ('fairbank', 'AZ'): (-110.1872, 31.7212, 'Fairbank, each line at its own track (Claude, 1 Jan 2027)', 500),
        ('san diego', 'CA'): (-117.170028, 32.717059, 'San Diego: the Santa Fe station, used by the San Diego & Arizona Eastern too (Brendan, 24 Dec 2026)', 300),
        ('nogales', 'AZ'): (-dms(110, 56, 31.23), dms(31, 19, 59.07), 'Nogales, Ariz., the SP station near the border (Brendan, 15 Dec 2026)', 300),
        ('shreveport union station', 'LA'): (-93.755141, 32.497117, 'Shreveport Union Station (Cotton Belt, SP (T&NO), KCS, L&A, IC; Brendan, 15 Dec 2026), by the IC track', 300),
        ('houston grand central station', 'TX'): (-dms(95, 21, 54.74), dms(29, 45, 57.67), 'Houston, Grand Central Station, the SP\'s own (Brendan, 3 Dec 2026)', 500),
        ('dallas union station', 'TX'): (-dms(96, 48, 26.91), dms(32, 46, 33.84), 'Dallas Union Terminal (Union Terminal Co.; SP, T&P, MKT, Frisco, Santa Fe, Rock Island, Burlington, Cotton Belt) (Brendan, 3 Dec 2026)', 500),
        ('new orleans union station', 'LA'): (-90.0775867, 29.9458122, 'New Orleans Union Station, at the end of the Illinois Central approach (Brendan, 3 Dec 2026)', 300),
        ('fort worth union station', 'TX'): (-dms(97, 19, 26.82), dms(32, 44, 57.37), 'Fort Worth Union Station: Santa Fe and SP jointly, also Rock Island and Frisco (Brendan, 3 Dec 2026)', 500),
        ('san jose', 'CA'): (-dms(121, 54, 11.63), dms(37, 19, 45.91), 'San Jose, SP station on the downtown bypass (Brendan, 3 Dec 2026)', 500),
        ('tracy', 'CA'): (-121.4255, 37.7397, 'Tracy (Claude, approximate: downtown, on the line; the U.S. Cities point is a ZIP centroid)', 1500),
        ('glidden', 'TX'): (-96.5862, 29.7024, 'Glidden (Claude, approximate)', 1500), ('eagle lake', 'TX'): (-96.3335, 29.5869, 'Eagle Lake (Claude, approximate)', 1500),
        ('chandler', 'AZ'): (-111.8414, 33.3030, 'Chandler (Claude, approximate: downtown, on the line)', 1500),
        ('fruitvale', 'CA'): (-dms(122, 13, 38.74), dms(37, 46, 29.33), 'Fruitvale (Brendan, 3 Dec 2026, approximate)', 1000),
        ('santa clara', 'CA'): (-dms(121, 56, 10.17), dms(37, 21, 11.62), 'Santa Clara (Brendan, 3 Dec 2026)', 500),
        ('santa cruz', 'CA'): (-122.0276342, 36.9649234, 'Santa Cruz, SP station (Claude, approximate: the end of the Mississippi Rails Pajaro - Santa Cruz line)', 500),
        ('austin', 'TX'): (-97.7156985, 30.2581954, 'Austin, the end of the Mississippi Rails Brenham - Austin line (Claude, approximate)', 1500),
        ('salt mine', 'LA'): (-91.9109267, 29.8920962, 'Salt Mine (Avery Island), the end of the Mississippi Rails Salt Mine Branch (Claude, approximate)', 1500),
        ('cypremort', 'LA'): (-dms(91, 46, 22.77), dms(29, 46, 32.84), 'Cypremort, the place name on the USGS topographic map (Brendan, 3 Dec 2026)', 800),
        ('tucumcari', 'NM'): (-dms(103, 43, 36.31), dms(35, 10, 49.88), 'Tucumcari Union Station, joint SP - Rock Island (Brendan, 3 Dec 2026)', 500),
        ('waco union station', 'TX'): (-dms(97, 7, 44.78), dms(31, 33, 21.50), 'Waco Union Station, on the Cotton Belt (Brendan, 3 Dec 2026)', 500),
        ('montague', 'CA'): (-122.5266009, 41.7281912, 'Montague, SP depot: the Yreka Western junction (Mississippi Rails; Brendan, 4 Dec 2026)', 400),
        ('willits', 'CA'): (-123.3506, 39.4103, 'Willits depot, NWP (Claude, approximate; the old point was 6 km north)', 600),
        ('gilroy', 'CA'): (-121.5667266, 37.0044785, 'Gilroy, SP depot (Brendan, 4 Dec 2026; extant)', 400),
        ('del monte', 'CA'): (-121.8746838, 36.6003102, 'Del Monte (Brendan, 4 Dec 2026)', 400),
        ('pacific grove', 'CA'): (-121.9193346, 36.6258588, 'Pacific Grove (Brendan, 4 Dec 2026; 1947 USGS Monterey quadrangle)', 400),
        ('monterey', 'CA'): (-121.8911361, 36.6010389, 'Monterey, SP depot (Brendan, 4 Dec 2026; local knowledge)', 400),
        ('salinas', 'CA'): (-121.6566275, 36.6794405, 'Salinas, SP depot (Brendan, 4 Dec 2026; still extant)', 400),
        ('fresno', 'CA'): (-119.792, 36.739, 'Fresno, SP station (Claude, approximate; the U.S. Cities point is a ZIP centroid 7 km off)', 2000),
        ('los gatos', 'CA'): (-121.979, 37.2266, 'Los Gatos (Claude, approximate)', 2000),
        ('lordsburg', 'NM'): (-108.709, 32.349, 'Lordsburg (Claude, approximate; the U.S. Cities point is 7 km off)', 2000),
        ('san francisco third street', 'CA'): (-dms(122, 23, 33.16), dms(37, 46, 42.23), 'San Francisco, the Third and Townsend Streets depot (Brendan, 4 Dec 2026; the earlier point was the later 4th and King station)', 300)}
ALIAS = {('de ridder', 'LA'): ('deridder', 'LA'), ('dallas union depot', 'TX'): ('dallas union station', 'TX'), ('dallas', 'TX'): ('dallas union station', 'TX'),
         ('fort worth', 'TX'): ('fort worth union station', 'TX'), ('fort worth union depot', 'TX'): ('fort worth union station', 'TX')}
SHARE = {('los angeles', 'CA'): 'UP_LOS_ANGELES_CA', ('portland union station', 'OR'): 'PORTLAND_UNION_STATION', ('ogden', 'UT'): 'UP_OGDEN_UT'}
def key(name):
    n, st = split(name); c = canon(n)
    return ALIAS.get((c, st), (c, st))
def gid(name):
    c, st = key(name)
    return SHARE.get((c, st)) or 'SP_' + re.sub(r'\W+', '_', c.upper()).strip('_') + (('_' + st) if st else '')
BOXES = [(-122.75, -122.60, 45.48, 45.56), (-118.26, -118.20, 34.03, 34.08), (-122.34, -122.26, 37.79, 37.83)]     # Portland, Los Angeles, Oakland
def _map_pieces():
    out = []
    for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
        if L['key'].startswith(('spsys', 'wpmw')) or L.get('water') or L.get('ocean'): continue     # not the Western Pacific's track (Brendan, 3 Dec 2026: SP trains were jumping onto it in Oakland)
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
CUTS = [(-122.52, -122.405, 37.634, 37.772),    # the old San Francisco line by Colma: not through to San Francisco after 1942 (Brendan, 3 Dec 2026)
        (-116.1300, -115.5155, 33.24, 33.64),    # the original line along the Salton Sea: the trains take the NTAD reroute (Brendan, 3 Dec 2026)
        (-122.335, -122.250, 37.735, 37.789), (-122.250, -122.236, 37.735, 37.775)]    # Alameda: not on the main line in 1948 (Brendan); the Newark trains leave the main line at San Leandro (his link)    # Alameda: not on the main line in 1948 (Brendan, 3 Dec 2026)    # the original line along the Salton Sea: the trains take the NTAD reroute (Brendan, 3 Dec 2026)
def _colma_cut(c):
    out, cur = [], []
    for p in c:
        if any(b[0] < p[0] < b[1] and b[2] < p[1] < b[3] for b in CUTS):
            if len(cur) > 1: out.append(cur)
            cur = []
        else: cur.append(p)
    if len(cur) > 1: out.append(cur)
    return out
# Tucson - Mescal (Brendan, 1 Jan 2027): the E.P.&S.W. was the westbound track, the SP's own of 1880 the eastbound (from about 1926 to 1952, when the air base had the SP's moved beside the other);
# South Line Junction - South Yard Junction by the E.P.&S.W.'s own Tucson station was given up on 25 January 1942. 'way' W or E leaves the other track out.
MESCAL = [-110.42941036, 31.99166478]                                  # where the two cross
OUT = {'W': {'36th St to Vail Crossovers': 'all', 'Vail Crossovers AZ to AZ/NM State Line': 'west'}, 'E': {'Mescal Jct AZ to South Line Jct': 'all', 'Benson Jct AZ to Mescal Jct': 'west'}}
def _tucson(f, way):
    c, n = f['geometry']['coordinates'], f['properties'].get('name'); k = 'all' if n == 'South Line Jct to Tucson AZ' else OUT.get(way, {}).get(n)
    if way and n == 'Fairbank old mainline?': k = 'all'
    if not k: return c
    if k == 'all': return None
    e = [p for p in c if p[0] > MESCAL[0]]; return [MESCAL] + e if c[0][0] < c[-1][0] else e + [MESCAL]
def _graph(way=None):
    def feed(add):
        T = lambda *a: json.load(open(os.path.join(HERE, 'traces', *a)))['features']
        for f in T('sp', 'sp_system.geojson'):
            for r in up_lines._mr_cut(_tucson(f, way) or []):
                for rr in _colma_cut(r): add(ab_lines._xy(rr), 1.0, 'b', 'sp')
        for f in T('sp', 'sp_system_extra.geojson'):                  # pieces the import set apart (undated abandonment, yards, spurs): only where needed
            for r in up_lines._mr_cut(_tucson(f, way) or []):
                for rr in _colma_cut(r): add(ab_lines._xy(rr), 1.3, 'b', 'sp')
        for f in T('sp', 'bayshore_cutoff_ntad.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'n', 'sp')    # Brendan: SP trains reach Third Street by the Bayshore Cutoff
        for f in T('sp', 'sp_overland.geojson'):
            for r in up_lines._mr_cut(f['geometry']['coordinates']):
                rr = [p for p in r if not (up_lines.NTAD_W < p[0] < up_lines.NTAD_E)]
                for r3 in (_colma_cut(rr) if len(rr) > 1 else []): add(ab_lines._xy(r3), 1.0, 'b', 'sp')
        for f in T('sp', 'sp_ntad.geojson'):
            if f['properties']['dir'] in ('b', 'w'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'n', f['properties']['own'])
        for fn in ('benicia_bridge.geojson', 'summit_tunnel_1.geojson', 'sp_sacramento.geojson', 'oakland_pier.geojson', 'oakland_pier_link.geojson', 'oakland_pier_north.geojson',
                   'dallas_spur.geojson', 'mkt_waxahachie_dallas.geojson', 'salton_sea_ntad.geojson', 'salton_sea_link.geojson', 'sp_links.geojson', 'san_jose_bypass.geojson', 'castroville_monterey.geojson', 'spc_newark_los_gatos.geojson', 'los_altos_vasona.geojson', 'monterey_branch.geojson', 'newark_centerville.geojson', 'san_leandro_link.geojson', 'dallas_wyes.geojson', 'tucumcari_link.geojson', 'cotton_belt_waco.geojson'):
            for f in T('sp', fn): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'sp')
        for f in T('sp', 'new_orleans_ic_approach.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'ic')     # Illinois Central (Brendan)
        for f in T('sp', 'fort_worth_atsf_approach.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'atsf')     # Santa Fe track into Fort Worth Union Station (Brendan)
        for f in T('sp', 'san_diego_atsf.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'atsf')     # the Santa Fe's track into its San Diego station (Brendan, 24 Dec 2026)
        if way == 'W': [add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'sp') for f in T('sp', 'tucson_south_line_link.geojson')]     # the link of 1925, 36th Street - South Line Junction (Brendan's trace)
        for f in T('sp', 'nopb.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'union')
        for f in T('spm', 'spm_mexlist.geojson'):                    # the Southern Pacific of Mexico (MexList, Lowell G. McManus; tools/spm_import.py)
            if not f['properties'].get('est'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'sp')     # (the Oso branch placeholder: replaced by Brendan's Quila - Eldorado trace)
        for fn, own in (('quila_eldorado.geojson', 'sp'), ('ndem_guadalajara.geojson', 'ndem'), ('nacozari.geojson', 'sp')):   # tools/spm_extra_import.py (Brendan, 15 Dec 2026)
            for f in T('spm', fn): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', own)
        for f in T('up', 'la_union_access.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 't', 'union')
        for c in _map_pieces(): add(ab_lines._xy(c), 1.05, 'b', 'none')
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:spsys'] = _graph(); ab_lines.EXT_GRAPH['sk:spsysw'] = _graph('W'); ab_lines.EXT_GRAPH['sk:spsyse'] = _graph('E')
NOTOWN = {('reagan', 'TX'), ('palm springs', 'CA')}     # town point off the line (Table 69): by printed mileage
_ANCH = {}
_SN = {'AZ', 'CA', 'NV', 'OR', 'NM', 'TX', 'LA', 'UT'}
def anchors():
    """piece ends named in the KMZ ("Tucson AZ to Sahuarita AZ"): the start and end points of each piece, by place name"""
    if not _ANCH:
        for f in [g for fn in ('sp_system.geojson', 'sp_system_extra.geojson') for g in json.load(open(os.path.join(HERE, 'traces', 'sp', fn)))['features']]:
            m = re.match(r'^(.+?) to (.+?)$', f['properties']['name'])
            if not m: continue
            c = f['geometry']['coordinates']
            for part, pt in ((m.group(1), c[0]), (m.group(2), c[-1])):
                w = part.split(); st = w[-1] if w and w[-1] in _SN else ''
                nm = canon(' '.join(w[:-1]) if st else part)
                nm = re.sub(r'\s+(jct|existing|new route|old route)$', '', nm)
                _ANCH.setdefault((nm, st), pt); _ANCH.setdefault((nm, ''), pt)
    return _ANCH
_FIX = {}
def spur_fix():
    if not _FIX:
        f = os.path.join(HERE, 'traces', 'sp', 'sp_spur_fix.json')
        _FIX.update(json.load(open(f)) if os.path.exists(f) else {'': 0})
    return _FIX
MEX = {'SON': '26', 'SIN': '25', 'NAY': '18', 'JAL': '14'}
_MX = {}
def mex():
    """Mexican towns (geonamescache, cities over 15,000) and the MexList station buildings, by (name, state)"""
    if not _MX:
        import geonamescache
        for v in geonamescache.GeonamesCache().get_cities().values():
            if v['countrycode'] != 'MX': continue
            st = {b: a for a, b in MEX.items()}.get(v['admin1code'])
            if not st: continue
            n = canon(v['name']); n = re.sub(r'^(heroica|el) ', '', n); n = re.sub(r' (de kino|de hidalgo|del rio)$', '', n)
            _MX.setdefault((n, st), (v['longitude'], v['latitude'], 'town'))
        import unicodedata
        ac = lambda n: canon(unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode())
        mxst = lambda pt: 'SON' if pt[1] > 26.3 else 'SIN' if pt[1] > 22.6 else 'JAL' if pt[0] > -104.3 else 'NAY'
        # the FC del Pacifico timetable points (c. 1960, MexList: tools/spm_extra_import.py) and the Nacozari Railroad's (1951), over the town points
        alias = {'cuidad obregon': 'ciudad obregon', 'emp orendain': 'empalme de orendain', 'emp dist del rio': 'del rio'}
        for fn in ('fcp_points.json', 'nacozari_points.json'):
            for n, pt in json.load(open(os.path.join(HERE, 'traces', 'spm', fn))).items():
                c = ac(n); c = alias.get(c, c)
                if c in ('morada',): continue      # 1960 km 1372: 29 mi from Acaponeta and 12.4 to Ruiz; printed 31 and 11 in 1948: by its mileage, as before
                if (c, mxst(pt)) not in _MX or _MX[(c, mxst(pt))][2] == 'town': _MX[(c, mxst(pt))] = (pt[0], pt[1], 'point')
        # the MexList station buildings come first (Brendan, 15 Dec 2026), and the Nacozari Railroad's station outlines
        for fn in ('spm_stations.json', 'nacozari_buildings.json'):
            for n, pt in json.load(open(os.path.join(HERE, 'traces', 'spm', fn))).items():
                c = ac(n); st = 'SON' if pt[1] > 26.3 else 'SIN' if pt[1] > 22.5 else 'NAY'
                _MX[(c, st)] = (pt[0], pt[1], 'station')
    return _MX
MXHAND = {('el paso union station', 'TX'): (-106.494617, 31.758012, 'El Paso Union Depot, on the line at the foot of San Francisco Street, 1.2 km west of the town point used before (Claude, 28 Dec 2026)'),
          ('corral', 'SON'): (-109.9685279, 27.6305526, 'Corral, at the Tonichi branch junction (MexList; Claude)'),
          ('la dura', 'SON'): (-109.5725897, 28.3838022, 'La Dura, 78 mi along the MexList Tonichi branch from Corral (Claude, approximate)'),
          ('eldorado', 'SIN'): (-107.3712008, 24.3153471, 'Eldorado, the end of Brendan\'s Quila - Eldorado trace'),
          ('guadalajara', 'JAL'): (-103.3523223, 20.6558969, 'Guadalajara, the Nacionales de Mexico station: the end of Brendan\'s NdeM trace from Empalme de Orendain'),
          ('del rio', 'SON'): (-110.1755266, 31.0750021, 'Del Rio, the Nogales - Cananea - Naco junction (MexList)')}
def place(name):
    c, st = key(name)
    if (c, st) in MXHAND: h = MXHAND[(c, st)]; return (h[0], h[1], 'hand', 600)
    f = spur_fix().get(gid(name))
    if f: return (f[0], f[1], 'through line', 300)
    if st in MEX:
        t = mex().get((c, st))
        if not t: return None
        if t[2] in ('station', 'point'): return (t[0], t[1], 'hand', 600)
        G, nodes, tree = ab_lines.graph('sk:spsys'); d, i = tree.query(ab_lines.fwd(t[0], t[1]))
        if d <= 6000: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)     # town centres (geonames), up to 6 km from the line
        return None
    if (c, st) in HAND: h = HAND[(c, st)]; return (h[0], h[1], 'hand', h[3])
    f = spur_fix().get(gid(name))
    if f: return (f[0], f[1], 'through line', 300)
    m = _map().get(gid(name))
    if m: return (m[0], m[1], 'map', 300)
    if (c, st) in NOTOWN: return None
    base = re.sub(r'\s+(union station|union depot|grand central station|kcs depot|sp station|third street|market street|16th street|first street|bus station|sp sta)$', '', c)
    t = _us().get((base, st)) or _us().get((c, st))
    if t:
        G, nodes, tree = ab_lines.graph('sk:spsys'); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 3500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    a = anchors().get((base, st)) or (anchors().get((base, '')) if t else None)     # a state-less piece end only near the town point      # a named piece end, when the town point is not on the track (U.S. Cities points are ZIP centroids)
    if a and (not t or ((a[0] - t[0]) ** 2 * 0.7 + (a[1] - t[1]) ** 2) ** 0.5 * 111 < 15): return (a[0], a[1], 'piece end', 1500)
    if t:                                                            # a town point a little farther off the track (ZIP centroids): the nearest track within 4.5 km
        G, nodes, tree = ab_lines.graph('sk:spsys'); d, i = tree.query(ab_lines.fwd(*t))
        if d <= 4500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
    return None
ab_lines.EXT_PLACE['spsys'] = place
_G2 = ab_lines.EXT_GID.get
class _GS(type(ab_lines.EXT_GID)):
    def get(self, k, d=None):
        return gid(k[1]) if k[0] == 'spsys' else _G2(k, d)
ab_lines.EXT_GID = _GS()
