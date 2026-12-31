"""Washington & Old Dominion Railroad, Rosslyn - Purcellville (Official Guide, May 1948; Brendan's image, 27 Dec 2026): timetables_shortlines/wod_t001.csv and, given the Southern Railway KMZ (Mississippi Rails keeps the line there), traces/shortlines/wod.geojson
with Brendan's trace of the Rosslyn branch (traces/shortlines/wod_rosslyn_brendan.kml).
  python3 -I tools/wod_gen.py [traces/sou/Southern_Railway.kmz]"""
import json, math, os, re, sys, zipfile
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
T = '''0 +Rosslyn|6.05p|1.55p|6.15a|7.40a|11.05a|7.24p
2.0 Thrifton|6.10p|2.01p|6.20a|7.35a|10.59a|7.18p
5.0 +Bluemont Junction|6.23p|2.11p|6.28a|7.22a|10.50a|7.09p
7.0 +Falls Church|6.28p|2.16p|6.35a|7.17a|10.45a|7.04p
8.0 West End|6.34p|2.22p|6.39a|7.11a|10.40a|6.59p
10.0 Dunn Loring|6.39p|2.28p|6.45a|7.06a|10.34a|6.53p
11.0 Wedderburn|6.42p|2.30p|6.47a|7.02a|10.32a|6.51p
12.0 Vienna|6.46p|2.37p|6.56a|6.56a|10.27a|6.46p
15.0 Hunter|6.54p|2.45p|7.05a|6.49a|10.19a|6.39p
18.0 Sunset Hills|7.03p|2.55p|7.13a|6.40a|10.09a|6.31p
21.0 +Herndon|7.10p|3.01p|7.20a|6.35a|10.03a|6.25p
24.0 Sterling|7.19p|3.11p|7.30a|6.25a|9.54a|6.13p
28.0 Ashburn|7.30p|3.22p|7.39a|6.15a|9.42a|6.03p
30.0 Belmont Park|7.35p|3.27p|7.44a|6.10a|9.37a|5.58p
35.0 +Leesburg|7.45p|3.40p|7.58a|6.00a|9.27a|5.48p
38.0 Clarkes Gap||3.52p|8.13a||9.12a|5.35p
39.0 Paeonian Springs||3.55p|8.16a||9.10a|5.33p
41.0 Hamilton||4.00p|8.21a||9.04a|5.28p
45.0 +Purcellville||4.15p|8.32a||8.55a|5.20p'''
R = [l.split('|') for l in T.split('\n')]; C = [(3, 0, 0), (5, 0, 1), (1, 0, 0), (2, 1, 0), (4, 1, 1), (8, 1, 1)]
with open(os.path.join(B, 'timetables_shortlines', 'wod_t001.csv'), 'w') as f:
    f.write("""# Washington & Old Dominion Railroad, Rosslyn - Bluemont Junction - Purcellville (Official Guide, May 1948, table dated March, 1948; Brendan's image, 27 Dec 2026). Eastern time. All daily except Sunday (dagger); Nos. 4, 5 and 8 mixed (the sign); 1, 2 and 3 motor trains (Brendan, 31 Dec 2026).
# No electric trains since the early 1940s (Brendan). Alexandria - Potomac Yard - Bluemont Junction is freight service only.
""")
    for n, up, mx in C: f.write(f'#train col=No{n} num={n} dir={"up" if up else "down"} days="ex Sun" kind={"mixed" if mx else "motor"} note="Washington & Old Dominion {"mixed train " if mx else "motor train "}No. {n}, daily except Sunday (Official Guide, May 1948; Eastern time)."\n')
    f.write('mile,station,principal,prov,tz,' + ','.join(f'No{c[0]}' for c in C) + '\n')
    for i, r in enumerate(R):
        mi, y = r[0].split(' ', 1); v = []
        for k, (n, up, mx) in enumerate(C, 1):
            h = [j for j, q in enumerate(R) if q[k]]
            v.append('' if not r[k] else ((('ar ' if (i == h[0]) == bool(up) else 'lv ') if i in (h[0], h[-1]) else '') + r[k]))
        f.write(f'{mi},"{y.lstrip("+")}, Va.",{int(y[0] == "+")},VA,E,' + ','.join(v) + '\n')
if len(sys.argv) > 1:
    P = lambda s: [[round(float(x), 6) for x in p.split(',')[:2]] for p in re.search(r'<coordinates>([^<]*)', s)[1].split()]
    z = zipfile.ZipFile(sys.argv[1]); s = z.read(next(n for n in z.namelist() if n.endswith('.kml'))).decode('utf8', 'replace'); m = re.findall(r'<Placemark.*?</Placemark>', s, re.S)
    A, L = (P(next(x for x in m if f'<name>{n}</name>' in x)) for n in ('Alexandria to Leesburg', 'Leesburg to Round Hill VA')); W = P(open(os.path.join(B, 'traces', 'shortlines', 'wod_rosslyn_brendan.kml')).read())
    d = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1])
    def cut(c, p):                                                    # the point of c nearest p: (index of the piece, the point)
        best = None
        for i, (u, v) in enumerate(zip(c, c[1:])):
            x = math.cos(math.radians(p[1])); dx, dy = (v[0] - u[0]) * x, v[1] - u[1]; q = dx * dx + dy * dy or 1e-18; t = max(0, min(1, ((p[0] - u[0]) * x * dx + (p[1] - u[1]) * dy) / q)); r = [round(u[k] + t * (v[k] - u[k]), 6) for k in (0, 1)]
            if best is None or d(p, r) < best[0]: best = (d(p, r), i, r)
        return best
    _, i, j = cut(A, W[0]); W[0] = j; M = A[:i + 1] + [j]; L[-1] = A[0]
    H = {n: cut(M if n == 'Herndon' else L, p)[2] for n, p in (('Herndon', (-77.38595, 38.970433)), ('Hamilton', (-77.650333, 39.143933)), ('Purcellville', (-77.7147, 39.1376)))}; print(j, H)
    _, i, p = cut(L, H['Purcellville']); L = [p] + L[i + 1:]
    json.dump(dict(type='FeatureCollection', source="Mississippi Rails (Tony Howe and David Price), Southern Railway file; Rosslyn - Bluemont Junction: Brendan Dawe's trace", features=[dict(type='Feature', properties=dict(name=n), geometry=dict(type='LineString', coordinates=c)) for n, c in
              (('Rosslyn - Bluemont Junction (Brendan)', W[::-1]), ('Bluemont Junction - Leesburg', M[::-1]), ('Leesburg - Purcellville', L[::-1]))]), open(os.path.join(B, 'traces', 'shortlines', 'wod.geojson'), 'w'))
