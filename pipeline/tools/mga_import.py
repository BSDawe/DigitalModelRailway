"""Three Pennsylvania short lines' track (Brendan, 23 Dec 2026): the Monongahela Railway (his Mississippi Rails KML to the West Virginia line; beyond, OpenStreetMap by his Overpass export: Loveridge Secondary, the bridge and trail to
Fairmont), the Ligonier Valley and the Unity Railways (Mississippi Rails). Raw files: private repo traces/shortlines/. Writes traces/shortlines/mga.geojson, lgv.geojson, unity.geojson. Run: python3 tools/mga_import.py DIR"""
import json, math, os, re, sys
import networkx as nx
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = sys.argv[1]; D = lambda a, b: math.hypot((a[0] - b[0]) * .77, a[1] - b[1]) * 111195
def kml(fn): return [(re.search(r'<name>(.*?)</name>', p)[1].replace('&apos;', "'"), [list(map(float, x.split(',')[:2])) for x in re.search(r'<coordinates>(.*?)</coordinates>', p, re.S)[1].split()]) for p in re.findall(r'<Placemark>.*?</Placemark>', open(os.path.join(S, fn)).read(), re.S)]
ft = lambda n, c, own: dict(type='Feature', properties=dict(name=n, own=own), geometry=dict(type='LineString', coordinates=[list(p) for p in c]))
def out(k, F, src): json.dump(dict(type='FeatureCollection', source=src, features=F), open(os.path.join(H, 'traces', 'shortlines', k + '.geojson'), 'w')); print(k, [(f['properties']['name'], round(sum(D(a, b) for a, b in zip(f['geometry']['coordinates'], f['geometry']['coordinates'][1:])) / 1609.344, 1)) for f in F])
MAIN = ('Brownsville Jct to Adah', 'Cats Run Jct to Adah', 'Cats Run Jct to Martin', 'Martin PA to PA/WV')
F = [ft(n, c, 'mga') for n, c in kml('Monongahela_RR.kml') if n.startswith(MAIN)]
G = nx.Graph()
for f in json.load(open(os.path.join(S, 'monongahela_wv_osm.geojson')))['features']:
    if f['geometry']['type'] != 'LineString': continue
    p = f['properties']; w = 1 if p.get('old_railway_operator') == 'Monongahela' or 'Loveridge' in str(p.get('name')) else 6; c = [tuple(q[:2]) for q in f['geometry']['coordinates']]
    for a, b in zip(c, c[1:]): G.add_edge(a, b, w=D(a, b) * w)
for u in [n for n in G if G.degree(n) == 1]:                       # ends that do not quite meet
    v = min((n for n in G if n != u and not G.has_edge(u, n)), key=lambda n: D(n, u))
    if D(u, v) < 120: G.add_edge(u, v, w=D(u, v) * 6)
near = lambda p: min(G, key=lambda n: D(n, p))
F.append(ft('Pennsylvania line to Fairmont', nx.shortest_path(G, near((-79.9192, 39.7208)), near((-80.14, 39.4811)), weight='w'), 'mga'))
out('mga', F, 'Mississippi Rails (Tony Howe and David Price); West Virginia: OpenStreetMap contributors (ODbL)')
out('lgv', [ft(n, c, 'lgv') for n, c in kml('Ligonier_Valley_RR.kml') if n.startswith('Latrobe')], 'Mississippi Rails (Tony Howe and David Price)')
out('unity', [ft(n, c, 'unity') for n, c in kml('Unity_Ry.kml')], 'Mississippi Rails (Tony Howe and David Price)')
