"""tools/tp_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (tp_track), so that all the tables agree. Run after gen.py and tp_hosts.py: python3 -W ignore tools/tp_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, tp_track
PT = {'Texarkana': (-94.04189, 33.41829), 'Longview': (-94.73079, 32.49325), 'Marshall': (-94.3675, 32.55194), 'Dallas': (-96.80849, 32.77604), 'Fort Worth': (-97.3262, 32.7462), 'Sierra Blanca': (-105.33864, 31.16778), 'El Paso': (-106.49462, 31.75801), 'New Orleans': (-90.068131, 29.93746), 'Alexandria': (-92.444, 31.308),
      'Shreveport': (-93.7575, 32.513), 'Shreveport Texas Avenue': (-93.7595, 32.4931), 'Tinsman': (-92.35118, 33.62453), 'Warren': (-92.068761, 33.615234), 'Huntingburg': (-86.952756, 38.299175), 'Corydon Junction': (-86.099416, 38.30298), 'Lufkin': (-94.73192, 31.33509), 'Keltys': (-94.756, 31.365752), 'Manitou': (-104.931051, 38.856044), 'Summit': (-105.042362, 38.840773), 'Chireno': (-94.352818, 31.500506),
      'Ferdinand': (-86.865687, 38.221342), 'Corydon': (-86.128242, 38.212503), 'Banks': (-92.271083, 33.57706), 'Prosser': (-94.71507, 31.366846),
      **{n: tuple(q) for n, q in json.load(open(os.path.join(D, 'shared.json'))).items()}}
G = {'Texarkana': 'SSW_TEXARKANA_UNION_STATION_TX', 'Longview': 'MP_LONGVIEW_TX', 'Dallas': 'SP_DALLAS_UNION_STATION_TX', 'Fort Worth': 'RI_FORT_WORTH_TEXAS_PACIFIC_STATION_TX', 'Sierra Blanca': 'SP_SIERRA_BLANCA_TX', 'El Paso': 'SP_EL_PASO_UNION_STATION_TX', 'Alexandria': 'RI_ALEXANDRIA_LA', 'Tinsman': 'RI_TINSMAN_AR', 'Huntingburg': 'SOU_HUNTINGBURG_IN', 'Corydon Junction': 'SOU_CORYDON_JUNCTION_IN', 'Lufkin': 'SP_LUFKIN_TX',
     **json.load(open(os.path.join(D, 'shared_gid.json')))}
NA = {}; S2 = {}
SF = {'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX', 'La.': 'LA', 'Neb.': 'NE', 'Ill.': 'IL', 'Colo.': 'CO'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Kan\.|Okla\.|Mo\.|Ark\.|Texas|La\.|Neb\.|Ill\.|Colo\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t1='TX', t2='LA TX', t3='TX', t4='LA TX', t5='TX AR LA', t101='TX', t102='TX', t103='AR', t104='CO', t105='IN', t106='IN')
_T = ''.join(open(os.path.join(D, f'tables{i}.txt')).read() for i in (1, 2))
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (('T1', 'TX'), ('T2', 'LA', 'Shreveport', 'TX'), ('T4', 'LA', 'Greenwood (La.)', 'TX'), ('T3', 'TX'), ('T5', 'TX', 'Texarkana', 'AR', 'Doddridge', 'LA'), ('T101', 'TX'), ('T102', 'TX'), ('T103', 'AR'), ('T104', 'CO'), ('T105', 'IN'), ('T106', 'IN'))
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
_g, NODES, TREE = tp_track.graph()[:3]; fwd, inv = tp_track._T.transform, tp_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_tp', 'src', '*.txt'))):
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
