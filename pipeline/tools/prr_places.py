"""Where the Pennsylvania's stations are: every table is laid along the track between the stations with a known point (PT) and the others are placed by their printed miles (U.S. Cities points where the
print and the track disagree). Writes timetables_prr/places.json: {base: [[station key, printed name, mile, metres along]], ...} and the points. Used by tools/prr_lines.py. Run: python3 -W ignore tools/prr_places.py [-v]"""
import csv, glob, json, math, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]
import networkx as nx
SYS = os.environ.get('RAIL_SYS', 'prr')                             # 'rdg': tools/rdg_lines.py runs this for the Reading
if SYS == 'rdg': import rdg_track as prr_track
elif SYS == 'bo': import bo_track as prr_track                      # tools/bo_lines.py, the Baltimore & Ohio
elif SYS == 'erie': import erie_track as prr_track                  # tools/erie_lines.py, the Erie
elif SYS in ('nw', 'nkp', 'atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl'): import importlib; prr_track = importlib.import_module(SYS + '_track')     # tools/nw_lines.py, tools/nkp_lines.py
elif SYS == 'cnj': import cnj_track as prr_track                    # tools/cnj_lines.py, the Central R.R. of New Jersey
else: import prr_track
from prr_check import load
from shapely.geometry import LineString
MI = 1609.344
PT = {'New York (Penna. Station)': (-73.99362, 40.75034), 'Jersey City (Exchange Place)': (-74.0325, 40.7163), 'Newark': (-74.164207, 40.73448), 'Elizabeth': (-74.2152, 40.6676), 'Rahway': (-74.2774, 40.6063), 'New Brunswick': (-74.4461, 40.4969),
      'Princeton Junction': (-74.6235, 40.3163), 'Princeton': (-74.6590, 40.3432), 'Trenton': (-74.7550, 40.2187), 'North Philadelphia': (-75.1547, 39.9970), 'Philadelphia (30th St.)': (-75.1820, 39.9557), 'Philadelphia (Broad St.)': (-75.1652, 39.9535), 'Philadelphia (Broad St. Suburban Station)': (-75.1676, 39.9539),
      'East Liberty': (-79.917456, 40.459904), 'Roup': (-79.933431, 40.456359), 'Shadyside': (-79.94158, 40.454073), 'Frankford Junction': (-75.09905, 40.0016), 'Glassboro': (-75.1223, 39.7056), 'Hudson': (-81.4406, 41.2377), 'Morrow': (-84.1318, 39.3544), 'Alliance': (-81.0955, 40.9222), 'Winslow Junction': (-74.8418, 39.6610), 'Perth Amboy': (-74.2738, 40.5094), 'South Amboy': (-74.2816, 40.4849), 'Red Bank': (-74.0740, 40.3484), 'Long Branch': (-73.9841, 40.2970), 'Asbury Park and Ocean Grove': (-74.0146, 40.2153), 'Bay Head Junction': (-74.0464, 40.0771),
      'Jamesburg': (-74.4444, 40.3556), 'Monmouth Junction': (-74.5460, 40.3785), 'Freehold': (-74.2756, 40.2590), 'Sea Girt': (-74.0437, 40.1287), 'Phillipsburg': (-75.1960, 40.6905), 'Trenton (Clinton St.)': (-74.7550, 40.2187),
      'Camden': (-75.1313, 39.9455), 'Broadway (Camden)': (-75.1200, 39.9437), 'Mt. Holly': (-74.7877, 39.9930), 'Toms River': (-74.1979, 39.9500), 'Burlington': (-74.8577, 40.0785), 'Chestnut Hill': (-75.2050, 40.0764), 'Allen Lane': (-75.1947, 40.0577),
      'Youngstown': (-80.650515, 41.094461), 'Niles': (-80.761348, 41.176651), 'New Castle Junction': (-80.379675, 40.968524),      # No. 9 / 10's own table was laid by Alliance without them (24 Dec 2026)
      'Bowie': (-76.7790, 39.0070), 'Wilmington': (-75.5511, 39.7367), 'Baltimore (Penna. Station)': (-76.6157, 39.3075), 'Baltimore (Calvert Station)': (-76.6117, 39.2967), 'Perryville': (-76.0735, 39.5582), 'Washington (Union Station)': (-77.006271, 38.897568), 'West Chester': (-75.5960, 39.9580), 'Chester': (-75.3601, 39.8496), 'Woodbine Junction': (-74.7955, 39.2301), 'Media': (-75.3952, 39.9144),
      'Delmar': (-75.5772, 38.4560), 'Harrington (Milford)': (-75.5777, 38.9237), 'Salisbury': (-75.5994, 38.3660), 'Princess Anne': (-75.6927, 38.2028), 'Cape Charles': (-76.0200, 37.2660), 'Clayton (Smyrna)': (-75.6340, 39.2905), 'Townsend': (-75.6916, 39.3951), 'Seaford': (-75.6110, 38.6412), 'Crisfield': (-75.8538, 37.9835),
      'York': (-76.7281, 39.9712), 'Harrisburg': (-76.8771, 40.2616), 'Lancaster': (-76.3079, 40.0539), 'Paoli': (-75.4838, 40.0429), 'Hagerstown': (-77.7260, 39.6410), 'Columbia': (-76.5080, 40.0320),
      'Altoona': (-78.4014, 40.5146), 'Huntingdon': (-78.0121, 40.4837), 'Lewistown (State College)': (-77.5800, 40.5880), 'Tyrone': (-78.2405, 40.6677), 'Sunbury': (-76.792774, 40.861954), 'Northumberland': (-76.7968, 40.887227), 'Pittsburgh (Penna. Station)': (-79.9920, 40.4446), 'Johnstown': (-78.9218, 40.3296), 'Greensburg': (-79.5469, 40.3047), 'Latrobe': (-79.3850, 40.3172), 'West Brownsville Junction': (-79.880837, 40.032397), 'Brownsville': (-79.893398, 40.020926),
      'Buffalo (Central Terminal)': (-78.829731, 42.88928), 'Canandaigua': (-77.279422, 42.887995), 'Erie': (-80.0850, 42.1210), 'Alliance': (-81.0990, 40.9200), 'Crestline': (-82.7410, 40.7870), 'Fort Wayne': (-85.136296, 41.071333), 'Gary': (-87.3366, 41.58109), 'Englewood': (-87.6269, 41.7797), 'Chicago (Union Station)': (-87.638975, 41.878747),
      'Valparaiso': (-87.0611, 41.4731), 'Columbus': (-83.000608, 39.971326), 'Dayton': (-84.194954, 39.754439), 'Indianapolis': (-86.15989, 39.762092), 'St. Louis': (-90.20796, 38.629009), 'Cincinnati (Union Terminal)': (-84.5378, 39.1100), 'Cleveland (Penna. Station)': (-81.6930, 41.5060), 'Toledo (Summit Street Station)': (-83.5330, 41.6560),
      'Detroit (Fort Street Station)': (-83.054339, 42.327308), 'Mackinaw City': (-84.724444, 45.779984), 'Cadillac': (-85.401375, 44.249184), 'Traverse City': (-85.616705, 44.755468), 'Kalamazoo': (-85.584271, 42.295593), 'Washington, Pa. (Main Street)': (-80.2450, 40.1690), 'Louisville (10th and Broadway)': (-85.7690, 38.2470)}
