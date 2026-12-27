"""The Denver & Rio Grande Western (Brendan, 27 Dec 2026), Official Guide, May 1948, pages 769 - 771 (private repo scans/og1948_rio_grande/): Tables 1 - 4, 12 and 27; the other tables are buses or freight service only. Times: tools/drg_gen.py (timetables_drg/drg_*.csv).
Track: Mississippi Rails KMZ (tools/drg_import.py, traces/drg/drg.geojson). Denver - Pueblo: paired track with the Santa Fe, southbound trains on the western line and northbound on the eastern one (drg_ds, drg_dn); the Santa Fe's own trains there (atsf_029) are put on the
same two tracks here: atsf_029 keeps the northbound ones, atsf_029s has the southbound. The narrow gauge Alamosa - Durango - Silverton is drawn like the rest. Colour, green: Claude's pick (the railway's gold is the Union Pacific's on this map). Run after atsf_build, ri_build."""
import copy, csv, json, math, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=37.5 +lat_2=40.5 +lon_0=-108 +lat_0=39 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
KEYS = ('drg_ds', 'drg_dn', 'drg_rg', 'drg_mof', 'drg_mon', 'drg_ala', 'drg_ng', 'drg_sil', 'drg_crg', 'drg_mar')
FE = json.load(open(os.path.join(HERE, 'traces', 'drg', 'drg.geojson')))['features']
def _feed(g):
    def f(add):
        for x in FE:
            p = x['properties']
            if p['g'] == g: add(ab_lines._xy(x['geometry']['coordinates']), p.get('cost', 1.0), 'b', ('est:' if p.get('est') else '') + p['own'])
    return f
for g in 'msn': ab_lines.EXT_GRAPH['sk:drg' + g] = (lambda g: lambda: ab_lines.make_graph(_feed(g), tie_end=130, tie_loose=60, tie_each=True))(g)
SHARED = {'Denver': ('UP_DENVER_CO', (-105.0005, 39.7535)), 'Pueblo': ('ATSF_PUEBLO_CO', (-104.613316, 38.261288)), 'Salt Lake City': ('WP_SALT_LAKE_CITY_UT', (-111.905436, 40.7624)), 'Ogden': ('UP_OGDEN_UT', (-111.980151, 41.221252)),
          'Castle Rock (Santa Fe)': ('ATSF_CASTLE_ROCK_CO', (-104.865617, 39.371954)), 'Larkspur (Santa Fe)': ('ATSF_LARKSPUR_CO', (-104.886007, 39.229006)), 'Fountain (Santa Fe)': ('ATSF_FOUNTAIN_CO', (-104.703462, 38.682065)),
          'Littleton (Santa Fe)': ('ATSF_LITTLETON_CO', (-105.014121, 39.612834)), 'Monument (Santa Fe)': ('ATSF_MONUMENT_CO', (-104.869412, 39.093019)), 'Colorado Springs (Santa Fe)': ('ATSF_COLORADO_SPRINGS_CO', (-104.813367, 38.834138)),
          'Sedalia (Santa Fe)': ('ATSF_SEDALIA_CO', (-104.9595, 39.4372))}
# Claude's points: the Rio Grande's station beside the Santa Fe's where both had one; trace ends; the known depots
HAND = {'Colorado Springs': (-104.8300, 38.8339), 'Alamosa': (-105.8675, 37.46658), 'Durango': (-107.8819, 37.2680), 'Silverton': (-107.66334, 37.81099), 'Marysvale': (-112.22, 38.44579), 'Craig': (-107.5475, 40.5105), 'Montrose': (-107.8795, 38.4800),
        'Grand Junction': (-108.57051, 39.06402), 'Palmer Lake': (-104.90858, 39.12645), 'Bond (Orestod)': (-106.6880, 39.8745), 'Glenwood Springs': (-107.3240, 39.5474), 'Thistle': (-111.4985, 39.9915), 'Provo': (-111.6655, 40.2260), 'Salida': (-105.9917, 38.5398),
        'Dotsero': (-107.0573, 39.6420), 'Antonito': (-106.0085, 37.0750), 'Malta': (-106.3501, 39.2242), 'Rollinsville': (-105.505, 39.917), 'East Portal': (-105.6438, 39.9030), 'Pine Cliff': (-105.428, 39.931), 'Royal Gorge': (-105.3255, 38.4614), 'Helper': (-110.8549, 39.6842)}
