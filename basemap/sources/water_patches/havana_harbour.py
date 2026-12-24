"""Havana and the coast either side, Mariel - Matanzas (Version 506): the shore is the edge of the municipalities of Cuba, which follow it, wharves included (OpenStreetMap by way of geoBoundaries, CUB ADM2, ODbL).
Raw file: https://media.githubusercontent.com/media/wmgeolab/geoBoundaries/main/releaseData/gbOpen/CUB/ADM2/geoBoundaries-CUB-ADM2.geojson. Run: python3 havana_harbour.py THAT_FILE [--write]"""
import json, os, sys
import numpy as np
from shapely.geometry import shape, box, Polygon, LineString, Point
from shapely.ops import unary_union
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.environ.get('BASEMAP') or os.path.dirname(os.path.dirname(HERE)); sys.path.insert(0, BASE)
import build_tiles as bt
land = unary_union([shape(f['geometry']).buffer(0) for f in json.load(open(sys.argv[1]))['features']])
def cuts():
    """where the old shore and this one cross, so that neither end shows a step"""
    idx = json.load(open(os.path.join(bt.OUT, 'index.json'))); z = idx['zmax']; s = idx['side'] / 2 ** z; x0, y0 = idx['origin']; W = []
    a = bt.proj_coords([(-83.3, 23.35), (-81.0, 23.35), (-83.3, 22.9), (-81.0, 22.9)]); lo, hi = a.min(0), a.max(0)
    for tx in range(int((lo[0] - x0) // s), int((hi[0] - x0) // s) + 1):
        for ty in range(int((lo[1] - y0) // s), int((hi[1] - y0) // s) + 1):
            f = os.path.join(bt.OUT, str(z), f'{tx}_{ty}.json')
            if os.path.exists(f):
                for q in json.load(open(f))['w']:
                    r = [np.cumsum(np.array(k).reshape(-1, 2), axis=0) for k in q]; W.append(Polygon(r[0], r[1:]).buffer(0))
    return unary_union(W)
if __name__ == '__main__':
    P = lambda g: Polygon(bt.proj_coords(g.exterior.coords), [bt.proj_coords(r.coords) for r in g.interiors]).buffer(0)
    old = cuts(); out = []
    for w, e in ((-83.045, -83.012), (-81.10, -80.99)):
        for lon in np.arange(w, e, .002):                               # the difference between the shores on each meridian, metres
            m = LineString(bt.proj_coords([(lon, 23.35), (lon, 22.85)])); n = LineString([(lon, 23.35), (lon, 22.85)]).intersection(land)
            if n.is_empty: continue
            top = max(p[1] for g in getattr(n, 'geoms', [n]) for p in g.coords); q = m.difference(old); q = [g for g in getattr(q, 'geoms', [q]) if g.length > 300]
            if not q: continue
            t0 = bt.proj_coords([(lon, top)])[0]; d = min(Point(c).distance(Point(m.coords[0])) for c in (max(g.coords, key=lambda c: -c[1]) for g in q)); out.append((abs(d - Point(t0).distance(Point(m.coords[0]))), round(float(lon), 3)))
        print((w, e), sorted(out)[:5]); out = []
    W, E = -83.022, -81.03
    if '--cuts' in sys.argv: W, E = map(float, sys.argv[sys.argv.index('--cuts') + 1].split(','))
    for lon, inside in ((W, W + .03), (E, E - .03)):                      # at the ends the coarse old shore stands off this one: run the two together over 3 km
        T = lambda x, g: max(p[1] for h in [LineString([(x, 23.33), (x, 22.85)]).intersection(g)] for k in getattr(h, 'geoms', [h]) for p in k.coords)
        m = LineString(bt.proj_coords([(lon, 23.35), (lon, 22.85)])); q = m.difference(old); o = min(Point(c).distance(Point(m.coords[0])) for k in getattr(q, 'geoms', [q]) if k.length > 300 for c in k.coords)
        lat = 23.35 - .5 * o / m.length; print('end', lon, 'old shore', round(lat, 4), 'new', round(T(lon, land), 4))
        if lat > T(lon, land): x = lon + (lon - inside) / 30; land = land.union(Polygon([(x, lat), (lon, lat), (inside, T(inside, land)), (inside, T(inside, land) - .004), (x, T(lon, land) - .004)]).buffer(0))
    area = box(W, 22.9, E, 23.32).segmentize(.05); sea = area.difference(land); sea = [g for g in getattr(sea, 'geoms', [sea])]
    big = [g for g in sea if g.area * 1.13e10 * .92 > 2000]; print(len(sea), 'waters;', [(round(g.area * 1.13e10 * .92 / 1e4), [round(v, 3) for v in g.representative_point().coords[0]]) for g in sorted(big, key=lambda g: -g.area)][:12])
    d = lambda c: [int(v) for v in np.diff(np.vstack([[0, 0], np.round(np.array(c)[:-1])]), axis=0).ravel()]
    enc = lambda g: [d(g.exterior.coords)] + [d(r.coords) for r in g.interiors if Polygon(r).area > 400]
    pw = [P(g).simplify(4) for g in big]; q = dict(source='Cuba, municipal boundaries: OpenStreetMap contributors (ODbL), by way of geoBoundaries', area=[enc(P(area))], water=[enc(g) for g in pw])
    print(sum(len(r) // 2 for w in q['water'] for r in w), 'points')
    if '--write' in sys.argv:
        f = os.path.join(BASE, 'sources', 'water_patches.json'); D = json.load(open(f)); D['havana'] = q; json.dump(D, open(f, 'w'), separators=(',', ':'))