CITY = {}
for r in csv.DictReader(open(os.path.join(H, 'places', 'us', 'us_cities.csv'))): CITY.setdefault(r['CITY'].lower(), []).append((float(r['LONGITUDE']), float(r['LATITUDE']), r['STATE_CODE']))
if SYS in ('atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl'):                                                 # GeoNames' towns in place of the U.S. Cities file, whose points are often miles out in the West (pip install geonamescache)
    import geonamescache
    import unicodedata
    plain = lambda s: unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower()
    MXST = dict(zip((f'{i:02d}' for i in range(1, 33)), 'AGU BCN BCS CAM CHP CHH COA COL DIF DUR GUA GRO HID JAL MEX MIC MOR NAY NLE OAX PUE QUE ROO SLP SIN SON TAB TAM TLA VER YUC ZAC'.split()))      # GeoNames' first-level codes of Mexico
    _C = {} if SYS == 'ndm' else CITY; CITY = {}
    for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
        if SYS == 'ndm':
            if c['countrycode'] == 'MX': CITY.setdefault(re.sub(r'^ciudad ', '', plain(c['name'])), []).append((c['longitude'], c['latitude'], MXST[c['admin1code']]))
            continue
        if c['countrycode'] == 'US': CITY.setdefault(c['name'].lower().replace('saint ', 'st. ').replace('fort ', 'ft. ') if c['name'].startswith('Saint ') else c['name'].lower(), []).append((c['longitude'], c['latitude'], c['admin1code']))
    for k, v in _C.items():
        for x in v:
            if not any(y[2] == x[2] for y in CITY.get(k, [])): CITY.setdefault(k, []).append((*x, 'rough'))
