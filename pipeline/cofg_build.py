"""Central of Georgia, Dothan - Albany - Macon - Atlanta (Brendan, 18 Dec 2026): the Panama City - Atlanta through Pullman beyond the Atlanta & St. Andrews Bay (Nos. 4 and 1,
joined to the A&StAB trains at Dothan: real_ends JOINT), timetables_cofg/cofg_t001.csv from the A&StAB table (Official Guide, May 1948; dated January 4, 1948).
Track: Brendan's two Central of Georgia KMZs (Mississippi Rails; tools/cofg_import.py -> traces/cofg/cofg.geojson). Dashed (est): Dothan, the A&StAB station to the C. of Ga.
line (about 0.8 km); East Point to Atlanta Terminal Station over the Atlanta & West Point. Stations: Dothan shared with the A&StAB (its station,
as printed); Albany and Macon at the nearest track to the town points; Atlanta Terminal Station at Claude's approximate point. Colour: Claude's pick (#6B2FA0)."""
import csv, json, math, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=31 +lat_2=33.5 +lon_0=-84.5 +lat_0=32.3 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['cofg'] = dict(kind='CG', label='Central of Georgia', own='cofg', agency='CGA', color='6B2FA0', pfx='CGA')
G = json.load(open(os.path.join(HERE, 'traces', 'cofg', 'cofg.geojson')))
ALLP = [p for f in G['features'] for p in f['geometry']['coordinates']]
def snap(q):
    kx = math.cos(math.radians(q[1])); return tuple(min(ALLP, key=lambda p: ((p[0] - q[0]) * kx) ** 2 + (p[1] - q[1]) ** 2))
DOTHAN = tuple(json.load(open(os.path.join(HERE, 'traces', 'asab', 'asab.geojson')))['points']['Dothan'])
ATLANTA = (-84.397529, 33.753066)      # Atlanta Terminal Station: the Southern's track beside Brendan's point (-84.396631, 33.753272; 29 Dec 2026)
EASTPOINT = (-84.4401736, 33.6827419)                               # the north end of the KMZ's Griffin - East Point line
PTS = {'dothan': DOTHAN, 'albany': snap((-84.1557, 31.5785)), 'macon': snap((-83.6262, 32.8338)), 'atlanta': ATLANTA}
LINKS = [[DOTHAN, snap(DOTHAN)]]
AWP = [list(EASTPOINT)] + json.load(open(os.path.join(HERE, 'traces', 'wpr', 'eastpoint_atlanta.json'))) + [list(ATLANTA)]      # over the Atlanta & West Point (V565)
def _feed(add):
    for f in G['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    for c in LINKS: add(ab_lines._xy(c), 1.0, 'b', 'est')
    add(ab_lines._xy(AWP), 1.0, 'b', 'wpr')
ab_lines.EXT_GRAPH['sk:cofg'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
def place(name):
    k = name.split(',')[0].lower(); return (PTS[k][0], PTS[k][1], 'hand', 400) if k in PTS else None
ab_lines.EXT_PLACE['cofg'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] != 'cofg': return _G0(k, d)
        n, st = [x.strip() for x in k[1].split(',')]
        return 'ASAB_DOTHAN_ALA' if n == 'Dothan' else 'CGA_' + n.upper().replace(' ', '_') + '_' + st.replace('.', '').upper()
ab_lines.EXT_GID = _G()
S = dict(key='cofg', rail='cofg', graph='sk:cofg', legs=[dict(csv='timetables_cofg/cofg_t001.csv')], dirs=['to Atlanta', 'to Dothan'], short='C of Ga',
         long='Dothan – Albany – Macon – Atlanta', src='Central of Georgia: the Panama City - Atlanta through Pullman, from the Atlanta & St. Andrews Bay table (Official Guide, May 1948; dated January 4, 1948)',
         cols=None, shift=-10800, tzrows=True, tznote=' Eastern Time printed (Dothan Central); shown in Pacific time.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True)
if __name__ == '__main__':
    if os.environ.get('COFG_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'cofg']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'CGA' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['CGA', 'Central of Georgia Railway', 'https://en.wikipedia.org/wiki/Central_of_Georgia_Railway', 'America/Vancouver', 'en', ''])
