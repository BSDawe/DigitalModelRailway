"""traces/sou/sou_links.geojson: the stretches where the Southern ran over other railways and into union terminals, cut from the routes already on the map (each piece in its owner's colour), and links (est, dashed) where a trace is missing. Run after sou_import.py: python3 tools/sou_hosts.py, then tools/rfp_import.py (Washington - Alexandria on the R.F.&P. trace, V561)"""
import json, math, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
N.VL = [l for l in N.VL if not l['key'].startswith('sou_')]; N.L = {l['key']: l for l in N.VL}
S = {int(f['properties']['name'].split('#')[-1]): f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'sou', 'sou.geojson')))['features']}
cut = N.cut
def link(name, *P, est=True, own='sou'): return N.link(name, *[tuple(p) for p in P], est=est, own=own)
def brendan(fn): return json.load(open(os.path.join(H, 'traces', 'sou', fn + '.geojson')))['features']
def pinners():
    """Nos. 3 and 4 between Boone and Pinners Point on the Atlantic Coast Line (Brendan, 27 Dec 2026): the Southern's West Norfolk line from Shoulders Hill to the diamond (Boone), then the Coast Line by Portsmouth"""
    X = (-76.433826, 36.842563); A = brendan('pinners_point_brendan'); c = [tuple(p) for p in A[0]['geometry']['coordinates']]; i = next(k for k, p in enumerate(c) if p[0] > X[0])
    pin = [tuple(p) for p in A[1]['geometry']['coordinates']][::-1]; e = next(k for k, p in enumerate(c) if p[0] > pin[0][0])      # his line to the end of Pinners Point leaves the Coast Line's trace here
    A = [A[0]]; A[0]['geometry']['coordinates'] = c[:i] + [X] + c[i:e] + pin; w = [tuple(p) for p in S[8]]; k = next(j for j, p in enumerate(w) if p[0] > X[0])
    d = link('Shoulders Hill - Boone', *w[:k], X, est=False); d[0]['properties']['cost'] = .5; return A + d
if __name__ == '__main__':
    F = cut('Washington Union Station - Alexandria', 'co_003', (-77.006271, 38.897568), (-77.0622, 38.8063)) + link('Alexandria', (-77.0622, 38.8063), S[921][-1], est=False)
    F += link('Chattanooga Terminal Station', S[1626][-1], S[28][-1], est=False)
    F += cut('Memphis Union Station', 'sswt001m', (-90.055597, 35.132453), (-90.0585, 35.1271)) + link('Memphis, Union Station - the Southern', (-90.0585, 35.1271), S[1791][-1], est=False)
    L91 = next(f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'acl', 'acl.geojson')))['features'] if f['properties']['name'].endswith('#A91'))      # the Coast Line's lead into Union Station (V566)
    F += link('Savannah Union Station', *L91, own='acl', est=False) + link('Savannah', S[2275][-1], min(L91, key=lambda q: N.D(q, S[2275][-1])), own='acl', est=False) + cut('Savannah, round to the Hardeeville line', 'acl_001', tuple(S[2275][-1]), tuple(S[2245][0]))
    F += link('Charleston Union Station', (-79.9330, 32.7945), S[2239][0])
    F += link('New Albany - Louisville by the Kentucky & Indiana bridge and its line round the city (as the Monon; printed 8.8 miles to Central Station)', S[2161][0], (-85.8035, 38.2815), (-85.8015, 38.2722), (-85.799, 38.266), (-85.799, 38.237), (-85.795, 38.2325), S[2156][-1])      # Central Station: Buechel is 6.8 miles printed, 7.0 by the Illinois Central's track (V544)
    F += cut('Louisville Central Station - the Southern', 'ict028', (-85.76182, 38.258446), (-85.77804, 38.2302)) + link('Louisville', (-85.77804, 38.2302), S[2156][-1])
    F += cut('St. Louis Union Station - East St. Louis', 'bo_001', (-90.20796, 38.629009), (-90.164282, 38.627801)) + link('East St. Louis', (-90.164282, 38.627801), S[2175][0], est=False)
    F += pinners()
    # Charlotte: Brendan's trace Griffith - Charlotte (griffith_charlotte_brendan.geojson, not used) is the Berryhill cutoff of 1950 (Wikipedia, R-Line); 28.6 miles to Rock Hill by it, 25.0 printed, 24.8 by the old line to the middle of town
    F += link('Charlotte, Columbia line', S[589][-1], (-80.82511, 35.23935), est=False) + brendan('birmingham_terminal') + brendan('atlanta_junction_brendan') + link('Meridian', S[36][-1], S[31][-1], est=False) + link('Mobile Union Depot', S[548][0], (-88.0425, 30.6955), (-88.0390, 30.6895))
    F += link('Cochran - Hawkinsville', (-83.35752, 32.38567), (-83.4720, 32.2830)) + link('Jellico - Holton', S[2194][-1], S[2202][0]) + link('Elberton', S[2272][0], (-82.8670, 34.1110))
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; links', features=F), open(os.path.join(H, 'traces', 'sou', 'sou_links.geojson'), 'w')); print(len(F), 'pieces')
