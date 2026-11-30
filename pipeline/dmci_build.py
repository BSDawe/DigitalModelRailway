"""Des Moines & Central Iowa Railway, Beaver Valley Division, Perry - Des Moines (Brendan, 29 Nov 2026): Official Guide, May 1948 (table dated March, 1948),
timetables_dmci/dmci_t001.csv; an electric interurban (owner 'dmci', drawn as interurban track), colour Claude's pick (Brendan: interurban colours are unimportant).
Track: Mississippi Rails' Des_Moines__Central_Iowa_Ry.kmz (traces/dmci/dmci.geojson): Perry - Granger - Camp Dodge - Beaver Valley Jct. and the Harris line south into
Des Moines; Woodward, Urbandale, Colfax (abandoned 1946) and Fort Des Moines pieces left out. Terminals: Perry at the trace end, Des Moines at Brendan's point (29 Nov 2026); other stations by
printed mileage. Central time, shown on the Pacific clock."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=41 +lat_2=43 +lon_0=-93.8 +lat_0=41.7 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['dmci'] = dict(kind='DC', label='Des Moines & Central Iowa', own='dmci', agency='DMCI', color='4A7A96', pfx='DMCI')
F = json.load(open(os.path.join(HERE, 'traces', 'dmci', 'dmci.geojson')))['features']
def _feed(add):
    for f in F: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
ab_lines.EXT_GRAPH['sk:dmci'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_g = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
ENDS = {'perry': _g['Granger IA to Perry IA'][0], 'des moines': (-93.620156, 41.589142)}   # Des Moines: Brendan's terminal point (29 Nov 2026)
def place(name):
    k = name.split(',')[0].lower()
    return (ENDS[k][0], ENDS[k][1], 'piece end', 300) if k in ENDS else None
ab_lines.EXT_PLACE['dmci'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('DMCI_' + k[1].split(',')[0].upper().replace(' ', '_').replace('-', '_') + '_IA') if k[0] == 'dmci' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='dmci', rail='dmci', graph='sk:dmci', legs=[dict(csv='timetables_dmci/dmci_t001.csv')], dirs=['to Des Moines', 'to Perry'], short='DM&CI', long='Perry – Des Moines',
         src='Des Moines & Central Iowa Railway, Beaver Valley Division (Official Guide, May 1948)', cols=None, shift=-7200, tzrows=True, tznote=' Central Standard Time printed; shown in Pacific time, two hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('DMCI_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'dmci']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'DMCI' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['DMCI', 'Des Moines and Central Iowa Railway', 'https://en.wikipedia.org/wiki/Des_Moines_and_Central_Iowa_Railway', 'America/Vancouver', 'en', ''])
