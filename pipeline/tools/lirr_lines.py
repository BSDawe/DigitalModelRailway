"""The Long Island Rail Road's trains (Official Guide, May 1948, Tables 243 - 254; timetables_lirr/src), put on lines like the Pennsylvania's (tools/prr_lines.py). Each printed column has a New York part, a
Brooklyn part and the line beyond Jamaica; which part is the through train is not printed, and one New York or Brooklyn train feeds several branches. Here every feeder is drawn once: a branch train takes the New
York part if no other train has it, else the Brooklyn part, else it starts (ends) at Jamaica; trains with only one feeder choose first. Feeders left over are trains of their own to Jamaica.
The "additional trains" and Tables 247, 247a, 249 print leaving times only: the other times are estimated (~) from the nearest train printed in full on the same line.
The Far Rockaway Branch and Long Island City are from the folder of July 19, 1948 instead (WHOLE, THRU).
The tables are in DAYLIGHT time; prr_build takes the hour off. Run after tools/prr_places.py: python3 -W ignore tools/lirr_lines.py"""
import collections, contextlib, csv, io, json, os, re, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]
with contextlib.redirect_stdout(io.StringIO()): import prr_lines as Q
from prr_lines import T, ED, PL, station, strip, dset, build_lines, write, INFO, dist
NY, BK, JA = 'New York (Penna. Station)', 'Brooklyn (Flatbush Avenue)', 'Jamaica'
TB = [('l243', 'o', 'm', 'n', 'b', 'lmn'), ('l243', 'i', 'm', 'n', 'b', 'lmn'), ('l244', 'o', 'm', 'n', 'b', 'loy'), ('l244', 'i', 'm', 'n', 'b', 'loy'), ('l245', 'o', 'm', 'n', 'b', 'lpj'), ('l245', 'i', 'm', 'n', 'b', 'lpj'),
      ('l246', 'o', 'm', 'n', 'b', 'lmt'), ('l246', 'c', 'c', 'n', 'b', 'lcb'), ('l246', 'i', 'm', 'n', 'b', 'lmt'), ('l246', 'j', 'c', 'n', 'b', 'lcb'), ('l246', 'k', 'm', 'n', 'b', 'lmt'), ('l246', 'l', 'c', 'n', 'b', 'lcb'),
      ('l248', 'o', 'm', 'n', 'b', 'lhe'), ('l248', 'i', 'm', 'n', 'b', 'lhe'), ('l254', 'o', 'm', 'n', 'b', 'llb'), ('l254', 'i', 'm', 'n', 'b', 'llb'), ('l8252', 'o', 'm', 'n', 'b', 'lfr'), ('l8252', 'i', 'm', 'n', 'b', 'lfr')]
# The Far Rockaway Branch (Tables 252, 253) and Long Island City - Jamaica are from the public folder LI-8 of July 19, 1948 (li8_far_rockaway_1948_07_19.txt; Brendan, 23 Dec 2026): its notes name the through part
WHOLE = [('l8253on', 'lrk'), ('l8253in', 'lrk'), ('l8253ob', 'lrx'), ('l8253ib', 'lrx'), ('l8255on', 'llc'), ('l8255in', 'llc'), ('l8255om', 'llm'), ('l8255im', 'llm')]
THRU = dict(x.split('=') for l in open(os.path.join(H, 'timetables_lirr', 'src', 'li8_far_rockaway_1948_07_19.txt')) if l.startswith('# through: ') for x in l[11:].split())
IN = set('ijkl')
def col(k, num, b):
    t = T.get(k)
    if not t or num not in t['cols']: return None, None
    i = t['cols'].index(num); L = []
    for r in t['rows']:
        c = r['cells'][i]
        if c is None: continue
        s = station(b, strip(r['st']))
        if s is None: continue
        x = dict(s=s, a=c[2] if c != '-' else None, d=c[2] if c != '-' else None, sg=c[0] if c != '-' else '', b=b)
        if L and L[-1]['s'] == s:
            if x['a'] is not None: L[-1]['a'] = x['a'] if L[-1]['a'] is None else min(L[-1]['a'], x['a']); L[-1]['d'] = x['d'] if L[-1]['d'] is None else max(L[-1]['d'], x['d'])
        else: L.append(x)
    while L and L[0]['a'] is None: L.pop(0)
    while L and L[-1]['a'] is None: L.pop()
    return (L or None), dset(t['days'][i])
