"""tools/co_gen/t*.txt (the Chesapeake & Ohio's tables as printed; the form is in tools/atsf_gen/FORMAT.md) -> timetables_co/src/*.txt in the form of tools/prr_check.py. Run: python3 tools/co_gen/gen.py [file ... : only these, checked, nothing written]"""
import glob, os, re, sys, tempfile
D = os.path.dirname(os.path.abspath(__file__)); H = os.path.join(D, '..', '..'); OUT = os.path.join(H, 'timetables_co', 'src'); sys.path.insert(0, os.path.join(H, 'tools'))
DAY = dict(D='daily', S='exSun', X='exSat', R='exMon', U='Mon,Tue,Wed,Thu,Fri', N='Sun', K='Sat', H='Mon', I='Tue', W='Wed', J='Thu', F='Fri', A='Mon,Wed,Fri', B='Tue,Thu,Sat')
def change(t, v, fn):
    """'@change M88-79 M88 | Ripley | M79:R': a column headed by several numbers is several trains (Brendan, 24 Dec 2026): cut where the number changes (':R': other days from there, for a piece that starts after midnight); real_ends.NUM_JOINS joins them."""
    old, *w = v.split(' ', 1); w = w[0].split(' | '); nums = [x.partition(':')[0] for x in w[::2]]; days = [x.partition(':')[2] for x in w[::2]]; at = w[1::2]; i = t['cols'].index(old); R = t['rows'][::-1] if t['up'] else t['rows']
    base = lambda s: re.sub(r' (ar|lv)$', '', s); new = [['.'] * len(nums) for _ in R]; j = 0; clock = {}; prev = None; h = 0
    for k, (z, m, st, c) in enumerate(R):
        x = c[i]; q = re.sub(r'^[^\d]*', '', x)
        if q:                                                     # the hour, for each piece's a. or p.
            a = (int(q.split('.')[0]) % 12) * 60 + int(q.split('.')[1]) - {'C': 0, 'M': -60, 'P': -120}[z]
            if prev is None: h = a + 720 * (t['ap'].split()[i] == 'p')
            else: h += (a - prev) % 720
            prev = a; clock[k] = 'ap'[((h + {'C': 0, 'M': -60, 'P': -120}[z]) // 720) % 2]
        new[k][j] = x
        if j < len(at) and base(st) == at[j] and not (k + 1 < len(R) and base(R[k + 1][2]) == at[j]):      # the last row of the place where the number changes: the next train leaves here
            j += 1; new[k][j] = x
            if st.endswith(' lv'): new[k][j - 1] = '.'
    assert j == len(at), (fn, t['key'], v, 'change not found'); ap = [next(clock[k] for k in range(len(R)) if new[k][q] not in '-.') for q in range(len(nums))]; en = [[clock[k] for k in range(len(R)) if new[k][q] not in '-.'][-1] for q in range(len(nums))]
    put = lambda key, L: t.__setitem__(key, ' '.join((w := t[key].split())[:i] + L + w[i + 1:]))
    put('code', [d or t['code'].split()[i] for d in days]); put('ap', ap)
    if t.get('end'): put('end', en)
    if t.get('motor'): t['motor'] = re.sub(rf'(?<!\S){re.escape(old)}(?!\S)', ' '.join(nums), t['motor'])
    t['cols'][i:i + 1] = nums; new = new[::-1] if t['up'] else new; t['rows'] = [(z, m, st, c[:i] + n + c[i + 1:]) for (z, m, st, c), n in zip(t['rows'], new)]
def flush(t, out, fn):
    if t.get('off'): return                                       # '@off': a block kept for the record, not used
    if t.get('change'): change(t, t['change'], fn)
    if t.get('skip'):                                             # '@skip 79 M80': columns printed whole in another table
        K = [i for i, c in enumerate(t['cols']) if c not in t['skip'].split()]
        for k in ('code', 'ap', 'end'):
            if t.get(k): w = t[k].split(); t[k] = ' '.join(w[i] for i in K)
        t['cols'] = [t['cols'][i] for i in K]; t['rows'] = [(z, m, st, [c[i] for i in K]) for z, m, st, c in t['rows'] if any(c[i] != '.' for i in K)]
    for i, c in enumerate(t['cols']):                             # an unnumbered train is one of its table: 'X1' of t27s -> 't27s_1x' (tools/prr_lines.py shows no number for ...x)
        q = re.fullmatch(r'(M?)X(\d+)', c)
        if q: t['cols'][i] = f"{q[1]}{t['key']}_{q[2]}x"; t['motor'] = re.sub(rf'(?<!\S){c}(?!\S)', t['cols'][i], t.get('motor', '')); t['names'] = [re.sub(rf'^{c} ', t['cols'][i] + ' ', n) for n in t['names']]
    R = t['rows'][::-1] if t['up'] else t['rows']; n = len(t['cols']); first = [None] * n
    for z, m, st, c in R:
        for i, x in enumerate(c):
            if first[i] is None and x not in '-.': first[i] = re.sub(r'^[^\d]*', '', x)
    for k in ('code', 'ap'): assert len(t[k].split()) == n, (fn, t['key'], k, len(t[k].split()), n)
    assert all(first), (fn, t['key'], 'a column without a time', [c for c, f in zip(t['cols'], first) if not f])
    assert len(set(t['cols'])) == n, (fn, t['key'], 'the same number twice')
    M = [float(r[1]) for r in R]; assert M == sorted(M) or M == sorted(M, reverse=True), (fn, t['key'], 'miles out of order', [(a[2], a[1], b[1]) for a, b in zip(R, R[1:]) if (float(b[1]) - float(a[1])) * (M[-1] - M[0]) < 0][:4])
    down = M[-1] >= M[0]; base = M[0]
    out += ['', f"@table {t['key']} {t['title']}", '@cols ' + ' '.join(t['cols']), '@days ' + ' '.join(DAY.get(c, c) for c in t['code'].split()), '@start ' + ' '.join(f + a for f, a in zip(first, t['ap'].split()))]
    if t.get('end'): assert len(t['end'].split()) == n, (fn, t['key'], 'end'); out.append('@end ' + t['end'])
    out += [f'@name {x}' for x in t['names']] + ([f"@note motor {t['motor']}"] if t.get('motor') else []); z = R[0][0]; out.append(f'@section A {z}')
    for zz, m, st, c in R:
        if zz != z: out.append(f'@tz {zz}'); z = zz
        out.append(f"{round(abs(float(m) - base), 1)} | {st} | {' '.join(c)}")
def run(fn):
    out = []; t = None; z = 'C'
    for k, l in enumerate(open(fn), 1):
        l = l.rstrip('\n').strip()
        if not l: continue
        if l[0] == '#': (out if t is None else t['c']).append(l); continue
        if l[0] == '@':
            k_, _, v = l[1:].partition(' ')
            if k_ == 'table':
                if t: flush(t, out, fn); out += t['c']
                a, _, b = v.partition(' '); t = dict(key=a, title=b, rows=[], up=False, c=[], names=[]); z = 'C'
            elif k_ == 'up': t['up'] = True
            elif k_ == 'cols': t['cols'] = v.split()
            elif k_ == 'tz': z = v.strip()
            elif k_ == 'name': t['names'].append(v)
            else: t[k_] = v
            continue
        p = [x.strip() for x in l.split('|')]; assert len(p) == 3, (fn, k, l); c = p[2].split(); assert len(c) == len(t['cols']), (fn, k, l, len(c), 'cells for', len(t['cols']), 'columns')
        t['rows'].append((z, p[0], p[1], c))
    flush(t, out, fn); return out + t['c']
if __name__ == '__main__':
    import prr_check
    if sys.argv[1:]:
        for fn in sys.argv[1:]:
            o = run(fn); p = os.path.join(tempfile.mkdtemp(), os.path.basename(fn)); open(p, 'w').write('\n'.join(o) + '\n'); prr_check.main([p])
    else:
        os.makedirs(OUT, exist_ok=True)
        for f in glob.glob(os.path.join(OUT, '*.txt')): os.remove(f)
        for fn in sorted(glob.glob(os.path.join(D, 't*.txt'))): open(os.path.join(OUT, os.path.basename(fn)), 'w').write('\n'.join(run(fn)) + '\n')
