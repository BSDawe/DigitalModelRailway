"""The Atlantic Coast Line's and its neighbours' track (a helper: acl_build.py and tools/acl_lines.py import it): Mississippi Rails KMZ from Brendan (tools/acl_import.py) and the host tracks and links (tools/acl_hosts.py). Kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=31 +lat_2=38 +lon_0=-86.5 +lat_0=34.5 +datum=WGS84 +units=m +no_defs'       # St. Louis - Cincinnati - New Orleans: its own projection, set for ab_lines too (this module goes in after prr_track)
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
FILES = [os.path.join(HERE, 'traces', 'acl', f) for f in ('acl.geojson', 'acl_links.geojson')]
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add, side='east'):
    NAMES.clear()
    for f in features():
        if f['properties'].get('side', side) != side: continue      # the loop at Broad Street Station, Richmond
        g = f['geometry']; p = f['properties']; NAMES.append(p['name'])
        add(list(zip(*_T.transform(*zip(*[q[:2] for q in g['coordinates']])))), p.get('cost', 1.0), 'b', ('est:' + p['own'] if p['own'] else 'est') if p.get('est') else p['own'])
def graph(side='east'):
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'acl_graph_' + h.hexdigest()[:12] + side + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(lambda add: feed(add, side), tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
