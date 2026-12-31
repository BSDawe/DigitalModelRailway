"""tools/cei_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (cei_track), so that all the tables agree. Run after gen.py and cei_hosts.py: python3 -W ignore tools/cei_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, cei_track
PT = {'Chicago': (-87.62921, 41.87167), 'Englewood': (-87.63963, 41.77985), 'Kensington': (-87.61966, 41.6825), 'Dolton': (-87.612228, 41.642832), 'Danville': (-87.617906, 40.136099), 'Evansville': (-87.577833, 37.976592), 'St. Louis': (-90.207959, 38.629009), 'Washington Avenue': (-90.18248, 38.62917), 'Hillsboro': (-89.470883, 39.160697), 'Nokomis': (-89.283938, 39.302954),
      'Livingston': (-89.764611, 38.969135), 'Tuscola': (-88.287005, 39.798536), 'Arthur': (-88.471649, 39.717411), 'St. Anne': (-87.712174, 41.024601), 'Terre Haute': (-87.40258, 39.47343), 'Vincennes': (-87.51692, 38.68192), 'Thebes': (-89.4623, 37.2174), 'Joppa': (-88.84448, 37.201957), 'Pana': (-89.08013, 39.39279)}
G = {'Chicago': 'CN_CHICAGO_DEARBORN_ILL', 'Englewood': 'WAB_ENGLEWOOD_63D_ST_IL', 'Kensington': 'CWI_KENSINGTON_IL', 'Dolton': 'CWI_DOLTON_IL', 'Danville': 'WAB_DANVILLE_IL', 'Evansville': 'LN_EVANSVILLE_IN', 'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'Washington Avenue': 'NYC_WASHINGTON_AVENUE_MO', 'Hillsboro': 'NYC_HILLSBORO_ILL', 'Nokomis': 'NYC_NOKOMIS_ILL',
     'Livingston': 'NYC_LIVINGSTON_ILL', 'Tuscola': 'BO_TUSCOLA_IL', 'Arthur': 'PRR_ARTHUR_IL', 'St. Anne': 'NYC_ST_ANNE_ILL'}
NA = {}; S2 = {}
SF = {'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX', 'La.': 'LA', 'Neb.': 'NE', 'Ill.': 'IL', 'Colo.': 'CO', 'Ind.': 'IN'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Kan\.|Okla\.|Mo\.|Ark\.|Texas|La\.|Neb\.|Ill\.|Colo\.|Ind\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t1='IL IN', t2='IN', t7='IL MO', t8='IL', t9='IL', t10='IL')
_T = ''.join(open(os.path.join(D, f'tables{i}.txt')).read() for i in (1,))
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (('T1', 'IL', 'Danville', 'IN'), ('T2', 'IN'), ('T7', 'IL', 'Livingston', 'MO'), ('T8', 'IL'), ('T9', 'IL'), ('T10', 'IL'))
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
_g, NODES, TREE = cei_track.graph()[:3]; fwd, inv = cei_track._T.transform, cei_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_cei', 'src', '*.txt'))):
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
