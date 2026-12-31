"""traces/cei/cei_links.geojson: joins between the pieces of cei.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after cei_import.py: python3 tools/cei_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'cei'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'cei', 'cei.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='cei'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='cei'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
SKIP = set()
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and (k, m) not in SKIP and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    CH, ST, DA, DO, EV, GC = (-87.62921, 41.87167), (-90.207959, 38.629009), (-87.617906, 40.136099), (-87.612228, 41.642832), (-87.577833, 37.976592), (-90.1585, 38.7009)
    F += way('Dearborn Station - Dolton, the Chicago & Western Indiana', 'cwi', S['E21'][-1], CH) + link('Granite City', to(GC, 'E3'), on('gmo_004', GC), own='union') + N.cut('St. Louis, by the Merchants Bridge', 'gmo_004', on('gmo_004', GC), ST)
    F += link('Findlay Junction', S['E33'][-1], to(S['E33'][-1], 'E13')) + link('Woodland Junction', S['E32'][0], to(S['E32'][0], 'E21')) + link('Villa Grove', S['E32'][-1], to(S['E32'][-1], 'E16'))
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'cei', 'cei_links.geojson'), 'w')); print(len(F), 'pieces')
    for f in F: print(f['properties'], [round(x, 4) for x in f['geometry']['coordinates'][0]], [round(x, 4) for x in f['geometry']['coordinates'][-1]], round(sum(N.D(a, b) for a, b in zip(f['geometry']['coordinates'], f['geometry']['coordinates'][1:]))))
