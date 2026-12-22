"""New York, Ontario & Western (Brendan, 22 Dec 2026): Official Guide, tables dated April 25, 1948, transcribed in tools/nyow_gen.py (timetables_nyow/*.csv): Table 1 Weehawken - Walton (Nos. 11, 37,
12, 6; freight only beyond) and Table 2 Walton - Delhi (801, 802). Track: Brendan's Mississippi Rails KMZ (tools/nyow_import.py); Weehawken - Cornwall by trackage rights over the New York Central's West
Shore (the N.Y.C.'s own route and stations). Stations at the O&W Railway Historical Society's mileposts (traces/nyow/points.json). Eastern standard time, on the Pacific clock."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=41 +lat_2=43 +lon_0=-75 +lat_0=41.8 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
ab_lines.RAILS['nyow'] = dict(kind='OW', label='New York, Ontario & Western', own='nyow', agency='NYOW', color='5B4BB0', pfx='NYOW')
F = [(f['geometry']['coordinates'], 'nyow') for f in json.load(open(os.path.join(HERE, 'traces', 'nyow', 'nyow.geojson')))['features']]
V = json.load(open(os.path.join(HERE, 'viz_data.json')))
W = next(L for L in V['lines'] if L['key'] == 'nycust080'); S = {s['gid']: s for s in W['stations']}
wee, corn = S['NYC_WEEHAWKEN_N_J'], S['NYC_CORNWALL_N_Y']
F.append(([p[:2] for p in W['route'] if wee['chain'] - 1 <= p[2] <= corn['chain'] + 1500], 'nyc'))
PT = {k: tuple(v) for k, v in json.load(open(os.path.join(HERE, 'traces', 'nyow', 'points.json'))).items()}
PT['Weehawken'] = (wee['lon'], wee['lat']); PT['Cornwall'] = (corn['lon'], corn['lat'])
GID = {'Weehawken': 'NYC_WEEHAWKEN_N_J', 'Cornwall': 'NYC_CORNWALL_N_Y'}
base = lambda n: re.sub(r', N\.[JY]\.$', '', n)
ab_lines.EXT_PLACE['nyow'] = lambda name, own=None: (*PT[base(name)], 'hand', 600) if base(name) in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        return _G0(k, d) if k[0] != 'nyow' else GID.get(base(k[1])) or 'NYOW_' + re.sub(r'\W+', '_', base(k[1]).upper()).strip('_') + '_N_Y'
ab_lines.EXT_GID = _G()
def _feed(add):
    for c, own in F: add(ab_lines._xy(c), 1.0, 'b', own)
ab_lines.EXT_GRAPH['sk:nyow'] = lambda: ab_lines.make_graph(_feed, tie_end=200, tie_loose=60, tie_each=True)
def force(fn):
    R = [r['station'] for r in ab_lines.ab_table.load(os.path.join(HERE, fn))['rows']]; return tuple(p for a, b in zip(R, R[1:]) for p in ((a, b), (b, a)))      # printed to the whole mile
SRC = 'New York, Ontario & Western, Official Guide, May 1948 (table dated April 25, 1948)'
SPECS = [dict(key='nyow_' + k, rail='nyow', graph='sk:nyow', legs=[dict(csv=fn)], dirs=d, short='O&W', label='New York, Ontario & Western', long=lg, src=SRC, cols=None, shift=-10800, tzrows=True,
              tznote=' Eastern standard time printed; shown in Pacific time, three hours earlier.', names={}, notes={}, via=(), noplace=(), force=force(fn), ends=True, realends=True)
         for k, fn, lg, d in (('m', os.path.join('timetables_nyow', 'nyow_t001.csv'), 'Weehawken – Middletown – Liberty – Walton', ['to Walton', 'to Weehawken']),
                              ('d', os.path.join('timetables_nyow', 'nyow_t002.csv'), 'Walton – Delhi', ['to Delhi', 'to Walton']))]
if __name__ == '__main__':
    if os.environ.get('NYOW_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('nyow_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'NYOW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['NYOW', 'New York, Ontario & Western Railway', 'https://en.wikipedia.org/wiki/New_York,_Ontario_and_Western_Railway', 'America/Vancouver', 'en', ''])
