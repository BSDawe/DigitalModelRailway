"""traces/erie/erie.geojson: the Erie Railroad from Brendan's Mississippi Rails KMZ (24 Dec 2026; private repo traces/erie/), each piece with its number in the file ('#n'), without the pieces abandoned before 1948; 'yard': a piece without a
name of its own and not described as a main track (erie_track.py keeps the trains off them where there is another way).
Run: python3 -I tools/erie_import.py traces/erie/Erie_RR.kmz"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []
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
    if y and int(y[0]) < 1948 or re.search('siding|structure', f, re.I): print('left out:', i, n, y[:1], f); continue
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own='erie', **({'yard': 1} if re.match(r'(Erie RR|Untitled Path|Erie Turntable|Trk )', n) and not re.search(r'\bmain\b', d, re.I) else {})), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Erie Railroad KMZ', features=F), open(os.path.join(H, 'traces', 'erie', 'erie.geojson'), 'w'))
print(len(F), 'pieces')
