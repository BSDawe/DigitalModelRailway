"""traces/slsf/slsf.geojson: the St. Louis-San Francisco and the Quanah, Acme & Pacific, from Mississippi Rails' KMZ and state maps (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/slsf/), by number in the file: only the lines with passenger trains in May 1948. Run: python3 -I tools/slsf_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []
def lines(fn):
    p = os.path.join(H, 'traces', 'slsf', fn); O = []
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
K_ = (0, 1, 2, 3, 6, 7, 23, 24, 25, 27, 29, 30, 31, 32, 33, 34, 36, 37, 39, 40, 43, 52, 53, 55, 56, 57, 58, 59, 60, 61, 62, 63, 64, 65, 66, 83, 84, 85, 88, 90, 106, 107, 108, 109, 110, 111, 112, 113, 114, 115, 116, 117, 118, 119, 120, 121, 122, 123, 124, 128, 129, 130, 143, 144, 145, 146, 147, 148, 149, 150, 151, 152, 153, 155, 156, 157, 158, 159, 160, 161, 170, 182, 191, 192, 193, 194, 195, 196, 197, 198, 199, 200, 201, 202)
add('St_Louis_San_Francisco.kmz', 'K', {i: 'sp' if i == 196 else 'rock' if i == 202 else 'slsf' for i in K_})
add('Arkansas_State_Map.kml', 'R', {i: 'slsf' for i in (86, 88, 89, 90, 91)}); add('Oklahoma_State_Map.kmz', 'O', {59: 'slsf', 158: 'slsf'}); add('Texas_State_Map.kmz', 'X', {i: 'qap' for i in (998, 1000, 1001, 1002)})
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'slsf', 'slsf.geojson'), 'w')); print(len(F), 'pieces')
for f in F:
    if f['properties']['name'].split('#')[-1][0] in 'ROX': print(f['properties'], f['geometry']['coordinates'][0], f['geometry']['coordinates'][-1])
