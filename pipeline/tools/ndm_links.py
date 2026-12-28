"""Links for the Mexican lines that are in none of MexList's files (traces/ndm/ndm_links.geojson): straight from station to station, dashed (est), until there is a trace. '*' at a station: the nearest point of the track. Run after pts.py: python3 -W ignore tools/ndm_links.py"""
import json, math, os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); P = json.load(open(os.path.join(H, 'tools', 'ndm_gen', 'points.json')))['_pt']
F = json.load(open(os.path.join(H, 'traces', 'ndm', 'ndm.geojson')))['features']; km = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1]) * 111.19
exec(open(os.path.join(H, 'tools', 'ndm_gen', 'hand.py')).read(), X := {}); PX = {**P, **X['PT']}
L = [('ndem', '*San Bartolo', 'Rio Verde'), ('ndem', '*Calles', 'El Mante'), ('ndem', '*Gregorio Garcia', 'Tlahualilo'), ('ndem', '*Guanajuato', 'Guanajuato'), ('cow', '*Santa Rosalia', 'La Boquilla'),
     ('ndem', '*Torreon', 'Matamoros (Coah.)', '*Gregorio Garcia'), ('fcm', '*Munoz', 'Chignahuapan'), ('fcm', '*San Marcos (Pue.)', 'Acatzingo', '*Rosendo Marquez', 'Ixcaquixtla'), ('fcm', '*Ometusco', 'Zempoala', '*Pachuca'), ('fcm', '*Cordoba', 'Tomatlan', 'Coscomatepec')] + [tuple(x) for x in json.load(open(os.path.join(H, 'tools', 'ndm_gen', 'links.json')))]
def joins():
    """pieces of the network that stand apart, joined to the rest at their nearest points (under 1.6 km)"""
    import sys; sys.path.insert(0, H); import networkx as nx, ndm_track; from scipy.spatial import cKDTree
    ndm_track.FILES[:] = ndm_track.FILES[:1] + ndm_track.FILES[2:]; G, N, _ = ndm_track.graph(); C = sorted(nx.connected_components(G), key=len, reverse=True); main = list(C[0]); out = []
    for c in C[1:]:
        t = cKDTree([x[:2] for x in main]); d, i = t.query([x[:2] for x in c]); k = min(range(len(d)), key=lambda j: d[j]); a = list(c)[k]; b = main[i[k]]
        if d[k] < 1600 and len(c) > 12: out.append(('ndem', [*ndm_track._I.transform(*a[:2]), 0, d[k]], [*ndm_track._I.transform(*b[:2]), 0])); main += list(c)
    return out
def near(p):
    k = math.cos(math.radians(p[1])); best = (9e9, None)
    for f in F:
        c = f['geometry']['coordinates']
        for a, b in zip(c, c[1:]):
            x, y = (b[0] - a[0]) * k, b[1] - a[1]; t = max(0, min(1, ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / (x * x + y * y or 1))); q = [round(a[0] + t * (b[0] - a[0]), 6), round(a[1] + t * (b[1] - a[1]), 6)]; d = km(q, p)
            if d < best[0]: best = (d, q)
    return best[1]
if __name__ == '__main__':
    out = []
    for own, *S in L + [(o, a[:3], b) for o, a, b in joins()]:
        c = [(near(PX[s[1:]]) if isinstance(s, str) and s[0] == '*' else PX[s]) if isinstance(s, str) else (near(s) if len(s) < 3 else s[:2]) for s in S]
        print(own, S, [round(km(a, b), 1) for a, b in zip(c, c[1:])])
        out.append(dict(type='Feature', properties=dict(name=f'link {S[0]} - {S[-1]}', own=own, **({'cost': 1.1} if sum(km(a, b) for a, b in zip(c, c[1:])) < .4 or S[-1] == 'Mexico' else {'est': True, 'cost': 1.5})), geometry=dict(type='LineString', coordinates=c)))
    json.dump(dict(type='FeatureCollection', features=out), open(os.path.join(H, 'traces', 'ndm', 'ndm_links.geojson'), 'w'), ensure_ascii=False)
