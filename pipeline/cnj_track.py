"""The Central Railroad of New Jersey's track (a helper: cnj_build.py and tools/cnj_lines.py import it): Brendan's Mississippi Rails KMZ (tools/cnj_import.py), with the New York & Long Branch (joint with the
Pennsylvania), and Claude's joins (cnj_links.geojson). Same projection as prr_track; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
import ab_lines
from prr_track import _T, _I
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(HERE, 'traces', 'cnj', f) for f in ('cnj.geojson', 'cnj_links.geojson')]
COST = {'88': 40.0}                                              # the Ashley Planes: freight; the passenger trains went round by the Back Track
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
    p = os.path.join(tempfile.gettempdir(), 'cnj_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