def sh(L, n, est=False): return [dict(x, a=None if x['a'] is None else x['a'] + n, d=None if x['d'] is None else x['d'] + n, **({'e': 1} if est else {})) for x in L]
B = []                                                            # branch trains: dict(num, days, main, n, b, inward, base)
for tb, dr, mm, n, b, base in TB:
    t = T.get(tb + dr + mm)
    for num in t['cols']:
        M, D = col(tb + dr + mm, num, base)
        if not M or sum(x['a'] is not None for x in M) < 2: print('short', tb, dr, num); continue
        f = {}
        for q, bs in (('n', 'lny'), ('b', 'lbk')):
            F, FD = col(tb + dr + q, num, bs)
            if F: f[q] = (F, FD & D if FD & D else FD)
        B.append(dict(num=num, days=D, M=M, f=f, inn=dr in IN, base=base, name=t['names'].get(num, ''), tb=tb, thr=THRU[num] if tb == 'l8252' else None))
# ------------------------------------------------ additional trains: leaving times only
W = dict(w=range(6), y=range(5), k=[5], s=[6], d=range(7)); W = {k: frozenset(v) for k, v in W.items()}
def tm(x): h, m = x[:-1].split('.'); v = int(h) % 12 * 60 + int(m) + (720 if x[-1] == 'p' else 0); return v
def lst(s):
    """'s 9.14a 10.22a y 5.28p' -> [(days, minutes)]"""
    o = []; d = None
    for x in s.split():
        if x in W: d = W[x]
        else: o.append((d, tm(x)))
    return o
def full(base, inn, a, z):
    """the trains printed on a line that run from a to z"""
    o = []
    for b in B:
        if b['base'] == base and b['inn'] == inn and not b.get('add'):
            s = [x['s'] for x in b['M'] if x['a'] is not None]
            if a in s and z in s and s.index(a) < s.index(z): o.append(b)
    return o
NUMX = collections.Counter()
def add(base, inn, far, ny='', bk='', tb='x'):
    """trains between the city and far; ny, bk: the leaving times (outward) or ny = the leaving times at far (inward), bk = which cities"""
    fs, ja = station(base, far), station(base, JA)
    F = full(base, inn, fs if inn else ja, ja if inn else fs)
    if not F: print('no pattern', base, inn, far); return
    def pat(t0, key):
        """the nearest train of those with the most stops"""
        k = lambda b: sum(x['a'] is not None for x in b['M'][[x['s'] for x in b['M']].index(fs if inn else ja):] if inn or x['s']) ; mx = max(k(b) for b in F); c = [b for b in F if k(b) >= mx - 2 and (not key or all(q in b['f'] for q in key))] or F
        return min(c, key=lambda b: min(abs((next(x['d'] for x in b['M'] if x['s'] == (fs if inn else ja) and x['d'] is not None) - t0 + s) % 1440) for s in (0,)))
    if inn:
        for d, t in lst(ny):
            p = pat(t, ''); i = [x['s'] for x in p['M']].index(fs); M = p['M'][i:]; n = t - M[0]['d']; M = sh(M, n, True); M[0].pop('e'); NUMX[base] += 1
            B.append(dict(num=f'{base}{NUMX[base]}x', days=d, M=M, f={q: (sh(v[0], n, True), d) for q, v in p['f'].items() if not bk or q in bk}, inn=True, base=base, name='', add=1))
        return
    A = [(d, t, 'n') for d, t in lst(ny)]; C = [(d, t, 'b') for d, t in lst(bk)]
    for d, t, q in A + C:
        if q == 'b' and any(x[0] == d and abs(x[1] - t) <= 14 for x in A): continue
        m = next((x for x in sorted(C, key=lambda x: abs(x[1] - t)) if q == 'n' and x[0] == d and abs(x[1] - t) <= 14), None)
        p = pat(t + (20 if q == 'n' else 18), q); fn, _ = p['f'].get(q, (None, None))
        if fn is None: print('no feeder pattern', base, far); continue
        n = t - fn[0]['d']; i = [x['s'] for x in p['M']].index(fs); f = {q: (sh(fn, n, True), d)}; f[q][0][0].pop('e')
        if m and 'b' in p['f']: g = p['f']['b'][0]; f['b'] = (sh(g, m[1] - g[0]['d'], True), d); f['b'][0][0].pop('e')
        NUMX[base] += 1; B.append(dict(num=f'{base}{NUMX[base]}x', days=d, M=sh(p['M'][:i + 1], n, True), f=f, inn=False, base=base, name='', add=1))
