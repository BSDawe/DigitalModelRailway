"""tools/slr_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (slr_track), so that all the tables agree. Run after gen.py and slr_hosts.py: python3 -W ignore tools/slr_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, slr_track
PT = {'Wells': (-87.063853, 45.773194), 'Escanaba': (-87.077316, 45.754228), 'Channing': (-88.095293, 46.146446), 'Valier': (-112.2498, 48.3078), 'Conrad': (-111.94145, 48.1746), 'Rock Island': (-90.57476, 41.5123), 'Milan': (-90.5721, 41.4531), 'Taylor Ridge': (-90.669, 41.3806), 'Reynolds': (-90.672, 41.332), 'Matherville': (-90.608, 41.26), 'Gilchrist': (-90.62681, 41.20352), 'Aledo': (-90.74946, 41.20067),
      'Monmouth': (-90.6479, 40.90649), 'Cameron': (-90.52356, 40.8894), 'Galesburg': (-90.36403, 40.94385), 'Wichita Falls': (-98.49073, 33.91593), 'Graham': (-98.5963, 33.1095), 'Breckenridge': (-98.875806, 32.723257), 'Dublin': (-98.34325, 32.08334), 'Roscoe': (-100.53886, 32.44709), 'Snyder': (-100.923014, 32.73753), 'Russellville': (-93.123482, 35.276828), 'Dardanelle': (-93.147213, 35.225486),
      'El Dorado': (-92.663185, 33.204881), 'Wesson': (-92.763143, 33.117066), 'Camden': (-94.733411, 30.915295), 'Moscow': (-94.831765, 30.922408), 'Holbrook': (-110.165291, 34.900914), 'McNary': (-109.857571, 34.061703), 'Snowflake': (-110.097915, 34.513482), 'Paris': (-95.569175, 33.646123), 'Mt. Pleasant': (-94.967624, 33.156498), 'Valliant': (-95.103148, 34.002646), 'De Queen': (-94.337, 34.03641), 'Dierks': (-94.001684, 34.115135),
      'Nezperce': (-116.238294, 46.231036), 'Craigmont': (-116.466791, 46.239548), 'Trinity': (-95.372614, 30.941528), 'Livingston': (-94.932159, 30.7102), 'Culiacan': (-107.407341, 24.802832), 'Limoncito': (-107.738603, 24.754414)}
G = {'Conrad': 'GN_CONRAD_MT', 'Rock Island': 'CBQ_ROCK_ISLAND_IL', 'Gilchrist': 'CBQ_GILCHRIST_IL', 'Aledo': 'CBQ_ALEDO_IL', 'Monmouth': 'CBQ_MONMOUTH_IL', 'Cameron': 'CBQ_CAMERON_IL', 'Galesburg': 'CBQ_GALESBURG_IL', 'Wichita Falls': 'CBQ_WICHITA_FALLS_TX', 'Dublin': 'MKT_DUBLIN_TX', 'Roscoe': 'TP_ROSCOE_TX', 'De Queen': 'MKT_DE_QUEEN_AR', 'Culiacan': 'SP_CULIACAN_SIN'}
NA = {}; S2 = {}
SF = {'Kan.': 'KS', 'Okla.': 'OK', 'Mo.': 'MO', 'Ark.': 'AR', 'Texas': 'TX', 'La.': 'LA', 'Neb.': 'NE', 'Ill.': 'IL', 'Colo.': 'CO', 'Ind.': 'IN'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \((Kan\.|Okla\.|Mo\.|Ark\.|Texas|La\.|Neb\.|Ill\.|Colo\.|Ind\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t201='MI', t202='MT', t203='IL', t204='IL', t205='TX', t206='TX', t207='AR', t208='AR', t209='TX', t210='AZ', t211='TX', t212='OK AR', t213='AR', t214='ID', t215='TX', t216='SIN')
_T = ''.join(open(os.path.join(D, f'tables{i}.txt')).read() for i in (1,))
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
SPLIT = (*((t.upper(), s) for t, s in ST.items() if t != 't212'), ('T212', 'OK', 'Eagletown', 'AR'))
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
_g, NODES, TREE = slr_track.graph()[:3]; fwd, inv = slr_track._T.transform, slr_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_slr', 'src', '*.txt'))):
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
