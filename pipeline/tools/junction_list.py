#!/usr/bin/env python3
"""The junctions where a curve is probably missing, as a KML for Google Earth, for Brendan to trace (24 December 2026: "a list of junctions with likely missing diverging tracks that I can fill in"). Run after tools/track_review/run.sh:
python3 tools/junction_list.py OUT.kml. Folders by how sure it is: 1 trains go round the corner without a stop; 2 run in to a station and back though the printed miles leave no room for it; 3 a stop at the corner, so the train may really have
backed; 4 miles that do agree with the run in and back (probably real; to look at only). Each pin has the two arms that a train joins, drawn in red."""
import json, sys, math, html
J = json.load(open('tools/out/junc.json')); KY = 111195.0
OUT = sys.argv[1]; SKIP = ('Ipala', 'Zacatecoluca', 'Mulgrave switchback'); F = {1: [], 2: [], 3: [], 4: []}; seen = {}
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
b = []; n = 0; txt = []
for f in F:
    F[f].sort(key=lambda q: -q[1]['trips']); r = []
    for o, x, spur, tip in F[f]:
        n += 1; w = f"J{n:03d}"; nums = ', '.join(dict.fromkeys(str(z) for z in x['nums'])); lab = ' / '.join(x['labels'])
        d = [lab, f"Joins the arms toward {x['dirs'][0]} and {x['dirs'][1]}", f"{x['trips']} trains in the week's tables: {nums[:90]}"]
        if spur: d.append(f"Now runs {x['L']} m to {tip or 'a stub'} and back; " + {'W': 'printed miles fit better without it', 'U': 'printed miles do not settle it', 'R': 'printed miles agree with it', 'S': 'too short for the miles to settle'}.get(x['cat'], ''))
        if x['calls']: d.append(f"{x['calls']} of them stop within 450 m" + (f" ({x['st']})" if x.get('st') else ''))
        if x['file']: d.append('Some other track is on file inside the corner')
        if x.get('near'): d.append('Another line on the map has a curve here')
        L = ' '.join(f'{p[0]},{p[1]},0' for p in x['leg'])
        r.append(f"<Placemark><name>{w} {html.escape(o['name'] if o['off'] < 700 else f"near {o['name']} ({o['off'] / 1609.344:.1f} mi)")}</name><styleUrl>#f{f}</styleUrl><description><![CDATA[{'<br>'.join(d)}]]></description><MultiGeometry><Point><coordinates>{x['p'][0]},{x['p'][1]},0</coordinates></Point><LineString><tessellate>1</tessellate><coordinates>{L}</coordinates></LineString></MultiGeometry></Placemark>")
        txt.append((f, w, o['name'], lab, x['trips']))
    b.append(f"<Folder><name>{T[f]} ({len(r)})</name><visibility>{int(f < 4)}</visibility>{''.join(r)}</Folder>")
extra = open(sys.argv[2]).read() if len(sys.argv) > 2 else ''
open(OUT, 'w').write(f'<?xml version="1.0" encoding="UTF-8"?><kml xmlns="http://www.opengis.net/kml/2.2"><Document><name>Junctions to trace (Version 508)</name>{S}{extra}{"".join(b)}</Document></kml>')
print({f: len(F[f]) for f in F}); json.dump(txt, open('tools/out/junction_list.json', 'w'))
