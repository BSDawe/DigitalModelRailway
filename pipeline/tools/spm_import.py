"""Southern Pacific of Mexico track (Brendan, 3 Dec 2026) -> traces/spm/spm_mexlist.geojson and traces/spm/spm_stations.json, read by sp_lines.py.
Source (private repo): traces/spm/FC_Sud-Pacifico_de_Mexico_20260802.kmz, by Lowell G. McManus, MexList (https://www.mexlist.com/maps.htm; credit the geometry so).
Kept: the main lines ("vias - principales") that exist today, the pieces abandoned in 1948 or later, the Tonichi branch (Corral - La Dura, in the 1946 timetable; MexList
dates its abandonment "between 1909 and 1951") and the Oso branch placeholder (Quila - Eldorado: a two-point placeholder, drawn dashed). Kept too: the relocations ("reubicacion":
the older alignments, which the 1948 trains used). Left out: the Alamos branch (abandoned 1934 - 35), pieces abandoned before 1948, structures and the area studies.
Stations: the station buildings ("edificios") as points, by name.
Usage: python3 tools/spm_import.py <kmz>"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
K = '{http://www.opengis.net/kml/2.2}'
root = ET.fromstring(zipfile.ZipFile(sys.argv[1]).read('doc.kml'))
feats, stations, left = [], {}, []
def text(c):
    d = re.sub(r'<[^>]+>', ' ', c.findtext(K + 'description') or ''); return re.sub(r'\s+', ' ', d.replace('&nbsp;', ' ')).strip()
def walk(e, path):
    for c in e:
        if c.tag in (K + 'Folder', K + 'Document'): walk(c, path + [c.findtext(K + 'name') or '']); continue
        if c.tag != K + 'Placemark': continue
        p = '/'.join(path[2:]); nm = (c.findtext(K + 'name') or '').strip(); d = text(c)
        pts = [tuple(map(float, x.split(',')[:2])) for g in c.iter(K + 'coordinates') for x in g.text.split()]
        if p.startswith('estructuras/edificios/exist/'):
            stations.setdefault(path[-1], pts[0]); continue
        if not p.startswith('vías'): continue
        est = 'Ramal Oso' in d
        keep = 'exist' in p.split('/') or est or 'Ramal Tonichi' in d or 'Corral conexión Ramal Tonichi' in d
        m = re.search(r'(1[89]\d\d|20\d\d) aband', d)
        if not keep and (not m or int(m.group(1)) >= 1948): keep = True     # abandoned in 1948 or later, or undated (Culiacan): the 1948 line
        if 'reubicaci' in d: keep = True               # the older alignments, relocated after 1948: the 1948 line (the existing pieces stop short of them)
        if 'Ramal Alamos' in d: keep = False
        if not keep or len(pts) < 2: left.append(nm); continue
        feats.append(dict(type='Feature', properties=dict(own='sp', name=nm, note=d[-160:], folder=p, est=est, src='MexList (Lowell G. McManus)'),
                          geometry=dict(type='LineString', coordinates=[[round(x, 7), round(y, 7)] for x, y in pts])))
walk(root, [])
os.makedirs(os.path.join(HERE, 'traces', 'spm'), exist_ok=True)
json.dump(dict(type='FeatureCollection', features=feats), open(os.path.join(HERE, 'traces', 'spm', 'spm_mexlist.geojson'), 'w'))
json.dump({k: [round(v[0], 7), round(v[1], 7)] for k, v in stations.items()}, open(os.path.join(HERE, 'traces', 'spm', 'spm_stations.json'), 'w'), ensure_ascii=False, indent=0)
print(len(feats), 'pieces;', len(left), 'left out;', len(stations), 'station buildings:', ', '.join(stations))
