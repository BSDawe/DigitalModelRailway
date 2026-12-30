"""traces/cbq/cbq_links.geojson: the stretches where the Burlington, the Colorado & Southern and the Fort Worth & Denver City ran over other railways and into union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est, dashed) where a trace is missing.
Run after cbq_import.py: python3 tools/cbq_hosts.py"""
import json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('cbq_')]; N.L = {l['key']: l for l in N.VL}
S = {int(f['properties']['name'].split('#')[-1]): f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'cbq', 'cbq.geojson')))['features']}
def cut(name, key, a, b):
    if key in N.L: return N.cut(name, key, a, b)
    return [f for f in json.load(open(os.path.join(H, 'traces', 'cbq', 'cbq_links.geojson')))['features'] if f['properties']['name'] == name]       # cut from the Great Northern's Chicago line, gone since V550: kept
def cut_own(name, key, a, b):
    """a stretch of a line that draws all of its own track: the owners from its segments"""
    l = N.L[key]; R = N.put(N.put([p[:2] for p in l['route']], a), b); i, j = sorted((N.near(R, a), N.near(R, b))); O = []
    W = [(q[0], q[1], q[2]) for q in l['route']]; ac = N.near(W, a); bc = N.near(W, b); lo, hi = sorted((W[ac][2], W[bc][2])); r = [p for p in W if lo <= p[2] <= hi]; out = []
    r[0 if W[ac][2] == lo else -1] = (*a, lo if W[ac][2] == lo else hi) if N.D(W[ac], a) > 1 else r[0 if W[ac][2] == lo else -1]
    for p, q in zip(r, r[1:]):
        o = next((s['owner'] for s in l['segments'] if s['a'] <= (p[2] + q[2]) / 2 <= s['b'] and s['owner'] != 'none'), l.get('owner'))
        if out and out[-1]['properties']['own'] == o: out[-1]['geometry']['coordinates'].append(list(q[:2]))
        else: out.append(dict(type='Feature', properties=dict(name=name, own=o), geometry=dict(type='LineString', coordinates=[list(p[:2]), list(q[:2])])))
    print(name, len(r), [f['properties']['own'] for f in out]); return out
def link(name, *P, est=True, own='cbq'): return N.link(name, *[tuple(p) for p in P], est=est, own=own)
def at(key, p): R = [q[:2] for q in N.L[key]['route']]; return tuple(N.put(R, p)[N.near(N.put(R, p), p)])
if __name__ == '__main__':
    F = cut('Chicago Union Station', 'gnmwt001ccbq', (-87.638978, 41.87875), (-87.6377, 41.8606)) + cut('St. Paul - Minneapolis', 'npmw001', (-93.084986, 44.947035), (-93.267977, 44.986012)) + cut('St. Paul Union Depot', 'gnmwt001ccbq', S[322][-1], (-93.084986, 44.947035))
    F += cut('Kansas City', 'wab_t015', S[106][0], (-94.585725, 39.085712))
    F += link('St. Joseph Union Depot, from the north', S[239][0], (-94.8521, 39.7588), own='union') + cut('St. Joseph Union Depot, from the south', 'atsf_045', S[299][0], (-94.8521, 39.7588)) + cut('Atchison', 'atsf_045', S[240][-1], (-95.12144, 39.56025))
    F += cut('Council Bluffs - Omaha', 'milwmw6', S[237][-1], (-95.928703, 41.25119)) + link('Council Bluffs', S[237][-1], at('milwmw6', S[237][-1]), est=False, own='milw') + link('Omaha, Burlington Station', (-95.928703, 41.25119), (-95.9297, 41.2506), S[207][-1], est=False)
    TR = ('14th St to Eads Bridge', 'Eads Bridge to Relay', 'Carroll St to Ashley St', 'Ashley St to North Market St', 'McArthur Bridge to Union Station to Rankin Ave', 'Gratiot St to Merchants Bridge', 'St. Louis Union Station / NYC bridge side access (Brendan)', 'Relay to', 'South Approach to Carroll St')
    F += [dict(f, properties=dict(name='Terminal Railroad: ' + f['properties']['name'], own='union')) for f in json.load(open(os.path.join(H, 'traces', 'nyc', 'trra_stlouis.geojson')))['features'] if f['properties']['name'] in TR] + link('St. Louis, North Market Street', (-90.1833, 38.6430), S[298][-1], est=False)
    F += cut('Peoria Union Station', 'tpw_w', (-89.6364, 40.65858), (-89.5925, 40.688))
    q = at('milwmw8', (-90.5955, 41.5185)); F += link('Rock Island - Davenport, Crescent Bridge', S[134][-1], (-90.5905, 41.5112), q, own='union') + cut('Davenport - Clinton', 'milwmw8', q, (-90.188028, 41.836374))
    # V572: the line was upmw1x (the Union Pacific's trains Chicago - Omaha); the C. & N. W.'s own line now
    c = at('cnw_003', S[139][0]); F += cut('Clinton - Fulton, Chicago & North Western bridge', 'cnw_003', (-90.188028, 41.836374), c) + link('East Clinton', c, S[139][0], est=False) + link('Clinton', (-90.188028, 41.836374), at('cnw_003', (-90.188028, 41.836374)), est=False, own='milw')
    F += link('Quincy, along the river to the station', S[156][0], (-91.4157, 39.9375), (-91.4165, 39.9450), S[122][0])
    F += link('Keokuk Union Station', S[289][-1], (-91.3880, 40.3868), (-91.378655, 40.391888)) + link('Des Moines Union Station', S[366][-1], (-93.62288, 41.58378), est=False, own='union')
    F += cut('Columbus, Neb.', 'upmw1a', S[186][-1], (-97.37705, 41.426837)) + link('Sioux City Union Depot', S[205][-1], (-96.3880, 42.4905), (-96.39426, 42.49215))
    F += cut_own('Denver - Pueblo, southbound track', 'drg_ds', (-105.0005, 39.7535), (-104.613316, 38.261288)) + cut_own('Denver - Pueblo, northbound track', 'drg_dn', (-105.0005, 39.7535), (-104.613316, 38.261288)) + cut_own('Pueblo', 'drg_ala', (-104.613316, 38.261288), S[77][-1])
    F += cut_own('Denver Union Station - Utah Junction', 'drg_mof', (-105.0005, 39.7535), S[18][-1])
    F += link('Cheyenne', S[78][-1], S[342][-1], S[66][0], est=False)
    F += link('Fort Worth, into town', S[6][0], (-97.3170, 32.7800), (-97.3206, 32.7640), at('ri_058', (-97.3215, 32.75764))) + cut('Fort Worth - Dallas, Chicago, Rock Island & Gulf', 'ri_058', (-97.3262, 32.7462), (-96.808488, 32.776039))
    F += link('Boulder', (-105.25048, 40.024195), S[75][-1], est=False) + link('Rulo', S[233][-1], S[234][-1], est=False) + link('Rulo - Napier, the Missouri River bridge', S[234][-1], (-95.4215, 40.0535), (-95.3180, 40.0480), (-95.253921, 40.044354))
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'cbq', 'cbq_links.geojson'), 'w')); print(len(F), 'pieces')
