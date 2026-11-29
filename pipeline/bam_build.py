"""Bamberger Railroad, Salt Lake City - Ogden (Brendan, 28 Nov 2026): Official Guide, May 1948 (table of April 4, 1948), timetables_bam/bam_t001.csv; an electric interurban
(owner 'bam', drawn as interurban track), orange with cream (Brendan: its 1948 livery). Track: Mississippi Rails' Utah_Interurbans.kmz, the Bamberger pieces
(traces/bam/bamberger.geojson; the Salt Lake & Utah's Salt Lake City piece and the Hill Field spur left out). Terminals at the ends of the trace (Salt Lake City, West Temple and
South Temple; Ogden); other stations by printed mileage. Mountain time, shown on the Pacific clock."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=40 +lat_2=42 +lon_0=-112 +lat_0=41 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['bam'] = dict(kind='BM', label='Bamberger Railroad', own='bam', agency='BAM', color='E2741D', pfx='BAM')
F = json.load(open(os.path.join(HERE, 'traces', 'bam', 'bamberger.geojson')))['features']
def _feed(add):
    for f in F: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
ab_lines.EXT_GRAPH['sk:bam'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_g = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
ENDS = {'salt lake city': _g['Salt Lake City to Lagoon'][0], 'ogden': _g['Ogden abandoned'][-1]}
def place(name):
    k = name.split(',')[0].lower()
    return (ENDS[k][0], ENDS[k][1], 'piece end', 300) if k in ENDS else None
ab_lines.EXT_PLACE['bam'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('BAM_' + k[1].split(',')[0].upper().replace(' ', '_') + '_UT') if k[0] == 'bam' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='bam', rail='bam', graph='sk:bam', legs=[dict(csv='timetables_bam/bam_t001.csv')], dirs=['to Ogden', 'to Salt Lake City'], short='Bamberger', long='Salt Lake City – Ogden',
         src='Bamberger Railroad (Official Guide, May 1948)', cols=None, shift=-3600, tzrows=True, tznote=' Mountain Standard Time printed; shown in Pacific time, an hour earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('BAM_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'bam']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        vd = json.load(open(vp))
        for L in vd['lines']:
            if L['key'] == 'bam': L['livery'] = 'bam'                       # orange cars with a cream band
        open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'BAM' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['BAM', 'Bamberger Railroad', 'https://en.wikipedia.org/wiki/Bamberger_Railroad', 'America/Vancouver', 'en', ''])
