"""Boston & Maine Official Guide tables (May 1948, pages 100 - ; Brendan's images, private repo scans/og1948_bm/): transcriptions in timetables_bm/tNNNx.py, written out as
ab_table CSVs (timetables_bm/bm_tNNNx.csv) by this script. A module gives HEAD (comment lines), ROWS [(mile, station, principal, prov)], a row's name repeated for an
arrive / leave pair (merged into "ar x / lv y"), DIR ('down' / 'up') and T [(col, num, days, meridiem of the first time, kind, name, note, cells)], cells one token per row:
'-' or '' no time, a time h.mm with any sign letters before it (f, e, g, ...). Times roll a.m. / p.m. when the clock goes back."""
import importlib.util, os, sys, glob
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def mins(t):
    h, m = t.split('.'); return (int(h) % 12) * 60 + int(m)
# Where a module marks every row principal (Claude's transcriptions from Table 16 on and the 1949 tables), the principal stations are worked out (Brendan,
# 19 Dec 2026: the local stops were all shown as major): the table's ends, the towns below, and stations a Guide transcription (t006 - t017) marks principal.
MAJOR = {'Boston', 'Concord', 'Laconia', 'Lakeport', 'Tilton', 'Plymouth', 'Woodsville', 'Littleton and Bethlehem', 'Whitefield', 'Fabyan-Bretton Woods',
         'Springfield', 'Holyoke', 'Northampton', 'Greenfield', 'East Northfield', 'Brattleboro', 'Bellows Falls', 'Claremont Junction', 'Claremont', 'Windsor',
         'White River Jct.', 'Wells River', 'Keene', 'Fitchburg', 'Winchendon', 'Gardner', 'Worcester', 'Peterboro', 'Lowell', 'Lawrence', 'Manchester', 'Portsmouth',
         'Rockingham', 'Dover', 'Rochester', 'Sanbornville', 'Wolfeboro', 'Conway', 'North Conway', 'Intervale', 'Gloucester', 'Rockport', 'Beverly', 'Salem', 'Lynn',
         'Swampscott', 'Marblehead', 'Danvers', 'Topsfield', 'Lexington', 'Bedford', 'Stoneham', 'Medford', 'Waltham North', 'Hudson', 'Clinton', 'Lancaster', 'Maynard',
         'North Bennington', 'Franklin', 'Lebanon', 'Newport', 'Ayer', 'Saugus', 'Winchester', 'Wakefield Junction', 'Derry', 'Lisbon', 'Gorham', 'Lancaster',
         'Bradford', 'Warner', 'Candia', 'Epping'}
_BOLD = set()
def _bold():
    import csv
    for f in glob.glob(os.path.join(HERE, 'timetables_bm', 'bm_t0[01]*.csv')):
        if os.path.basename(f)[3:7] not in ('t006', 't007', 't008', 't011', 't012', 't014', 't017'): continue
        R = list(csv.reader(l for l in open(f) if not l.startswith('#')))
        i = R[0].index('principal'); _BOLD.update(r[1] for r in R[1:] if r[i] == '1')
def gen(path):
    spec = importlib.util.spec_from_file_location('t', path); M = importlib.util.module_from_spec(spec); spec.loader.exec_module(M)
    rows = M.ROWS; names = []
    if all(r[2] for r in rows) and len(rows) > 3 and os.path.basename(path)[:4] not in ('t006', 't007', 't008', 't011', 't012', 't014', 't017'):
        if not _BOLD: _bold()
        ends = {rows[0][1], rows[-1][1]}
        rows = [(r[0], r[1], 1 if (r[1] in ends or r[1].split(',')[0] in MAJOR or r[1] in ('Troy, N.Y.', 'Berlin, N.H.') or r[1] in _BOLD) else 0, r[3]) for r in rows]
    for r in rows:
        if not names or names[-1][1] != r[1]: names.append(list(r))
    out = {n[1]: {} for n in names}
    lines = list(M.HEAD)
    for col, num, days, mer, kind, name, note, cells in M.T:
        toks = cells.split(); assert len(toks) == len(rows), (path, col, len(toks), len(rows))
        cur, last, stops = mer, None, []
        for r, tk in zip(rows, toks):
            if tk in ('-', ''): continue
            sign = ''.join(ch for ch in tk if ch.isalpha()); t = tk[len(sign):]
            m = mins(t)
            if last is not None and m < last: cur = 'p' if cur == 'a' else 'a'
            last = m; stops.append([r[1], sign + t + cur])
        g = []
        for st, v in stops:
            if g and g[-1][0] == st: g[-1][1].append(v)
            else: g.append([st, [v]])
        for i, (st, vs) in enumerate(g):
            if i == 0: out[st][col] = 'lv ' + vs[-1]
            elif i == len(g) - 1: out[st][col] = 'ar ' + vs[0]
            else: out[st][col] = vs[0] if len(vs) == 1 else f'ar {vs[0]} / lv {vs[1]}'
        a = ' '.join(f'{k}="{v}"' for k, v in (('name', name), ('note', note)) if v)
        lines.append(f'#train col={col} num={num} dir={M.DIR} days="{days}" kind={kind} {a}'.rstrip())
    cols = [t[0] for t in M.T]
    lines.append(','.join(['mile', 'station', 'principal', 'prov', 'tz'] + cols))
    for n in names:
        lines.append(','.join([str(n[0]), '"' + n[1] + '"', str(n[2]), n[3], 'E'] + [out[n[1]].get(c, '') for c in cols]))
    fn = os.path.join(HERE, 'timetables_bm', 'bm_' + os.path.basename(path)[:-3] + '.csv')
    open(fn, 'w').write('\n'.join(lines) + '\n'); return fn
if __name__ == '__main__':
    for p in sorted(glob.glob(os.path.join(HERE, 'timetables_bm', 't*.py')) + glob.glob(os.path.join(HERE, 'timetables_bm', 'n*.py'))): print(gen(p))
