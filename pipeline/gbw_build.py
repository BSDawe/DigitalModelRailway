"""Green Bay & Western (Brendan, 22 Dec 2026): Official Guide, May 1948 (table dated August 17, 1947), transcribed in tools/tpw_gbw_gen.py (timetables_gbw/*.csv): Green Bay - Wisconsin Rapids (Nos. 7, 8) and Wisconsin
Rapids - Winona (Nos. 5, 6); all mixed trains. Track: Brendan's Mississippi Rails KMZ (traces/gbw/gbw.geojson), with the Winona Bridge Ry; from the bridge to the station in Winona, Brendan's trace.
Stations: PT, the rest by printed miles. Central standard time, on the Pacific clock."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=43.5 +lat_2=45 +lon_0=-89.8 +lat_0=44.4 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['C'] = -7200
ab_lines.RAILS['gbw'] = dict(kind='GB', label='Green Bay & Western', own='gbw', agency='GBW', color='0E7C7B', pfx='GBW')
F = [(f['geometry']['coordinates'], f['properties']['own']) for f in json.load(open(os.path.join(HERE, 'traces', 'gbw', 'gbw.geojson')))['features']]
_B = lambda n: [tuple(p) for p in json.load(open(os.path.join(HERE, 'traces', 'gbw', n)))['features'][0]['geometry']['coordinates']]
# Winona: the bridge, west of the Burlington, joint with the C.B.&Q., like the line to the station and the station itself; Green Bay: Brendan's trace to the station in place of the end of the file's (both Brendan, 22 Dec 2026)
F = [([p for p in c if p[1] < 44.0464 or p[0] > -91.613] + _B('brendan_winona.geojson'), 'union') if c[-1][0] < -91.60 else (_B('brendan_green_bay.geojson')[::-1] + c[4:], own) if c[0][0] > -88.0247 else (c, own) for c, own in F]
PT = {'Green Bay': (-88.023176, 44.509380), 'Black Creek': (-88.454034, 44.473402), 'New London': (-88.7470, 44.3980), 'Amherst Junction': (-89.307115, 44.467239), 'Plover': (-89.54280, 44.45700), 'Wisconsin Rapids': (-89.8286, 44.4023),
      'Merrillan': (-90.8449, 44.4536), 'East Winona': (-91.5955, 44.0485), 'Winona': (-91.634679, 44.052918)}   # Green Bay and Winona by Brendan
GID = {}      # its own depots, but for Winona (C.B.&Q.) and Merrillan (C.&N.W., at the crossing) (Brendan, 22 Dec 2026)
base = lambda n: re.sub(r', (Wis\.|Minn\.)$', '', n)
ab_lines.EXT_PLACE['gbw'] = lambda name, own=None: (*PT[base(name)], 'hand', 900) if base(name) in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        return _G0(k, d) if k[0] != 'gbw' else GID.get(base(k[1])) or 'GBW_' + re.sub(r'\W+', '_', base(k[1]).upper()).strip('_') + ('_MN' if 'Minn' in k[1] else '_WI')
ab_lines.EXT_GID = _G()
def _feed(add):
    for c, own in F: add(ab_lines._xy(c), 1.0, 'b', own)
ab_lines.EXT_GRAPH['sk:gbw'] = lambda: ab_lines.make_graph(_feed, tie_end=200, tie_loose=60, tie_each=True)
SRC = 'Green Bay & Western, Official Guide, May 1948 (table dated August 17, 1947)'
SPECS = [dict(key='gbw_' + k, rail='gbw', graph='sk:gbw', legs=[dict(csv=os.path.join('timetables_gbw', f'gbw_{k}.csv'))], dirs=d, short='GB&W', label='Green Bay & Western', long=lg, src=SRC, cols=None, shift=-7200, tzrows=True,
              tznote=' Central standard time printed; shown in Pacific time, two hours earlier.', names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True)
         for k, lg, d in (('e', 'Green Bay – New London – Wisconsin Rapids', ['to Wisconsin Rapids', 'to Green Bay']), ('w', 'Wisconsin Rapids – Merrillan – Winona', ['to Winona', 'to Wisconsin Rapids']))]
if __name__ == '__main__':
    if os.environ.get('GBW_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith('gbw_')]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'GBW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['GBW', 'Green Bay & Western Railroad', 'https://en.wikipedia.org/wiki/Green_Bay_and_Western_Railroad', 'America/Vancouver', 'en', ''])
