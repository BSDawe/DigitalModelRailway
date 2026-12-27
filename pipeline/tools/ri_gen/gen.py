"""tools/ri_gen/tables*.txt (the Rock Island's tables, by train) -> timetables_ri/src/*.txt in the form of tools/prr_check.py. Run: python3 tools/ri_gen/gen.py [-v]
Form: '= T9 title' and a line of 'mile Station;...' (the table as printed; 'Station!M': the clock changes to Mountain there; '!M' alone on the line before: the whole table in Mountain time); '> t09w [up]' starts a table (up: its trains run up the page);
then a train a line: 'number days a|p [motor] [Name]: Station time;...' (the calls only; 'arrive/leave'; a letter in front is the printed sign, ~ estimated; a|p: of the first time; X1 unnumbered, M mixed). '* From To : days a|p leaves arrives;...' unnumbered trains.
Unnumbered trains with only their end times printed get their other stops, '~', from the times of the table's own trains (estimate())."""
import glob, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(D, '..', '..'); OUT = os.path.join(H, 'timetables_ri', 'src'); sys.path.insert(0, os.path.join(H, 'tools'))
DAY = dict(D='daily', S='exSun', X='exSat', R='exMon', U='Mon,Tue,Wed,Thu,Fri', N='Sun', K='Sat', A='Mon,Wed,Fri', B='Tue,Thu,Sat')
mn = lambda x: int(x.split('.')[0]) % 12 * 60 + int(x.split('.')[1]); hm = lambda v: f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}"
STEP = dict(zip('Chicago|Englewood|Auburn Park|Washington Heights|Blue Island|Oak Forest|Tinley Park|Mokena|New Lenox|Joliet'.split('|'), (0, 12, 18, 25, 32, 42, 48, 56, 63, 73)))       # minutes of a train that stops all the way
def estimate(key, calls, S):
    """stops between the printed times: Englewood always (printed: every train stops there), Beverly Hills on the suburban line; all the stations from 33 minutes Blue Island - Joliet and 34 Chicago - Blue Island; the suburban line's own stations are not in the table"""
    out = [calls[0]]
    for (a, x), (b, y) in zip(calls, calls[1:]):
        m = (mn(y) - mn(x)) % 720; i, j = S.index(a), S.index(b); d = 1 if j > i else -1; sub = key.startswith('t03') and 'Blue Island' in (a, b) and 'Chicago' in (a, b)
        full = {a, b} >= {'Blue Island', 'Joliet'} and m >= 33 or {a, b} >= {'Chicago', 'Blue Island'} and m >= 34 and not sub or 'Washington Heights' in (a, b)
        k = S[i + d:j:d] if full and not sub else [s for s in S[i + d:j:d] if s == 'Englewood' or sub and s == 'Beverly Hills']
        for s in k: out.append((s, '~' + hm((mn(x) + round(m * (((12, 21) if a == 'Chicago' else (33, 24))[s == 'Beverly Hills'] / 45 if sub else abs(STEP[s] - STEP[a]) / abs(STEP[b] - STEP[a])))) % 720)))
        out.append((b, y))
    return out
def tables(fn):
    title = None; T = []; t = None; z0 = 'C'
    for n, l in enumerate(open(fn), 1):
        l = l.strip()
        if not l or l[0] == '#': continue
        if l[0] == '=': title = l[2:]; S = None; z0 = 'C'
        elif l == '!M': z0 = 'M'
        elif S is None:
            S = []
            for x in l.split(';'): m, s = x.split(' ', 1); S.append((float(m), s.split('!')[0], s.endswith('!M')))
        elif l[0] == '>': k, _, u = l[2:].partition(' '); t = dict(key=k, title=title, S=S, up=u == 'up', z0=z0, tr=[]); T.append(t)
        elif l[0] == '*':
            a, b = l[2:].split(' : ')[0], l.split(' : ')[1]; a = re.fullmatch(r'(Chicago|Blue Island) (Chicago|Blue Island)', a)
            for i, x in enumerate(b.split(';')): d, ap, p, q = x.split(); t['tr'].append((f'X{100 + i}', DAY.get(d, d), ap, False, '', [(a[1], p), (a[2], q)]))
        else:
            h, _, c = l.partition(': '); q = re.fullmatch(r'(\S+) (\S+) ([ap])( motor)?(?: (.+))?', h); assert q, (fn, n, h)
            t['tr'].append((q[1], DAY.get(q[2], q[2]), q[3], bool(q[4]), q[5] or '', [tuple(x.rsplit(' ', 1)) for x in c.split(';')]))
    return T
def write(t):
    S = t['S'][::-1] if t['up'] else t['S']; N = [s for _, s, _ in S]; key = t['key']; cols = []; C = []; names = []; motor = []; two = set()
    for num, d, ap, mo, nm, calls in t['tr']:
        for s, x in calls: assert s in N, (key, num, s)
        ix = [N.index(s) for s, _ in calls]; assert ix == sorted(set(ix)), (key, num, 'order', [s for (s, _), a, b in zip(calls[1:], ix, ix[1:]) if b <= a])
        x = re.fullmatch(r'(M?)X(\d+)', num)
        if x: calls = estimate(key, calls, N); num = f"{x[1]}{key}_{x[2]}x"
        cols.append(num); C.append(dict(calls)); two |= {s for s, x in calls if '/' in x}
        if nm: names.append(f'{num} {nm}')
        if mo: motor.append(num)
    assert len(set(cols)) == len(cols), (key, 'the same number twice')
    chg = next((s for _, s, z in S if z), None); two |= {chg} if chg else set(); base = S[0][0]; z = 'M' if t['up'] and chg else t['z0']
    o = ['', f"@table {key} {t['title']}", '@cols ' + ' '.join(cols), '@days ' + ' '.join(q[1] for q in t['tr']), '@start ' + ' '.join(re.sub(r'^[^\d]*', '', q[5][0][1].split('/')[-1]) + q[2] for q in t['tr'])] + [f'@name {n}' for n in names] + ([f"@note motor {' '.join(motor)}"] if motor else []) + [f'@section A {z}']
    L = [q[5][-1][0] for q in t['tr']]
    for m, s, zc in S:
        a = []; b = []
        for i, c in enumerate(C):
            I = [N.index(x) for x in c]; k = N.index(s); x = c.get(s); inn = min(I) <= k <= max(I)
            if x is None: a.append('-' if inn else '.'); b.append(a[-1])
            elif '/' in x: p, q = x.split('/'); a.append(p); b.append(re.sub(r'\d.*', '', p) + q)
            elif s == L[i]: a.append(x); b.append('.')
            else: a.append('-' if k > min(I) else '.'); b.append(x)
        w = lambda st, c: o.append(f'{round(abs(m - base), 1)} | {st} | ' + ' '.join(c))
        if s in two:
            w(s + ' ar', a)
            if zc: o.append('@tz ' + ('C' if t['up'] else 'M'))
            w(s + ' lv', b)
        else: w(s, [q if p in '-.' else p for p, q in zip(a, b)])
    return o
if __name__ == '__main__':
    import prr_check
    os.makedirs(OUT, exist_ok=True); fs = []
    for fn in sorted(glob.glob(os.path.join(D, 'tables*.txt'))):
        f = os.path.join(OUT, os.path.basename(fn)); open(f, 'w').write('\n'.join(['# written by tools/ri_gen/gen.py'] + [x for t in tables(fn) for x in write(t)]) + '\n'); fs.append(f)
    prr_check.main(fs)