def bare(n): return re.sub(r'\s*\(.*?\)', '', re.sub(r', (Pa|O|Ohio|Ind|Ill|Mich|W\. Va|Md|Del|N\. Y)\.?(?= |$)', '', n)).replace('Mt.', 'Mount').strip()
strip = lambda s: re.sub(r' (lv|ar)$', '', s)
ED = json.load(open(os.path.join(H, 'timetables_' + SYS, 'lines.json')))
if SYS != 'prr': PT = {k: tuple(v) for k, v in ED.pop('_pt').items()}; ED = {k: v for k, v in ED.items() if k[0] != '_'}
#     # bases: {base: {tables:[...], states, pt:{name:[lon,lat]}, drop:[names]}}
def tables():
    T = {}
    if SYS != 'prr':
        for f in sorted(glob.glob(os.path.join(H, 'timetables_' + SYS, 'src', '*.txt'))):
            for t in load(f): T[t['key']] = t
        return T
    for f in sorted(glob.glob(os.path.join(H, 'timetables_prr', 'src', '*.txt'))):
        for t in load(f): T[t['key']] = t
    for f in sorted(glob.glob(os.path.join(H, 'timetables_prsl', 'src', 'p35[2-6]*.txt'))):         # the Pennsylvania-Reading Seashore Lines
        for t in load(f):
            if t['key'] in ('s6c', 's6d'): continue                   # connections, printed in full in Table 9
            for r in t['rows']: r['st'] = re.sub(r'^Camden \(Federal Street\)', 'Camden', r['st'])
            T[t['key']] = t
    for f in sorted(glob.glob(os.path.join(H, 'timetables_lirr', 'src', '*.txt'))):                  # the Long Island (tools/lirr_lines.py)
        for t in load(f): T[t['key']] = t
    U = [l.rstrip('\n').split(',') for l in open(os.path.join(H, 'timetables_prr', 'src', 'p293_296_princeton.csv')) if l[0] in 'io']       # the Princeton shuttle: unnumbered
    mm = lambda x: int(x[:-1].split('.')[0]) % 12 * 60 + int(x[:-1].split('.')[1]) + (720 if x[-1] == 'p' else 0)
    for k, w, names in (('t022po', 'out', ('Princeton Junction', 'Princeton')), ('t022pi', 'in', ('Princeton', 'Princeton Junction'))):
        u = [r for r in U if r[0] == w and not (w == 'out' and r[2] == '6.14a')]; dn = 'Mon Tue Wed Thu Fri Sat Sun'.split()      # 6.09 and 6.14 a.m. are one trip: 6.09
        T[k] = dict(key=k, title='22 Princeton', cols=[f'{w}{i}x' for i in range(1, len(u) + 1)], days=['daily' if r[1] == '1' * 7 else ','.join(d for d, b in zip(dn, r[1]) if b == '1') for r in u], names={}, notes=[],
                    rows=[dict(mile=2.7 * j, st=n, sec='A', tz='E', cells=[('', mm(r[2 + j]), mm(r[2 + j]) + (1440 if j and mm(r[3]) < mm(r[2]) else 0)) for r in u]) for j, n in enumerate(names)])
    for k in ('t013w', 't013e'):                                   # each part of Table 13 starts its own clock: one clock for the column; Pittsburgh by its full name
        for r in T[k]['rows']: r['st'] = re.sub(r'^Lewistown$', 'Lewistown (State College)', r['st'])
        for r in T[k]['rows']: r['st'] = re.sub(r'^Pittsburgh\b(?! \()', 'Pittsburgh (Penna. Station)', r['st'])
        for i in range(len(T[k]['cols'])):
            last = {}
            for r in T[k]['rows']:
                c = r['cells'][i]
                if not isinstance(c, tuple) or r['mile'] is None: continue
                w = 'w' if re.match('Washington|Baltimore|York', r['st']) else 'n'
                p = last.get('n')
                if w == 'n':
                    n = 0
                    while p is not None and c[1] + n < p - 60: n += 1440
                    if n: r['cells'][i] = c = (c[0], c[1] + n, c[2] + n)
                    last['n'] = c[2]
    return T
