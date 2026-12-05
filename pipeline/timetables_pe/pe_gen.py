"""Pacific Electric timetables, generated (Brendan, 1 Dec 2026: "transcribe, simulate"). Source: the Official Guide's Pacific Electric page (Los Angeles stations; times in
California Daylight Saving time), which prints only the leaving times from Los Angeles, often as "and every 20 minutes until ...". Rail lines only (motor coach lines left
out; the Newport line's two rail trains, marked R). Transcribed below as printed; everything else is ESTIMATED (Claude):
- "every N minutes until X": every N minutes from the time before, up to X; "frequent service" taken as every 15 minutes (Sundays 20); "approximate 15-20 minute"
  as every 20.
- running times per line (RUN, minutes to the far end), the times at the stations between by distance along the track;
- the returns: each train leaves the far end 10 minutes after it arrives and runs back in the same time (the page prints no returns for these lines);
- the Union Station lines ("time passing" Union Station) start at the Main Street Station 8 minutes earlier;
- a time after midnight at the end of a list runs on the next morning (its days moved on a day).
- Pasadena - Oak Knoll Line (Version 335): on Brendan's Oak Knoll trace (4 Dec 2026), by Huntington Drive; its printed times repeat many of the Pasadena Short Line's (entered
  as printed); running time 42 minutes (the Short Line's speed, Claude). Venice Short Line: Culver City (the KMZ's Culver City Depot, on its track) and Palms (Claude's
  point on its track) added in Version 336. Catalina boat train: Los Angeles - Wilmington 8.50 a.m. daily, no return drawn.
Run: python3 timetables_pe/pe_gen.py (writes timetables_pe/pe_*.csv; the miles from the track graph of pe_lines.py)."""
import math, os, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, HERE)
import pe_lines, ab_lines
MS, SUB = 'Los Angeles (Main Street Station)', 'Los Angeles (Subway Terminal)'
WK, SAT, SUN, MS6 = '1111100', '0000010', '0000001', '1111110'
MASK = {'c': MS6, 'a': WK, 'k': SAT, '*': '1111111', 'S': SUN}
# key: (title, stations, run minutes, start offset (Union Station lines), [(base mask, list), ...])
L = {
 'em': ('El Monte - Baldwin Park Line', [MS, 'Wilmar', 'El Monte', 'Baldwin Park'], 45, 8, [
   (MS6, '5.39a 6.14a 6.44a 7.04a 7.42a 8.04a 8.44a E30 2.14p 2.47p 3.17p 3.47p 4.07p 4.27p 4.47p 5.02p 5.17p 5.32p 5.45p 6.05p 6.25p 6.49p 7.19p 8.19p 9.19p 10.19p 11.19p 12.24x'),
   (SUN, '6.14a 7.09a 8.09a 9.19a 10.04a E40 6.44p 7.19p 8.19p 9.19p 10.19p 11.19p 12.24x')]),
 'mg': ('Monrovia - Glendora Line', [MS, 'San Marino', 'Arcadia', 'Monrovia', 'Duarte', 'Azusa', 'Glendora'], 70, 8, [
   (MS6, '4.58a 6.30a 6.51a 7.44a 8.44a 9.54a 10.54a 11.54a 12.54p 1.54p 2.42p 3.42p 4.12p 4.46p 5.16p 5.47p 6.47p 7.27p 8.07p 8.57p 9.37p 10.17p 11.27p 12.37x'),
   (SUN, '5.54a E60 6.54p 7.27p 8.07p 8.57p 9.37p 10.17p 11.27p 12.37x')]),
 'ps': ('Pasadena Short Line', [MS, 'South Pasadena', 'Pasadena'], 35, 8, [
   (MS6, 'c5.49a a6.19a k6.29a a6.49a k6.59a a7.10a c7.30a a7.45a k7.50a a8.07a k8.10a c8.29a c8.47a c9.08a E20 c2.29p c2.47p c3.08p c3.29p c3.49p c4.09p c4.26p c4.42p c4.52p c5.02p c5.12p c5.22p c5.36p c5.49p c6.09p c6.31p c6.49p c7.07p c7.27p c7.57p c8.26p c9.01p c9.41p c10.21p c11.01p c11.36p c11.41p c12.26x c1.10x c2.10x c3.10x'),
   (SUN, '6.05a 6.41a 7.22a 7.57a E30 7.57p 8.26p 9.01p 9.41p 10.21p 11.01p 11.36p 11.41p 12.26x 1.10x 2.10x 3.10x')]),
 'ok': ('Pasadena - Oak Knoll Line', [MS, 'Pasadena'], 42, 8, [
   (MS6, 'c5.49a c6.19a c6.49a c7.10a c7.30a k7.50a a7.54a k8.10a a8.16a c8.29a c8.47a c9.09a E20 c2.29p c2.47p c3.08p c3.29p c3.49p c4.09p c4.26p c4.42p c4.52p c5.02p c5.12p c5.22p c5.36p c5.49p c6.09p c6.31p c6.49p c7.12p c7.42p c8.11p c8.41p c9.21p c10.01p c10.41p c11.21p c12.01x c12.50x'),
   (SUN, '6.21a 7.01a 7.41a 8.12a E30 8.11p 8.41p 9.21p 10.01p 10.41p 11.21p 12.01x 12.50x')]),
 'sm': ('Sierra Madre Line', [MS, 'San Marino', 'Sierra Madre'], 50, 8, [
   (MS6, '4.58a 5.40a 6.30a 7.19a 8.14a 9.14a 10.24a E60 2.24p 3.12p 3.57p a4.12p 4.32p a4.57p 5.07p 5.27p 5.47p 6.17p 7.27p 8.57p 10.17p 11.27p 12.37x'),
   (SUN, '5.54a 6.54a 7.54a 9.24a E60 6.24p 7.27p 8.57p 10.17p 11.27p 12.37x')]),
 'gb': ('Glendale - Burbank Line', [SUB, 'Glendale', 'Burbank'], 35, 0, [
   (MS6, 'c3.44a c4.24a c4.54a c5.19a c5.44a c5.58a c6.16a c6.53a c7.13a E20 c7.19p c7.49p E25 c12.44x 1.29x 2.14x'),
   (SUN, '3.44a 5.14a 5.44a 6.14a 6.44a 7.14a 7.44a 8.17a 8.57a E20 7.14p E30 2.14x')]),
 'gbg': ('Glendale - Burbank Line (Glendale only)', [SUB, 'Glendale'], 22, 0, [
   (MS6, 'c6.39a c7.06a c7.23a c7.45a c8.07a E10 c5.39p c5.58p E20 c11.39p'),
   (SUN, '8.37a E20 11.37p')]),
 'hb': ('Hollywood - Beverly Hills Line', [SUB, 'Hollywood', 'West Hollywood', 'Beverly Hills'], 40, 0, [
   (MS6, 'c5.30a c5.45a c6.00a c6.15a c6.21a E15 c11.04p c11.28p c11.48p 12.12x 12.46x 1.16x'),
   (SUN, '5.25a 5.55a 6.25a 6.55a 7.25a 7.55a 8.24a 8.45a 9.05a 9.25a 9.45a 10.05a E20 11.06p 11.28p 11.50p 12.12x 12.42x 1.16x')]),
 'sf': ('San Fernando Valley Line', [SUB, 'Hollywood', 'Universal City', 'North Hollywood', 'Van Nuys'], 55, 0, [
   (MS6, '4.17a 5.10a 5.32a 6.02a 6.30a 7.02a 7.21a E20 1.41p 2.21p 2.41p 3.13p 3.39p 4.07p 4.37p 4.52p 5.07p 5.22p 5.37p 5.52p 6.08p 6.23p 7.01p 7.41p 8.21p 9.01p 9.41p 10.21p 11.03p 11.30p 12.16x 12.46x 1.21x'),
   (SUN, '4.17a 5.59a 7.01a 7.58a 9.02a E20 7.42p 8.21p 9.01p 9.41p 10.21p 11.03p 11.30p 12.16x 12.46x 1.21x')]),
 'vs': ('Venice Short Line', [SUB, 'Culver City', 'Palms', 'Venice', 'Ocean Park', 'Santa Monica'], 45, 0, [
   (MS6, 'c5.58a c6.19a c6.39a c6.58a c7.19a c7.34a c7.54a c8.14a c8.34a E20 c11.00p c11.30p 12.01x 12.30x 1.09x 2.14x'),
   (SUN, '6.00a E30 9.00a 9.20a E20 10.00p 10.30p 11.00p 11.29p 11.59p 12.29x 1.09x 2.14x')]),
 'lb': ('Long Beach Line', [MS, 'Watts', 'Compton', 'Long Beach'], 50, 0, [
   (MS6, '4.05a 5.05a 5.35a 6.05a 6.25a 6.45a 7.05a 7.23a E20 7.03p 7.30p E30 12.30x 1.15x 2.15x 3.15x'),
   (SUN, '4.05a 5.05a 5.45a 6.25a 7.05a 7.45a 8.15a 8.45a 9.13a E20 7.03p 7.30p E20 9.30p E30 12.30x 1.15x 2.15x 3.15x')]),
 'sp': ('San Pedro Line', [MS, 'Watts', 'Compton', 'Watson', 'Wilmington', 'San Pedro'], 60, 0, [
   (MS6, '5.17a 5.47a 6.17a 6.47a 6.53a 7.09a 7.29a 7.49a 8.09a 8.33a E20 2.53p 3.25p E20 6.25p 6.55p 7.25p 8.05p 8.45p 9.25p 10.05p E40 12.05x 1.05x'),
   (SUN, '5.25a 6.05a 6.45a 7.25a 8.00a 8.30a 8.58a 9.28a 9.53a E20 7.13p 7.45p 8.15p 8.45p 9.25p E40 12.05x 1.05x')]),
 'sa': ('Santa Ana Line', [MS, 'Watts', 'Clearwater', 'Bellflower', 'Artesia', 'Stanton', 'Garden Grove', 'Santa Ana'], 80, 0, [
   ('1111111', '3.21a 5.21a 6.21a 7.24a 7.54a 8.24a 8.54a 9.24a 10.24a 11.24a 12.24p 1.24p 2.24p 2.54p 3.24p 3.54p a4.19p a4.24p 4.54p a5.19p c5.24p 5.54p 6.24p 7.28p 8.43p 9.58p 11.18p 12.28x')]),
 'nb': ('Newport - Balboa Line (rail trains)', [MS, 'Watts', 'Long Beach', 'Belmont Shore', 'Seal Beach', 'Sunset Beach', 'Huntington Beach', 'Newport Beach', 'Balboa'], 100, 0, [
   (WK, 'k12.29p a5.02p')]),
}
CATALINA = ('Catalina boat train', [MS, 'Watts', 'Compton', 'Watson', 'Wilmington'], 52)
def t(tok):
    h, m = tok[:-1].split('.'); h, m = int(h), int(m); s = tok[-1]
    if s == 'a': return (0 if h == 12 else h) * 60 + m
    if s == 'p': return (12 if h == 12 else h + 12) * 60 + m
    return 24 * 60 + (0 if h == 12 else h) * 60 + m          # x: after midnight
