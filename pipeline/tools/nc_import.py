"""traces/nc/nc.geojson: the Nashville, Chattanooga & St. Louis from Mississippi Rails' KMZ (Tony Howe and David Price; from Brendan's folder, 29 Dec 2026; private repo traces/nc/), the pieces its passenger and mixed trains used in 1948 (KEEP, by their number in the file; '#n' in the name). tools/nc_gen/towns.json: the file's town points (Tracy City Branch only).
Run: python3 -I tools/nc_import.py Nashville_Chattanooga__St_Louis.kmz"""
import json, os, sys, zipfile, xml.etree.ElementTree as ET
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); K = '{http://www.opengis.net/kml/2.2}'; O = []
z = zipfile.ZipFile(sys.argv[1])
def walk(e, p):
    for c in e:
        t = c.tag.split('}')[-1]
        if t in ('Folder', 'Document'): walk(c, p + [(c.findtext(K + 'name') or '').strip()])
        elif t == 'Placemark':
            for l in c.iter(K + 'coordinates'): O.append(((c.findtext(K + 'name') or '').strip(), '/'.join(p), [[round(float(a), 6) for a in x.split(',')[:2]] for x in l.text.split()]))
walk(ET.fromstring(z.read(next(x for x in z.namelist() if x.endswith('.kml')))), [])
KEEP = [0, 1, 2, 3, 4, 15, 22, 23, 24, 25, 26, 28, 30, 31, 32, *range(46, 57), 59, 60, 61, 62, 63, 66, 68, 72, 73, 181, 183, 184]      # 181 - 184: Chattanooga Union Station's tracks (Sidings folder)
F = [dict(type='Feature', properties=dict(name=f'{O[i][0]} #{i}', own="nc"), geometry=dict(type='LineString', coordinates=[p for k, p in enumerate(O[i][2]) if not k or p != O[i][2][k - 1]])) for i in KEEP]
json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price), Nashville, Chattanooga & St. Louis KMZ', features=F), open(os.path.join(H, 'traces', 'nc', 'nc.geojson'), 'w'))
json.dump({n: c[0] for n, f, c in O if len(c) == 1 and f.endswith('Towns') and n}, open(os.path.join(H, 'tools', 'nc_gen', 'towns.json'), 'w'), indent=0); print(len(F), 'pieces')
