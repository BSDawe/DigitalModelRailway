"""The Illinois Central electric suburban track, drawn as its own railway beside the steam / diesel main line (Brendan, 18 Dec 2026: "IC electric is essentially a
parallel electric railway next to a steam/diesel line rather than one electric railway"). Writes traces/ic/ic_electric.geojson, three pieces:
- main: Randolph Street - Central Station - Kensington (the South Shore's line into Chicago, traces/chicago/cssb_route.json, which already ran east of Central Station),
  then Kensington - Richton (the Mississippi Rails Illinois Central main line, traces/ic/ic.geojson 'Centralia to Chicago').
- sc: the South Chicago branch (ic.geojson 'Stony Island to South Chicago'), joined to the electric main line.
- bi: the Blue Island branch (ic.geojson 'Blue Island Branch'), joined to the electric main line at Kensington.
The main line is shifted OFFSET metres to the east of the steam track (to its left, going south) from just south of Central Station to Richton, so the two read as two
railways side by side; north of Central Station the South Shore line is already apart from the Central Station tracks and is not moved. A drawing choice (Claude's):
the four electric tracks lay beside the two steam tracks on the same right of way, a few metres apart, not 50 m."""
import json, math, os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OFFSET = 50.0
TAPER = (41.861, 41.857)      # latitudes: no shift north of the first, the full shift south of the second
def mxy(lat): return 111320.0 * math.cos(math.radians(lat)), 110540.0
def dist(a, b):
    kx, ky = mxy((a[1] + b[1]) / 2); return math.hypot((a[0] - b[0]) * kx, (a[1] - b[1]) * ky)
def densify(P, step=40.0):
    out = [P[0]]
    for p, q in zip(P, P[1:]):
        n = max(1, int(dist(p, q) // step))
        for i in range(1, n + 1): out.append((p[0] + (q[0] - p[0]) * i / n, p[1] + (q[1] - p[1]) * i / n))
    return out
def shift(P):
    out = []
    for i, p in enumerate(P):
        a, b = P[max(0, i - 2)], P[min(len(P) - 1, i + 2)]
        kx, ky = mxy(p[1]); dx, dy = (b[0] - a[0]) * kx, (b[1] - a[1]) * ky; L = math.hypot(dx, dy) or 1
        nx, ny = -dy / L, dx / L                      # the left-hand normal (east, going south)
        w = 0.0 if p[1] >= TAPER[0] else 1.0 if p[1] <= TAPER[1] else (TAPER[0] - p[1]) / (TAPER[0] - TAPER[1])
        out.append((round(p[0] + nx * OFFSET * w / kx, 7), round(p[1] + ny * OFFSET * w / ky, 7)))
    return out
def main():
    cs = [tuple(p[:2]) for p in json.load(open(os.path.join(HERE, 'traces', 'chicago', 'cssb_route.json')))['route'] if p[2]]
    F = {f['properties']['name']: f['geometry']['coordinates'] for f in json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic.geojson')))['features'] if f['properties']['w'] <= 1.1}
    pts = json.load(open(os.path.join(HERE, 'traces', 'ic', 'icsub_points.json')))
    cc = F['Centralia to Chicago']                                        # south to north
    near = lambda P, q: min(range(len(P)), key=lambda i: dist(P[i], q))
    k, r = near(cc, cs[-1]), near(cc, pts['Richton, Ill.'])
    south = [tuple(p[:2]) for p in cc[r:k + 1]][::-1]                    # Kensington to Richton
    main = shift(densify(cs + south[1:]))
    sc0 = [tuple(p[:2]) for p in F['Stony Island to South Chicago']]
    bi0 = [tuple(p[:2]) for p in F['Blue Island Branch']][::-1]           # from the Kensington end
    join = lambda B: [main[near(main, B[0])]] + B
    feats = [dict(type='Feature', properties=dict(name=n, own='ic'), geometry=dict(type='LineString', coordinates=[list(p) for p in P]))
             for n, P in (('main', main), ('sc', join(sc0)), ('bi', join(bi0)))]
    json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(HERE, 'traces', 'ic', 'ic_electric.geojson'), 'w'))
    print('main', len(main), 'pts; sc', len(sc0) + 1, '; bi', len(bi0) + 1, '; Kensington join', round(dist(cs[-1], cc[k])), 'm')
if __name__ == '__main__': main()
