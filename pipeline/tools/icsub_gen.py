"""IC electric suburban service: turn the page transcriptions (timetables_icsub/sb_pNN.py, nb_pNN.py; IC Electric Suburban Schedules No. 379, in effect September 26, 1948,
photographs courtesy of eBay user Eriewestend; private repo scans/ic_suburban_1948_09/) into three ab_table files (timetables_ic/ic_s01main.csv Randolph St. - Richton,
ic_s02sc.csv Randolph St. - South Chicago, ic_s03bi.csv Randolph St. - Kensington - Blue Island), and the station points (traces/ic/icsub_points.json: the Chicago street grid
(800 numbers to the mile from State and Madison) snapped to the IC track; suburban towns from the U.S. Cities file, snapped).
Each transcribed train: (num, days, sign, start meridiem, type, blocks A Randolph - 47th, B 53rd - 67th, C 72nd - 115th, D 130th - Richton, E South Chicago branch,
F Blue Island branch from 115th); '-' blank. A train with both D and F divides at Kensington: the Blue Island part is entered as an unnumbered section.
Usage: python3 tools/icsub_gen.py"""
import glob, json, math, os, re, sys
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CHI = lambda s: f'Chicago ({s}), Ill.'
A = [CHI('Randolph Street'), CHI('Van Buren Street'), CHI('Central Station'), CHI('18th Street'), CHI('23rd Street'), CHI('27th Street'), CHI('31st Street'), CHI('35th Street'),
     CHI('39th Street, Oakland'), CHI('43rd Street'), CHI('47th Street')]
B = [CHI('53rd Street, Hyde Park'), CHI('55th-56th-57th Streets'), CHI('59th Street, University of Chicago'), CHI('63rd Street'), CHI('67th Street')]
C = [CHI('72nd Street'), CHI('75th Street, Grand Crossing'), CHI('79th Street, Chatham'), CHI('82nd Street, Avalon Park'), CHI('87th Street, Woodruff'), CHI('91st Street, Chesterfield'),
     CHI('95th Street, Burnside'), CHI('103rd Street, Rosemoor'), CHI('107th Street'), CHI('111th Street, Pullman'), 'Kensington, Ill.']
D = [CHI('130th Street, Wildwood'), CHI('137th Street, Riverdale'), 'Ivanhoe, Ill.', CHI('147th Street, Sibley Boulevard'), 'Harvey, Ill.', 'Hazel Crest, Ill.', 'Calumet, Ill.', 'Homewood, Ill.',
     'Flossmoor, Ill.', 'Olympia Fields, Ill.', '211th Street (Lincoln Highway), Ill.', 'Matteson, Ill.', 'Richton, Ill.']
E = [CHI('Stony Island Avenue'), CHI('Bryn Mawr'), CHI('South Shore'), CHI('Windsor Park'), CHI('79th Street, Cheltenham'), CHI('83rd Street'), CHI('87th Street, South Chicago'),
     CHI('91st Street, South Chicago')]
F = ['Kensington, Ill.', CHI('State Street-Rose Lawn'), CHI('Stewart Ridge'), CHI('West Pullman'), CHI('Racine Avenue'), CHI('Ashland Avenue'), 'Burr Oak, Ill.', 'Blue Island, Ill.']
# grid positions: (east-west number, west negative; north-south number, south negative) -> snapped to the IC track
LAT0, LON0, MI_LAT, MI_LON = 41.88195, -87.62781, 0.014486, 0.019355
def south_mi(ns):     # Chicago's south-side numbering: 1200 to the first mile (Roosevelt Rd.), 1000 to the second (22nd), 900 to the third (31st), then 800 to the mile
    s = -ns
    if s <= 0: return -(-s) / 800
    if s <= 1200: return s / 1200
    if s <= 2200: return 1 + (s - 1200) / 1000
    if s <= 3100: return 2 + (s - 2200) / 900
    return 3 + (s - 3100) / 800
