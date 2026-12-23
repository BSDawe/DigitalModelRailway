"""Illinois Central electric suburban service (Brendan, 18 Dec 2026): Randolph Street - Kensington - Harvey - Matteson - Richton, with the South Chicago and Blue Island
branches. Times: IC Electric Suburban Schedules No. 379, in effect September 26, 1948 (photographs of the whole folder courtesy of eBay user Eriewestend; private repo
scans/ic_suburban_1948_09/), two months after the target week: the suburban tables are not in the Official Guide. Transcribed table by table in timetables_icsub/*.py and turned
into timetables_ic/ic_s01main.csv, ic_s02sc.csv and ic_s03bi.csv by tools/icsub_gen.py. Central Standard Time as printed, shown on the Pacific clock.
Electric multiple-unit trains (kind motor). Track: the electric suburban line as its own railway beside the steam / diesel main line (Brendan: "IC electric is essentially a
parallel electric railway next to a steam/diesel line"): tools/icsub_track.py -> traces/ic/ic_electric.geojson, drawn solid as electrified (electrified.LINES) in the IC brown.
Stations: shared with the lines already on the map where they are the same station (Randolph Street, Van Buren Street, Roosevelt Road (Central Station), 53rd Street (Hyde
Park), 63rd Street (Woodlawn), Kensington, Harvey); the rest from tools/icsub_gen.py's street-grid points, put on the electric line.
Holidays: the folder runs Sunday schedules on the Fourth of July; not applied (Monday 5 July 1948 runs the weekday schedule here: to confirm)."""
import json, math, os, re
import ab_lines, ab_table, up_lines
from ab_lines import build, trace, report
from up_lines import canon
HERE = os.path.dirname(os.path.abspath(__file__))
split = up_lines.split
ab_lines.RAILS['icsub'] = dict(kind='IC', label='Illinois Central', own='ic', agency='IC', color='6B3E26', pfx='ICS')
EL = {f['properties']['name']: f['geometry']['coordinates'] for f in json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic_electric.geojson')))['features']}
PTS = json.load(open(os.path.join(HERE, 'traces', 'ic', 'icsub_points.json')))
SHARE = {'Chicago (Randolph Street), Ill.': 'IC_RANDOLPH_STREET', 'Chicago (Van Buren Street), Ill.': 'IC_VAN_BUREN_STREET',
         'Chicago (Central Station), Ill.': 'NYC_CHICAGO_CENTRAL_ILL', 'Chicago (53rd Street, Hyde Park), Ill.': 'IC_HYDE_PARK_53RD',
         'Chicago (63rd Street), Ill.': 'NYC_WOODLAWN_63D_STREET_ILL', 'Kensington, Ill.': 'NYC_KENSINGTON_ILL', 'Harvey, Ill.': 'NYC_HARVEY_ILL'}
def _proj(q, which):
    kx, ky = 111320 * math.cos(math.radians(q[1])), 110540.0; best = None
    for nm in which:
        P = EL[nm]
        for a, b in zip(P, P[1:]):
            ax, ay = (a[0] - q[0]) * kx, (a[1] - q[1]) * ky; bx, by = (b[0] - q[0]) * kx, (b[1] - q[1]) * ky; dx, dy = bx - ax, by - ay; L2 = dx * dx + dy * dy
            t = 0 if L2 == 0 else max(0, min(1, -(ax * dx + ay * dy) / L2)); d = math.hypot(ax + t * dx, ay + t * dy)
            if best is None or d < best[0]: best = (d, a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    return best
_MAP = {}
def _map(g):
    if not _MAP:
        for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines']:
            if L['key'].startswith('icsub'): continue
            for s in L['stations']: _MAP.setdefault(s['gid'], (s['lon'], s['lat']))
    return _MAP.get(g)
def place(name):
    q = PTS.get(name) or (_map(SHARE[name]) if name in SHARE else None)   # Kensington and Harvey: the stations on the map
    if not q: return None
    which = ('sc',) if name in SC_ONLY else ('bi',) if name in BI_ONLY else ('main',)
    d, x, y = _proj(q, which)
    return (x, y, 'hand', 200)
def _names(stem):
    import ab_table
    return [r['station'] for r in ab_table.load(os.path.join(HERE, 'timetables_ic', stem + '.csv'))['rows']]
SC_ONLY = set(_names('ic_s02sc')) - set(_names('ic_s01main'))
BI_ONLY = set(_names('ic_s03bi')) - set(_names('ic_s01main'))
def gid(name):
    if name in SHARE: return SHARE[name]
    n, st = split(name); return 'ICS_' + re.sub(r'\W+', '_', canon(n).upper()).strip('_')
ab_lines.EXT_PLACE['icsub'] = place
_G2 = ab_lines.EXT_GID.get
class _GS(type(ab_lines.EXT_GID)):
    def get(self, k, d=None):
        return gid(k[1]) if k[0] == 'icsub' else _G2(k, d)
ab_lines.EXT_GID = _GS(ab_lines.EXT_GID)
def _graph():
    def feed(add):
        for nm in ('main', 'sc', 'bi'): add(ab_lines._xy(EL[nm]), 1.0, 't', 'ic')
    return lambda: ab_lines.make_graph(feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:icsub'] = _graph()
TZ = ' Shown in Pacific Standard time, two hours earlier than the Central Standard time printed.'
SRC = 'Illinois Central Electric Suburban Schedules No. 379, in effect September 26, 1948 (photographs courtesy of eBay user Eriewestend)'
LINES = [('ic_s01main', 'icsub01main', 'Randolph St. – Kensington – Harvey – Matteson – Richton', ('to Richton', 'to Randolph St.')),
         ('ic_s02sc', 'icsub02sc', 'Randolph St. – 67th St. – South Chicago', ('to South Chicago', 'to Randolph St.')),
         ('ic_s03bi', 'icsub03bi', 'Randolph St. – Kensington – Blue Island', ('to Blue Island', 'to Randolph St.'))]
SPECS = [dict(key=k, rail='icsub', graph='sk:icsub', legs=[dict(csv=os.path.join('timetables_ic', stem + '.csv'))], dirs=list(dirs), short='IC Electric Suburban',
              label='Illinois Central', long=lg, src=SRC, cols=None, shift=-7200, tzrows=True, tznote=TZ, names={}, notes={}, via=(), noplace=(), force=(),
              drop=None, ends=True, realends=True) for stem, k, lg, dirs in LINES]
for _s in SPECS:                                                     # the boards name the service, not 'Motor train' (Brendan, 18 Dec 2026); a printed train name stays
    _s['names'] = {t['col']: t.get('name') or 'Illinois Central Electric' for t in ab_table.load(os.path.join(HERE, _s['legs'][0]['csv']))['trains']}
if __name__ == '__main__':
    if os.environ.get('ICSUB_DRY'):
        for s in SPECS:
            if os.environ['ICSUB_DRY'] in ('1', s['key']):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', s['key'], e)
    else:
        build(SPECS)
