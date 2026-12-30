"""The Wabash and its subsidiary the Ann Arbor (Brendan, 22 Dec 2026), Official Guide, May 1948, pages 249 - 253 and the Ann Arbor's: transcribed in tools/wab_gen.py and tools/aa_gen.py (timetables_wab/, timetables_aa/). Drawn in the Lehigh Valley's red.
Track: Brendan's Mississippi Rails KMZs (tools/wab_import.py). Over others: St. Louis Union Station and the Merchants Bridge (Terminal Railroad), the C&WI into Dearborn Station, the KCT into Kansas City, the U.P. bridge to Omaha, the Des Moines Union.
Detroit: Fort Street Union Depot by Brendan's trace (union colour: owned by the C&O and the Wabash). Chicago: Brendan's trace to the C&WI at 76th Street, then the C&WI main. The Chicago - Detroit trains of Table 13 run Fort Wayne - Chicago over the Pennsylvania (prr_t013). Kansas City: Brendan's trace to the Hannibal Bridge, then the Kansas City Terminal; Toledo: his trace into Union Station. Stations: PT and the larger towns' positions (us_cities) snapped to the track, the
rest by printed miles. Central and Eastern standard time, on the Pacific clock."""
import csv, json, os, re
from pyproj import Transformer
import ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
_P = '+proj=lcc +lat_1=39 +lat_2=43 +lon_0=-89 +lat_0=41 +datum=WGS84 +units=m +no_defs'
_T = Transformer.from_crs(4326, _P, always_xy=True); _I = Transformer.from_crs(_P, 4326, always_xy=True)
ab_lines.fwd, ab_lines.inv = _T.transform, _I.transform; ab_lines._T, ab_lines._I = _T, _I
ab_lines.TZ_SHIFT.update(C=-7200, E=-10800)
ab_lines.RAILS['wab'] = dict(kind='WB', label='Wabash', own='wab', agency='WAB', color='A3262A', pfx='WAB')
ab_lines.RAILS['ann'] = dict(kind='AN', label='Ann Arbor', own='ann', agency='ANN', color='A3262A', pfx='ANN')
ab_lines.RAILS['prr'] = dict(kind='PR', label='Pennsylvania', own='prr', agency='PRR', color='7C3030', pfx='PRR')
def G(*p): return json.load(open(os.path.join(HERE, 'traces', *p)))['features']
F = [(f['geometry']['coordinates'], f['properties']['own']) for f in G('wab', 'wab.geojson') + G('wab', 'brendan_chicago_approach.geojson') + G('wab', 'cwi_main.geojson') + G('wab', 'brendan_fort_street_union_depot.geojson')]
F = [([p for p in c if p[0] > -90.165 and p[1] > 38.7012] if abs(c[0][0] + 90.171417) + abs(c[0][1] - 38.636785) < .0002 else c, w) for c, w in F]      # the Wabash south of Granite City: its trains came off the Merchants Bridge by the Terminal Railroad and Hoyt (Brendan, 30 Dec 2026)
TR = ('McArthur Bridge to Union Station', 'Gratiot St to Merchants Bridge', 'Wellston to Harlem', 'West Approach to Harlem', 'GC Cutoff Jct to Merchants Bridge', 'Madison Yard to Hoyt', 'Hoyt to Granite City')
F += [(f['geometry']['coordinates'], 'union') for f in G('nyc', 'trra_stlouis.geojson') + G('nyc', 'trra_hoyt_brendan.geojson') if (f['properties']['name'] or '').startswith(TR)]
F += [(f['geometry']['coordinates'], 'union') for f in G('ssw', 'stlouis_approach.geojson') if f['geometry']['coordinates'][0][0] < -90.207]
F += [(f['geometry']['coordinates'], 'cwi') for f in G('maritimes', 'gtw.geojson') if (f['properties']['name'] or '').startswith('Chicago & Western Indiana: GTW junction')]
F += [(f['geometry']['coordinates'], 'union') for f in G('milw', 'des_moines_union.geojson')]
F += [(f['geometry']['coordinates'], 'up') for f in G('milw', 'milw_links.geojson') if (f['properties']['name'] or '').startswith('Omaha to Lane')]
F += [(f['geometry']['coordinates'], 'union') for f in G('kct', 'kct.geojson')]      # the Kansas City Terminal: from the Hannibal Bridge into Union Station from the west (Brendan, 22 Dec 2026)
F += [(f['geometry']['coordinates'], f['properties']['own']) for f in G('wab', 'brendan_hannibal_bridge.geojson') + G('wab', 'brendan_toledo_union_station.geojson')]
def _to(pt, name):                                                  # from a loose end to the nearest point of the named piece
    c = next(f['geometry']['coordinates'] for f in G('wab', 'wab.geojson') if f['properties']['name'] == name); q = min(c, key=lambda p: (p[0] - pt[0]) ** 2 * .6 + (p[1] - pt[1]) ** 2); return [pt, tuple(q)]
