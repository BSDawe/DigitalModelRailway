"""Panama Railroad (Brendan, 1 Dec 2026): track graph and station places for the ab_lines.py machinery. A helper, imported by pan_build.py (its own process: the
projection is switched here, to a Lambert conic for the Isthmus).
Track: traces/panama/panrr.geojson, from Brendan's Panama_Railway.kmz (private repo, traces/panama/): the OpenStreetMap line (the Industrial branches left out), with his
1948 pieces: the old main line near Gatun bypassed in the 2000s rebuild (the modern stretch it replaces cut out; Panama Railroad Historical Society maps), the old right of way
into the Panama City station (Danello's 1950 city map), and his piece into the 1909 Colon passenger station. Stations: Colon and Panama at the ends of his pieces, the others
by printed mileage. Stop ids: PANRR_<NAME>."""
import json, os, re
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=8.5 +lat_2=9.5 +lon_0=-79.7 +lat_0=9 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform
ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['panrr'] = dict(kind='PN', label='Panama Railroad', own='panrr', agency='PANRR', color='3B6E8F', pfx='PANRR')
def _graph():
    def feed(add):
        for f in json.load(open(os.path.join(HERE, 'traces', 'panama', 'panrr.geojson')))['features']:
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:panrr'] = _graph()
HAND = {'colon': (-79.90520354607138, 9.35814146272663), 'panama': (-79.5402842, 8.9609517)}   # Brendan's pieces' ends: the 1909 Colon passenger station; the 1948 Panama City station
def gid(name): return 'PANRR_' + re.sub(r'\W+', '_', name.upper()).strip('_')
def place(name):
    k = name.lower()
    if k in HAND: return (HAND[k][0], HAND[k][1], 'hand', 700)
    return None
ab_lines.EXT_PLACE['panrr'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return gid(k[1]) if k[0] == 'panrr' else _G0(k, d)
ab_lines.EXT_GID = _G()
