"""tools/gmo_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (gmo_track), so that all the tables agree. Run after gen.py and gmo_hosts.py: python3 -W ignore tools/gmo_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, gmo_track
PT = {'Chicago': (-87.638976, 41.8787), 'St. Louis': (-90.207959, 38.629009), 'Washington Avenue': (-90.184448, 38.629427), 'Washington Avenue (levee)': (-90.182465, 38.629251), 'East St. Louis': (-90.164281, 38.627802), 'Joliet': (-88.078665, 41.524277), 'Kansas City': (-94.585725, 39.085712), 'Mexico': (-91.889445, 39.171119),
      'Meridian': (-88.69962, 32.361391), 'Montgomery': (-86.314279, 32.38089), 'New Orleans': (-90.072774, 29.956877), 'Corinth': (-88.521592, 34.933883), 'Slidell': (-89.783779, 30.276384), 'North Cairo': (-89.191268, 37.034344), 'Mobile': (-88.044215, 30.700955), 'Springfield (CIM)': (-89.634885, 39.8235), 'West Columbia': (-89.871163, 31.233486)}
G = {'Chicago': 'GN_CHICAGO_IL', 'St. Louis': 'NYC_ST_LOUIS_UNION_STATION_MO', 'Washington Avenue': 'NYC_WASHINGTON_AVENUE_MO', 'Washington Avenue (levee)': 'NYC_WASHINGTON_AVENUE_MO', 'East St. Louis': 'IC_EAST_ST_LOUIS_RELAY_DEPOT_IL', 'Joliet': 'ATSF_JOLIET_IL', 'Kansas City': 'MILW_KANSAS_CITY_MO',
     'Meridian': 'IC_MERIDIAN_MS', 'Montgomery': 'LN_MONTGOMERY_AL', 'New Orleans': 'SOU_NEW_ORLEANS_LA', 'Corinth': 'SOU_CORINTH_MS', 'Slidell': 'SOU_SLIDELL_LA', 'North Cairo': 'IC_NORTH_CAIRO_IL', 'Mobile': 'SOU_MOBILE_AL', 'Mexico': 'WAB_MEXICO_MO', 'Springfield (CIM)': 'CIM_SPRINGFIELD_IL', 'Petersburg (CIM)': 'CIM_PETERSBURG_IL', 'West Columbia': 'SAL_WEST_COLUMBIA_MS'}
NA = {'Washington Avenue (levee)': 'Washington Avenue', 'Petersburg (CIM)': 'Petersburg', 'Springfield (CIM)': 'Springfield'}; S2 = {'Petersburg (CIM)': 'IL', 'Springfield (CIM)': 'IL'}
SF = {'Tenn.': 'TN', 'Miss.': 'MS', 'Ky.': 'KY', 'Ill.': 'IL'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \(((?:Tenn|Miss|Ky|Ill)\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t01='IL', t01b='IL', t02='IL', t02b='IL MO', t03='MO', t04='IL', t09='IL', t10='IL KY TN', t10b='TN MS AL', t11='TN MS LA', t12='MS AL', t60='IL')
S2.update({'St. Louis': 'MO', 'Kansas City': 'MO', 'Mobile': 'AL', 'Washington Avenue': 'MO', 'Washington Avenue (levee)': 'MO', 'Pleasant Hill': 'IL', 'Pearl': 'IL', 'Louisiana': 'MO', 'Fulton': 'KY', 'Jordan': 'KY', 'Union City': 'TN', 'Corinth': 'MS', 'Columbia': 'IL', 'Middleton': 'TN', 'Louisville': 'MS', 'Jackson (Tenn.)': 'TN', 'State Line': 'MS', 'Fruitdale': 'AL', 'Citronelle': 'AL', 'Columbus': 'MS', 'Artesia': 'MS', 'Washington': 'IL', 'New Orleans': 'LA', 'Angie': 'LA', 'Varnado': 'LA', 'Atlanta': 'IL', 'Reform': 'AL', 'Union': 'MS', 'Montgomery': 'AL', 'Oakton': 'KY', 'Trenton': 'TN', 'Humboldt': 'TN', 'Baldwin': 'IL', 'Sparta': 'IL', 'Monticello': 'MS'})
C = collections.defaultdict(list)
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': C[c['name'].lower().replace('saint ', 'st. ')].append((c['longitude'], c['latitude'], c['admin1code']))
C_ = collections.Counter()
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': k = c['name'].lower().replace('saint ', 'st. '), c['admin1code']; C_[k] = max(C_[k], c['population'])
_g, NODES, TREE = gmo_track.graph()[:3]; fwd, inv = gmo_track._T.transform, gmo_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_gmo', 'src', '*.txt'))):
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
