"""Toledo, Peoria & Western (Brendan, 22 Dec 2026): Official Guide, May 1948 (table dated September 1942), transcribed in tools/tpw_gbw_gen.py (timetables_tpw/*.csv): Effner - Peoria Yard, Peoria - La Harpe - Keokuk,
Hamilton - Warsaw; all mixed trains. Track: Brendan's Mississippi Rails KMZ (traces/tpw/tpw.geojson); Peoria - Hollis over the Peoria & Pekin Union by trackage rights (a terminal railway: own union); Hamilton - Keokuk, over the Mississippi
bridge, from the Wabash KMZ (Meredosia - Keokuk). Stations: PT, the rest by printed miles. Central standard time, on the Pacific clock."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=40 +lat_2=41 +lon_0=-89.5 +lat_0=40.6 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['C'] = -7200
ab_lines.RAILS['tpw'] = dict(kind='TW', label='Toledo, Peoria & Western', own='tpw', agency='TPW', color='2A6F97', pfx='TPW')
F = [(f['geometry']['coordinates'], f['properties']['own']) for f in json.load(open(os.path.join(HERE, 'traces', 'tpw', 'tpw.geojson')))['features']]
PT = {'Effner': (-87.5281, 40.7703), 'Gilman': (-87.9971, 40.7666), 'Chenoa': (-88.72185, 40.7446), 'El Paso': (-89.0120, 40.7389), 'Peoria Yard': (-89.54297, 40.669983), 'Peoria': (-89.5949, 40.6851), 'Bushnell': (-90.5060, 40.5539),
      'La Harpe': (-90.9690, 40.5786), 'Ferris': (-91.17028, 40.46889), 'Hamilton': (-91.3562, 40.3882), 'Warsaw': (-91.4440, 40.3590), 'Keokuk': (-91.378655, 40.391888)}   # Keokuk: the end of the trace
GID = {'Peoria': 'NYC_PEORIA_UNION_STATION_ILL'}
base = lambda n: re.sub(r', (Ill\.|Iowa)$', '', n)
ab_lines.EXT_PLACE['tpw'] = lambda name, own=None: (*PT[base(name)], 'hand', 900) if base(name) in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        return _G0(k, d) if k[0] != 'tpw' else GID.get(base(k[1])) or 'TPW_' + re.sub(r'\W+', '_', base(k[1]).upper()).strip('_') + ('_IOWA' if 'Iowa' in k[1] else '_IL')
ab_lines.EXT_GID = _G()
def _feed(add):
    for c, own in F: add(ab_lines._xy(c), 1.0, 'b', own)
ab_lines.EXT_GRAPH['sk:tpw'] = lambda: ab_lines.make_graph(_feed, tie_end=200, tie_loose=60, tie_each=True)
SRC = 'Toledo, Peoria & Western, Official Guide, May 1948 (table dated September 1942)'
SPECS = [dict(key='tpw_' + k, rail='tpw', graph='sk:tpw', legs=[dict(csv=os.path.join('timetables_tpw', f'tpw_{k}.csv'))], dirs=d, short='TP&W', label='Toledo, Peoria & Western', long=lg, src=SRC, cols=None, shift=-7200, tzrows=True,
              tznote=' Central standard time printed; shown in Pacific time, two hours earlier.', names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True)
         for k, lg, d in (('e', 'Effner – El Paso – Peoria Yard', ['to Peoria Yard', 'to Effner']), ('w', 'Peoria – La Harpe – Keokuk', ['to Keokuk', 'to Peoria']), ('x', 'Hamilton – Warsaw', ['to Warsaw', 'to Hamilton']))]
if __name__ == '__main__':
    if os.environ.get('TPW_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('tpw_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'TPW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['TPW', 'Toledo, Peoria & Western Railroad', 'https://en.wikipedia.org/wiki/Toledo,_Peoria_and_Western_Railway', 'America/Vancouver', 'en', ''])