CSV = {(r['STATE_CODE'], r['CITY']): (float(r['LONGITUDE']), float(r['LATITUDE'])) for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))) if r['STATE_CODE'] in ('CO', 'UT', 'NM')}
CODE = {'Colo.': 'CO', 'Utah': 'UT', 'N. Mex.': 'NM'}; GK = ['']; SEEN = {}
def _split(n): a, b = n.rsplit(', ', 1); return a, CODE[b]
def _place(n):
    a, st = _split(n)
    if a in SHARED: return (*SHARED[a][1], 'hand', 900)
    g = 'DRG_' + re.sub(r'\W+', '_', a.split(' (')[0].upper()).strip('_') + '_' + st
    if g in SEEN: return (*SEEN[g], 'hand', 300)                             # one place for a station, whichever of these lines came first
    if a in HAND: return (*HAND[a], 'hand', 900)
    t = CSV.get((st, a))
    if t:
        G, nodes, tree = ab_lines.graph(GK[0]); d, i = tree.query(ab_lines.fwd(*t))
        if d < 2500: x = ab_lines.inv(*nodes[i]); return (x[0], x[1], 'town', 200)
ab_lines.RAILS['drg'] = dict(kind='RG', label='Rio Grande', own='drg', agency='DRGW', color='2F6F4F', pfx='DRG'); ab_lines.EXT_PLACE['drg'] = _place
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] != 'drg': return _G0(k, d)
        a, st = _split(k[1]); return SHARED[a][0] if a in SHARED else 'DRG_' + re.sub(r'\W+', '_', a.split(' (')[0].upper()).strip('_') + '_' + st
ab_lines.EXT_GID = _G()
def spec(k, long, dirs, table, g='m', **o):
    fn = f'timetables_drg/drg_{k}.csv'; T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]
    return dict(dict(key='drg_' + k, rail='drg', graph='sk:drg' + g, legs=[dict(csv=fn)], dirs=dirs, short='D&RGW', label='Rio Grande', long=long, src=f'Denver & Rio Grande Western Railroad, Official Guide, May 1948 (Table{"s" if " " in table else ""} {table})', cols=None, shift=0, tzrows=True,
                tznote=' Mountain time as printed (shown an hour earlier, on the Pacific clock).', names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True), **o)
SPECS = [spec('ds', 'Denver – Colorado Springs – Pueblo (southbound)', ['to Pueblo', 'to Denver'], '1', 's'), spec('dn', 'Pueblo – Colorado Springs – Denver (northbound)', ['to Pueblo', 'to Denver'], '1', 'n'),
         spec('rg', 'Pueblo – Royal Gorge – Salida – Grand Junction – Salt Lake City – Ogden', ['to Ogden', 'to Pueblo'], '1'), spec('mof', 'Denver – Moffat Tunnel – Grand Junction – Salt Lake City', ['to Salt Lake City', 'to Denver'], '2'),
         spec('crg', 'Denver – Moffat Tunnel – Steamboat Springs – Craig', ['to Craig', 'to Denver'], '4'), spec('mon', 'Grand Junction – Montrose', ['to Montrose', 'to Grand Junction'], '2, 12'), spec('ala', 'Pueblo – La Veta Pass – Alamosa', ['to Alamosa', 'to Pueblo'], '3'),
         spec('ng', 'Alamosa – Cumbres Pass – Durango (narrow gauge)', ['to Durango', 'to Alamosa'], '3'), spec('sil', 'Durango – Silverton (narrow gauge)', ['to Silverton', 'to Durango'], '3'), spec('mar', 'Salt Lake City – Thistle – Marysvale', ['to Marysvale', 'to Salt Lake City'], '1, 27')]
