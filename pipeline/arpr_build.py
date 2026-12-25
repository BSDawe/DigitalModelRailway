"""Puerto Rico (Brendan, 25 Dec 2026): the American Railroad Company of Porto Rico (San Juan - Ponce, Mayaguez - Sabana Grande, and the San Juan and Humacao Line over the tracks of the Fajardo Development Co. and the Ferrocarriles del Este) and the
Ponce & Guayama (Ponce - Guayama). Tables, track and stations: tools/arpr_gen.py. Atlantic time printed, four hours ahead of the Pacific clock. Colours are Claude's picks."""
import csv, json, os, re, unicodedata
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=17.9 +lat_2=18.6 +lon_0=-66.5 +lat_0=18.2 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT['A'] = -14400
U = 'https://en.wikipedia.org/wiki/Rail_transport_in_Puerto_Rico'
R = {'arpr': ('PU', 'American Railroad of Porto Rico', 'ARPR', '1F7A5C', 'American Railroad Company of Porto Rico', U), 'png': ('PO', 'Ponce & Guayama', 'PNG', '8A3FA0', 'Ponce & Guayama Railroad', U)}
D = json.load(open(os.path.join(HERE, 'traces', 'arpr', 'arpr.geojson'))); ST = D['stations']
def _feed(add):
    for f in D['features']: add(ab_lines._xy(f['geometry']['coordinates']), 1.0, 'b', f['properties']['own'])
ab_lines.EXT_GRAPH['sk:arpr'] = lambda: ab_lines.make_graph(_feed, tie_end=5, tie_loose=5, tie_each=True)
PT = {}                                                           # the line being laid: San German's trains to Sabana Grande keep to the loop north of the town
for k, (kind, label, agency, col, *_r) in R.items(): ab_lines.RAILS[k] = dict(kind=kind, label=label, own=k, agency=agency, color=col, pfx=agency)
ab_lines.RAILS['arprb'] = dict(ab_lines.RAILS['arpr'])
def place(br):
    def f(n):
        p = ST.get(n + ' (branch)') if br and n + ' (branch)' in ST else ST.get(n)
        return (p[0], p[1], 'hand', 300) if p else None
    return f
for k in ('arpr', 'png', 'arprb'): ab_lines.EXT_PLACE[k] = place(k == 'arprb')
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] not in ('arpr', 'png', 'arprb'): return _G0(k, d)
        return ('PNG_' if k[1] == 'Guayama' else 'ARPR_') + re.sub(r'[^A-Z0-9]+', '_', unicodedata.normalize('NFD', k[1]).encode('ascii', 'ignore').decode().upper()) + '_PR'
ab_lines.EXT_GID = _G()
SRC = 'American Railroad Company of Porto Rico (Official Guide, table of April 1948)'
def spec(key, rail, fn, long, dirs, src=SRC, short='ARPR'):
    return dict(key=key, rail=rail, graph='sk:arpr', legs=[dict(csv=f'timetables_arpr/{fn}.csv')], dirs=dirs, short=short, long=long, src=src, cols=None, shift=-14400, tzrows=True, tznote=' Atlantic Standard Time printed; shown in Pacific time, four hours earlier.',
                names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
def forced(S):
    n = [r['station'] for r in ab_lines.ab_table.load(os.path.join(HERE, S['legs'][0]['csv']))['rows']]; return dict(S, force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))))
SPECS = [spec('arpr_1', 'arpr', 'arpr_t001', 'San Juan – Mayagüez – Ponce', ['to Ponce', 'to San Juan']), spec('arpr_2', 'arprb', 'arpr_t002', 'Mayagüez – Sabana Grande', ['to Sabana Grande', 'to Mayagüez']),
         spec('arpr_3', 'arpr', 'arpr_t003', 'Santurce – Humacao', ['to Humacao', 'to Santurce']),
         spec('png_1', 'png', 'png_t001', 'Ponce – Guayama', ['to Guayama', 'to Ponce'], 'Ponce & Guayama Railroad (Official Guide, table of April 1948)', 'P&G')]
if __name__ == '__main__':
    SPECS = [forced(S) for S in SPECS]
    if os.environ.get('PR_DRY'):
        for S in SPECS: rows, trains, pieces = trace(S); report(S, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if L['key'] not in {S['key'] for S in SPECS}]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for k, (_k, _l, a, _c, nm, u) in R.items():
                if not any(r[0] == a for r in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
