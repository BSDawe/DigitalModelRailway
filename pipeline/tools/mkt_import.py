"""traces/mkt/mkt.geojson: the Missouri-Kansas-Texas, the Kansas City Southern and the Louisiana & Arkansas, from Mississippi Rails' KMZs (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/mkt/), by number in the file: only the lines with passenger trains in May 1948. Run: python3 -I tools/mkt_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    p = os.path.join(H, 'traces', 'mkt', fn); O = []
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
K_ = (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 15, 16, 23, 24, 25, 26, 31, 32, 33, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 55, 60, 72, 73, 74, 75, 76, 77, 78, 79, 80, 81, 82, 83, 84, 85, 87, 90)
add('Missouri_Kansas_Texas.kmz', 'K', {i: 'atsf' if i == 47 else 'tp' if i == 31 else 'mkt'       for i in K_})
add('Kansas_City_Southern.kmz', 'S', {i: 'lna' if i in (0, 1, 21, 22) else 'kcs' for i in (0, 1, 21, 22, 26, 27, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 56)})
add('Louisiana_Arkansas.kmz', 'A', {i: 'lna' for i in (4, 5, 6, 8, 11, 15, 16, 17, 21)})
add('Texas_State_Map.kmz', 'X', {987: 'mp', 988: 'mp', 1058: 'union', 1323: 'nse', 1325: 'nse'})
add('Louisiana_State_Map.kmz', 'L', {35: 'lnw', 36: 'lnw'}); add('Mississippi_State_Map.kmz', 'M', {2103: 'msv', 2104: 'msv'}); add('Oklahoma_State_Map.kmz', 'O', {i: 'kog' for i in (185, 186, 187, 188)})      # 2104: the old main line, before Grenada Lake
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'mkt', 'mkt.geojson'), 'w')); print(len(F), 'pieces')
for f in F:
    if f['properties']['name'].split('#')[-1][0] in 'XLMO': print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
