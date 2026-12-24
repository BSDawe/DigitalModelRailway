"""The Erie Railroad track (a helper: erie_build.py and tools/erie_lines.py import it): Mississippi Rails KMZ from Brendan (tools/erie_import.py)
and the joins and host tracks (erie_links.geojson: Buffalo, Chicago). Same projection as prr_track; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
import ab_lines
from prr_track import _T, _I
HERE = os.path.dirname(os.path.abspath(__file__))
# yard tracks (tools/erie_import.py) cost 1.6: trains stay on the main line (Brendan, 24 Dec 2026)
FILES = [os.path.join(HERE, 'traces', 'erie', f) for f in ('erie.geojson', 'erie_links.geojson')]
COST = {'20': 1.0, '21': 60.0}     # Corning: the new route north of the river is of about 1952
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add):
    NAMES.clear()
    for f in features():
        g = f['geometry']; p = f['properties']; NAMES.append(p['name'])
        add(ab_lines._xy([q[:2] for q in g['coordinates']]), COST.get(p['name'].split('#')[-1], p.get('cost', 1.6 if p.get('yard') else 1.0)), 'b', 'est:' + p['own'] if p.get('est') else p['own'])
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'erie_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
