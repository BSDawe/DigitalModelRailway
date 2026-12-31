"""traces/slr/cgw.geojson: the Chicago Great Western and Minneapolis & St. Louis, from Mississippi Rails' maps (Tony Howe and David Price; Brendan's folder, 31 Dec 2026); raw files in the private repo. Run: python3 -I tools/cgw_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    p = os.path.join(H, 'traces', 'cgw', fn); O = []
    def walk(e):
        for c in e:
            t = c.tag.split('}')[-1]
            if t in ('Folder', 'Document'): walk(c)
            elif t == 'Placemark':
                for g in c.iter(K + 'LineString'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
    if fn.endswith('.kml'): walk(ET.parse(p).getroot()); return O
    z = zipfile.ZipFile(p); walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml'))))); return O
def add(fn, tag, keep):
    O = lines(fn)
    for i, own in keep.items():
        n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]; F.append(dict(type='Feature', properties=dict(name=f'{n} #{tag}{i}', own=own), geometry=dict(type='LineString', coordinates=c)))
add('Chicago_Great_Western.kmz', 'C', {i: 'cgw' for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 11, 12, 13, 16, 17, 18, 19, 22, 23, 24, 25, 26, 27, 29, 31, 33, 34, 35, 36)})
add('Minneapolis__St_Louis.kmz', 'M', {i: 'mstl' for i in (0, 7, 8, 9, 10, 11, 12, 13, 16, 17, 18, 19, 20, 21, 24, 25, 26, 29, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 46, 47, 48, 49, 50, 53, 54, 55, 56)})
add('Kansas_State_Map.kmz', 'K', {283: 'union'}); add('Missouri_State_Map.kmz', 'Y', {68: 'rock'}); add('Iowa_State_Map.kmz', 'I', {344: 'union', 348: 'union'})
for f in F:                                        # north of Mason City over the Rock Island
    if f['properties']['name'].endswith('#M21'): c = f['geometry']['coordinates']; c = c if c[0][1] < c[-1][1] else c[::-1]; f['geometry']['coordinates'] = [p for p in c if p[1] < 43.2172]
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'cgw', 'cgw.geojson'), 'w')); print(len(F), 'pieces')
for f in F: print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
