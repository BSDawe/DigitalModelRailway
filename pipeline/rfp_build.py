"""The Richmond, Fredericksburg & Potomac (Brendan, 28 Dec 2026), Official Guide, May 1948, pages 596 - 597 (April 25, 1948; private repo scans/og1948_rfp/): Washington - Richmond, 31 trains, in timetables_rfp/ (richmond_1948.txt, tools/rfp_gen.py).
Three lines on one track (the first two with a line for each direction, for the loop at Broad Street Station): the R.F.&P.'s own trains, the Atlantic Coast Line's (Broad Street Station) and the Seaboard's (Main Street Station), each in the colour of the railway the train goes on to, as over the Pennsylvania from New York (Brendan, 22 Dec 2026). Joined to the Pennsylvania's trains at Washington in real_ends.py, by its Table 20.
Track: traces/rfp/rfp.geojson (tools/rfp_import.py). Union Station - Potomac Yard is the Pennsylvania's, wired (Brendan, 23 Dec 2026; electrified.py). Stations between the fixed points lie by the printed miles. Run after prr_build, co_build and sou_build (shared stations)."""
import csv, json, os, re
import ab_lines, sou_track
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__)); ab_lines.TZ_SHIFT['E'] = -10800
FE = json.load(open(os.path.join(HERE, 'traces', 'rfp', 'rfp.geojson')))['features']
R = dict(rfp=('RP', 'Richmond, Fredericksburg & Potomac', 'RFP', '27527A', 'Richmond, Fredericksburg & Potomac Railroad', 'https://en.wikipedia.org/wiki/Richmond,_Fredericksburg_and_Potomac_Railroad'),      # blue: Claude's pick
         acl=('AC', 'Atlantic Coast Line', 'ACL', '7D2FA6', 'Atlantic Coast Line Railroad', 'https://en.wikipedia.org/wiki/Atlantic_Coast_Line_Railroad'), sal=('SL', 'Seaboard Air Line', 'SAL', '7F9A14', 'Seaboard Air Line Railroad', 'https://en.wikipedia.org/wiki/Seaboard_Air_Line_Railroad'))
SHARED = {'Washington (Union Station), D. C.': ('CN_WASHINGTON_UNION_D_C', (-77.006271, 38.897568)), 'Alexandria, Va.': ('CO_ALEXANDRIA_VA', (-77.0622, 38.8063)), 'Doswell, Va.': ('CO_DOSWELL_VA', (-77.45823, 37.859316)), 'Richmond (Main Street Station), Va.': ('CO_RICHMOND_MAIN_STREET_STATION_VA', (-77.429108, 37.534256))}
# the ends of the trace's pieces (Potomac Yard, Quantico, Fredericksburg); Broad Street Station by Brendan's point and trace of its loop; Ashland by Claude
ENDS = {'Potomac Yard, Va.': (-77.047882, 38.822955), 'Quantico, Va.': (-77.292748, 38.522382), 'Fredericksburg, Va.': (-77.456056, 38.298609), 'Ashland, Va.': (-77.4820, 37.7592), 'Richmond (Broad Street Station), Va.': (-77.465287, 37.561566)}
GID = {n: g for n, (g, _) in SHARED.items()} | {'Richmond (Broad Street Station), Va.': 'RFP_RICHMOND_BROAD_STREET_STATION_VA'}
_g0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return (GID.get(k[1]) or 'RFP_' + re.sub(r'[^A-Z0-9]+', '_', k[1].split(',')[0].upper()) + '_VA') if k[0] in R else _g0(k, d)
ab_lines.EXT_GID = _G()
def feed(add, side='west'):
    for f in FE:
        if f['properties'].get('side', side) != side: continue
        p = f['properties']; add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'est:' + p['own'] if p.get('est') else p['own'])
ab_lines.EXT_GRAPH['sk:rfp'] = lambda: ab_lines.make_graph(feed, tie_end=50, tie_loose=20, tie_each=True)
ab_lines.EXT_GRAPH['sk:rfpn'] = lambda: ab_lines.make_graph(lambda add: feed(add, 'east'), tie_end=50, tie_loose=20, tie_each=True)      # northbound: out of Broad Street Station by the east side of its loop; every train goes round it counterclockwise (Brendan, 29 Dec 2026)
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='rfp', agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*SHARED[name][1], 'shared station', 400) if name in SHARED else (*ENDS[name], 'piece end', 400) if name in ENDS else None
def spec(r, way=''):
    fn = f'timetables_rfp/rfp_{r}.csv'; T = ab_lines.ab_table.load(os.path.join(HERE, fn)); st = dict(rfp='Broad Street Station', acl='Broad Street Station', sal='Main Street Station')[r]
    return dict(key=('rfp' if r == 'rfp' else 'rfp_' + r) + way, rail=r, graph='sk:rfp' + way, legs=[dict(csv=fn)], dirs=['to Richmond', 'to Washington'], short=R[r][2] if r != 'rfp' else 'RF&P', label=R[r][1], long=f'Washington – Fredericksburg – Richmond ({st})',
                src='Richmond, Fredericksburg & Potomac Railroad, Official Guide, May 1948, table of April 25, 1948', cols=None if r == 'sal' else [t['col'] for t in T['trains'] if (t['dir'] == 'up') == (way == 'n')], shift=-10800, tzrows=True, tznote=' Eastern Standard Time as printed, shown in Pacific time, three hours earlier.',
                names={t['col']: t.get('name', '') for t in T['trains']}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(r) for r in R] + [spec('rfp', 'n'), spec('acl', 'n')]
    if os.environ.get('RFP_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if L['key'] not in ('rfp', 'rfp_acl', 'rfp_sal', 'rfpn', 'rfp_acln')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for _k, _l, a, _c, nm, u in R.values():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
