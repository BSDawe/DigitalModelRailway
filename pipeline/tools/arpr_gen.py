"""Puerto Rico (Brendan, 25 Dec 2026): the American Railroad Company of Porto Rico and the Ponce & Guayama (Official Guide, table of April 1948; private repo scans/og1948_pr/). Track: traces/arpr/porto_rico_railways_1940s.geojson, traced from the U.S. Geological
Survey's quadrangles of 1938 - 1950 (Claude and Brendan; the project's PUERTO_RICO_TRACE.md). Writes traces/arpr/arpr.geojson (the track passenger trains use, by owner, and the stations) and timetables_arpr/*.csv. Run: python3 tools/arpr_gen.py
Kilometres are printed; the page's miles are those turned into miles. Humacao line and Ponce & Guayama: distances along the trace (the P. & G.'s printed 75 km is its whole system with branches; Brendan)."""
import json, math, os
import networkx as nx
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(H, 'traces', 'arpr'); C = os.path.join(H, 'timetables_arpr')
F = json.load(open(os.path.join(T, 'porto_rico_railways_1940s.geojson')))['features']
OWN = {'American Railroad Co. of Porto Rico': 'arpr', 'Ponce and Guayama Railroad': 'png', 'Fajardo Development Co': 'fajd', 'Ferrocarriles del Este': 'feste', 'Ferrocarril de Pasto Viejo': 'feste'}
xy = lambda p: (p[0] * 105800, p[1] * 110700); d = lambda a, b: math.dist(xy(a), xy(b))
G = nx.Graph()
L = [[tuple(p) for p in f['geometry']['coordinates']] for f in F]; O = [OWN.get(f['properties']['operator']) for f in F]
for i, c in enumerate(L):
    if O[i]:
        for a, b in zip(c, c[1:]):
            if a != b: G.add_edge((i, a), (i, b), w=d(a, b), o=O[i])
for i, c in enumerate(L):                                            # a piece's end is tied to the nearest point of each piece within 160 m
    for e in (c[0], c[-1]) if O[i] else ():
        for j, q in enumerate(L):
            if j != i and O[j]:
                m = min(q, key=lambda p: d(p, e))
                if d(m, e) < 160: G.add_edge((i, e), (j, m), w=d(m, e), o=O[i])
near = lambda p: min(G.nodes, key=lambda n: d(n[1], p))
def path(*pts):
    P = []
    for a, b in zip(pts, pts[1:]): q = nx.shortest_path(G, near(a), near(b), 'w'); P += q if not P else q[1:]
    return P
def chain(P):
    o = [0]
    for u, v in zip(P, P[1:]): o.append(o[-1] + d(u[1], v[1]) / 1000)
    return o
def at(P, p): c = chain(P); i = min(range(len(P)), key=lambda i: d(P[i][1], p)); return c[i], P[i][1]
SJ, PONCE, SG = (-66.111303, 18.46521), (-66.6159, 18.006494), (-67.0450, 18.0817)   # Ponce: Brendan's point
MAIN = path(SJ, (-66.058519, 18.426067), (-66.374946, 18.454656), (-67.12463, 18.476699), (-67.085481, 18.101966), (-67.0544, 18.039779), PONCE)
BR = path((-67.1397, 18.2013), (-67.085481, 18.101966), (-67.069819, 18.093047), (-67.036953, 18.08244), (-66.9605, 18.0777))
HUM = path(SJ, (-66.058519, 18.426067), (-66.052438, 18.401627), (-65.9593, 18.3830), (-65.637584, 18.273363), (-65.8241, 18.1476)); PG = path(PONCE, (-66.583019, 17.998019), (-66.117075, 17.988932))
ST = {}
for P, X in ((MAIN, {'San Juan': SJ, 'Martín Peña': (-66.0585, 18.4261), 'Bayamón': (-66.1556, 18.3990), 'Vega Baja': (-66.3877, 18.4446), 'Manatí': (-66.4922, 18.4277), 'Arecibo': (-66.7157, 18.4725), 'Aguadilla': (-67.1541, 18.4274), 'Mayagüez City': (-67.1397, 18.2013),
                     'Filial Amor': (-67.0855, 18.102), 'San Germán': SG, 'Lajas': (-67.0544, 18.0398), 'Santa Rita': (-66.879, 18.0125), 'Yauco': (-66.8499, 18.0349), 'Ponce': PONCE}),
             (BR, {'San Germán (branch)': SG, 'Sabana Grande': (-66.9605, 18.0777)}), (HUM, {'Santurce': (-66.0690, 18.4480), 'Río Piedras': (-66.0500, 18.3985), 'Carolina': (-65.9593, 18.3830), 'Humacao': (-65.8241, 18.1476)}), (PG, {'Guayama': (-66.1171, 17.9889)})):
    for n, p in X.items(): k, q = at(P, p); ST[n] = q; print(f'{n:22} km {k:6.1f}  moved {d(p, q):5.0f} m')
