"""Fort Dodge, Des Moines & Southern, Fort Dodge - Boone - Des Moines (Brendan, 28 Nov 2026): Official Guide, May 1948 (table of March 1947), timetables_fddm/fddm_t001.csv; an electric interurban
(owner 'fddm', drawn as interurban track), dark green with a cream band (Claude's pick; Brendan: interurban colours are unimportant). Track: Mississippi Rails'
Fort_Dodge_Des_Moines__Southern_RR.kmz (traces/fddm/fddm.geojson; the Midvale - Newton and Goddard - Colfax pieces, abandoned 1912, left out). Fort Dodge at the 1948 downtown terminal
(Brendan's point from CERA Bulletin 114); Des Moines at the post-1933 terminal (the Des Moines Western freight house, Brendan's point, 13 Dec 2026), reached by his trace after Alexander Rapp (CERA Bulletin 114); Shady Oak and Roberts at Brendan's points; other
stations by printed mileage. Central time, shown on the Pacific clock."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=41 +lat_2=43 +lon_0=-94 +lat_0=42 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.RAILS['fddm'] = dict(kind='FD', label='Fort Dodge, Des Moines & Southern', own='fddm', agency='FDDM', color='3E6B48', pfx='FDDM')
F = json.load(open(os.path.join(HERE, 'traces', 'fddm', 'fddm.geojson')))['features']
APPROACH = json.load(open(os.path.join(HERE, 'traces', 'fddm', 'des_moines_approach_1933.geojson')))['features'][0]['geometry']['coordinates']
def _feed(add):
    for f in F:
        if f['properties']['name'] == 'Des Moines terminal approach': continue   # the 28 Nov 2026 piece, replaced by the 1933 approach below
        add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
    add(ab_lines._xy(APPROACH), 1.0, 'b', None)     # into the post-1933 terminal (Brendan, 13 Dec 2026, after Alexander Rapp from CERA Bulletin 114, "Iowa Trolleys", 1975)
ab_lines.EXT_GRAPH['sk:fddm'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
_g = {f['properties']['name']: f['geometry']['coordinates'] for f in F}
ENDS = {'des moines': _g['Des Moines terminal approach'][-1]}   # Brendan's piece into Des Moines (28 Nov 2026)
HAND = {'fort dodge': (-94.179642, 42.505222),   # the 1948 downtown terminal (Brendan, 30 Nov 2026, from CERA Bulletin 114, "Iowa Trolleys", 1975), over the KMZ's "Fort Dodge
        #   Existing" and "abandoned" pieces; the KMZ's own end (south-east of town) is 2.6 km off
        'shady oak': (-94.157822, 42.461989), 'roberts': (-94.174139, 42.426908),   # Brendan's points (30 Nov 2026)
        'des moines': (-93.607833, 41.587639)}   # the Des Moines terminal after 1933, the Des Moines Western Railway freight house (Brendan, 13 Dec 2026: 41 35 15.5 N, 93 36 28.2 W)
def place(name):
    k = name.split(',')[0].lower()
    if k in HAND: return (HAND[k][0], HAND[k][1], 'hand', 300)
    return (ENDS[k][0], ENDS[k][1], 'piece end', 300) if k in ENDS else None
ab_lines.EXT_PLACE['fddm'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('FDDM_' + k[1].split(',')[0].upper().replace(' ', '_') + '_IA') if k[0] == 'fddm' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='fddm', rail='fddm', graph='sk:fddm', legs=[dict(csv='timetables_fddm/fddm_t001.csv')], dirs=['to Des Moines', 'to Fort Dodge'], short='FDDM&S', long='Fort Dodge – Des Moines',
         src='Fort Dodge, Des Moines & Southern (Official Guide, May 1948)', cols=None, shift=-7200, tzrows=True, tznote=' Central Standard Time printed; shown in Pacific time, two hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('FDDM_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'fddm']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        vd = json.load(open(vp))
        for L in vd['lines']:
            if L['key'] == 'fddm': L['livery'] = 'fddm'                     # green cars with a cream band
        open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'FDDM' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['FDDM', 'Fort Dodge, Des Moines and Southern Railway', 'https://en.wikipedia.org/wiki/Fort_Dodge,_Des_Moines_and_Southern_Railway', 'America/Vancouver', 'en', ''])
