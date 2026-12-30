"""traces/cga/cga.geojson: the Central of Georgia with its short lines, the Georgia & Florida and the Columbus & Greenville, from Mississippi Rails' KMZs and state maps (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/cga/), by number in the file: only the lines with passenger trains in May 1948. Run: python3 -I tools/cga_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    z = zipfile.ZipFile(os.path.join(H, 'traces', 'cga', fn)); O = []
    def walk(e):
        for c in e:
            t = c.tag.split('}')[-1]
            if t in ('Folder', 'Document'): walk(c)
            elif t == 'Placemark':
                for g in c.iter(K + 'LineString'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
    walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml'))))); return O
def add(fn, tag, keep):
    O = lines(fn)
    for i, own in keep.items():
        n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]; F.append(dict(type='Feature', properties=dict(name=f'{n} #{tag}{i}', own=own), geometry=dict(type='LineString', coordinates=c)))
add('Central_of_Georgia_ga.kmz', 'C', {i: 'cofg' for i in (0, 1, 2, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 18, 19, 23, 24, 25, 27, 28, 29, 30)})
add('Central_of_Georgia.kmz', 'D', {i: 'wpr' if i == 33 else 'cofg' for i in (3, 13, 14, 18, 19, 20, 21, 23, 24, 25, 32, 33, 35, 36)})
add('Georgia_State_Map.kmz', 'G', {**{i: 'gaf' for i in (239, 240, 241, 242, 243, 244, 245, 246, 247, 248, 249, 250, 253, 255, 256, 257, 258, 259, 260, 261, 262, 264, 265, 267, 268, 105, 270)}, 353: 'sylc', 298: 'lwad', 370: 'wads', 380: 'wrt', 381: 'wrt', 382: 'wrt'})
add('Florida_State_Map.kmz', 'F', {279: 'gaf'}); add('Columbus_and_Greenville.kmz', 'M', {i: 'cgr' for i in (0, 1, 2, 3, 13, 15)})
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'cga', 'cga.geojson'), 'w')); print(len(F), 'pieces')
for f in F:
    if f['properties']['name'].split('#')[-1][0] in 'M': print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
