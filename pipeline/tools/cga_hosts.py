"""traces/cga/cga_links.geojson: joins between the pieces of cga.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after cga_import.py: python3 tools/cga_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'cga'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'cga', 'cga.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='cofg'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='cofg'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    ATL = (-84.397529, 33.753066);
    F += N.cut('East Point - Atlanta, over the Atlanta & West Point', 'wpr_001', (-84.440204, 33.682583), ATL) + link('East Point', S['C9'][-1], on('wpr_001', S['C9'][-1]))
    _a = next(f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'wpr', 'wpr.geojson')))['features'] if min(N.D(q, (-84.392525, 33.75488)) for q in f['geometry']['coordinates']) < 60 and min(N.D(q, (-84.40834, 33.74297)) for q in f['geometry']['coordinates']) < 60)      # the A. & W. P.'s own track on to Union Station: the Florida trains between the two stations
    _a = [q for q in _a if q[1] > 33.7525 and q[0] > -84.399]; print('Atlanta, Union Station - Terminal Station', _a[0], _a[-1], len(_a)); F += link('Atlanta, Union Station - Terminal Station', *_a, own='wpr') + link('Atlanta Union Station', min(_a, key=lambda q: N.D(q, (-84.392525, 33.75488))), (-84.392525, 33.75488), own='wpr') + link('Atlanta Terminal Station', ATL, min(_a, key=lambda q: N.D(q, ATL)), own='wpr')
    _n = (-84.797148, 33.370361); F += link('Newnan', _n, on('wpr_001', _n)) + N.cut('Newnan - East Point, over the Atlanta & West Point', 'wpr_001', tuple(on('wpr_001', _n)), (-84.440204, 33.682583))
    F += way('Birmingham Terminal Station', 'sou_047', (-86.76157, 33.533766), (-86.798216, 33.5222)) + way('Montgomery Union Station', 'ln_001', S['D23'][0], (-86.314283, 32.380886)) + way('Augusta Union Station', 'acl_010', S['C15'][-1], (-81.96266, 33.472))
    F += way('Chattanooga Terminal Station', 'sou_002', S['C6'][-1], (-85.30627, 35.0377)) + way('Dothan, the Atlanta & St. Andrews Bay station', 'asab', (-85.381747, 31.225618), (-85.37411, 31.231398)) + link('Opelika', S['D33'][0], to(S['D33'][0], 'D14'), own='wpr')
    F += link('Macon Terminal Station', (-83.62531, 32.829917), to((-83.62531, 32.829917), 'C13')) + link('Macon Terminal Station', (-83.62531, 32.829917), to((-83.62531, 32.829917), 'C14')) + link('Augusta, the Georgia & Florida', S['G239'][-1], to(S['G239'][-1], 'C15'), est=True, own='gaf')
    for f in F:
        if f['properties']['name'].startswith('East Point - Atlanta'): f['properties']['own'] = 'wpr'
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'cga', 'cga_links.geojson'), 'w')); print(len(F), 'pieces')
