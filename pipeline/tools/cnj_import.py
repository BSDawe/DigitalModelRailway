"""traces/cnj/cnj.geojson: the Central R.R. of New Jersey and the Lehigh & Susquehanna from Brendan's Mississippi Rails KMZ (23 Dec 2026; private repo traces/cnj/), each piece with its number in the file ('#n'),
without the pieces abandoned before 1948. #37 - #41, Perth Amboy - Bay Head Junction, are the New York & Long Branch, joint with the Pennsylvania (own union). Run: python3 -I tools/cnj_import.py <doc.kml>"""
import json, os, re, sys, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); q = lambda e: e.tag.split('}')[-1]; O = []; F = []
def walk(e, p):
    for c in e:
        if q(c) in ('Folder', 'Document'): walk(c, p + [next(((x.text or '').strip() for x in c if q(x) == 'name'), '')])
        elif q(c) == 'Placemark':
            g = lambda k: next(((x.text or '').strip() for x in c if q(x) == k), '')
            for l in c.iter():
                if q(l) != 'LineString': continue
                co = [[round(float(a), 6) for a in s.split(',')[:2]] for s in (next((x.text for x in l if q(x) == 'coordinates'), '') or '').split()]
                if len(co) > 1: O.append((g('name'), co, g('description')))
walk(ET.parse(sys.argv[1]).getroot(), [])
for i, (n, c, d) in enumerate(O):
    y = re.findall(r'aband\w*[^;\n]*?(1[89]\d\d)', d + ' ' + n)
    if y and int(y[0]) < 1948: print('left out:', i, n, y[0]); continue
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own='union' if 37 <= i <= 41 else 'cnj'), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Central Railroad of New Jersey KMZ', features=F), open(os.path.join(H, 'traces', 'cnj', 'cnj.geojson'), 'w')); print(len(F), 'pieces')
