"""The Detroit, Toledo & Ironton's track Springfield - Jackson, Ohio (Brendan, 24 Dec 2026): Mississippi Rails KMZ (Tony Howe and David Price); the rest of the road had no passenger trains in the Guide's table.
Raw file: private repo. Run: python3 -I tools/dti_import.py DTI.kmz"""
import json, math, os, sys, zipfile, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = lambda a, b: math.hypot((a[0] - b[0]) * .77, a[1] - b[1]) * 111195
t = zipfile.ZipFile(sys.argv[1]).read('doc.kml').decode('utf8', 'replace'); F = []
for p in re.findall(r'<Placemark.*?</Placemark>', t, re.S):
    n = re.search(r'<name>(.*?)</name>', p); c = re.search(r'<LineString>.*?<coordinates>(.*?)</coordinates>', p, re.S)
    if n and c and n[1].strip() in ('Springfield OH to Fayne OH', 'Fayne to Jackson OH'):
        q = [list(map(float, x.split(',')[:2])) for x in c[1].split()]; F.append(dict(type='Feature', properties=dict(name=n[1].strip(), own='dti'), geometry=dict(type='LineString', coordinates=q)))
        print(n[1], round(sum(D(a, b) for a, b in zip(q, q[1:])) / 1609.344, 2), q[0], q[-1])
        for m, s in (('South Charleston', (-83.632941, 39.821363)), ('Greenfield B&O', (-83.389705, 39.346566)), ('Jackson B&O', (-82.632835, 39.050977)), ('Springfield PRR', (-83.809438, 39.921071)), ('Wash CH B&O', (-83.446274, 39.53596))):
            i = min(range(len(q)), key=lambda i: D(q[i], s)); print('  ', m, round(D(q[i], s)), 'm; at', round(sum(D(a, b) for a, b in zip(q[:i], q[1:i + 1])) / 1609.344, 1), 'mi')
F.sort(key=lambda f: f['properties']['name'], reverse=True)
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'shortlines', 'dti.geojson'), 'w'))
