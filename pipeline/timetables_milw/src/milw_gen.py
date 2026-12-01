# Milwaukee Road timetable generator (Official Guide, May 1948). Cells given sparsely {row index: text}; a time already ending a/p is kept and resets the half.
import csv, io, re
import os; OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..') + '/'
DAYS = {'daily': 'daily', 'ex Sun': 'daily except Sunday', 'Sun': 'Sunday only', 'Sat': 'Saturday only', 'ex Sat': 'daily except Saturday', 'ex Sat Sun': 'daily except Saturday and Sunday', 'MWF': 'Monday, Wednesday and Friday', 'TTS': 'Tuesday, Thursday and Saturday', 'SMWF': 'Sunday, Monday, Wednesday and Friday', 'TS': 'Tuesday and Saturday', 'MWS': 'Monday, Wednesday and Saturday', 'Tue': 'Tuesday only'}
DSTR = {'daily': 'daily', 'ex Sun': 'ex Sun', 'Sun': 'Sun', 'Sat': 'Sat', 'ex Sat': 'Mon,Tue,Wed,Thu,Fri,Sun', 'ex Sat Sun': 'Mon,Tue,Wed,Thu,Fri', 'MWF': 'Mon,Wed,Fri', 'TTS': 'Tue,Thu,Sat', 'SMWF': 'Mon,Wed,Fri,Sun', 'TS': 'Tue,Sat', 'MWS': 'Mon,Wed,Sat', 'Tue': 'Tue'}
def ampm(cells, start, dirn):
    order = list(range(len(cells))) if dirn == 'down' else list(range(len(cells) - 1, -1, -1))
    half = start; prev = None; out = list(cells)
    for i in order:
        c = cells[i]
        if not c or c == '-': out[i] = ''; continue
        def fix(m):
            nonlocal half, prev
            h, mi, x = int(m.group(1)), int(m.group(2)), m.group(3)
            v = (h % 12) * 60 + mi
            if x: half = x
            elif prev is not None and v < prev: half = 'p' if half == 'a' else 'a'
            prev = v
            return f'{h}.{mi:02d}{half}'
        out[i] = re.sub(r'(\d+)\.(\d+)([ap]?)', fix, c)
    return out
def fmt(t): return t.replace('a', ' a.m.').replace('p', ' p.m.')
def train(ST, col, num, dirn, days, half, name, cells, src, extra='', links='', kind='passenger'):
    n = len(ST); L = [''] * n
    for k, v in cells.items(): L[k] = v
    L = ampm(L, half, dirn)
    rng = list(range(n)) if dirn == 'down' else list(range(n - 1, -1, -1))
    ia = next(i for i in rng if L[i]); ib = next(i for i in rng[::-1] if L[i])
    bare = lambda c: re.sub(r'^(ar|lv) ', '', c)
    a = bare(L[ia].split(' / ')[-1]).lstrip('abcdefghijklmnopqrstuvwxyz'); b = bare(L[ib].split(' / ')[0]).lstrip('abcdefghijklmnopqrstuvwxyz')
    L[ia] = 'lv ' + bare(L[ia].split(' / ')[-1]); L[ib] = 'ar ' + bare(L[ib].split(' / ')[0])
    nm = f' ({name})' if name else ''
    note = f'Milwaukee Road {"additional train" if num == "additional" else "No. " + num}{nm}, {DAYS[days]}: {ST[ia][1].split(",")[0]} {fmt(a)} to {ST[ib][1].split(",")[0]} {fmt(b)}{extra} ({src}).'
    return dict(col=col, num=num, dir=dirn, days=f'"{DSTR[days]}"' if ' ' in DSTR[days] or ',' in DSTR[days] else DSTR[days], name=name, note=note, links=links, cells=L, kind=kind)
def write(fn, head, ST, trains):
    o = io.StringIO()
    for h in head: o.write('# ' + h + '\n')
    for t in trains:
        o.write(f'#train col={t["col"]} num={"" if t["num"] == "additional" else t["num"]} dir={t["dir"]} days={t["days"]} kind={t["kind"]}' + (f' name="{t["name"]}"' if t['name'] else '') + f' note="{t["note"]}"' + (f' links="{t["links"]}"' if t['links'] else '') + '\n')
    w = csv.writer(o, lineterminator='\n'); w.writerow(['mile', 'station', 'principal', 'prov', 'tz'] + [t['col'] for t in trains])
    for i, s in enumerate(ST): w.writerow(list(s) + [t['cells'][i] for t in trains])
    open(OUT + fn, 'w').write(o.getvalue())
def stations(spec, st_of, tz_of):
    """spec: 'mile name[*]' lines; * = principal"""
    out = []
    for i, line in enumerate(x for x in spec.strip().split('\n')):
        m, nm = line.split(' ', 1); p = 1 if nm.endswith('*') else 0; nm = nm.rstrip('*')
        st, pr = st_of(i); out.append((m, f'{nm}, {st}', p, pr, tz_of(i)))
    return out
