"""Cotton Belt (St. Louis Southwestern) track for ssw_build.py (Brendan, 15 Dec 2026).
  python3 tools/ssw_import.py <private pipeline dir>
Reads the private traces/ssw/St_Louis_Southwestern.kmz (Mississippi Rails style placemarks by piece, with the SSW Historical Society notes) and Brendan's Rock Island
Little Rock - Memphis trace (rock_island_little_rock_memphis_brendan.kml), and writes:
  traces/ssw/ssw.geojson: every KMZ piece (own sp; the Thebes Bridge and Thebes - St. Louis pieces own mp: SSW trackage rights on the Missouri Pacific);
  traces/ssw/ri_little_rock_memphis_brendan.geojson (own rock: Rock Island, SSW trackage rights Brinkley - Memphis);
  traces/ssw/stlouis_approach.geojson: Union Station - MacArthur Bridge - TRRA East Approach - Valley Junction (see below);
  traces/ssw/ssw_brendan.geojson: Brendan's Memphis Union Station access, Dallas Union Terminal access, Rivervale branch, and the Illinois Central Monroe - Shreveport."""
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
# St. Louis approach by the MacArthur Bridge (Brendan, 15 Dec 2026; he had first said the Eads Bridge): Union Station - his station access (the NYC route's first piece) -
# the TRRA "McArthur Bridge to Union Station to Rankin Ave" piece east to the bridge - part of "Alton & Southern Yard to McArthur Bridge" - the TRRA "East Approach to Valley Jct"
# (in the file all along; Brendan, 17 Dec 2026) - 94 m to Valley Junction. Where it runs on the NYC's St. Louis route (already drawn) it is own none, else own union (TRRA).
R = json.load(open(os.path.join(HERE, 'traces', 'nyc', 'stlouis_nyc_route.geojson')))['features'][0]['geometry']['coordinates']
TR = {f['properties']['name']: f['geometry']['coordinates'] for f in json.load(open(os.path.join(HERE, 'traces', 'nyc', 'trra_stlouis.geojson')))['features'] if f['geometry']['type'] == 'LineString'}
G = nx.Graph()
def add(c):
    for a, b in zip(c, c[1:]): G.add_edge(tuple(a), tuple(b), w=m(a, b))
add(R[:60]); add(TR['McArthur Bridge to Union Station to Rankin Ave']); add(TR['Alton & Southern Yard to McArthur Bridge']); add(TR['East Approach to Valley Jct'])
nodes = list(G.nodes)
for e in [n for n in nodes if G.degree(n) == 1] + nodes[:0]:
    for q in nodes:
        if q != e and m(e, q) < 120 and not G.has_edge(e, q): G.add_edge(e, q, w=m(e, q) + 5)
near = lambda p: min(nodes, key=lambda q: m(p, q))
VALLEY = (-90.15564172170319, 38.597332899725)
p = [list(x) for x in nx.shortest_path(G, near(R[0]), near(TR['East Approach to Valley Jct'][0]), weight='w')]   # by the TRRA East Approach to Valley Jct (Brendan, 17 Dec 2026)
nyc = R[:400]
onnyc = lambda q: min(m(q, r) for r in nyc) < 15
feats, cur, own = [], [], None
for q in p:
    o = 'none' if onnyc(q) else 'union'
    if cur and o != own:
        feats.append((own, cur)); cur = [cur[-1]]
    cur.append(q); own = o
feats.append((own, cur))
km = lambda c: sum(m(x, y) for x, y in zip(c, c[1:])) / 1000
tot = km(p) + m(p[-1], VALLEY) / 1000
print(f'St. Louis approach (MacArthur Bridge): {km(p):.2f} km to the East Approach end + {m(p[-1], VALLEY) / 1000:.2f} km to Valley Junction = {tot / 1.609:.2f} mi (4.3 printed); '
      + ', '.join(f'{o} {km(c):.2f} km' for o, c in feats))
json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'name': f'St. Louis Union Station - MacArthur Bridge - Alton & Southern yard ({o})', 'own': o},
    'geometry': {'type': 'LineString', 'coordinates': c}} for o, c in feats] + [{'type': 'Feature', 'properties': {'name': 'East Approach end - Valley Junction (94 m)',
    'own': 'union'}, 'geometry': {'type': 'LineString', 'coordinates': [p[-1], list(VALLEY)]}}]}, open(os.path.join(OUT, 'stlouis_approach.geojson'), 'w'))
if os.path.exists(os.path.join(OUT, 'stlouis_eads_approach.geojson')): os.remove(os.path.join(OUT, 'stlouis_eads_approach.geojson'))
# Brendan's other traces (15 Dec 2026)
EXTRA = [('memphis_union_station_access_brendan.kml', 'Memphis Union Station access over the river (Memphis Union Station Co.; Brendan)', 'union'),
         ('dallas_union_terminal_access_brendan.kml', 'Cotton Belt, Dallas - Addison line end to Dallas Union Terminal (Brendan)', 'sp'),
         ('rivervale_branch_brendan.kml', 'Cotton Belt, Caraway Junction - Rivervale (Brendan)', 'sp'),
         ('ic_monroe_shreveport_brendan.kml', 'Illinois Central, Monroe - Shreveport (Brendan): the Cotton Belt\'s access to Shreveport Union Station', 'ic')]
ex = []
for fn, nm, own in EXTRA:
    c = lines_of(open(os.path.join(PRIV, 'traces', 'ssw', fn)).read())[0][2]
    ex.append({'type': 'Feature', 'properties': {'name': nm, 'own': own}, 'geometry': {'type': 'LineString', 'coordinates': c}})
    print(f'{fn}: {km(c):.2f} km, own {own}')
json.dump({'type': 'FeatureCollection', 'features': ex}, open(os.path.join(OUT, 'ssw_brendan.geojson'), 'w'))
