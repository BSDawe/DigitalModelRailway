"""The Potomac Edison Company (formerly the Hagerstown & Frederick Railway), Frederick - Thurmont (Brendan, 16 Dec 2026): Official Guide, May 1948 (table dated March, 1948),
timetables_hf/hf_t001.csv; an electric interurban (owner 'hf', drawn as interurban track), labelled Hagerstown & Frederick (the line's name; the Guide heads it Potomac Edison).
Colour: Claude's pick. Track and station points: Brendan's Potomac_Edison.kmz (private repo traces/hf/; traces/hf/hf.geojson: the line and his six station pins).
Eastern Standard Time printed, shown on the Pacific clock (three hours earlier). Unnumbered trains."""
import csv, json, os
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=38 +lat_2=40 +lon_0=-77.4 +lat_0=39.5 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['E'] = -10800                                    # Eastern time printed: three hours earlier on the Pacific clock
ab_lines.RAILS['hf'] = dict(kind='HF', label='Hagerstown & Frederick', own='hf', agency='HF', color='2E7D32', pfx='HF')
G = json.load(open(os.path.join(HERE, 'traces', 'hf', 'hf.geojson')))
def _feed(add):
    for f in G['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', None)
ab_lines.EXT_GRAPH['sk:hf'] = lambda: ab_lines.make_graph(_feed, tie_end=150, tie_loose=60, tie_each=True)
PTS = {k.lower(): v for k, v in G['points'].items()}
def place(name):
    k = name.split(',')[0].lower()
    return (PTS[k][0], PTS[k][1], 'hand', 400) if k in PTS else None
ab_lines.EXT_PLACE['hf'] = place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return ('HF_' + k[1].split(',')[0].upper().replace(' ', '_') + '_MD') if k[0] == 'hf' else _G0(k, d)
ab_lines.EXT_GID = _G()
S = dict(key='hf', rail='hf', graph='sk:hf', legs=[dict(csv='timetables_hf/hf_t001.csv')], dirs=['to Thurmont', 'to Frederick'], short='H&F', long='Frederick – Thurmont',
         src='The Potomac Edison Company (formerly the Hagerstown & Frederick Railway), Frederick - Thurmont (Official Guide, May 1948; table dated March, 1948)', cols=None,
         shift=-10800, tzrows=True, tznote=' Eastern Standard Time printed; shown in Pacific time, three hours earlier.',
         names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
if __name__ == '__main__':
    if os.environ.get('HF_DRY'):
        rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if L['key'] != 'hf']; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([S])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'HF' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['HF', 'The Potomac Edison Company (Hagerstown and Frederick Railway)', 'https://en.wikipedia.org/wiki/Hagerstown_and_Frederick_Railway', 'America/Vancouver', 'en', ''])
