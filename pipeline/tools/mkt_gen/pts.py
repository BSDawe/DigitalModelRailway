"""tools/mkt_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (mkt_track), so that all the tables agree. Run after gen.py and mkt_hosts.py: python3 -W ignore tools/mkt_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, mkt_track
PT = {'St. Louis': (-90.207959, 38.629009), 'Washington Avenue': (-90.18445, 38.62943), 'Kansas City': (-94.585725, 39.085712), 'Paola': (-94.8873, 38.5746), 'Tulsa': (-95.990954, 36.157001), 'Bartlesville': (-95.98059, 36.75085), 'Dallas': (-96.80849, 32.77604), 'Fort Worth': (-97.3262, 32.7462), 'Wichita Falls': (-98.49073, 33.91593), 'Moberly': (-92.436169, 39.419131), 'Vinita': (-95.15341, 36.63944),
      'Joplin': (-94.50735, 37.085344), 'Texarkana': (-94.04189, 33.41829), 'Shreveport': (-93.75514, 32.49712), 'Hope': (-93.5965, 33.6739), 'New Orleans': (-90.076035, 29.948024), 'Nacogdoches': (-94.659041, 31.60314), 'Calgary': (-94.121915, 31.621874), 'Bienville': (-92.971885, 32.363237), 'Gibsland': (-93.051527, 32.546304)}
G = {'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'Washington Avenue': 'NYC_WASHINGTON_AVENUE_MO', 'Kansas City': 'MILW_KANSAS_CITY_MO', 'Paola': 'SLSF_PAOLA_KS', 'Tulsa': 'ATSF_TULSA_OK', 'Bartlesville': 'ATSF_BARTLESVILLE_OK', 'Dallas': 'SP_DALLAS_UNION_STATION_TX', 'Fort Worth': 'RI_FORT_WORTH_TEXAS_PACIFIC_STATION_TX', 'Wichita Falls': 'CBQ_WICHITA_FALLS_TX', 'Moberly': 'WAB_MOBERLY_MO', 'Vinita': 'SLSF_VINITA_OK',
     'Texarkana': 'SSW_TEXARKANA_UNION_STATION_TX', 'Shreveport': 'SP_SHREVEPORT_UNION_STATION_LA', 'Hope': 'SLSF_HOPE_AR', 'Nacogdoches': 'SP_NACOGDOCHES_TX', 'Calgary': 'ATSF_CALGARY_TX', 'Bienville': 'NLG_BIENVILLE_LA', 'Gibsland': 'IC_GIBSLAND_LA', 'New Orleans': 'LNA_NEW_ORLEANS_RAMPART_STREET_LA', 'Joplin': 'KCS_JOPLIN_UNION_DEPOT_MO',
     'Muskogee (KOG)': 'KOG_MUSKOGEE_OK', 'Durant (KOG)': 'KOG_DURANT_OK', 'Denison (KOG)': 'KOG_DENISON_TX'}
NA = {}; S2 = {}
SF = {'Miss.': 'MS', 'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX', 'La.': 'LA'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Miss\.|Kan\.|Okla\.|Mo\.|Ark\.|Texas|La\.|KOG)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF.get(n[1]) or ('TX' if n[0] == 'Denison' else 'OK')
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t01='MO KS', t02='MO KS', t03='KS OK TX', t03b='TX', t03c='TX', t04='TX', t05='KS OK', t06='MO', t08='KS', t09='OK', t10='MO KS', t11='KS', t12='MO', t13='OK', t14='TX', t15='OK TX', t16='TX', t17='OK TX', t18='TX', t19='TX', t21='MO KS', t24='TX',
          t71='MO KS AR OK TX LA', t72='LA', t73='LA', t76='AR LA', t80='TX', t81='LA', t82='MS', t83='OK TX')
_T = ''.join(open(os.path.join(D, f'tables{i}.txt')).read() for i in (1, 2, 3))
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (('T1', 'MO', 'Eve', 'KS'), ('T2', 'MO', 'Kansas City', 'KS'), ('T3', 'KS', 'Chetopa', 'OK', 'Colbert', 'TX'), ('T5', 'KS', 'Coffeyville', 'OK'), ('T8', 'KS'), ('T9', 'OK'), ('T10', 'MO', 'West Line', 'KS'), ('T6', 'MO'), ('T11', 'KS'), ('T12', 'MO'), ('T13', 'OK'), ('T3b', 'TX'), ('T3c', 'TX'), ('T4', 'TX'), ('T14', 'TX'),
         ('T15', 'OK', 'Devol', 'TX'), ('T16', 'TX'), ('T17', 'OK', 'Hollis', 'TX'), ('T18', 'TX'), ('T19', 'TX'), ('T21', 'MO', 'Joplin', 'KS'), ('T24', 'TX'),
         ('T71', 'MO', 'Richards', 'KS', 'Pittsburg', 'MO', 'Noel', 'AR', 'Siloam Springs', 'OK', 'Page', 'AR', 'Ashdown', 'TX', 'Bloomburg', 'LA', 'Starks', 'TX'), ('T72', 'LA'), ('T73', 'LA'), ('T76', 'AR', 'Taylor (Ark.)', 'LA'), ('T80', 'TX'), ('T81', 'LA'), ('T82', 'MS'), ('T83', 'OK', 'Gover', 'TX'))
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
_g, NODES, TREE = mkt_track.graph()[:3]; fwd, inv = mkt_track._T.transform, mkt_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_mkt', 'src', '*.txt'))):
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
