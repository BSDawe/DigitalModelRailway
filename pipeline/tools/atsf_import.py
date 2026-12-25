"""traces/atsf/atsf.geojson: the Santa Fe system from Brendan's Mississippi Rails KMZ (24 Dec 2026; private repo traces/atsf/), each piece with its number in the file ('#n'), without the sidings folders, the pieces gone before 1948 and those built
later. The main line's later alignments (Williams - Crookton, 1960; Boron - Sanborn, 1953) are cut out as pieces of their own, '#320t' and '#161t', which atsf_track.py keeps the trains off: they take the 1948 line through Ash Fork ('#354', '#355') and
'#177'. Run: python3 -I tools/atsf_import.py traces/atsf/Atchison_Topeka__Santa_Fe.kmz [-v]"""
import json, math, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []
GONE = {49, 117, 132, 133, 136, 138, 140, 142, 147, 170, 171, 172, 308, 309, 310, 311, 312, 313, 314, 372, 374, 396, 399, 400, 413, 420, 421, 439}       # abandoned or moved before 1948 (396 = 419)
LATER = {51, 71, 72, 73, 74, 75, 76, 77, 78, 103, 291, 323, 324, 325, 326, 327, 359, 417, 433, 437, 438, 440, 441}       # built after 1948, or a plant's or mine's
D = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians(a[1])), a[1] - b[1])
def put(R, p):
    """the line with the point of it nearest p made a vertex: (line, its index)"""
    best = (9e9, 0, None); k = math.cos(math.radians(p[1]))
    for i, (a, b) in enumerate(zip(R, R[1:])):
        x, y = (b[0] - a[0]) * k, b[1] - a[1]; m = x * x + y * y; t = max(0, min(1, ((p[0] - a[0]) * k * x + (p[1] - a[1]) * y) / m)) if m else 0
        q = [round(a[0] + t * (b[0] - a[0]), 6), round(a[1] + t * (b[1] - a[1]), 6)]; d = D(q, p)
        if d < best[0]: best = (d, i, q)
    return R[:best[1] + 1] + [best[2]] + R[best[1] + 1:]
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split()]
                if len(co) > 1: O.append((g('name'), co, g('description'), '/'.join(p[1:])))
walk(ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')), [])
def add(n, c, tag, **k): F.append(dict(type='Feature', properties=dict(name=f'{n} #{tag}', own='atsf', **k), geometry=dict(type='LineString', coordinates=[p for j, p in enumerate(c) if not j or p != c[j - 1]])))
for i, (n, c, d, f) in enumerate(O):
    if 'Sidings & Spurs' in f or i in GONE or i in LATER:
        if '-v' in sys.argv and 'Sidings' not in f: print('left out:', i, n)
        continue
    y = dict(yard=1) if re.search(r'Untitled Path|spur|mine|quarry', n, re.I) and i not in (11,) else {}
    if i in (320, 161):                                                 # the later line apart: between the ends of the old one
        o = O[354][1] if i == 320 else O[177][1]; c = put(put(c, o[0]), o[-1]); a, b = sorted(min(range(len(c)), key=lambda k: D(c[k], p)) for p in (o[0], o[-1])); print(i, n, 'later line', round(sum(D(x, z) for x, z in zip(c[a:b], c[a + 1:b + 1])) * 69.09, 1), 'mi', c[a], c[b], [round(D(c[k], p) * 111195) for k, p in ((a, o[0]), (a, o[-1]), (b, o[0]), (b, o[-1]))])
        add(n, c[:a + 1], i); add('Later line', c[a:b + 1], f'{i}t'); add(n, c[b:], f'{i}b')
    elif i == 182:                                                      # Ash Fork - Drake - near Abra is the 1948 line (Drake 21.0 miles, printed 21.3; Prescott 56.6, printed 57.1); on to Skull Valley it is the cut-off of 1962
        c = put(c, (-112.460622, 34.89185)); a = min(range(len(c)), key=lambda k: D(c[k], (-112.460622, 34.89185))); add('Later line', c[:a + 1], '182t'); add(n, c[a:], 182)
    elif i == 181:                                                      # the first line west of Drake: gone before 1948
        A = (-112.489452, 35.180387); B = (-112.460622, 34.89185); c = put(put(c, A), B); a, b = sorted(min(range(len(c)), key=lambda k: D(c[k], p)) for p in (A, B)); add(n, c[:a + 1], i); add('First line', c[a:b + 1], '181t'); add(n, c[b:], '181b')
    else: add(n, c, i, **y)
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Atchison Topeka & Santa Fe KMZ', features=F), open(os.path.join(H, 'traces', 'atsf', 'atsf.geojson'), 'w'))
print(len(F), 'pieces')
