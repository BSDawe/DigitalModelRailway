"""traces/tp/tp.geojson: the Texas & Pacific, the Angelina & Neches River, the Warren & Ouachita Valley, the Manitou & Pike's Peak, the Ferdinand and the Louisville, New Albany & Corydon, from Mississippi Rails' KMZs (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/tp/), by number. Run: python3 -I tools/tp_import.py"""
import json, math, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    p = os.path.join(H, 'traces', 'tp', fn); O = []
    def walk(e):
        for c in e:
            t = c.tag.split('}')[-1]
            if t in ('Folder', 'Document'): walk(c)
            elif t == 'Placemark':
                for g in c.iter(K + 'LineString'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
    if fn.endswith('.kml'): walk(ET.parse(p).getroot()); return O
    z = zipfile.ZipFile(p); walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml'))))); return O
def add(fn, tag, keep, name=None):
    O = lines(fn)
    for i, own in keep.items():
        n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]; F.append(dict(type='Feature', properties=dict(name=f'{name or n} #{tag}{i}', own=own), geometry=dict(type='LineString', coordinates=c)))
add('Texas_Pacific.kmz', 'T', {**{i: 'tp' for i in (0, 1, 14, 15, 16, 19, 24, 26, 27, 28, 29, 30, 31)}, **{i: 'union' for i in (40, 54, 41)}})
# Dallas: the trains use the Union Terminal, not the old line in Pacific Avenue; they came round by the Southern Pacific's line on the east side (14.9 miles printed Dallas - Mesquite, 12.3 by Pacific Avenue)
f = next(x for x in F if x['properties']['name'].endswith('#T24')); c = f['geometry']['coordinates']; n = lambda q: min(range(len(c)), key=lambda k: math.dist(c[k], q)); a, b = n((-96.8137, 32.7792)), n((-96.7369, 32.7793))
F.append(dict(type='Feature', properties=dict(name=f['properties']['name'] + 'b', own='tp'), geometry=dict(type='LineString', coordinates=c[b:]))); f['geometry']['coordinates'] = c[:a + 1]
add('Texas_State_Map.kmz', 'X', {701: 'union', 1172: 'sp', 1148: 'sp', **{i: 'anr' for i in (1245, 1246, 1247, 1248, 1249, 1250, 1251)}})
add('Louisiana_State_Map.kmz', 'L', {326: 'union', 325: 'union'}); f = F[-1]; c = f['geometry']['coordinates']; f['geometry']['coordinates'] = c[:n((-90.0628, 29.9326)) + 1]
add('Colorado_State_Map.kmz', 'C', {421: 'mpp'}); add('Arkansas_State_Map_with_Logging.kml', 'R', {250: 'wov'}, "Warren & Ouachita Valley"); add('Indiana_State_Map.kmz', 'I', {428: 'fer', 436: 'lnac'})
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'tp', 'tp.geojson'), 'w')); print(len(F), 'pieces')
for f in F: print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
