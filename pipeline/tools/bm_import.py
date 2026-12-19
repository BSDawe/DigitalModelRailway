"""Boston & Maine track from Brendan's Mississippi Rails KMZ (Boston__Maine.kmz; Tony Howe and David Price, some pieces mapped by Robin Hillyard; private repo
traces/bm/) -> traces/bm/bm.geojson (own bm; w 1.0, sidings / spurs / yards 1.4, "abandoned" with no year x 1.1). Folders: Boston & Maine, Connecticut River RR, Fitchburg RR,
Concord & Montreal, Boston & Lowell, Eastern RR, Boston area trackage. Left out: the "2010 trackage" folder, pieces completed after 1948 or abandoned before 1948 when the
description gives the year (Brendan's rule, 12 Dec 2026), closed outlines.
Usage: python3 tools/bm_import.py <private repo>/pipeline/traces/bm/Boston__Maine.kmz"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats, skip = [], []
def walk(e, path):
    for x in e:
        if x.tag in (K + 'Folder', K + 'Document'): walk(x, path + [(x.findtext(K + 'name') or '').strip()]); continue
        if x.tag != K + 'Placemark': continue
        nm = (x.findtext(K + 'name') or '').strip(); d = (x.findtext(K + 'description') or '').replace('\n', ' '); folder = '/'.join(path[1:])
        if '2010 trackage' in folder: skip.append(nm + ' (2010)'); continue
        for g in x.iter(K + 'LineString'):
            c = [[round(float(p.split(',')[0]), 7), round(float(p.split(',')[1]), 7)] for cc in g.iter(K + 'coordinates') for p in cc.text.split()]
            if len(c) < 2 or c[0] == c[-1]: continue
            low = (nm + ' ' + d).lower()
            ab = re.search(r'abandon\w*\D{0,12}(\d{1,2}-\d{1,2}-)?(1[89]\d\d|20\d\d)', low)
            co = re.search(r'completed[^0-9]*?(\d{1,2}-\d{1,2}-)?(1[89]\d\d|20\d\d)', low)
            if (ab and int(ab.group(2)) < 1948) or (co and int(co.group(2)) > 1948): skip.append(nm); continue
            w = 1.4 if re.search(r'\b(spur|siding|yard|freight house|quarry)\b', low) else 1.0
            if 'abandon' in low and not ab: w *= 1.1
            feats.append({'type': 'Feature', 'properties': {'name': nm, 'folder': folder, 'own': 'bm', 'w': round(w, 2)}, 'geometry': {'type': 'LineString', 'coordinates': c}})
walk(root, [])
out = os.path.join(HERE, 'traces', 'bm'); os.makedirs(out, exist_ok=True)
json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(out, 'bm.geojson'), 'w'))
print(len(feats), 'pieces;', len(skip), 'left out:', skip)
