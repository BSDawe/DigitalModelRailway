"""traces/tp/tp_links.geojson: joins between the pieces of tp.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after tp_import.py: python3 tools/tp_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'tp'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'tp', 'tp.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='tp'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='tp'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
SKIP = set()
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and (k, m) not in SKIP and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    SB, EP, DA, FW, TX, HB, CJ, TI, LU, AL = (-105.33864, 31.16778), (-106.49462, 31.75801), (-96.80849, 32.77604), (-97.3262, 32.7462), (-94.04189, 33.41829), (-86.952756, 38.299175), (-86.099416, 38.30298), (-92.35118, 33.62453), (-94.73192, 31.33509), (-92.444, 31.308)
    F += way('Sierra Blanca, the Southern Pacific', 'spsys007a', S['T19'][0], SB) + N.cut('Sierra Blanca - El Paso, over the Southern Pacific', 'spsys007a', SB, EP)
    F += way('Huey P. Long Bridge', 'spsys007a', S['T0'][0], tuple(on('spsys007a', S['L326'][0]))) + link('Huey P. Long Bridge', on('spsys007a', S['L326'][0]), S['L326'][0], own='union')
    F += way('Dallas Union Terminal, from the west', 'cbq_008', S['T24'][-1], DA) + link('Dallas Union Terminal, from the south', S['X701'][-1], DA, own='union') + link('Dallas, Santa Fe Junction', S['X701'][0], S['X1172'][-1], own='sp') + link('New Orleans Public Belt', S['L326'][-1], S['L325'][0], own='union', est=True)
    F += way('Fort Worth, from the north', 'mkt_005', S['T30'][0], FW) + link('Fort Worth, Texas & Pacific Station', to(FW, 'T19'), FW)
    F += link('Texarkana Union Station, from Marshall', S['T27'][-1], TX) + link('Texarkana Union Station, from Paris', S['T28'][0], TX) + link('Alexandria Union Station', to(AL, 'T0'), AL, est=True)
    F += link('Huntingburg', min((S['I428'][0], S['I428'][-1]), key=lambda q: N.D(q, HB)), HB, own='fer') + link('Corydon Junction', min((S['I436'][0], S['I436'][-1]), key=lambda q: N.D(q, CJ)), CJ, own='lnac')
    F += way('Banks - Tinsman, over the Rock Island', 'ri_030', min((S['R250'][0], S['R250'][-1])), TI, own='wov')
    for k in ('spsys064', 'spsys072a', 'spsys074') + tuple(k for k in N.L if k.startswith('spsys')):
        r = [q[:2] for q in N.L.get(k, dict(route=[]))['route'] if abs(q[0] + 94.72) < .04 and abs(q[1] - 31.36) < .04]
        if r and min(N.D(q, LU) for q in r) < 60:
            q = min(((N.D(to(p, m), p), tuple(p), m) for p in N.put([list(x) for x in r], LU) for m in ('X1245', 'X1246')), default=None); print('Prosser', k, q)
            if q[0] < 400: F += link('Prosser', to(q[1], q[2]), q[1], own='anr') + N.cut('Prosser - Lufkin, over the Texas & New Orleans', k, q[1], LU); break
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'tp', 'tp_links.geojson'), 'w')); print(len(F), 'pieces')
    for f in F: print(f['properties'], [round(x, 4) for x in f['geometry']['coordinates'][0]], [round(x, 4) for x in f['geometry']['coordinates'][-1]])