def one(f, s): GK[0] = s['graph']; return f(s)
def done(k):
    for x in next(l for l in json.load(open(os.path.join(HERE, 'viz_data.json')))['lines'] if l['key'] == k)['stations']: SEEN.setdefault(x['gid'], (x['lon'], x['lat']))
def paired(V):
    """the two tracks Denver - Pueblo: owners as traced; the Santa Fe's trains on the same two"""
    BY = {l['key']: l for l in V['lines']}; k = lambda a, b: math.hypot((a[0] - b[0]) * .77, a[1] - b[1]) * 111195
    def near(R, p): return min(((k(q, p), q[2]) for q in R))
    for g in 'sn':
        L = BY['drg_d' + g]; seg = []
        for x in FE:
            if x['properties']['g'] != g: continue
            c = x['geometry']['coordinates']; a, b = sorted((near(L['route'], c[0])[1], near(L['route'], c[-1])[1])); seg.append(dict(owner=x['properties']['own'], a=a, b=b))
        L['segments'] = seg
    A = BY['atsf_029']; N = copy.deepcopy(A); S = copy.deepcopy(A); S['key'] = 'atsf_029s'
    P = {'Castle Rock': 'n', 'Larkspur': 'n', 'Fountain': 'n', 'Littleton': 's', 'Monument': 's', 'Colorado Springs': 's'}; NM = {s['gid']: s for m in ('drg_ds', 'drg_dn') for s in BY[m]['stations']}
    for g, L, tr in (('n', N, 0), ('s', S, 1)):
        D = BY['drg_d' + g]; tot = D['route'][-1][2]; L['route'] = [[p[0], p[1], round(tot - p[2], 1)] for p in D['route'][::-1]]; L['segments'] = [dict(owner='none', a=0.0, b=tot)]
        L['trips'] = [t for t in A['trips'] if t['dir'] == tr]; called = {r[0] for t in L['trips'] for r in t['stops']}; keep = sorted(called | {0, len(L['stations']) - 1}); st = []
        for i in keep:
            s = dict(L['stations'][i]); base = re.sub(r'( \(Santa Fe\))?, Colo\.$| \(Santa Fe\)$', '', s['name']); q = NM.get('DRG_' + base.upper().replace(' ', '_') + '_CO') if P.get(base) == g else None
            if q: s.update(gid=q['gid'], name=q['name'], lon=q['lon'], lat=q['lat'])
            z = next((x for x in D['stations'] if x['gid'] == s['gid']), None)
            if z: s['lon'], s['lat'], s['chain'] = z['lon'], z['lat'], round(tot - z['chain'], 1)
            else: s['chain'] = round(tot - near(D['route'], (s['lon'], s['lat']))[1], 1)
            st.append(s)
        ix = {i: j for j, i in enumerate(keep)}; L['stations'] = st
        for t in L['trips']: t['stops'] = [[ix[r[0]], *r[1:]] for r in t['stops']]
        assert all(a['chain'] < b['chain'] for a, b in zip(st, st[1:])), [(s['name'], s['chain']) for s in st]
    i = V['lines'].index(A); V['lines'][i:i + 1] = [N, S]
if __name__ == '__main__':
    if os.environ.get('DRG_DRY'):
        for s in SPECS:
            if os.environ['DRG_DRY'] in ('1', s['key']): one(lambda s: report(s, *(lambda r: (r[0], r[2]))(trace(s))), s)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if L['key'] not in KEYS]; open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        for s in SPECS: one(lambda s: build([s]), s); done(s['key'])
        V = json.load(open(vp)); paired(V); open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'DRGW' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['DRGW', 'Denver & Rio Grande Western Railroad', 'https://en.wikipedia.org/wiki/Denver_and_Rio_Grande_Western_Railroad', 'America/Denver', 'en', ''])
