"""The Atlanta & St. Andrews Bay Railway (the Bay Line), Panama City - Cottondale - Dothan (Brendan, 18 Dec 2026): Official Guide, May 1948 (table dated January 4, 1948),
timetables_asab/asab_t001.csv; Nos. 4 and 1, daily, with the through Pullman Panama City - Atlanta (its run on over the ACL and the Central of Georgia noted, not drawn).
Track: Brendan's Atlanta__St_Andrews_Bay_FL.kmz (Mississippi Rails) and his own trace into Dothan (private repo traces/asab/; tools/asab_import.py -> traces/asab/asab.geojson).
Stations: Panama City and Dothan at the trace ends, the others at U.S. Cities points moved onto the track (by printed mileage where that fits better). Central Time printed,
shown on the Pacific clock (two hours earlier). Colour: Claude's pick (#12586E)."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=30 +lat_2=31.5 +lon_0=-85.5 +lat_0=30.7 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['asab'] = dict(kind='AS', label='Atlanta & St. Andrews Bay', own='asab', agency='ASAB', color='12586E', pfx='ASAB')
G = json.load(open(os.path.join(HERE, 'traces', 'asab', 'asab.geojson')))
def _feed(add):
    for f in G['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
ab_lines.EXT_GRAPH['sk:asab'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
PTS = {k.lower(): v for k, v in G['points'].items()}
NOPT = {'youngstown'}                                                        # stations placed by printed mileage instead of their snapped town point
def place(name):
    k = name.split(',')[0].lower()
    return (PTS[k][0], PTS[k][1], 'hand', 400) if k in PTS and k not in NOPT else None
ab_lines.EXT_PLACE['asab'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] != 'asab': return _G0(k, d)
        n, st = [x.strip() for x in k[1].split(',')]; return 'ASAB_' + n.upper().replace(' ', '_') + '_' + st.replace('.', '').upper()
ab_lines.EXT_GID = _G()
S = dict(key='asab', rail='asab', graph='sk:asab', legs=[dict(csv='timetables_asab/asab_t001.csv')], dirs=['to Dothan', 'to Panama City'], short='A&StAB',
         long='Panama City – Cottondale – Dothan', src='Atlanta & St. Andrews Bay Railway, Panama City - Dothan (Official Guide, May 1948; table dated January 4, 1948)', cols=None,
         shift=-7200, tzrows=True, tznote=' Central Time printed; shown in Pacific time, two hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('ASAB_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'asab']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'ASAB' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['ASAB', 'Atlanta & St. Andrews Bay Railway', 'https://en.wikipedia.org/wiki/Atlanta_and_St._Andrews_Bay_Railway', 'America/Vancouver', 'en', ''])
