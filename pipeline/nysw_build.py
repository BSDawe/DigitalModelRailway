"""New York, Susquehanna & Western (Brendan, 21 Dec 2026): Official Guide, tables dated April 25, 1948 (his images; private repo scans/og1948_nysw/), transcribed in
tools/nysw_gen.py (timetables_nysw/*.csv). Track: Brendan's Mississippi Rails KMZ (tools/nysw_import.py), then the Erie Railroad Croxton - Jersey City (Pavonia Terminal; Brendan's
traces, 21 Dec 2026). Stations: anchors at published points on the track (North Bergen, Hackensack, Paterson (Broadway), Hawthorne, North Hawthorne: Wikipedia), Susquehanna Transfer at Brendan's point (21 Dec 2026),
Ridgefield Park shared with the West Shore (a joint station), the ends of the traces (Butler, Paterson City); the rest by printed miles, which fit the track to about 0.1 mile.
Eastern DAYLIGHT Saving time as printed: shown on the Pacific (standard) clock, four hours earlier. Holidays are named in the table (July 5): Monday runs the holiday service."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=40 +lat_2=42 +lon_0=-74.2 +lat_0=40.9 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -14400                                         # Eastern Daylight to Pacific Standard
ab_lines.RAILS['nysw'] = dict(kind='SQ', label='New York, Susquehanna & Western', own='nysw', agency='NYSW', color='B58900', pfx='NYSW')
G = json.load(open(os.path.join(HERE, 'traces', 'nysw', 'nysw.geojson')))
G['features'] += json.load(open(os.path.join(HERE, 'traces', 'erie', 'erie_jersey_city.geojson')))['features']
TR = {f['properties']['name']: f['geometry']['coordinates'] for f in G['features']}
PT = {'Jersey City': tuple(TR['Jersey City track 1'][-1]), 'Susquehanna Transfer': (-74.041889, 40.776306), 'North Bergen': (-74.03988, 40.77942), 'Ridgefield Park': (-74.02756, 40.85522),
      'Hackensack': (-74.04282, 40.88388), 'Paterson (Broadway)': (-74.15454, 40.91711), 'Paterson City (Straight St.)': tuple(TR['Paterson NJ abandoned'][-1]),
      'Riverside': (-74.15397, 40.93691), 'Hawthorne': (-74.15399, 40.94916), 'North Hawthorne': (-74.15416, 40.95844), 'Butler': tuple(TR['Hawthorne NJ to Butler NJ'][0])}
GID = {'Jersey City': 'ERIE_JERSEY_CITY_N_J', 'Ridgefield Park': 'NYC_RIDGEFIELD_PARK_N_J'}
base = lambda n: re.sub(r', N\.J\.$', '', n)
ab_lines.EXT_PLACE['nysw'] = lambda name, own=None: (*PT[base(name)], 'hand', 600) if base(name) in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        return _G0(k, d) if k[0] != 'nysw' else GID.get(base(k[1])) or 'NYSW_' + re.sub(r'\W+', '_', base(k[1]).upper()).strip('_') + '_N_J'
ab_lines.EXT_GID = _G()
def _feed(add):
    for f in G['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', f['properties']['own'])
ab_lines.EXT_GRAPH['sk:nysw'] = lambda: ab_lines.make_graph(_feed, tie_end=60, tie_loose=60, tie_each=True)
# the NYS&W runs beside the West Shore (Little Ferry - Ridgefield Park) on its own track: draw it, whatever other railway's line is close by
ab_lines.IGNORE_DRAWN |= {L['key'] for L in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines'] if not L['key'].startswith('nysw_')}
LINES = [('w1', 'Pavonia Terminal – Hackensack – Paterson – Butler', 'to Butler'), ('w2', 'Pavonia Terminal – Paterson City – North Hawthorne – Butler', 'to Butler'),
         ('w3', 'Susquehanna Transfer – Hackensack – Paterson City', 'to Paterson City'), ('e1', 'Butler – Paterson – Hackensack – Pavonia Terminal', 'to Pavonia Terminal'),
         ('e2', 'Butler – North Hawthorne – Paterson City – Pavonia Terminal', 'to Pavonia Terminal'), ('e3', 'Paterson City – Hackensack – Susquehanna Transfer', 'to Susquehanna Transfer')]
A = lambda x: x + ', N.J.'
FORCE = tuple((A(a), A(b)) for p in (('Jersey City', 'Susquehanna Transfer'), ('Paterson (Broadway)', 'Paterson City (Straight St.)'), ('Paterson City (Straight St.)', 'Riverside'),
              ('Paterson City (Straight St.)', 'Hawthorne'), ('Susquehanna Transfer', 'North Bergen')) for a, b in (p, p[::-1]))
def _unnamed(k):   # the motor trains keep no name (not "Motor train")
    return {t['col']: '' for t in ab_lines.ab_table.load(os.path.join(HERE, 'timetables_nysw', f'nysw_{k}.csv'))['trains'] if t['kind'] == 'motor'}
SPECS = [dict(key='nysw_' + k, rail='nysw', graph='sk:nysw', legs=[dict(csv=os.path.join('timetables_nysw', f'nysw_{k}.csv'))], dirs=[d, d], short='NYS&W', label='New York, Susquehanna & Western',
              long=lg, src='New York, Susquehanna & Western, Official Guide, May 1948 (tables dated April 25, 1948)', cols=None, shift=-14400, tzrows=True,
              tznote=' Eastern Daylight Saving time printed; shown in Pacific (standard) time, four hours earlier.', names=_unnamed(k), notes={}, via=(), noplace=(), force=FORCE, ends=True, realends=True)
         for k, lg, d in LINES]
if __name__ == '__main__':
    if os.environ.get('NYSW_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('nysw_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        # Pavonia is the Erie's terminal, the NYS&W a tenant
        N0, N1 = 'New York, Susquehanna & Western station', 'Erie Railroad station (the Erie\'s Jersey City terminal), also served by New York, Susquehanna & Western'
        V = json.load(open(vp))
        for L in V['lines']:
            if L['key'].startswith('nysw_'):                             # close the short gap in the Erie's colour where its two traces meet
                E = sorted((g for g in L['segments'] if g['owner'] == 'erie'), key=lambda g: g['a'])
                for g, h in zip(E, E[1:]):
                    if 0 < h['a'] - g['b'] < 100: g['b'] = h['a']
            for s in L['stations']:
                if L['key'].startswith('nysw_') and s.get('gid') == GID['Jersey City']: s['note'] = N1
        open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        sp = os.path.join(HERE, 'gtfs', 'stops.txt'); R = [r for r in csv.reader(open(sp)) if r]
        for r in R:
            if r[0] == GID['Jersey City']: r[4] = N1
        with open(sp, 'w', newline='') as fh: csv.writer(fh, lineterminator='\n').writerows(R)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'NYSW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['NYSW', 'New York, Susquehanna & Western Railroad', 'https://en.wikipedia.org/wiki/New_York,_Susquehanna_and_Western_Railway', 'America/Vancouver', 'en', ''])
