"""New York, New Haven & Hartford (Brendan, 21 Dec 2026): Official Guide, May 1948, pages 118 - 121, Tables 9, 10 and 11 (April 25, 1948; his images, private repo scans/og1948_nh/),
transcribed in tools/nh_gen.py (timetables_nh/*.csv): New York (Grand Central, Pennsylvania Station) - Stamford - New Haven - Hartford - Springfield, and the Stamford locals. Held: the Boston
trains (Table 1; no track east of New London yet) and the branches (Tables 12 - 16: no track yet).
Track: Brendan's Northeast Corridor file and New York pieces (traces/maritimes/nec.geojson: New Haven, the N.Y.C. from Woodlawn into Grand Central, the Hell Gate route), as the Central
Vermont's New York trains used it. Those trains are these (handoffs.py): the Ambassador Nos. 66 / 59, the Montrealer / Washingtonian Nos. 168 / 169.
Stations: Grand Central, 125th Street, Pennsylvania Station and Springfield shared; PT points are stations still in use at the same places (Claude); the rest by printed miles.
Eastern Standard Time, shown three hours earlier. July 5 is named in the tables: Monday runs the holiday service."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines, handoffs
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=40.7 +lat_2=42 +lon_0=-73 +lat_0=41.3 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['nh'] = dict(kind='NN', label='New York, New Haven & Hartford', own='nh', agency='NH', color='B5651D', pfx='NH')
G = json.load(open(os.path.join(HERE, 'traces', 'maritimes', 'nec.geojson')))
FE = [f for f in G['features'] if f['properties'].get('status', 'ok') == 'ok' and any(-74.0 < c[0] < -72.4 and 40.7 < c[1] < 42.15 for c in f['geometry']['coordinates'])]
FE += json.load(open(os.path.join(HERE, 'traces', 'nh', 'springfield_link.geojson')))['features']
PT = {'New York (Grand Central Terminal), N.Y.': (-73.97725, 40.7527), 'New York (Pennsylvania Station), N.Y.': (-73.99362, 40.75034), 'New York (125th Street), N.Y.': (-73.938876, 40.805348),
      'Springfield, Mass.': (-72.593118, 42.106276), 'Mount Vernon, N.Y.': (-73.8325, 40.9122), 'New Rochelle, N.Y.': (-73.7843, 40.9115), 'Mamaroneck, N.Y.': (-73.7361, 40.9542), 'Rye, N.Y.': (-73.6823, 40.9859),
      'Port Chester, N.Y.': (-73.6647, 41.0009), 'Greenwich, Conn.': (-73.6249, 41.0212), 'Stamford, Conn.': (-73.5422, 41.0469), 'Darien, Conn.': (-73.4729, 41.0768), 'Norwalk and South Norwalk, Conn.': (-73.4218, 41.0957),
      'Westport and Saugatuck, Conn.': (-73.3714, 41.1189), 'Bridgeport, Conn.': (-73.1871, 41.1784), 'Stratford, Conn.': (-73.1315, 41.1942), 'Milford, Conn.': (-73.0577, 41.2231), 'New Haven, Conn.': (-72.9267, 41.2977),
      'Wallingford, Conn.': (-72.8253, 41.4567), 'Meriden, Conn.': (-72.8010, 41.5389), 'Berlin, Conn.': (-72.7655, 41.6353), 'Hartford, Conn.': (-72.6815, 41.7688), 'Windsor, Conn.': (-72.6423, 41.8521)}
GID = {'New York (Grand Central Terminal), N.Y.': 'CN_NEW_YORK_GRAND_CENTRAL_N_Y', 'New York (Pennsylvania Station), N.Y.': 'CN_NEW_YORK_PENNSYLVANIA_N_Y', 'New York (125th Street), N.Y.': 'DH_NEW_YORK_125TH_STREET_N_Y',
       'Springfield, Mass.': 'CN_SPRINGFIELD_MASS'}
ab_lines.EXT_PLACE['nh'] = lambda name, own=None: (*PT[name], 'hand', 600) if name in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return _G0(k, d) if k[0] != 'nh' else GID.get(k[1]) or 'NH_' + re.sub(r'\W+', '_', k[1].replace("'", '').upper()).strip('_')
ab_lines.EXT_GID = _G()
def _feed(add):
    for f in FE: add(ab_lines._xy([c[:2] for c in f['geometry']['coordinates']]), f['properties'].get('cost', 1.0), 'b', f['properties']['own'])
ab_lines.EXT_GRAPH['sk:nh'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
ab_lines.IGNORE_DRAWN |= set(handoffs.HANDOFF) | set(handoffs.MID)
GC, PS = 'New York (Grand Central Terminal), N.Y.', 'New York (Pennsylvania Station), N.Y.'
FORCE = tuple(x for a, b in ((GC, 'New York (125th Street), N.Y.'), ('New York (125th Street), N.Y.', 'Mount Vernon, N.Y.'), (PS, 'New Rochelle, N.Y.'), (PS, 'Stamford, Conn.')) for x in ((a, b), (b, a)))
LINES = [('t009o', 'New York (Grand Central) – New Haven – Hartford – Springfield', 'to Springfield'), ('t009i', 'Springfield – Hartford – New Haven – New York (Grand Central)', 'to New York'),
         ('t009op', 'New York (Pennsylvania Station) – New Haven – Springfield', 'to Springfield'), ('t009ip', 'Springfield – New Haven – New York (Pennsylvania Station)', 'to New York'),
         ('t011o', 'New York (Grand Central) – Port Chester – Stamford – Norwalk', 'to Stamford'), ('t011i', 'Norwalk – Stamford – Port Chester – New York (Grand Central)', 'to New York')]
SPECS = [dict(key='nh_' + k, rail='nh', graph='sk:nh', legs=[dict(csv=os.path.join('timetables_nh', f'nh_{k}.csv'))], dirs=[d, d], short='NH', label='New York, New Haven & Hartford', long=lg,
              src='New York, New Haven & Hartford, Official Guide, May 1948 (Tables 9, 10 and 11, April 25, 1948)', cols=None, shift=-10800, tzrows=True,
              tznote=' Eastern Standard Time printed; shown in Pacific time, three hours earlier.', names={}, notes={}, via=(), noplace=(), force=FORCE, ends=True, realends=True) for k, lg, d in LINES]
if __name__ == '__main__':
    if os.environ.get('NH_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('nh_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'NH' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['NH', 'New York, New Haven & Hartford Railroad', 'https://en.wikipedia.org/wiki/New_York,_New_Haven_and_Hartford_Railroad', 'America/Vancouver', 'en', ''])
