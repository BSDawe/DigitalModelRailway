"""New York, Ontario & Western track from Brendan's Mississippi Rails KMZ (22 Dec 2026; private repo traces/nyow/): the pieces the 1948 passenger trains use, to traces/nyow/nyow.geojson.
The West Shore Weehawken - Cornwall is the New York Central's own trace (nyow_build). Usage: python3 -I tools/nyow_import.py doc.kml out.geojson"""
import json, sys
from xml.dom import minidom
USE = ('Middletown NY to Cornwell NY', 'Middletown NY to Four Story Jct', 'Four Story Jct NY to Fulton NY', 'Walton NY to Delhi NY')
F = []
for pm in minidom.parse(sys.argv[1]).getElementsByTagName('Placemark'):
    nm = pm.getElementsByTagName('name')
    if not nm or not nm[0].firstChild: continue
    n = nm[0].firstChild.data.strip(); c = pm.getElementsByTagName('coordinates')
    if n in USE:
        p = [[round(float(v), 7) for v in q.split(',')[:2]] for q in c[0].firstChild.data.split()]
        if n.startswith('Four Story'):                          # to Walton and a little beyond: north of there the line had freight trains only
            k = min(range(len(p)), key=lambda i: (p[i][0] + 75.1391) ** 2 + (p[i][1] - 42.1696) ** 2); p = p[:k + 3]
        F.append(dict(type='Feature', properties=dict(name=n, own='nyow'), geometry=dict(type='LineString', coordinates=p)))
assert len(F) == len(USE), [f['properties']['name'] for f in F]
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), New York Ontario & Western KMZ', features=F), open(sys.argv[2], 'w'))
