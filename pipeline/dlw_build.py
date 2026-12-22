"""Delaware, Lackawanna & Western (Brendan, 22 Dec 2026): Official Guide, pages 146 - 151 (tables dated April 25, 1948), transcribed in tools/dlw_gen.py (main line, Oswego, Utica and Bloomsburg lines) and
tools/dlw_sub_gen.py (the suburban tables). Track: Brendan's Mississippi Rails KMZ (tools/dlw_import.py); into Sunbury over the Pennsylvania by trackage rights (Brendan). The Jersey terminal is Hoboken (Brendan); Buffalo is the Lackawanna terminal the lake steamers call at
(Brendan). Stations: the points in PT, the rest by printed miles between them. Eastern standard time, on the Pacific clock."""
import csv, glob, json, os, re, sys
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=41 +lat_2=43 +lon_0=-76 +lat_0=41.8 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['dlw'] = dict(kind='DL', label='Delaware, Lackawanna & Western', own='dlw', agency='DLW', color='8B1E54', pfx='DLW')
G = json.load(open(os.path.join(HERE, 'traces', 'dlw', 'dlw.geojson')))['features'] + json.load(open(os.path.join(HERE, 'traces', 'prr', 'sunbury_whetham.geojson')))['features']   # Northumberland - Sunbury: trackage rights over the Pennsylvania (Brendan)
PT = {'Hoboken': (-74.027567, 40.734881), 'Newark': (-74.17190, 40.74750), 'Brick Church': (-74.21900, 40.76560), 'Summit': (-74.35770, 40.71670), 'Morristown': (-74.47420, 40.79750), 'Dover': (-74.55560, 40.88350),
      'Boonton': (-74.40770, 40.90360), 'Netcong': (-74.70760, 40.89790), 'Hackettstown': (-74.83470, 40.85190), 'Delaware': (-75.057929, 40.882120), 'Portland': (-75.09400, 40.92100), 'East Stroudsburg': (-75.18050, 40.99900),
      'Scranton': (-75.65770, 41.40820), 'Binghamton': (-75.91080, 42.10320), 'Elmira': (-76.80300, 42.09400), 'Buffalo': (-78.877172, 42.873842), 'Syracuse': (-76.15400, 43.04650), 'Oswego': (-76.51500, 43.45400),
      'Montclair': (-74.213947, 40.812330), 'Roseville Avenue': (-74.19083, 40.75461), 'Gladstone': (-74.666802, 40.720595), 'Denville': (-74.48340, 40.88379), 'Washington': (-74.968333, 40.758333), 'Newton': (-74.74800, 41.05400), 'Branchville': (-74.748699, 41.147430),
      'Utica': (-75.223268, 43.104864), 'Kingston': (-75.89600, 41.26400), 'Northumberland': (-76.796800, 40.887220), 'Sunbury': (-76.79480, 40.86220)}
GID = {'Buffalo': 'PORT_BUFFALO_LACKAWANNA_DEPOT', 'Utica': 'NYC_UTICA_N_Y'}
base = lambda n: re.sub(r', (N\.J\.|Pa\.|N\.Y\.)$', '', n)
ab_lines.EXT_PLACE['dlw'] = lambda name, own=None: (*PT[base(name)], 'hand', 1500) if base(name) in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] != 'dlw': return _G0(k, d)
        return GID.get(base(k[1])) or 'DLW_' + re.sub(r'\W+', '_', base(k[1]).upper()).strip('_') + {'N.J.': '_N_J', 'Pa.': '_PA', 'N.Y.': '_N_Y'}[k[1].rsplit(', ', 1)[1]]
ab_lines.EXT_GID = _G()
def _feed(add):
    for f in G: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', f['properties']['own'])
