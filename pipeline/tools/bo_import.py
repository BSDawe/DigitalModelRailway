"""traces/bo/bo.geojson: the Baltimore & Ohio from Brendan's Mississippi Rails KMZ (23 Dec 2026; private repo traces/bo/), each piece with its number in the file ('#n'), without the pieces given up before 1948, the mine
spurs and the sidings folders. Staten Island (#387 - #392) own sirt. Of #312, Callery - Butler, only Ribold - Butler: Callery - Ribold was given up in 1939 for the Ribold Cut-off. Run: python3 -I tools/bo_import.py <doc.kml>"""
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
                O.append((g('name'), co, g('description'), ' '.join(p)))
walk(ET.parse(sys.argv[1]).getroot(), [])
for i, (n, c, d, p) in enumerate(O):
    y = re.findall(r'(?:aband\w*|remov\w*)[^;\n]*?(1[89]\d\d)(?!\s*-?\s*\d*\s*miles)', d)
    if len(c) < 2 or 'Sidings' in p or 'Structures' in p or re.search(r'\bspur|old align|old route|wye\b|on IHB|[Aa]bandoned$', n): continue
    if i == 312: c = [x for x in c if x[0] > -80.003]
    elif y and int(y[0]) < 1948: print('left out:', i, n, y[0]); continue
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own='sirt' if 387 <= i <= 392 else 'rock' if i == 66 else 'bo'), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(c) if not k or p != c[k - 1]])))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Baltimore & Ohio KMZ', features=F), open(os.path.join(H, 'traces', 'bo', 'bo.geojson'), 'w')); print(len(F), 'pieces')
