"""traces/gmo/gmo.geojson: the Gulf, Mobile & Ohio (with the Alton, the Gulf, Mobile & Northern, the Mobile & Ohio and the New Orleans Great Northern) from Mississippi Rails' KMZ (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/gmo/), the lines with passenger trains in May 1948, by number in the file; the Chicago & Illinois Midland from the Illinois state map. Run: python3 -I tools/gmo_import.py"""
import json, os, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    z = zipfile.ZipFile(os.path.join(H, 'traces', 'gmo', fn)); O = []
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
add('Gulf_Mobile_and_Ohio.kmz', 'G', {**{i: 'gmo' for i in (0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 13, 16, 17, 18, 20, 21, 22, 97, 98, 99, 100, 101, 102, 103, 109, 111, 385, 386, 389, 392, 393, 394, 396)}, 23: 'sou'})
IL = lines('Illinois_State_Map.kmz'); add('Illinois_State_Map.kmz', 'I', {next(i for i, (n, c) in enumerate(IL) if n == k): 'cim' for k in ('Springfield IL to Havana', 'Havana IL to Pekin IL')} | {7895: 'union', 7896: 'union'})
# the Burlington St. Louis - Old Monroe - Francis (the Mexico Cut-off), from the pieces of traces/cbq/
for f in json.load(open(os.path.join(H, 'traces', 'cbq', 'cbq.geojson')))['features']:
    if f['properties']['name'].split('#')[-1] in ('297', '298', '301'): F.append(dict(type='Feature', properties=dict(name=f['properties']['name'].replace('#', '#Q'), own='cbq'), geometry=f['geometry']))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'gmo', 'gmo.geojson'), 'w')); print(len(F), 'pieces')
if '-v' in sys.argv:
    for f in F: print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
