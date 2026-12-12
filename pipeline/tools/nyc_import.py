"""New York Central system (Brendan, 20 Nov and 11 Dec 2026) -> traces/nyc/nyc_mw.geojson (read by nyc_lines.py).
Sources (private repo): traces/lv/NYC_Canada_Export.kmz (Boston & Albany, Michigan Central, NY&HR) and traces/nyc/NYC_less_previously_Sent.kmz (CCC&StL, P&E, LS&MS,
West Shore, P&LE, U&D, NY&Harlem, T&OC and the rest): Mississippi Rails (Tony Howe and David Price), sent by Brendan.
Kept: every line, with its folder (the company) and its name ("A ST to B ST": anchors, nyc_lines.py). Left out: pieces named "Old route" / "old alignment", and pieces whose
description says they were abandoned or removed before 1948 (by the year). Pieces named "abandoned" with no year are kept (most were abandoned after 1948) and flagged ab=1.
Usage: python3 tools/nyc_import.py <NYC_Canada_Export.kmz> <NYC_less_previously_Sent.kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
DROPNAME = re.compile(r'old route|old alignment|old line', re.I)
KEEP = set()     # (was 'Herkimer Old Alignment': Brendan, 12 Dec 2026, the 1943 southern line through Herkimer is the 1948 main line)
def gone(d):
    for m in re.finditer(r'(abandon\w*|removed)[^;]*?(1[89]\d\d)', d, re.I):
        if int(m.group(2)) < 1948: return True
    m = re.match(r'Built by .{0,60}?(19[5-9]\d)', d)
    return bool(m)
feats, dropped = [], []
for fn in sys.argv[1:]:
    z = zipfile.ZipFile(fn); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
    def walk(e, path):
        for c in e:
            if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or ''])
            elif c.tag == K + 'Placemark':
                p = '/'.join(path[1:]); nm = (c.findtext(K + 'name') or '').strip(); d = (c.findtext(K + 'description') or '').strip().replace('\n', '; ')
                if nm not in KEEP and (DROPNAME.search(nm) or gone(d)): dropped.append(nm); continue
                ab = int(bool(re.search(r'abandon', nm, re.I)))
                for ls in c.iter(K + 'LineString'):
                    pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                    if len(pts) > 1:
                        feats.append(dict(type='Feature', properties=dict(own='nyc', name=nm, note=d[:160], ab=ab, folder=p, src='Mississippi Rails, ' + os.path.basename(fn)),
                                          geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
    walk(root, [])
out = os.path.join(HERE, 'traces', 'nyc', 'nyc_mw.geojson')
import sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import period_fixes      # Brendan's period track in place of later alignments (Oneida)
for f in feats: f['geometry']['coordinates'] = period_fixes.splice(f['properties']['name'], f['geometry']['coordinates'])
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(len(feats), 'pieces ->', out, '; left out', len(dropped), ':', '; '.join(dropped[:60]))
