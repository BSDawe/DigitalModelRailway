"""Cotton Belt (St. Louis Southwestern) track for ssw_build.py (Brendan, 15 Dec 2026).
  python3 tools/ssw_import.py <private pipeline dir>
Reads the private traces/ssw/St_Louis_Southwestern.kmz (Mississippi Rails style placemarks by piece, with the SSW Historical Society notes) and Brendan's Rock Island
Little Rock - Memphis trace (rock_island_little_rock_memphis_brendan.kml), and writes:
  traces/ssw/ssw.geojson: every KMZ piece (own sp; the Thebes Bridge and Thebes - St. Louis pieces own mp: SSW trackage rights on the Missouri Pacific);
  traces/ssw/ri_little_rock_memphis_brendan.geojson (own rock: Rock Island, SSW trackage rights Brinkley - Memphis);
  traces/ssw/stlouis_eads_approach.geojson: Union Station - 14th St. - tunnel - Eads Bridge - Relay (the NYC's St. Louis route, already drawn: own none) and Relay - M&O Jct. -
    the Cotton Belt Wye - Valley Junction over the Terminal Railroad Association (traces/nyc/trra_stlouis.geojson; own union). Brendan: Cotton Belt trains used the Eads Bridge
    over TRRA tracks. The shortest TRRA path backs into Wiggins No. 5 yard; it is cut out with a short join there (Claude)."""
import json, math, os, re, sys, zipfile, html
import networkx as nx
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRIV = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', '..', 'digitalmodelrailwayprivate', 'pipeline')
OUT = os.path.join(HERE, 'traces', 'ssw'); os.makedirs(OUT, exist_ok=True)
m = lambda a, b: math.hypot((a[0] - b[0]) * 87000, (a[1] - b[1]) * 111100)
def lines_of(kml):
    out = []
    for pm in re.findall(r'<Placemark.*?</Placemark>', kml, re.S):
        if '<LineString' not in pm: continue
        n = re.search(r'<name>(.*?)</name>', pm, re.S); n = html.unescape(n.group(1).strip()) if n else ''
        d = re.search(r'<description>(.*?)</description>', pm, re.S)
        d = ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', html.unescape(d.group(1)))).split()) if d else ''
        c = [[round(float(v), 7) for v in x.split(',')[:2]] for x in re.search(r'<coordinates>(.*?)</coordinates>', pm, re.S).group(1).split()]
        out.append((n, d, c))
    return out
K = zipfile.ZipFile(os.path.join(PRIV, 'traces', 'ssw', 'St_Louis_Southwestern.kmz')).read('doc.kml').decode()
feats = []
for n, d, c in lines_of(K):
    own = 'mp' if n in ('Thebes Bridge', 'Thebes to St. Louis') else 'sp'
    feats.append({'type': 'Feature', 'properties': {'name': n, 'desc': d[:300], 'own': own}, 'geometry': {'type': 'LineString', 'coordinates': c}})
json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(OUT, 'ssw.geojson'), 'w'))
print('ssw.geojson', len(feats), 'pieces')
n, d, c = lines_of(open(os.path.join(PRIV, 'traces', 'ssw', 'rock_island_little_rock_memphis_brendan.kml')).read())[0]
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'name': 'Rock Island, Little Rock - Memphis (Brendan, 15 Dec 2026)', 'own': 'rock',
          'src': 'Brendan (Google Earth): Rock Island track, Cotton Belt trackage rights Brinkley - Memphis'}, 'geometry': {'type': 'LineString', 'coordinates': c}}]},
          open(os.path.join(OUT, 'ri_little_rock_memphis_brendan.geojson'), 'w'))
# St. Louis approach
R = json.load(open(os.path.join(HERE, 'traces', 'nyc', 'stlouis_nyc_route.geojson')))['features'][0]['geometry']['coordinates']
relay = (-90.1644, 38.6276); i = min(range(len(R)), key=lambda k: m(R[k], relay)); head = R[:i + 1]
G = nx.Graph()
T = [f for f in json.load(open(os.path.join(HERE, 'traces', 'nyc', 'trra_stlouis.geojson')))['features'] if f['geometry']['type'] == 'LineString']
for f in T:
    cc = f['geometry']['coordinates']
    for a, b in zip(cc, cc[1:]): G.add_edge(tuple(a), tuple(b), w=m(a, b))
nodes = list(G.nodes)
for f in T:
    cc = f['geometry']['coordinates']
    for e in (cc[0], cc[-1]):
        for q in nodes:
            if tuple(e) != q and m(e, q) < 60 and not G.has_edge(tuple(e), q): G.add_edge(tuple(e), q, w=m(e, q) + 5)
near = lambda p: min(nodes, key=lambda q: m(p, q))
VALLEY = (-90.15564172170319, 38.597332899725)
p = [list(x) for x in nx.shortest_path(G, near(head[-1]), near(VALLEY), weight='w')]
top = max(range(len(p)), key=lambda k: p[k][1] if -90.178 < p[k][0] < -90.170 and 38.615 < p[k][1] < 38.625 else -1)     # the reversal into Wiggins No. 5 yard
a = max(k for k in range(top) if p[k][1] < 38.6190); b = min(k for k in range(top, len(p)) if p[k][1] < 38.6190)
p = p[:a + 1] + p[b:]
p.append(list(VALLEY))
km = lambda c: sum(m(x, y) for x, y in zip(c, c[1:])) / 1000
print(f'St. Louis approach: Union Station - Relay {km(head):.2f} km, Relay - Valley Junction {km(p):.2f} km (cut {b - a - 1} points at Wiggins), total {(km(head) + km(p)) / 1.609:.2f} mi (4.3 printed)')
json.dump({'type': 'FeatureCollection', 'features': [
    {'type': 'Feature', 'properties': {'name': 'St. Louis Union Station - tunnel - Eads Bridge - Relay (the NYC St. Louis route)', 'own': 'none'}, 'geometry': {'type': 'LineString', 'coordinates': head}},
    {'type': 'Feature', 'properties': {'name': 'Relay - M&O Jct. - Cotton Belt Wye - Valley Junction (TRRA; Claude, from the TRRA pieces)', 'own': 'union'}, 'geometry': {'type': 'LineString', 'coordinates': [head[-1]] + p}}]},
    open(os.path.join(OUT, 'stlouis_eads_approach.geojson'), 'w'))