def LATG(ns): return LAT0 - south_mi(ns) * MI_LAT
def grid(ew, ns): return (LON0 + ew / 800 * MI_LON, LATG(ns))
GRIDNS = {CHI('Randolph Street'): 150, CHI('Van Buren Street'): -400, CHI('Central Station'): -1200, CHI('18th Street'): -1800, CHI('23rd Street'): -2300, CHI('27th Street'): -2700,
          CHI('31st Street'): -3100, CHI('35th Street'): -3500, CHI('39th Street, Oakland'): -3900, CHI('43rd Street'): -4300, CHI('47th Street'): -4700, CHI('53rd Street, Hyde Park'): -5300,
          CHI('55th-56th-57th Streets'): -5600, CHI('59th Street, University of Chicago'): -5900, CHI('63rd Street'): -6300, CHI('67th Street'): -6700, CHI('72nd Street'): -7200,
          CHI('75th Street, Grand Crossing'): -7500, CHI('79th Street, Chatham'): -7900, CHI('82nd Street, Avalon Park'): -8200, CHI('87th Street, Woodruff'): -8700,
          CHI('91st Street, Chesterfield'): -9100, CHI('95th Street, Burnside'): -9500, CHI('103rd Street, Rosemoor'): -10300, CHI('107th Street'): -10700, CHI('111th Street, Pullman'): -11100,
          CHI('130th Street, Wildwood'): -13000, CHI('137th Street, Riverdale'): -13700, 'Ivanhoe, Ill.': -14200, CHI('147th Street, Sibley Boulevard'): -14700, '211th Street (Lincoln Highway), Ill.': -21100,
          'Hazel Crest, Ill.': -17000, 'Calumet, Ill.': -17800, 'Homewood, Ill.': -18300, 'Flossmoor, Ill.': -19700, 'Olympia Fields, Ill.': -20300, 'Matteson, Ill.': -21600, 'Richton, Ill.': -22600,
          CHI('Windsor Park'): -7500, CHI('79th Street, Cheltenham'): -7900, CHI('83rd Street'): -8300, CHI('87th Street, South Chicago'): -8700, CHI('91st Street, South Chicago'): -9100}
GRIDEW = {CHI('Stony Island Avenue'): (1600, -7100), CHI('Bryn Mawr'): (2000, -7100), CHI('South Shore'): (2400, -7100), CHI('State Street-Rose Lawn'): (0, -11900), CHI('Stewart Ridge'): (-400, -12000),
          CHI('West Pullman'): (-800, -12000), CHI('Racine Avenue'): (-1200, -12000), CHI('Ashland Avenue'): (-1600, -12000), 'Burr Oak, Ill.': (-1800, -12700)}   # Burr Oak: Claude's estimate between Ashland Ave. and the Blue Island end of the branch
TRACK = {'main': ('Illinois Central', 'Centralia to Chicago', 'Illinois Central RR'), 'sc': ('Stony Island to South Chicago',), 'bi': ('Blue Island Branch',)}
def points():
    sys.path.insert(0, HERE)
    from up_lines import _us
    feats = json.load(open(os.path.join(HERE, 'traces', 'ic', 'ic.geojson')))['features']
    segs = {k: [f['geometry']['coordinates'] for f in feats if f['properties']['name'] in v] for k, v in TRACK.items()}
    def snap_lat(lat, lon_hint, which):            # the point on the branch's track at that latitude nearest the hint
        best = None
        for c in segs[which]:
            for p, q in zip(c, c[1:]):
                if (p[1] - lat) * (q[1] - lat) <= 0 and p[1] != q[1]:
                    t = (lat - p[1]) / (q[1] - p[1]); x = p[0] + t * (q[0] - p[0])
                    if lon_hint is None or best is None or abs(x - lon_hint) < abs(best[0] - lon_hint): best = (x, lat) if (lon_hint is None or abs(x - lon_hint) < 0.03) else best
        return best
    def snap_lon(lon, lat_hint, which):
        best = None
        for c in segs[which]:
            for p, q in zip(c, c[1:]):
                if (p[0] - lon) * (q[0] - lon) <= 0 and p[0] != q[0]:
                    t = (lon - p[0]) / (q[0] - p[0]); y = p[1] + t * (q[1] - p[1])
                    if best is None or abs(y - lat_hint) < abs(best[1] - lat_hint): best = (lon, y)
        return best
    def snap_pt(p, which):
        return min((q for c in segs[which] for q in c), key=lambda q: ((q[0] - p[0]) * 0.745) ** 2 + (q[1] - p[1]) ** 2)
    P = {}
    for n, ns in GRIDNS.items():
        which = 'sc' if n in E else 'main'
        lon_hint = None if which == 'main' and ns >= -6700 else (-87.55 if which == 'sc' else (-87.60 if ns > -13000 else None))
        p = snap_lat(LATG(ns), lon_hint, which)
        if p is None: p = snap_pt(grid(-500, ns), which)
        P[n] = p
    for n, (ew, ns) in GRIDEW.items():
        which = 'sc' if n in E else 'bi'; P[n] = snap_lon(LON0 + ew / 800 * MI_LON, LATG(ns), which) or snap_pt(grid(ew, ns), which)
    P['Blue Island, Ill.'] = segs['bi'][0][0]                      # the Blue Island end of the branch trace
    P['Kensington, Ill.'] = (-87.612394, 41.683606); P['Harvey, Ill.'] = (-87.646192, 41.603685)   # the stations already on the map (Michigan Central / IC)
    P[CHI('91st Street, South Chicago')] = segs['sc'][0][-1]       # the South Chicago end of the branch trace
    return {k: [round(v[0], 6), round(v[1], 6)] if v else None for k, v in P.items()}
