"""traces/cnw/system/cnw_system.geojson: the Chicago & North Western and the Chicago, St. Paul, Minneapolis & Omaha from Mississippi Rails' KMZ (Tony Howe and David Price; Brendan's folder, 30 Dec 2026; private repo traces/cnw/kmz/Chicago_and_Northwestern_2019.kmz), by number in the file, without the lines after 1948, mine and coal branches, old alignments and freight belts (OUT). Run: python3 -I tools/cnw_sys_import.py"""
import json, os, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; F = []; O = []
def walk(e, path):
    for c in e:
        t = c.tag.split('}')[-1]; n = (c.findtext(K + 'name') or '').strip()
        if t in ('Folder', 'Document'): walk(c, path + [n])
        elif t == 'Placemark':
            for g in c.iter(K + 'LineString'): O.append((n, '/'.join(path[2:]), [[round(float(a), 6) for a in x.split(',')[:2]] for x in g.findtext(K + 'coordinates').split()]))
z = zipfile.ZipFile(os.path.join(H, 'traces', 'cnw', 'kmz', 'Chicago_and_Northwestern_2019.kmz')); walk(ET.fromstring(z.read(next(n for n in z.namelist() if n.endswith('.kml')))), [])
OUT = {*range(18), 49, 61, 77, *range(120, 126), 145, 146, *range(156, 163), *range(168, 174), *range(175, 186), 187, 188, 189, *range(192, 202), 202, 203, 204, 206, 208, 209, 210, 212, 213, 214, 216, 217, 218, 219, 220, 222, *range(226, 231), 234, 235, 236, 237, 238, 249, 252,
       264, 269, 273, 281, 294, 295, *range(300, 312), 333, 338, 339, *range(346, 369), 372, 373, 378, 385, 395, 396}
for i, (n, f, c) in enumerate(O):
    if i in OUT or i > 556 or 397 <= i <= 552 or 'Sidings' in f or 'Struct' in f: continue
    c = [p for k, p in enumerate(c) if not k or p != c[k - 1]]
    F.append(dict(type='Feature', properties=dict(name=f'{n} #{i}', own='ic' if i == 18 else 'cnw'), geometry=dict(type='LineString', coordinates=c)))
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(H, 'traces', 'cnw', 'system', 'cnw_system.geojson'), 'w')); print(len(F), 'pieces')
