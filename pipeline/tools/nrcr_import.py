"""traces/nrcr/nrcr.geojson: the Northern Railway of Costa Rica, Limon - Siquirres - San Jose - Alajuela and La Junta - Guapiles, from Brendan's OpenStreetMap export of Nicaragua and Costa Rica (Overpass, 31 Dec 2026; raw file in the private repo):
the shortest way over the export's ways from station to station. Run: python3 -I tools/nrcr_import.py. The export also has the Pacific Railway (San Jose - Puntarenas), the Ferrocarril del Sur and the railways of Nicaragua; no times for those."""
import collections, heapq, json, math, os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); s = open(os.path.join(H, 'traces', 'nrcr', 'nicaragua_costa_rica_overpass.kml')).read()
D = lambda a, b: math.hypot((a[0] - b[0]) * 109.7, (a[1] - b[1]) * 110.6)      # km, at 10 degrees north
W = [[tuple(round(float(x), 7) for x in q.split(',')[:2]) for q in re.search(r'<coordinates>([^<]*)', p)[1].split()] for p in re.findall(r'<Placemark.*?</Placemark>', s, re.S)
     if '<LineString' in p and re.search(r'"railway">\s*<value>(rail|disused|abandoned|razed|narrow_gauge|dismantled)<', p)]
W = [c for c in W if c[0][1] < 11.1]; G = collections.defaultdict(dict)
for c in W:
    for a, b in zip(c, c[1:]): G[a][b] = G[b][a] = D(a, b)
for e in {c[i] for c in W for i in (0, -1)}:                          # ends that miss each other by up to 30 m
    for q in list(G):
        if q != e and abs(q[0] - e[0]) < .001 and D(q, e) < .03: G[e].setdefault(q, D(q, e) * 3); G[q].setdefault(e, D(q, e) * 3)
near = lambda p: min(G, key=lambda q: D(p, q))
def path(a, b):
    a, b = near(a), near(b); Q = [(0, a)]; B = {a: (0, None)}
    while Q:
        d, u = heapq.heappop(Q)
        if u == b: break
        if d > B[u][0]: continue
        for v, w in G[u].items():
            if v not in B or d + w < B[v][0]: B[v] = (d + w, u); heapq.heappush(Q, (d + w, v))
    r = [b]
    while B[r[-1]][1]: r.append(B[r[-1]][1])
    return r[::-1]
ST = {'Limon': (-83.0327, 9.9901), 'La Junta': (-83.52406, 10.10904), 'Siquirres': (-83.50375, 10.09813), 'Turrialba': (-83.6828, 9.9043), 'Cartago': (-83.92202, 9.86661), 'San Jose': (-84.06867, 9.93466), 'Alajuela': (-84.2117, 10.0128), 'Guapiles': (-83.7833, 10.2167)}
F = []
for ab in (('Limon', 'Siquirres'), ('Siquirres', 'Turrialba'), ('Turrialba', 'Cartago'), ('Cartago', 'San Jose'), ('San Jose', 'Alajuela'), ('Siquirres', 'Guapiles')):
    r = path(ST[ab[0]], ST[ab[1]]); print(*ab, round(sum(D(a, b) for a, b in zip(r, r[1:])) / 1.609344, 1), 'mi', r[0], r[-1])
    F.append(dict(type='Feature', properties=dict(name=' - '.join(ab)), geometry=dict(type='LineString', coordinates=[list(p) for p in r])))
json.dump(dict(type='FeatureCollection', source='OpenStreetMap contributors (ODbL), export by Brendan Dawe', features=F), open(os.path.join(H, 'traces', 'nrcr', 'nrcr.geojson'), 'w'))