def km(a, b): return math.hypot((a[0] - b[0]) * 0.745, a[1] - b[1]) * 111.2
DAYS = {'daily': 'daily', 'ex Sun': 'ex Sun', 'Sun': 'Sun', 'Sat': 'Sat', 'exSS': 'Mon,Tue,Wed,Thu,Fri', 'exSat': 'Mon,Tue,Wed,Thu,Fri,Sun'}
def main():
    sys.path.insert(0, os.path.join(HERE, 'tools'))
    P = points(); json.dump(P, open(os.path.join(HERE, 'traces', 'ic', 'icsub_points.json'), 'w'), indent=0)
    miss = [k for k, v in P.items() if not v]
    T = []
    for fn in sorted(glob.glob(os.path.join(HERE, 'timetables_icsub', '*_p*.py'))):
        g = {}; exec(open(fn).read(), g); dirn = 'down' if os.path.basename(fn).startswith('sb') else 'up'
        for t in g['T']: T.append((dirn, os.path.basename(fn)[:-3]) + tuple(t))
    lines = {'main': A + B + C + D, 'sc': A + B + E, 'bi': A + B + C + F[1:]}
    trains = {k: [] for k in lines}
    for dirn, page, num, days, sign, mer, typ, *blocks in T:
        if dirn == 'up':      # northbound pages print the blocks from the outer end inward (F, E, D, C, B, A), each from its outer station: put them in southbound order
            f, e, d, c, b, a = [' '.join(x.split()[::-1]) if x else '' for x in blocks]
        else: a, b, c, d, e, f = blocks
        for nm, toks, n in (('A', a, 11), ('B', b, 5), ('C', c, 11), ('D', d, 13), ('E', e, 8), ('F', f, 8)):
            if toks and len(toks.split()) != n: raise SystemExit(f'{page} No. {num}: block {nm} has {len(toks.split())} entries, not {n}')
        blk = lambda s, n: s.split() if s else ['-'] * n
        ab = list(zip(A, blk(a, 11))) + list(zip(B, blk(b, 5)))
        def mk(line, stops, n, note_extra=''):
            stops = [(s_, t) for s_, t in stops if t != '-']
            if dirn == 'up': stops = stops[::-1]
            note = ' '.join(x for x in [typ + '.' if typ else '', 'Sign A: also stops on signal daily at unscheduled stations between Roosevelt Rd. and 53rd St.' if sign == 'A' else
                                         'Sign B: also stops on signal Sundays at unscheduled stations between Roosevelt Rd. and 53rd St.' if sign == 'B' else '', note_extra,
                                         f'IC Electric Suburban Schedules No. 379 (Sept. 26, 1948), page {int(page[4:])}.'] if x)
            col = f'{page[:1]}{num}' + ('b' if note_extra else '')
            while any(t_['col'] == col for t_ in trains[line]): col += {'Sun': 's', 'Sat': 'a'}.get(days, 'x')   # the same number on other days
            trains[line].append(dict(col=col, num=n, dir=dirn, days=DAYS[days], start=mer, stops=stops, note=note))
        if e: mk('sc', ab + list(zip(E, e.split())), num)
        elif f and not d:
            cc = blk(c, 11); ft = f.split()
            if ft[0] != cc[-1]: cc = cc[:-1] + [(cc[-1] + '/' + ft[0]) if dirn == 'down' else (ft[0] + '/' + cc[-1])]   # waits at Kensington
            mk('bi', ab + list(zip(C, cc)) + list(zip(F[1:], ft[1:])), num)
        else: mk('main', ab + list(zip(C, blk(c, 11))) + list(zip(D, blk(d, 13))), num)
        if f and d:
            ft = f.split(); mk('bi', [('Kensington, Ill.', ft[0])] + list(zip(F[1:], ft[1:])), '', f'Blue Island section of No. {num}, dividing at Kensington.')
    return P, miss, lines, trains
