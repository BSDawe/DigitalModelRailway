"""The Santa Fe track (a helper: atsf_build.py and tools/atsf_lines.py import it): Mississippi Rails KMZ from Brendan (tools/atsf_import.py) and the host tracks and links (tools/atsf_hosts.py). Kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=32.5 +lat_2=40.5 +lon_0=-104 +lat_0=36.5 +datum=WGS84 +units=m +no_defs'       # Chicago - San Diego: its own projection, set for ab_lines too (this module goes in after prr_track)
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
# spurs cost 1.6; the later alignments 60
FILES = [os.path.join(HERE, 'traces', 'atsf', f) for f in ('atsf.geojson', 'atsf_links.geojson')] + [os.path.join(HERE, 'traces', 'kcmo', 'kcmo.geojson')]       # and the Kansas City, Mexico y Oriente (tools/kcmo_import.py)
COST = {'320t': 60.0, '161t': 60.0, '181t': 60.0, '182t': 60.0}
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add):
    NAMES.clear()
    for f in features():
        g = f['geometry']; p = f['properties']; NAMES.append(p['name'])
        add(list(zip(*_T.transform(*zip(*[q[:2] for q in g['coordinates']])))), COST.get(p['name'].split('#')[-1], p.get('cost', 1.6 if p.get('yard') else 1.0)), 'b', 'est:' + p['own'] if p.get('est') else p['own'])
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'atsf_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
