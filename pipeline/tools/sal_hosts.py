"""traces/sal/sal_links.geojson: joins between the pieces of sal.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after sal_import.py: python3 tools/sal_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'sal'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'sal', 'sal.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='sal'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='sal'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    SV, AT = (-81.100328, 32.072711), (-84.397529, 33.753066)
    F += link('Tavares', S['S24'][-1], to(S['S24'][-1], 'S41')) + link('Tallahassee', S['S50'][0], to(S['S50'][0], 'S19')) + link('Wilmington Union Station', S['S78'][-1], (-77.951584, 34.241688), own='acl')
    # Savannah Union Station, over the Coast Line's lead: the Jacksonville line and the Montgomery line cross it, the Columbia line by its wye
    F += N.cut('Savannah Union Station', 'acl_001', (-81.12977, 32.07086), SV) + N.cut('Savannah', 'acl_001', (-81.14098, 32.07589), (-81.12977, 32.07086))
    _p = to((-81.144283, 32.076541), 'S161'); _q = on('acl_001', _p); F += link('Savannah, Columbia line', _p, _q) + N.cut('Savannah', 'acl_001', tuple(_q), (-81.14098, 32.07589))
    F += way('Atlanta Terminal Station', 'sou_002', S['S184'][-1], AT) + way('Birmingham Terminal Station', 'sou_047', S['S169'][-1], (-86.798216, 33.5222)) + way('Montgomery Union Station', 'wpr_001', S['S114'][0], (-86.314283, 32.380886))
    F += way('Macon Terminal Station', 'wpr_003', S['S107'][-1], (-83.62531, 32.829917), own='mds') + way('Durham Union Station', 'sou_008', S['S151'][0], (-78.904881, 35.99619))
    F += link('Aberdeen & Rockfish, Fayetteville', S['N225'][-1], S['N225'][-2], own='arf')
    _x = min(S['B261'], key=lambda q: N.D(q, to(q, 'S205'))); print('Arcadia', round(N.D(_x, to(_x, 'S205')))); F += link('Arcadia', _x, to(_x, 'S205'))
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'sal', 'sal_links.geojson'), 'w')); print(len(F), 'pieces')
