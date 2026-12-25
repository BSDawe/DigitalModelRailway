"""Reader and checker for the Pennsylvania transcriptions (timetables_prr/src/*.txt). Run: python3 tools/prr_check.py [file ...]
@table key title; @cols numbers; @days; @start first time of each column with a / p (again for each section); @end a / p printed at the foot; @section name tz; @tz a change of zone.
Cells: a time as printed, with its sign in front; '-' passes; '.' not in this column. a.m. / p.m. is worked out: each time is the first one at or after the one before it.
Checks: the foot's a / p; speeds over 85 mph or under 12; the same train number printed in another table with another time at the same station."""
import glob, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z = {'E': 0, 'C': 60, 'M': 120, 'P': 180}
T = re.compile(r'^([^\d.]*)(\d{1,2})\.(\d\d)$')
def load(fn):
    out = []; t = None
    for n, l in enumerate(open(fn), 1):
        l = l.rstrip('\n')
        if not l or l[0] == '#': continue
        if l[0] == '@':
            k, _, v = l[1:].partition(' ')
            if k == 'table': key, _, title = v.partition(' '); t = dict(key=key, title=title, file=os.path.basename(fn), rows=[], names={}, notes=[], sec='', tz='E'); out.append(t)
            elif k == 'cols': t['cols'] = v.split()
            elif k == 'days': t['days'] = v.split()
            elif k == 'end': t['end'] = v.split()
            elif k == 'start': t['start'] = v.split(); t['last'] = [None] * len(t['cols'])
            elif k == 'section': t['sec'], t['tz'] = v.split(); t['last'] = [None] * len(t['cols']) if t['rows'] else t.get('last', [None] * len(t['cols']))
            elif k == 'tz': t['tz'] = v.strip()
            elif k == 'name': a, _, b = v.partition(' '); t['names'][a] = b
            elif k == 'note': t['notes'].append(v)
            continue
        m, st, c = [x.strip() for x in l.split('|')]; c = c.split()
        assert len(c) == len(t['cols']), (fn, n, st, len(c), len(t['cols']))
        row = dict(mile=float(m), st=st, sec=t['sec'], tz=t['tz'], cells=[])
        for i, x in enumerate(c):
            q = T.match(x)
            if not q: assert x in '-.', (fn, n, x); row['cells'].append(None if x == '.' else '-'); continue
            h, mi = int(q[2]), int(q[3]); assert 1 <= h <= 12 and mi < 60, (fn, n, x)
            if t['last'][i] is None:
                s = t['start'][i]; assert s[:-1] == f'{h}.{mi:02d}', (fn, n, st, t['cols'][i], x, s); v = (h % 12) * 60 + mi + (720 if s[-1] == 'p' else 0) + Z[t['tz']]
            else:
                v = (h % 12) * 60 + mi + Z[t['tz']]
                while v < t['last'][i]: v += 720
                while v - 720 >= t['last'][i]: v -= 720                 # just after midnight Eastern is still the evening in the Central zone
            t['last'][i] = v; row['cells'].append((q[1], v - Z[t['tz']], v))
        t['rows'].append(row)
    return out
def hm(v): v %= 1440; return f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}{'p' if v >= 720 else 'a'}"
def main(files):
    seen = {}; bad = 0; cells = 0
    for fn in files:
        for t in load(fn):
            for i, col in enumerate(t['cols']):
                prev = None; fin = None
                for r in t['rows']:
                    c = r['cells'][i]
                    if not isinstance(c, tuple): continue
                    cells += 1; fin = c if r['sec'] == t['rows'][-1]['sec'] or r['sec'] == 'C' or t['key'] == 't001e' else fin
                    if prev and prev[0] == r['sec']:
                        d = r['mile'] - prev[1]; m = c[2] - prev[2]
                        if d > 0 and r['mile'] > 5 and (m <= 0 or d / m * 60 > 85 or (d / m * 60 < 15 and d > 5)): bad += 1; print(f"  {t['key']} {col}: {prev[3]} {hm(prev[4])} - {r['st']} {hm(c[1])}: {d:.1f} mi in {m} min")
                    prev = (r['sec'], r['mile'], c[2], r['st'], c[1])
                    s = re.sub(r' (lv|ar)$', '', r['st'])
                    for no in col.split('-'): seen.setdefault((s, r['st'][-3:] if r['st'][-3:] in (' lv', ' ar') else '', col), set()).add(hm(c[1]))
                last = [r['cells'][i] for r in t['rows'] if isinstance(r['cells'][i], tuple) and r['sec'] != ('L')]
                if 'end' in t and last:
                    e = [x for x in (last[-1],)][0]; got = hm(e[1])[-1]
                    if t['key'] == 't001w' or t['key'] == 't005w': got = hm(e[1])[-1]
                    if got != t['end'][i]: bad += 1; print(f"  {t['key']} {col}: ends {hm(e[1])}, foot says {t['end'][i]}")
    by = {}
    for fn in files:
        for t in load(fn):
            for i, col in enumerate(t['cols']):
                for r in t['rows']:
                    c = r['cells'][i]
                    if isinstance(c, tuple):
                        for no in ([col] if '-' not in col else [col, col.split('-')[0]] if r['sec'] in 'AB' else [col]): by.setdefault((no, r['st']), {}).setdefault(hm(c[1]), set()).add(t['key'])
    dif = {k: v for k, v in by.items() if len(v) > 1}
    for k, v in sorted(dif.items()): print('  differs:', *k, {a: sorted(b) for a, b in v.items()})
    print(cells, 'times;', bad, 'to look at;', sum(len(set().union(*v.values())) > 1 for v in by.values()), 'train-stations in two tables,', len(dif), 'differ')
if __name__ == '__main__': main(sys.argv[1:] or sorted(glob.glob(os.path.join(HERE, 'timetables_prr', 'src', '*.txt'))))
