"""International Railways of Central America (Brendan, 28 Nov 2026): track graph and station places for the ab_lines.py machinery. A helper, imported by irca_build.py
(its own process: the projection is switched here, to a Lambert conic for Guatemala and El Salvador).
Track: traces/irca/irca.geojson (tools/irca_import.py, OpenStreetMap ways from Brendan's GeoPackage). No track for San Antonio: drawn as a straight estimate.
The San Felipe branch: Brendan's trace (6 Dec 2026, in irca_links.geojson). The Ocos branch: Brendan's trace (6 Dec 2026, in irca_links.geojson). Stations: Brendan's points (traces/irca/irca_stations.geojson), then Claude's town points (approximate), else by printed
mileage. Stop ids: IRCA_<NAME>_<GT|SV>."""
import json, os, re, unicodedata
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=13 +lat_2=16 +lon_0=-90 +lat_0=14 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform
ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['irca'] = dict(kind='IR', label='International Railways of Central America', own='irca', agency='IRCA', color='E6BF1A', pfx='IRCA')
CTRY = {'Guat.': 'GT', 'Salv.': 'SV'}
def split(name):
    m = re.match(r'^(.*?),\s*(Guat\.|Salv\.)$', name)
    return (m.group(1), CTRY[m.group(2)]) if m else (name, '')
def canon(n):
    n = unicodedata.normalize('NFKD', n).encode('ascii', 'ignore').decode().lower()
    return re.sub(r'\s+', ' ', re.sub(r'\s*\(.*?\)', '', n).replace('.', '')).strip()
def _graph():
    def feed(add):
        for f in json.load(open(os.path.join(HERE, 'traces', 'irca', 'irca.geojson')))['features'] + json.load(open(os.path.join(HERE, 'traces', 'irca', 'irca_links.geojson')))['features']:   # links: Claude's 0.15 - 0.65 km ties across gaps in the OSM pieces; Brendan's Ocos branch
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:irca'] = _graph()
PTS = {}
for f in json.load(open(os.path.join(HERE, 'traces', 'irca', 'irca_stations.geojson')))['features']:
    n = canon(f['properties']['name']); n = {'guatemala': 'guatemala city', 'sonsonante': 'sonsonate'}.get(n, n); PTS[n] = tuple(f['geometry']['coordinates'])
TOWN = {'champerico': (-91.912, 14.293), 'san jose': (-90.822, 13.927), 'ocos': (-92.1892781, 14.5102446), 'san felipe': (-91.59033469459338, 14.62069801676801), 'san antonio': (-91.415, 14.540),
        'cutuco': (-87.8337214, 13.3342657)}     # Claude's town points (approximate); Cutuco: the trace's end beyond La Union (the pier)
NOTRACK = {'san antonio'}   # San Felipe: at the end of Brendan's branch trace (6 Dec 2026)
def gid(name):
    n, c = split(name); return 'IRCA_' + re.sub(r'\W+', '_', canon(n).upper()).strip('_') + ('_' + c if c else '')
_MAPX = {}
def _map():
    if not _MAPX:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            for t in L['stations']: _MAPX.setdefault(t['gid'], (t['lon'], t['lat']))
    return _MAPX
def place(name):
    n, c = split(name); k = canon(n)
    m = None if k in ('san felipe',) else _map().get(gid(name))   # San Felipe moved to Brendan's trace end: not the last build's point
    if m: return (m[0], m[1], 'map', 300)
    if k in PTS: return (PTS[k][0], PTS[k][1], 'hand', 2500)
    if k in TOWN: return (TOWN[k][0], TOWN[k][1], 'hand', 300 if k in NOTRACK else 2500)
    return None
ab_lines.EXT_PLACE['irca'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return gid(k[1]) if k[0] == 'irca' else _G0(k, d)
ab_lines.EXT_GID = _G()
