"""Chicago & North Western, Chicago - Council Bluffs (Brendan, 2 Dec 2026: "let's extend the Chicago to coast trains to Chicago") -> traces/cnw/cnw_overland.geojson
(read by up_lines.py for the UP through trains' C&NW section, Tables 1 and 2). Source (private repo): traces/msrails/Chicago__Northwestern.kmz (Mississippi Rails).
Kept: the main folder's pieces with a point in northern Illinois and Iowa (lon -96.0 to -87.6, lat 40.8 to 42.6), less sidings and spurs, structures, the Elk Grove Village
yard, and pieces named or described as abandoned before 1948. Brendan's Council Bluffs connector (traces/cnw/council_bluffs_connector.geojson) is read beside it.
Usage: python3 tools/cnw_import.py <Chicago__Northwestern.kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
BOX = (-96.0, -87.6, 40.8, 42.6)
SKIP = re.compile(r'Sidings|Structures|Elk Grove|Abandoned|Joint with', re.I)
def gone(d):
    for m in re.finditer(r'(abandon\w*|removed)[^;]*?(1[89]\d\d)', d, re.I):
        if int(m.group(2)) < 1948: return True
    return False
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats = []
def walk(e, path):
    for c in e:
        if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or ''])
        elif c.tag == K + 'Placemark':
            p = '/'.join(path); nm = (c.findtext(K + 'name') or '').strip(); d = (c.findtext(K + 'description') or '').strip().replace('\n', ' ')
            if SKIP.search(p) or re.search(r'abandoned', nm, re.I) or gone(d): continue
            for ls in c.iter(K + 'LineString'):
                pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                if len(pts) > 1 and any(BOX[0] < x < BOX[1] and BOX[2] < y < BOX[3] for x, y in pts):
                    feats.append(dict(type='Feature', properties=dict(own='cnw', name=nm, note=d[:160], src='Mississippi Rails, Chicago__Northwestern.kmz'),
                                      geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
walk(root, [])
out = os.path.join(HERE, 'traces', 'cnw', 'cnw_overland.geojson')
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(len(feats), 'pieces ->', out)
