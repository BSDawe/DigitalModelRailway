"""Cuba (Official Guide, May 1948, pages 76 - 78; Brendan's images and OSM exports, 5 Dec 2026). First build (Version 350): the tables that read cleanly.
  United Railways of Havana: Northern Line main division Havana - Matanzas - Santo Domingo - Santa Clara (urh_t001); Western Line Havana - Pinar del Rio - Guane (urh_t003);
  Southern Line Havana - Guines - Union (urh_t002a); Sagua - Santa Clara and Carreno - Cienfuegos (urh_t005b); Cienfuegos - Cruces - Santa Clara Nos. 29 / 30 (urh_t005a).
  Guantanamo & Western: San Luis - Guantanamo and Guantanamo - Boqueron (gw_t001, gw_t002; kilometres).
Not built yet (transcribed in timetables_cuba/, see its notes): the Southern Line beyond Union (urh_t002b, urh_t002c: the Alacranes / Jaguey rows do not read as one line),
the Eastern Division block (urh_t004), Nos. 23 / 24, the Batabano and Alquizar footnote services, the Consolidated Railroads of Cuba (crc_*: raw positional transcriptions to
interpret), the Hershey interurban (hershey_p78_raw.csv) and the Guantanamo Railroad (departures only).
Track: Brendan's OSM export (traces/cuba/Cuba_OSM_Export.geojson, private; rail and abandoned ways; yards, sidings and crossovers at a higher cost). Stations: the OSM place of that name
inside the line's box (towns before hamlets), else printed mileage; Havana Central Station at Brendan's point. Cuban time = U.S. Eastern Standard: shown three hours earlier.
Colours are Claude's picks."""
import csv, json, os, re, unicodedata
from pyproj import Transformer
import ab_lines, ab_table
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.environ.get('CUBA_SRC', os.path.join(HERE, 'traces', 'cuba'))
_P = '+proj=lcc +lat_1=20 +lat_2=23 +lon_0=-79 +lat_0=21.5 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800
KM = {'timetables_cuba/gw_t001.csv', 'timetables_cuba/gw_t002.csv'}         # tables printed in kilometres
_load = ab_table.load
def _load_km(fn):
    t = _load(fn)
    if os.path.relpath(fn, HERE) in KM:
        for r in t['rows']: r['mile'] = r['mile'] / 1.609344
    return t
ab_table.load = _load_km; ab_lines.ab_table.load = _load_km
AG = {'URH': ('United Railways of Havana', 'https://en.wikipedia.org/wiki/United_Railways_of_Havana_and_Regla_Warehouses'),
      'GW': ('Guantanamo & Western Railroad', 'https://en.wikipedia.org/wiki/Guantanamo_and_Western_Railroad')}
KIND = {'URH': ('UH', 'United Railways of Havana', 'urh', '8E2B3A'), 'GW': ('GW', 'Guantanamo & Western', 'gw', '3E7A6E')}
norm = lambda s: re.sub(r'[^a-z ]', '', unicodedata.normalize('NFKD', s).encode('ascii', 'ignore').decode().lower()).strip()
RANK = {'city': 0, 'town': 1, 'village': 2, 'suburb': 3, 'hamlet': 4, 'locality': 5, 'neighbourhood': 6}
PL = {}
for f in json.load(open(os.path.join(SRC, 'Cuba_OSM_Export_Placenames.geojson')))['features']:
    p = f['properties']; n = p.get('name')
    if not n or f['geometry']['type'] != 'Point' or p.get('place') not in RANK: continue
    lo, la = f['geometry']['coordinates']
    PL.setdefault(norm(n), []).append((RANK[p['place']], lo, la))
HAND = {'Havana (Central Station), Cuba': (-82.355286, 23.129673),          # Havana Central Station (Brendan, 5 Dec 2026)
        'Carreno, Cuba': (-80.8140797, 22.3521901),                       # the OSM point Carreño (isolated dwelling)
        'Cienfuegos, Cuba': (-80.4419, 22.1466)}                          # the station yard on the Cienfuegos - Santa Clara line (Claude, approximate)
ALIAS = {'union': 'union de reyes', 'sagua': 'sagua la grande', 'consolacion': 'consolacion del sur', 'salud': 'la salud', 'canas': 'las canas', 'mangas': 'paradero de mangas'}   # today's names
def finder(box):
    def f(name):
        if name in HAND: return (*HAND[name], 'hand', 400)
        n = norm(name.split(',')[0].split(' (')[0].replace('-', ' ')); n = ALIAS.get(n, n)
        c = [x for x in PL.get(n, []) if box[0] <= x[1] <= box[1] and box[2] <= x[2] <= box[3]]
        if not c: return None
        c.sort(); return (c[0][1], c[0][2], 'OSM place', 2500 if c[0][0] <= 1 else 1500)
    return f
