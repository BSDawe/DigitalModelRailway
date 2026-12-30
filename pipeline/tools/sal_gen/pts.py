"""tools/sal_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (sal_track), so that all the tables agree. Run after gen.py and sal_hosts.py: python3 -W ignore tools/sal_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, sal_track
PT = {'Richmond (Main Street Station)': (-77.429108, 37.534256), 'Savannah': (-81.100328, 32.072711), 'Jacksonville': (-81.672345, 30.32695), 'Atlanta (Terminal Station)': (-84.397529, 33.753066), 'Birmingham': (-86.798216, 33.5222), 'Montgomery': (-86.314283, 32.380886), 'Tampa': (-82.450667, 27.953216), 'Plant City': (-82.1210, 28.0157), 'Ocala': (-82.135029, 29.192837), 'Durham': (-78.904881, 35.99619), 'Wilmington': (-77.951584, 34.241688), 'Chattahoochee': (-84.841235, 30.685386),
      'Macon (Terminal Station)': (-83.62531, 32.829917), 'Oneida': (-84.51347, 36.498253), 'York (Southern)': (-88.298277, 32.484476), 'Fernwood': (-90.445768, 31.187646), 'Gracey': (-87.665152, 36.87894),
      'Portsmouth': (-76.298906, 36.830747), 'Raleigh': (-78.6428, 35.7886), 'Miami': (-80.206391, 25.795585), 'Knoxville': (-83.9258, 35.9592), 'Mobile': (-88.051989, 30.712025)}
G = {'Richmond (Main Street Station)': 'CO_RICHMOND_MAIN_STREET_STATION_VA', 'Savannah': 'SOU_SAVANNAH_GA', 'Jacksonville': 'SOU_JACKSONVILLE_FL', 'Atlanta (Terminal Station)': 'CGA_ATLANTA_GA', 'Birmingham': 'SOU_BIRMINGHAM_AL', 'Montgomery': 'LN_MONTGOMERY_AL', 'Tampa': 'ACL_TAMPA_FL', 'Plant City': 'ACL_PLANT_CITY_FL', 'Ocala': 'ACL_OCALA_FL', 'Durham': 'NW_DURHAM_NC', 'Wilmington': 'ACL_WILMINGTON_NC', 'Chattahoochee': 'LN_CHATTAHOOCHEE_FL',
     'Macon (Terminal Station)': 'CGA_MACON_GA', 'Oneida': 'SOU_ONEIDA_TN', 'York (Southern)': 'SOU_YORK_AL', 'Fernwood': 'IC_FERNWOOD_MS', 'Gracey': 'IC_GRACEY_KY'}
NA = {'York (Southern)': 'York'}; S2 = {'York (Southern)': 'AL'}
SF = {'Ga.': 'GA', 'Ala.': 'AL', 'N.C.': 'NC', 'Miss.': 'MS'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \(((?:Ala|Ga|N\.C|Miss)\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {('t01', 'Chester'): 'VA', ('t27', 'Chester'): 'SC'}; FIRST = ()
ST = dict(t01='VA NC SC', t01b='VA NC', t03='SC GA FL', t06='FL', t07='FL', t11='FL', t14='FL', t15='FL', t16='FL', t21='NC', t22='SC', t27='NC SC GA AL', t28='NC SC GA', t29='NC', t36='GA AL', t38='NC', t45='FL', t46='GA FL', t47='FL', t60='GA', t61='GA', t62='NC', t63='KY', t64='TN', t65='MS', t66='TX', t67='AL', t68='AL', t69='TN', t70='TN')
S2.update({'Norlina': 'NC', 'Hamlet': 'NC', 'Savannah': 'GA', 'Jacksonville': 'FL', 'Paschall': 'NC', 'Kollocks': 'SC', 'Columbia': 'SC', 'Clyo': 'GA', 'Yulee': 'FL', 'Gross': 'FL', 'Kingsland': 'GA', 'Branchville': 'VA', 'Margarettsville': 'NC', 'Monroe': 'NC', 'Waxhaw': 'NC', 'Payne': 'SC', 'Van Wyck': 'SC', 'Calhoun Falls': 'SC', 'Heardmont': 'GA', 'Esom': 'GA', 'Borden Springs': 'AL', 'Gibson': 'NC', 'McColl': 'SC', 'Fletcher': 'SC', 'Levy': 'SC', 'Omaha': 'GA', 'McLendon': 'AL', 'Amsterdam': 'GA', 'Jamieson': 'FL', 'Laingkat': 'GA', 'Edison': 'FL', 'Mullins': 'SC', 'Georgetown': 'SC', 'Charleston': 'SC', 'Fairfax': 'SC', 'Seaboard': 'NC', 'Birmingham': 'AL', 'Dallas': 'GA', 'Auburn': 'GA', 'Clinton': 'SC', 'Athens': 'GA', 'Dillon': 'SC'})
C = collections.defaultdict(list)
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': C[c['name'].lower().replace('saint ', 'st. ')].append((c['longitude'], c['latitude'], c['admin1code']))
C_ = collections.Counter()
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': k = c['name'].lower().replace('saint ', 'st. '), c['admin1code']; C_[k] = max(C_[k], c['population'])
_g, NODES, TREE = sal_track.graph()[:3]; fwd, inv = sal_track._T.transform, sal_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_sal', 'src', '*.txt'))):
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
