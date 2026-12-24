"""One railway, one station name, two ids 1 - 25 km apart: a station two tables put at two places (trains then fail to join there).  Usage: python3 tools/twin_stations.py"""
import collections, json, math, os
v = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'viz_data.json')))
P = collections.defaultdict(dict)
for l in v['lines']:
    if l.get('water') or l.get('kind') == 'v': continue
    for s in l['stations']: P[(l['label'], s['name'])].setdefault(s['gid'] or l['key'], (s['lat'], s['lon'], []))[2].append(l['key'])
km = lambda a, b: math.hypot((a[0] - b[0]) * 111, (a[1] - b[1]) * 111 * math.cos(math.radians(a[0])))
out = []
for k, d in P.items():
    L = list(d.items()); D = [km(a[1], b[1]) for i, a in enumerate(L) for b in L[i + 1:]]; D = [x for x in D if 1 < x < 25]
    if D: out.append((round(max(D), 1), k, L))
for m, k, L in sorted(out, key=lambda x: -x[0]): print(m, *k, '|', ' ; '.join(f"{g} {x[0]:.4f},{x[1]:.4f} {','.join(x[2][:4])}" for g, x in L))
print(len(out))
