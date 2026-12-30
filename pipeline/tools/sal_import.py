"""traces/sal/sal.geojson: the Seaboard Air Line with the Macon, Dublin & Savannah, the Savannah & Atlanta and the Fernwood, Columbia & Gulf from Mississippi Rails' KMZs (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/sal/), by number in the file, without the lines without passenger trains in May 1948 (OUT), and from the state maps the short lines (Aberdeen & Rockfish, Cadiz, Smoky Mountain, Tennessee Railroad, Rockdale, Sandow & Southern, Alabama, Tennessee & Northern), the Seaboard's Boca Grande line (Charlotte Harbor & Northern) and other railways' track into cities. Run: python3 -I tools/sal_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    z = zipfile.ZipFile(os.path.join(H, 'traces', 'sal', fn)); O = []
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
OUT = {11, 13, 22, 27, 28, 31, 32, 34, 38, 42, 43, 44, 45, 47, 49, 51, 53, *range(56, 62), 65, 66, 67, 68, *range(70, 77), 86, 88, 89, *range(94, 100), 101, 106, 109, 110, 111, *range(121, 125), 129, 131, 134, 143, 144, 155, 156, 158, 159, 160, 166, 167, 168, 174, 175, 176, 177, 178, 179, 180, 181, 187, 188, 189, 190, 191, 192, 193, 195, 196, 204, 206, 207, 208, *range(210, 214)}
add('Seaboard_Air_Line.kmz', 'S', {i: 'mds' if i in (107, 108) else 'sal' for i in range(214) if i not in OUT})
add('Savannah_and_Atlanta.kmz', 'V', {i: 'sna' for i in (0, 1, 2, 3, 4, 5, 6, 10, 11)}); add('Fernwood_Columbia_and_Gulf.kmz', 'F', {i: 'fcg' for i in range(4)})
add('Florida_State_Map.kmz', 'B', {257: 'sal', 256: 'sal', 261: 'sal', 262: 'sal'}); add('North_Carolina_State_Map.kmz', 'N', {225: 'arf'}); add('Kentucky_State_Map.kmz', 'K', {427: 'cadz'})
add('Tennessee_State_Map.kmz', 'T', {502: 'smk', 383: 'ln', 385: 'ln', 386: 'ln', **{i: 'tnrr' for i in (532, 533, 534, 535, 536, 537, 539, 543)}}); add('Texas_State_Map.kmz', 'X', {1378: 'rss'})
add('Alabama_State_Map.kmz', 'A', {955: 'atn', 956: 'atn', 957: 'atn', 958: 'atn', 960: 'atn'}); add('Mississippi_State_Map.kmz', 'M', {900: 'fcg'})
# M900, Foxworth - Columbia, is the Gulf, Mobile & Ohio's: its owner's colour when that railway is on the map
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'sal', 'sal.geojson'), 'w')); print(len(F), 'pieces')
for f in F:
    if f['properties']['name'].split('#')[-1][0] != 'S': print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
