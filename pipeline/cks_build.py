"""Condon, Kinzua & Southern Railroad (Brendan, 4 Dec 2026: an independent short line): the motorcar Condon - Kinzua, Official Guide, May 1948 (table dated March, 1948),
timetables_cks/cks_t001.csv. Track: Mississippi Rails' Condon_Kinzua__Southern_RR.kmz (traces/cks/cks.geojson; 23.9 mi; built 1927 - 29, owned by Kinzua Pine Mills).
Condon and Kinzua at the trace ends (approximate). Pacific time. Colour Claude's pick (a pine green)."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=44.5 +lat_2=45.5 +lon_0=-120.1 +lat_0=45 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['cks'] = dict(kind='CK', label='Condon, Kinzua & Southern', own='cks', agency='CKS', color='5C7A3A', pfx='CKS')
F = json.load(open(os.path.join(HERE, 'traces', 'cks', 'cks.geojson')))['features']
def _feed(add):
    for f in F: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
ab_lines.EXT_GRAPH['sk:cks'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_c = F[0]['geometry']['coordinates']
ENDS = {'condon': _c[0], 'kinzua': _c[-1]}
def place(name):
    k = name.split(',')[0].lower()
    return (ENDS[k][0], ENDS[k][1], 'piece end', 300) if k in ENDS else None
ab_lines.EXT_PLACE['cks'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('CKS_' + k[1].split(',')[0].upper().replace(' ', '_') + '_OR') if k[0] == 'cks' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='cks', rail='cks', graph='sk:cks', legs=[dict(csv='timetables_cks/cks_t001.csv')], dirs=['to Kinzua', 'to Condon'], short='CK&S', long='Condon – Kinzua',
         src='Condon, Kinzua & Southern Railroad (Official Guide, May 1948)', cols=None, shift=0, tzrows=True, tznote=' Pacific time.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('CKS_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'cks']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'CKS' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['CKS', 'Condon, Kinzua & Southern Railroad', 'https://en.wikipedia.org/wiki/Condon,_Kinzua_and_Southern_Railroad', 'America/Vancouver', 'en', ''])
