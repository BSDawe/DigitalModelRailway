"""MexList's KMZ files of the railways of Mexico (from Brendan, 28 Dec 2026; private repo traces/ndm/) -> traces/ndm/ndm.geojson: the track, and tools/ndm_gen/mexlist_points.json: its station points.
The '_constr' files give a year of building for most pieces: track built after 1948 comes in dearer and marked est (dashed), as a stand-in where the old alignment is in none of the files; the bypasses, the 1970s and 1980s main lines on routes of their own and
the works tracks stay out (OUT). A piece that runs along track already taken is left out. Run: python3 -W ignore tools/ndm_import.py"""
import json, math, os, re, sys, zipfile
from xml.etree import ElementTree as E
from pyproj import Transformer
from shapely.geometry import LineString, Point
from shapely.ops import substring, unary_union
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); S = os.path.join(H, 'traces', 'ndm', 'mexlist')
P = '+proj=lcc +lat_1=17 +lat_2=30 +lon_0=-101 +lat_0=23 +datum=WGS84 +units=m +no_defs'; T = Transformer.from_crs(4326, P, always_xy=True); I = Transformer.from_crs(P, 4326, always_xy=True)
q = lambda e: e.tag.split('}')[-1]
def load(fn):
    z = zipfile.ZipFile(os.path.join(S, fn)); out = []
    def walk(e, path):
        for c in e:
            if q(c) in ('Folder', 'Document'): walk(c, path + [(next((x.text for x in c if q(x) == 'name'), '') or '').strip()])
            elif q(c) == 'Placemark':
                g = {q(x): (x.text or '').strip() for x in c if q(x) in ('name', 'description')}
                for co in c.iter():
                    if q(co) in ('LineString', 'Point'):
                        t = next((x.text for x in co if q(x) == 'coordinates'), '') or ''; p = [tuple(map(float, a.split(',')[:2])) for a in t.split()]
                        if p: out.append((path, g.get('name', ''), re.sub(r'<[^>]+>|&nbsp;|\s+', ' ', g.get('description', '')).strip(), q(co), p))
    for n in z.namelist():
        if n.lower().endswith('.kml'): walk(E.fromstring(z.read(n)), [])
    return out
FILES = ['_FC_Interoceanico_constr_20250316.kmz', '_FC_Mexicano_del_Sur_constr_20250316.kmz', '_shortlines.kmz', 'SCT-ARTF_sin_concesion_constr.kmz', 'KCSM_constr_20250316.kmz', 'FXE_constr_20250316.kmz', '_FSRR_constr_20250316.kmz', 'FIT_constr_20250316.kmz', 'LFCD_20250316.kmz', 'FTVM_20250316.kmz', 'SCT-ARTF_sin_concesion.kmz', '_FC_Chihuahua_al_Pacifico_20250316.kmz']
TODAY = ['KCSM_20250316.kmz', 'FXE_20250316.kmz', '_FSRR_20250316.kmz', 'FIT_20250316.kmz', '_FC_Interoceanico_constr_20250316.kmz', 'FTVM_20250316.kmz']           # the whole lines as they are now: only for gaps under 9 km in the dated files
OUT = re.compile(r'\b(BFA|FK|LB|BC|NE|NF|BM|BMA|BF|IO|MA|MB|MF|U|UA|Q|QA|T|TA|TB|TC|TD|TE|TF|TH|TJ|TK|TO|TP|FA|ZT|SH|SB|TS|DE|DN|LA|VK|SC|FN|FP|FS)$|bypass|2VP|Libramiento|Nacozari|Pac[ií]fico$|del Sureste|Bosques|Altos Hornos|Mapimi|Rafael|R[ií]o Fr[ií]o|Occidental|R[ií]o Mayo|Moctezuma|Corta|Penetraci|Doble|unkn|unknown|guide|^\d+$')
KEEP = re.compile(r'FC Coahuila y Pac')
def year(d):
    m = re.search(r'constr?.{0,3}\b|^', d); y = re.search(r'\b(1[89]\d\d|20\d\d)', d); return int(y[1]) if y else None