ab_lines.EXT_GRAPH['sk:dlw'] = lambda: ab_lines.make_graph(_feed, tie_end=110, tie_loose=110, tie_each=True)
SRC = 'Delaware, Lackawanna & Western, Official Guide, May 1948 (tables dated April 25, 1948)'
W = 'Hoboken – Scranton – Binghamton – Buffalo'
LINES = [('t001wm', W + ' (by Morristown)', 'to Buffalo'), ('t001wb', W + ' (by Boonton)', 'to Buffalo'), ('t001wo', 'Dover – Washington – Portland – Scranton – Binghamton', 'to Binghamton'), ('t001wx', 'Scranton – Binghamton (Interstate Express)', 'to Binghamton'),
         ('t001em', 'Buffalo – Binghamton – Scranton – Hoboken (by Morristown)', 'to Hoboken'), ('t001eb', 'Buffalo – Binghamton – Scranton – Hoboken (by Boonton)', 'to Hoboken'), ('t001eo', 'East Stroudsburg – Portland – Delaware', 'to Delaware'),
         ('t001ex', 'Binghamton – Scranton (Interstate Express)', 'to Scranton'), ('t008w', 'Binghamton – Syracuse – Oswego', 'to Oswego'), ('t008e', 'Oswego – Syracuse – Binghamton', 'to Binghamton'),
         ('t010w', 'Binghamton – Norwich – Utica', 'to Utica'), ('t010e', 'Utica – Norwich – Binghamton', 'to Binghamton'), ('t011w', 'Scranton – Kingston – Northumberland – Sunbury', 'to Sunbury'), ('t011e', 'Sunbury – Northumberland – Kingston – Scranton', 'to Scranton'),
         ('t003w', 'Hoboken – Boonton – Dover – Washington', 'to Washington'), ('t003e', 'Washington – Dover – Boonton – Hoboken', 'to Hoboken'), ('t003ws', 'Hoboken – Boonton – Netcong – Branchville', 'to Branchville'),
         ('t003es', 'Branchville – Netcong – Boonton – Hoboken', 'to Hoboken'), ('t006ws', 'Hoboken – Morristown – Netcong – Branchville', 'to Branchville'), ('t004w', 'Hoboken – Montclair', 'to Montclair'), ('t004e', 'Montclair – Hoboken', 'to Hoboken'),
         ('t006w', 'Hoboken – Morristown – Dover', 'to Dover'), ('t006e', 'Dover – Morristown – Hoboken', 'to Hoboken'), ('t017w', 'Hoboken – Summit – Gladstone', 'to Gladstone'), ('t017e', 'Gladstone – Summit – Hoboken', 'to Hoboken')]
class _N(dict):                                                    # motor trains keep no name of their own (as the N.Y.C.'s electric trains)
    def __init__(self, fn): super().__init__((t['col'], '') for t in ab_lines.ab_table.load(os.path.join(HERE, fn))['trains'] if t['kind'] == 'motor')
def spec(k, long, d, force=()):
    return dict(key='dlw_' + k, rail='dlw', graph='sk:dlw', legs=[dict(csv=os.path.join('timetables_dlw', f'dlw_{k}.csv'))], dirs=[d, d], short='DL&W', label='Delaware, Lackawanna & Western', long=long, src=SRC, cols=None,
                shift=-10800, tzrows=True, tznote=' Eastern standard time printed; shown in Pacific time, three hours earlier.', names=_N(os.path.join('timetables_dlw', f'dlw_{k}.csv')), notes={}, via=(), noplace=(), force=force, ends=True, realends=True)
_A = lambda *p: tuple(q for a, b in p for q in ((a, b), (b, a)))
MD = _A(('Morristown, N.J.', 'Dover, N.J.'), ('Denville, N.J.', 'Dover, N.J.'))
# Delaware: at its printed mile (3.4 from Portland)
FORCE = {'t001wm': MD, 't001em': MD, 't006w': MD, 't006e': MD, 't006ws': MD}
SPECS = [spec(*x, force=FORCE.get(x[0], ())) for x in LINES]
if __name__ == '__main__':
    if os.environ.get('DLW_DRY'):
        for s in SPECS:
            if os.environ['DLW_DRY'] in ('1', s['key'][4:]): rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('dlw_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'DLW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['DLW', 'Delaware, Lackawanna & Western Railroad', 'https://en.wikipedia.org/wiki/Delaware,_Lackawanna_and_Western_Railroad', 'America/Vancouver', 'en', ''])
