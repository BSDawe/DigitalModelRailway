"""Union Pacific system (Brendan, 2 Dec 2026) -> traces/up/up_mw.geojson (read by up_lines.py).
Source (private repo): traces/msrails/Union_Pacific.kmz (Mississippi Rails, Tony Howe and David Price).
Kept: every line of the KMZ, including the trackage-rights pieces (the LA&SL over the Santa Fe, Daggett - Barstow - San Bernardino - Riverside, flagged tr=1;
the O&W over the NP in Washington). Left out: pieces whose description says they were abandoned or removed before 1948, pieces named "abandoned",
"old route", "Old Line", the Colorado Central folder (Colorado & Southern from 1898), the Garfield and Echo Reservoir old alignments, and lines built after 1948 (Hinkle - Cold Springs Jct, 1951; Villard Jct new, about 1954).
Each piece keeps its name ("A ST to B ST": anchors, up_lines.py).
Usage: python3 tools/up_import.py <Union_Pacific.kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
DROPNAME = re.compile(r'abandoned|old route|Old Line|Garfield old alignment|Villard Jct new|Keetley to Cranmer', re.I)
KEEP = {'Boelus NE to Pleasanton NE',      # "abandoned 1947", but the Guide of February 1948 still runs it (Table 12)
        'Deweyville UT to Logan UT'}      # only Dewey - Mendon was abandoned (1890): Mendon - Logan is the Cache Junction - Preston line (Table 32)
def gone(d):
    """abandoned or removed before 1948, or built after it, by the description's year"""
    for m in re.finditer(r'(abandon\w*|removed)[^;]*?(1[89]\d\d)', d, re.I):
        if int(m.group(2)) < 1948: return True
    if re.search(r'abandoned when (Echo|lake)', d, re.I): return True
    m = re.match(r'Built by Union Pacific RR (19[5-9]\d)', d)
    return bool(m)
z = zipfile.ZipFile(sys.argv[1]); root = ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
feats, dropped = [], []
def walk(e, path):
    for c in e:
        if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or ''])
        elif c.tag == K + 'Placemark':
            p = '/'.join(path); nm = (c.findtext(K + 'name') or '').strip(); d = (c.findtext(K + 'description') or '').strip().replace('\n', '; ')
            if nm not in KEEP and (DROPNAME.search(nm) or gone(d)): dropped.append(nm); continue
            if 'Colorado Central' in p: dropped.append(nm); continue      # Colorado & Southern from 1898 (Burlington), not UP in 1948
            tr = int('trackage rights' in d.lower() or 'Trackage Rights' in p)
            for ls in c.iter(K + 'LineString'):
                pts = [tuple(map(float, x.split(',')[:2])) for x in ls.findtext(K + 'coordinates').split()]
                if len(pts) > 1:
                    feats.append(dict(type='Feature', properties=dict(own='up', name=nm, note=d[:160], tr=tr, folder=p.replace('Union Pacific/', ''),
                                                                      src='Mississippi Rails, Union_Pacific.kmz'),
                                      geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
walk(root, [])
os.makedirs(os.path.join(HERE, 'traces', 'up'), exist_ok=True)
out = os.path.join(HERE, 'traces', 'up', 'up_mw.geojson')
json.dump(dict(type='FeatureCollection', features=feats), open(out, 'w'))
print(len(feats), 'pieces ->', out, '; left out', len(dropped), ':', '; '.join(dropped))
