#!/usr/bin/env python3
"""The junctions where a curve is probably missing, as a KML for Google Earth, for Brendan to trace (24 December 2026: "a list of junctions with likely missing diverging tracks that I can fill in"). Run after tools/track_review/run.sh:
python3 tools/junction_list.py OUT.kml. Folders by how sure it is: 1 trains go round the corner without a stop; 2 run in to a station and back though the printed miles leave no room for it; 3 a stop at the corner, so the train may really have
backed; 4 miles that do agree with the run in and back (probably real; to look at only). Each pin has a sketched curve
between the two arms a train joins (a guide only); the track the map draws within 1.5 km of a pin is in cyan. Pin numbers never change once sent (tools/junction_pins.json; tools/junctions_v508.kml was the first list).
A station the same train calls at twice, before and after the run in, is a real reversal and goes in folder 4 (Rycroft, Alta., 24 December 2026)."""
import json, sys, math, html
J = json.load(open('tools/out/junc.json')); KY = 111195.0
OUT = sys.argv[1]; VERSION = open('STATE.md').read().split('(Version ')[1].split(')')[0]; SKIP = ('Ipala', 'Zacatecoluca', 'Mulgrave switchback'); F = {1: [], 2: [], 3: [], 4: []}; seen = {}
for o in J:
    for x in o['legs']:
        if x['inner'] < 18 or any(s in o['name'] for s in SKIP): continue
        spur = x['L'] > 90; miles = x['cat'] if spur else None
        if x.get('curve'): continue
        tip = (x.get('tip') or [0, 0, ''])[2]
        if miles == 'R': f = 4
        elif miles in ('W', 'U'): f = 2 if miles == 'W' or x['calls'] == 0 else 3
        else: f = 1 if x['calls'] == 0 else 3
        k = (round(x['p'][0], 3), round(x['p'][1], 3), tuple(x['dirs']))
        if k in seen: continue
        # both ends of one run in and back: keep one
        t = (tip, tuple(sorted(x['labels'])), tuple(sorted(x['dirs']))) if spur else None
        if t and t in seen: continue
        seen[k] = 1
        if t: seen[t] = 1
        F[f].append((o, x, spur, tip))
T = {1: '1. Curve most likely missing (trains go round the corner without stopping)', 2: '2. Probably missing (the printed miles leave no room for running in and back)', 3: '3. Perhaps (trains stop here, so some may really have backed)', 4: '4. Probably real (the miles agree with running in and back)'}
S = ''.join(f'<Style id="f{i}"><IconStyle><color>{c}</color><scale>1.0</scale><Icon><href>http://maps.google.com/mapfiles/kml/paddle/wht-blank.png</href></Icon></IconStyle><LineStyle><color>{c}</color><width>4</width></LineStyle></Style>' for i, c in ((1, 'ff2020e0'), (2, 'ff2080ff'), (3, 'ff20d0f0'), (4, 'ff909090')))
V = json.load(open('viz_data.json'))['lines']; K = {l['key']: l for l in V}
def twice(x):
    """does a train of these lines call at the same station both before and after the turn?"""
    for k in x['keys']:
        l = K[k]; R = l['route']; p = x['p']; c = math.cos(math.radians(p[1])); D = lambda s: math.hypot((s['lon'] - p[0]) * c, s['lat'] - p[1]) * KY
        S = l['stations']; g = {}
        for i, s in enumerate(S):
            if D(s) < max(700, x['L'] + 500): g.setdefault(s['gid'], []).append(i)
        for ix in g.values():
            if len(ix) > 1 and any(sum(r[0] in ix for r in t['stops']) > 1 for t in l['trips']): return True
b = []; n = 0; txt = []; ALL = []; real = 0
# pin numbers never change: a junction within 300 m of a pin already sent keeps its number; new ones go on from the last. DONE: traced or settled by Brendan (tools/junctions_done.json: number -> how)
import re
OLD = json.load(open('tools/junction_pins.json')); DONE = json.load(open('tools/junctions_done.json')); LAST = max(int(k[1:]) for k in OLD); used = {}
dist = lambda a, c: math.hypot((a[0] - c[0]) * math.cos(math.radians(a[1])), a[1] - c[1]) * KY
CAND = sorted(((dist(q[1]['p'], v['p']) + (0 if v['name'] == q[0]['name'] else 120), k, f, i) for f in F for i, q in enumerate(F[f]) for k, v in OLD.items() if abs(v['p'][1] - q[1]['p'][1]) < .004 and dist(q[1]['p'], v['p']) < 300), key=lambda c: c[0]); num = {}
for d_, k, f, i in CAND:
    if k in used or (f, i) in num: continue
    used[k] = 1; num[(f, i)] = int(k[1:])
struck = []
for f in F:
    for i in sorted(range(len(F[f])), key=lambda i: -F[f][i][1]['trips']):
        q = F[f][i]; n = num.get((f, i))
        if n is None: LAST += 1; n = LAST; OLD[f'J{n:03d}'] = dict(name=q[0]['name'], p=q[1]['p'], v=VERSION); print('new', f'J{n:03d}', f, q[0]['name'], q[1]['labels'], q[1]['p'], q[1]['trips'])
        if f'J{n:03d}' in DONE: struck.append((f'J{n:03d}', q[0]['name'], q[1]['p'])); continue
        ALL.append((n, f, q))
