"""tools/nkp_gen/p*.txt (the Nickel Plate's tables as printed; '@up' = read upward) -> timetables_nkp/src/*.txt in the form of tools/prr_check.py. Days: letters for the signs, with Monday July 5 a holiday
(Independence Day observed: the tables define their holidays, and Table 37 names the date). Run: python3 tools/nkp_gen/gen.py"""
import glob, os, re
D = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.join(D, '..', '..', 'timetables_nkp', 'src'); os.makedirs(OUT, exist_ok=True)
DAY = dict(D='daily', S='exSun', X='exSat', R='exMon', U='Mon,Tue,Wed,Thu,Fri', V='Tue,Wed,Thu,Fri', T='Tue,Wed,Thu,Fri,Sat', K='Sat', C='Mon,Sat', H='Mon', N='Sun', M='Mon,Sun')
NAME = {}
def flush(t, out):
    n = len(t['cols']); Z = []; z = 'E'
    for r in t['rows']:
        if r[0] == '@': z = r.split()[1]
        else: Z.append((r, z))
    if t['up']: Z = Z[::-1]
    R = []; z = None
    for r, y in Z:
        if y != z: R.append('@tz ' + y); z = y
        R.append(r)
    first = [None] * n
    for r in R:
        if r[0] == '@': continue
        for i, x in enumerate(r[2].split()):
            if first[i] is None and x not in '-.': first[i] = re.sub(r'^[^\d]*', '', x)
    top = max(float(r[0]) for r in R if r[0][0] != '@')
    out += ['', f"@table {t['key']} {t['title']}", '@cols ' + ' '.join(t['cols']), '@days ' + ' '.join(DAY[c] for c in t['code'].split()), '@start ' + ' '.join(f + a for f, a in zip(first, t['ap'].split()))]
    out += [f'@name {c} {NAME[c]}' for c in t['cols'] if c in NAME]
    out.append('@section A ' + R[0].split()[1]); R = R[1:]
    for r in R: out.append(r if r[0] == '@' else f"{round(top - float(r[0]), 1) if t['up'] else r[0]} | {r[1]} | {r[2]}")
for fn in sorted(glob.glob(os.path.join(D, 'p*.txt'))):
    out = []; t = None
    for l in open(fn):
        l = l.rstrip('\n')
        if not l: continue
        if l[0] == '#':
            out.append(l) if t is None else t['c'].append(l); continue
        if l[0] == '@':
            k, _, v = l[1:].partition(' ')
            if k == 'table':
                if t: flush(t, out); out += t['c']
                a, _, b = v.partition(' '); t = dict(key=a, title=b, rows=[], up=False, c=[])
            elif k == 'up': t['up'] = True
            elif k == 'cols': t['cols'] = v.split()
            elif k == 'tz': t['rows'].append(l)
            else: t[k] = v
            continue
        p = tuple(x.strip() for x in l.split('|')); assert len(p[2].split()) == len(t['cols']), (fn, l, len(p[2].split()), len(t['cols'])); t['rows'].append(p)
    flush(t, out); out += t['c']; open(os.path.join(OUT, os.path.basename(fn)), 'w').write('\n'.join(out) + '\n')
