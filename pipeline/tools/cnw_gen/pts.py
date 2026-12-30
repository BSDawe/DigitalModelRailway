"""tools/cnw_gen/points.json: points of the stations. _pt: shared stations and those given by hand; bases: for the ends and the stations of two or more tables, the town's point (GeoNames) put on the track (cnw_track), so that all the tables agree. Run after gen.py and cnw_hosts.py: python3 -W ignore tools/cnw_gen/pts.py"""
import collections, glob, json, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.dirname(os.path.dirname(D)); sys.path[:0] = [H]
import geonamescache, cnw_track
PT = {'Minneapolis (Milwaukee Station)': (-93.262425, 44.980053), 'Chicago': (-87.640786, 41.883484), 'Milwaukee': (-87.899031, 43.039229), 'Racine': (-87.79674, 42.72502), 'Evanston': (-87.68369, 42.04632), 'Eau Claire': (-91.48718, 44.81531), 'St. Paul': (-93.08499, 44.94703), 'Minneapolis': (-93.267977, 44.986012),
      'Clinton': (-90.18803, 41.83637), 'Cedar Rapids': (-91.66366, 41.97727), 'Council Bluffs Transfer': (-95.87882, 41.250093), 'Omaha': (-95.928703, 41.25119), 'Omaha (Webster Street)': (-95.934311, 41.260894), 'Mankato': (-94.01388, 44.1627), 'Stillwater': (-92.80619, 45.06103)}
G = {'Minneapolis (Milwaukee Station)': 'CP_MINNEAPOLIS', 'Chicago': 'CP_CHICAGO', 'St. Paul': 'CP_ST_PAUL', 'Minneapolis': 'GN_MINNEAPOLIS', 'Clinton': 'MILW_CLINTON_IA', 'Cedar Rapids': 'RI_CEDAR_RAPIDS_UNION_STATION_IA',
     'Council Bluffs Transfer': 'CNW_COUNCIL_BLUFFS_IA', 'Omaha': 'MILW_OMAHA_NE', 'Mankato': 'MILW_MANKATO_MN', 'Stillwater': 'MILW_STILLWATER_MN'}
NA = {'Minneapolis (Milwaukee Station)': 'Minneapolis', 'Clinton (Nebr.)': 'Clinton', 'Janesville (Minn.)': 'Janesville'}; S2 = {'Clinton (Nebr.)': 'NE', 'Janesville (Minn.)': 'MN'}
# stations by hand: junctions and places GeoNames has not
HAND = json.load(open(os.path.join(D, 'hand.json'))) if os.path.exists(os.path.join(D, 'hand.json')) else {}
ST = {}
TWO = {('t11', 'Belle Plaine'): 'MN', ('t44', 'Luverne'): 'IA', ('t10', 'Fremont'): 'NE', ('t53', 'Sioux City'): 'IA', ('t10', 'Clinton'): 'IA'}; FIRST = ()
for n in 'Oakland,Lyons,Bancroft,Emerson,Hubbard,Dakota City,Craig,Pender,Blair,Herman,Tekamah,South Sioux City'.split(','): TWO['t53', n] = 'NE'
for l in '''IA: 05 05b 06 07 13 33:MN 38 42 44:MN 44b:MN 48 54 54b 55 57:NE
WI: 17b:MN 17c 20 22 24 25:MN 27 28 30 31 32 102 103 103b 103c 104 106 109 109b 110 112 49 67d 69 80 82 93a:MI 93b:MI 93c:MI 93d 95 96 98 99 83:MI
IL: 37 39 43 101:WI 101c:WI 35:WI 90:WI
MN: 12 14 15 45 70:SD 71 74 76 78 79 73:SD
SD: 50:IA 50b:ND 50c 59:NE 59b 59c 73b 81
NE: 53:IA 56:SD 58:WY 60 63 64 65
MI: 97 100:WI'''.split('\n'):
    a, b = l.split(': ')
    for x in b.split(): t, *o = x.split(':'); ST['t' + t] = ' '.join([a] + o)
ST.update({'t10': 'IL IA NE', 't11': 'MN IA NE', 't16': 'MN SD', 't17a': 'IL WI MN', 't17m': 'IL WI MN', 't23': 'WI MN', 't67a': 'WI MN', 't67b': 'WI MN', 't67c': 'MN SD'})
for v in (S2,): v.update({'Winthrop Harbor': 'IL', 'Kenosha': 'WI', 'Racine': 'WI', 'Superior': 'WI', 'Duluth': 'MN', 'Marinette': 'WI', 'Menominee': 'MI', 'Hurley': 'WI', 'Ironwood': 'MI', 'Winona': 'MN', 'Hudson': 'WI', 'Omaha': 'NE', 'Council Bluffs': 'IA', 'Council Bluffs Transfer': 'IA', 'Sioux City': 'IA', 'South Sioux City': 'NE', 'Hawarden': 'IA', 'Burr': 'MN', 'Gary': 'SD', 'Hendricks': 'MN', 'Astoria': 'SD', 'Hecla': 'SD', 'Ludden': 'ND', 'Clinton': 'IA', 'Fremont': 'NE', 'Blair': 'NE', 'Missouri Valley': 'IA', 'California Junction': 'IA',
                                  'Beaver Creek': 'MN', 'Manley': 'MN', 'Valley Springs': 'SD', 'Verdi': 'MN', 'Elkton': 'SD', 'Harrison': 'NE', 'Van Tassell': 'WY', 'Anoka': 'NE', 'Fairfax': 'SD', 'Elmore': 'MN', 'Ledyard': 'IA', 'Dolliver': 'IA', 'Ceylon': 'MN', 'Lake Mills': 'IA', 'Scarville': 'IA', 'Kiester': 'MN', 'Genoa City': 'WI', 'Richmond': 'IL', 'Caledonia': 'IL', 'Beloit': 'WI', 'Sharon': 'WI', 'Harvard': 'IL', 'Antoine': 'MI', 'Spread Eagle': 'WI', 'Commonwealth': 'WI', 'Florence': 'WI', 'Stager': 'MI', 'Watersmeet': 'MI', "Land O'Lakes": 'WI', 'Sibley': 'IA', 'Worthington': 'MN'})
C = collections.defaultdict(list)
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': C[c['name'].lower().replace('saint ', 'st. ')].append((c['longitude'], c['latitude'], c['admin1code']))
C_ = collections.Counter()
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': k = c['name'].lower().replace('saint ', 'st. '), c['admin1code']; C_[k] = max(C_[k], c['population'])
_g, NODES, TREE = cnw_track.graph()[:3]; fwd, inv = cnw_track._T.transform, cnw_track._I.transform
sys.path.insert(0, os.path.join(H, 'tools')); import prr_check
R = collections.defaultdict(list)
for f in sorted(glob.glob(os.path.join(H, 'timetables_cnw', 'src', '*.txt'))):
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
