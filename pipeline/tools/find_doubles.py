"""The same train drawn twice (Brendan, 22 Dec 2026): two trips leaving and reaching the same two stations at the same minutes on a common day, over the longest shared run.
python3 tools/find_doubles.py [viz_data.json]"""
import json, sys, os
from collections import defaultdict
V = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'viz_data.json')))
H = defaultdict(list); T = {}
for L in V['lines']:
    if L.get('water'): continue
    for t in L['trips']:
        T[t['id']] = (L, t); st = t['stops']; g = [L['stations'][s[0]].get('gid') for s in st]
        E = [(g[k], int(round((st[k][2] if st[k][2] is not None else st[k][1]) / 60)), int(round((st[k][1] if st[k][1] is not None else st[k][2]) / 60))) for k in range(len(st))]
        for i in range(len(E)):
            for j in range(i + 1, len(E)): H[(E[i][0], E[i][1] % 1440, E[j][0], E[j][2] % 1440)].append((t['id'], E[i][1] // 1440, (E[j][2] - E[i][1])))
P = {}
days = lambda t, off: {(k + off) % 7 for k, c in enumerate(t['svc'].split('_')[1]) if c == '1'} if '_' in t['svc'] else set(range(7))
for k, v in H.items():
    if len(v) < 2: continue
    for a in range(len(v)):
        for b in range(a):
            if v[a][0] == v[b][0]: continue
            x, y = T[v[a][0]], T[v[b][0]]
            if not days(x[1], v[a][1]) & days(y[1], v[b][1]): continue
            key = tuple(sorted((v[a][0], v[b][0])))
            if v[a][2] > P.get(key, (0,))[0]: P[key] = (v[a][2], k)
N = {s.get('gid'): s['name'] for L in V['lines'] for s in L['stations']}
f = lambda m: f'{(m // 60) % 24}:{m % 60:02d}'
for (a, b), (d, k) in sorted(P.items(), key=lambda q: -q[1][0]):
    print(f"{d:5} min  {T[a][0]['key']}/{T[a][1]['num']} = {T[b][0]['key']}/{T[b][1]['num']}  {N[k[0]]} {f(k[1])} - {N[k[2]]} {f(k[3])} (Pacific)")
print(len(P), 'pairs')
