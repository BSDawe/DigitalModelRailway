#!/usr/bin/env python3
"""A wide look for things that may be wrong (Brendan, 23 December 2026): python3 tools/audit.py [viz.json] [section ...]
sections: place (stations off their line, one name at two places, one place under two ids), town (stations far from the town of their name; needs
the U.S. town list), hops (a time that does not fit what the other trains take over the same stretch), slow, wait, turns (sharp corners a train runs
through without stopping), miles (traced against printed), words (odd names and notes)."""
import json, math, os, re, sys
from collections import defaultdict
from statistics import median
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
A = sys.argv[1:]; F = A.pop(0) if A and A[0].endswith('.json') else os.path.join(HERE, 'viz_data.json')
V = json.load(open(F)); L_ = [l for l in V['lines'] if l.get('mainline')]; MI = 1609.344
def dist(a, b): k = math.cos(math.radians((a[1] + b[1]) / 2)); return math.hypot((a[0] - b[0]) * k, a[1] - b[1]) * 111195
hm = lambda s: f'{int(s // 3600) % 24:02d}.{int(s // 60) % 60:02d}'
on = lambda x: not A or x in A
rail = [l for l in L_ if not l.get('water')]
if on('place'):
    print('== stations off their line'); seen = set()
    for l in L_:
        R = l['route']; i = 0
        for s in sorted(l['stations'], key=lambda s: s['chain']):
            while i < len(R) - 2 and R[i + 1][2] < s['chain']: i += 1
            a, b = R[i], R[i + 1]; t = (s['chain'] - a[2]) / ((b[2] - a[2]) or 1); p = (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t); d = dist(p, (s['lon'], s['lat']))
            if d > 150 and (s['gid'], round(d, -2)) not in seen: seen.add((s['gid'], round(d, -2))); print(f"  {l['key']} {s['name']} {d:.0f} m")
    print('== one id at two places'); g = defaultdict(list)
    for l in L_:
        for s in l['stations']: g[s['gid']].append((s['lon'], s['lat'], l['key'], s['name']))
    for k, v in g.items():
        d, a, b = max(((dist(p, q), p, q) for p in v for q in v[:1]), key=lambda x: x[0])
        if d > 400: print(f"  {k} {a[3]}: {d / 1000:.1f} km between {b[2]} and {a[2]}")
    print('== two ids, one name, close together'); grid = defaultdict(list)
    P = {k: (v[0][0], v[0][1], v[0][3], sorted({x[2] for x in v})) for k, v in g.items()}
    own = {l['key']: l['owner'] for l in L_}; norm = lambda n: re.sub(r'\s*\(.*?\)', '', re.sub(r',\s*[A-Z][\w. ]{0,6}\.?$', '', n)).lower().strip()
    byname = defaultdict(list)
    for k, p in P.items(): byname[norm(p[2])].append((k, p))
    for n, v in byname.items():
        for i, (k, p) in enumerate(v):
            for k2, q in v[i + 1:]:
                d = dist(p, q)
                if d < 6000 and {own[x] for x in p[3]} & {own[x] for x in q[3]}: print(f"  {p[2]} | {q[2]}: {d / 1000:.2f} km ({k} {k2}; {p[3][:2]} {q[3][:2]})")