BEM, WEL = _to((-88.57945, 39.92378), 'Springfield IL to Danville IL'), _to((-90.29803, 38.67684), 'St Louis to Ferguson MO')
SHORT = [[(-90.2324, 38.6284), (-90.2360, 38.6300)], [(-91.35766, 39.71425), (-91.36149, 39.71899)], BEM, WEL]                     # gaps of a few hundred metres between the pieces: joined solid (Rankin Avenue, Hannibal, Bement, Wellston)
F += [(c, 'union' if i in (0, 3) else 'wab') for i, c in enumerate(SHORT)]
PT = {'St. Louis, Mo.': (-90.20796, 38.629009), 'Delmar Boulevard, Mo.': (-90.294386, 38.655172), 'Chicago, Ill.': (-87.629208, 41.871672), 'Englewood (63d St.), Ill.': (-87.6395, 41.7796), 'Detroit, Mich.': (-83.054339, 42.327308), 'Toledo, Ohio': (-83.541460, 41.638012),
      'Kansas City, Mo.': (-94.585725, 39.085712), 'Omaha, Neb.': (-95.928703, 41.25119), 'Council Bluffs, Iowa': (-95.8788, 41.2501), 'Des Moines, Iowa': (-93.622879, 41.583775), 'Forrest, Ill.': (-88.406341, 40.74927), 'Moberly, Mo.': (-92.4360, 39.4190),
      'Granite City, Ill.': (-90.1534, 38.7055), 'Milan, Mich.': (-83.685976, 42.076717), 'Centralia, Mo.': (-92.1410, 39.2130), 'Columbia, Mo.': (-92.3250, 38.9540), 'Bement, Ill.': BEM[1], 'Hannibal, Mo.': (-91.3580, 39.7140), 'Montpelier, Ohio': (-84.6050, 41.5800), 'Decatur, Ill.': (-88.9450, 39.8470),
      'Moulton, Iowa': (-92.6800, 40.6760), 'Albia, Iowa': (-92.8070, 41.0330)}
PA = {'Milan, Mich.': (-83.685976, 42.076717), 'Toledo, Ohio': (-83.5350, 41.6610), 'Durand, Mich.': (-83.986086, 42.911056), 'Cadillac, Mich.': (-85.4010, 44.2490), 'Thompsonville, Mich.': (-85.9410, 44.5210), 'Frankfort, Mich.': (-86.2280, 44.6320), 'Frankfort (Boat Landing), Mich.': (-86.2420, 44.6280)}
GID = {'St. Louis, Mo.': 'NYC_ST_LOUIS_UNION_STATION_MO', 'Chicago, Ill.': 'CN_CHICAGO_DEARBORN_ILL', 'Toledo, Ohio': 'NYC_TOLEDO_OHIO', 'Kansas City, Mo.': 'MILW_KANSAS_CITY_MO', 'Omaha, Neb.': 'MILW_OMAHA_NE', 'Council Bluffs, Iowa': 'CNW_COUNCIL_BLUFFS_IA',
       'Des Moines, Iowa': 'MILW_DES_MOINES_IA', 'Forrest, Ill.': 'TPW_FORREST_IL', 'Milan, Mich.': 'WAB_MILAN_MI'}
