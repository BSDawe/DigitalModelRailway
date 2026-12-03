"""Southern Pacific, Ogden - Oakland Pier (Brendan, 2 Dec 2026: "for now the Central Pacific line is good enough"; the Harriman second line in the Sierra, used by eastbound
trains, to be modelled later) -> traces/sp/sp_overland.geojson (read by up_lines.py for the UP's San Francisco trains, Tables 1 and 2).
Source (private repo): traces/msrails/Southern_Pacific.kmz (Mississippi Rails). Kept: the pieces with a point in Utah west of Ogden, Nevada and northern California
(lon -122.45 to -111.9, lat 37.6 to 42.0), less the San Francisco yard and Sanborn detail, structures, sidings and spurs, narrow gauge, and pieces abandoned or dismantled
before 1948 (except a piece whose description is a main line: the Central Pacific "Sacramento - Promontory" placemark also carries the Promontory line, abandoned 1942,
but the trains take the Lucin Cutoff, the shorter way). The Promontory line itself (east of Lucin, Promontory - Union Jct. - Ogden) is cut out (Brendan, 2 Dec 2026). Brendan's Martinez - Benicia bridge trace (traces/sp/benicia_bridge.geojson) is read beside it.
Usage: python3 tools/sp_import.py <Southern_Pacific.kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
BOX = (-122.45, -111.9, 37.6, 42.0)
SKIP = re.compile(r'Sanborn|structure|tracks—|second track|spur|siding|wharf|\bNG\b|36"|narrow', re.I)
def gone(d):
    if 'main line' in d.lower() and 'NG main line' not in d: return False
    for m in re.finditer(r'(aband\w*|dismantl\w*|removed)[^;]*?(1[89]\d\d)', d, re.I):
        if int(m.group(2)) < 1948: return True
    return False
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats, dropped = [], 0
def walk(e, path):
    global dropped
    for c in e:
        if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or ''])
        elif c.tag == K + 'Placemark':
            p = '/'.join(path); nm = (c.findtext(K + 'name') or '').strip(); d = (c.findtext(K + 'description') or '').strip().replace('\n', ' ')
            if 'Promontory UT-Union Jct' in d or 'Union Jct-Ogden' in d: dropped += 1; continue     # the Promontory line, abandoned 1942: the UP trains north of Ogden take the UP line (Brendan, 2 Dec 2026)
            for ls in c.iter(K + 'LineString'):
                pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                if 'Sacramento-Promontory' in d: pts = [q for q in pts if q[0] < -113.90]           # the original line east of Lucin (Promontory), abandoned 1942: cut
                if len(pts) < 2 or not any(BOX[0] < x < BOX[1] and BOX[2] < y < BOX[3] for x, y in pts): continue
                if SKIP.search(p + ' ' + nm + ' ' + d) or re.search(r'abandoned|old line|old route', nm, re.I) or gone(d): dropped += 1; continue
                feats.append(dict(type='Feature', properties=dict(own='sp', name=nm, note=d[:160], src='Mississippi Rails, Southern_Pacific.kmz'),
                                  geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
walk(root, [])
os.makedirs(os.path.join(HERE, 'traces', 'sp'), exist_ok=True)
out = os.path.join(HERE, 'traces', 'sp', 'sp_overland.geojson')
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(len(feats), 'pieces ->', out, ';', dropped, 'left out')
