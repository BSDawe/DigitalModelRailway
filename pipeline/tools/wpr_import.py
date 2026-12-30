"""traces/wpr/wpr.geojson: the Atlanta & West Point, the Western Railway of Alabama and the Georgia Railroad from Mississippi Rails' KMZs (Tony Howe and David Price; Brendan's folder and message, 29 Dec 2026; private repo traces/wpr/), and from the Georgia state map the ways into Macon and Augusta over the Central of Georgia and the Southern.
Run: python3 -I tools/wpr_import.py DIR"""
import json, os, re, sys, zipfile
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = []
def lines(fn):
    z = zipfile.ZipFile(os.path.join(sys.argv[1], fn)); t = z.read(next(x for x in z.namelist() if x.endswith('.kml'))).decode('utf8', 'replace'); n = 0
    for m in re.findall(r'<Placemark.*?</Placemark>', t, re.S):
        nm = re.search(r'<name>([^<]*)', m)
        for c in re.findall(r'<coordinates>([^<]*)', m): yield n, (nm[1] if nm else '').strip(), [[round(float(v), 6) for v in x.split(',')[:2]] for x in c.split()]; n += 1
def add(fn, keep, own):
    for n, nm, c in lines(fn):
        if n in keep: F.append(dict(type='Feature', properties=dict(name=f'{nm} #{fn[0]}{n}', own=keep[n] if isinstance(keep, dict) else own), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
add('Atlanta__West_Point.kmz', [0], 'wpr'); add('Western_Ry_of_Alabama.kmz', [0, 1], 'wpr'); add('Georgia.kmz', [0, 1, 4, 5, 8], 'gar')
W = {'Savannah to Macon': 'cofg', 'Macon Wye': 'cofg', 'Macon to Atlanta': 'sou', 'Hamburg': 'sou'}
for n, nm, c in lines('Georgia_State_Map.kmz'):
    o = next((v for k, v in W.items() if nm.startswith(k)), None)
    if o and len(c) > 1:
        ends = (c[0], c[-1]); near = lambda x, y, r: any(abs(p[0] - x) < r and abs(p[1] - y) < r for p in c)
        if near(-83.6254, 32.83, .02) or near(-81.965, 33.4675, .003): F.append(dict(type='Feature', properties=dict(name=f'{nm} #S{n}', own=o), geometry=dict(type='LineString', coordinates=c)))
for f in F:                                                             # of the Central of Georgia and the Southern only what lies in Macon
    if '#S' in f['properties']['name'] and 'Hamburg' not in f['properties']['name']: f['geometry']['coordinates'] = [p for p in f['geometry']['coordinates'] if -83.66 < p[0] < -83.55 and 32.80 < p[1] < 32.87]
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'wpr', 'wpr.geojson'), 'w'))
for f in F: c = f['geometry']['coordinates']; print(f['properties'], len(c), c[0], c[-1])
