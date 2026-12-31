"""tools/mp_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (mp_track), so that all the tables agree. Run after gen.py and mp_hosts.py: python3 -W ignore tools/mp_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, mp_track
PT = {'St. Louis': (-90.207959, 38.629009), 'Kansas City': (-94.585725, 39.085712), 'Omaha': (-95.9287, 41.25119), 'Pueblo': (-104.61332, 38.26129), 'Memphis': (-90.0556, 35.13245), 'Texarkana': (-94.04189, 33.41829), 'New Orleans': (-90.07759, 29.94581), 'Baton Rouge': (-91.18996, 30.44102), 'Beaumont': (-94.09334, 30.08049), 'Houston': (-95.35671, 29.75679), 'Galveston': (-94.80058, 29.30265),
      'Fort Worth': (-97.3262, 32.7462), 'Alexandria': (-92.444, 31.308), 'Austin': (-97.74324, 30.26684), 'Centralia': (-89.1359, 38.52883), 'Nashville': (-89.38426, 38.34817), 'Atchison': (-95.12144, 39.56025), 'Hope': (-93.5965, 33.6739), 'Lincoln': (-96.71114, 40.82074), 'Waco': (-97.094, 31.555), 'Salina': (-97.61693, 38.84745), 'Chester': (-89.83729, 37.90646), 'Little Rock': (-92.2862, 34.7497), 'San Antonio': (-98.507, 29.4275),
      **{n: tuple(q) for n, q in json.load(open(os.path.join(D, 'shared.json'))).items()}}
G = {'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'Kansas City': 'MILW_KANSAS_CITY_MO', 'Omaha': 'MILW_OMAHA_NE', 'Pueblo': 'ATSF_PUEBLO_CO', 'Memphis': 'SSW_MEMPHIS_UNION_STATION_TN', 'Texarkana': 'SSW_TEXARKANA_UNION_STATION_TX', 'New Orleans': 'SP_NEW_ORLEANS_UNION_STATION_LA', 'Baton Rouge': 'IC_BATON_ROUGE_LA', 'Beaumont': 'MKT_BEAUMONT_TX', 'Houston': 'ATSF_HOUSTON_TX', 'Galveston': 'SP_GALVESTON_UNION_STATION_TX',
     'Fort Worth': 'RI_FORT_WORTH_TEXAS_PACIFIC_STATION_TX', 'Alexandria': 'RI_ALEXANDRIA_LA', 'Austin': 'MKT_AUSTIN_TX', 'Centralia': 'IC_CENTRALIA_IL', 'Nashville': 'LN_NASHVILLE_IL', 'Atchison': 'ATSF_ATCHISON_U_D_KS', 'Hope': 'SLSF_HOPE_AR', 'Chester': 'SSW_CHESTER_IL',
     'Mauriceville': 'MKT_MAURICEVILLE_TX', 'Algoa': 'ATSF_ALGOA_TX', 'St. Gabriel': 'IC_ST_GABRIEL_LA', 'Burnside': 'IC_BURNSIDE_LA', 'Convent': 'IC_CONVENT_LA', 'Lutcher': 'IC_LUTCHER_LA', 'Garyville': 'IC_GARYVILLE_LA', 'La Place': 'IC_LA_PLACE_LA', 'Kenner': 'IC_KENNER_LA', 'Carrollton Avenue': 'IC_CARROLLTON_AVENUE_LA', 'San Marcos': 'MKT_SAN_MARCOS_TX'}
NA = {}; S2 = {}
SF = {'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX', 'La.': 'LA', 'Neb.': 'NE', 'Ill.': 'IL', 'Colo.': 'CO'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Kan\.|Okla\.|Mo\.|Ark\.|Texas|La\.|Neb\.|Ill\.|Colo\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t01='MO', t02='MO', t03='MO', t05='MO KS CO', t05a='MO KS CO', t06='MO', t08='MO', t11='MO AR TN', t12='KS', t15='MO KS', t17='MO KS', t19='MO', t20='KS', t23='MO KS NE', t25='NE', t28='NE', t33='MO KS OK AR', t33b='AR', t35='AR', t36='KS', t37='AR LA', t38='MO', t39='AR LA', t42='KS', t43='AR', t46='MO AR TX', t47='TN AR', t48='TX', t51='TX', t52='TX', t54='TN AR LA', t55='KS NE', t58='LA TX', t60='TX', t64='AR',
          t65='AR', t65b='AR', t66='AR LA', t66b='AR LA', t69='TX', t70='AR', t70b='AR LA', t71='TX', t71b='TX', t72='MO', t73='AR', t75='MO', t76='AR', t77='MO', t79='AR', t80='MO IL', t81='IL', t82='AR', t82b='AR', t85='LA', t87='TX', t87a='TX', t88='TX', t95='TX', t96='TX', t96a='TX', t96b='TX', t201='IL', t202='MO', t203='CO', t204='AR')
_T = ''.join(open(os.path.join(D, f'tables{i}.txt')).read() for i in (1, 2, 3))
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (('T1', 'MO'), ('T2', 'MO'), ('T3', 'MO'), ('T5', 'MO', 'Kansas City', 'KS', 'Horace', 'CO'), ('T5a', 'MO', 'Kansas City', 'KS', 'Horace', 'CO'), ('T6', 'MO'), ('T8', 'MO'), ('T11', 'MO', 'Cricket', 'AR', 'Bridge Junction', 'TN'), ('T12', 'KS'), ('T15', 'MO', 'Foster', 'KS'), ('T17', 'MO', 'Richards', 'KS'), ('T19', 'MO'), ('T20', 'KS'), ('T23', 'MO', 'Kansas City', 'KS', 'Reserve', 'NE'), ('T25', 'NE'), ('T28', 'NE'), ('T33', 'MO', 'Martin City', 'KS', 'Coffeyville', 'OK', 'Roland', 'AR'), ('T33b', 'AR'), ('T35', 'AR'), ('T36', 'KS'), ('T37', 'AR', 'Eudora', 'LA'), ('T38', 'MO'), ('T39', 'AR', 'Wilmot', 'LA'), ('T42', 'KS'), ('T43', 'AR'), ('T46', 'MO', 'Neelyville', 'AR', 'Hope', 'TX'), ('T47', 'TN', 'Memphis', 'AR'), ('T48', 'TX'), ('T51', 'TX'), ('T52', 'TX'), ('T54', 'TN', 'Memphis', 'AR', 'Arkla', 'LA'), ('T55', 'KS', 'Warwick', 'NE'), ('T58', 'LA', 'De Quincy', 'TX'), ('T60', 'TX'), ('T64', 'AR'), ('T65', 'AR'), ('T65b', 'AR'), ('T66', 'AR', 'Huttig', 'LA'), ('T66b', 'AR', 'Huttig', 'LA'), ('T69', 'TX'), ('T70', 'AR'), ('T70b', 'AR', 'Felsenthal', 'LA'), ('T71', 'TX'), ('T71b', 'TX'), ('T72', 'MO'), ('T73', 'AR'), ('T75', 'MO'), ('T76', 'AR'), ('T77', 'MO'), ('T79', 'AR'), ('T80', 'MO', 'St. Louis', 'IL'), ('T81', 'IL'), ('T82', 'AR'), ('T82b', 'AR'), ('T85', 'LA'), ('T87', 'TX'), ('T87a', 'TX'), ('T88', 'TX'), ('T95', 'TX'), ('T96', 'TX'), ('T96a', 'TX'), ('T96b', 'TX'), ('T201', 'IL'), ('T202', 'MO'), ('T203', 'CO'), ('T204', 'AR'))
for t, *q in SPLIT:                                          # state, last station in it, state, ...
    r = _row(t); k = 0
    for i in range(0, len(q), 2):
        e = r.index(q[i + 1]) + 1 if i + 1 < len(q) else len(r)
        for n in r[k:e]: S2.setdefault(n, q[i])
        k = e
C = collections.defaultdict(list)
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': C[c['name'].lower().replace('saint ', 'st. ')].append((c['longitude'], c['latitude'], c['admin1code']))
C_ = collections.Counter()
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': k = c['name'].lower().replace('saint ', 'st. '), c['admin1code']; C_[k] = max(C_[k], c['population'])
_g, NODES, TREE = mp_track.graph()[:3]; fwd, inv = mp_track._T.transform, mp_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_mp', 'src', '*.txt'))):
    for t in prr_check.load(f):
        b = re.fullmatch(r'(t\d+[a-z]*?)([swnoei])', t['key'])[1]
        for r in t['rows']:
            n = re.sub(r' (lv|ar)$', '', r['st'])
            if n not in R[b]: R[b].append(n)
cnt = collections.Counter(n for v in R.values() for n in v); B = {}; miss = []; big = set()
for b, v in R.items():
    P = {}; first = [t for t in v]; ends = {v[0], v[-1]}
    for n in v:
        if n in PT: continue
        h = HAND.get(f'{b}|{n}') or HAND.get(n)
        if isinstance(h, dict): h = next((q for s, q in h.items() if s in ST[b].split() and (len(set(h) & set(ST[b].split())) == 1 or s == TWO.get((b, n)))), None)
        if h: P[n] = h; continue
        if cnt[n] < 2 and n not in ends: continue
        q = []
        for lo, la, s in C.get(re.sub(r'\s*\(.*?\)', '', n).lower(), []):
            if s in ST[b].split() and TWO.get((b, n), s) == s and (S2.get(n) in (None, s) or S2.get(n) not in ST[b].split()):
                d, i = TREE.query(fwd(lo, la))
                if d < 1800: q.append((d + (0 if s == ST[b].split()[0] or TWO.get((b, n), ST[b].split()[0] if b in FIRST else s) == s else 1e5) + (1e5 if TWO.get((b, n), s) != s else 0), [round(x, 6) for x in inv(*NODES[i])]))
        if q: P[n] = min(q)[1]
        else: miss.append((b, n, 'END' if n in ends else ''))
    B[b] = dict(pt=P); big |= {n for n in v if n in PT or n in ends or any(s in ST[b].split() and C_[n_, s] >= 2500 for n_ in (re.sub(r'\s*\(.*?\)', '', n).lower(),) for s in ST[b].split())}
open(os.path.join(D, 'principal.txt'), 'w').write('\n'.join(sorted(big)))
json.dump(dict(_pt=PT, _gid=G, _names=NA, _st=S2, states=ST, bases=B), open(os.path.join(D, 'points.json'), 'w'), indent=0, ensure_ascii=False); print('no point:', miss); print(set(R) - set(ST), set(ST) - set(R))
