"""traces/wpr/wpr_links.geojson: the joins at Atlanta Terminal Station, the L. & N.'s track at Montgomery, and the L. & N.'s bridge over the Alabama River into Selma. It also gives the Central of Georgia the A. & W. P.'s track East Point - Atlanta (cofg_build.py reads traces/wpr/eastpoint_atlanta.json). Run after wpr_import.py: python3 tools/wpr_hosts.py"""
import json, os, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, os.path.join(H, 'tools'))
import nw_hosts as N
S = {f['properties']['name'].split('#')[-1]: f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'wpr', 'wpr.geojson')))['features']}
link = lambda name, *P, est=False, own='wpr': N.link(name, *[tuple(p[:2]) for p in P], est=est, own=own)
near = lambda c, p: min(range(len(c)), key=lambda i: N.D(c[i], p))
TS, M, SL = (-84.397529, 33.753066), (-86.314283, 32.380886), (-87.015852, 32.414822)
w = S['W0'][-1]; mm = next(f['geometry']['coordinates'] for f in json.load(open(os.path.join(H, 'traces', 'ln', 'ln.geojson')))['features'] if f['geometry']['coordinates'][0][0] < -88 and N.D(f['geometry']['coordinates'][-1], M) < 200)
i = near(mm, w); F = link('Montgomery, the Louisville & Nashville', *mm[i:], own='ln') + link('Montgomery, to the Selma line', mm[i], w) + link('Montgomery, Union Station', mm[-1], S['W1'][0])
LN = next(l['route'] for l in json.load(open(os.path.join(H, 'viz_data.json')))['lines'] if l['key'] == 'ln_038'); LN = [p[:2] for p in LN if p[1] > 32.375 and N.D(p[:2], SL) < 6000]; LN = LN if LN[-1][1] > LN[0][1] else LN[::-1]
a = S['A0']; k = near(a, TS); F += link('Atlanta, Terminal Station', a[k], TS)
F += link('Selma, over the Alabama River on the Louisville & Nashville (Brendan, 29 Dec 2026)', S['W0'][0], *LN, SL, own='ln') + link('Augusta', S['G0'][-1], S['S170'][0], own='sou')
json.dump(dict(type='FeatureCollection', source='links', features=F), open(os.path.join(H, 'traces', 'wpr', 'wpr_links.geojson'), 'w')); print(len(F), 'pieces')
e = near(a, (-84.4401736, 33.6827419)); print('East Point', round(N.D(a[e], (-84.4401736, 33.6827419))), 'm'); json.dump(a[e:k + 1], open(os.path.join(H, 'traces', 'wpr', 'eastpoint_atlanta.json'), 'w'))
