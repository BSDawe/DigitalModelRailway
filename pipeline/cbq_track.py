"""The Burlington Lines' track (a helper: cbq_build.py and tools/cbq_lines.py import it): Mississippi Rails KMZ from Brendan (tools/cbq_import.py) and the host tracks and links (tools/cbq_hosts.py). Kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=35 +lat_2=44 +lon_0=-98 +lat_0=40 +datum=WGS84 +units=m +no_defs'       # Chicago - Billings - Fort Worth: its own projection, set for ab_lines too (this module goes in after prr_track)
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
FILES = [os.path.join(HERE, 'traces', 'cbq', f) for f in ('cbq.geojson', 'cbq_links.geojson')]
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add):
    NAMES.clear()
    for f in features():
        g = f['geometry']; p = f['properties']; NAMES.append(p['name'])
        add(list(zip(*_T.transform(*zip(*[q[:2] for q in g['coordinates']])))), p.get('cost', 1.0), 'b', ('est:' + p['own'] if p['own'] else 'est') if p.get('est') else p['own'])
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'cbq_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
