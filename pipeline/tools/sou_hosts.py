"""traces/sou/sou_links.geojson: the stretches where the Southern ran over other railways and into union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est, dashed) where a trace is missing. Run after sou_import.py: python3 tools/sou_hosts.py"""
import json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('sou_')]; N.L = {l['key']: l for l in N.VL}
S = {int(f['properties']['name'].split('#')[-1]): f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'sou', 'sou.geojson')))['features']}
cut = N.cut
def link(name, *P, est=True, own='sou'): return N.link(name, *[tuple(p) for p in P], est=est, own=own)
if __name__ == '__main__':
    F = cut('Washington Union Station - Alexandria', 'co_003', (-77.006271, 38.897568), (-77.0622, 38.8063)) + link('Alexandria', (-77.0622, 38.8063), S[921][-1], est=False)
    F += link('Chattanooga Terminal Station', S[1626][-1], S[28][-1], est=False)
    F += cut('Memphis Union Station', 'sswt001m', (-90.055597, 35.132453), (-90.0585, 35.1271)) + link('Memphis, Union Station - the Southern', (-90.0585, 35.1271), S[1791][-1], est=False)
    F += link('Savannah Union Station', (-81.1010, 32.0790), (-81.1090, 32.0715), S[2275][-1], own='acl') + link('Savannah, round to the Hardeeville line', S[2275][-1], S[2245][0], own='acl')
    F += link('Charleston Union Station', (-79.9330, 32.7945), S[2239][0])
    F += cut('New Albany - Louisville Central Station', 'bo_013', (-85.8035, 38.2815), (-85.76182, 38.258445)) + link('New Albany, to the bridge', (-85.8035, 38.2815), S[2161][0])
    F += cut('Louisville Central Station - the Southern', 'ict028', (-85.76182, 38.258446), (-85.77804, 38.2302)) + link('Louisville', (-85.77804, 38.2302), S[2156][-1])
    F += cut('St. Louis Union Station - East St. Louis', 'bo_001', (-90.20796, 38.629009), (-90.164282, 38.627801)) + link('East St. Louis', (-90.164282, 38.627801), S[2175][0], est=False)
    F += link('Pinners Point', (-76.3180, 36.8530), (-76.3230, 36.8400), S[7][0]) if S[7][0][0] > S[7][-1][0] else link('Pinners Point', (-76.3180, 36.8530), (-76.3230, 36.8400), S[7][-1])
    F += link('Charlotte, Columbia line', S[589][-1], (-80.82511, 35.23935), est=False) + link('Meridian', S[36][-1], S[31][-1], est=False) + link('Mobile Union Depot', S[548][0], (-88.0425, 30.6955), (-88.0390, 30.6895))
    F += link('Cochran - Hawkinsville', (-83.35752, 32.38567), (-83.4720, 32.2830)) + link('Jellico - Holton', S[2194][-1], S[2202][0]) + link('Elberton', S[2272][0], (-82.8670, 34.1110))
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'sou', 'sou_links.geojson'), 'w')); print(len(F), 'pieces')