GAA = {'Durand, Mich.': 'CN_DURAND_MICH', 'Milan, Mich.': 'WAB_MILAN_MI'}
AB = {'Mo.': 'MO', 'Ill.': 'IL', 'Ind.': 'IN', 'Ohio': 'OH', 'Mich.': 'MI', 'Iowa': 'IA', 'Neb.': 'NE'}
CITY = {(r['CITY'], r['STATE_CODE']): (float(r['LONGITUDE']), float(r['LATITUDE'])) for r in csv.DictReader(open(os.path.join(HERE, 'places', 'us', 'us_cities.csv'))) if r['STATE_CODE'] in AB.values()}
from shapely.geometry import LineString, Point
_TK = {o: [LineString([_T.transform(*p) for p in c]) for c, w in F if w == o] for o in ('wab', 'ann')}
BIG = set(); 
for d in ('timetables_wab', 'timetables_aa'):
    for fn in sorted(os.listdir(os.path.join(HERE, d))):
        BIG |= {(('ann' if d.endswith('aa') else 'wab'), r['station']) for r in ab_lines.ab_table.load(os.path.join(HERE, d, fn))['rows'] if str(r.get('principal')) in ('1', 'True')}
def place(rail, name):
    P = PT if rail == 'wab' else PA
    if name in P: return (*P[name], 'hand', 900)
    n, s = name.rsplit(', ', 1); c = CITY.get((n.replace('Mt.', 'Mount'), AB[s]))
    if (rail, name) in BIG and c and min(l.distance(Point(_T.transform(*c))) for l in _TK[rail]) < 1100: return (*c, 'hand', 1200)
PP = {'Fort Wayne, Ind.': None, 'Warsaw, Ind.': (-85.8530, 41.2385), 'Plymouth, Ind.': (-86.3097, 41.3436), 'Valparaiso, Ind.': (-87.0611, 41.4731), 'Gary, Ind.': (-87.3366, 41.58109), 'Englewood (63d Street), Ill.': (-87.6269, 41.7797), 'Chicago, Ill.': (-87.638975, 41.878747)}
PP['Fort Wayne, Ind.'] = (-85.136296, 41.071333)
GP = {'Fort Wayne, Ind.': 'WAB_FORT_WAYNE_IN', 'Englewood (63d Street), Ill.': 'NYC_ENGLEWOOD_ILL', 'Chicago, Ill.': 'GN_CHICAGO_IL'}
ab_lines.EXT_PLACE['prr'] = lambda name, own=None: (*PP[name], 'hand', 900)
for r in ('wab', 'ann'): ab_lines.EXT_PLACE[r] = lambda name, own=None, r=r: place(r, name)
_G0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None):
        if k[0] == 'prr' and k[1] in PP: return GP.get(k[1]) or 'PRR_' + re.sub(r'\W+', '_', k[1].split(',')[0].upper()) + '_IN'
        if k[0] not in ('wab', 'ann'): return _G0(k, d)
        n, s = k[1].rsplit(', ', 1); return (GID if k[0] == 'wab' else GAA).get(k[1]) or ('WAB_' if k[0] == 'wab' else 'ANN_') + re.sub(r'\W+', '_', n.upper()).strip('_') + '_' + AB[s]
ab_lines.EXT_GID = _G()
def feed(which):
    def f(add):
        for c, own in F:
            if (own == 'ann') == (which == 'ann'): add(ab_lines._xy(c), 1.0, 'b', own)
    return f
ab_lines.EXT_GRAPH['sk:wab'] = lambda: ab_lines.make_graph(feed('wab'), tie_end=120, tie_loose=60, tie_each=True)
ab_lines.EXT_GRAPH['sk:ann'] = lambda: ab_lines.make_graph(feed('ann'), tie_end=120, tie_loose=60, tie_each=True)
# Fort Wayne - Chicago Union Station over the Pennsylvania (Brendan's KMZ, tools/prr_import.py; joins: prr_links.geojson)
PL = [(f['geometry']['coordinates'], f['properties']['own']) for f in G('prr', 'prr.geojson') if f['properties']['folder'] in ('IN', 'IL') and any(-87.7 < p[0] < -85.0 and 41.0 < p[1] < 41.9 for p in f['geometry']['coordinates'])]
PL += [(f['geometry']['coordinates'], f['properties']['own']) for f in G('prr', 'prr_links.geojson') if f['properties']['name'].startswith('Chicago')]
def _pf(add):
    for c, own in PL: add(ab_lines._xy(c), 1.0, 'b', own)