add('lmn', False, 'Ronkonkoma', 's 11.08a 11.40a 4.33p 7.29p y 9.36p', 's 10.58a 11.35a 4.33p 7.28p y 9.29p')
add('lmn', True, 'Ronkonkoma', 's 8.09p 10.26p')
# (Brooklyn 8.18 p.m. is printed, New York 8.06: 8.08 read, as the other pairs are a minute or two apart; Claude)
add('loy', False, 'East Williston (Williston Park)', 'w 10.58a 12.29p y 5.27p 5.53p w 8.06p 10.55p', 'w 10.58a 12.28p y 5.26p w 8.08p 10.59p')
add('loy', True, 'East Williston (Williston Park)', 'y 7.42a'); add('loy', True, 'East Williston (Williston Park)', 'w 11.49a y 2.47p 6.44p', 'n')
add('lpj', False, 'Port Jefferson', 's 8.14a k 6.05p', 's 8.11a k 5.58p'); add('lpj', False, 'Northport', 'y 5.03p', 'y 4.56p')
add('lmt', False, 'Patchogue', 's 11.17a 4.01p 6.14p', 's 11.22a 3.57p 6.06p')
add('lmt', False, 'Babylon', 's 3.45a 4.49a 6.19a 7.50a 9.07a 9.51a 10.30a 12.08p 12.57p 3.03p 4.51p y 5.28p 5.41p w 5.43p y 6.13p 6.27p k 6.39p y 6.44p s 8.07p d 9.03p s 9.30p w 10.28p s 10.30p',
    's 3.48a 4.50a 6.20a 7.52a 9.01a 9.47a 10.22a 12.07p 12.56p 3.02p 4.52p y 5.30p w 5.42p y 6.23p k 6.42p y 6.42p s 8.07p d 8.58p s 9.28p 10.19p w 10.29p')
add('lmt', True, 'Patchogue', 's 2.01p 4.29p 7.11p 9.59p')
BL = re.search(r'leave Babylon Sundays (.*)', next(l for l in open(os.path.join(H, 'timetables_lirr', 'src', 'p347_t246.txt')) if 'leave Babylon Sundays' in l)).group(1)
def words(s, first):
    """'5.58, Sat. 7.00, 7.55, Sun. 8.02, ex Sun 8.15 ... a.m., Sun. 12.31 ... p.m.' -> the short form"""
    s = re.sub(r'\([^)]*\)', '', s); o = []; pend = []; d = first
    for tok in re.findall(r'Mon\. - Fri\.|ex Sun|Sat\.|Sundays|Sun\.|daily|\d+\.\d\d|a\.m\.|p\.m\.', s):
        if tok[0].isdigit(): pend.append((d, tok))
        elif tok in ('a.m.', 'p.m.'): o += [(x, y + tok[0]) for x, y in pend]; pend = []
        else: d = {'Mon. - Fri.': 'y', 'ex Sun': 'w', 'Sat.': 'k', 'Sundays': 's', 'Sun.': 's', 'daily': 'd'}[tok]
    if pend: print('no a.m. / p.m. for', pend)
    return ' '.join(f'{x} {y}' for x, y in o)
