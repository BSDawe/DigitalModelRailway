"""Atlanta & St. Andrews Bay Railway track and station points (Brendan, 18 Dec 2026): his Atlanta__St_Andrews_Bay_FL.kmz (Mississippi Rails; private repo traces/asab/: Panama
City - Cottondale - (31.014 N), two Panama City area pieces) and his own trace on into Dothan (brendan_dothan_approach.kml). Writes traces/asab/asab.geojson: the pieces, and
station points: Panama City and Dothan at the trace ends, Youngstown, Alford, Cottondale and Campbellton at the U.S. Cities points moved onto the track."""
import csv, json, math, os, re, sys, zipfile
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'traces', 'asab')
def lines(kml):
    out = []
    for m in re.finditer(r'<Placemark>.*?</Placemark>', kml, re.S):
        n = re.search(r'<name>(.*?)</name>', m.group(0)); n = n.group(1).replace('&amp;', '&') if n else ''
        for c in re.findall(r'<coordinates>(.*?)</coordinates>', m.group(0), re.S):
            out.append((n, [[round(float(v), 7) for v in x.split(',')[:2]] for x in c.split()]))
    return out
K = lines(zipfile.ZipFile(os.path.join(SRC, 'Atlanta__St_Andrews_Bay_FL.kmz')).read('doc.kml').decode())
B = lines(open(os.path.join(SRC, 'brendan_dothan_approach.kml')).read())
pieces = [(n, c) for n, c in K] + [('Brendan: Cottondale line on into Dothan', B[0][1])]
allp = [p for _, c in pieces for p in c]
def snap(q):
    kx = math.cos(math.radians(q[1]))
    return min(allp, key=lambda p: ((p[0] - q[0]) * kx) ** 2 + (p[1] - q[1]) ** 2)
city = {r['CITY']: (float(r['LONGITUDE']), float(r['LATITUDE'])) for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))) if r['STATE_CODE'] == 'FL'}
main = dict(pieces)['Panama City to Cottondale']
pts = {'Panama City': main[0], 'Dothan': B[0][1][-1]}
for n in ('Youngstown', 'Alford', 'Cottondale', 'Campbellton'): pts[n] = snap(city[n])
G = dict(type='FeatureCollection', points=pts, features=[dict(type='Feature', properties=dict(name=n), geometry=dict(type='LineString', coordinates=c)) for n, c in pieces])
json.dump(G, open(os.path.join(HERE, 'traces', 'asab', 'asab.geojson'), 'w'))
for n, p in pts.items(): print(n, p, '(town point %s)' % (city.get(n),) if n in city else '')
