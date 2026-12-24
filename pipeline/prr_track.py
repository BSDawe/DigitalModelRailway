"""The Pennsylvania system's track (a helper: prr_build.py and tools/prr_lines.py import it): Brendan's Mississippi Rails KMZ with his edits (tools/prr_import.py), Claude's joins (prr_links.geojson),
the Seashore Lines' Reading side (tools/prsl_import.py), Brendan's Winslow Junction and Camden traces. One graph for the P.R.R., the Long Island and the P.-R.S.L.; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=38.5 +lat_2=42 +lon_0=-80 +lat_0=40 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
FILES = [os.path.join(HERE, 'traces', *p) for p in (('prr', 'prr.geojson'), ('prr', 'prr_links.geojson'), ('prr', 'prr_hosts.geojson'), ('prsl', 'prsl.geojson'), ('prsl', 'prsl_links.geojson'), ('prsl', 'brendan_camden.geojson'), ('prr', 'brendan_pieces.geojson'))]
OWN = {'nylb': 'union', 'cnj': 'prr', 'rdg': 'prr', 'wm': 'prr', 'cei': 'prr'}       # small pieces of railways not on the map yet; the New York & Long Branch was the P.R.R.'s and the Jersey Central's together: the joint colour (V488)
# Brendan's corrections of 22 Dec 2026, on top of the importer's file
DROP = {'Original route Philadelphia'}                            # Bala - Ardmore by the first line: abandoned in 1850
NOPASS = [('Buffalo trackage rights', None), ('Untitled Path', (-73.96, 40.730, -73.92, 40.755))]      # the Lower Montauk line's yard lead: no way into the Pennsylvania Station tunnels
COST = {n: 1.6 for n in ('Edgemoor to Newport', 'East Pittsburgh Branch', 'Wilmerding Branch', 'Wilmerding Branch existing', 'Allegheny Portage RR', 'Bolivar PA to Sheridan PA', 'LeMoyne PA to Marysville PA', 'Elloitt PA to Woods Run PA', 'Bradford OH to New Paris OH')}    # beside the main line: through trains keep to the main line
BROAD = [-75.165469, 39.953025]                                    # Broad Street Station and Suburban Station at Brendan's points, each on its own tracks
SUBURBAN = [-75.16675, 39.953972]
UP = 'Philadelphia Broad St Station to West Philadelphia'          # 30th Street, upper level: east and west, into Broad Street and Suburban Station
def _east_river():
    A = {}
    for f in json.load(open(os.path.join(HERE, 'traces', 'maritimes', 'nec.geojson')))['features']:
        for k in ('536331', '388723', '388832'):
            if f'FRA arc {k} ' in f['properties']['name']: A[k] = [q[:2] for q in f['geometry']['coordinates']]
    return A['536331'] + A['388723'][1:] + [q for q in A['388832'][1:] if q[0] < -73.947]
def _fix(f):
    n = f['properties'].get('name'); g = f['geometry']
    if n in DROP: return None
    for m, box in NOPASS:
        if n == m and (box is None or box[0] < g['coordinates'][0][0] < box[2] and box[1] < g['coordinates'][0][1] < box[3]): return None
    if n == UP: c = [q[:2] for q in g['coordinates'] if q[0] < -75.1690]; f = dict(f, geometry=dict(type='LineString', coordinates=[BROAD] + c if c[0][0] > c[-1][0] else c + [BROAD]))
    if n == 'Suburban Station': c = [q[:2] for q in g['coordinates']]; c[0 if c[0][0] > c[-1][0] else -1] = SUBURBAN; f = dict(f, geometry=dict(type='LineString', coordinates=c))
    if n == 'York PA to LeMoyne PA': f = dict(f, geometry=dict(type='LineString', coordinates=[q for q in g['coordinates'] if q[1] < 40.2392]))      # into Harrisburg by Brendan's curve onto the bridge
    if n == 'Sunnyside NY to Manhattan Transfer':                 # the East River tunnels on the surveyed line, the one the New Haven's trains have (Brendan, 23 Dec 2026: clean up): one alignment, from Penn Station to Hunterspoint Avenue
        c = [q[:2] for q in g['coordinates']]; c = c if c[0][0] < c[-1][0] else c[::-1]; f = dict(f, geometry=dict(type='LineString', coordinates=[q for q in c if q[0] < -73.9945] + _east_river()))
    if n == 'Bushwick Jct to Long Island City': f = dict(f, properties=dict(f['properties'], cost=1.03), geometry=dict(type='LineString', coordinates=[[-73.905671, 40.714484], [-73.906253, 40.714683]] + [q[:2] for q in g['coordinates'][1:]]))      # the Lower Montauk line: its end put on the track it leaves
    if n in COST: f = dict(f, properties=dict(f['properties'], cost=COST[n]))
    return f
def features():
    out = []
    for fn in FILES:
        if os.path.exists(fn): out += [f for f in map(_fix, json.load(open(fn))['features']) if f]
    return out
LOW = {'Philadelphia PA to Lancaster PA', 'Philadelphia PA to Media PA', 'Untitled Path', 'Delaware Extension'}
def feed(add):
    NAMES.clear()
    for f in features():
        g = f['geometry']; p = f['properties']
        for c in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']):
            NAMES.append(p.get('name') or ''); add(ab_lines._xy([q[:2] for q in c]), p.get('cost', 1.0), 'b', OWN.get(p['own'], p['own']))
NAMES = []
def levels(g, NAMES=NAMES, LOW=LOW, T=_T):
    """30th Street: the upper level and the lower cross without touching (joined only at the west end and, by the Market Street - Grays Ferry line, at the south)"""
    G, nodes, tree = g; cut = []
    fid = lambda n, m: {NAMES[d['fid'] - 1] for _, v, d in G.edges(n, data=True) if v != m and d['fid']}
    x0, y0 = T.transform(-75.192, 39.9485); x1, y1 = T.transform(-75.160, 39.9662)
    for u, v, d in G.edges(data=True):
        if d['src'] != 'join' or not (x0 < u[0] < x1 and y0 < u[1] < y1): continue
        a, b = fid(u, v), fid(v, u)
        if {UP, 'Suburban Station'} <= a | b and u[0] > _T.transform(-75.1715, 39.954)[0]: cut.append((u, v)); continue
        for p, q in ((a, b), (b, a)):
            if p & {UP, 'Market St to Grays Ferry'} and (q & LOW if LOW else q - {UP}): cut.append((u, v)); break
    # the tunnels run under Long Island City: no way from them to the station there or to the Lower Montauk line (Brendan, 23 Dec 2026)
    L = lambda s: any(n.startswith(('Bushwick Jct to Long Island City', 'Hunterspoint Avenue to Long Island City')) for n in s); S = {'Sunnyside NY to Manhattan Transfer'}
    cut += [(u, v) for u, v, d in G.edges(data=True) if d['src'] == 'join' and (S & fid(u, v) and L(fid(v, u)) or S & fid(v, u) and L(fid(u, v)))]
    G.remove_edges_from(set(cut)); return g
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'prr_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = levels(ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True))
    pickle.dump(g, open(p, 'wb')); return g