add('lmt', True, 'Babylon', words(BL, 's'))
HD = open(os.path.join(H, 'timetables_lirr', 'src', 'p348_t248.txt')).read(); g = lambda a, b: re.search(re.escape(a) + r'(.*?)' + b, HD, re.S).group(1)
add('lhe', False, 'Hempstead', words(g('leave New York Sundays', r'\n'), 's'), words(g('Brooklyn Sundays', r'\n'), 's')); add('lhe', True, 'Hempstead', words(g('Leave Hempstead Sundays', r'\n'), 's'))
add('llb', False, 'Long Beach', 's 9.14a 10.22a 11.35a 12.44p 1.33p 2.28p 5.45p 6.33p 7.44p 10.17p', 's 9.14a 10.22a 11.35a 12.37p 1.34p 2.31p 5.42p 6.34p 7.42p 10.19p'); add('llb', True, 'Long Beach', 's 6.19a 12.17p 2.48p 5.22p 6.53p 8.11p 9.22p')
# ------------------------------------------------ Tables 247, 247a, 249: leaving times only
def run(base, names, t0, inn, speed):
    """calls at names (the line's order from the city), leaving t0, at so many miles an hour with the stops"""
    R = {r[0]: r[1] for r in PL[base]}; N = names[::-1] if inn else names; L = []
    for n in N: L.append(dict(s=station(base, n), a=t0 + round(abs(R[n] - R[N[0]]) / speed * 60), d=t0 + round(abs(R[n] - R[N[0]]) / speed * 60), sg='', b=base, e=1))
    L[0].pop('e'); return L
def rows(f): return [r for r in csv.DictReader(l for l in open(os.path.join(H, 'timetables_lirr', 'src', f)) if l[0] != '#')]
def tl(r): return [(W[r['days']], tm(x.lstrip('x'))) for x in r['times'].split()]
PWN = [r[0] for r in PL['lpw']]; WHN = [r[0] for r in PL['lwh']]; RPN = [r[0] for r in PL['lrp']]; RBN = [r[0] for r in PL['lrb']]
X = []; k = 0
for tk, bs in WHOLE:
    for num in T[tk]['cols']: M, D = col(tk, num, bs); X.append(dict(num=num, days=D, M=M, bases=[bs], name=''))
for r in rows('p345_346_t247.csv'):
    gn = 'Great Neck' in (r['from'],) or r['to'] == 'GN'; N = PWN[:PWN.index('Great Neck') + 1] if gn else PWN
    for d, t in tl(r): k += 1; X.append(dict(num=f'pw{k}x', days=d, M=run('lpw', N, t, not r['from'].startswith('New'), 27.0), bases=['lpw'], name=''))
def pairs(n, b, lim=14):
    out = []; used = set()
    for d, t in n:
        m = next(((i, x) for i, x in sorted(enumerate(b), key=lambda q: abs(q[1][1] - t)) if i not in used and x[0] == d and abs(x[1] - t) <= lim), None)
        if m: used.add(m[0])
        out.append((d, t, m and m[1][1]))
    return out + [(d, None, t) for i, (d, t) in enumerate(b) if i not in used]
wh = rows('p347_t247a.csv'); get = lambda R, f: [y for r in R if r['from'] == f for y in tl(r)]
FN, FB = [r[0] for r in PL['lny']], [r[0] for r in PL['lbk']]
for d, n, b in pairs(get(wh, 'New York'), get(wh, 'Brooklyn')):
    k += 1; f = {}
    if n is not None: f['n'] = (run('lny', [NY, 'Woodside', 'Kew Gardens', JA], n, False, 35.0), d)
    if b is not None: f['b'] = (run('lbk', [BK, 'Brooklyn (Nostrand Avenue)', 'East New York', JA], b, False, 29.0), d)
    t = max(v[0][-1]['a'] for v in f.values()) + 2; B.append(dict(num=f'wh{k}x', days=d, M=run('lwh', WHN, t, False, 27.0), f=f, inn=False, base='lwh', name='', add=1))
for d, t in get(wh, 'West Hempstead'):
    k += 1; M = run('lwh', WHN, t, True, 27.0); e = M[-1]['a'] + 2
    B.append(dict(num=f'wh{k}x', days=d, M=M, f={'n': (run('lny', [NY, 'Woodside', 'Kew Gardens', JA], e, True, 35.0), d), 'b': (run('lbk', [BK, 'Brooklyn (Nostrand Avenue)', 'East New York', JA], e, True, 29.0), d)}, inn=True, base='lwh', name='', add=1))
