"""The Pennsylvania system's track (a helper: prr_build.py and tools/prr_lines.py import it): Brendan's Mississippi Rails KMZ with his edits (tools/prr_import.py), Claude's joins (prr_links.geojson),
the Seashore Lines' Reading side (tools/prsl_import.py), Brendan's Winslow Junction and Camden traces. One graph for the P.R.R., the Long Island and the P.-R.S.L.; kept between runs in a file by the inputs' hash."""
import hashlib, json, os, pickle, tempfile
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=38.5 +lat_2=42 +lon_0=-80 +lat_0=40 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
FILES = [os.path.join(HERE, 'traces', *p) for p in (('prr', 'prr.geojson'), ('prr', 'prr_links.geojson'), ('prr', 'prr_hosts.geojson'), ('prsl', 'prsl.geojson'), ('prsl', 'prsl_links.geojson'), ('prsl', 'brendan_camden.geojson'))]
OWN = {'nylb': 'prr', 'cnj': 'prr', 'rdg': 'prr', 'wm': 'prr', 'cei': 'prr'}       # small pieces of railways not on the map yet; the New York & Long Branch was the P.R.R.'s and the Jersey Central's together
def features():
    out = []
    for fn in FILES:
        if os.path.exists(fn): out += json.load(open(fn))['features']
    return out
def feed(add):
    for f in features():
        g = f['geometry']; p = f['properties']
        for c in ([g['coordinates']] if g['type'] == 'LineString' else g['coordinates']):
            add(ab_lines._xy([q[:2] for q in c]), p.get('cost', 1.0), 'b', OWN.get(p['own'], p['own']))
def graph():
    h = hashlib.sha1(open(os.path.join(HERE, 'ab_lines.py'), 'rb').read() + open(__file__, 'rb').read())
    for fn in FILES:
        if os.path.exists(fn): h.update(open(fn, 'rb').read())
    p = os.path.join(tempfile.gettempdir(), 'prr_graph_' + h.hexdigest()[:12] + '.pkl')
    if os.path.exists(p): return pickle.load(open(p, 'rb'))
    g = ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
    pickle.dump(g, open(p, 'wb')); return g
