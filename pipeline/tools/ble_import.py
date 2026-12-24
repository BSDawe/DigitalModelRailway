"""The Bessemer & Lake Erie's track (Brendan, 24 Dec 2026): Mississippi Rails KMZ (Tony Howe and David Price), with the Nickel Plate's from Wallace Junction to Cascade, Erie (trackage rights).
The passenger trains' way: Greenville - Shenango - Oakland, the old line by Mercer Junction (in and out of Mercer on its spur) to Pardoe, Grove City, Harrisville, Branchton, Butler, North Bessemer.
Left out: the cut-offs, the Meadville, Conneaut and Hilliards branches (no passenger trains in the May 1948 Guide). Raw files: private repo.
Run: python3 -I tools/ble_import.py BLE.kmz NKP.kmz"""
import json, math, os, sys, zipfile, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def kml(fn):
    t = zipfile.ZipFile(fn).read('doc.kml').decode('utf8', 'replace'); out = []
    for p in re.findall(r'<Placemark.*?</Placemark>', t, re.S):
        n = re.search(r'<name>(.*?)</name>', p); c = re.search(r'<LineString>.*?<coordinates>(.*?)</coordinates>', p, re.S)
        if n and c: out.append((n[1].strip(), [list(map(float, x.split(',')[:2])) for x in c[1].split()]))
    return out
D = lambda a, b: math.hypot((a[0] - b[0]) * .745, a[1] - b[1]) * 111195
B = {}
for n, c in kml(sys.argv[1]): B.setdefault(n, c)
N = [c for n, c in kml(sys.argv[2]) if n == 'Erie PA to PA/OH State Line'][0]
near = lambda q, p: min(range(len(q)), key=lambda i: D(q[i], p))
def cut(q, a, b): i, j = sorted((near(q, a), near(q, b))); return q[i:j + 1]
oak = B['Pardoe to Oakland old alignment']; F = []
def add(n, c, own='ble'): F.append(dict(type='Feature', properties=dict(name=n, own=own), geometry=dict(type='LineString', coordinates=c)))
add('Erie', B['Erie PA abandoned']); add('Cascade - Erie', B['Cascade PA to Erie PA'])
w, c = B['Osgood to Wallace Jct PA'][-1], B['Cascade PA to Erie PA'][0]
k = cut(N, w, c); k = k if D(k[0], w) < D(k[-1], w) else k[::-1]; add('Wallace Junction - Cascade (Nickel Plate)', [w] + k + [c], 'nkp')
add('Osgood - Wallace Junction', B['Osgood to Wallace Jct PA']); add('Greenville - Osgood', B['Greenville PA to Osgood PA']); add('Shenango - Greenville', B['Shenango PA to Greenville PA'])
s = B['Shenango PA to Pardee PA']; add('Shenango - Oakland', s[:near(s, oak[-1]) + 1] + [oak[-1]]); add('Oakland - Mercer Junction - Pardoe', oak); add('Mercer', B['Mercer Jct to Mercer PA'])
add('Pardoe - Harrisville', [oak[0]] + s[near(s, oak[0]) + 1:] + B['Pardee PA to Harrisville PA'][1:])
h = B['Harrisville PA to Hilliards PA']; ct = B['Coaltown Branch']; i = near(h, ct[-1]); print('Branchton: branch end to the line', round(D(h[i], ct[-1])), 'm')
add('Harrisville - Branchton', h[::-1][:len(h) - i] if D(h[-1], B['Pardee PA to Harrisville PA'][-1]) < 50 else h[:i + 1])
b = B['Coalville Jct to Butler PA']; j = near(ct, b[0]); add('Branchton - Coalville Junction', [h[i]] + ct[j:][::-1] + [b[0]]); add('Coalville Junction - Butler', b); add('Butler - North Bessemer', B['Butler PA to East Pittsburgh PA'])
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'shortlines', 'ble.geojson'), 'w'))
for f in F: q = f['geometry']['coordinates']; print(f['properties']['name'], round(sum(D(a, b) for a, b in zip(q, q[1:])) / 1609.344, 2), [round(x, 4) for x in q[0] + q[-1]])
mj = B['Mercer Jct to Mercer PA'][0]; q = oak[:near(oak, mj) + 1][::-1]; t = 0
for a, b in zip(q, q[1:]):
    t += D(a, b) / 1609.344
    if t >= 5.0: print('Pardoe, 5.0 miles from Mercer Junction:', b); break