rp = rows('p348_t249.csv')
for d, n, b in pairs(get(rp, 'New York'), get(rp, 'Brooklyn'), 12):
    k += 1
    if n is not None: X.append(dict(num=f'rp{k}x', days=d, M=run('lrp', RPN, n, False, 23.0), bases=['lrp'], name=''))
    if b is not None: X.append(dict(num=f'rb{k}x', days=d, M=run('lrb', RBN if n is None else RBN[:RBN.index('Woodhaven') + 1], b, False, 22.0), bases=['lrb'], name=''))
RN, RB = [[y for r in rp if r['from'].startswith('Rock') and r['to'] == z for y in tl(r)] for z in ('NY', 'Brooklyn')]
for d, t in RN: k += 1; X.append(dict(num=f'rp{k}x', days=d, M=run('lrp', RPN, t, True, 23.0), bases=['lrp'], name=''))
for d, t in RB:                                                   # the Brooklyn cars: a train of its own when no New York train leaves with it, else from Woodhaven
    k += 1; same = (d, t) in RN; M = run('lrb', RBN, t, True, 22.0); i = [x['s'] for x in M].index(station('lrb', 'Woodhaven'))
    X.append(dict(num=f'rb{k}x', days=d, M=M[i:] if same else M, bases=['lrb'], name=''))
# ------------------------------------------------ feeders drawn once
def city(F, inn): return (F[-1] if inn else F[0])['d'] % 1440
claim = collections.defaultdict(set); FE = {}
GK = {(b['inn'], q, city(F, b['inn'])): (F[0] if b['inn'] else F[-1])['d'] % 1440 for b in B if b.get('tb') != 'l8252' for q, (F, D) in b['f'].items()}; moved = 0
for b in B:                                                       # the folder's connecting trains are the Guide's, a minute or two apart in places: its times are put on the Guide's train
    if b.get('tb') != 'l8252': continue
    for q, (F, D) in b['f'].items():
        c, j = city(F, b['inn']), (F[0] if b['inn'] else F[-1])['d'] % 1440
        if (b['inn'], q, c) in GK: continue
        o = [k for k, v in GK.items() if k[:2] == (b['inn'], q) and abs(k[2] - c) <= 3 and abs(v - j) <= 4]
        if o: b.setdefault('key', {})[q] = min(o, key=lambda k: abs(k[2] - c)); moved += 1
def key(b, q): return b.get('key', {}).get(q) or (b['inn'], q, city(b['f'][q][0], b['inn']))
for b in B:
    for q, (F, D) in b['f'].items():
        k_ = key(b, q); e = FE.setdefault(k_, [F, set(), True]); e[1] |= D; e[2] = e[2] and (bool(b.get('add')) or b.get('tb') == 'l8252')
        if sum(x['a'] is not None for x in F) > sum(x['a'] is not None for x in e[0]): e[0] = F
ORD = ['lcb', 'lmt', 'lmn', 'lpj', 'loy', 'lhe', 'llb', 'lfr', 'lrk', 'lwh']; RUN = []; thr = collections.Counter()
for b in sorted(B, key=lambda b: (b.get('thr') is None, len(b['f']), bool(b.get('add')), ORD.index(b['base']))):
    got = None
    for q in 'nb' if b.get('thr') is None else b['thr']:
        if q not in b['f']: continue
        F, D = b['f'][q]; k_ = key(b, q)
        if b.get('thr') and claim[k_] & b['days']: print('  claimed twice', b['num'], q, k_)
        if b.get('thr') or b['days'] <= D and not (claim[k_] & b['days']): claim[k_] |= b['days']; got = (q, F); break
    M = b['M']; bs = [b['base']]
    if got:
        F = got[1]; bs.append('lny' if got[0] == 'n' else 'lbk')
        ref = (F[-1]['a'], M[0]['d']) if not b['inn'] else (M[-1]['a'], F[0]['d'])
        sft = round((ref[1] - ref[0]) / 1440) * 1440; F = sh(F, sft if not b['inn'] else -sft)
        A, C_ = (F, M) if not b['inn'] else (M, F)
        A, C_ = [dict(x) for x in A], [dict(x) for x in C_]
        if A[-1]['s'] == C_[0]['s']: C_[0]['a'] = A[-1]['a']; A.pop()
        while A and C_ and A[-1]['a'] is not None and next(x['a'] for x in C_ if x['a'] is not None) < A[-1]['d']: A.pop()
        M = A + C_
    thr[got and got[0]] += 1
    RUN.append(dict(num=b['num'], days=set(b['days']), M=M, name=b['name'], bases=bs, tabs=()))
