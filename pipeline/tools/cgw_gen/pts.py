"""tools/cgw_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (cgw_track), so that all the tables agree. Run after gen.py and cgw_hosts.py: python3 -W ignore tools/cgw_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, cgw_track
PT = {'Chicago': (-87.63416, 41.87401), 'Forest Park': (-87.80257, 41.87296), 'Sycamore': (-88.689, 41.993), 'Galena Junction': (-90.441, 42.372), 'Dubuque': (-90.657, 42.501), 'Oelwein': (-91.915, 42.675), 'St. Paul': (-93.08499, 44.94703), 'Minneapolis': (-93.26798, 44.98601), 'Hayfield': (-92.85, 43.891),
      'Des Moines': (-93.62288, 41.58378), 't305|Des Moines': (-93.6221, 41.5824), 'St. Joseph': (-94.8521, 39.7588), 'Leavenworth': (-94.90879, 39.31869), 'Kansas City': (-94.58572, 39.08571), 'Omaha': (-95.9297, 41.2506), 'Council Bluffs': (-95.86, 41.253), 'Rochester': (-92.462, 44.025), 'Red Wing': (-92.537, 44.565),
      'Oskaloosa': (-92.6508, 41.2948), 'Keithsburg': (-90.948, 41.107), 'Peoria': (-89.621, 40.669), 'Albert Lea': (-93.37, 43.639), 'Albia': (-92.80765, 41.03278), 'Marshalltown': (-92.906, 42.043), 'Watertown': (-97.113, 44.903), 'Tara': (-94.295, 42.5), 't304|Fort Dodge': (-94.1925, 42.4999), 't305|Fort Dodge': (-94.1925, 42.4999), 't303|Randolph': (0, 0),
      'Newton': (-93.045, 41.702), 'Story City': (-93.601, 42.184), 'Leola': (-98.9506, 45.7242), 'Conde': (-98.1007, 45.16)}
del PT['t303|Randolph']
G = {'Chicago': 'CP_CHICAGO_GRAND_CENTRAL_ILL', 'Forest Park': 'CP_FOREST_PARK_ILL', 'St. Paul': 'CP_ST_PAUL', 'Minneapolis': 'GN_MINNEAPOLIS', 'Des Moines': 'MILW_DES_MOINES_IA', 'St. Joseph': 'ATSF_ST_JOSEPH_MO', 'Kansas City': 'MILW_KANSAS_CITY_MO', 'Omaha': 'CBQ_OMAHA_BURLINGTON_STATION_NE', 'Albia': 'WAB_ALBIA_IA'}
NA = {}; S2 = {}
SF = {'Minn.': 'MN', 'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX', 'La.': 'LA', 'Neb.': 'NE', 'Ill.': 'IL', 'Colo.': 'CO', 'Ind.': 'IN'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Kan\.|Okla\.|Mo\.|Ark\.|Texas|La\.|Neb\.|Ill\.|Colo\.|Ind\.|Minn\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t1='IL IA MN', t2='IA MO KS', t3='MN IA NE', t6='IA', t8='IA MN', t9='MN', t301='IA IL', t302='MN IA', t303='MN SD', t304='IA', t305='MN IA', t307='IA', t308='IA', t309='IA', t310='SD')
_T = ''.join(open(os.path.join(D, f'tables{i}.txt')).read() for i in (1,))
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (('T1', 'IL', 'Galena Junction', 'IA', 'Bailey', 'MN'), ('T2', 'IA', 'Athelstan', 'MO', 'West Platte', 'KS', 'Kansas City (Kan.)', 'MO'), ('T3', 'MN', 'Lyle', 'IA', 'Council Bluffs', 'NE'), ('T6', 'IA'), ('T8', 'IA', 'McIntire', 'MN'), ('T9', 'MN'))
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
_g, NODES, TREE = cgw_track.graph()[:3]; fwd, inv = cgw_track._T.transform, cgw_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_cgw', 'src', '*.txt'))):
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
