"""The Laurel Line's track from Brendan's Overpass export of OpenStreetMap (24 Dec 2026, ODbL), with his three pieces over the gaps: the ways of the Scranton - Wilkes-Barre main line, joined end to end from the Scranton
terminal (the Crown Avenue Tunnel route; the Dunmore branch and the old line over the hill, abandoned 1946, left out). Writes traces/lwv/laurel_line.geojson. Run: python3 tools/lwv_import.py FILE.kml"""
import json, math, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = lambda a, b: math.hypot((a[0] - b[0]) * .7506, a[1] - b[1]) * 111195
P = {}; free = []
for pm in re.findall(r'<Placemark>.*?</Placemark>', open(sys.argv[1]).read(), re.S):
    i = re.search(r'<value>(way/\d+)</value>', pm); c = re.search(r'<LineString>.*?<coordinates>(.*?)</coordinates>', pm, re.S)
    if not c or 'relation/' in pm: continue
    pts = [tuple(map(float, x.split(',')[:2])) for x in c[1].split()]
    if i: P[i[1][4:]] = pts
    else: free.append(pts)
MAIN = ['97204376', '1540965318', '96935361', '1540965319', '96935366', '96935357', '96935362', '96935365', '172466011', '172466006', '96935364', '96935356', '96935363', '96935359', '96937265', '96937249', '1209026218', '96937254', '96937258', '1116687857',
        '152150477', '1420769481', '1420772036', '1420772037', '1420769482', '-0', '1328036956', '-1', '1328187995', '363826430', '-2', '1134537814', '1134537803', '363826431', '97200192']
R = [(-75.6598899, 41.4050809)]
for k in MAIN:
    g = free[int(k[1:])] if k[0] == '-' else P[k]; g = (g if g[0][0] > g[-1][0] else g[::-1]) if k[0] == '-' else g if D(R[-1], g[0]) <= D(R[-1], g[-1]) else g[::-1]
    j = min(range(len(g)), key=lambda j: D(R[-1], g[j])); gap = D(R[-1], g[j])
    if gap > 40: print('gap', round(gap), 'm before', k)
    R += [q for q in g[j:] if D(q, R[-1]) > .5]
rev = lambda a, b, c: (b[0] - a[0]) * (c[0] - b[0]) * .56 + (b[1] - a[1]) * (c[1] - b[1]) < 0
while True:                                                     # overlaps of a few metres where pieces meet
    i = next((i for i in range(1, len(R) - 1) if rev(*R[i - 1:i + 2]) and min(D(R[i], R[i - 1]), D(R[i], R[i + 1])) < 60), None)
    if i is None: break
    del R[i]
L = sum(D(a, b) for a, b in zip(R, R[1:])); print(len(R), 'points', round(L / 1609.344, 2), 'miles')
turn = [(round(sum(D(a, b) for a, b in zip(R[:i + 1], R[1:i + 1])) / 1609, 2), R[i]) for i in range(1, len(R) - 1) if ((R[i][0] - R[i-1][0]) * (R[i+1][0] - R[i][0]) * .56 + (R[i][1] - R[i-1][1]) * (R[i+1][1] - R[i][1])) < 0]; print('turns back at', turn)
json.dump(dict(type='FeatureCollection', source='OpenStreetMap contributors (ODbL), Overpass export by Brendan, 24 Dec 2026, with his pieces over the gaps', features=[dict(type='Feature', properties=dict(name='Laurel Line, Scranton - Wilkes-Barre', own='lwv'), geometry=dict(type='LineString', coordinates=[list(p) for p in R]))]), open(os.path.join(H, 'traces', 'lwv', 'laurel_line.geojson'), 'w'))