if on('hops') or on('slow') or on('wait'):
    H = defaultdict(list); W = []
    for l in L_:
        S = l['stations']
        for t in l['trips']:
            q = [r for r in t['stops'] if len(r) < 4 or r[3] == 1]
            for r in q[1:-1]:
                if r[2] - r[1] > 5400 and not l.get('water'): W.append((r[2] - r[1], l['key'], t.get('num', t['id']), S[r[0]]['name'], hm(r[1]), hm(r[2])))
            for a, b in zip(q, q[1:]):
                d = abs(S[a[0]]['chain'] - S[b[0]]['chain']) / MI
                if d > .3: H[tuple(sorted((S[a[0]]['gid'], S[b[0]]['gid'])))].append((max(1, (b[1] - a[2]) / 60), d, l['key'], t.get('num', t['id']), S[a[0]]['name'], S[b[0]]['name'], a[2], b[1], bool(l.get('water'))))
    if on('hops'):
        print('== a time out of line with the other trains over the same stretch')
        out = []
        for k, v in H.items():
            if len(v) < 4: continue
            m = median(x[0] for x in v); 
            for x in v:
                if (x[0] > m * 2.6 and x[0] - m > 14) or (x[0] < m * .45 and m - x[0] > 6): out.append((x[0] / m, x, m, len(v)))
        for r, x, m, n in sorted(out, key=lambda q: -abs(math.log(q[0]))): print(f"  {x[2]} {x[3]} {x[4]} {hm(x[6])} - {x[5]} {hm(x[7])}: {x[0]:.0f} min for {x[1]:.1f} mi, usually {m:.0f} ({n} trains)")
    if on('slow'):
        print('== slow'); s = sorted({(round(x[1] / x[0] * 60, 1), x[2], x[3], x[4], x[5], hm(x[6]), hm(x[7]), round(x[1], 1)) for v in H.values() for x in v if not x[8] and x[1] > 4 and x[1] / x[0] * 60 < 6})
        for q in s: print('  ', *q)
    if on('wait'):
        print('== waits over 90 minutes'); [print('  ', round(w[0] / 60), *w[1:]) for w in sorted(W, reverse=True)]
if on('turns'):
    print('== corners sharper than 100 degrees, run through'); seen = set()
    for l in rail:
        R = l['route']; n = len(R); st = sorted(s['chain'] for s in l['stations']); j = k = 0
        for i in range(n):
            while j < i and R[i][2] - R[j][2] > 60: j += 1
            while k < n - 1 and R[k][2] - R[i][2] < 60: k += 1
            a, b, c = R[max(0, j - 1)], R[i], R[k]
            if R[i][2] - a[2] < 30 or c[2] - R[i][2] < 30: continue
            x1, y1, x2, y2 = (b[0] - a[0]) * math.cos(math.radians(b[1])), b[1] - a[1], (c[0] - b[0]) * math.cos(math.radians(b[1])), c[1] - b[1]
            m = math.hypot(x1, y1) * math.hypot(x2, y2)
            if m == 0: continue
            ang = math.degrees(math.acos(max(-1, min(1, (x1 * x2 + y1 * y2) / m))))
            if ang < 100: continue
            q = (round(b[0], 2), round(b[1], 2))
            if q in seen: continue
            near = min(l['stations'], key=lambda s: abs(s['chain'] - b[2])); dn = abs(near['chain'] - b[2])
            idx = l['stations'].index(near); calls = sum(any(r[0] == idx for r in t['stops']) for t in l['trips'])
            seen.add(q); print(f"  {l['key']} {l['label']}: {ang:.0f} deg at {b[1]:.5f}, {b[0]:.5f}, {dn / MI:.1f} mi from {near['name']} ({calls} of {len(l['trips'])} trains call)")
if on('miles'):
    print('== traced against printed'); seen = set()
    for l in rail:
        S = sorted(l['stations'], key=lambda s: s['chain'])
        for a, b in zip(S, S[1:]):
            if a.get('mile') is None or b.get('mile') is None: continue
            p = abs(b['mile'] - a['mile']); t = (b['chain'] - a['chain']) / MI; k = tuple(sorted((a['gid'], b['gid'])))
            if k in seen or p == 0: continue
            if abs(p - t) > 2.5 and max(p, t) / max(.1, min(p, t)) > 1.35: seen.add(k); print(f"  {l['key']} {a['name']} - {b['name']}: {t:.1f} traced, {p:.1f} printed")
if on('words'):
    print('== names'); seen = set()
    for l in L_:
        for s in l['stations']:
            n = s['name']
            if n in seen: continue
            seen.add(n)
            if re.search(r'  |^\s|\s$|[^\w\s.,()&\'’\-–/#:;"“”é]|\(\)|\bSta\b|\bJcn\b|\bRd\b|\bSt\.\s*$|\d{3,}|[a-z][A-Z](?!a?c)|,,|\.\.', n): print('  ', l['key'], repr(n))
