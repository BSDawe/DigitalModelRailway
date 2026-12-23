"""traces/rdg/rdg.geojson: the Reading's lines from Brendan's Mississippi Rails KMZ (private repo traces/prsl/Reading.kmz): the main folder (each piece with its number in the file, '#n'), without the pieces abandoned
before 1948, and the track into Reading Terminal from the sidings folder (Brendan, 23 Dec 2026). The Atlantic City Railroad folder is tools/prsl_import.py's. Run: python3 -I tools/rdg_import.py <doc.kml>"""
import json, os, re, sys, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []; RT = 308
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split()]
                if len(co) > 1: O.append(('/'.join(p[1:]), g('name'), co, g('description')))
walk(ET.parse(sys.argv[1]).getroot(), [])
for i, (f, n, c, d) in enumerate(O):
    if f != 'Reading' and i != RT: continue
    y = re.findall(r'aband\w*[^;\n]*?(1[89]\d\d)', d + ' ' + n)
    if y and int(y[0]) < 1948: continue
    c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]
    F.append(dict(type='Feature', properties=dict(name=('Reading Terminal approach' if i == RT else n) + f' #{i}', own='rdg'), geometry=dict(type='LineString', coordinates=c)))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Reading KMZ', features=F), open(os.path.join(H, 'traces', 'rdg', 'rdg.geojson'), 'w')); print(len(F), 'pieces')
