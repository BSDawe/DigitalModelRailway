"""traces/gmo/gmo_links.geojson: joins between the pieces of gmo.geojson and the ways into union stations over other railways' track, cut from the lines on the map. Run after gmo_import.py: python3 tools/gmo_hosts.py"""
import json, os, sys
os.environ['RAIL_SYS'] = 'gmo'
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
G = json.load(open(os.path.join(H, 'traces', 'gmo', 'gmo.geojson')))['features']; S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in G}; O = {f['properties']['name'].split('#')[-1]: f['properties']['own'] for f in G}
def link(name, *P, est=False, own='gmo'): return N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
def to(p, k):
    R = N.put([list(q) for q in S[k]], tuple(p)); return min(R, key=lambda q: N.D(q, p))
def on(key, p):
    """the point of a line on the map nearest p"""
    return min(N.put([q[:2] for q in N.L[key]['route']], tuple(p)), key=lambda q: N.D(q, p))
def way(name, key, p, station, own='gmo'):
    """from the end p of a piece to the line on the map, and over it to the station"""
    q = on(key, p); print(name, key, round(N.D(p, q)), 'm'); return link(name, p, q, own=own) + N.cut(name, key, tuple(q), station)
F = []
for k, c in S.items():
    for i in (0, -1):
        p = c[i]; b = min(((N.D(to(p, m), p), m) for m, d in S.items() if m != k and any(abs(q[0] - p[0]) < .06 and abs(q[1] - p[1]) < .06 for q in d)), default=(9e9, None))
        if 30 < b[0] < 1500: print('join', k, i, b[1], round(b[0]), 'm', [round(x, 4) for x in p]); F += link(f'join #{k} - #{b[1]}', p, to(p, b[1]), own=O[k]) if b[0] < 400 else []
if __name__ == '__main__':
    US, RL, CH = (-90.207959, 38.629009), (-90.164281, 38.627802), (-87.638976, 41.8787)
    # over the Merchants Bridge: the Terminal Railroad all the way, Union Station - the levee - the bridge - Hoyt - near Granite City, as the turn from the bridge straight on to the Alton cannot be made (Brendan, 30 Dec 2026, with his trace); 'side' merchants: gmo_track.graph
    T = [f for g in ('trra_stlouis', 'trra_hoyt_brendan') for f in json.load(open(os.path.join(H, 'traces', 'nyc', g + '.geojson')))['features']]
    for f in T:
        if f['properties']['name'] in ('McArthur Bridge to Union Station to Rankin Ave', 'Gratiot St to Merchants Bridge', 'GC Cutoff Jct to Merchants Bridge', 'Madison Yard to Hoyt', 'St. Louis Union Station / NYC bridge side access (Brendan)', 'Hoyt to Granite City (Brendan)'):
            F += link('Terminal R.R. of St. Louis, ' + f['properties']['name'], *f['geometry']['coordinates'], own='union'); F[-1]['properties']['side'] = 'merchants'
    _l = N.cut('The levee', 'cbq_013', tuple(on('cbq_013', (-90.19038, 38.673659))), US)      # St. Louis - Mexico over the Burlington
    for f in _l: f['properties']['side'] = 'other'
    F += _l
    F += N.cut('Eads Bridge', 'ict018', RL, US) + way('Relay Depot', 'cbq_007', S['G0'][0], RL) + way('Chicago Union Station', 'prr_005', S['G16'][-1], CH)
    F += way('Kansas City Union Station', 'milwmw8', (-94.499745, 39.116996), (-94.585725, 39.085712)) + way('Cairo Bridge', 'ict001', S['G109'][-1], (-89.191268, 37.034344))
    F += way('Montgomery Union Station', 'wpr_004', S['G102'][-1], (-86.314279, 32.38089)) + way('Meridian Union Station', 'sou_047', S['G97'][-1], (-88.69962, 32.361391)) + way('New Orleans Terminal Station', 'sou_047', S['G22'][0], (-90.072774, 29.956877))
    # Jackson, Tenn.: from the Gulf, Mobile & Northern over the N., C. & St. L. to the Mobile & Ohio
    _k = next(k for k in N.L if k.startswith('nc_') and min(N.D(q, (-88.819197, 35.606987)) for q in N.L[k]['route']) < 200); _p = min((q for q in S['G394'] if q[1] > 35.6), key=lambda q: N.D(on(_k, q), q)); _q = min((q for q in S['G99'] if q[1] > 35.6), key=lambda q: N.D(on(_k, q), q)); print('Jackson', _k, round(N.D(on(_k, _p), _p)), round(N.D(on(_k, _q), _q)), _p, _q)
    F += link('Jackson', _p, on(_k, _p)) + N.cut('Jackson', _k, tuple(on(_k, _p)), tuple(on(_k, _q))) + link('Jackson', on(_k, _q), _q) + link('Francis', S['Q301'][0], to(S['Q301'][0], 'G17'), own='cbq') + link('Havana', S['I7670'][0], to(S['I7670'][0], 'I7665'), own='cim')
    F += way('Mexico Cut-off', 'cbq_013', S['G111'][0], RL) if 0 else []
    F = [f for f in F if len({tuple(q[:2]) for q in f['geometry']['coordinates']}) > 1]
    json.dump(dict(type='FeatureCollection', source='links; cut from lines on the map', features=F), open(os.path.join(H, 'traces', 'gmo', 'gmo_links.geojson'), 'w')); print(len(F), 'pieces')
