"""traces/mp/mp_links.geojson: joins between the pieces of mp.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after mp_import.py: python3 tools/mp_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'mp'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'mp', 'mp.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='mp'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='mp'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
def bit(k, a, b):
    """a piece's points between the ones nearest a and b"""
    c = S[k]; i, j = sorted(min(range(len(c)), key=lambda n: N.D(c[n], p)) for p in (a, b)); return c[i:j + 1]
HB = {f['properties']['name'].split()[-1]: f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'hbt', 'hbt.geojson')))['features']}
if __name__ == '__main__':
    US, KC, ME, FW, HO, GA, OM, PU, BR, NO, BE, CE = (-90.207959, 38.629009), (-94.585725, 39.085712), (-90.0556, 35.13245), (-97.3262, 32.7462), (-95.35671, 29.75679), (-94.80058, 29.30265), (-95.9287, 41.25119), (-104.61332, 38.26129), (-91.18996, 30.44102), (-90.07759, 29.94581), (-94.09334, 30.08049), (-89.1359, 38.52883)
    F += way('St. Louis Union Station', 'slsf_002', (-90.21957, 38.62423), US) + way('St. Louis Union Station', 'slsf_002', (-90.23673, 38.62961), US) + way('St. Louis Union Station, from the Illinois side', 'sswt001', S['P680'][-1], US)
    F += way('Kansas City Union Station, from the east', 'gmo_003', (-94.48131, 39.11402), KC) + way('Kansas City Union Station, from Leeds', 'gmo_003', (-94.50052, 39.113), KC) + way('Kansas City Union Station, from the west', 'cbq_002', (-94.59196, 39.10782), KC)
    F += way('Omaha Union Station', 'upmw1a', S['N124'][0], OM, own='up') + way('Pueblo Union Depot', 'atsf_006', S['P876'][-1], PU)
    F += way('Memphis Union Station', 'sswt001m', S['P139'][-1], ME) + way('Memphis Union Station, from Marianna', 'sswt001m', S['P679'][-1], ME)
    F += N.cut('New Orleans, over the Illinois Central', 'ict040', on('ict040', S['P2'][-1]), NO) + link('Baton Rouge Bridge', S['P2'][-1], on('ict040', S['P2'][-1]))
    F += way('De Quincy - Beaumont, over the Kansas City Southern', 'mkt_002', S['P9'][-1], BE) + way('Beaumont', 'mkt_002', S['P15'][-1], BE)
    F += way('Houston - Algoa, over the Santa Fe', 'atsf_005', S['P31'][-1], HO) + way('Houston Union Station, from Palestine', 'ri_058', S['P257'][0], HO) + link('Houston Union Station, from Galveston', (-95.34484, 29.74709), on('atsf_005', (-95.34484, 29.74709)), own='union') + N.cut('Houston Union Station, from Galveston', 'atsf_005', on('atsf_005', (-95.34484, 29.74709)), HO)
    q = to(S['P16'][-1], 'P16'); p = min(N.put([list(x[:2]) for x in HB['8']], tuple(q)), key=lambda x: N.D(x, q)); r = on('ri_058', min(HB['8'], key=lambda x: N.D(on('ri_058', x), x)))
    print('HBT', round(N.D(p, q)), 'm'); c = N.put(N.put([list(x[:2]) for x in HB['8']], tuple(p)), tuple(r)); i, j = sorted((N.near(c, p), N.near(c, r))); F += link('Houston Belt & Terminal', *c[i:j + 1], own='union') + link('Houston Belt & Terminal, from Beaumont', q, p, own='union') + N.cut('Houston Union Station, from Beaumont', 'ri_058', on('ri_058', r), HO)
    F += way('Galveston Union Station', 'spsys054', (-94.86291, 29.28868), GA, own='union')
    A = on('spsys074', (-97.754, 30.268)); F += link('Austin', to(A, 'P267') if N.D(to(A, 'P267'), A) < N.D(to(A, 'P266'), A) else to(A, 'P266'), A) + N.cut('Austin station', 'spsys074', A, (-97.74324, 30.26684)) + link('Alexandria, to the station with the Texas & Pacific', S['P127'][-1], (-92.444, 31.308), est=True)
    F += link('Fort Worth, Texas & Pacific Station', to(FW, 'X1053'), FW) + link('Herrin', S['P160'][-1], S['P171'][0], est=True)
    F += way('Centralia, over the Illinois Central', 'ict001', S['P846'][-1], CE, own='mi') + way('Branch Junction', 'ict001', S['P847'][0], CE, own='mi') + way('Nashville, over the Louisville & Nashville', 'ln_005', (-89.39054, 38.34929), (-89.38426, 38.34817), own='mi')
    F += link('Hutchinson', S['P721'][0], to(S['P721'][0], 'P720')) if N.D(to(S['P721'][0], 'P720'), S['P721'][0]) >= 400 else []
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'mp', 'mp_links.geojson'), 'w')); print(len(F), 'pieces')