def merged(T, keys, drop=()):
    """the stations of a table's two directions in one order, with miles: the first table's order; a station only in another table goes in by its mile"""
    out = []
    for k in keys:
        R = []
        for r in T[k]['rows']:
            n = strip(r['st'])
            if n not in drop and (not R or R[-1][0] != n): R.append([n, r['mile']])
        if not out: out = R; continue
        a = {n: m for n, m in out}; com = [(a[n], m) for n, m in R if n in a]
        s = 1 if (com[-1][0] - com[0][0]) * (com[-1][1] - com[0][1]) > 0 else -1
        off = sorted(x - s * y for x, y in com)[len(com) // 2]
        for n, m in R:
            if n not in a:
                x = s * m + off; i = next((i for i, (q, y) in enumerate(out) if y > x), len(out)); out.insert(i, [n, round(x, 1)]); a[n] = x
    return out
G, NODES, TREE = prr_track.graph(); fwd, inv = prr_track._T.transform, prr_track._I.transform
def snap(p, lim):
    d, i = TREE.query(fwd(*p)); return (NODES[i], d) if d <= lim else (None, d)
def path(a, b):
    try: return nx.shortest_path(G, a, b, weight='w')
    except nx.NetworkXNoPath: return None
def lay(base, T, verbose=False):
    B = ED[base]; S = [list(x) for x in B['rows']] if B.get('rows') else [x for x in merged(T, B['tables'], B.get('drop', ())) if not B.get('only') or x[0] in B['only']]; n = len(S); pts = dict(PT, **{k: tuple(v) for k, v in B.get('pt', {}).items()}); st = B['states'].split(); log = []
    A = {}                                                       # index -> node
    for i, (nm, m) in enumerate(S):
        if nm in pts and nm not in B.get('nopt', ()):
            nd, d = snap(pts[nm], 2500)
            if nd is None: log.append(f'  {base}: {nm} is {d:.0f} m from the track')
            else:
                A[i] = nd
                if d > 500: log.append(f'  {base}: {nm} moved {d:.0f} m to the track')
    def city(i, lim=1500):
        best = None
        for lo, la, s, *rough in CITY.get(bare(S[i][0]).lower(), []):
            if s in st and not (rough and lim < 2000):
                nd, d = snap((lo, la), lim)
                if nd is not None and (best is None or d < best[1]): best = (nd, d)
        return best and best[0]
    for i in sorted((0, n - 1), key=lambda i: S[i][0] in B.get('toward', {})):
        if i not in A and S[i][0] in B.get('toward', {}):            # an end station by its miles along the track toward a point
            o = min(A, key=lambda k: abs(k - i)); p = path(A[o], snap(B['toward'][S[i][0]], 9000)[0]); q = LineString(p).interpolate(abs(S[i][1] - S[o][1]) * MI).coords[0]; A[i] = NODES[TREE.query(q)[1]]
        if i not in A:
            c = city(i, 3000)
            if c is None: raise SystemExit(f'{base}: no point for the end station {S[i][0]}')
            A[i] = c; log.append(f'  {base}: end {S[i][0]} at the U.S. Cities point')
    P = {}
    def seg(i, j):
        if (i, j) not in P:
            p = path(A[i], A[j]); P[i, j] = (p, LineString(p).length / MI if p and len(p) > 1 else None)
        return P[i, j]
    # city points where print and track disagree
    ks = sorted(A)
    for i, j in list(zip(ks, ks[1:])):
        p, L = seg(i, j); dm = S[j][1] - S[i][1]
        if not B.get('nocity') and (SYS in ('atsf', 'co', 'ri', 'sou', 'cbq', 'ndm', 'ln', 'nc', 'wpr', 'acl', 'cnw', 'sal', 'gmo', 'cga', 'slsf', 'mkt', 'mp', 'tp', 'cei', 'slr', 'cgw', 'mstl') or L is None or abs(L - dm) > max(.6, .012 * dm)):
            last = i
            for k in range(i + 1, j):
                if S[k][1] - S[last][1] < 6 or S[j][1] - S[k][1] < 4: continue
                c = city(k, 900)
                if c is None: continue
                A[k] = c; q1, q2 = seg(last, k), seg(k, j)
                if q1[1] is None or q2[1] is None or abs(q1[1] - (S[k][1] - S[last][1])) > max(1.2, .06 * (S[k][1] - S[last][1])): del A[k]; continue
                last = k
    ks = sorted(A); R = []; full = []; pos = 0.0
    for i, j in zip(ks, ks[1:]):
        p, L = seg(i, j); dm = S[j][1] - S[i][1]
        if p is None: log.append(f'  {base}: NO TRACK {S[i][0]} - {S[j][0]}'); p = [A[i], A[j]]; L = LineString(p).length / MI
        elif abs((L or 0) - dm) > max(1.0, .03 * dm): log.append(f'  {base}: {S[i][0]} - {S[j][0]} {L or 0:.1f} mi of track, {dm:.1f} printed')
        ls = LineString(p) if len(p) > 1 else None
        for k in range(i, j):
            f = (S[k][1] - S[i][1]) / dm if dm > 0 else 0; q = ls.interpolate(f, normalized=True).coords[0] if ls else A[i]
            R.append((S[k][0], S[k][1], tuple(round(v, 6) for v in inv(*q)), k in A))
    R.append((S[-1][0], S[-1][1], tuple(round(v, 6) for v in inv(*A[n - 1])), True))
    tot = sum(seg(i, j)[1] or 0 for i, j in zip(ks, ks[1:]))
    log.insert(0, f'{base:7s} {S[0][0]} - {S[-1][0]}: {n} stations, {tot:.1f} mi of track, {S[-1][1] - S[0][1]:.1f} printed; points {len(A)}')
    return R, log
if __name__ == '__main__':
    T = tables(); OUT = {}; only = [a for a in sys.argv[1:] if a[0] != '-']
    for b in ED:
        if b.startswith('_') or only and b not in only: continue
        try: OUT[b], log = lay(b, T)
        except SystemExit as e: print(e); continue
        print('\n'.join(log))
    if not only: json.dump(OUT, open(os.path.join(H, 'timetables_' + SYS, 'places.json'), 'w'), separators=(',', ':'), ensure_ascii=False)
