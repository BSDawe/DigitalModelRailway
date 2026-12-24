"""The Baltimore & Ohio's track (a helper: bo_build.py and tools/bo_lines.py import it): Brendan's Mississippi Rails KMZ (tools/bo_import.py), his Philadelphia piece, the host railways' stretches
(tools/bo_hosts.py) and Claude's joins (bo_links.geojson). Same projection as prr_track; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
import ab_lines
from prr_track import _T, _I
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(HERE, 'traces', 'bo', f) for f in ('bo.geojson', 'bo_hosts.geojson', 'bo_links.geojson')] + [os.path.join(HERE, 'traces', 'bo', f) for f in ('brendan_washington_wye.geojson', 'brendan_chicago_wye.geojson', 'brendan_cleveland_cut.geojson')] + [os.path.join(HERE, 'traces', 'rdg', 'brendan_bo_philadelphia.geojson')]
COST = {}
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add):
    NAMES.clear()
    for f in features():
        g = f['geometry']; p = f['properties']; NAMES.append(p['name'])
        add(ab_lines._xy([q[:2] for q in g['coordinates']]), COST.get(p['name'].split('#')[-1], p.get('cost', 1.0)), 'b', 'est:' + p['own'] if p.get('est') else p['own'])
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'bo_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
