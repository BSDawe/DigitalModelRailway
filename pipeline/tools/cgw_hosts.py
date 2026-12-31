"""traces/cgw/cgw_links.geojson: joins between the pieces of cgw.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after cgw_import.py: python3 tools/cgw_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'cgw'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'cgw', 'cgw.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='cgw'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='cgw'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
SKIP = set()
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and (k, m) not in SKIP and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    GC, UDP, GN, DEP, KC, OMA, DM, DUB = (-87.63416, 41.87401), (-93.08499, 44.94703), (-93.26798, 44.98601), (-94.8521, 39.7588), (-94.58572, 39.08571), (-95.9297, 41.2506), (-93.62288, 41.58378), (-90.65700, 42.50100)
    ED = (-90.64153, 42.49014); LV = (-94.90879, 39.31869)
    F += way('Forest Park - Grand Central Station', 'onsoo001', S['C29'][-1], GC)
    F += way('Galena Junction - East Dubuque, over the Burlington', 'cbq_005', S['C31'][-1], ED) + link('East Dubuque', on('cbq_005', ED), on('ict005', ED), own='ic') + N.cut('Dubuque bridge, over the Illinois Central', 'ict005', on('ict005', ED), on('ict005', S['C26'][-1])) + link('Dubuque', on('ict005', S['C26'][-1]), S['C26'][-1])
    F += way('St. Paul Union Depot', 'cnw_011', S['C33'][-1], UDP) + N.cut('St. Paul - Minneapolis, over the Great Northern', 'gnmwt001', UDP, GN) + way('Minneapolis', 'gnmwt001', S['M47'][-1], GN, own='mstl')
    F += way('St. Joseph', 'cbq_022', S['C23'][0], DEP) + N.cut('St. Joseph - Bee Creek Junction, over the Santa Fe', 'atsf_042', DEP, on('atsf_042', S['C22'][-1])) + link('Bee Creek Junction', on('atsf_042', S['C22'][-1]), S['C22'][-1])
    q = min(S['Y68'], key=lambda r: N.D(on('cbq_002', r), r) + 1e-3 * N.D(r, S['K283'][-1])); print('Stillings', round(N.D(on('cbq_002', q), q)), q)
    F += link('Beverly', S['C22'][0], on('cbq_002', S['C22'][0])) + N.cut('Beverly - East Leavenworth, over the Burlington', 'cbq_002', on('cbq_002', S['C22'][0]), on('cbq_002', q)) + link('East Leavenworth', on('cbq_002', q), q, own='cbq') + link('Stillings', to(S['K283'][-1], 'Y68'), S['K283'][-1], own='union') + link('Leavenworth', to(LV, 'K283'), on('mp_010', LV), own='mp') + N.cut('Leavenworth - Kansas City, over the Missouri Pacific', 'mp_010', on('mp_010', LV), KC)
    a = S['M25'][0]; q = on('wab_t017', a); F += link('Albia', a, q, own='mstl') + N.cut('Albia, over the Wabash', 'wab_t017', tuple(q), (-92.80765, 41.03278))
    F += link('Waverly', S['C0'][-1], S['C1'][0]) + link('Albert Lea', S['M40'][0], S['M39'][-1], own='mstl') + link('Corwith', S['M13'][0], to(S['M13'][0], 'M9'), own='mstl')
    F += way('Council Bluffs - Omaha', 'cbq_001', S['C7'][-1], OMA)
    F += link('Des Moines Union Railway, east', S['C24'][0], S['I344'][-1], own='union') + link('Des Moines Union Railway, south', S['I348'][-1], to(S['I348'][-1], 'I344'), own='union') + link('Des Moines Union Railway, river', S['I348'][0], to(S['I348'][0], 'C23'), own='union')
    RO, DC = S['C17'][-1], (-92.85401, 44.02746)
    F += link('Rochester', RO, on('cnw_001', RO)) + N.cut('Rochester - Dodge Center, over the Chicago & North Western', 'cnw_001', on('cnw_001', RO), on('cnw_001', to(DC, 'C36'))) + link('Dodge Center', on('cnw_001', to(DC, 'C36')), to(DC, 'C36'))
    a = S['M21'][-1]; b = S['M39'][-1]
    F += link('Mason City, north', a, on('ri_001', a), own='mstl') + N.cut('Mason City - Albert Lea, over the Rock Island', 'ri_001', on('ri_001', a), on('ri_001', b)) + link('Albert Lea', on('ri_001', b), b, own='mstl')
    SP, RU = (-95.1471, 43.14454), S['M11'][-1]
    F += link('Spencer', to(SP, 'M0'), on('milwmw11', to(SP, 'M0')), own='mstl') + N.cut('Spencer - Ruthven, over the Milwaukee Road', 'milwmw11', on('milwmw11', to(SP, 'M0')), on('milwmw11', RU)) + link('Ruthven', on('milwmw11', RU), RU, own='mstl')
    FD, TA = S['M7'][0], S['M10'][-1]
    F += link('Fort Dodge', FD, on('ict005', FD), own='mstl') + N.cut('Fort Dodge - Tara, over the Illinois Central', 'ict005', on('ict005', FD), on('ict005', TA)) + link('Tara', on('ict005', TA), TA, own='mstl')
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'cgw', 'cgw_links.geojson'), 'w')); print(len(F), 'pieces')
    for f in F: print(f['properties'], [round(x, 4) for x in f['geometry']['coordinates'][0]], [round(x, 4) for x in f['geometry']['coordinates'][-1]], round(sum(N.D(a, b) for a, b in zip(f['geometry']['coordinates'], f['geometry']['coordinates'][1:]))))
