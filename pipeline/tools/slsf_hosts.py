"""traces/slsf/slsf_links.geojson: joins between the pieces of slsf.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after slsf_import.py: python3 tools/slsf_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'slsf'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'slsf', 'slsf.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='slsf'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='slsf'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    US, KC, MC, BH, WU = (-90.207959, 38.629009), (-94.585725, 39.085712), (-90.0596, 35.13232), (-86.798216, 33.5222), (-97.33018, 37.6845)
    F += way('St. Louis Union Station', 'wab_t015', S['K150'][-1], US) + way('Kansas City Union Station', 'ri_001', (-94.603266, 39.081788), KC) + way('Kansas City Union Station, from the Clinton line', 'ri_003', (-94.502178, 39.110075), KC)
    F += way('Memphis Central Station, from the bridge', 'ri_004', S['K23'][0], MC) + way('Memphis Central Station, from the Birmingham line', 'ict001', to((-90.05975, 35.12692), 'K6'), MC)
    F += way('Birmingham Terminal Station', 'ict004b', (-86.855481, 33.522356), BH) + way('Wichita Union Station', 'atsf_003', S['K62'][0], WU)
    BJ = [-89.642207, 37.023395]; F += link('Brooks Junction', to(BJ, 'K34'), BJ, to(BJ, 'K23'))
    F += link('Red River', S['K110'][0], S['K195'][-1]) + link('Quanah', S['X1002'][-1], to(S['X1002'][-1], 'K193'), own='qap')
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'slsf', 'slsf_links.geojson'), 'w')); print(len(F), 'pieces')
