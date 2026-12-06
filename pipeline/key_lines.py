"""Key System transbay trains (the Bridge Railway lines A, B, C, E and F; Brendan, 5 Dec 2026): track graphs and stop places for the ab_lines.py machinery. A helper,
imported by timetables_key/key_gen.py and key_build.py (their own processes: the projection is switched here, to a Lambert conic for the Bay Area).
Track: Brendan's Bay Bridge railway and Transbay Terminal loop (traces/key/transbay_bridge_brendan.geojson), his A connector (1st Avenue to the Dutton Avenue line) and
C extension (41st & Piedmont to Oakland Avenue); the Wikipedia 1927 Key System and SP East Bay Electric maps (traces/key/key_1927_wikipedia.geojson, CC BY-SA: the
pieces used). Trains enter the Transbay Terminal from the south side and leave round the loop (Brendan), so each route is two lines, to San Francisco ('in' graph:
the approach to the terminal) and from it ('out' graph: the loop back to the approach). Stops: timetables_key/key_places.json, made by key_gen.py (positions
approximate: placed along the route by the timetable's minutes from San Francisco, between fixed points). Stop ids KEY_<route>_<NAME>; the terminal, Yerba Buena,
Army Base and 40th & San Pablo shared."""
import json, os, re
from pyproj import Transformer
import ab_lines
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=37.5 +lat_2=38.2 +lon_0=-122.2 +lat_0=37.8 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ROUTES = 'abcef'
COLOR = 'CF3A1C'                                        # Key System orange-red (Claude's shade, kept apart from the WP's orange)
for r in ROUTES: ab_lines.RAILS['key' + r] = dict(kind='KY', label='Key System', own='key', agency='KEY', color=COLOR, pfx='KEY' + r.upper())
_tr = lambda f: json.load(open(os.path.join(HERE, 'traces', 'key', f)))['features']
BR = _tr('transbay_bridge_brendan.geojson')
LOOP = [tuple(c) for c in BR[0]['geometry']['coordinates']]
TERMINAL = tuple(BR[1]['geometry']['coordinates'])       # Brendan: 37°47'20.67"N 122°23'47.89"W
def _proj(p, a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0.0, min(1.0, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / (dx * dx + dy * dy)))
    return (a[0] + t * dx, a[1] + t * dy)
JOIN = _proj(LOOP[85], LOOP[39], LOOP[40])               # where the loop comes back onto the approach
def _graph(way):
    def feed(add):
        if way == 'in': add(ab_lines._xy(LOOP[:53] + [TERMINAL]), 1.0, 'b', None)            # the approach, into the terminal from the south side
        else:
            add(ab_lines._xy(LOOP[:40] + [JOIN]), 1.0, 'b', None)
            add(ab_lines._xy([TERMINAL] + LOOP[53:] + [JOIN]), 1.0, 'b', None)              # out of the terminal round the loop
        for f in _tr('key_1927_wikipedia.geojson'): add(ab_lines._xy(f['geometry']['coordinates']), 1.3 if f['properties']['name'].startswith('SP') else 1.0, 'b', None)
        for fn in ('key_a_connector_brendan.geojson', 'key_c_extension_brendan.geojson'):
            for f in _tr(fn): add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=12, tie_each=True)
for w in ('in', 'out'): ab_lines.EXT_GRAPH['sk:key_' + w] = _graph(w)
SHARED = {'San Francisco (Transbay Terminal)': 'KEY_TRANSBAY_TERMINAL', 'Yerba Buena Island': 'KEY_YERBA_BUENA', 'Army Base': 'KEY_ARMY_BASE',
          '40th & San Pablo': 'KEY_40TH_SAN_PABLO'}
_PL = os.path.join(HERE, 'timetables_key', 'key_places.json')
PLACES = json.load(open(_PL)) if os.path.exists(_PL) else {}
for r in ROUTES:
    ab_lines.EXT_PLACE['key' + r] = (lambda r: lambda name: (*PLACES[r][name], 'hand', 120) if name in PLACES.get(r, {}) else None)(r)
def gid(r, name): return SHARED.get(name) or 'KEY_' + r.upper() + '_' + re.sub(r'[^A-Z0-9]+', '_', name.upper()).strip('_')
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return gid(k[0][3:], k[1]) if k[0].startswith('key') and len(k[0]) == 4 else _G0(k, d)
ab_lines.EXT_GID = _G()