# the track used, cut into pieces where owners change or lines meet
U = nx.Graph()
for P in (MAIN, BR, HUM, PG):
    for u, v in zip(P, P[1:]):
        if u[1] != v[1]: U.add_edge(u[1], v[1], o=G[u][v]['o'])
stop = {n for n in U if U.degree(n) != 2 or len({U[n][m]['o'] for m in U[n]}) > 1}; seen = set(); feats = []
for s in sorted(stop):
    for m in sorted(U[s]):
        if frozenset((s, m)) in seen: continue
        run = [s, m]; seen.add(frozenset((s, m)))
        while run[-1] not in stop: n = next(x for x in U[run[-1]] if x != run[-2]); seen.add(frozenset((run[-1], n))); run.append(n)
        feats.append(dict(type='Feature', properties=dict(own=U[s][m]['o']), geometry=dict(type='LineString', coordinates=run)))
json.dump(dict(type='FeatureCollection', source='U.S. Geological Survey quadrangles, 1938 - 1950, traced by Claude and Brendan Dawe', stations=ST, features=feats), open(os.path.join(T, 'arpr.geojson'), 'w'), ensure_ascii=False)
print(len(feats), 'pieces', {o: round(sum(d(a, b) for a, b, x in U.edges(data=True) if x['o'] == o) / 1000, 1) for o in ('arpr', 'fajd', 'feste', 'png')})
def table(fn, head, cols, rows):
    with open(os.path.join(C, fn), 'w') as f:
        f.write('# ' + head + '\n')
        for c, num, di, days, note in cols: f.write(f'#train col={c} num={num} dir={di} days="{days}" kind=passenger note="{note}"\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(c[0] for c in cols) + '\n')
        for km, s, *x in rows: f.write(f'{km / 1.609344:.1f},"{s}",1,PR,A,' + ','.join(x) + '\n')
A = 'American Railroad Company of Porto Rico (Official Guide, table of April 1948; Atlantic Standard Time).'
q = lambda n, di: (f't{n}', n, di, 'daily', f'No. {n}, {A}')
table('arpr_t001.csv', 'American Railroad Company of Porto Rico, San Juan - Ponce (Official Guide, table of April 1948). Atlantic time, an hour ahead of Eastern. Kilometres printed, here in miles. Nothing is timed at Boqueron (km 222): left out.', [q(3, 'down'), q(5, 'down'), q(1, 'down'), q(2, 'up'), q(6, 'up'), q(4, 'up')], [
    (0, 'San Juan', 'lv 9.00p', 'lv 1.20p', 'lv 7.20a', 'ar 5.10p', 'ar 1.45p', 'ar 6.53a'), (8, 'Martín Peña', '9.26p', '1.46p', '7.46a', '4.44p', '1.12p', '6.27a'), (19, 'Bayamón', '9.44p', '2.06p', '8.04a', '4.22p', '12.50p', '6.04a'),
    (46, 'Vega Baja', '10.36p', '3.01p', '8.56a', '3.29p', '11.54a', '5.12a'), (58, 'Manatí', '10.58p', '3.22p', '9.18a', '3.06p', '11.32a', '4.50a'), (86, 'Arecibo', '11.54p', '4.17p', '10.11a', '2.12p', '10.36a', '3.57a'),
    (143, 'Aguadilla', '2.03a', '6.17p', '12.17p', '12.05p', '8.31a', '1.55a'), (188, 'Mayagüez City', '3.45a', 'ar 7.40p', '1.57p', '10.20a', 'lv 7.00a', '12.09a'), (204, 'Filial Amor', 'f4.13a', '', '2.28p', '9.45a', '', 'f11.29p'),
    (209, 'San Germán', '4.23a', '', '2.38p', '9.35a', '', '11.18p'), (218, 'Lajas', 'f4.47a', '', '3.04p', '9.14a', '', 'f10.56p'), (238, 'Santa Rita', '5.24a', '', '3.41p', '8.37a', '', '10.12p'), (242, 'Yauco', '5.33a', '', '3.50p', '8.24a', '', '10.02p'), (277, 'Ponce', 'ar 6.35a', '', 'ar 4.50p', 'lv 7.20a', '', 'lv 9.00p')])
table('arpr_t002.csv', 'American Railroad Company of Porto Rico, Mayaguez City - Sabana Grande (Official Guide, table of April 1948). Atlantic time.', [q(21, 'down'), q(22, 'up')], [
    (188, 'Mayagüez City', 'lv 3.00p', 'ar 8.57a'), (204, 'Filial Amor', '3.45p', '8.22a'), (209, 'San Germán', '4.05p', '8.12a'), (220, 'Sabana Grande', 'ar 4.25p', 'lv 7.50a')])
c = lambda n: at(HUM, ST[n])[0]; k0, k1 = c('Santurce'), c('Humacao')
hm = lambda m: f'{(m // 60 - 1) % 12 + 1}.{m % 60:02d}{"p" if m >= 720 else "a"}'
R = [(c(n) - k0, n, hm(round(364 + 300 * (c(n) - k0) / (k1 - k0))), hm(round(1080 - 300 * (c(n) - k0) / (k1 - k0)))) for n in ('Santurce', 'Martín Peña', 'Río Piedras', 'Carolina', 'Humacao')]
N = 'San Juan and Humacao Line, ' + A + ' Only the leaving times and a running time of about 5 hours are printed: the other times are estimated by distance. East of Carolina over the tracks of the Fajardo Development Co. and the Ferrocarriles del Este, by the trace.'
table('arpr_t003.csv', 'American Railroad Company of Porto Rico, San Juan and Humacao Line: leaves Santurce 6.04 a.m., Humacao 1.00 p.m., daily except Sunday and holy days (the sign is ignored), running time about 5 hours. Miles by the trace.', [('out', 'Train', 'down', 'ex Sun', N), ('back', 'Train', 'up', 'ex Sun', N)],
      [(k, n, ('lv ' if n == 'Santurce' else 'ar ~' if n == 'Humacao' else '~') + a, ('ar ~' if n == 'Santurce' else 'lv ' if n == 'Humacao' else '~') + b) for k, n, a, b in R])
g = at(PG, ST['Guayama'])[0]; N = 'Ponce & Guayama Railroad (Official Guide, table of April 1948; Atlantic Standard Time): only the times at Ponce and Guayama are printed.'
table('png_t001.csv', 'Ponce & Guayama Railroad (Official Guide, table of April 1948). Atlantic time. The 75 kilometres printed are the whole system with its branches (Brendan): miles by the trace.',
      [('dw', 'Train', 'down', 'ex Sun', N), ('ds', 'Train', 'down', 'Sun', N), ('uw', 'Train', 'up', 'ex Sun', N), ('us', 'Train', 'up', 'Sun', N)], [(0, 'Ponce', 'lv 8.30a', 'lv 8.00a', 'ar 4.03p', 'ar 6.25p'), (g, 'Guayama', 'ar 11.37a', 'ar 10.22a', 'lv 1.00p', 'lv 4.00p')])
