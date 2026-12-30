"""traces/rfp/rfp.geojson: the Richmond, Fredericksburg & Potomac from Mississippi Rails' KMZ (Tony Howe and David Price; sent by Brendan 28 Dec 2026; private repo traces/rfp/), Washington - Richmond. Left out: the old alignments, the abandoned lines at Alexandria and Richmond, Byrd Street, the Dahlgren branch.
Union Station - Long Bridge as drawn for the C. & O.; Long Bridge - Potomac Yard on this trace, the Pennsylvania's (Brendan, 23 Dec 2026), from there the R.F.&P.'s. The same track goes into the C. & O.'s and the Southern's links (Washington - Alexandria), which had a straight dashed line.
Broad Street Station: Brendan's trace of the loop (broad_street_brendan.geojson, 29 Dec 2026), trains go round it counterclockwise (Brendan): in by the west side, out by the east ('side'; rfp_build.py, acl_track.py). The Seaboard from Acca to Main Street Station is Brendan's trace (sal_richmond_brendan.geojson). python3 tools/rfp_import.py doc.kml"""
import json, math, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); t = open(sys.argv[1]).read(); K = []
for m in re.finditer(r'<Placemark.*?</Placemark>', t, re.S):
    for c in re.findall(r'<coordinates>(.*?)</coordinates>', m.group(0), re.S): K.append([tuple(round(float(v), 6) for v in x.split(',')[:2]) for x in c.split()])
f = lambda name, own, P, est=False: dict(type='Feature', properties=dict(name=name, own=own, **({'est': 1} if est else {})), geometry=dict(type='LineString', coordinates=[list(p) for p in P]))
def load(x): return json.load(open(os.path.join(H, x)))
def save(x, J): json.dump(J, open(os.path.join(H, x), 'w'))
CO = load('traces/co/co_links.geojson'); was = CO['features'][0]['geometry']['coordinates']; assert 'Long Bridge' in CO['features'][0]['properties']['name']
long_, alex = K[13][::-1], K[12][::-1]; long_[0] = tuple(was[-1]); alex[0] = long_[-1]           # Long Bridge - Potomac Yard; Potomac Yard - Alexandria (past the station to where the Southern leaves)
AF = K[10][-1]; alex[-1] = AF
D = lambda a, b: math.hypot((a[0] - b[0]) * .78, a[1] - b[1]) * 111195
ST = (-77.0622, 38.8063); i = min(range(len(alex)), key=lambda i: D(alex[i], ST)); print('Alexandria station off the track', round(D(alex[i], ST)), 'm'); alex.insert(i + (alex[i][1] > ST[1]), ST)
j = alex.index(ST); BS = (-77.465287, 37.561566); LP = [tuple(p) for p in load('traces/rfp/broad_street_brendan.geojson')['features'][0]['geometry']['coordinates']]; EA = LP; LP = LP[:next(i for i, p in enumerate(LP) if p[1] < BS[1] + .00002)]
F = [f('Washington, Union Station - Long Bridge', 'prr', was), f('Long Bridge - Potomac Yard', 'prr', long_), f('Potomac Yard - Alexandria', 'rfp', alex), f('Alexandria - Quantico', 'rfp', K[10][::-1]), f('Quantico - Fredericksburg', 'rfp', [K[10][0]] + K[9][::-1][1:]),
     f('Fredericksburg - Richmond', 'rfp', [K[9][0]] + K[3][::-1][1:-1] + [K[2][-1]]), f('Richmond', 'rfp', K[2][::-1]), f('Richmond, Broad Street Station loop, west side (Brendan, 29 Dec 2026)', 'rfp', [K[2][0]] + LP + [BS]), f('Richmond, Broad Street Station loop, east side (Brendan, 29 Dec 2026)', 'rfp', [BS] + EA[len(LP):] + [EA[1], EA[0], K[2][0]])]
F[7]['properties']['side'], F[8]['properties']['side'] = 'west', 'east'
MS = (-77.429108, 37.534256); sal = [tuple(p) for p in load('traces/rfp/sal_richmond_brendan.geojson')['features'][0]['geometry']['coordinates']][::-1]; m = min(range(len(sal)), key=lambda i: D(sal[i], MS)); print('Main Street', round(D(sal[m], MS)), 'm from the Seaboard\'s track; Acca', round(D(sal[0], K[2][-1])), 'm')
F += [f('Seaboard Air Line, Acca - Main Street Station', 'sal', [K[2][-1]] + sal[1:m] + [MS])]      # Brendan's trace; its part south of the station is for when the Seaboard comes in
save('traces/rfp/rfp.geojson', dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price); links by Claude', features=F))
for x in F: c = x['geometry']['coordinates']; print(x['properties'], len(c), round(sum(D(p, q) for p, q in zip(c, c[1:])) / 1609.344, 2), 'mi', c[0], c[-1])
# the C. & O. and the Southern: the same track to Alexandria
YARD = [f('Long Bridge - Potomac Yard', 'prr', long_), f('Potomac Yard - Alexandria', 'rfp', alex[:j + 1])]
G = CO['features']; CO['features'] = [G[0]] + YARD + [x for x in G[1:] if not re.match('Long Bridge - Potomac Yard|Potomac Yard - Alex', x['properties']['name'])]
for x in CO['features']:
    if x['properties']['name'].startswith('Southern Railway, Alexandria'): c = x['geometry']['coordinates']; n = min(range(1, 8), key=lambda i: D(c[i], AF)); x['geometry']['coordinates'] = [list(p) for p in alex[j:]] + c[n:]; print('Southern from', c[n], round(D(c[n], AF)), 'm from AF') if len(c) < 640 else None
save('traces/co/co_links.geojson', CO)
S = load('traces/sou/sou_links.geojson'); G = S['features']
S['features'] = [f('Washington Union Station - Alexandria', 'prr', was)] + YARD + [f('Alexandria', 'rfp', [list(p) for p in alex[j:]] + [[-77.069487, 38.804444]])] + [x for x in G if not re.match('Washington Union Station - Alex|Alexandria$|Long Bridge - Pot|Potomac Yard - Alex', x['properties']['name'])]
save('traces/sou/sou_links.geojson', S); print(len(CO['features']), len(S['features']))
