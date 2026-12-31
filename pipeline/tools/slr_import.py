"""traces/slr/slr.geojson: short lines, second lot, from Mississippi Rails' state maps (Tony Howe and David Price; Brendan's folder, 30 Dec 2026) and MexList (Western Railway of Mexico); raw files in the private repo. Run: python3 -I tools/slr_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    p = os.path.join(H, 'traces', 'slr', fn); O = []
    def walk(e):
        for c in e:
            t = c.tag.split('}')[-1]
            if t in ('Folder', 'Document'): walk(c)
            elif t == 'Placemark':
                for g in c.iter(K + 'LineString'): O.append(((c.findtext(K + 'name') or '').strip(), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
    if fn.endswith('.kml'): walk(ET.parse(p).getroot()); return O
    z = zipfile.ZipFile(p); walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml'))))); return O
def add(fn, tag, keep):
    O = lines(fn)
    for i, own in keep.items():
        n, c = O[i]; c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]; F.append(dict(type='Feature', properties=dict(name=f'{n} #{tag}{i}', own=own), geometry=dict(type='LineString', coordinates=c)))
add('Michigan_State_Map.kmz', 'G', {702: 'els', 703: 'els', 706: 'els'}); add('Idaho_State_Map.kmz', 'D', {156: 'nez'}); add('Arizona_State_Map.kmz', 'Z', {95: 'apa', 98: 'apa'}); add('Oklahoma_State_Map.kmz', 'O', {218: 'toe', 219: 'toe'})
add('Arkansas_State_Map_with_Logging.kml', 'R', {1090: 'dnr', 1091: 'dqe', 1092: 'dqe', 1093: 'dqe', 1094: 'dqe', 1095: 'dqe', 1097: 'edw', 1098: 'edw'})
add('Texas_State_Map.kmz', 'X', {1321: 'mcs', 1329: 'pmt', 1330: 'pmt', 1379: 'rsp', 1409: 'wbt', 1411: 'wfs', 1412: 'wfs', 1413: 'wfs', 1414: 'wfs', 1415: 'wfs'})
add('Mexico_shortlines.kmz', 'M', {i: 'fom' for i in (86, 90, 91)})
add('Rock_Island_Southern_Railway.kmz', 'S', {0: 'ris', 1: 'ris', 2: 'ris'}); add('Illinois_State_Map.kmz', 'I', {7114: 'rock'})      # the Rock Island Southern from Brendan, 30 Dec 2026 (Mississippi Rails, streetcars and interurbans)
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price); MexList', features=F), open(os.path.join(H, 'traces', 'slr', 'slr.geojson'), 'w')); print(len(F), 'pieces')
for f in F: print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
