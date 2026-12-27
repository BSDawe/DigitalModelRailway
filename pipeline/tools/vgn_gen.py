"""The Virginian (Official Guide, May 1948; Brendan's image and Mississippi Rails KMZ, 26 Dec 2026): writes timetables_shortlines/vgn_t001.csv (Norfolk - Roanoke), vgn_t002.csv (Roanoke - Charleston) and, given the doc.kml,
traces/shortlines/vgn.geojson. The column "3-103" / "104-4" is two trains, the number changing at D. B. Tower, where they pass on to the New York Central (Claude: the table does not say where).   python3 tools/vgn_gen.py [VGN.kml]"""
import json, math, os, sys
import xml.etree.ElementTree as ET
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
E1 = '''0 +Norfolk (Terminal Station)|8.00a|4.00p
4.5 Carolina|f8.16a|f3.44p
21.1 Magnolia|f8.44a|f3.16p
23.5 +Suffolk|8.49a|3.11p
27.8 Kenyon|f8.56a|f3.05p
33.8 Boaz|f9.04a|f2.56p
37.2 Colosse|f9.10a|f2.50p
39.0 Walters|9.14a|2.46p
41.4 Burdette|9.20a|2.42p
46.4 Sedley|9.28a|2.33p
54.3 Sebrell|9.41a|2.15p
61.5 Joyner|9.54a|2.02p
66.7 +Gray|10.04a|1.52p
73.7 +Jarratt|10.15a|1.41p
80.7 Purdy|10.30a|1.30p
87.0 Adsit|10.42a|1.21p
92.0 Dolphin|10.51a|1.12p
97.9 +Alberta|11.01a|1.00p
106.5 Dundas|11.17a|12.45p
113.4 Kenbridge|11.30a|12.33p
119.7 +Victoria|11.55a|12.20p
131.5 +Meherrin|12.13p|11.52a
133.6 Virso|f12.16p|f11.48a
136.9 Briery|f12.22p|f11.40a
143.4 Abilene|12.35p|11.28a
150.8 Cullen|12.48p|11.11a
157.3 Phenix|12.59p|10.59a
162.8 Aspen|1.08p|10.48a
167.3 Patrick Henry|f1.16p|f10.39a
170.3 +Brookneal|1.22p|10.33a
180.7 Long Island|1.42p|10.11a
182.6 Seneca|1.50p|10.07a
189.2 Taber|f2.02p|f9.52a
195.0 Mansion|f2.13p|f9.42a
199.2 +Altavista|2.21p|9.36a
205.2 Leesville|2.36p|9.22a
211.6 Huddleston|2.50p|9.10a
217.7 Stone Mountain|3.04p|8.56a
221.4 Moneta|3.14p|8.46a
224.3 Meador|f3.20p|f8.40a
228.1 Goodview|3.27p|8.33a
231.4 Stewartsville|f3.34p|f8.27a
233.9 Hardy|3.38p|8.21a
238.4 Niagara|f3.48p|f8.11a
243.1 +Roanoke|4.00p|8.00a'''
W = '''243.1 +Roanoke|7.30a|4.35p
250.9 Salem|7.43a|4.20p
262.0 Lafayette|f8.03a|f3.59p
266.3 Ironto|f8.11a|f3.51p
272.4 Ellett|f8.21a|f3.41p
278.3 +Merrimac|f8.32a|f3.29p
284.2 Pepper|8.44a|3.17p
287.7 Whitethorne|8.52a|3.08p
296.0 Goodwin's Ferry|f9.10a|f2.51p
298.2 Eggleston|f9.14a|f2.47p
303.4 Pembroke|f9.24a|f2.37p
309.2 +Norcross|f9.34a|f2.26p
315.0 Celco|f9.43a|f2.16p
317.4 Narrows|9.50a|2.09p
320.8 Rich Creek|9.58a|2.01p
327.8 Kellysville|f10.12a|f1.44p
329.8 Oakvale|f10.17a|f1.40p
340.2 +Princeton|10.53a|1.18p
345.1 Kegley|f11.03a|f1.03p
356.2 +Matoaka|11.30a|12.38p
361.3 Algonquin|11.42a|12.27p
367.8 Herndon|11.58a|12.10p
371.1 Bud|~f12.08p|f11.58a
372.0 Alpoca|12.11p|11.56a
374.7 +Elmore|12.21p|11.48a
376.7 +Mullens|12.36p|11.40a
381.7 +Maben|12.52p|11.15a
385.6 Hotchkiss|f1.00p|f11.07a
387.9 Slab Fork|1.06p|11.02a
392.3 Lester|1.16p|10.52a
394.6 Surveyor|1.22p|10.46a
398.6 Eccles|1.34p|10.37a
400.6 Harper|1.40p|10.32a
406.2 Cirtsville|f1.52p|f10.18a
409.1 +Pax|1.59p|10.12a
410.0 Long Branch|f2.01p|10.10a
411.6 Lively|f2.05p|f10.07a
414.9 Dothan|f2.13p|f10.00a
417.7 +Oak Hill Junction|f2.21p|9.52a
421.2 Wriston|f2.29p|f9.42a
426.8 Page|2.46p|9.28a
430.3 +Beards Junction|f2.59p|f9.14a
434.6 +West Deepwater|3.14p|9.03a
435.0 D. B. Tower|3.20p|9.00a
435.3 Alloy|f3.22p|f8.56a
436.6 Boomer|f3.24p|f8.54a
438.2 Longacre|f3.27p|f8.50a
439.0 Smithers|f3.29p|f8.47a
439.8 Cannelton|f3.31p|f8.45a
442.8 London|f3.38p|f8.37a
447.0 Glasgow|f3.45p|f8.31a
447.8 Cedar Grove|f3.47p|f8.28a
452.3 Dickinson|f3.57p|f8.18a
454.1 Witcher|f4.00p|f8.15a
455.5 Belle|f4.02p|f8.13a
458.8 Levi|f4.05p|f8.10a
460.4 Malden|f4.07p|f8.08a
466.1 +Charleston (N.Y.C. Station)|4.25p|7.55a'''
H = """# The Virginian Railway, %s (Official Guide, May 1948, table dated %s; Brendan's image, 26 Dec 2026). Eastern time. Daily (*). f flag stop%s
"""
def cell(v, i, n, up): return ('ar ' if (i == 0) == up and i in (0, n - 1) else 'lv ' if i in (0, n - 1) else '') + v
def split(t): r = [l.split('|') for l in t.split('\n')]; return [(float(x[0].split(' ', 1)[0]), x[0].split(' ', 1)[1], x[1], x[2]) for x in r]
def out(fn, head, trains, rows):                                       # trains: (column, number, up, note, first row, last row)
    with open(os.path.join(B, 'timetables_shortlines', fn), 'w') as f:
        f.write(head)
        for c, n, up, note, *_ in trains: f.write(f'#train col={c} num={n} dir={"up" if up else "down"} days="daily" kind=passenger note="Virginian No. {n}, daily (Official Guide, May 1948; Eastern time).{note}"\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(t[0] for t in trains) + '\n')
        for i, (mi, nm, dn, upv) in enumerate(rows):
            st = ('W. Va.', 'WV') if mi > 325 else ('Va.', 'VA')
            f.write(f'{mi:g},"{nm.lstrip("+")}, {st[0]}",{int(nm[0] == "+")},{st[1]},E,' + ','.join(cell(upv if t[2] else dn, i - t[4], t[5] - t[4] + 1, t[2]) if t[4] <= i <= t[5] else '' for t in trains) + '\n')
a, b = split(E1), split(W); n = len(b) - 1; db = next(i for i, r in enumerate(b) if r[1] == 'D. B. Tower')
out('vgn_t001.csv', H % ('Norfolk (Main Street Station, the Terminal Station) - Roanoke', 'May 4, 1945', '.'), [('No3', 3, False, '', 0, len(a) - 1), ('No4', 4, True, '', 0, len(a) - 1)], a)
G = ' East of D. B. Tower No. %d, west of it over the New York Central No. %d (one column, %s).'
out('vgn_t002.csv', H % ('Roanoke - Charleston, W. Va.', 'August 5, 1945', '; g (D. B. Tower - Charleston, New York Central track): stops for passengers from, to or by points on the Virginian, entered as f.\n# The columns are headed 3-103 and 104-4: cut at D. B. Tower (Claude). Cannelton is printed with (Montgomery), Pembroke with (Mountain Lake), Celco with (North Pearisburg). Bud, No. 3: "f1200 Noon" printed, 3.3 miles two minutes after Herndon and 0.9 miles eleven minutes before Alpoca: 12.08 p.m. estimated.\n# Connections at Charleston: N.Y.C. for Columbus 4.45 p.m.'),
    [('No3', 3, False, G % (3, 103, '3-103'), 0, db), ('No103', 103, False, G % (3, 103, '3-103'), db, n), ('No104', 104, True, G % (4, 104, '104-4'), db, n), ('No4', 4, True, G % (4, 104, '104-4'), 0, db)], b)
if len(sys.argv) > 1:
    P = {}
    for e in ET.parse(sys.argv[1]).getroot().iter():
        if e.tag.endswith('}Placemark'):
            ns = e.tag.split('}')[0] + '}'
            for q in e.iter(ns + 'coordinates'): P[(e.findtext(ns + 'name') or '').strip()] = [[round(float(x), 6) for x in p.split(',')[:2]] for p in q.text.split()]
    d = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1]) * 111195
    F = [(k, P[k], None, 0) for k in ('Bowers to Sewells Point VA', 'Abilene VA to Bowers VA', 'Whitethorne VA to Abilene VA', 'WV/VA State Line to Whitethorne VA', 'Kellysville WV to WV/VA State Line', 'Kellysville WV to Robson WV')]
    D = P['Deepwater WV to Robson WV']; V = P['Vaco Jct to DB Tower']; k = min(range(len(D)), key=lambda i: d(D[i], V[0])); F += [('Vaco Jct to Robson', D[k:], None, 0)]
    N = {f['properties'].get('name'): f['geometry']['coordinates'] for f in json.load(open(os.path.join(B, 'traces', 'nyc', 'nyc_mw.geojson')))['features']}
    G = N['Gauley Bridge WV to Malden WV']; k = min(range(len(G)), key=lambda i: d(G[i], V[-1])); k += d(G[k], V[-2]) < d(V[-1], V[-2])
    F += [('Vaco Jct to DB Tower', [D[min(range(len(D)), key=lambda i: d(D[i], V[0]))]] + V[1:] + [G[k]], None, 0), ('D. B. Tower to Malden (New York Central)', G[k:], 'nyc', 0), ('Malden to Charleston (New York Central)', N['Charleston WV to Malden WV'], 'nyc', 0)]
    S = P['Bowers to Sewells Point VA']; J = min(range(len(S)), key=lambda i: d(S[i], (-76.243039, 36.8436))); F[0] = ('Bowers to the Norfolk Southern at Norfolk', S[:J + 1], None, 0)
    Q = json.load(open(os.path.join(B, 'traces', 'ns', 'norfolk_brendan.geojson')))
    C, A, W, M = (Q['features'][i]['geometry']['coordinates'] for i in (1, 2, 3, 4)); Q = Q['features'][0]['geometry']['coordinates'][:14]      # to the Terminal Station over the Norfolk Southern, trackage rights (Brendan, 26 Dec 2026)
    F += [('Norfolk Southern', Q, 'nsr', 0), ('Curve, the Virginian to the Norfolk Southern (Brendan)', [Q[-1]] + C[::-1] + [S[J]], None, 0),
          ('Terminal Station, on the N. & W. (Brendan)', [[-76.2819, 36.8431]] + W[:5] + [A[-1]], 'nw', 0), ('Norfolk Southern to the station track (Brendan)', A, 'nsr', 0), ('Norfolk Southern, between the two pieces (Brendan)', [Q[0]] + M[1:-1] + [A[0]], 'nsr', 0)]
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'name': n, **({'own': 'est:' + (o or 'vgn') if e else o} if o or e else {})}, 'geometry': {'type': 'LineString', 'coordinates': c}} for n, c, o, e in F]}, open(os.path.join(B, 'traces', 'shortlines', 'vgn.geojson'), 'w'))
