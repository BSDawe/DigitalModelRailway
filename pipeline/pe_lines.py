"""Pacific Electric (Brendan, 1 Dec 2026): track graph and station places for the ab_lines.py machinery. A helper, imported by pe_gen.py and pe_build.py (their own
processes: the projection is switched here, to a Lambert conic for Southern California).
Track: the Wikipedia map collection's lines (traces/pe/pe_wiki.geojson, from Brendan's pacific_electric_lines.gpkg; CC BY-SA), PREFERRED (Brendan, 1 Dec 2026); the
Mississippi Rails KMZ (traces/pe/pe_msr.geojson, from the files of archartis.com/remnants), supplementary: lines the first lacks, at a small cost. Stations: the KMZ's
station points where named, else town points (U.S. Cities Database) snapped to the track, a few by hand. Stop ids PE_<NAME>."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=33.5 +lat_2=34.5 +lon_0=-118.0 +lat_0=34 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform
ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['pe'] = dict(kind='PE', label='Pacific Electric', own='pe', agency='PE', color='B22234', pfx='PE')
def _graph():
    def feed(add):
        for f in json.load(open(os.path.join(HERE, 'traces', 'pe', 'pe_wiki.geojson')))['features']:
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
        for f in json.load(open(os.path.join(HERE, 'traces', 'pe', 'pe_msr.geojson')))['features']:
            if f['geometry']['type'] == 'LineString': add(ab_lines._xy(f['geometry']['coordinates']), 1.08, 'b', None)
        for f in json.load(open(os.path.join(HERE, 'traces', 'pe', 'pe_oak_knoll_brendan.geojson')))['features']:   # Brendan's Oak Knoll line (4 Dec 2026)
            add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=40, tie_each=True)
ab_lines.EXT_GRAPH['sk:pe'] = _graph()
_PTS = {}
for f in json.load(open(os.path.join(HERE, 'traces', 'pe', 'pe_msr.geojson')))['features']:
    if f['geometry']['type'] == 'Point': _PTS.setdefault(f['properties']['name'], tuple(f['geometry']['coordinates']))
_CITY = {r['CITY']: (float(r['LONGITUDE']), float(r['LATITUDE'])) for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))) if r['STATE_CODE'] == 'CA'}
# timetable name -> (KMZ point name | (lon, lat) | 'city')
WHERE = {'Los Angeles (Main Street Station)': 'Pacific Electric Downtown Depot', 'Los Angeles (Subway Terminal)': 'Subway Terminal', 'Watts': 'Watts Jct',
         'Compton': 'Compton', 'Long Beach': 'Ocean & Pacific', 'Watson': 'Watson Station', 'Wilmington': 'Wilmington', 'San Pedro': 'San Pedro Depot',
         'Clearwater': 'Clearwater', 'Bellflower': 'Bellflower Depot', 'Artesia': 'Artesia Station', 'Stanton': 'Stanton', 'Garden Grove': 'Garden Grove',
         'Santa Ana': 'Santa Ana Depot', 'Belmont Shore': 'Belmont Park', 'Seal Beach': 'Seal Beach (Main St)', 'Sunset Beach': 'Sunset Beach',
         'Huntington Beach': 'Huntington Beach', 'Newport Beach': 'Newport Beach', 'Balboa': 'Balboa', 'Ocean Park': 'Ocean Park Station',
         'Santa Monica': 'Santa Monica Station', 'Glendale': 'Glendale', 'Burbank': 'Burbank Station', 'West Hollywood': 'West Hollywood',
         'Beverly Hills': 'Beverly Hills Station', 'Wilmar': 'Wilmor', 'El Monte': 'El Monte', 'Baldwin Park': 'Baldwin Park', 'Culver City': 'Culver City Depot',
         'Palms': (-118.4019349, 34.0215694),   # Venice Short Line stop: the point of its track nearest the KMZ's Palms (an Air Line station, 1.1 km north); Claude, approximate (V336)
        
         'Hollywood': (-118.3267, 34.1018), 'Pasadena': (-118.1499, 34.1463), 'Sierra Madre': (-118.0482, 34.1643), 'Glendora': (-117.8616, 34.1360),
         'Oak Knoll junction': (-118.1268475, 34.1118506)}                 # the south end of Brendan's Oak Knoll trace, on Huntington Drive
def point(name):
    w = WHERE.get(name, 'city')
    if isinstance(w, tuple): return w, 700
    if w == 'city': c = _CITY.get(name); return (c, 2500) if c else (None, 0)
    return _PTS.get(w), 700
def gid(name): return 'PE_' + re.sub(r'\W+', '_', re.sub(r'\(.*?\)', lambda m: m.group(0), name).upper()).strip('_')
def place(name):
    p, r = point(name)
    return (p[0], p[1], 'hand', r) if p else None
ab_lines.EXT_PLACE['pe'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return gid(k[1]) if k[0] == 'pe' else _G0(k, d)
ab_lines.EXT_GID = _G()