def expand(base, text):
    out = []; toks = text.split(); i = 0
    while i < len(toks):
        tok = toks[i]
        if tok.startswith('E'):
            n = int(tok[1:]); nxt = toks[i + 1]; m = MASK.get(nxt[0], base) if nxt[0] in MASK else base
            end = t(nxt.lstrip('caksS*')); cur, mk = out[-1]
            while cur + n <= end - 3: cur += n; out.append((cur, mk))
            i += 1; continue
        mk = MASK[tok[0]] if tok[0] in MASK else base; tm = t(tok.lstrip('caksS*'))
        out.append((tm, mk)); i += 1                              # a time after midnight keeps its evening's days here; moved on a day in write()
    return out
VIA = {'ok': {1: 'Oak Knoll junction'}}                         # line -> {station index: a point passed on the way to it}
def miles(stations, via=None):
    out = [0.0]; prev = None
    sn = lambda s: ab_lines.snap('sk:pe', ab_lines._xy([pe_lines.point(s)[0]])[0], pe_lines.point(s)[1])[0]
    for i, s in enumerate(stations):
        n = sn(s)
        if prev is not None:
            legs = [(prev, sn(via[i])), (sn(via[i]), n)] if via and i in via else [(prev, n)]
            dm = 0.0
            for a_, b_ in legs: pa = ab_lines.path('sk:pe', a_, b_, 1e7); dm += sum(math.dist(a, b) for a, b in zip(pa, pa[1:]))
            out.append(out[-1] + dm / 1609.34)
        prev = n
    return out
