#!/usr/bin/env python3
"""Find small-town stations of the United States that stand away from their town, and write station_moves.json for station_moves.py (Brendan's error
scan, 24 December 2026).   pip install geonamescache; python3 tools/town_moves.py [viz.json]

Most stations stand at printed miles; a misread mile, or a trace longer or shorter than the print, put some 2 to 15 km out. Towns: GeoNames (CC BY 4.0), places of
500 people and more. A station moves to the point of its line nearest the town when it is more than MIN from there, the line passes within REACH of the
town, and the order along the line holds; a small station that GeoNames does not have moves in proportion with the towns either side. Not moved: a station with a coordinate
written by hand in a script (within 200 m), a junction or the end of a line, the ones in NOT and SKIP_STATE, Canada (the C.G.N. points are good), interurbans, boats.
(places/us/us_cities.csv is too rough for this: its points are often 10 km out.)"""
import bisect, glob, json, math, os, re, sys
from collections import Counter
import geonamescache
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); REACH, MIN, FAR = 1300.0, 1750.0, 13000.0
AB = {'Tex': 'TX', 'La': 'LA', 'Ark': 'AR', 'Okla': 'OK', 'Kan': 'KS', 'Nebr': 'NE', 'Neb': 'NE', 'S. Dak': 'SD', 'N. Dak': 'ND', 'Minn': 'MN', 'Iowa': 'IA', 'Mo': 'MO', 'Ill': 'IL', 'Ind': 'IN',
      'Ohio': 'OH', 'Mich': 'MI', 'Wis': 'WI', 'Ky': 'KY', 'Tenn': 'TN', 'Miss': 'MS', 'Ala': 'AL', 'Ga': 'GA', 'Fla': 'FL', 'S.C': 'SC', 'N.C': 'NC', 'Va': 'VA', 'W. Va': 'WV', 'Md': 'MD',
      'Del': 'DE', 'Pa': 'PA', 'N.J': 'NJ', 'N.Y': 'NY', 'Conn': 'CT', 'R.I': 'RI', 'Mass': 'MA', 'Vt': 'VT', 'N.H': 'NH', 'Me': 'ME', 'Mont': 'MT', 'Wyo': 'WY', 'Colo': 'CO', 'N. Mex': 'NM',
      'Ariz': 'AZ', 'Utah': 'UT', 'Nev': 'NV', 'Idaho': 'ID', 'Wash': 'WA', 'Ore': 'OR', 'Calif': 'CA'}
SKIP_STATE = {'NJ', 'CT', 'MA', 'RI', 'NY', 'MD', 'DE'}                   # close-set stations with good miles: GeoNames' town centres are the less exact there
SKIP_OWN = {'bcer', 'pe', 'key', 'lvt', 'hm', 'sirt', 'lwv', 'cnsm', 'cssb', 'it', 'cae', 'ptc'}
NOT = {'Bowie, Md.': 'the city grew away from the junction', 'Dearborn, Mich.': 'GeoNames has the east side', 'Shawneetown, Ill.': 'the town moved after the 1937 flood', 'Eddyville, Ky.': 'moved for Lake Barkley',
       'Kuttawa, Ky.': 'moved for Lake Barkley', 'Milford, Kan.': 'moved for Milford Lake', 'Brookfield, Wis.': 'the junction, not the later city centre', 'Williamsport (PRR)': 'several stations: ask', 'Colonie, N.Y.': 'a town, not a village',
       'Maple Grove, Minn.': 'a later suburb'}
def dist(a, b): k = math.cos(math.radians((a[1] + b[1]) / 2)); return math.hypot((a[0] - b[0]) * k, a[1] - b[1]) * 111195
def norm(n): return re.sub(r'\bsaint\b', 'st', re.sub(r'\bmount\b', 'mt', re.sub(r"[.'’]", '', n.lower()))).replace(' ', '').strip()
T = {}
for c in geonamescache.GeonamesCache(min_city_population=500).get_cities().values():
    if c['countrycode'] == 'US': T.setdefault((norm(c['name']), c['admin1code']), []).append((c['longitude'], c['latitude']))
def town(s):
    n = s['name']; m = re.match(r'^(.*),\s*([A-Z][\w. ]*?)\.?$', n)
    if n in NOT: return None
    if m and m[2] in AB: nm, st = m[1], AB[m[2]]
    else:
        g = re.search(r'_([A-Z]{2})$', s['gid'])
        if not g or g[1] not in AB.values(): return None
        nm, st = n, g[1]
    return None if st in SKIP_STATE else T.get((norm(re.sub(r'\s*\(.*?\)', '', nm)), st))
def hand():
    H = {}
    for f in glob.glob(os.path.join(HERE, '*.py')) + glob.glob(os.path.join(HERE, 'tools', '*.py')):
        t = open(f, encoding='utf-8').read()
        for a, b in re.findall(r'(-\d{2,3}\.\d{3,})\s*,\s*(\d{2}\.\d{3,})', t) + [(b, a) for a, b in re.findall(r'(\d{2}\.\d{3,})\s*,\s*(-\d{2,3}\.\d{3,})', t)]:
            p = (float(a), float(b)); H.setdefault((round(p[0], 2), round(p[1], 2)), []).append(p)
    return H
