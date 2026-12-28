"""tools/ndm_gen/points.json: a point for each station of the Mexican tables. MexList's station points (mexlist_points.json, tools/ndm_import.py) and GeoNames' towns by name, the choice along each table that fits the printed distances best; PT by hand
goes first. Run after gen.py and ndm_import.py: python3 -W ignore tools/ndm_gen/pts.py [-v]"""
import collections, glob, json, math, os, re, sys, unicodedata
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(D, '..', '..'); sys.path[:0] = [H, os.path.join(H, 'tools'), D]
import geonamescache, gen
plain = lambda s: re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', unicodedata.normalize('NFD', s).encode('ascii', 'ignore').decode().lower())).strip()
MXST = dict(zip((f'{i:02d}' for i in range(1, 33)), 'AGU BCN BCS CAM CHP CHH COA COL DIF DUR GUA GRO HID JAL MEX MIC MOR NAY NLE OAX PUE QUE ROO SLP SIN SON TAB TAM TLA VER YUC ZAC'.split()))
km = lambda a, b: math.hypot((a[0] - b[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), a[1] - b[1]) * 111.19
TOWN = [(c['longitude'], c['latitude'], MXST[c['admin1code']], c['population']) for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values() if c['countrycode'] == 'MX']
exec(open(os.path.join(D, 'hand.py')).read())                       # PT, ALIAS, GID, NAMES, STATE
C = collections.defaultdict(list)
for n, d, p, f, lo, la in json.load(open(os.path.join(D, 'mexlist_points.json'))):
    if f.startswith(('MAYA', 'FC_Sonora', 'FC_Inter-')): continue
    n = re.sub(r'^\((.*)\)$', r'\1', n.strip()); n = re.sub(r'\s+-\s+[\d.].*$|\s{1,}[A-Z]{1,3}/?[A-Z]*[ -]\d.*$|\s+\d.*$|\(.*?\)', '', n.split('\n')[0]); m = plain(n)
    for a in {m, re.sub(r'^(patio|estacion|est|cd|ciudad|conexion|conex|emp|empalme|pueblo) ', '', m)}:
        if a: C[a].append((lo, la, 'm'))
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'MX':
        for a in {plain(c['name']), re.sub(r'^(ciudad|villa|heroica) | de [a-z ]+$', '', plain(c['name']))}: C[a].append((c['longitude'], c['latitude'], 'g'))
def cands(n):
    if n in PT: return [(*PT[n], 'h')]
    b = plain(ALIAS.get(n, re.sub(r' \(.*?\)', '', n))); return list(dict.fromkeys(C.get(b, [])))
T = {}
for f in sorted(glob.glob(os.path.join(D, 'tables*.txt'))):
    for t in gen.tables(f): T.setdefault(tuple(s for _, s, _ in t['S']), (t['key'], t['S']))
def fit(S):
    """the best chain of points: list of (point or None)"""
    N = len(S); B = [dict() for _ in S]                             # B[i][c] = (cost, previous)
    K = [cands(s) for _, s, _ in S]
    for i in range(N):
        for c in K[i]:
            best = (3.0 * i, None)
            for j in range(i - 1, -1, -1):
                dm = (S[i][0] - S[j][0]) * 1.609
                for q, (co, _) in B[j].items():
                    x = km(c, q); pen = max(0, x - dm * 1.04 - 2.5) * 2 + max(0, .45 * dm - x) * .15 + 3.0 * (i - j - 1)
                    if co + pen < best[0]: best = (co + pen, (j, q))
            B[i][c] = (best[0] + (0 if c[2] in 'hm' else .8), best[1])
    e = min(((co + 3.0 * (N - 1 - i), i, c) for i in range(N) for c, (co, _) in B[i].items()), default=None); out = [None] * N
    if e: 
        i, c = e[1], e[2]
        while True:
            out[i] = c; p = B[i][c][1]
            if p is None: break
            i, c = p
    return out
if __name__ == '__main__':
    V = collections.defaultdict(collections.Counter); miss = collections.defaultdict(list)
    for names, (k, S) in T.items():
        for (m, s, _), c in zip(S, fit(S)):
            if c: V[s][c] += 1
            else: miss[s].append(k)
    P = {s: v.most_common(1)[0][0] for s, v in V.items()}; P.update({s: (*p, 'h') for s, p in PT.items()}); P = {s: p for s, p in P.items() if s not in NOPT}
    for s, v in V.items():
        if len(v) > 1 and max(km(a, b) for a in v for b in v) > 3: print('two places', s, dict(v))
    for names, (k, S) in T.items():                                 # the checks: crow distance over the printed one
        q = [(m * 1.609, s) for m, s, _ in S if s in P]
        for (a, s), (b, t) in zip(q, q[1:]):
            x = km(P[s], P[t])
            if x > (b - a) * 1.05 + 3 or x < .35 * (b - a) - 3: print(f'  {k}: {s} - {t} {b - a:.0f} km printed, {x:.0f} straight', P[s][2], P[t][2])
    print('no point:', {s: v for s, v in miss.items() if s not in P})
    names = {s for ns in T for s in ns}
    st = {s: STATE.get(s) or min(TOWN, key=lambda c: km(c, P[s]) - (0.0 if c[3] < 1e5 else 3))[2] for s in names if s in P}
    for s in names:
        if s.endswith(')') and s not in NAMES: NAMES[s] = re.sub(r' \((?!Nac)[^)]*\)$', '', s)
    big = {ns[0] for ns in T} | {ns[-1] for ns in T} | {s for s in names if sum(s in ns for ns in T) > 1} | {s for s in P if s in names and any(c[3] >= 40000 and km(c, P[s]) < 4 for c in TOWN)}
    J = dict(big=sorted(big), _pt={s: [round(p[0], 6), round(p[1], 6)] for s, p in P.items()}, _gid=GID, _names=NAMES, bases=BASES, _st=st, miss={s: v for s, v in miss.items() if s not in P})
    json.dump(J, open(os.path.join(D, 'points.json'), 'w'), ensure_ascii=False, indent=0); print(len(P), 'points of', len(names))