left = gone = 0; ends = []                                        # what runs already between the city and Jamaica: (inward, city, time there, time at Jamaica, days, firm)
FIRM = {b['num'] for b in B if not b.get('add') and b.get('tb') != 'l8252'}
for r in RUN:
    a = {x['s']: x['d'] for x in r['M'] if x['d'] is not None}; j = station('lny', JA)
    for q, c in (('n', station('lny', NY)), ('b', station('lbk', BK))):
        if c in a and j in a: ends.append((a[j] < a[c], q, a[c] % 1440, a[j] % 1440, r['days'], r['num'] in FIRM))
for (inn, q, t), (F, D, soft) in sorted(FE.items(), key=lambda x: x[1][2]):
    rest = set(D) - claim[(inn, q, t)]; j = (F[0] if inn else F[-1])['d'] % 1440
    for i_, q_, c_, j_, d_, firm in ends:                          # an estimated time, or the July folder's, a few minutes from another train's: the same train
        if i_ == inn and q_ == q and abs(c_ - t) <= 3 and abs(j_ - j) <= 4 and (soft or not firm): gone += bool(rest & d_); rest -= d_
    ends.append((inn, q, t, j, rest, not soft))
    if not rest: continue
    F = [dict(x) for x in F]; b = 'lny' if q == 'n' else 'lbk'; ja = station(b, JA)
    if all(x['s'] != ja for x in F):                              # to or from Jamaica, the time there estimated
        c = F[0] if inn else F[-1]; m = max(2, round(dist(c['s'], ja) / 30 * 60)); y = dict(s=ja, a=c['a'] - m if inn else c['a'] + m, d=c['a'] - m if inn else c['a'] + m, sg='', b=b, e=1)
        F = [y] + F if inn else F + [y]
    left += 1; RUN.append(dict(num=f'f{left}x', days=rest, M=F, name='', bases=[b], tabs=()))
RUN += [dict(x, days=set(x['days']), tabs=()) for x in X]
ELB = {'lny', 'lbk', 'lhe', 'llb', 'lfr', 'lrk', 'lwh', 'lpw', 'lrp', 'lrb', 'lrx'}
# ------------------------------------------------ the Rockaway loop, and trains printed twice (22 Dec 2026)
# Table 252 prints the trains that go round the loop (out by Ozone Park, back by Valley Stream, or the other way) once outward and once inward, each half with a number of its own (1126 out, 1127 back) and the same
# times 67th Street - Gibson. They are one train: the first number to Far Rockaway, the second from there, linked in lirr_build.py (LINKS).
FR = station('lfr', 'Far Rockaway'); LINKS = []; EXTRA = []
at = lambda r: {x['s']: x for x in r['M'] if x['a'] is not None}
def same(x, y, tol):
    A, C_ = at(x), at(y); o = [(s, A[s]['a']) for s in A if s in C_ and min((A[s]['a'] - C_[s]['a']) % 1440, (C_[s]['a'] - A[s]['a']) % 1440) <= tol]
    if len(o) < 5: return []
    o.sort(key=lambda p: p[1]); return [s for s, _ in o] if C_[o[0][0]]['a'] < C_[o[-1][0]]['a'] else []
NY_ = {station('lny', 'New York (Penna. Station)'), station('lbk', 'Brooklyn (Flatbush Avenue)'), station('lny', JA)}
loop = [r for r in RUN if {'lfr', 'lrk', 'lrx'} & set(r['bases'])]; cutx, cuty = {}, {}
for i, x in enumerate(loop):
    for y in loop:
        if x is y or not x['days'] & y['days']: continue
        kx, ky = list(at(x)), list(at(y))
        o = same(x, y, 2 if 'x' in x['num'] + y['num'] else 0)
        if len(o) < 7 or FR not in o or kx[-1] != o[-1] or ky[0] != o[0] or kx[0] == o[0] or ky[-1] == o[-1]: continue      # x ends and y begins inside the shared stretch
        cutx.setdefault(id(x), (x, []))[1].append(y); cuty.setdefault(id(y), (y, []))[1].append(x)
