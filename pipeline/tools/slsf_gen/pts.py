"""tools/slsf_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (slsf_track), so that all the tables agree. Run after gen.py and slsf_hosts.py: python3 -W ignore tools/slsf_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, slsf_track
PT = {'St. Louis': (-90.207959, 38.629009), 'Kansas City': (-94.585725, 39.085712), 'Memphis': (-90.0596, 35.13232), 'Birmingham': (-86.798216, 33.5222), 'Wichita': (-97.33018, 37.6845), 'Tulsa': (-95.990954, 36.157001), 'Oklahoma City': (-97.51716, 35.45687), 'Dallas': (-96.80849, 32.77604), 'Fort Worth': (-97.32379, 32.74945), 'Paris': (-95.56748, 33.66137), 'Quanah': (-99.7361, 34.2995), 'Tupelo': (-88.703411, 34.25318), 'Irving': (-96.94926, 32.81498), 'Nettleton (Ark.)': (-90.640936, 35.820007)}
G = {'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'Kansas City': 'MILW_KANSAS_CITY_MO', 'Memphis': 'IC_MEMPHIS_CENTRAL_STATION_TN', 'Birmingham': 'SOU_BIRMINGHAM_AL', 'Wichita': 'ATSF_WICHITA_KS', 'Tulsa': 'ATSF_TULSA_OK', 'Oklahoma City': 'RI_OKLAHOMA_CITY_UNION_STATION_OK', 'Dallas': 'SP_DALLAS_UNION_STATION_TX', 'Fort Worth': 'SP_FORT_WORTH_UNION_STATION_TX', 'Paris': 'ATSF_PARIS_TX', 'Tupelo': 'GMO_TUPELO_MS', 'Irving': 'RI_IRVING_TX', 'Nettleton (Ark.)': 'SLSF_NETTLETON_EAST_AR'}
NA = {}; S2 = {}
SF = {'Miss.': 'MS', 'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Miss\.|Kan\.|Okla\.|Mo\.|Ark\.|Texas)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t01='MO OK TX', t09='KS MO OK', t03='KS MO AR TN', t03b='TN MS AL', t04='MO AR TN', t05='MO AR OK TX', t08='MO KS', t11='AR', t12='OK TX', t13='KS MO', t16='OK TX', t17='OK TX', t19='MO AR', t21='KS OK', t23='MO', t23b='MO', t23c='MO', t25='MS AL FL', t28='MO', t30='AR', t31='AR', t32='OK', t34='MO', t35='OK', t36='OK AR', t60='TX')
_T = open(os.path.join(D, 'tables1.txt')).read() + open(os.path.join(D, 'tables2.txt')).read()
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (('T1', 'MO', 'Seneca', 'OK'), ('T9', 'MO', 'Kansas City', 'KS', 'Baxter Springs', 'OK'), ('T3', 'MO', 'Kansas City', 'KS', 'Garland', 'MO', 'Thayer', 'AR', 'Bridge Junction', 'TN'), ('T3b', 'TN', 'Capleville', 'MS', 'Greenwood Springs', 'AL'), ('T4', 'MO', 'Holland', 'AR', 'Bridge Junction', 'TN'),
         ('T5', 'MO', 'Seligman', 'AR', 'Jenson', 'OK', 'Grant', 'TX'), ('T8', 'MO', 'Joplin', 'KS'), ('T12', 'OK', 'Eldorado', 'TX'), ('T13', 'KS', 'Opolis', 'MO'), ('T16', 'OK', 'Platter', 'TX'), ('T17', 'OK', 'Davidson', 'TX'), ('T19', 'MO', 'Naylor', 'AR'), ('T21', 'KS', 'Arkansas City', 'OK'), ('T25', 'MS', 'Forreston', 'AL', 'Atmore', 'FL'), ('T36', 'OK', 'America', 'AR'), ('T34', 'MO'), ('T35', 'OK'), ('T11', 'AR'), ('T32', 'OK'), ('T28', 'MO'), ('T23', 'MO'), ('T23b', 'MO'), ('T23c', 'MO'))
for t, *q in SPLIT:                                          # state, last station in it, state, ...
    r = _row(t); k = 0
    for i in range(0, len(q), 2):
        e = r.index(q[i + 1]) + 1 if i + 1 < len(q) else len(r)
        for n in r[k:e]: S2.setdefault(n, q[i])
        k = e
S2.update({'Pocahontas': 'AL'})
C = collections.defaultdict(list)
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': C[c['name'].lower().replace('saint ', 'st. ')].append((c['longitude'], c['latitude'], c['admin1code']))
C_ = collections.Counter()
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': k = c['name'].lower().replace('saint ', 'st. '), c['admin1code']; C_[k] = max(C_[k], c['population'])
_g, NODES, TREE = slsf_track.graph()[:3]; fwd, inv = slsf_track._T.transform, slsf_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_slsf', 'src', '*.txt'))):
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