def main():
    L = []
    for i, fn in enumerate(FILES + TODAY):
        for path, name, d, t, p in load(fn):
            if t != 'LineString' or len(p) < 2: continue
            f = ' / '.join(path); nm = name.replace(' - sin concesión', '').strip()
            if name.startswith('Path Measure') or not name or 'path obj' in f or 'conjetural' in d or 'PLACEHOLDER' in d and 'PB' not in name or ((OUT.search(nm) or OUT.search(path[-1] if path else '')) and not KEEP.search(nm) and 'Pacifico_20250316' not in fn): continue
            if 'Chihuahua_al' in fn and not ('QA' in f or 'QA' in nm or 'Chihuahua & Pacific' in d) or 'branc' in f + nm: continue        # the Mexico North-Western only
            if nm == 'FC Suburbanos' and any(abs(c[0] + 99.1519) < .003 and abs(c[1] - 19.4493) < .003 for c in p):      # today's suburban trains keep the old way into Buenavista
                L.append((1, i, nm, d, [c for c in p if c[1] < 19.475], None, 'ndem')); continue
            if nm == 'KCSM - BD':                                    # the old main line's track by San Miguel Allende, the part of the 1970 line that took it over
                p = [c for c in p if c[1] < 20.905]; y = 1970
                L.append((2, i, nm, d, p, y, 'ndem')); continue
            old = bool(path) and path[-1].startswith('former H') and 'new' not in path[-1]             # the Hidalgo line out of Lecheria before the suburban trains
            if i >= len(FILES):
                if 'principales' in f or 'Línea' in path[-1] or 'Torre' in f: L.append((3, i, nm, d, p, None, 'fcm' if re.search(r'Línea S$', path[-1]) else 'ndem'))
                continue
            if not old and re.search(r'otras|escapes|en construcci|Suburbanos|Oriental \(|Red Ballast|Pen[eé]traci|Vaso II|elaya bypass|Carga|Cerro Jard', f): continue
            y = year(d); late = bool(y and y > 1948) or 'second main' in d or 'third main' in d or 'reloc for grade reduction' in d
            if 'Vaso II' in d or re.search('second main|third main|aux main', d): continue
            own = ('mnw' if 'Chihuahua_al' in fn else 'cyz' if nm.startswith(('FC de Coahuila y Zacatecas', 'CyZ')) else 'mxn' if 'Mexicano del Norte' in d or nm == 'LFCD - RK' or 'Mexican Northern' in d
                   else 'fcm' if path[-1:] == ['FC Mexicano'] or re.search(r'Línea S$', path[-1] if path else '') or re.search(r'(?<!Central )(?<!Nacional )(?<!Oriental )(?<!Peninsular )FC Mexicano Mexican Ry', d) else 'ndem')
            if own == 'ndem':                                         # the Tehuantepec National and the Veracruz to Alvarado, listed by name in the Guide
                x, z = [c[0] for c in p], [c[1] for c in p]
                if nm.startswith('FIT') and ' Z' in nm or min(x) > -95.06 and max(x) < -94.4 and 17.6 < min(z) and max(z) < 18.2: own = 'tnr'
                elif nm == 'W' or min(x) > -96.165 and max(x) < -96.12 and min(z) > 19 and max(z) < 19.145: own = 'valv'
            L.append((2 if late else 1 if y is None else 0, i, nm, d, p, y, own))
    L.sort(key=lambda x: (x[0], x[1])); F = []; got = None; acc = []
    for late, i, nm, d, p, y, own in L:
        g = LineString(list(zip(*T.transform(*zip(*p))))); full = g.length
        near = [a for a in acc if a.intersects(g)]
        if near: g = g.difference(unary_union(near))
        for h in (getattr(g, 'geoms', None) or [g]):
            if h.is_empty or h.length < min(60 if late == 3 else 250, .6 * full) or late == 3 and h.length > 9000: continue
            if nm == 'LFCD - RD' and h.length > 1e5:             # west of El Oro, Coah., the Mexican Northern
                m = h.project(Point(*T.transform(-103.530495, 27.250872))); a, z = substring(h, 0, m), substring(h, m, h.length)
                F.append(dict(type='Feature', properties=dict(name='LFCD - RD (Mexican Northern)', own='mxn', src=(FILES + TODAY)[i], built=y, cost=1.05), geometry=dict(type='LineString', coordinates=[tuple(round(v, 6) for v in I.transform(*q_)) for q_ in z.simplify(4).coords]))); acc.append(z.buffer(45)); h = a
            c = [tuple(round(v, 6) for v in I.transform(*q_)) for q_ in h.simplify(4).coords]
            F.append(dict(type='Feature', properties=dict(name=nm, own=own, src=(FILES + TODAY)[i], built=y, **({'est': True, 'cost': 1.3} if late == 2 else {'cost': 1.15} if late == 3 else {'cost': 1.05} if late == 1 else {})), geometry=dict(type='LineString', coordinates=c)))
            acc.append(h.buffer(45))
    json.dump(dict(type='FeatureCollection', features=F), open(os.path.join(H, 'traces', 'ndm', 'ndm.geojson'), 'w'), ensure_ascii=False, separators=(',', ':'))
    km = lambda k: sum(LineString(list(zip(*T.transform(*zip(*f['geometry']['coordinates']))))).length for f in F if k(f)) / 1000
    print(len(F), 'pieces', round(km(lambda f: 1)), 'km; later than 1948:', round(km(lambda f: f['properties'].get('est'))), 'km')
    for f in F:
        if f['properties'].get('est'): c = f['geometry']['coordinates']; print('  late', f['properties']['name'], f['properties']['built'], round(LineString(list(zip(*T.transform(*zip(*c))))).length / 1000, 1), c[0], c[-1])
    from collections import Counter
    print({o: round(km(lambda f: f['properties']['own'] == o)) for o in ('ndem', 'fcm', 'mnw', 'mxn', 'cyz', 'tnr', 'valv')})
    pts = []
    for fn in sorted(os.listdir(S)):
        if 'txt' in fn:
            for path, name, d, t, p in load(fn):
                if t == 'Point': pts.append([name, d[:80], path[-1] if path else '', fn.split('_txt')[0].strip('_'), round(p[0][0], 6), round(p[0][1], 6)])
    json.dump(pts, open(os.path.join(H, 'tools', 'ndm_gen', 'mexlist_points.json'), 'w'), ensure_ascii=False, indent=0); print(len(pts), 'points')
if __name__ == '__main__': main()
