"""traces/nw/nw.geojson: the Norfolk & Western from Brendan's Mississippi Rails KMZ (24 Dec 2026; private repo traces/nw/), each piece with its number in the file ('#n'), without the pieces abandoned before 1948; 'yard': a piece without a
name of its own and not described as a main track (nw_track.py keeps the trains off them where there is another way).
Run: python3 -I tools/nw_import.py traces/nw/Norfolk_Western_RR.kmz"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []
LATER = {168, 148, 193, 194, 197, 45, 214, 218}          # the Justice line (1967-74), the Gilbert Branch, power plants, mines opened later
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split()]
                if len(co) > 1: O.append((g('name'), co, g('description'), p[-1]))
walk(ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')), [])
for i, (n, c, d, f) in enumerate(O):
    y = re.findall(r'aband\w*[^;\n]*?(1[89]\d\d)', d + ' ' + n)
    if '-v' in sys.argv: print(i, f, '|', n, '|', d[:150].replace('\n', ' '))
    if y and int(y[0]) < 1948 and i != 196 or re.search('siding|structure', f, re.I): print('left out:', i, n, y[:1], f); continue
    if i in LATER: print('left out, built after 1948 or not N.&W.:', i, n); continue
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own='nw', **({'yard': 1} if re.search(r'Untitled Path|spur|wye|existing|old main|new route', n, re.I) else {})), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
import math
D = lambda a, b: math.hypot((a[0] - b[0]) * .79, a[1] - b[1])
for f in list(F):                                                 # the Elkhorn Tunnel was replaced in June 1950: the new line's part of the main line apart, so that the costs in nw_track.py keep the 1948 trains on the old one (piece 123)
    if f['properties']['name'].endswith('#82'):
        c = f['geometry']['coordinates']; o = O[123][1]; i, j = sorted(min(range(len(c)), key=lambda k: D(c[k], p)) for p in (o[0], o[-1]))
        F.remove(f)
        for n, r in ((f['properties']['name'], c[:i + 1]), ('Elkhorn Tunnel of 1950 #82t', c[i:j + 1]), (f['properties']['name'], c[j:])): F.append(dict(type='Feature', properties=dict(name=n, own='nw'), geometry=dict(type='LineString', coordinates=r)))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Norfolk & Western KMZ', features=F), open(os.path.join(H, 'traces', 'nw', 'nw.geojson'), 'w'))
print(len(F), 'pieces')