def clock(m):
    m %= 24 * 60; h, mm = divmod(m, 60); s = 'a' if h < 12 else 'p'; h = h % 12 or 12
    return f'{h}.{mm:02d}{s}'
DN = ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun']
def days(mask): return 'daily' if mask == '1111111' else ','.join(d for d, b in zip(DN, mask) if b == '1')
def write(key, title, stations, run, off, deps, ret=True, extra=None):
    mi = miles(stations, VIA.get(key)); tot = mi[-1]; cols = {}
    def add(times, d, mask):
        k = (d, tuple(times)); cols[k] = ''.join('1' if a == '1' or b == '1' else '0' for a, b in zip(cols.get(k, '0000000'), mask))
    nxt = lambda m, k: m if k <= 0 else nxt(m[-1] + m[:-1], k - 1)       # days moved on k days
    for tm, mask in deps:
        st = tm - off; out = [st + round(run * x / tot) for x in mi]; d0 = st // 1440
        add([x - 1440 * d0 for x in out], 'down', nxt(mask, d0))
        if ret:
            back = out[-1] + 10; d1 = back // 1440
            add([back - 1440 * d1 + round(run * (tot - x) / tot) for x in mi], 'up', nxt(mask, d1))
    for e in extra or []: add(*e)
    ks = sorted(cols, key=lambda k: (k[0] != 'down', min(k[1]) % 1440 if k[0] == 'down' else k[1][-1] % 1440))
    fn = os.path.join(HERE, 'timetables_pe', f'pe_{key}.csv')
    with open(fn, 'w') as fh:
        fh.write(f'# Pacific Electric, {title}: GENERATED by pe_gen.py from the Official Guide page (Los Angeles departures, Daylight Saving time); see pe_gen.py for what is estimated.\n')
        for j, (d, times) in enumerate(ks):
            first = times[0] if d == 'down' else times[-1]
            ap = lambda m: clock(m)[:-1] + (' a.m.' if clock(m)[-1] == 'a' else ' p.m.')
            note = ((f'Pacific Electric {title}: Main Street Station {ap(first)} (estimated), passing Union Station {ap(first + off)} (printed); ' if off else
                     f'Pacific Electric {title}: from Los Angeles {ap(first)} (printed); ')
                    if d == 'down' else 'Pacific Electric ' + title + ': return trip, ESTIMATED (none printed). ') + 'Running times estimated.'
            fh.write(f'#train col=T{j} num="" dir={d} days="{days(cols[(d, times)])}" kind=passenger from="{stations[0] if d == "down" else stations[-1]}" to="{stations[-1] if d == "down" else stations[0]}" note="{note}"\n')
        fh.write('mile,station,principal,' + ','.join(f'T{j}' for j in range(len(ks))) + '\n')
        for i, s in enumerate(stations):
            row = []
            for d, times in ks:
                if times[i] is None: row.append(''); continue
                tm = clock(times[i]); edge = (i == 0 and d == 'down') or (i == len(stations) - 1 and d == 'up'); end = (i == len(stations) - 1 and d == 'down') or (i == 0 and d == 'up')
                row.append(('lv ' if edge else 'ar ' if end else '') + tm)
            fh.write(f'{mi[i]:.1f},{s},{1 if i in (0, len(stations) - 1) else 0},' + ','.join(row) + '\n')
    print(key, f'{tot:.1f} mi', len(ks), 'columns')
if __name__ == '__main__':
    for key, (title, st, run, off, lists) in L.items():
        deps = [d for base, text in lists for d in expand(base, text)]
        write(key, title, st, run, off, deps)
    title, st, run = CATALINA
    write('cat', title, st, run, 0, [(t('8.50a'), '1111111')], ret=False)
