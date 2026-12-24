"""a corner that another line on the map already rounds: the points of that line, as 'curve' in tools/out/junc.json"""
import json, math
from collections import defaultdict
V = json.load(open('viz_data.json'))['lines']; J = json.load(open('tools/out/junc.json')); KY = 111195.0; cell = lambda x, y: (int(x * 250), int(y * 330)); G = defaultdict(list); need = set()
for o in J:
    for x in o['legs']:
        for q in x['leg']:
            a, b = cell(*q); need |= {(a + i, b + j) for i in (-1, 0, 1) for j in (-1, 0, 1)}
for L in V:
    if L.get('water') or not L.get('mainline'): continue
    for a, b in zip(L['route'], L['route'][1:]):
        n = max(1, int((b[2] - a[2]) / 25))
        if n < 8 and cell(a[0], a[1]) not in need and cell(b[0], b[1]) not in need: continue
        for j in range(n):
            t = j / n; p = (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])); k = cell(*p)
            if k in need: G[k].append((p[0], p[1], a[2] + t * (b[2] - a[2]), L['key']))
def close(q, r):
    x, y = cell(*q); c = math.cos(math.radians(q[1])); o = defaultdict(list)
    for i in (-1, 0, 1):
        for j in (-1, 0, 1):
            for p in G.get((x + i, y + j), ()):
                d = math.hypot((p[0] - q[0]) * c, p[1] - q[1]) * KY
                if d < r: o[p[3]].append((d, p[2]))
    return o
n = 0
for o in J:
    for x in o['legs']:
        q1, p, q2 = x['leg']; A, B, C = close(q1, 38), close(q2, 38), close(p, 28); dir_ = math.hypot((q1[0] - q2[0]) * math.cos(math.radians(p[1])), q1[1] - q2[1]) * KY
        for k in set(A) & set(B) - set(x['keys']):
            s = min((abs(a[1] - b[1]), a[1], b[1]) for a in A[k] for b in B[k])
            if s[0] < min(dir_ * 1.25 + 40, 520) and not any(min(s[1:]) + 60 < c[1] < max(s[1:]) - 60 for c in C.get(k, ())): x['curve'] = [k, round(s[1]), round(s[2])]; n += 1; print(o['name'], x['labels'], x['keys'][:5], x['dirs'], x['inner'], 'by', k, [round(z) for z in s], 'direct', round(dir_), x['p']); break
json.dump(J, open('tools/out/junc.json', 'w')); print(n)
