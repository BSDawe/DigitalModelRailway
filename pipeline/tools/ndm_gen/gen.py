"""tools/ndm_gen/tables*.txt (the National Railways of Mexico, by train) -> timetables_ndm/src/*.txt in the form of tools/prr_check.py. Run: python3 tools/ndm_gen/gen.py [-v]
Form: '= T9 title' and a line of 'mile Station;...' (the table as printed; 'Station!C': Central time from there on, '!E' Eastern; '!C' alone on the line before: the table starts in Central time); '> t09w [up]' starts a table (up: its trains run up the page);
then a train a line: 'number days a|p [motor] [Name]: Station time;...' (the calls only; 'arrive/leave'; a letter in front is the printed sign; a|p: of the first time in the direction of running; X1 unnumbered, M mixed); '@Station t t ...' is a run of times, one for each station
from there on in the printed order (top to bottom, also for the trains that run up), '-' where there is none. A suffix (-a) keeps the pieces of one train apart; tools/cbq_lines.py takes it off."""
import glob, os, re, sys
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(D, '..', '..'); OUT = os.path.join(H, 'timetables_ndm', 'src'); sys.path.insert(0, os.path.join(H, 'tools'))
DAY = dict(D='daily', S='exSun', X='exSat', R='exMon', U='Mon,Tue,Wed,Thu,Fri', N='Sun', K='Sat', A='Mon,Wed,Fri', B='Tue,Thu,Sat')
mn = lambda x: int(x.split('.')[0]) % 12 * 60 + int(x.split('.')[1]); hm = lambda v: f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}"
def calls_of(c, N, up, where):
    out = []
    for x in c.split(';'):
        if x[0] == '@':
            s = max((n for n in N if x[1:].startswith(n + ' ')), key=len, default=None); assert s, (where, x[:40]); i = N.index(s); T = x[1 + len(s):].split(); assert i + len(T) <= len(N), (where, 'too many times', len(T), len(N) - i)
            out += [(N[i + j], t) for j, t in enumerate(T) if t != '-']
        else: s, t = x.rsplit(' ', 1); assert s in N, (where, s); out.append((s, t))
    if up and '@' in c: out.sort(key=lambda q: -N.index(q[0]))
    return out
def tables(fn):
    title = None; T = []; t = None; z = 'C'
    for n, l in enumerate(open(fn), 1):
        l = l.strip()
        if not l or l[0] == '#': continue
        if l[0] == '=': title = l[2:]; S = None; z = 'C'
        elif l[0] == '!': z = l[1]
        elif l in ('km', 'mi'): unit = l
        elif S is None:
            S = []
            for x in l.split(';'):
                m, s = x.split(' ', 1)
                if '!' in s: s, z = s.split('!')
                S.append((round(float(m) * (0.62137 if unit == 'km' else 1), 2), s, z))
            assert len({s for _, s, _ in S}) == len(S) and [m for m, *_ in S] == sorted(m for m, *_ in S), (fn, title, 'stations')
        elif l[0] == '>': k, _, u = l[2:].partition(' '); t = dict(key=k, title=title, S=S, up=u == 'up', tr=[]); T.append(t)
        else:
            h, _, c = l.partition(': '); q = re.fullmatch(r'(\S+) (\S+) ([ap])( motor)?(?: (.+))?', h); assert q, (fn, n, h)
            t['tr'].append((q[1], DAY.get(q[2], q[2]), q[3], bool(q[4]), q[5] or '', calls_of(c, [s for _, s, _ in S], t['up'], (os.path.basename(fn), n, h))))
    return T
def write(t):
    S = t['S'][::-1] if t['up'] else t['S']; N = [s for _, s, _ in S]; M = {s: m for m, s, _ in S}; key = t['key']; cols = []; C = []; names = []; motor = []; two = set()
    for num, d, ap, mo, nm, calls in t['tr']:
        ix = [N.index(s) for s, _ in calls]; assert ix == sorted(set(ix)), (key, num, 'order', [s for (s, _), a, b in zip(calls[1:], ix, ix[1:]) if b <= a])
        x = re.fullmatch(r'(M?)X(\d+)', num)
        if x: num = f"{x[1]}{key}_{x[2]}x"
        cols.append(num); C.append(dict(calls)); two |= {s for s, x in calls if '/' in x}
        if nm: names.append(f'{num} {nm}')
        if mo: motor.append(num)
    assert len(set(cols)) == len(cols), (key, 'the same number twice'); base = S[0][0]
    o = ['', f"@table {key} {t['title']}", '@cols ' + ' '.join(cols), '@days ' + ' '.join(q[1] for q in t['tr']), '@start ' + ' '.join(re.sub(r'^[^\d]*', '', list(c.values())[0].split('/')[-1]) + q[2] for q, c in zip(t['tr'], C))] + [f'@name {n}' for n in names] + ([f"@note motor {' '.join(motor)}"] if motor else []) + [f'@section A {S[0][2]}']
    zn = S[0][2]; other = {'C': 'M', 'M': 'C'}; chg = next((q[1] for p, q in zip(t['S'], t['S'][1:]) if p[2] != q[2]), None); two |= {chg} if chg else set()       # the station where the clock changes: down, arriving on the time above and leaving on its own; up, the other way
    for m, s, z in S:
        z0 = other[z] if s == chg and not t['up'] else z; z1 = other[z] if s == chg and t['up'] else z
        if z0 != zn: o.append('@tz ' + z0); zn = z0
        a = []; b = []
        for c in C:
            I = [N.index(x) for x in c]; k = N.index(s); x = c.get(s)
            if x is None: a.append('-' if min(I) <= k <= max(I) else '.'); b.append(a[-1])
            elif '/' in x: p, q = x.split('/'); a.append(p); b.append(re.sub(r'\d.*', '', p) + q)
            elif k == max(I): a.append(x); b.append('.')
            else: a.append('-' if k > min(I) else '.'); b.append(x)
        w = lambda st, c: o.append(f'{round(abs(m - base), 1)} | {st} | ' + ' '.join(c))
        if s in two:
            w(s + ' ar', a)
            if z1 != zn: o.append('@tz ' + z1); zn = z1
            w(s + ' lv', b)
        else: w(s, [q if p in '-.' else p for p, q in zip(a, b)])
    return o
if __name__ == '__main__':
    import prr_check
    os.makedirs(OUT, exist_ok=True); fs = []
    for fn in sorted(glob.glob(os.path.join(D, 'tables*.txt'))):
        f = os.path.join(OUT, os.path.basename(fn)); open(f, 'w').write('\n'.join(['# written by tools/ndm_gen/gen.py'] + [x for t in tables(fn) for x in write(t)]) + '\n'); fs.append(f)
    prr_check.main(fs)
