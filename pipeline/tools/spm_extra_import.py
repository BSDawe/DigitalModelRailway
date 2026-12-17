"""Brendan's Mexican additions (15 Dec 2026) -> traces/spm/, read by sp_lines.py. Sources (private repo, traces/spm/):
  ndem_orendain_guadalajara.kml: the Nacionales de Mexico track Empalme de Orendain - Guadalajara (Brendan): the SP de M's access to the NdeM Guadalajara station -> ndem_guadalajara.geojson (own ndem);
  spm_quila_eldorado.kml: the Quila - Eldorado branch (Brendan, from MexList), replacing the two-point Oso branch placeholder -> quila_eldorado.geojson (own sp);
  FC_del_Pacifico_txt_horario.kmz: the FC del Pacifico timetable points ("NOGALES 0", "EMP. DIST. DEL RIO 2": name and kilometre, c. 1960, after the sale to the NdeM; MexList)
    -> fcp_points.json (name without the kilometre -> point). Brendan: they include wyes, junctions and control points; the MexList station buildings (spm_stations.json) come first;
  FC_de_Nacozari.kmz: the Nacozari Railroad track (MexList; the existing line and the abandoned pieces, which the 1948 trains used; the "DELETE PIECE" and the FC del Pacifico
    connection left out) -> nacozari.geojson (own sp);
  FC_de_Nacozari_txt_horario.kmz: the Nacozari Railroad timetable points of 1951 ("CABULLONA - 21.5") -> nacozari_points.json (name -> [lon, lat, km]).
Usage: python3 tools/spm_extra_import.py <private repo>/pipeline/traces/spm"""
import json, os, re, sys, zipfile
import xml.etree.ElementTree as ET
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1]; OUT = os.path.join(HERE, 'traces', 'spm')
K = '{http://www.opengis.net/kml/2.2}'
def doc(fn):
    p = os.path.join(SRC, fn)
    if fn.endswith('.kmz'):
        z = zipfile.ZipFile(p); return ET.fromstring(z.read([n for n in z.namelist() if n.endswith('.kml')][0]))
    return ET.fromstring(open(p, 'rb').read())
def marks(fn):
    for p in doc(fn).iter(K + 'Placemark'):
        pts = [[round(float(x.split(',')[0]), 7), round(float(x.split(',')[1]), 7)] for g in p.iter(K + 'coordinates') for x in g.text.split()]
        yield (p.findtext(K + 'name') or '').strip(), pts
def fc(feats, fn): json.dump({'type': 'FeatureCollection', 'features': feats}, open(os.path.join(OUT, fn), 'w'))
def line(nm, own, c): return {'type': 'Feature', 'properties': {'name': nm, 'own': own}, 'geometry': {'type': 'LineString', 'coordinates': c}}
g = [c for n, c in marks('ndem_orendain_guadalajara.kml') if len(c) > 1]
fc([line('Nacionales de Mexico, Empalme de Orendain - Guadalajara (Brendan)', 'ndem', c) for c in g], 'ndem_guadalajara.geojson')
q = [c for n, c in marks('spm_quila_eldorado.kml') if len(c) > 1]
fc([line('Sud Pacifico de Mexico, Quila - Eldorado (Brendan, from MexList)', 'sp', c) for c in q], 'quila_eldorado.geojson')
nzall = [(n, c) for n, c in marks('FC_de_Nacozari.kmz') if len(c) > 1 and 'DELETE' not in n]
nz = [(n, c) for n, c in nzall if c[0] != c[-1]]          # the "FC del Pacifico" piece at Agua Prieta is the 1948 Nacozari line too (the DELETE PIECE duplicates it)
fc([line(n + ' (MexList)', 'sp', c) for n, c in nz], 'nacozari.geojson')
rings = [c for n, c in nzall if c[0] == c[-1]]            # closed outlines: the station buildings (Agua Prieta, Fronteras, Esqueda, Nacozari)
bld = {}
for c in rings:
    x, y = sum(p[0] for p in c[:-1]) / (len(c) - 1), sum(p[1] for p in c[:-1]) / (len(c) - 1)
    nm = 'Agua Prieta' if y > 31.3 else 'Fronteras' if y > 30.85 else 'Esqueda' if y > 30.7 else 'Nacozari'
    bld.setdefault(nm, [round(x, 7), round(y, 7)])
json.dump(bld, open(os.path.join(OUT, 'nacozari_buildings.json'), 'w'), indent=0)
pts = {}
for n, c in marks('FC_del_Pacifico_txt_horario.kmz'):
    m = re.match(r'^(.*?)\s+(\d+(?:\.\d+)?)$', n)
    if m and c: pts.setdefault(m.group(1).strip(), c[0] + [float(m.group(2))])
json.dump(pts, open(os.path.join(OUT, 'fcp_points.json'), 'w'), ensure_ascii=False, indent=0)
nzp = {}
for n, c in marks('FC_de_Nacozari_txt_horario.kmz'):
    m = re.match(r'^(.*?)\s+-\s+(\d+(?:\.\d+)?)$', n)
    if m and c: nzp[m.group(1).strip()] = c[0] + [float(m.group(2))]
json.dump(nzp, open(os.path.join(OUT, 'nacozari_points.json'), 'w'), ensure_ascii=False, indent=0)
km = lambda c: sum(((a[0] - b[0]) ** 2 * 0.73 + (a[1] - b[1]) ** 2) ** .5 * 111.1 for a, b in zip(c, c[1:]))
print(f'NdeM Guadalajara {sum(map(km, g)):.1f} km; Quila - Eldorado {sum(map(km, q)):.1f} km; Nacozari {len(nz)} pieces {sum(km(c) for n, c in nz):.1f} km; '
      f'{len(pts)} FC del Pacifico points; {len(nzp)} Nacozari points')
