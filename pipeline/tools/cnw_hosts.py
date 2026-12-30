"""traces/cnw/system/cnw_links.geojson: joins between the pieces of cnw_system.geojson, and the North Western's and the Omaha Road's way over other railways' track into St. Paul, Minneapolis and Omaha, cut from lines on the map. Run after cnw_sys_import.py: python3 tools/cnw_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'cnw'      # nw_hosts: not by our own lines, or the owners of the shared track come out as ours
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'cnw', 'system', 'cnw_system.geojson')))['features']}
def link(name, *P, est=False, own='cnw'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
F = []
# the ends of the pieces that stop short of the next one by up to 1.3 km: to the nearest piece
NOT = {'46', '28', '32', '142', '102', '103'}
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min((N.D(to(p, m), p), m) for m, d in S.items() if m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)) if any(m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d) for m, d in S.items()) else (9e9, None)
        if 60 < b[0] < 1300 and k not in NOT: F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]))
UD, GN = (-93.08499, 44.94703), (-93.267977, 44.986012); OM, CB = (-95.928703, 41.25119), (-95.87882, 41.250093)
F += N.cut('St. Paul Union Depot', 'onsoo001', UD, tuple(S['32'][0])) + N.cut('St. Paul - Minneapolis', 'gnmwt053', UD, GN) + N.cut('St. Paul - Mendota', 'milwmw14', UD, tuple(S['27'][-1]))
_s = tuple(S['32'][0]); _q = N.put([p[:2] for p in N.L['onsoo001']['route']], _s); F += link('St. Paul', _s, min(_q, key=lambda q: N.D(q, _s)))
_q = N.put([p[:2] for p in N.L['milwmw14']['route']], tuple(S['27'][-1])); F += link('Mendota', S['27'][-1], min(_q, key=lambda q: N.D(q, S['27'][-1])))
F += N.cut('St. Paul - Minneapolis, Milwaukee Road', 'milwmw1', UD, (-93.262425, 44.980053))
F += N.cut('Council Bluffs - Omaha', 'wab_t018', CB, OM) + link('Omaha Union Station', min((p[:2] for p in N.L['wab_t018']['route']), key=lambda q: N.D(q, OM)), OM, own='up')
F += link('Council Bluffs', S['327'][0], CB)
_k = tuple(S['374'][-1]); _q = N.put([p[:2] for p in N.L['cbq_092']['route']], _k); F += N.cut('South Omaha - Omaha', 'cbq_092', _k, OM) + link('South Omaha', _k, min(_q, key=lambda q: N.D(q, _k)))
F += link('Duluth - Superior bridge', S['45'][-1], S['46'][0], own='gn') + link('Superior', S['44'][-1], to(S['44'][-1], '45'))
_w = tuple(S['32'][-1]); _q = N.put([p[:2] for p in N.L['milwmw44']['route']], _w); F += N.cut('Stillwater Union Depot', 'milwmw44', _w, (-92.80619, 45.06103)) + link('Stillwater', _w, min(_q, key=lambda q: N.D(q, _w)))
F += json.load(open(os.path.join(H, 'traces', 'cnw', 'system', 'duluth_brendan.geojson')))['features']      # Rice's Point to the Omaha depot, Duluth (Brendan's trace)
F += link('Galesville branch', to((-91.442, 44.006), '260'), (-91.349, 44.081), est=True)      # in neither the C. & N. W. file nor the Wisconsin state map
json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'cnw', 'system', 'cnw_links.geojson'), 'w')); print(len(F), 'pieces')
