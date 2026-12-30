"""The Gulf, Mobile & Ohio's and its neighbours' track (a helper: gmo_build.py and tools/gmo_lines.py import it): Mississippi Rails KMZ from Brendan (tools/gmo_import.py) and the host tracks and links (tools/gmo_hosts.py). Kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=31 +lat_2=38 +lon_0=-86.5 +lat_0=34.5 +datum=WGS84 +units=m +no_defs'       # St. Louis - Cincinnati - New Orleans: its own projection, set for ab_lines too (this module goes in after prr_track)
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
FILES = [os.path.join(HERE, 'traces', 'gmo', f) for f in ('gmo.geojson', 'gmo_links.geojson')]
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add, side=None):
    NAMES.clear()
    for f in features():
        if side and f['properties'].get('side', side) != side: continue      # 'merchants': the trains over the Merchants Bridge; 'other': the rest; None (the tools): all
        g = f['geometry']; p = f['properties']; NAMES.append(p['name']); C = g['coordinates']
        if side == 'merchants' and p['name'].endswith('#G0'): C = [q for q in C if q[1] > 38.7014]      # the Alton south of the junction near Granite City goes to the Eads Bridge
        add(list(zip(*_T.transform(*zip(*[q[:2] for q in C])))), p.get('cost', 1.0), 'b', ('est:' + p['own'] if p['own'] else 'est') if p.get('est') else p['own'])
def graph(side=None):
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'gmo_graph_' + h.hexdigest()[:12] + str(side) + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(lambda add: feed(add, side), tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
