"""New York, Susquehanna & Western track from Brendan's Mississippi Rails KMZ (21 Dec 2026; private repo traces/nysw/): the pieces the 1948 trains use, to traces/nysw/nysw.geojson.
The Susquehanna's own line stops by Croxton ('Marion abandoned'), 110 m short of the Erie main line: tied to it here (traces/erie/erie_jersey_city.geojson goes on to Pavonia).
Usage: python3 -I tools/nysw_import.py doc.kml out.geojson"""
import json, sys
from xml.dom import minidom
USE = ('Jersey City to Hawthorne NJ', 'Hawthorne NJ to Butler NJ', 'Paterson NJ abandoned', 'Marion abandoned')
F = []
for pm in minidom.parse(sys.argv[1]).getElementsByTagName('Placemark'):
    n = pm.getElementsByTagName('name')[0].firstChild.data.strip(); c = pm.getElementsByTagName('coordinates')
    if n in USE: F.append(dict(type='Feature', properties=dict(name=n, own='nysw'), geometry=dict(type='LineString', coordinates=[[round(float(v), 7) for v in p.split(',')[:2]] for p in c[0].firstChild.data.split()])))
assert len(F) == len(USE)
end = next(f for f in F if f['properties']['name'] == 'Marion abandoned')['geometry']['coordinates'][0]
F.append(dict(type='Feature', properties=dict(name='tie, Marion - Erie main line (Claude)', own='nysw'), geometry=dict(type='LineString', coordinates=[end, [-74.0644702, 40.7480939]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), New York Susquehanna & Western KMZ', features=F), open(sys.argv[2], 'w'))
