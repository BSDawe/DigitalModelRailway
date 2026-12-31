"""traces/slr/slr_links.geojson: joins between the pieces of slr.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after slr_import.py: python3 tools/slr_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'slr'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'slr', 'slr.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='slr'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='slr'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
SKIP = set()
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and (k, m) not in SKIP and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    WF, DQ, DU, CU, BR = (-98.49073, 33.91593), (-94.337, 34.03641), (-98.34325, 32.08334), (-107.407341, 24.802832), (-98.875806, 32.723257)
    k = min((k for k in N.L if k.startswith('cbq_')), key=lambda k: min((N.D(q[:2], S['X1411'][-1]) for q in N.L[k]['route']), default=9e9))
    F += way('Wichita Falls, over the Wichita Valley', k, S['X1411'][-1], WF, own='wfs')
    F += link('De Queen', S['R1091'][0], DQ, own='dqe', est=True) + link('De Queen', S['R1095'][0], DQ, own='dqe', est=True) + link('Dublin', S['X1415'][-1], DU, own='wfs')
    MW = [tuple(q) for q in json.load(open(os.path.join(H, 'traces', 'slr', 'montana_western_brendan.geojson')))['features'][0]['geometry']['coordinates']]      # Brendan's trace, 31 Dec 2026
    F += link('Valier - Conrad', *MW, (-111.94145, 48.1746), own='mtw')      # its last 130 m to the Great Northern's station: Claude's
    # Rock Island - Milan over the Rock Island; Milan - Southern Junction, the Rock Island's branch, is on no file: town to town, dashed
    MI = to((-90.5721, 41.4531), 'I7114'); print('Milan', round(N.D(MI, (-90.5721, 41.4531))))
    F += link('Milan - Southern Junction', MI, (-90.6690, 41.3806), (-90.6720, 41.3320), S['S0'][-1], own='rock', est=True) + link('Rock Island', S['I7114'][-1], (-90.55858, 41.50902), own='rock')
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'slr', 'slr_links.geojson'), 'w')); print(len(F), 'pieces')
    for f in F: print(f['properties'], [round(x, 4) for x in f['geometry']['coordinates'][0]], [round(x, 4) for x in f['geometry']['coordinates'][-1]], round(sum(N.D(a, b) for a, b in zip(f['geometry']['coordinates'], f['geometry']['coordinates'][1:]))))
