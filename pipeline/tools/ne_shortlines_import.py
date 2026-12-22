"""New England short lines (Brendan, 21 Dec 2026): traces/shortlines/npr.geojson (Narragansett Pier, his KMZ) and sv.geojson (Suncook Valley, from the Boston & Maine KMZ: independent of the
B&M since 1924 from Suncook on; Concord - Bow Jct. - Suncook is the B&M's, own 'bm'). Kingston: the 0.2 mi from the KMZ's end to the station lies along the New Haven (own 'nh').
Usage: python3 -I tools/ne_shortlines_import.py npier.kml bm.kml traces/nh/nh.geojson"""
import json, math, sys
from xml.dom import minidom
def pieces(p):
    o = []
    for pm in minidom.parse(p).getElementsByTagName('Placemark'):
        nm = [c for c in pm.childNodes if c.nodeName == 'name']; n = nm[0].firstChild.data.strip() if nm and nm[0].firstChild else ''
        for c in pm.getElementsByTagName('coordinates'): o.append((n, [[round(float(v), 7) for v in q.split(',')[:2]] for q in c.firstChild.data.split()]))
    return o
d = lambda a, b: math.hypot((a[0] - b[0]) * 81500, (a[1] - b[1]) * 111100)
def out(k, F, src): json.dump(dict(type='FeatureCollection', source=src, features=[dict(type='Feature', properties=dict(name=n, own=o), geometry=dict(type='LineString', coordinates=c)) for n, o, c in F]), open(f'traces/shortlines/{k}.geojson', 'w'), separators=(',', ':'))
NP = [(n, 'npr', c) for n, c in pieces(sys.argv[1]) if len(c) > 1]
S = [-71.560486, 41.484304]; a = NP[0][2][0]
nh = next(f['geometry']['coordinates'] for f in json.load(open(sys.argv[3]))['features'] if f['properties']['name'] == 'CT/RI State Line to Providence RI' and min(d(c, S) for c in f['geometry']['coordinates']) < 200)
i, j = (min(range(len(nh)), key=lambda k: d(nh[k], q)) for q in (a, S)); m = nh[min(i, j) + (1 if i < j else 0):max(i, j)]; m = m if i < j else m[::-1]
NP.append(('Kingston station (along the New Haven)', 'nh', [a] + m + [S])); out('npr', NP, 'Mississippi Rails (Tony Howe and David Price), Narragansett Pier RR KMZ')
B = dict((n, c) for n, c in pieces(sys.argv[2])); main = B['Concord NH to Nashua NH']; bow = B['Bow Jct to Suncook NH']
k = min(range(len(main)), key=lambda q: d(main[q], bow[-1])); e = main[k:] if d(main[-1], [-71.53638, 43.21056]) < 200 else main[:k + 1]
out('sv', [('Concord - Bow Jct.', 'bm', e), ('Bow Jct. - Suncook', 'bm', bow + [main[k]]), ('Suncook - Pittsfield', 'sv', B['Suncook NH to Pittsfield NH'])], 'Mississippi Rails (Tony Howe and David Price), Boston & Maine KMZ')
