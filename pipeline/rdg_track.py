"""The Reading's track (a helper: rdg_build.py and tools/rdg_lines.py import it): Brendan's Mississippi Rails KMZ (tools/rdg_import.py), his Baltimore & Ohio piece in Philadelphia, Claude's joins (rdg_links.geojson)
and the Central R.R. of N.J. (tools/cnj_import.py), Bound Brook - Communipaw. Same projection as prr_track; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
import ab_lines
from prr_track import _T, _I
HERE = os.path.dirname(os.path.abspath(__file__))
FILES = [os.path.join(HERE, 'traces', 'rdg', f) for f in ('rdg.geojson', 'rdg_links.geojson', 'brendan_bo_philadelphia.geojson', 'brendan_falls_curve.geojson', 'brendan_birdsboro_wye.geojson')] + [os.path.join(HERE, 'traces', 'cnj', 'cnj.geojson')]
COST = {'12': 6.0, '300': 6.0}                                      # the first line along Pennsylvania Avenue to Broad and Callowhill Streets: freight by 1948
NAMES = []
def features(): return [f for fn in FILES if os.path.exists(fn) for f in json.load(open(fn))['features']]
def feed(add):
    NAMES.clear()
    for f in features():
        g = f['geometry']; p = f['properties']; NAMES.append(p['name'])
        add(ab_lines._xy([q[:2] for q in g['coordinates']]), COST.get(p['name'].split('#')[-1], 1.0) if p['own'] == 'rdg' else p.get('cost', 1.0), 'b', 'est:' + p['own'] if p.get('est') else p['own'])
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'rdg_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
