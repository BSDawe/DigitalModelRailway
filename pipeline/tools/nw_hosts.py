"""traces/nw/nw_links.geojson: the stretches where the Norfolk & Western ran over other railways and union terminals, cut from the routes already on the map (each piece in its owner's colour), and straight links (est) where a
trace is missing: Kemper Street Station and the Durham line's way out of Union Station, Lynchburg. Run: python3 tools/nw_hosts.py"""
import json, math, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); VL = [l for l in json.load(open(os.path.join(H, 'viz_data.json')))['lines'] if not l.get('water') and l.get('mainline') and not l['key'].startswith(('nw_', 'nkp_') + (('cnw_',) if os.environ.get('RAIL_SYS') == 'cnw' else ('mp_',) if os.environ.get('RAIL_SYS') == 'mp' else ('tp_',) if os.environ.get('RAIL_SYS') == 'tp' else (os.environ['RAIL_SYS'] + '_',) if os.environ.get('RAIL_SYS') in ('cei', 'slr', 'cgw', 'mstl') else ()))]; L = {l['key']: l for l in VL}
D = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(b[1])), a[1] - b[1]) * 111195
def near(R, p): i = min(range(len(R)), key=lambda i: D(R[i], p)); return i
def put(R, p):
    """the route with the point of it nearest p made a vertex"""
    best = (9e9, 0, None); k = math.cos(math.radians(p[1]))
    for i, (a, b) in enumerate(zip(R, R[1:])):
        x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0, min(1, ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0
        q = [round(a[0] + t * (b[0] - a[0]), 6), round(a[1] + t * (b[1] - a[1]), 6)]; d = D(q, p)
        if d < best[0]: best = (d, i, q)
    return R[:best[1] + 1] + [best[2]] + R[best[1] + 1:]
def owner(p):
    """who draws the track here"""
    best = (60, None)
    for l in VL:
        R = l['route']
        for a, b in zip(R, R[1:]):
            if min(a[0], b[0]) - .001 > p[0] or max(a[0], b[0]) + .001 < p[0] or min(a[1], b[1]) - .001 > p[1] or max(a[1], b[1]) + .001 < p[1]: continue
            k = math.cos(math.radians(p[1])); x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0, min(1, ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0
            d = D((a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])), p); c = a[2] + t * (b[2] - a[2])
            o = next((s['owner'] for s in l.get('segments', []) if s['a'] <= c <= s['b']), l.get('owner'))
            if o not in (None, 'none') and d < best[0]: best = (d, o)
    return best[1]
def cut(name, key, a, b):
    R = [p[:2] for p in L[key]['route']]; R = put(put(R, a), b); i, j = sorted((near(R, a), near(R, b))); r = R[i:j + 1]; O = []; last = None
    for p, q in zip(r, r[1:]): last = owner(((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)) or last; O.append(last)
    O = [o or next(x for x in O if x) for o in O]; out = []; k = 0
    while k < len(O):
        m = k
        while m < len(O) and O[m] == O[k]: m += 1
        out.append(dict(type='Feature', properties=dict(name=name, own=O[k]), geometry=dict(type='LineString', coordinates=r[k:m + 1]))); k = m
    print(name, round(sum(D(p, q) for p, q in zip(r, r[1:])) / 1609.344, 2), 'mi', [f['properties']['own'] for f in out]); return out
def link(name, *P, est=True, own='nw'): return [dict(type='Feature', properties=dict(name=name, own=own, **({'est': 1} if est else {})), geometry=dict(type='LineString', coordinates=[list(p) for p in P]))]
if __name__ == '__main__':
    F = cut('Clare - Cincinnati Union Terminal', 'prr_094', (-84.3752, 39.1398), (-84.5378, 39.1100))
    F += cut('Columbus Union Station', 'prr_001', (-82.9524974, 39.9802666), (-83.000608, 39.971326))
    F += link('Norfolk, into the Terminal Station (Brendan, 26 Dec 2026)', (-76.275812, 36.843034), *[tuple(p) for p in json.load(open(os.path.join(HERE, 'traces', 'ns', 'norfolk_brendan.geojson')))['features'][3]['geometry']['coordinates'][::-1]], (-76.2819, 36.8431), est=False)
    F += link('Hagerstown station', (-77.7348, 39.6426), (-77.728334, 39.642272), est=False)
    F += link('Lynchburg, Kemper Street Station', (-79.1568, 37.4060), (-79.16644, 37.38850))
    F += link('Lynchburg, Union Station - 12th Street', (-79.14139, 37.41740), (-79.1445, 37.4050), (-79.1549, 37.3912))
    json.dump(dict(type='FeatureCollection', source='cut from lines on the map; straight links', features=F), open(os.path.join(H, 'traces', 'nw', 'nw_links.geojson'), 'w')); print(len(F), 'pieces')
