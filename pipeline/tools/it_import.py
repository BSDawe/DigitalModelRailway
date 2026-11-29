"""Illinois Terminal (Brendan, 29 Nov 2026) -> traces/it/it_kml.geojson (read by it_lines.py).
Source (private repo): traces/msrails/Illinois_Traction.kml (Mississippi Rails, Illinois electric railways). Kept: the "Illinois Terminal" folder, the "Alton, Granite, and
St. Louis Traction Co." folder (the St. Louis - Alton line via Granite City) and the city systems the IT reached its terminals over ("Urbana & Champaign Railway, Gas &
Electric Co.", "Danville Street Railway & Light Co.", "Peoria Railway Co.", "Springfield Consolidated Railway", "Bloomington & Normal Railway Electric & Heating Co.",
"Decatur Railway & Light Co."). Lines as track pieces (own 'it'); polygons (depots, stations) as points at their centroids (kind 'station').
Usage: python3 tools/it_import.py <Illinois_Traction.kml>"""
import json, os, sys
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
KEEP = ['Illinois Terminal', 'Alton, Granite, and St. Louis Traction Co.', 'Urbana & Champaign Railway, Gas & Electric Co.', 'Danville Street Railway & Light Co.',
        'Peoria Railway Co.', 'Springfield Consolidated Railway', 'Bloomington & Normal Railway Electric & Heating Co.', 'Decatur Railway & Light Co.']
root = ET.parse(sys.argv[1]).getroot(); feats = []
for fo in root.iter(K + 'Folder'):
    fn = fo.findtext(K + 'name')
    if fn not in KEEP: continue
    for c in fo.iter(K + 'Placemark'):
        nm = (c.findtext(K + 'name') or '').strip(); d = (c.findtext(K + 'description') or '').strip().replace('\n', '; ')[:160]
        P = dict(name=nm, folder=fn, note=d, src='Mississippi Rails, Illinois_Traction.kml')
        for ls in c.iter(K + 'LineString'):
            pts = [[round(float(v), 7) for v in x.split(',')[:2]] for x in ls.findtext(K + 'coordinates').split()]
            if len(pts) > 1: feats.append(dict(type='Feature', properties=dict(P, own='it'), geometry=dict(type='LineString', coordinates=pts)))
        for pg in c.iter(K + 'Polygon'):
            pts = [[float(v) for v in x.split(',')[:2]] for x in pg.find(f'.//{K}outerBoundaryIs//{K}coordinates').text.split()]
            x = sum(p[0] for p in pts[:-1]) / (len(pts) - 1); y = sum(p[1] for p in pts[:-1]) / (len(pts) - 1)
            feats.append(dict(type='Feature', properties=dict(P, kind='station'), geometry=dict(type='Point', coordinates=[round(x, 7), round(y, 7)])))
out = os.path.join(HERE, 'traces', 'it', 'it_kml.geojson')
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(sum(f['geometry']['type'] == 'LineString' for f in feats), 'pieces,', sum(f['geometry']['type'] == 'Point' for f in feats), 'station points ->', out)
