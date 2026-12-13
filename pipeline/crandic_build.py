"""Cedar Rapids and Iowa City Railway (the Crandic), Cedar Rapids - Iowa City (Brendan, 29 Nov 2026): Official Guide, May 1948 (table dated March, 1948),
timetables_crandic/cr_t001.csv; an electric interurban (owner 'crandic', drawn as interurban track), colour Claude's pick (Brendan: interurban colours are unimportant).
Track: Mississippi Rails' Cedar_Rapids__Iowa_City_Ry.kmz (traces/crandic/crandic.geojson): the main line and the "Cedar Rapids abandoned" piece (route approximate) into
downtown Cedar Rapids; the Marion and Lisbon lines (abandoned 1938 and 1928) left out. Terminals at Brendan's points (13 Dec 2026: Cedar Rapids at the end of his approach trace, from information via Alexander Rapp; Iowa City his point); other stations by printed mileage.
Central time, shown on the Pacific clock."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=41 +lat_2=43 +lon_0=-91.6 +lat_0=41.8 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['crandic'] = dict(kind='CI', label='Cedar Rapids & Iowa City', own='crandic', agency='CRANDIC', color='8A6A1F', pfx='CRANDIC')
F = json.load(open(os.path.join(HERE, 'traces', 'crandic', 'crandic.geojson')))['features']
CR_APPROACH = json.load(open(os.path.join(HERE, 'traces', 'crandic', 'cedar_rapids_approach_brendan.geojson')))['features'][0]['geometry']['coordinates']
def _feed(add):
    import math
    for f in F:
        c = f['geometry']['coordinates']
        if f['properties']['name'] == 'Cedar Rapids abandoned':           # kept only up to where Brendan's approach leaves it (13 Dec 2026)
            k = min(range(len(c)), key=lambda i: math.hypot((c[i][0] - CR_APPROACH[0][0]) * 0.74, c[i][1] - CR_APPROACH[0][1])); c = c[:k + 1] + [CR_APPROACH[0]]
        add(ab_lines._xy(c), 1.0, 'b', None)
    add(ab_lines._xy(CR_APPROACH), 1.0, 'b', None)   # into the Cedar Rapids terminal (Brendan, after information via Alexander Rapp)
ab_lines.EXT_GRAPH['sk:crandic'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_g = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
ENDS = {'cedar rapids': tuple(CR_APPROACH[-1][:2]),     # the end of Brendan's approach trace (13 Dec 2026; was his 29 Nov point, 0.3 km away)
        'iowa city': (-91.539197, 41.657631)}     # Brendan, 13 Dec 2026: 41 39 27.47 N, 91 32 21.11 W (was his 29 Nov estimate, 0.75 km south-east)
def place(name):
    k = name.split(',')[0].lower()
    return (ENDS[k][0], ENDS[k][1], 'hand', 500) if k in ENDS else None
ab_lines.EXT_PLACE['crandic'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('CRANDIC_' + k[1].split(',')[0].upper().replace(' ', '_').replace('-', '_') + '_IA') if k[0] == 'crandic' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='crandic', rail='crandic', graph='sk:crandic', legs=[dict(csv='timetables_crandic/cr_t001.csv')], dirs=['to Iowa City', 'to Cedar Rapids'], short='CRANDIC', long='Cedar Rapids – Iowa City',
         src='Cedar Rapids and Iowa City Railway (Official Guide, May 1948)', cols=None, shift=-7200, tzrows=True, tznote=' Central Standard Time printed; shown in Pacific time, two hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('CRANDIC_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'crandic']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'CRANDIC' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['CRANDIC', 'Cedar Rapids and Iowa City Railway', 'https://en.wikipedia.org/wiki/Cedar_Rapids_and_Iowa_City_Railway', 'America/Vancouver', 'en', ''])
