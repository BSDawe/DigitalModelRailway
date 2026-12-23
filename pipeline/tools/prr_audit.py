"""Every printed time of the Pennsylvania's tables looked for on the map (Brendan, 22 Dec 2026: "seem to be missing NEC trains"): columns with trains' times that no train on the map has at that station, that minute and that day.
Reads viz_data.json as assembled (after doubles.py). Run: python3 -W ignore tools/prr_audit.py [table-regex]"""
import collections, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]
import prr_lines as Q
V = json.load(open(os.path.join(H, 'viz_data.json')))
at = collections.defaultdict(set); CH = {}
par = {}
def root(i):
    while par.get(i, i) != i: i = par[i]
    return i
for L in V['lines']:
    for t in L['trips']:
        for q in (t.get('next'), t.get('prev')):
            if q: par[root(t['id'])] = root(q)
for L in V['lines']:
    if L.get('water') or L['key'].startswith('lirr'): continue
    g = [s.get('gid') for s in L['stations']]
    for t in L['trips']:
        for x in t['stops']:
            for v in {x[1], x[2]}: at[g[x[0]], (v // 60 + 180) % 1440].add(root(t['id']))
name = collections.defaultdict(set)
for (b, n), s in Q.STN.items(): name[n].add(s)
pat = re.compile(sys.argv[1] if len(sys.argv) > 1 else '.'); tot = 0
for k, t in Q.T.items():
    if k[0] == 'l' or not pat.search(k): continue
    for i, num in enumerate(t['cols']):
        P = []
        for r in t['rows']:
            c = r['cells'][i]
            if not isinstance(c, tuple): continue
            n = Q.strip(r['st']); S = {Q.STN[b, n] for b in Q.base_of.get(k, []) if (b, n) in Q.STN} or name.get(n, set())
            S = {s.split('~')[0] for s in S}
            if S: P.append((n, c[1], {z for s in S for q in (c[1], c[2]) for e in (0, 1, -1) for z in at.get((s, (q + e) % 1440), ())}))
        cnt = collections.Counter(z for _, _, Z in P for z in Z)
        if not P: continue
        best = cnt.most_common(1)[0][0] if cnt else None; miss = [(n, f'{v // 60 % 24}.{v % 60:02}') for n, v, Z in P if best not in Z]
        if len(miss) > max(1, .12 * len(P)): tot += 1; print(k, num, t['days'][i], best, f'{len(P) - len(miss)} of {len(P)}; missing', miss[:5])
print(tot, 'columns')
