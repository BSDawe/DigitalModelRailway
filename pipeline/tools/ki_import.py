"""traces/kit/kit.geojson: the Kentucky & Indiana Terminal (owned by the Baltimore & Ohio, the Southern and the Monon) from Mississippi Rails' KMZ (Tony Howe and David Price; sent by Brendan 29 Dec 2026; private repo traces/kit/): the bridge New Albany - Louisville with the line round the city to the L. & N. at South Louisville, and the piece down to the river front.
It goes, in place of straight dashed lines, into the Monon's (New Albany - Louisville Union Station, the last mile on the L. & N.), the B. & O.'s (New Albany - Central Station) and the Southern's links. The C. & O. gets the L. & N.'s own track Anchorage - Louisville with it. Run after ln_import.py and after any of wm_monon_import, bo_hosts, sou_hosts, co_hosts: python3 tools/ki_import.py doc.kml"""
import json, math, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = [[tuple(round(float(v), 6) for v in x.split(',')[:2]) for x in c.split()] for c in re.findall(r'<coordinates>(.*?)</coordinates>', open(sys.argv[1]).read(), re.S) if len(c.split()) > 1]
load = lambda x: json.load(open(os.path.join(H, x)))
def save(x, J): json.dump(J, open(os.path.join(H, x), 'w'))
f = lambda name, own, P, est=False: dict(type='Feature', properties=dict(name=name, own=own, **({'est': 1} if est else {})), geometry=dict(type='LineString', coordinates=[list(p) for p in P]))
D = lambda a, b: math.hypot((a[0] - b[0]) * .786, a[1] - b[1]) * 111195
near = lambda c, p: min(range(len(c)), key=lambda i: D(c[i], p)); L_ = lambda c: round(sum(D(a, b) for a, b in zip(c, c[1:])) / 1609.344, 2)
main, river = K[0][::-1], K[1]                                      # New Albany -> South Louisville; bridge -> 14th Street
S = {int(x['properties']['name'].split('#')[-1]): [tuple(p) for p in x['geometry']['coordinates']] for x in load('traces/ln/ln.geojson')['features']}
i = near(main, river[0]); print('river piece leaves', round(D(main[i], river[0])), 'm from the main'); river = [main[i]] + river
save('traces/kit/kit.geojson', dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=[f('Kentucky & Indiana Terminal, New Albany - South Louisville', 'union', main), f('Kentucky & Indiana Terminal, to the river front', 'union', river)]))
u = S[1369]; k = near(u, main[-1]); print('South Louisville: K. & I. to the L. & N.', round(D(u[k], main[-1])), 'm'); US = u[:k + 1][::-1]
# the Monon
J = load('traces/shortlines/monon.geojson'); G = [x for x in J['features'] if not x['properties']['name'].startswith(('New Albany - Louisville', 'Kentucky & Indiana', 'Louisville, L. & N.'))]; e = next(x for x in G if x['properties']['name'] == 'New Albany IN to Salem IN')['geometry']['coordinates'][-1]; j = near(main, e); print('Monon end', round(D(main[j], e)), 'm')
J['features'] = G + [f('Kentucky & Indiana Terminal, New Albany - South Louisville', 'union', [e] + main[j + (D(main[j], e) < 1):] + [US[0]]), f('Louisville, L. & N. to Union Station', 'ln', US)]; save('traces/shortlines/monon.geojson', J); print('  New Albany - Union Station', L_(main[j:] + US), 'mi (printed 6.6)')
# the Baltimore & Ohio: Watson - New Albany still straight
J = load('traces/bo/bo_links.geojson'); W = [(-85.71538, 38.33521), (-85.77, 38.316), main[0]]; C = (-85.7731325, 38.2575211)
J['features'] = [x for x in J['features'] if not x['properties']['name'].startswith(('Watson - New Albany', 'Kentucky & Indiana', 'Louisville, 14th'))] + [f('Watson - New Albany (estimated)', 'bo', W, True), f('Kentucky & Indiana Terminal, New Albany - the river front', 'union', main[:i + 1] + river[1:]), f('Louisville, 14th Street - the Illinois Central', 'union', [river[-1], C], D(river[-1], C) > 400)]; save('traces/bo/bo_links.geojson', J); print('B&O gap at 14th Street', round(D(river[-1], C)), 'm')
# the Southern
J = load('traces/sou/sou_links.geojson'); so = {int(x['properties']['name'].split('#')[-1]): x['geometry']['coordinates'] for x in load('traces/sou/sou.geojson')['features'] if x['properties']['name'].split('#')[-1] in ('2161', '2156')}
a, b = so[2161][0], so[2156][-1]; p, q = near(main, a), near(main, b); print('Southern ends', round(D(main[p], a)), round(D(main[q], b)), 'm from the K. & I.')
J['features'] = [x for x in J['features'] if not x['properties']['name'].startswith(('New Albany - Louisville by', 'Kentucky & Indiana'))] + [f('Kentucky & Indiana Terminal, New Albany - Louisville', 'union', [a] + main[p:q + 1] + [b])]; save('traces/sou/sou_links.geojson', J)
# the Chesapeake & Ohio on the L. & N., Anchorage - Louisville
LX = load('traces/ln/lexington_brendan.geojson')['features'][0]['geometry']['coordinates']; J = load('traces/co/co_links.geojson'); A, Z = (-85.533229, 38.262573), (-85.7618, 38.2585); m = S[779]; w, x = S[783], S[784]
if D(w[0], m[near(m, w[0])]) > D(w[-1], m[near(m, w[-1])]): w = w[::-1]
if D(x[0], w[-1]) > D(x[-1], w[-1]): x = x[::-1]
g, h = near(m, w[0]), near(m, A); c = m[h:g + 1] if h < g else m[g:h + 1][::-1]; print('C&O: Anchorage', round(D(c[0], A)), 'm; Water Street', round(D(c[-1], w[0])), round(D(w[-1], x[0])), 'm; from its end to Central Station', round(D(x[-1], Z)), 'm;', L_(c + w + x + [Z]), 'mi')
J['features'] = [y for y in J['features'] if not y['properties']['name'].startswith(('Louisville & Nashville, Anch', 'Louisville, Water'))] + [f('Louisville & Nashville, Anchorage - Louisville', 'ln', [A] + c + w + x), f('Louisville, Water Street - Central Station', 'ln', [x[-1], Z], True)]
for y in J['features']:
    if y['properties']['name'].startswith('Lexington, '): z = y['geometry']['coordinates']; y['properties'] = dict(name='Lexington, through tracks (Brendan, 29 Dec 2026)', own='ln'); y['geometry']['coordinates'] = [z[0]] + LX[::-1] + [z[-1]] if z[0][0] > z[-1][0] else [z[0]] + LX + [z[-1]]
save('traces/co/co_links.geojson', J)
