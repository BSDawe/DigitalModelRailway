"""traces/prsl/prsl.geojson: the Atlantic City Railroad (Reading) lines that went to the Pennsylvania-Reading Seashore Lines on July 15, 1933, from Brendan's Mississippi Rails Reading KMZ
(22 Dec 2026; private repo traces/prsl/Reading.kmz). The Pennsylvania side (West Jersey & Seashore, Camden & Atlantic) is in traces/prr/prr.geojson, own prsl. Run: python3 -I tools/prsl_import.py <doc.kml>"""
import json, os, re, sys, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; F = []
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark' and p[-1] == 'Atlantic City RR':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = []
                for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split():
                    v = [round(float(a), 6) for a in s.split(',')[:2]]
                    if not co or v != co[-1]: co.append(v)
                if len(co) > 1: F.append(dict(type='Feature', properties=dict(name=g('name'), own='prsl', folder=p[-1], **({'ab': 1} if re.search('abandoned', g('name') + g('description')) else {})), geometry=dict(type='LineString', coordinates=co)))
walk(ET.parse(sys.argv[1]).getroot(), [])
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Reading KMZ', features=F), open(os.path.join(H, 'traces', 'prsl', 'prsl.geojson'), 'w')); print(len(F), 'pieces')
