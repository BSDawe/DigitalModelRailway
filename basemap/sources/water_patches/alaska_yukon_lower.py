"""The lower Yukon at its true width (GSHHS river-lake outline, Koyukuk to the delta, with its islands; the strips along its two banks drawn on 24 December 2026 gave way to it), and
the delta's passes from the World Data Bank II lines. By hand, about where the maps show them (Claude): Akulurak Pass, the Andreafsky up to St. Mary's.   python3 alaska_yukon_lower.py
Reads the PyPI package basemap-data-hires (gshhs.py); adds 'yukon_lower' and 'yukon_delta' to ../water_patches.json. Then: python3 basemap/patch_water.py yukon_lower yukon_delta"""
import json, os, sys, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [H, os.path.dirname(os.path.dirname(H))]
from gshhs import read
import build_tiles as bt
from shapely.geometry import LineString, Polygon, Point, box
from shapely.ops import unary_union, linemerge
ok = lambda p: p if p.is_valid else p.buffer(0)
xy = lambda q: bt.proj_coords(q)
G = [(t, ok(Polygon(xy(r)))) for t, ar, r in read((-165.5, 61.4, -150, 65.6)) if t > 1 and len(r) > 3]
Y = max((p for t, p in G if t == 2), key=lambda p: p.length); Y = Y.difference(unary_union([p for t, p in G if t == 3]))
# water of Brendan's layer inside the area (Alakanuk Pass where it leaves the river): kept
J = os.path.join(os.path.dirname(H), 'water_patches.json'); P = json.load(open(J))
def load(polys): return unary_union([ok(Polygon(r[0], r[1:])) for r in ([np.cumsum(np.array(a).reshape(-1, 2), axis=0) for a in q] for q in polys)])
strips = load(P['yukon']['water']).buffer(60); top = Point(xy([(-157.909, 64.8567)])[0]).buffer(4000)      # where the outline ends, below Koyukuk
area = unary_union([Y.buffer(700), strips.buffer(150).intersection(Y.buffer(4500)).difference(top)]).buffer(40).simplify(60)
idx = json.load(open(bt.OUT + '/index.json')); z = idx['zmax']; s = idx['side'] / 2 ** z; o = idx['origin']; old = []
b = box(*unary_union([Point(q) for q in xy([(-165.2, 62.4), (-163.6, 62.4), (-165.2, 63.1), (-163.6, 63.1)])]).bounds)
for tx in range(int((b.bounds[0] - o[0]) // s), int((b.bounds[2] - o[0]) // s) + 1):
    for ty in range(int((b.bounds[1] - o[1]) // s), int((b.bounds[3] - o[1]) // s) + 1):
        f = f'{bt.OUT}/{z}/{tx}_{ty}.json'
        if os.path.exists(f): old += [ok(Polygon(r[0], r[1:])) for r in ([np.cumsum(np.array(a).reshape(-1, 2), axis=0) for a in q] for q in json.load(open(f))['w'])]
own = unary_union(old).intersection(area).difference(strips) if 'yukon_lower' not in P else load(P['yukon_lower']['own']) if P['yukon_lower'].get('own') else Polygon()
low = unary_union([Y, own.buffer(30)]).union(strips.intersection(top.buffer(1500)).intersection(area))     # and the single line above Koyukuk, up to the area's edge
# the passes
D = []
for t, ar, r in read((-165.2, 62.4, -163.0, 63.3), 'rivers'):
    l = LineString(xy(r)) if len(r) > 1 else None
    if l is not None and not (l.intersection(Y.buffer(300)).length > .8 * l.length) and l.length > 1500: D.append(l)
D = [l for l in D if l.distance(Point(xy([(-163.9, 62.95)])[0])) < 45000 or l.distance(Point(xy([(-164.52, 62.77)])[0])) < 4000]
print(len(D), 'pass lines', [round(l.length / 1e3) for l in D])
HAND = {'Akulurak Pass': (130, [(-164.205, 62.655), (-164.26, 62.640), (-164.31, 62.622), (-164.366, 62.611), (-164.42, 62.590), (-164.45, 62.570), (-164.50, 62.560), (-164.553, 62.5535)]),
        'Andreafsky': (190, [(-163.300, 62.022), (-163.265, 62.034), (-163.235, 62.043), (-163.200, 62.045), (-163.178, 62.0525)])}
hand = []
for n, (w, q) in HAND.items():
    q = xy(q); q = [tuple(c) for c in q]
    if n[0] == 'A' and 'Pass' in n: q = [(-1401500, -2516800)] + q[1:] + [(-1432300, -2522300)]      # from the river to the arm behind Sheldon Point, in the page's metres
    else: q = [(-1421300, -2432700)] + q
    l = LineString(q); print(n, 'ends', [round(Point(l.coords[k]).distance(unary_union([low, unary_union(old)])) / 1e3, 2) for k in (0, -1)], 'km from water'); hand.append(l.buffer(w))
hand.append(LineString([(-1412500, -2536300), (-1409000, -2535800), (-1405200, -2534500)]).buffer(260))      # the head of Alakanuk Pass, open to the river
hand.append(LineString([(-1364600, -2529200), (-1363400, -2530300), (-1361800, -2531200)]).buffer(330))      # Apoon Pass, open to its mouth
delta = unary_union([l.buffer(330) for l in D] + hand)
if os.environ.get('SHOW'):
    import pickle; pickle.dump((low, delta, area), open('/tmp/ak/show.pkl', 'wb')); sys.exit()
e = lambda g: [[bt.enc(c.coords) for c in (p.exterior, *p.interiors)] for p in bt.polys(g.simplify(15)) if p.area > 2e4]
P['yukon_lower'] = dict(area=e(area), water=e(low), own=e(own), source=P['yukon']['source']); P['yukon_delta'] = dict(water=e(delta), source=P['yukon']['source'])
json.dump(P, open(J, 'w'), separators=(',', ':')); print({k: len(json.dumps(v)) for k, v in P.items()})