ab_lines.EXT_GRAPH['sk:prrw'] = lambda: ab_lines.make_graph(_pf, tie_end=150, tie_loose=60, tie_each=True)
T = [('t011', 'St. Louis – Decatur – Chicago', ['to Chicago', 'to St. Louis']), ('t012', 'St. Louis – Decatur – Fort Wayne – Detroit', ['to Detroit', 'to St. Louis']), ('t014', 'Fort Wayne – Toledo', ['to Toledo', 'to Fort Wayne']),
     ('t015', 'St. Louis – Moberly – Kansas City', ['to Kansas City', 'to St. Louis']), ('t016', 'Centralia – Columbia', ['to Columbia', 'to Centralia']), ('t017', 'Moberly – Des Moines', ['to Des Moines', 'to Moberly']), ('t018', 'St. Louis – Moberly – Omaha', ['to Omaha', 'to St. Louis']),
     ('t020', 'Decatur – Springfield – Hannibal', ['to Hannibal', 'to Decatur']), ('t022', 'Gary – Montpelier', ['to Montpelier', 'to Gary'])]
A = lambda *p: tuple(q for a, b in p for q in ((a, b), (b, a)))
FORCE = A(('Delmar Boulevard, Mo.', 'Granite City, Ill.'), ('St. Louis, Mo.', 'Delmar Boulevard, Mo.'), ('Toledo Yard, Ohio', 'Toledo, Ohio'), ('North Kansas City, Mo.', 'Kansas City, Mo.'), ('South Liberty, Mo.', 'North Kansas City, Mo.'))
def unnamed(fn): return {t['col']: '' for t in ab_lines.ab_table.load(os.path.join(HERE, fn))['trains'] if t['kind'] == 'motor'}
def spec(key, rail, fn, lg, d, src, date, force):
    return dict(key=key, rail=rail, graph='sk:' + rail, legs=[dict(csv=fn)], dirs=d, short='Wabash' if rail == 'wab' else 'Ann Arbor', label=ab_lines.RAILS[rail]['label'], long=lg, src=f'{src}, Official Guide, May 1948 (table dated {date})', cols=None, shift=-10800 if rail == 'ann' else -7200,
                tzrows=True, tznote=' Standard time printed (Central, Eastern in Ohio and Michigan); shown in Pacific time.' if rail == 'wab' else ' Eastern standard time printed; shown in Pacific time, three hours earlier.', names=unnamed(fn), notes={}, via=(), noplace=(), force=force, ends=True, realends=True)
SPECS = [spec('wab_' + k, 'wab', os.path.join('timetables_wab', f'wab_{k}.csv'), lg, d, 'Wabash', 'September 28, 1947' if k in ('t014', 't022') else 'April 25, 1948', FORCE) for k, lg, d in T]
SPECS.append(spec('ann_main', 'ann', os.path.join('timetables_aa', 'aa_main.csv'), 'Toledo – Ann Arbor – Cadillac – Frankfort', ['to Frankfort', 'to Toledo'], 'Ann Arbor', 'June 24, 1945', A(('Frankfort, Mich.', 'Elberta, Mich.'), ('Beulah, Mich.', 'Frankfort, Mich.'), ('Elberta, Mich.', 'Frankfort (Boat Landing), Mich.'), ('Frankfort, Mich.', 'Frankfort (Boat Landing), Mich.'))))
P13 = spec('prr_t013', 'prr', os.path.join('timetables_wab', 'wab_t013prr.csv'), 'Fort Wayne – Chicago (Wabash through trains)', ['to Chicago', 'to Fort Wayne'], 'Wabash Table 13', 'September 28, 1947', ())
P13.update(graph='sk:prrw', short='PRR', tznote=' Central standard time printed; shown in Pacific time, two hours earlier.')
SPECS.append(P13)
if __name__ == '__main__':
    dry = os.environ.get('WAB_DRY')
    if dry:
        for s in SPECS:
            if dry in ('1', s['key']): rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not L['key'].startswith(('wab_', 'ann_', 'prr_t013'))]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(SPECS)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for a, n, u in (('PRR', 'Pennsylvania Railroad', 'https://en.wikipedia.org/wiki/Pennsylvania_Railroad'), ('WAB', 'Wabash Railroad', 'https://en.wikipedia.org/wiki/Wabash_Railroad'), ('ANN', 'Ann Arbor Railroad', 'https://en.wikipedia.org/wiki/Ann_Arbor_Railroad_(1895%E2%80%931976)')):
                if not any(r[0] == a for r in rows): csv.writer(fh).writerow([a, n, u, 'America/Vancouver', 'en', ''])
