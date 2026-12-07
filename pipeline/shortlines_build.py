"""Short lines from the Official Guide, May 1948 (Brendan's images and Mississippi Rails KMZs, 4 Dec 2026): Valley & Siletz (Independence - Valsetz, Ore.),
Yreka Western (Yreka - Montague, Calif.), Virginia & Truckee (Reno - Carson City - Minden, Nev.; mixed trains only, the rest are auto stages) and California Western
(Fort Bragg - Willits, Calif.); Quincy Railroad (Quincy - Quincy Junction, on the WP) and the Tidewater
Southern (a WP subsidiary, drawn as WP; Ortega - Escalon - Modesto mixed train; Brendan, 4 Dec 2026). Timetables in timetables_shortlines/, track in traces/shortlines/. Montague, Reno and Willits share the SP station (gid). Pacific time.
Added 5 Dec 2026 (Brendan's images and KMZs, the first U.S. railways of the Official Guide's alphabetical list): Tucson, Cornelia & Gila Bend (Ajo - Gila, Ariz., mixed; Gila
shares the SP station; Mountain time), Manistee & Northeastern (Manistee - Kaleva - Traverse City and the Northport and Cedar City branches, Mich.; Eastern time), Manchester &
Oneida (Manchester - Oneida, Ia.; Oneida shares the Milwaukee Road station; Central time), Stewartstown (New Freedom - Stewartstown, Pa., the mixed train only; Eastern time).
Times are entered as printed (tz column) and moved to the Pacific clock. Track pieces with an 'own' property (tools/shortlines_import.py EXTRA) are another railway's track.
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
     'cwr': ('CA', 'California Western', 'CWR', 'C99A1E', 'California Western Railroad', 'https://en.wikipedia.org/wiki/California_Western_Railroad', 'CA'),
     'tcgb': ('TG', 'Tucson, Cornelia & Gila Bend', 'TCGB', 'B8692E', 'Tucson, Cornelia & Gila Bend Railroad', 'https://en.wikipedia.org/wiki/Tucson,_Cornelia_and_Gila_Bend_Railroad', 'AZ'),
     'mne': ('MN', 'Manistee & Northeastern', 'MNE', '2E6B5E', 'Manistee & Northeastern Railway', 'https://en.wikipedia.org/wiki/Manistee_and_Northeastern_Railroad', 'MI'),
     'mo': ('MO', 'Manchester & Oneida', 'MO', 'A8324F', 'Manchester & Oneida Railway', 'https://en.wikipedia.org/wiki/Manchester_and_Oneida_Railway', 'IA'),
     'ssr': ('ST', 'Stewartstown Railroad', 'SSR', '4F6D2A', 'Stewartstown Railroad', 'https://en.wikipedia.org/wiki/Stewartstown_Railroad', 'PA'),
     'bar': ('AR', 'Bangor & Aroostook', 'BAR', '3A5FA0', 'Bangor & Aroostook Railroad', 'https://en.wikipedia.org/wiki/Bangor_and_Aroostook_Railroad', 'ME'),   # B&A blue: Claude's pick
     'sjlc': ('SJ', 'St. Johnsbury and Lake Champlain', 'SJLC', 'B8901C', 'St. Johnsbury and Lake Champlain Railroad', 'https://en.wikipedia.org/wiki/St._Johnsbury_and_Lake_Champlain_Railroad', 'VT'),   # a Boston & Maine subsidiary in 1948 (Brendan): drawn as B&M
     'bml': ('BF', 'Belfast & Moosehead Lake', 'BML', 'A0522D', 'Belfast & Moosehead Lake Railroad Company', 'https://en.wikipedia.org/wiki/Belfast_and_Moosehead_Lake_Railroad', 'ME')}   # sienna: Claude's pick
TZ = {'tcgb': 'America/Phoenix', 'mne': 'America/Detroit', 'mo': 'America/Chicago', 'ssr': 'America/New_York', 'bar': 'America/New_York', 'sjlc': 'America/New_York', 'bml': 'America/New_York'}    # feed agency time zones (the rest Pacific)
ab_lines.TZ_SHIFT['E'] = -10800                                    # Eastern time printed: three hours earlier on the Pacific clock (ab_table knows P, M, C)
TIE = {'mne': 300}                                                 # the Provemont branch starts 230 m off the main line at Solon
# M&NE Kaleva - Traverse City runs over the Chesapeake & Ohio (Mississippi Rails trace, sent by Brendan 5 Dec 2026), drawn in C&O colour (own 'co', Claude's pick of shade)
SHARED = {'Montague, Calif.': ('SP_MONTAGUE_CA', (-122.5266009, 41.7281912)),     # the SP depot (Brendan); sp_lines HAND has the same point
          'Willits, Calif.': ('SP_WILLITS_CA', (-123.3506, 39.4103)),           # Willits depot (NWP; Claude, approximate); sp_lines HAND has the same point
          'Quincy Junction, Calif.': ('WP_QUINCY_JCT_CA', (-120.8898, 39.9597)),  # the WP station
          'Reno, Nev.': ('SP_RENO_NV', (-119.812208, 39.528795)),               # "at the R.R. station": the SP station
          'Gila, Ariz.': ('SP_GILA_AZ', (-112.725702, 32.944401)),              # the SP station (sp_build's point)
          'Oneida, Iowa': ('MILW_ONEIDA_IA', (-91.35551, 42.546139)),
          'Bangor, Me.': ('MEC_BANGOR_ME', (-68.76698, 44.79889)),            # Bangor Union Station (Maine Central): the B&A trains run in over the Maine Central
          'Brownville Junction, Me.': ('CP_BROWNVILLE_JUNCTION', (-69.06012, 45.34972))}   # the CP junction (B&A: freight service only, no calls)          # the Milwaukee Road station (milw_build's point); the CGW crossed there too
FE = {}
for k, (kind, label, agency, col, *_ ) in R.items():
    ab_lines.RAILS[k] = dict(kind=kind, label=label, own={'tsr': 'wp', 'sjlc': 'bm'}.get(k, k), agency=agency, color=col, pfx=agency)   # the Tidewater Southern: a WP subsidiary, drawn as WP (Brendan); the St. J. & L.C. a B&M subsidiary, drawn as B&M (Brendan, 7 Dec 2026)
    FE[k] = json.load(open(os.path.join(HERE, 'traces', 'shortlines', k + '.geojson')))['features']
    def _feed(add, k=k):
        for f in FE[k]: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', f['properties'].get('own'))
    ab_lines.EXT_GRAPH['sk:' + k] = (lambda f, te: lambda: ab_lines.make_graph(f, tie_end=te, tie_loose=60, tie_each=True))(_feed, TIE.get(k, 150))
def _c(k, i, j): return FE[k][i]['geometry']['coordinates'][j]
ENDS = {'vs': {'Independence, Ore.': _c('vs', 0, 0), 'Valsetz, Ore.': _c('vs', 0, -1)},
        'yw': {'Yreka, Calif.': (-122.6300, 41.7315)},                            # Yreka depot (Claude, approximate; the track runs on south of town)
        'vt': {'Carson City, Nev.': _c('vt', 0, 0), 'Minden, Nev.': _c('vt', 4, -1)},
        'qrr': {'Quincy, Calif.': _c('qrr', 1, 0)},                                 # the downtown end (piece abandoned later)
        'tsr': {'Ortega, Calif.': (-(121 + 16 / 60 + 20.73 / 3600), 37 + 54 / 60 + 16.30 / 3600),   # the Ortega place name, by the line: the old stop (Brendan, 4 Dec 2026)
                'Escalon, Calif.': (-120.9974699, 37.7971034),                             # the trace nearest the town (Claude, approximate)
                'Modesto (9th & D St.), Calif.': (-(120 + 59 / 60 + 39.79 / 3600), 37 + 38 / 60 + 2.46 / 3600)},   # 9th and D Street (Brendan, 4 Dec 2026)
        'cwr': {'Fort Bragg, Calif.': _c('cwr', 0, 0), 'Alpine, Calif.': _c('cwr', 0, -1)},
        'tcgb': {'Ajo, Ariz.': _c('tcgb', 0, 0)},                                  # the trace end in Ajo (Claude: the depot, approximate)
        'mne': {'Manistee (River St.), Mich.': _c('mne', 0, 0),                    # the trace end (Claude, approximate: River Street station wanted)
                'Kaleva, Mich.': (-86.01197375637108, 44.375022122931256),          # the C&O / M&NE crossing (Claude: the station there, approximate)
                'Traverse City, Mich.': _c('mne', 0, -1),                          # the trace end (printed: the C&O station; Claude, approximate)
                "Hatch's, Mich.": _c('mne', 1, 0), 'Northport, Mich.': _c('mne', 1, -1),
                'Solon, Mich.': (-85.7622469108093, 44.80836507455414),             # the main line at the Provemont branch
                'Cedar City, Mich.': (-85.79294409809815, 44.84819920931114)},      # the Provemont branch nearest Cedar (Claude, approximate)
        'mo': {'Manchester, Iowa': _c('mo', 0, 0)},
        'ssr': {'New Freedom, Pa.': _c('ssr', 0, 0), 'Stewartstown, Pa.': _c('ssr', 0, -1)},
        'bml': {'Burnham Junction, Me.': _c('bml', 0, 0), 'Belfast, Me.': _c('bml', 0, -1)},   # Mississippi Rails piece ends (Claude)
        'sjlc': {'St. Johnsbury, Vt.': _c('sjlc', 0, 0), 'Hardwick, Vt.': _c('sjlc', 1, -1), 'Morrisville, Vt.': _c('sjlc', 2, -1), 'Johnson, Vt.': _c('sjlc', 3, -1),
                 'Swanton, Vt.': (-73.143453, 44.919926)},   # Swanton: 39.7 printed miles along the Johnson - Maquam piece (Claude)   # Mississippi Rails piece ends (Claude)
        'bar': {'Northern Maine Junction, Me.': _c('bar', 25, -1),                 # Brendan's connecting track, its B&A end
                'Brownville, Me.': _c('bar', 5, -1), 'Houlton, Me.': _c('bar', 11, -1), 'Caribou, Me.': _c('bar', 12, -1), 'Limestone, Me.': _c('bar', 8, -1),
                'Phair, Me.': _c('bar', 13, 0), 'Fort Fairfield, Me.': _c('bar', 13, -1), 'Oakfield, Me.': _c('bar', 14, 0), 'Van Buren, Me.': _c('bar', 15, -1),
                'Fort Kent, Me.': _c('bar', 17, -1), 'St. Francis, Me.': _c('bar', 19, -1), 'Squa Pan, Me.': _c('bar', 20, 0), 'Stockholm, Me.': _c('bar', 20, -1),
                'Milo, Me.': _c('bar', 5, 0), 'Derby, Me.': (-68.94425476381859, 45.22721818551952),   # Milo: the Brownville piece's start; Derby: 1.4 printed miles before it (Claude)
                'Millinocket, Me.': _c('bar', 10, 0), 'East Millinocket, Me.': (-68.591217, 45.629169),   # 9.2 printed miles along the Medway line (Claude)
                'Greenville, Me.': _c('bar', 4, -1)}}   # Mississippi Rails piece ends (Claude: the stations there, approximate)
for k in R:
    ab_lines.EXT_PLACE[k] = (lambda k: lambda name: (SHARED[name][1][0], SHARED[name][1][1], 'the SP station' if SHARED[name][0].startswith('SP_') else 'the junction station', 400) if name in SHARED
                             else ((ENDS[k][name][0], ENDS[k][name][1], 'piece end', 300) if name in ENDS[k] else None))(k)
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, key, d=None):
        if key[0] not in R: return _G0(key, d)
        if key[1] in SHARED: return SHARED[key[1]][0]
        return R[key[0]][2] + '_' + re.sub(r'[^A-Z0-9]+', '_', key[1].split(' (')[0].split(',')[0].upper()).strip('_') + '_' + R[key[0]][6]
ab_lines.EXT_GID = _G()
TZNOTE = {'tcgb': ' Mountain time as printed (shown an hour earlier, on the Pacific clock).', 'mo': ' Central time as printed (shown two hours earlier, on the Pacific clock).',
          'bml': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'sjlc': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'bar': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).',
          'mne': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).', 'ssr': ' Eastern Standard time as printed (shown three hours earlier, on the Pacific clock).'}
def spec(k, short, long, dirs, rail=None, csv_='t001'):
    rail = rail or k
    return dict(key=k, rail=rail, graph='sk:' + rail, legs=[dict(csv=f'timetables_shortlines/{rail}_{csv_}.csv')], dirs=dirs, short=short, long=long,
                src=f'{R[rail][4]} (Official Guide, May 1948)', cols=None, shift=0, tzrows=True, tznote=TZNOTE.get(rail, ' Pacific time.'),
                names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
SPECS = [spec('vs', 'V&S', 'Independence – Valsetz', ['to Valsetz', 'to Independence']),
         spec('yw', 'YW', 'Yreka – Montague', ['to Montague', 'to Yreka']),
         spec('vt', 'V&T', 'Reno – Carson City – Minden', ['to Minden', 'to Reno']),
         spec('qrr', 'Quincy RR', 'Quincy – Quincy Junction', ['to Quincy Junction', 'to Quincy']),
         spec('tsr', 'Tidewater Southern', 'Ortega – Escalon – Modesto', ['to Modesto', 'to Ortega']),
         spec('cwr', 'CWR', 'Fort Bragg – Willits', ['to Willits', 'to Fort Bragg']),
         spec('tcgb', 'TC&GB', 'Ajo – Gila', ['to Gila', 'to Ajo']),
         spec('mne', 'M&NE', 'Manistee – Kaleva – Traverse City', ['to Traverse City', 'to Manistee']),
         spec('mne_np', 'M&NE', 'Traverse City – Northport', ['to Northport', 'to Traverse City'], rail='mne', csv_='t002'),
         spec('mne_cc', 'M&NE', 'Traverse City – Cedar City', ['to Cedar City', 'to Traverse City'], rail='mne', csv_='t003'),
         spec('mo', 'M&O', 'Manchester – Oneida', ['to Oneida', 'to Manchester']),
         spec('ssr', 'Stewartstown RR', 'New Freedom – Stewartstown', ['to Stewartstown', 'to New Freedom']),
         spec('bar', 'B&A', 'Bangor – Houlton – Caribou – Van Buren', ['to Van Buren', 'to Bangor']),
         spec('bar_fk', 'B&A', 'Van Buren – Fort Kent', ['to Fort Kent', 'to Van Buren'], rail='bar', csv_='t002'),
         spec('bar_li', 'B&A', 'Caribou – Limestone', ['to Limestone', 'to Caribou'], rail='bar', csv_='t003'),
         spec('bar_as', 'B&A', 'Oakfield – Ashland – Fort Kent – St. Francis', ['to Fort Kent and St. Francis', 'to Oakfield'], rail='bar', csv_='t004'),
         spec('bar_sp', 'B&A', 'Squa Pan – Washburn – Van Buren', ['to Van Buren', 'to Squa Pan'], rail='bar', csv_='t005'),
         spec('bar_gv', 'B&A', 'Derby – Dover-Foxcroft – Greenville', ['to Greenville', 'to Derby'], rail='bar', csv_='t006'),
         spec('bar_ff', 'B&A', 'Phair – Fort Fairfield', ['to Fort Fairfield', 'to Phair'], rail='bar', csv_='t007'),
         spec('bar_em', 'B&A', 'Millinocket – East Millinocket', ['to East Millinocket', 'to Millinocket'], rail='bar', csv_='t009'),
         spec('sjlc', 'StJ&LC', 'St. Johnsbury – Cambridge Junction – Swanton', ['to Swanton', 'to St. Johnsbury']),
         spec('bml', 'B&ML', 'Burnham Junction – Belfast', ['to Belfast', 'to Burnham Junction'])]
if __name__ == '__main__':
    if os.environ.get('SL_DRY'):
        for S in SPECS: rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] not in {S['key'] for S in SPECS}]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for k, (kind, label, agency, col, full, url, st) in R.items():
                if not any(r[0] == agency for r in rows): csv.writer(fh).writerow([agency, full, url, TZ.get(k, 'America/Los_Angeles'), 'en', ''])
