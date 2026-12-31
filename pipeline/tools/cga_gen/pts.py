"""tools/cga_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (cga_track), so that all the tables agree. Run after gen.py and cga_hosts.py: python3 -W ignore tools/cga_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, cga_track
PT = {'Atlanta (Union Station)': (-84.392525, 33.75488), 'Columbus': (-84.98412, 32.46915), 'Atlanta (Terminal Station)': (-84.397529, 33.753066), 'Macon (Terminal Station)': (-83.62531, 32.829917), 'Albany': (-84.152424, 31.58151), 'Birmingham': (-86.798216, 33.5222), 'Montgomery': (-86.314283, 32.380886), 'Augusta': (-81.96266, 33.472), 'Chattanooga': (-85.30627, 35.0377), 'Dothan': (-85.37411, 31.231398), 'Savannah': (-81.0995, 32.0762)}
G = {'Atlanta (Union Station)': 'LN_ATLANTA_GA', 'Columbus': 'SOU_COLUMBUS_GA', 'Atlanta (Terminal Station)': 'CGA_ATLANTA_GA', 'Macon (Terminal Station)': 'CGA_MACON_GA', 'Albany': 'CGA_ALBANY_GA', 'Birmingham': 'SOU_BIRMINGHAM_AL', 'Montgomery': 'LN_MONTGOMERY_AL', 'Augusta': 'SOU_AUGUSTA_GA', 'Chattanooga': 'SOU_CHATTANOOGA_TN', 'Dothan': 'ASAB_DOTHAN_ALA'}
NA = {'Dothan (Central of Georgia)': 'Dothan', 'Midville (Georgia & Florida)': 'Midville', 'Swainsboro (Georgia & Florida)': 'Swainsboro', 'Columbus (Broad Street Station)': 'Columbus (Broad Street Station)', 'Madison (Fla.)': 'Madison'}; S2 = {'Dothan (Central of Georgia)': 'AL', 'Midville (Georgia & Florida)': 'GA', 'Swainsboro (Georgia & Florida)': 'GA', 'Madison (Fla.)': 'FL', 'Dothan': 'AL'}
SF = {'Ga.': 'GA', 'Ala.': 'AL', 'N.C.': 'NC', 'Miss.': 'MS'}
for f in glob.glob(os.path.join(D, 'tables*.txt')):
    for n in re.findall(r'(?:^|[ ;])[\d.]+ ([^;\n!]+?) \(((?:Ala|Ga|N\.C|Miss)\.)\)', open(f).read(), re.M): NA[f'{n[0]} ({n[1]})'] = n[0]; S2[f'{n[0]} ({n[1]})'] = SF[n[1]]
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
TWO = {}; FIRST = ()
ST = dict(t01='GA', t14='GA', t02='GA AL', t02b='AL', t03='AL GA', t04='GA', t05='GA AL', t06='GA AL', t07='GA TN', t08='GA', t09='GA', t10='AL', t12='GA', t13='AL', t16='GA', t60='GA', t61='GA', t62='GA', t63='GA', t70='GA FL', t71='GA', t71b='GA', t71c='GA', t72='GA', t72b='GA', t73='MS')
_A = 'Columbia Webb Dothan'.split(); S2.update({n: 'AL' for n in _A})
for b, v in (('t03', 'Phenix City'), ('t05', 'Georgetown'), ('t06', 'Columbus (Broad Street Station)')):      # the last station in the first state
    pass
_T = open(os.path.join(D, 'tables1.txt')).read()
def _row(t): return [re.sub(r'!.$', '', x.split(' ', 1)[1]) for x in next(l for l in _T.split(f'= {t} ')[1].split('\n')[1:] if l[0].isdigit()).split(';')]
for t, last, a, z in (('T3', 'Phenix City', 'AL', 'GA'), ('T5', 'Georgetown', 'GA', 'AL'), ('T6', 'Columbus (Broad Street Station)', 'GA', 'AL'), ('T2', 'Hilton', 'GA', 'AL'), ('T7', 'Rossville', 'GA', 'TN')):
    r = _row(t); k = r.index(last); S2.update({n: a for n in r[:k + 1]}); S2.update({n: z for n in r[k + 1:]})
for n in _row('T1') + _row('T9') + _row('T12'): S2[n] = 'GA'
S2.update({'Pinetta': 'FL'})
C = collections.defaultdict(list)
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': C[c['name'].lower().replace('saint ', 'st. ')].append((c['longitude'], c['latitude'], c['admin1code']))
C_ = collections.Counter()
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': k = c['name'].lower().replace('saint ', 'st. '), c['admin1code']; C_[k] = max(C_[k], c['population'])
_g, NODES, TREE = cga_track.graph()[:3]; fwd, inv = cga_track._T.transform, cga_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_cga', 'src', '*.txt'))):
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