# track
_F = [f for f in json.load(open(os.path.join(SRC, 'Cuba_OSM_Export.geojson')))['features']
      if f['properties'].get('railway') in ('rail', 'abandoned')]
def _feed(add):
    for f in _F: add(ab_lines._xy(f['geometry']['coordinates']), (1.0 if f['properties'].get('railway') == 'rail' else 1.05) * (1.3 if f['properties'].get('service') in ('yard', 'siding', 'crossover', 'alley') else 1.0), 'b', None)
ab_lines.EXT_GRAPH['sk:cuba'] = lambda: ab_lines.make_graph(_feed, tie_end=60, tie_loose=30, tie_each=False)
_G0 = ab_lines.EXT_GID.get
RAILS = {}
class _G(dict):
    def get(self, key, d=None):
        if key[0] not in RAILS: return _G0(key, d)
        return RAILS[key[0]] + '_' + re.sub(r'[^A-Z0-9]+', '_', norm(key[1].split(',')[0].split(' (')[0]).upper()).strip('_') + '_CU'
ab_lines.EXT_GID = _G()
def spec(key, ag, csv_, box, short, long, dirs, cols=None, a=None, b=None, drop=None, force=()):
    rail = 'cu_' + key; RAILS[rail] = ag
    kind, label, own, col = KIND[ag]
    ab_lines.RAILS[rail] = dict(kind=kind, label=label, own=own, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[rail] = finder(box)
    return dict(key=key, rail=rail, graph='sk:cuba', legs=[dict(csv=f'timetables_cuba/{csv_}.csv', **({'a': a, 'b': b} if a else {}))], dirs=dirs, **({'drop': drop} if drop else {}), short=short, long=long,
                src=f'{AG[ag][0]} (Official Guide, May 1948)', cols=cols, shift=0, tzrows=True,
                tznote=' Cuban time (U.S. Eastern Standard) as printed, shown three hours earlier on the Pacific clock.',
                names={}, notes={}, via=(), noplace=(), force=force, ends=True, realends=False)
SPECS = [spec('urhn', 'URH', 'urh_t001', (-82.5, -79.8, 22.2, 23.3), 'URH', 'Havana – Matanzas – Santa Clara', ['to Santa Clara', 'to Havana']),
         spec('urhw', 'URH', 'urh_t003', (-84.3, -82.2, 22.0, 23.2), 'URH', 'Havana – Pinar del Rio – Guane', ['to Guane', 'to Havana']),
         spec('urhs', 'URH', 'urh_t002a', (-82.5, -81.4, 22.6, 23.2), 'URH', 'Havana – Guines – Union', ['to Union', 'to Havana'],
              drop=['Rincon, Cuba', 'Bejucal, Cuba', 'San Felipe, Cuba', 'Duran, Cuba', 'Guara, Cuba', 'Melena, Cuba'],
              force=[('Havana (Central Station), Cuba', 'Guines, Cuba')]),   # "Via Guines Line": not by San Felipe
         spec('urhsc', 'URH', 'urh_t005b', (-80.2, -79.8, 22.3, 22.9), 'URH', 'Sagua – Santa Clara', ['to Santa Clara', 'to Sagua'], cols=['393', '391', '389', '390', '392', '394'], a='Sagua, Cuba', b='Santa Clara, Cuba'),
         spec('urhcr', 'URH', 'urh_t005b', (-80.9, -80.3, 22.0, 22.45), 'URH', 'Carreno – Cienfuegos', ['to Cienfuegos', 'to Carreno'], cols=['21', '113', '22', '114'], a='Carreno, Cuba', b='Cienfuegos, Cuba', force=[('Rodas, Cuba', 'Cienfuegos, Cuba')]),
         spec('urhcs', 'URH', 'urh_t005a', (-80.6, -79.8, 22.0, 22.6), 'URH', 'Cienfuegos – Cruces – Santa Clara', ['to Santa Clara', 'to Cienfuegos'], cols=['29', '30'], force=[('Cienfuegos, Cuba', 'Cruces, Cuba')]),
         spec('gw', 'GW', 'gw_t001', (-75.95, -75.1, 20.05, 20.35), 'G&W', 'San Luis – Guantanamo', ['to Guantanamo', 'to San Luis'], force=[('San Luis, Cuba', 'Jutinicu, Cuba')]),
         spec('gwb', 'GW', 'gw_t002', (-75.25, -75.0, 19.9, 20.2), 'G&W', 'Guantanamo – Boqueron', ['to Boqueron', 'to Guantanamo'])]
if __name__ == '__main__':
    if os.environ.get('CU_DRY'):
        for S in SPECS:
            if os.environ['CU_DRY'] in ('1', S['key']): rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp)); keys = {S['key'] for S in SPECS}
        vd['lines'] = [L for L in vd['lines'] if L['key'] not in keys]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for ag, (full, url) in AG.items():
                if not any(r[0] == ag for r in rows): csv.writer(fh).writerow([ag, full, url, 'America/Havana', 'en', ''])
