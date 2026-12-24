"""The Norfolk & Western track (a helper: nw_build.py and tools/nw_lines.py import it): Mississippi Rails KMZ from Brendan (tools/nw_import.py) and the host tracks and links (tools/nw_hosts.py). Same projection as prr_track; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
import ab_lines
from prr_track import _T, _I
HERE = os.path.dirname(os.path.abspath(__file__))
# spurs and wyes cost 1.6; the Burkeville - Pamplin and Phoebe - Forest cut-offs are the freight line, the Petersburg belt line too: the passenger trains went by Farmville, Lynchburg and Petersburg
FILES = [os.path.join(HERE, 'traces', 'nw', f) for f in ('nw.geojson', 'nw_links.geojson')]
COST = {'77': 3.0, '1': 1.5, '12': 4.0, '0': 3.0, '82t': 60.0, '123': 1.0}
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
    p = os.path.join(tempfile.gettempdir(), 'nw_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
