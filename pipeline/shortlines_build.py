"""Short lines from the Official Guide, May 1948 (Brendan's images and Mississippi Rails KMZs, 4 Dec 2026): Valley & Siletz (Independence - Valsetz, Ore.),
Yreka Western (Yreka - Montague, Calif.), Virginia & Truckee (Reno - Carson City - Minden, Nev.; mixed trains only, the rest are auto stages) and California Western
(Fort Bragg - Willits, Calif.); Quincy Railroad (Quincy - Quincy Junction, on the WP) and the Tidewater
Southern (a WP subsidiary, drawn as WP; Ortega - Escalon - Modesto mixed train; Brendan, 4 Dec 2026). Timetables in timetables_shortlines/, track in traces/shortlines/. Montague, Reno and Willits share the SP station (gid). Pacific time.
Colours are Claude's picks."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=38 +lat_2=45 +lon_0=-121 +lat_0=41 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
R = {'vs': ('VS', 'Valley & Siletz', 'VS', '8A4B6E', 'Valley & Siletz Railroad', 'https://en.wikipedia.org/wiki/Valley_and_Siletz_Railroad', 'OR'),
     'yw': ('YW', 'Yreka Western', 'YW', 'B0412E', 'Yreka Western Railroad', 'https://en.wikipedia.org/wiki/Yreka_Western_Railroad', 'CA'),
     'vt': ('VT', 'Virginia & Truckee', 'VT', '3F6E6A', 'Virginia & Truckee Railway', 'https://en.wikipedia.org/wiki/Virginia_and_Truckee_Railroad', 'NV'),
     'qrr': ('QU', 'Quincy Railroad', 'QRR', 'B03A5B', 'Quincy Railroad', 'https://en.wikipedia.org/wiki/Quincy_Railroad', 'CA'),
     'tsr': ('WP', 'Tidewater Southern', 'TSR', 'EE7F2D', 'Tidewater Southern Railway', 'https://en.wikipedia.org/wiki/Tidewater_Southern_Railway', 'CA'),
     'cwr': ('CA', 'California Western', 'CWR', 'C99A1E', 'California Western Railroad', 'https://en.wikipedia.org/wiki/California_Western_Railroad', 'CA')}
SHARED = {'Montague, Calif.': ('SP_MONTAGUE_CA', (-122.5266009, 41.7281912)),     # the SP depot (Brendan); sp_lines HAND has the same point
          'Willits, Calif.': ('SP_WILLITS_CA', (-123.3506, 39.4103)),           # Willits depot (NWP; Claude, approximate); sp_lines HAND has the same point
          'Quincy Junction, Calif.': ('WP_QUINCY_JCT_CA', (-120.8898, 39.9597)),  # the WP station
          'Reno, Nev.': ('SP_RENO_NV', (-119.812208, 39.528795))}               # "at the R.R. station": the SP station
FE = {}
for k, (kind, label, agency, col, *_ ) in R.items():
    ab_lines.RAILS[k] = dict(kind=kind, label=label, own='wp' if k == 'tsr' else k, agency=agency, color=col, pfx=agency)   # the Tidewater Southern: a WP subsidiary, drawn as WP (Brendan)
    FE[k] = json.load(open(os.path.join(HERE, 'traces', 'shortlines', k + '.geojson')))['features']
    def _feed(add, k=k):
        for f in FE[k]: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    ab_lines.EXT_GRAPH['sk:' + k] = (lambda f: lambda: ab_lines.make_graph(f, tie_end=150, tie_loose=60, tie_each=True))(_feed)
def _c(k, i, j): return FE[k][i]['geometry']['coordinates'][j]
ENDS = {'vs': {'Independence, Ore.': _c('vs', 0, 0), 'Valsetz, Ore.': _c('vs', 0, -1)},
        'yw': {'Yreka, Calif.': (-122.6300, 41.7315)},                            # Yreka depot (Claude, approximate; the track runs on south of town)
        'vt': {'Carson City, Nev.': _c('vt', 0, 0), 'Minden, Nev.': _c('vt', 4, -1)},
        'qrr': {'Quincy, Calif.': _c('qrr', 1, 0)},                                 # the downtown end (piece abandoned later)
        'tsr': {'Ortega, Calif.': (-(121 + 16 / 60 + 20.73 / 3600), 37 + 54 / 60 + 16.30 / 3600),   # the Ortega place name, by the line: the old stop (Brendan, 4 Dec 2026)
                'Escalon, Calif.': (-120.9974699, 37.7971034),                             # the trace nearest the town (Claude, approximate)
                'Modesto (9th & D St.), Calif.': (-(120 + 59 / 60 + 39.79 / 3600), 37 + 38 / 60 + 2.46 / 3600)},   # 9th and D Street (Brendan, 4 Dec 2026)
        'cwr': {'Fort Bragg, Calif.': _c('cwr', 0, 0), 'Alpine, Calif.': _c('cwr', 0, -1)}}
for k in R:
    ab_lines.EXT_PLACE[k] = (lambda k: lambda name: (SHARED[name][1][0], SHARED[name][1][1], 'the SP station', 400) if name in SHARED
                             else ((ENDS[k][name][0], ENDS[k][name][1], 'piece end', 300) if name in ENDS[k] else None))(k)
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, key, d=None):
        if key[0] not in R: return _G0(key, d)
        if key[1] in SHARED: return SHARED[key[1]][0]
        return R[key[0]][2] + '_' + re.sub(r'[^A-Z0-9]+', '_', key[1].split(' (')[0].split(',')[0].upper()).strip('_') + '_' + R[key[0]][6]
ab_lines.EXT_GID = _G()
def spec(k, short, long, dirs):
    return dict(key=k, rail=k, graph='sk:' + k, legs=[dict(csv=f'timetables_shortlines/{k}_t001.csv')], dirs=dirs, short=short, long=long,
                src=f'{R[k][4]} (Official Guide, May 1948)', cols=None, shift=0, tzrows=True, tznote=' Pacific time.',
                names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
SPECS = [spec('vs', 'V&S', 'Independence – Valsetz', ['to Valsetz', 'to Independence']),
         spec('yw', 'YW', 'Yreka – Montague', ['to Montague', 'to Yreka']),
         spec('vt', 'V&T', 'Reno – Carson City – Minden', ['to Minden', 'to Reno']),
         spec('qrr', 'Quincy RR', 'Quincy – Quincy Junction', ['to Quincy Junction', 'to Quincy']),
         spec('tsr', 'Tidewater Southern', 'Ortega – Escalon – Modesto', ['to Modesto', 'to Ortega']),
         spec('cwr', 'CWR', 'Fort Bragg – Willits', ['to Willits', 'to Fort Bragg'])]
if __name__ == '__main__':
    if os.environ.get('SL_DRY'):
        for S in SPECS: rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] not in R]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for k, (kind, label, agency, col, full, url, st) in R.items():
                if not any(r[0] == agency for r in rows): csv.writer(fh).writerow([agency, full, url, 'America/Los_Angeles', 'en', ''])