for x, ys in cutx.values():
    cov = set().union(*(y['days'] for y in ys))
    if not x['days'] <= cov: print('  loop: some days without the second half', x['num'], sorted(x['days'] - cov)); EXTRA.append(dict(x, days=x['days'] - cov)); x['days'] &= cov
for y, xs in cuty.values():
    cov = set().union(*(x['days'] for x in xs))
    if not y['days'] <= cov: print('  loop: some days without the first half', y['num'], sorted(y['days'] - cov)); EXTRA.append(dict(y, days=y['days'] - cov)); y['days'] &= cov
for x, ys in cutx.values():
    i = [c['s'] for c in x['M']].index(FR); x['M'] = x['M'][:i + 1]; LINKS += [(x['num'], y['num']) for y in ys]
for y, xs in cuty.values():
    i = [c['s'] for c in y['M']].index(FR); M = [dict(c) for c in y['M'][i:]]; a = max((c['M'][-1]['a'] - M[0]['a'] + 720) % 1440 - 720 for c in xs)
    if a > 0: M[0]['a'] = M[0]['d'] = M[0]['a'] + a                 # an estimated half a minute or two early
    y['M'] = M
RUN += EXTRA
def trim(num, days, a=None, z=None, n=0):
    """keep a train from station a, or to station z"""
    r = [r for r in RUN if r['num'] == num and (days is None or r['days'] == days)]
    assert len(r) == 1, (num, len(r)); r = r[0]; k = [c['s'] for c in r['M']]
    r['M'] = r['M'][k.index(a) if a else 0:k.index(z) + 1 if z else None]
RUN = [r for r in RUN if r['num'] != 'lmt44x']; trim('lmt60x', None, a=station('lmt', JA))   # Sundays 2.39 and 10.37 p.m. from Babylon are the Patchogue trains of 2.01 and 9.59 (Claude)
print(gone, 'connecting trains taken as another a few minutes off;', moved, 'connecting trains of the folder put on the Guide\'s;', len(LINKS), 'loop trains joined at Far Rockaway')
_far = {station('lmt', n) for n, m, *_ in PL['lmt'] if m > 38.3} | {station('loy', n) for n, m, *_ in PL['loy'] if m > 21.9}
def motor(r):
    b = set(r['bases']) - ELB
    return (not b or b <= {'lmt', 'loy'}) and not r['name'] and not any(x['s'] in _far for x in r['M'])
if __name__ == '__main__':
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 70]
        if w: print('  fast:', r['num'], sorted(r['days']), w[:3])
    for b, R in PL.items():
        if b[0] != 'l': continue
        for i, x in enumerate(R):
            for y in R[i + 1:]:
                p, q = Q.STN.get((b, x[0])), Q.STN.get((b, y[0]))
                if p and q and p != q: Q.PM.setdefault((p, q), abs(y[1] - x[1])); Q.PM.setdefault((q, p), abs(y[1] - x[1]))
    for r in RUN: r['num'] = re.sub(r'(?<=\d)[a-w]$', '', r['num'])
    Q.motor = motor; Q.road = lambda r: 'lirr'
    c0 = Q.cell
    Q.cell = lambda x: re.sub(r'(?<![\d.])(?=\d)', '~', c0(x)) if x.get('e') and x['a'] is not None else c0(x)
    L = build_lines(RUN); S = write(L, pfx='lirr')
    p = os.path.join(H, 'timetables_prr', 'specs_lirr.json'); json.dump(dict(lines=S, links=LINKS, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(p, 'w'), ensure_ascii=False, indent=0)
    print(len(B), 'branch trains; through with', dict(thr), ';', left, 'feeders of their own;', len(RUN), 'trains;', sum(motor(r) for r in RUN), 'motor')
    for s, l in zip(S, L): print(f"  {s['key']} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}")
