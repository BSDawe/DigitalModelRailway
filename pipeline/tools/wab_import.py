"""traces/wab/wab.geojson from Brendan's Mississippi Rails KMZs (22 Dec 2026): Wabash.kmz (own wab; Fairbury - Forrest over the T.P.&W., own tpw) and Ann_Arbor.kmz (own ann). Left out: lines gone before 1948 and lines no table runs over.
Run: python3 -I tools/wab_import.py <unzipped Wabash kml> <unzipped Ann Arbor kml>"""
import json, os, sys, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); tg = lambda e: e.tag.split('}')[-1]; F = []
OUT = ('Excelsior Springs', 'Glasgow', 'Shumway', 'Windsor IL to', 'Bement IL to Windsor', 'Logansport IN', 'Toledo to Montpelier', 'South Manistique', 'Shingleton', 'Scotts', 'Hiawatha', 'Manistique spur', 'Toledo spur')
for f, own in zip(sys.argv[1:], ('wab', 'ann')):
    for e in ET.parse(f).getroot().iter():
        if tg(e) != 'Placemark': continue
        n = next(c.text for c in e if tg(c) == 'name')
        if n.startswith(OUT): continue
        for g in e.iter():
            if tg(g) == 'LineString':
                c = [[round(float(v), 6) for v in q.split(',')[:2]] for q in next(q.text for q in g if tg(q) == 'coordinates').split()]
                F.append(dict(type='Feature', properties=dict(name=n, own='tpw' if n == 'Fairbury to Forrest' else own), geometry=dict(type='LineString', coordinates=c)))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Wabash and Ann Arbor KMZs (Brendan, 22 Dec 2026)', features=F), open(os.path.join(H, 'traces', 'wab', 'wab.geojson'), 'w')); print(len(F))
