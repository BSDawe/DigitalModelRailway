"""traces/nkp/nkp.geojson: the New York, Chicago & St. Louis (Nickel Plate) from Brendan's Mississippi Rails KMZ (24 Dec 2026; private repo traces/nkp/), each piece with its number in the file ('#n'), without the 1921 Sanborn sidings at Erie and
the lines abandoned in the 1930s. Run: python3 -I tools/nkp_import.py KMZ"""
import json, os, re, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            for l in c.iter():
                if q(l) == 'LineString': O.append((next(((x.text or '').strip() for x in c if q(x) == 'name'), ''), [[round(float(a), 6) for a in s.split(',')[:2]] for s in next(x.text for x in l if q(x) == 'coordinates').split()], p[-1]))
walk(ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')), [])
for i, (n, c, f) in enumerate(O):
    if f in ('Erie', '1921 Sanborn Maps') or i in (62, 63): continue
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own='nkp'), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Nickel Plate KMZ', features=F), open(os.path.join(H, 'traces', 'nkp', 'nkp.geojson'), 'w')); print(len(F), 'pieces')
