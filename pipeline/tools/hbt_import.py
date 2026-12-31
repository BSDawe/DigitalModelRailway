"""traces/hbt/hbt.geojson: the Houston Belt & Terminal, from Brendan's Mississippi Rails KMZ (26 Dec 2026; private repo traces/rock/Houston_Belt__Terminal.kmz): own union. Read by tools/ri_hosts.py and tools/atsf_hosts.py. Run: python3 -I tools/hbt_import.py KMZ"""
import json, os, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); F = []
for e in ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml')).iter():
    if e.tag.split('}')[-1] == 'LineString':
        for q in e.iter():
            if q.tag.split('}')[-1] == 'coordinates': F.append(dict(type='Feature', properties=dict(name=f'Houston Belt & Terminal {len(F) + 1}', own='union'), geometry=dict(type='LineString', coordinates=[[round(float(a), 6) for a in s.split(',')[:2]] for s in q.text.split()])))
F[5]['properties'].update(own='mp', note="the Missouri Pacific's, mislabelled in the KMZ (Brendan, 31 Dec 2026)")
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Houston Belt & Terminal KMZ', features=F), open(os.path.join(H, 'traces', 'hbt', 'hbt.geojson'), 'w')); print(len(F), 'pieces')