def is_hand(H, p):
    x, y = round(p[0], 2), round(p[1], 2)
    return any(dist(p, q) < 200 for i in (-.01, 0, .01) for j in (-.01, 0, .01) for q in H.get((round(x + i, 2), round(y + j, 2)), ()))
sys.path.insert(0, HERE); from station_moves import nearest, at

def plan(viz):
    bad = set()
    while True:                                                           # a station on several lines moves only if they can all follow it: a junction stays where the lines divide
        P = one(viz, bad); G = {}; new = set()
        for p in P: G.setdefault(p[1], []).append(p)
        for l in viz['lines']:
            if not l.get('mainline') or l.get('water'): continue
            for s in l['stations']:
                if s['gid'] not in G: continue
                q = G[s['gid']][0][4:6]; b = nearest(l['route'], q, s['chain']); end = s['chain'] < 100 or s['chain'] > l['route'][-1][2] - 100
                if any(dist(x[4:6], q) > 300 for x in G[s['gid']]) or end or not b or b[1] > 60: new.add(s['gid'])
        if not new: return P
        bad |= new
def one(viz, bad):
    H = hand(); out = []
    USE = Counter(g for l in viz['lines'] if l.get('mainline') for g in {s['gid'] for s in l['stations']})
    for l in viz['lines']:
        if not l.get('mainline') or l.get('water') or l['owner'] in SKIP_OWN or len(l.get('route') or []) < 2: continue
        R = l['route']; cs = [p[2] for p in R]; S = sorted(l['stations'], key=lambda s: s['chain']); A = []      # anchors: old chain, new chain, weight, station
        for s in S:
            c = s['chain']; h = is_hand(H, (s['lon'], s['lat'])); q = town(s) if s['gid'] not in bad else None
            if s['gid'] in bad: h = True
            if h: A.append((c, c, 20.0, s, 0)); continue
            if not q: continue
            b = min((x for x in (nearest(R, p, c) for p in q) if x), key=lambda x: x[1], default=None)
            if not b or b[1] > REACH or abs(b[0] - c) > FAR: continue
            mv = abs(b[0] - c) > MIN
            A.append((c, b[0] if mv else c, 1.0 if mv else 1.5, s, mv))
        if not any(a[4] for a in A): continue
        n = len(A); best = [a[2] for a in A]; prev = [-1] * n                                  # the heaviest set that keeps the order
        for i in range(n):
            for j in range(max(0, i - 60), i):
                if A[j][1] < A[i][1] - 60 and best[j] + A[i][2] > best[i]: best[i] = best[j] + A[i][2]; prev[i] = j
        i = max(range(n), key=lambda k: best[k]); keep = []
        while i >= 0: keep.append(A[i]); i = prev[i]
        keep.sort(key=lambda a: a[0]); xs = [0.0] + [a[0] for a in keep] + [cs[-1]]; ys = [0.0] + [a[1] for a in keep] + [cs[-1]]; ank = {id(a[3]) for a in keep if a[4]}
        for s in S:
            if id(s) not in ank and (s.get('principal') or USE[s['gid']] > 1 or not keep[0][0] < s['chain'] < keep[-1][0]): continue          # between two towns only, and only a small station of this line alone
            i = max(1, min(len(xs) - 1, bisect.bisect_left(xs, s['chain']))); w = xs[i] - xs[i - 1]
            c = ys[i] if s['chain'] == xs[i] or w <= 0 else ys[i - 1] + (ys[i] - ys[i - 1]) * (s['chain'] - xs[i - 1]) / w
            if abs(c - s['chain']) > 400:
                x, y = at(R, cs, c); out.append([l['key'], s['gid'], round(s['lon'], 5), round(s['lat'], 5), round(x, 5), round(y, 5), s['name'], 'town' if id(s) in ank else 'between'])
    return out

def undo(viz):
    """stations the present list has moved, put back where their step left them, so the list is made afresh"""
    f = os.path.join(HERE, 'station_moves.json'); M = {}
    for m in json.load(open(f)) if os.path.exists(f) else []: M[(m[0], m[1])] = m
    for l in viz['lines']:
        for s in l['stations']:
            m = M.get((l['key'], s['gid']))
            if m and dist((s['lon'], s['lat']), m[4:6]) < 60:
                b = nearest(l['route'], m[2:4], s['chain'])
                if b: s['chain'] = b[0]; s['lon'], s['lat'] = m[2], m[3]

if __name__ == '__main__':
    V = json.load(open(sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'viz_data.json'))); undo(V); P = plan(V)
    open(os.path.join(HERE, 'station_moves.json'), 'w').write('[\n' + ',\n'.join(json.dumps(p, ensure_ascii=False) for p in P) + '\n]\n')
    for p in sorted(P, key=lambda p: -dist(p[2:4], p[4:6])): print(f'{dist(p[2:4], p[4:6]) / 1000:5.1f} km {p[7]:8s}{p[0]} {p[6]}')
    print(len(P), 'moves')
