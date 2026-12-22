"""Trains drawn on top of each other (Brendan, 22 Dec 2026): trips whose places on the map stay within about 1.2 km, minute by minute, for MIN minutes or more in the same direction on a common day.
Finds one train drawn from two tables with different stops, which find_doubles.py misses. python3 tools/find_shadows.py [viz] [MIN=20] [line-key regex]"""
import json, sys, re, math
from bisect import bisect_right
from collections import defaultdict
V = json.load(open(sys.argv[1] if len(sys.argv) > 1 else 'viz_data.json')); MIN = int(sys.argv[2]) if len(sys.argv) > 2 else 20; K = re.compile(sys.argv[3] if len(sys.argv) > 3 else '')
D = lambda s: {i for i, c in enumerate(s[2:]) if c == '1'} if re.match(r'W_[01]{7}$', s) else set(range(7))
C = defaultdict(list); T = {}
for L in V['lines']:
    if L.get('water') or not K.match(L['key']): continue
    R = L['route']; ch = [p[2] for p in R]
    def at(c):
        i = min(max(bisect_right(ch, c), 1), len(R) - 1); a, b = R[i - 1], R[i]; f = min(max((c - a[2]) / ((b[2] - a[2]) or 1), 0), 1)
        return a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1])
    for t in L['trips']:
        T[t['id']] = (L, t); s = t['stops']
        for x, y in zip(s, s[1:]):
            a, b = (x[2] if x[2] is not None else x[1]) / 60, (y[1] if y[1] is not None else y[2]) / 60
            c0, c1 = L['stations'][x[0]]['chain'], L['stations'][y[0]]['chain']
            for m in range(math.ceil(a), math.ceil(b)):
                p = at(c0 + (c1 - c0) * (m - a) / ((b - a) or 1)); q = at(c0 + (c1 - c0) * (m + 1 - a) / ((b - a) or 1))
                C[(m % 1440, int(p[0] * 75), int(p[1] * 100))].append((t['id'], m, p, (q[0] - p[0], q[1] - p[1])))
P = defaultdict(set)
for (m, i, j), v in C.items():
    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1), (1, -1)):
        w = v if (dx, dy) == (0, 0) else C.get((m, i + dx, j + dy), ())
        for a in v:
            for b in w:
                if a[0] == b[0] or (w is v and a[0] > b[0]): continue
                if math.hypot((a[2][0] - b[2][0]) * 83, (a[2][1] - b[2][1]) * 111) > 1.2 or a[3][0] * b[3][0] * .55 + a[3][1] * b[3][1] <= 0: continue
                if not {(d + a[1] // 1440) % 7 for d in D(T[a[0]][1]['svc'])} & {(d + b[1] // 1440) % 7 for d in D(T[b[0]][1]['svc'])}: continue
                P[tuple(sorted((a[0], b[0])))].add(m)
f = lambda m: f'{(m // 60) % 24}:{m % 60:02d}'
n = 0
for (a, b), ms in sorted(P.items(), key=lambda q: -len(q[1])):
    if len(ms) < MIN: continue
    n += 1; e = lambda i: f"{T[i][0]['key']} {i} {T[i][0]['stations'][T[i][1]['stops'][0][0]]['name'].split(',')[0][:18]}>{T[i][0]['stations'][T[i][1]['stops'][-1][0]]['name'].split(',')[0][:18]}"
    q = sorted(ms); print(f"{len(ms):4} min from {f(q[0])} P.T.  {e(a)}  ==  {e(b)}")
print(n, 'pairs')
