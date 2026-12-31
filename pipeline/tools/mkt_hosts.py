"""traces/mkt/mkt_links.geojson: joins between the pieces of mkt.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after mkt_import.py: python3 tools/mkt_hosts.py"""
import json, os, re, sys, zipfile
os.environ['RAIL_SYS'] = 'mkt'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'mkt', 'mkt.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='mkt'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='mkt'):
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
def state_map(state, p):
    """the path of a state map that starts at p"""
    T = zipfile.ZipFile(os.path.join(H, 'traces', 'mkt', state + '_State_Map.kmz')).read('doc.kml').decode('utf-8', 'replace')
    C = ([tuple(round(float(v), 6) for v in q.split(',')[:2]) for q in m.split() if ',' in q] for m in re.findall(r'<LineString>.*?<coordinates>(.*?)</coordinates>', T, re.S))
    return next(c for c in C if c and N.D(c[0], p) < 2)
if __name__ == '__main__':
    US, KC, DU, FW, WF = (-90.207959, 38.629009), (-94.585725, 39.085712), (-96.80849, 32.77604), (-97.3262, 32.7462), (-98.49073, 33.91593)
    F += way('St. Louis Union Station', 'cbq_013', S['K87'][-1], US) + way('Kansas City Union Station, over the Frisco from Paola', 'slsf_001', S['K41'][0], KC)
    F += way('Kansas City Union Station, Kansas City Southern', 'cbq_002', S['S47'][-1], KC, own='kcs')
    F += way('Dallas Union Station', 'cbq_008', S['K16'][0], DU) + way('Fort Worth, Texas & Pacific Station', 'cbq_008', S['K31'][0], FW)
    P = to(FW, 'K2'); F += link('Fort Worth, Tower 55', P, on('cbq_008', P))
    F += way('Wichita Falls', 'cbq_008', S['K24'][0], tuple(S['K25'][-1][:2]))
    F += link('Denison, to the Wichita Falls line', S['K7'][0], S['K23'][0], est=True)
    F += way('Austin', 'spsys074', S['K6'][0], (-97.754, 30.268)); A = on('spsys074', (-97.754, 30.268)); F += link('Austin, International-Great Northern', A, to(A, 'X988'), own='mp') + link('Austin, bridge line', S['X988'][0], S['X987'][-1], own='mp')
    F += link('San Marcos', S['K4'][0], to(S['K4'][0], 'X987'))
    T = (-95.984419, 36.159049); F += link('Tulsa', to(T, 'K55'), on('slsf_002', T)) + N.cut('Tulsa Union Depot', 'slsf_002', T, (-95.990954, 36.157001))
    F += way('Joplin', 'slsf_010', S['K52'][-1], tuple(on('slsf_010', S['S43'][0]))) + link('Joplin Union Depot', on('slsf_010', S['S43'][0]), S['S43'][0], own='kcs')
    F += way('Moberly', 'wab_t017', S['K85'][-1], (-92.436169, 39.419131))
    SU = (-93.75514, 32.49712); C1 = (-93.758978, 32.492238); F += link('Shreveport, Kansas City Southern', to(C1, 'S26'), on('spsys073', C1), own='kcs') + N.cut('Shreveport Union Station from the west', 'spsys073', C1, SU)
    F += way('Shreveport Union Station, from Alexandria', 'sswt002', S['A11'][-1], SU, own='lna') + way('Shreveport Union Station, from Minden', 'sswt002', S['S22'][-1], SU, own='lna')
    TX = (-94.04189, 33.41829); Q = to(S['S30'][-1], 'X1058'); B = bit('X1058', Q, TX); F += link('Texarkana, Kansas City Southern', to(Q, 'S30'), Q, own='kcs') + link('Texarkana Union Station', S['X1058'][0], TX, own='union')
    F += link('New Orleans, Rampart Street Station', S['A5'][3], *state_map('Louisiana', (-90.1016136, 29.9638166)), own='lna')      # the Louisiana & Arkansas folder of the state map, from 1941 property maps (Brendan, 31 Dec 2026)
    F += way('Nacogdoches', next(k for k, L in N.L.items() if any(s['gid'] == 'SP_NACOGDOCHES_TX' for s in L['stations']) and N.D(on(k, S['X1323'][0]), S['X1323'][0]) < 400), S['X1323'][0], (-94.659041, 31.60314), own='nse')
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'mkt', 'mkt_links.geojson'), 'w')); print(len(F), 'pieces')
