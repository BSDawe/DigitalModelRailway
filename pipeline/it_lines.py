"""Illinois Terminal (Brendan, 29 Nov 2026): track graphs and station places for the ab_lines.py machinery. A helper, imported by it_build.py (its own process: the projection
is switched here, to a Lambert conic for Illinois).
Track, rail 'it' (the electric lines, owner 'it', drawn as interurban track): traces/it/it_kml.geojson (tools/it_import.py: Mississippi Rails' Illinois_Traction.kml, the
Illinois Terminal folder, the Alton, Granite & St. Louis line and the city street railways the IT reached its stations over; Brendan, 29 Nov 2026: street railway track
counted as IT's own) and Brendan's Midwest Terminal approach (traces/it/it_brendan.geojson).
Rail 'itsd' (the Alton & Eastern Division, the steam division, owner 'itsd', drawn as ordinary track; Brendan, 29 Nov 2026): Brendan's Grafton - Elsah - Alton pieces.
Stations: Brendan's points (St. Louis Midwest Terminal, Granite City, Edwardsville, Alton, Danville, Mackinaw Junction, Grafton), then the depot polygons in the KML (their
centroids), else by printed mileage. Stop ids: IT_<NAME>_<IL|MO>."""
import json, os, re
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=38 +lat_2=41 +lon_0=-89 +lat_0=39.5 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform
ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['it'] = dict(kind='IT', label='Illinois Terminal', own='it', agency='IT', color='5B4FA0', pfx='IT')
ab_lines.RAILS['itsd'] = dict(kind='IT', label='Illinois Terminal', own='itsd', agency='IT', color='5B4FA0', pfx='IT')
KML = json.load(open(os.path.join(HERE, 'traces', 'it', 'it_kml.geojson')))['features']
BR = json.load(open(os.path.join(HERE, 'traces', 'it', 'it_brendan.geojson')))['features']
def _graph(own):
    def feed(add):
        for f in (KML if own == 'it' else []) + [f for f in BR if f['properties'].get('own') == own]:
            if f['geometry']['type'] == 'LineString': add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:it'] = _graph('it'); ab_lines.EXT_GRAPH['sk:itsd'] = _graph('itsd')
canon = lambda n: re.sub(r'\s+', ' ', re.sub(r'\(.*?\)', '', n.split(',')[0]).replace('.', '')).strip().lower()
BRP = {canon(f['properties']['name']): tuple(f['geometry']['coordinates']) for f in BR if f['geometry']['type'] == 'Point'}
DEPOT = {   # centroids of the KML depot and station polygons (one labelled Staunton lies at Litchfield, off the line: left out, Staunton by mileage)
    'peoria': (-89.59539, 40.68779), 'springfield': (-89.62606, 39.80214), 'decatur': (-88.96845, 39.85194), 'bloomington': (-88.99566, 40.47572), 'clinton': (-88.95897, 40.15215),
    'lincoln': (-89.36479, 40.14610), 'carlinville': (-89.88270, 39.28039), 'champaign': (-88.24219, 40.11604), 'urbana': (-88.20637, 40.11273),
    'morton': (-89.46108, 40.60957), 'mackinaw': (-89.35925, 40.53944), 'danvers': (-89.17810, 40.52828), 'wapella': (-88.96376, 40.22028), 'bement': (-88.57535, 39.92549),
    'monticello': (-88.57315, 40.02614), 'cerro gordo': (-88.73002, 39.89185), 'illiopolis': (-89.24377, 39.85268), 'buffalo': (-89.40991, 39.85263), 'harristown': (-89.08485, 39.85259),
    'bondville': (-88.36979, 40.11044), 'st joseph': (-88.04144, 40.11161), 'fithian': (-87.87298, 40.11332), 'chatham': (-89.70338, 39.67507), 'virden': (-89.76629, 39.50231),
    'girard': (-89.77738, 39.44751)}
def gid(name):
    st = 'MO' if name.endswith('Mo.') else 'IL'
    return 'IT_' + re.sub(r'\W+', '_', canon(name).upper()).strip('_') + '_' + st
_MAPX = {}
def _map():
    if not _MAPX:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            if L['key'].startswith('it'):
                for t in L['stations']: _MAPX.setdefault(t['gid'], (t['lon'], t['lat']))
    return _MAPX
def place(name):
    k = canon(name); m = _map().get(gid(name))
    if m: return (m[0], m[1], 'map', 900)
    if k in BRP: return (BRP[k][0], BRP[k][1], 'hand', 900)
    if k in DEPOT: return (DEPOT[k][0], DEPOT[k][1], 'hand', 900)
    return None
ab_lines.EXT_PLACE['it'] = place; ab_lines.EXT_PLACE['itsd'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return gid(k[1]) if k[0] in ('it', 'itsd') else _G0(k, d)
ab_lines.EXT_GID = _G()
