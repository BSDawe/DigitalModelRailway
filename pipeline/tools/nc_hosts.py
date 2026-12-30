"""traces/nc/nc_links.geojson: Brendan's trace into Atlanta Union Station, the way into Memphis Union Station, and short joins. Run after nc_import.py: python3 tools/nc_hosts.py"""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
S = {int(f['properties']['name'].split('#')[-1]): f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'nc', 'nc.geojson')))['features']}
AT = json.load(open(os.path.join(H, 'traces', 'ln', 'atlanta_brendan.geojson')))['features'][0]['geometry']['coordinates']
link = lambda name, *P, est=False: N.link(name, *[tuple(p[:2]) for p in P], est=est, own='nc')
to = lambda p, i: min(S[i], key=lambda q: N.D(q, p))
CH = (-85.31054, 35.045015)
F = link('Atlanta, to Union Station (Brendan, 29 Dec 2026)', S[66][0], *AT) + N.cut('Memphis Union Station', 'sswt001m', (-90.055597, 35.132453), tuple(S[46][0]))
F += link('Bruceton, Paducah line', S[55][0], to(S[55][0], 50)) + link('Decherd, Fayetteville line', S[26][0], to(S[26][0], 22)) + link('Elora, Fayetteville line', S[28][0], to(S[28][0], 25))
F += link('Chattanooga Union Station, west side', S[184][0], *S[183], to(S[183][-1], 68)) + link('Chattanooga Union Station, east side', S[181][0], to(S[181][0], 68)) + link('Chattanooga Union Station', S[184][-1], CH, S[181][-1])      # trains that go on back in or out (Brendan, 29 Dec 2026)
json.dump(dict(type='FeatureCollection', source='links', features=F), open(os.path.join(H, 'traces', 'nc', 'nc_links.geojson'), 'w')); print(len(F), 'pieces')