def tag(tokens, mer):
    out, prev = [], None
    for tok in tokens:
        parts = []
        for piece in tok.split('/'):
            m = re.match(r'^([a-z]?)(\d+)\.(\d+)$', piece); assert m, tok
            v = int(m.group(2)) % 12 * 60 + int(m.group(3))
            if prev is not None and v < prev: mer = 'p' if mer == 'a' else 'a'
            prev = v; parts.append(f"{m.group(1)}{m.group(2)}.{m.group(3)}{mer}")
        out.append(parts[0] if len(parts) == 1 else f'ar {parts[0]} / lv {parts[1]}')
    return out
FILES = {'main': ('ic_s01main', 'Randolph Street - Kensington - Harvey - Matteson - Richton'), 'sc': ('ic_s02sc', 'Randolph Street - 67th Street - South Chicago'),
         'bi': ('ic_s03bi', 'Randolph Street - Kensington - Blue Island')}
def write(P, lines, trains):
    for k, st in lines.items():
        mi, d = [0.0], 0.0
        for x, y in zip(st, st[1:]): d += km(P[x], P[y]) / 1.609 if P.get(x) and P.get(y) else 0.5; mi.append(round(d, 1))
        stem, desc = FILES[k]; TR = trains[k]
        out = [f'# Illinois Central electric suburban service, {desc}: IC Electric Suburban Schedules No. 379, in effect September 26, 1948 (photographs courtesy of eBay user',
               '# Eriewestend; Brendan, 18 Dec 2026; private repo scans/ic_suburban_1948_09/), two months after the target week. Generated by tools/icsub_gen.py from timetables_icsub/: edit those.',
               '# Central Standard Time. Miles: straight-line between the station points (the folder prints none). Days: Daily, Ex. Sun., Sun. only, Sat. only, Ex. Sat. & Sun. Holidays ignored',
               '# (Sunday schedules on New Year, Memorial Day, Fourth of July, Labor Day, Thanksgiving, Christmas). f: stops to receive or discharge passengers. Electric multiple units.']
        for t in TR: out.append(f'#train col={t["col"]} num={t["num"]} dir={t["dir"]} days="{t["days"]}" kind=motor note="{t["note"]}"')
        out.append('mile,station,principal,prov,tz,' + ','.join(t['col'] for t in TR))
        cells = {t['col']: [''] * len(st) for t in TR}; idx = {s: i for i, s in enumerate(st)}
        for t in TR:
            tt = tag([x for _, x in t['stops']], t['start'])
            for j, ((s, _), x) in enumerate(zip(t['stops'], tt)):
                cells[t['col']][idx[s]] = x if x.startswith('ar ') else ('lv ' if j == 0 else 'ar ' if j == len(tt) - 1 else '') + x
        PR = {'Chicago (Randolph Street), Ill.', 'Chicago (Central Station), Ill.', 'Chicago (53rd Street, Hyde Park), Ill.', 'Chicago (63rd Street), Ill.', 'Chicago (67th Street), Ill.', 'Kensington, Ill.',
              'Harvey, Ill.', 'Homewood, Ill.', 'Matteson, Ill.', 'Richton, Ill.', 'Chicago (91st Street, South Chicago), Ill.', 'Blue Island, Ill.'}
        for i, s in enumerate(st): out.append(f'{mi[i]},"{s}",{int(s in PR)},IL,C,' + ','.join(cells[t["col"]][i] for t in TR))
        open(os.path.join(HERE, 'timetables_ic', stem + '.csv'), 'w').write('\n'.join(out) + '\n')
if __name__ == '__main__':
    P, miss, lines, trains = main()
    print('no point:', miss); print({k: len(v) for k, v in trains.items()}); write(P, lines, trains)
