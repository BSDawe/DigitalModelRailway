"""Waterloo, Cedar Falls & Northern Railroad (Brendan, 29 Nov 2026): Official Guide, May 1948 (tables dated March, 1948): Waterloo - Cedar Rapids
(timetables_wcfn/wcfn_t001.csv, rail trains only) and Waterloo - Waverly (wcfn_t002.csv); an electric interurban (owner 'wcfn', drawn as interurban track), colour Claude's
pick (Brendan: interurban colours are unimportant). Track: Mississippi Rails' Waterloo_Cedar_Falls__Northern_RR.kmz (traces/wcfn/wcfn.geojson: the WCF&N folder less
the "Cedar Rapids abandoned" stub; "Waterloo abandoned" kept, the only link to the Waverly line; and the 1910 Waterloo streetcar folder, which reaches the downtown terminal). Waterloo station: Brendan's terminal point (29 Nov 2026), reached over the 1910 streetcar pieces (now
included: Cedar Rapids 61.7 mi traced / 59.28 printed, Waverly 21.3 / 22.09); Cedar Rapids at Brendan's approximate 1948 terminal (29 Nov 2026) on his approach piece; Waverly at the trace end; other stations by printed mileage. Waterloo - Cedar Falls street cars (wcfn_t003.csv): simulated half-hourly, 6.00 a.m. - 11.30 p.m. (more cars delivered
March 1948: Alexander Rapp; Brendan, 30 Nov 2026; the Guide prints three round trips a.m. and three p.m., no times); Cedar Falls at Waterloo Road and 14th Street / Utility Parkway (the CGW tracks): the
line along Main Street to downtown was abandoned in 1941, passengers changing to the "loop bus" (Alexander Rapp, via Brendan, 30 Nov 2026). Central time, shown on the Pacific clock."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=41.5 +lat_2=43 +lon_0=-92 +lat_0=42.2 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['wcfn'] = dict(kind='WC', label='Waterloo, Cedar Falls & Northern', own='wcfn', agency='WCFN', color='7D3C6B', pfx='WCFN')
F = json.load(open(os.path.join(HERE, 'traces', 'wcfn', 'wcfn.geojson')))['features']
def _feed(add):
    for f in F: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', 'est' if f['properties'].get('est') else None)   # est: a straight link, drawn dashed
ab_lines.EXT_GRAPH['sk:wcfn'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_g = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
_cr = [f['geometry']['coordinates'] for f in F if f['properties']['name'] == 'Cedar Rapids existing']
ENDS = {'cedar falls': (-92.44253, 42.52653),   # Cedar Falls: Waterloo Rd. and 14th St. (the CGW tracks), the 1948 end (Alexander Rapp via Brendan, 30 Nov 2026)
         'waterloo': (-92.335250, 42.500650), 'cedar rapids': (-91.660747, 41.984639), 'waverly': _g['Denver Jct to Waverly'][-1]}   # Waterloo: Brendan's terminal point (29 Nov 2026)
def place(name):
    k = name.split(',')[0].lower()
    return (ENDS[k][0], ENDS[k][1], 'piece end', 300) if k in ENDS else None
ab_lines.EXT_PLACE['wcfn'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('WCFN_' + k[1].split(',')[0].upper().replace(' ', '_').replace('-', '_') + '_IA') if k[0] == 'wcfn' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='wcfn_cr', rail='wcfn', graph='sk:wcfn', legs=[dict(csv='timetables_wcfn/wcfn_t001.csv')], dirs=['to Cedar Rapids', 'to Waterloo'], short='WCF&N', long='Waterloo – Cedar Rapids',
         src='Waterloo, Cedar Falls & Northern Railroad (Official Guide, May 1948)', cols=None, shift=-7200, tzrows=True, tznote=' Central Standard Time printed; shown in Pacific time, two hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
S2 = dict(S, key='wcfn_wv', legs=[dict(csv='timetables_wcfn/wcfn_t002.csv')], dirs=['to Waverly', 'to Waterloo'], long='Waterloo – Waverly')
S3 = dict(S, key='wcfn_cf', legs=[dict(csv='timetables_wcfn/wcfn_t003.csv')], dirs=['to Cedar Falls', 'to Waterloo'], long='Waterloo – Cedar Falls (street car)')
SPECS = [S, S2, S3]
if __name__ == '__main__':
    if os.environ.get('WCFN_DRY'):
        for s in SPECS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('wcfn')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S]); build([S2]); build([S3])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'WCFN' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['WCFN', 'Waterloo, Cedar Falls and Northern Railroad', 'https://en.wikipedia.org/wiki/Waterloo,_Cedar_Falls_and_Northern_Railroad', 'America/Vancouver', 'en', ''])
