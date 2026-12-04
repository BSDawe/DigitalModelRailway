"""Southern Pacific system (Brendan, 3 Dec 2026: "do start building") -> traces/sp/sp_system.geojson, read by sp_lines.py for the SP tables other than the Overland Route
(Table 15, built from up_build with tools/sp_import.py and NTAD). Source (private repo): traces/msrails/Southern_Pacific.kmz (Mississippi Rails, Tony Howe and David Price):
every folder (California, Oregon, Nevada, Arizona, New Mexico, the Texas & New Orleans, the Northwestern Pacific, the SD&AE and the Inter-California).
Left out: structures, sidings and spurs, yards, Sanborn-map detail, the San Francisco 1900 detail and Port Los Angeles, narrow gauge, pieces named old route / abandoned,
pieces whose description dates their abandonment before 1948 or their construction after 1948, and "abandoned" pieces without a date (except the Inter-California Mexicali -
Algodones line, "abandoned route uncertain", which ran in 1948). The Promontory line is left out as in tools/sp_import.py.
Second set (Brendan, 3 Dec 2026): pieces left out only for an undated abandonment, or for "yard" / "spur" / 36" (built narrow gauge, widened later) in the name or note, go to sp_system_extra.geojson, which sp_lines.py
adds at a small penalty (used where a timetable needs them: Wallis - Yoakum, Strang - Galveston, Englewood - Houston, Tucson - Vail, the Los Altos line).
Usage: python3 tools/sp_system_import.py <Southern_Pacific.kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
SKIP = re.compile(r'Sanborn|structure|Sidings|spur|siding|yard|wharf|wharves|breakwater|Port Los Angeles|1900—San Francisco|\bNG\b|36"|narrow|drawbridge|dual-ga|horsecar|steam dummy|intraplant|Folsom Prison', re.I)
KEEP = re.compile(r'Mexicali Mex to Algodones')
def gone(nm, d):
    if KEEP.search(nm): return False
    for m in re.finditer(r'(aband\w*|dismantl\w*|removed|rerouted)[^;]*?(1[89]\d\d)', d, re.I):
        if int(m.group(2)) < 1948: return True
    if re.search(r'abandon', d, re.I) and not re.search(r'abandon\w*[^;]{0,40}(19[5-9]\d|20\d\d)', d, re.I): return True
    m = re.search(r'constr\w*\s*(?:by\s*)?(19[5-9]\d)', d) or re.match(r'(19[5-9]\d)\s*constr', nm)
    if m: return True
    return False
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats, dropped, extra = [], [], []
YS = re.compile(r'yard|spur', re.I)
def undated(nm, d):
    """left out only for an undated "abandoned" (Brendan, 3 Dec 2026: most were abandoned after 1948 and are on file for 1948 lines)"""
    if any(int(m.group(2)) < 1948 for m in re.finditer(r'(aband\w*|dismantl\w*|removed|rerouted)[^;]*?(1[89]\d\d)', d, re.I)): return False
    if re.search(r'constr\w*\s*(?:by\s*)?(19[5-9]\d)', d) or re.match(r'(19[5-9]\d)\s*constr', nm): return False
    return True
def walk(e, path):
    for c in e:
        if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or ''])
        elif c.tag == K + 'Placemark':
            p = '/'.join(path[1:]); nm = (c.findtext(K + 'name') or '').strip(); d = re.sub(r'\s+', ' ', (c.findtext(K + 'description') or '').strip())
            if 'Promontory UT-Union Jct' in d or 'Union Jct-Ogden' in d or 'Sacramento-Promontory' in d: continue
            if SKIP.search(p + ' ' + nm + ' ' + d) or re.search(r'abandoned|old line|old route|old alignment', nm, re.I) or gone(nm, d):
                dropped.append(nm)
                rest = SKIP.pattern.replace('yard|', '').replace('|spur|', '|').replace('spur|', '').replace('36"|', '')     # built as 3-ft gauge, standard gauge later (Shreveport, Clifton)
                if not re.search(rest, p + ' ' + nm + ' ' + d) and not re.search(r'old line|old route|old alignment', nm, re.I) and undated(nm, d):     # an undated 'abandoned' in the name too (the Cypremort Branch)
                    for ls in c.iter(K + 'LineString'):
                        pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                        if len(pts) > 1: extra.append(dict(type='Feature', properties=dict(own='sp', name=nm[:120], note=d[:200], folder=p, src='Mississippi Rails, Southern_Pacific.kmz'),
                                                           geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
                continue
            for ls in c.iter(K + 'LineString'):
                pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                if len(pts) > 1:
                    feats.append(dict(type='Feature', properties=dict(own='sp', name=nm[:120], note=d[:200], folder=p, src='Mississippi Rails, Southern_Pacific.kmz'),
                                      geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
walk(root, [])
json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(HERE, 'traces', 'sp', 'sp_system.geojson'), 'w'))
json.dump(dict(type='FeatureCollection', features=extra), open(os.path.join(HERE, 'traces', 'sp', 'sp_system_extra.geojson'), 'w'))
print(len(feats), 'pieces;', len(dropped), 'left out, of which', len(extra), 'in sp_system_extra.geojson (undated abandonment, yards and spurs: used at a small penalty)')
