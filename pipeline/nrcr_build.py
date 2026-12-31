"""Northern Railway of Costa Rica (Brendan's image, 30 Dec 2026, and track, 31 Dec 2026): Limon - Siquirres - San Jose - Alajuela, daily, and Limon - Guapiles, Sundays; Official Guide, May 1948. Timetables timetables_nrcr/ (tools/nrcr_gen.py), track traces/nrcr/nrcr.geojson
(tools/nrcr_import.py, OpenStreetMap). Central time, shown on the Pacific clock. The International Railways of Central America's banana yellow, with its own name: a United Fruit company too (Claude's pick)."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=9 +lat_2=11 +lon_0=-84 +lat_0=10 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['nrcr'] = dict(kind='NX', label='Northern Railway of Costa Rica', own='nrcr', agency='NRCR', color='E6BF1A', pfx='NRCR')
def _feed(add):
    for f in json.load(open(os.path.join(HERE, 'traces', 'nrcr', 'nrcr.geojson')))['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
ab_lines.EXT_GRAPH['sk:nrcr'] = lambda: ab_lines.make_graph(_feed, tie_end=60, tie_loose=30, tie_each=True)
PT = {'Limon': (-83.0326541, 9.9900911), 'Bataan': (-83.3413482, 10.0845502), 'Siquirres': (-83.5037572, 10.0980525), 'Turrialba': (-83.6828042, 9.9042968), 'Cartago': (-83.9220243, 9.8666082),
      'San Jose': (-84.068489, 9.9346874), 'Alajuela': (-84.2118479, 10.0085049), 'Guapiles': (-83.7845156, 10.2128154)}      # the stations in OpenStreetMap; Alajuela and Guapiles: the track by the town (Claude)
nm = lambda s: s.split(',')[0]
ab_lines.EXT_PLACE['nrcr'] = lambda n: (*PT[nm(n)], 'the station', 300) if nm(n) in PT else None
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return 'NRCR_' + nm(k[1]).upper().replace(' ', '_') + '_CR' if k[0] == 'nrcr' else _G0(k, d)
ab_lines.EXT_GID = _G()
def spec(k, long, dirs, fn):
    return dict(key=k, rail='nrcr', graph='sk:nrcr', legs=[dict(csv=f'timetables_nrcr/{fn}.csv')], dirs=dirs, short='Northern Ry.', long=long, src='Northern Railway of Costa Rica (Official Guide, May 1948, note dated April, 1948)', cols=None, shift=-7200, tzrows=True,
                tznote=' Shown two hours earlier, on the Pacific clock.', names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
SPECS = [spec('nrcr', 'Limon – Siquirres – San Jose – Alajuela', ['to San Jose and Alajuela', 'to Limon'], 'nrcr_main'), spec('nrcr_gu', 'Limon – Siquirres – Guapiles', ['to Guapiles', 'to Limon'], 'nrcr_guapiles')]
if __name__ == '__main__':
    if os.environ.get('NRCR_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('nrcr')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'NRCR' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['NRCR', 'Northern Railway of Costa Rica', 'https://en.wikipedia.org/wiki/Rail_transport_in_Costa_Rica', 'America/Vancouver', 'en', ''])
