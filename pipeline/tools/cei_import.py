"""traces/cei/cei.geojson: the Chicago & Eastern Illinois from Mississippi Rails' KMZ (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/cei/), by number: only the lines with passenger trains. Pana - Hillsboro - East St. Louis is the New York Central's (Big Four) track. Run: python3 -I tools/cei_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; O = []; F = []
def walk(e):
    for c in e:
        t = c.tag.split('}')[-1]
        if t in ('Folder', 'Document'): walk(c)
        elif t == 'Placemark':
            for g in c.iter(K + 'LineString'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
z = zipfile.ZipFile(os.path.join(H, 'traces', 'cei', 'Chicago_Eastern_Illinois.kmz')); walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml')))))
for i in (3, 4, 5, 6, 7, 8, 13, 14, 16, 19, 20, 21, 28, 29, 32, 33, 34, 35, 36, 37):
    n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]; F.append(dict(type='Feature', properties=dict(name=f'{n} #E{i}', own='nyc' if i in (3, 4) else 'cei'), geometry=dict(type='LineString', coordinates=c)))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'cei', 'cei.geojson'), 'w')); print(len(F), 'pieces')
for f in F: print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