print('struck (settled):', struck); print('no longer found:', sorted(set(OLD) - set(DONE) - {f'J{n:03d}' for n, _, _ in ALL}))
json.dump(OLD, open('tools/junction_pins.json', 'w'), ensure_ascii=False)
G = {1: [], 2: [], 3: [], 4: []}
for n, f, q in ALL:
    t = twice(q[1]); real += bool(t and f < 4); G[4 if t else f].append((n, t, q))
def bez(a, p, c, n=8): return [((1 - t) ** 2 * a[0] + 2 * t * (1 - t) * p[0] + t * t * c[0], (1 - t) ** 2 * a[1] + 2 * t * (1 - t) * p[1] + t * t * c[1]) for t in (i / n for i in range(n + 1))]
for f in G:
    r = []; vis = f'<visibility>{int(f < 4)}</visibility>'
    for n, tw, (o, x, spur, tip) in G[f]:
        w = f"J{n:03d}"; nums = ', '.join(dict.fromkeys(str(z) for z in x['nums'])); lab = ' / '.join(x['labels'])
        d = [lab, f"Joins the arms toward {x['dirs'][0]} and {x['dirs'][1]}", f"{x['trips']} trains in the week's tables: {nums[:90]}"]
        if tw: d.append('The table has the same train at this station twice, before and after the turn: a real reversal')
        if spur: d.append(f"Now runs {x['L']} m to {tip or 'a stub'} and back; " + {'W': 'printed miles fit better without it', 'U': 'printed miles do not settle it', 'R': 'printed miles agree with it', 'S': 'too short for the miles to settle'}.get(x['cat'], ''))
        if x['calls']: d.append(f"{x['calls']} of them stop within 450 m" + (f" ({x['st']})" if x.get('st') else ''))
        if x['file']: d.append('Some other track is on file inside the corner')
        if x.get('near'): d.append('Another line on the map has a curve here')
        nm = html.escape(o['name'] if o['off'] < 700 else f"near {o['name']} ({o['off'] / 1609.344:.1f} mi)"); L = ' '.join(f'{a:.6f},{b_:.6f},0' for a, b_ in bez(*x['leg']))
        r.append(f"<Placemark><name>{w} {nm}</name>{vis}<styleUrl>#f{f}</styleUrl><description><![CDATA[{'<br>'.join(d)}]]></description><Point><coordinates>{x['p'][0]},{x['p'][1]},0</coordinates></Point></Placemark>"
                 f"<Placemark><name>{w} sketch, not a trace</name>{vis}<styleUrl>#f{f}</styleUrl><LineString><tessellate>1</tessellate><coordinates>{L}</coordinates></LineString></Placemark>")
        txt.append((f, w, o['name'], lab, x['trips']))
    b.append(f"<Folder><name>{T[f]} ({len(G[f])})</name>{vis}{''.join(r)}</Folder>")
# the track the map draws near the pins
cell = lambda x, y: (int(x * 250), int(y * 330)); near = set()
for n, f, (o, x, sp, tp) in ALL:
    u, v = cell(*x['p']); near |= {(u + i, v + j) for i in range(-5, 6) for j in range(-5, 6)}
tr = {}
for l in V:
    if l.get('water') or l.get('kind') == 'v': continue
    R = l['route']; run = []
    def flush():
        if len(run) > 1: tr.setdefault(l['label'], []).append(' '.join(f'{q[0]:.5f},{q[1]:.5f},0' for q in run))
        run.clear()
    for a, c in zip(R, R[1:]):
        m = max(1, int((c[2] - a[2]) / 300))
        for j in range(m):
            z = [(a[0] + t * (c[0] - a[0]), a[1] + t * (c[1] - a[1]), a[2] + t * (c[2] - a[2])) for t in (j / m, (j + 1) / m)]; h = (z[0][2] + z[1][2]) / 2
            own = next((s['owner'] for s in l.get('segments', []) if s['a'] <= h <= s['b']), l.get('owner'))
            if own == 'none' or cell(*z[0][:2]) not in near: flush(); continue
            if not run: run.append(z[0])
            run.append(z[1])
    flush()
S += '<Style id="tk"><LineStyle><color>ffffff00</color><width>3</width></LineStyle></Style>'
b.append('<Folder><name>Track on the map now, near the pins</name>' + ''.join(f"<Placemark><name>{html.escape(k)}</name><styleUrl>#tk</styleUrl><MultiGeometry>{''.join(f'<LineString><tessellate>1</tessellate><coordinates>{q}</coordinates></LineString>' for q in tr[k])}</MultiGeometry></Placemark>" for k in sorted(tr)) + '</Folder>')
F = G; print('real reversals moved to folder 4:', real)
extra = open(sys.argv[2]).read() if len(sys.argv) > 2 else ''
open(OUT, 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Junctions to trace (Version {VERSION})</name>{S}{extra}{"".join(b)}</Document></kml>')
print({f: len(F[f]) for f in F}); json.dump(txt, open('tools/out/junction_list.json', 'w'))
