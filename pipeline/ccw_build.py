"""Charles City Western Railway, Colwell - Charles City - Marble Rock (Brendan, 29 Nov 2026): Official Guide, May 1948 (table dated March, 1948),
timetables_ccw/ccw_t001.csv; electrified (1910), drawn as interurban track (owner 'ccw'), colour Claude's pick. Track: Mississippi Rails' Charles_City_Western_Ry.kmz
(traces/ccw/ccw.geojson; the Charles City spur left out). Complete for 1948 (Brendan, 29 Nov 2026): the Charles City terminal is the start of the Marble Rock
piece, with a partial loop round the city; the Colwell line joins it just east of the terminal. Colwell, Charles City and Marble Rock at the trace ends; the rest by
printed mileage.
Central time, shown on the Pacific clock."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=42.5 +lat_2=43.5 +lon_0=-92.7 +lat_0=43 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['ccw'] = dict(kind='CW', label='Charles City Western', own='ccw', agency='CCW', color='9A5B2E', pfx='CCW')
F = json.load(open(os.path.join(HERE, 'traces', 'ccw', 'ccw.geojson')))['features']
def _feed(add):
    for f in F: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'est' if f['properties'].get('est') else None)   # est: a straight link, drawn dashed
ab_lines.EXT_GRAPH['sk:ccw'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_g = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
ENDS = {'colwell': _g['Charles City to Colwell IA'][-1], 'marble rock': _g['Charles City IA to Marble Rock IA'][-1], 'charles city': _g['Charles City IA to Marble Rock IA'][0]}   # Charles City: the terminal at the start of the Marble Rock piece (Brendan, 29 Nov 2026)
def place(name):
    k = name.split(',')[0].lower()
    return (ENDS[k][0], ENDS[k][1], 'piece end', 300) if k in ENDS else None
ab_lines.EXT_PLACE['ccw'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('CCW_' + k[1].split(',')[0].upper().replace(' ', '_').replace('-', '_') + '_IA') if k[0] == 'ccw' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='ccw', rail='ccw', graph='sk:ccw', legs=[dict(csv='timetables_ccw/ccw_t001.csv')], dirs=['to Marble Rock', 'to Colwell'], short='CCW', long='Colwell – Charles City – Marble Rock',
         src='Charles City Western Railway (Official Guide, May 1948)', cols=None, shift=-7200, tzrows=True, tznote=' Central Standard Time printed; shown in Pacific time, two hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('CCW_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'ccw']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'CCW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['CCW', 'Charles City Western Railway', 'https://en.wikipedia.org/wiki/Charles_City_Western_Railway', 'America/Vancouver', 'en', ''])
