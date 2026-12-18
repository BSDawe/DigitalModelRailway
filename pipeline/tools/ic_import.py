"""Illinois Central track and depots from the Mississippi Rails KMZ (Tony Howe and David Price; Brendan, 17 Dec 2026; private repo traces/ic/Illinois_Central.kmz)
-> traces/ic/ic.geojson (track, own ic; property w = weight: routes 1.0, sidings and spurs 1.4, industrial folders 2.0) and traces/ic/ic_depots.json (depot outlines -> centroid).
Folders: Illinois Central Routes, IC Sidings and Spurs, IC Structures, and the former subsidiaries (Yazoo & Mississippi Valley, Gulf & Ship Island, Alabama & Vicksburg,
Vicksburg Shreveport & Pacific: all IC track in 1948).
Left out: pieces built after 1948 or abandoned before 1948 when the description gives the year (Brendan's rule, 12 Dec 2026: "abandoned" alone means at some time before
about 2017, so kept, with a small penalty, w x 1.1); closed outlines (structures).
Usage: python3 tools/ic_import.py <private repo>/pipeline/traces/ic/Illinois_Central.kmz"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats, depots, skip = [], {}, []
INDUSTRY = ('Wyandotte Chemical', 'Shell Chemical')
def walk(e, path):
    for x in e:
        if x.tag in (K + 'Folder', K + 'Document'): walk(x, path + [(x.findtext(K + 'name') or '').strip()]); continue
        if x.tag != K + 'Placemark': continue
        nm = (x.findtext(K + 'name') or '').strip(); d = (x.findtext(K + 'description') or '').replace('\n', ' '); folder = '/'.join(path[1:])
        for g in x.iter():
            t = g.tag.split('}')[1]
            if t not in ('LineString', 'Polygon'): continue
            c = [[round(float(p.split(',')[0]), 7), round(float(p.split(',')[1]), 7)] for cc in g.iter(K + 'coordinates') for p in cc.text.split()]
            if t == 'Polygon':
                if re.search(r'depot|station', nm, re.I) and not re.search(r'freight|platform|porch|section|tool', nm, re.I):
                    k = re.sub(r'(?i)^(illinois central( rr)?|yazoo & mississippi valley( rr)?|gulf & ship island( rr)?|alabama & vicksburg ry|a&v|ic|y&mv|g&si)\s+', '', nm)
                    k = re.sub(r'(?i)\b(passenger|depot|station|union)\b|\?', ' ', k); k = re.sub(r'\s+', ' ', k).strip()
                    pt = [round(sum(p[0] for p in c[:-1]) / max(1, len(c) - 1), 7), round(sum(p[1] for p in c[:-1]) / max(1, len(c) - 1), 7)]
                    if k: depots.setdefault(k.lower(), []).append(dict(name=nm, pt=pt, union='union' in nm.lower(), passenger='passenger' in nm.lower()))
                continue
            if len(c) < 2 or c[0] == c[-1]: continue
            low = (nm + ' ' + d + ' ' + folder).lower()
            ab = re.search(r'abandon\w*\s*(?:in\s*|ca\.?\s*)?(\d{4})', low); bu = re.search(r'built[^.]*?\b(1[89]\d\d|20\d\d)', low)
            if (ab and int(ab.group(1)) < 1948) or (bu and int(bu.group(1)) > 1948) or re.search(r"19[5-9]0'?s", nm + ' ' + d):
                skip.append(nm); continue
            w = 2.0 if any(f in folder for f in INDUSTRY) else 1.4 if 'Sidings' in folder or re.search(r'\b(spur|siding|yard|lead)\b', nm, re.I) else 1.0
            if 'abandon' in low: w *= 1.1
            feats.append({'type': 'Feature', 'properties': {'name': nm, 'folder': folder, 'own': 'ic', 'w': round(w, 2)}, 'geometry': {'type': 'LineString', 'coordinates': c}})
walk(root, [])
out = os.path.join(HERE, 'traces', 'ic'); os.makedirs(out, exist_ok=True)
json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(out, 'ic.geojson'), 'w'))
json.dump(depots, open(os.path.join(out, 'ic_depots.json'), 'w'), indent=0)
print(f'{len(feats)} track pieces ({sum(f["properties"]["w"] == 1.0 for f in feats)} at weight 1.0), {len(skip)} left out by year: {skip}; {len(depots)} depot names')
