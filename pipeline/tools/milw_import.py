"""Milwaukee Road east of Washington (Brendan, 30 Nov 2026) -> traces/milw/milw_mw.geojson (read by milw_lines.py).
Source (private repo): traces/msrails/Chicago_Milwaukee__St_Paul_Ry.kmz (Mississippi Rails 2024-6-17, Tony Howe and David Price).
Kept: the main folder, the Chicago, Terre Haute & Southeastern folder and the "MN Abandoned" folder (Minnesota lines abandoned after 1948: Hopkins - Glencoe, Farmington -
Cologne ... flagged mn=1); left out: sidings and spurs, logging spurs, structures, the Chicago Milwaukee & Gary, and pieces whose description
says they were abandoned or removed before 1948 ("abandoned Aug 1895", "remainder removed 4-1943"). Washington west of Spokane (lon < -117.45) is left out: built in
October (wa_lines.py). The Palouse - Bovill line (WI&R, the Milwaukee's only from 1961) is left out. Each piece keeps its name ("A ST to B ST": anchors, milw_lines.py).
Usage: python3 tools/milw_import.py <Chicago_Milwaukee__St_Paul_Ry.kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
SKIPNAME = re.compile(r'Palouse WA to Bovill', re.I)      # "old alignment" pieces are kept: several are the 1948 line, moved later for Lake Oahe (Mobridge, Wakpala, Promise)
def gone(d):
    """abandoned or removed before 1948, by the description's year"""
    for m in re.finditer(r'(abandon\w*|removed)[^;]*?(1[89]\d\d)', d, re.I):
        if int(m.group(2)) < 1948: return True
    return False
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats = []
def walk(e, path):
    for c in e:
        if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or ''])
        elif c.tag == K + 'Placemark':
            p = '/'.join(path); nm = (c.findtext(K + 'name') or '').strip(); d = (c.findtext(K + 'description') or '').strip().replace('\n', '; ')
            if re.search(r'Sidings|Logging|Structures|Gary', p) or SKIPNAME.search(nm) or gone(d): continue
            mn = 'MN Abandoned' in p
            for ls in c.iter(K + 'LineString'):
                pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                runs, cur = [], []
                for q in pts:
                    if q[0] > -117.45: cur.append(q)
                    elif cur: runs.append(cur); cur = []
                if cur: runs.append(cur)
                for r in runs:
                    if len(r) > 1:
                        feats.append(dict(type='Feature', properties=dict(own='milw', name=nm, note=d[:160], mn=int(mn), cth='Terre Haute' in p,
                                                                          src='Mississippi Rails, Chicago_Milwaukee__St_Paul_Ry.kmz (2024-6-17)'),
                                          geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in r])))
        # depot polygons: the Milwaukee depot (Everett Street)
            for pg in c.iter(K + 'Polygon'):
                if 'Depot' in nm:
                    pts = [tuple(map(float, x.split(',')[:2])) for x in pg.findtext('.//' + K + 'coordinates').split()]
                    feats.append(dict(type='Feature', properties=dict(own='depot', name=nm), geometry=dict(type='Point', coordinates=[round(sum(p[0] for p in pts) / len(pts), 7), round(sum(p[1] for p in pts) / len(pts), 7)])))
walk(root, [])
os.makedirs(os.path.join(HERE, 'traces', 'milw'), exist_ok=True)
out = os.path.join(HERE, 'traces', 'milw', 'milw_mw.geojson')
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(len(feats), 'pieces ->', out, sum(1 for f in feats if f['properties'].get('mn')), 'from MN Abandoned;', [f['properties']['name'] for f in feats if f['geometry']['type'] == 'Point'])
