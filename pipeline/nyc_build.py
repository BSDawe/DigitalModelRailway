"""New York Central system in the United States (the NYC build-out, Brendan, 11 Dec 2026): the Official Guide, April 25, 1948 tables of the NYC and its subsidiaries
(Big Four, Michigan Central, Boston & Albany, Peoria & Eastern, Pittsburgh & Lake Erie), transcribed in full in on_nycfull_*.csv, on_pe_*.csv, on_ple_*.csv (issues for
Brendan in NYC_CHECK.md). Machinery: ab_lines.py with the track and places of nyc_lines.py. One line per table (or table half); the main lines first, so the branches find their
junction stations on the map; a file whose end stations are not placed yet is tried again after the others.
Not built here (already on the map, on_build.py): the Michigan Central Chicago - Detroit - Ontario - Buffalo trains and the through trains to New York (Tables 6 / 11;
in Tables 7 / 9 the trains 8, 17, 35, 39, 40, 44, 47, 48, 50, 51 are those: left out), Table 53 (Buffalo - Niagara Falls), the Adirondack Division and its Lake Placid
connections (on_nyc_t018 / t019; Table 60 waits for Brendan: its shuttles and the connections drawn in V211 differ), Table 65's No. 11 (the same as on_nyc_t018's).
Table 36: not built (it held only the Detroit & Mackinac Nos. 1 / 12, now built from the D&M's own table in shortlines_build; the NYC 337 / 338 are Table 42's; 14 Dec 2026).
Table 45 is built Ashtabula - Youngstown only (Brendan: Pittsburgh is a connection, the P&LE's trains; Buffalo - Ashtabula is Tables 5 / 10).
Tables 79 / 80: the trains from Weehawken; the Cortlandt St. and West 42d St. rows are the connecting ferries (nyc_ferry_build.py, boats; Brendan 11 Dec 2026).
Times as printed (Eastern standard or Central time, by the table's tz column), shown on the Pacific clock."""
import glob, os, re, sys
import nyc_lines, ab_table, ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Shown in Pacific time: three hours earlier than the Eastern standard time printed, two hours earlier than Central time.'
SRC = 'Official Guide, April 25, 1948'
THROUGH = {'8', '17', '35', '39', '40', '44', '47', '48', '50', '51'}       # on the map already (on_mc_t006.csv, through Ontario)
DUPS = {'on_nycfull_t009': {'61', '143', '145'}, 'on_nycfull_t007': {'144', '62'}}   # the Montreal trains' New York - Troy runs, already drawn by the D&H (9, 34, 35, 10) and the Rutland (51) (Brendan, 12 Dec 2026)
SKIPF = {'on_nycfull_t036', 'on_nycfull_t006', 'on_nycfull_t011', 'on_nycfull_t007x', 'on_nycfull_t009x', 'on_nycfull_t060'}
FIRST = ['on_nycfull_t005', 'on_nycfull_t010', 'on_nycfull_t007', 'on_nycfull_t009', 'on_nycfull_t012', 'on_nycfull_t008', 'on_nycfull_t013', 'on_nycfull_t013r',
         'on_nycfull_t015', 'on_nycfull_t015r', 'on_nycfull_t018', 'on_nycfull_t018r', 'on_nycfull_t016', 'on_nycfull_t021', 'on_nycfull_t021r', 'on_nycfull_t014', 'on_nycfull_t014r',
         'on_nycfull_t019', 'on_nycfull_t035', 'on_nycfull_mc042', 'on_nycfull_t080', 'on_nycfull_t080r', 'on_nycfull_t085', 'on_nycfull_t085r', 'on_nycfull_t087', 'on_nycfull_t087r']
NAMES = {'on_nycfull_t005': 'Chicago – Toledo – Cleveland – Buffalo (Lake Shore)', 'on_nycfull_t010': 'Buffalo – Cleveland – Toledo – Chicago (Lake Shore)',
         'on_nycfull_t007': 'Niagara Falls / Buffalo – Albany – New York', 'on_nycfull_t009': 'New York – Albany – Buffalo / Niagara Falls',
         'on_nycfull_t008': 'Albany – Springfield – Boston (Boston & Albany)', 'on_nycfull_t012': 'Boston – Springfield – Albany (Boston & Albany)',
         'on_nycfull_t080': 'Weehawken – West Point – Newburgh – Kingston – Albany (West Shore)', 'on_nycfull_t080r': 'Albany – Kingston – Newburgh – Weehawken (West Shore)'}
OVER = {'on_nycfull_t007': dict(drop=['Troy']), 'on_nycfull_t009': dict(drop=['Troy']),   # Troy: the "u" connecting trains (and the D&H / Rutland Montreal trains, drawn by those lines): the main-line trains do not go there (Brendan, 12 Dec 2026)
        'on_nycfull_t090': dict(a='Sedgwick Ave.', long='Sedgwick Ave. – Yorktown Heights – Brewster (Putnam Division)'),
        'on_nycfull_t058': dict(force=[('Niagara Falls', 'North Tonawanda'), ('Tonawanda', 'Buffalo (Terrace Station)')]),
        'on_nycfull_t045': dict(a='Ashtabula', b='New York Central Sta.', long='Ashtabula – Youngstown (Franklin Division)'),
        'on_nycfull_t079': dict(a='Weehawken'), 'on_nycfull_t080': dict(a='Weehawken'), 'on_nycfull_t080r': dict(a='Weehawken'),
        'on_pe_t024': dict(label='Peoria & Eastern', short='P&E Table 24'),
        'on_ple_t172': dict(label='Pittsburgh & Lake Erie', short='P&LE Table 172'), 'on_ple_t173': dict(label='Pittsburgh & Lake Erie', short='P&LE Table 173'),
        'on_nycfull_mc028': dict(label='New York Central (Michigan Central)', short='NYC Table 28', via=[('Chicago (Central Station)', 'Kalamazoo, Mich.', 141.5)]),   # Brendan: by the main line, not the Air Line 'on_nycfull_mc037': dict(label='New York Central (Michigan Central)', short='NYC Table 37'),
        'on_nycfull_mc042': dict(label='New York Central (Michigan Central)', short='NYC Table 42')}
ZONE = {'on_nycfull_t085': 'Harmon', 'on_nycfull_t085r': 'Harmon', 'on_nycfull_t007': 'Harmon', 'on_nycfull_t009': 'Harmon',
        'on_nycfull_t087': 'White Plains', 'on_nycfull_t087r': 'White Plains', 'on_nycfull_t089': 'White Plains (North Sta.)', 'on_nycfull_t089r': 'White Plains (North Sta.)'}
def emu_cols(stem, tab):
    """trains that run only inside the 1948 electric zone (Grand Central - Harmon, Grand Central - North White Plains): electric multiple-unit trains (Brendan, 12 Dec 2026)"""
    if stem not in ZONE: return {}
    names = [r['station'] for r in tab['rows']]
    g = next(i for i, n in enumerate(names) if 'Grand Central' in n); e = names.index(ZONE[stem])
    zone = set(names[min(g, e):max(g, e) + 1]); out = {}
    for t in tab['trains']:
        st = [r['station'] for r in tab['rows'] if ab_table.cell(r.get(t['col'], ''))]
        if st and all(n in zone for n in st) and (stem, t['col']) not in BEYOND: out[t['col']] = t
    return out
_load = ab_table.load
def _load_emu(fn):
    tab = _load(fn); stem = os.path.basename(fn)[:-4]
    for c, t in emu_cols(stem, tab).items():
        t['kind'] = 'motor'
        t['note'] = ((t.get('note') or '') + ' Runs only inside the electric zone: an electric multiple-unit train, drawn as a motor train (Brendan, 12 Dec 2026).').strip()
    return tab
# the same train printed in several tables over the same stretch (Brendan, 12 Dec 2026: three No. 12s and two No. 212s out of St. Louis): drawn once, from the table that times it
# at the most stations there; the other tables keep only the station where the train goes on beyond the stretch (the join), or lose the train if it does not
NOTRUN = {('on_nycfull_t091', 'NoPas'), ('on_nycfull_t080', 'No443'),      # run only on dates outside the map's week (May 28, July 2, Sept. 3)
          ('on_nycfull_t010', 'AddCle425')}                                 # Table 10's footnote for No. 627 (Table 40)
DEDUP = {}
BEYOND = set()     # zone-only printings of a train that another table carries on beyond the zone (No. 362 Brewster - New York in Tables 87 and 89): not EMUs
def _plan():
    import collections
    tabs = {s: _load(os.path.join(HERE, s + '.csv')) for s in STEMS}
    kk = lambda r: (nyc_lines.canon(re.sub(r'\s*\(.*?\)', '', r['station'])), r.get('prov') or '')
    occ = collections.defaultdict(list)
    for s, tab in tabs.items():
        built = set(cols_of(s, tab))
        for t in tab['trains']:
            if t['col'] not in built: continue
            c = {i: ab_table.cell(r.get(t['col'], '')) for i, r in enumerate(tab['rows'])}
            c = {i: v for i, v in c.items() if v}
            if len(c) >= 2: occ[t['num']].append((s, t['col'], [(i, kk(tab['rows'][i]), v) for i, v in c.items()]))
    close = lambda u, w: min(min(abs(a - b) % 86400, 86400 - abs(a - b) % 86400) for a in u[:2] for b in w[:2]) <= 600
    for num, L in occ.items():
        for x in range(len(L)):
            for y in range(len(L)):
                if x == y or L[x][0] == L[y][0]: continue
                (sa, ca, A), (sb, cb, B) = L[x], L[y]
                # row by row: the bracket is dropped from the place, so New York (Grand Central) and New York (125th Street) share a key (the two No. 362s, Brendan 12 Dec 2026)
                ia = sorted(i for i, k, v in A if any(k == k2 and close(v, v2) for _, k2, v2 in B))
                ib = sorted(i for i, k, v in B if any(k == k2 and close(v, v2) for _, k2, v2 in A))
                if len({k for i, k, v in A if i in ia}) < 2 or len(ib) < 2: continue
                if (sb, cb) not in emu_cols(sb, tabs[sb]): BEYOND.add((sa, ca))
                na = sum(ia[0] <= i <= ia[-1] for i, _, _ in A); nb = sum(ib[0] <= i <= ib[-1] for i, _, _ in B)
                if (nb, sb) < (na, sa): continue            # B is the fuller timing (ties: the later file keeps): drop the stretch from A
                lo, hi = ia[0], ia[-1]
                before = any(i < lo for i, _, _ in A); after = any(i > hi for i, _, _ in A)
                keep = ({lo} if before else set()) | ({hi} if after else set())
                DEDUP.setdefault((sa, ca), set()).update(i for i, _, _ in A if lo <= i <= hi and i not in keep)
def _load_dd(fn):
    tab = _load_emu(fn); stem = os.path.basename(fn)[:-4]
    for (s, c), rows in DEDUP.items():
        if s == stem:
            for i in rows: tab['rows'][i][c] = ''
    return tab
ab_table.load = _load_dd
def cols_of(stem, tab):
    out = []
    for t in tab['trains']:
        if t.get('skip'): continue
        if stem in ('on_nycfull_t007', 'on_nycfull_t009') and t['num'] in THROUGH: continue
        if t['num'] in DUPS.get(stem, ()): continue
        if (stem, t['col']) in NOTRUN: continue
        if stem == 'on_nycfull_t036' and t['num'] not in ('1', '12'): continue
        out.append(t['col'])
    return out
CLE = 'Cleveland (Union Terminal)'
def nonstop_cols(stem, tab):
    """columns of trains that pass Cleveland Union Terminal without a stop (times on both sides, none there): the lakefront trains (Brendan, 13 Dec 2026)"""
    R = tab['rows']; ci = [i for i, r in enumerate(R) if r['station'] == CLE]
    if not ci: return []
    ci = ci[0]; out = []
    for c in cols_of(stem, tab):
        has = lambda i: any(x is not None for x in (ab_table.cell(R[i].get(c, '')) or ()))
        if not has(ci) and any(has(i) for i in range(ci)) and any(has(i) for i in range(ci + 1, len(R))): out.append(c)
    return out
def spec(stem, part=None):
    o = OVER.get(stem, {}); fn = stem + '.csv'; tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    nm = [r['station'] for r in R]
    a = o.get('a') or R[0]['station']; b = o.get('b') or R[-1]['station']
    m = re.match(r'on_(?:nycfull_|pe_|ple_)(?:t|mc)0*(\d+)([a-z]*)', stem)
    short = o.get('short') or ('NYC Table ' + m.group(1) + m.group(2).replace('r', '').replace('a', 'a'))
    names = {t['col']: t['name'] for t in tab['trains'] if t.get('name')}
    for c in emu_cols(stem, tab): names.setdefault(c, '')     # labelled as before (no name); only the motor-train drawing (Brendan, 12 Dec 2026)
    leg = dict(csv=fn, **{k: o[k] for k in ('a', 'b') if o.get(k)})
    rail = 'dm' if stem == 'on_nycfull_t036' else 'nycus'
    if rail == 'dm': leg['a'] = 'Bay City'; a = 'Bay City'
    key = ('dm' if rail == 'dm' else 'nycus') + stem.split('_')[-1]
    ns = nonstop_cols(stem, tab); cols = [c for c in cols_of(stem, tab) if (c in ns) == (part == 'lf')]
    graph, drop, lng = 'sk:nycus', o.get('drop'), None
    if part == 'lf': key, graph, drop = key + 'x', 'sk:nycus_lf', list(o.get('drop') or []) + [CLE]
    sh = lambda s: re.sub(r'\s*\(.*?\)', '', s)
    return dict(key=key, rail=rail, graph=graph, legs=[leg], dirs=['to ' + sh(b), 'to ' + sh(a)], short=short if rail != 'dm' else 'D&M (NYC Table 36)', label=o.get('label') or ('Detroit & Mackinac' if rail == 'dm' else None),
                long=(o.get('long') or NAMES.get(stem) or f'{sh(a)} – {sh(b)}') + (' (through Cleveland without stopping: the lakefront)' if part == 'lf' else ''), src=(f"{short} ({SRC})" if rail != 'dm' else f"Detroit & Mackinac, in NYC Table 36 ({SRC})"),
                cols=cols, shift=-10800, tzrows=True, tznote=TZ, names=names, notes={},
                via=o.get('via', ()), noplace=o.get('noplace', ()), force=o.get('force', ()), drop=drop, ends=True, realends=True, prov={**{r['station']: r.get('prov') or '' for r in R}, **{r['station'].replace('Junc.', 'Junction').replace('So. ', 'South '): r.get('prov') or '' for r in R}})
FILES = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(HERE, 'on_nycfull_*.csv')) + glob.glob(os.path.join(HERE, 'on_pe_t*.csv')) + glob.glob(os.path.join(HERE, 'on_ple_t*.csv')))
STEMS = [s for s in FIRST if s in FILES] + [s for s in FILES if s not in FIRST and s not in SKIPF]
def specs():
    if not DEDUP: _plan()
    out = []
    for s in STEMS:
        out.append(spec(s))
        tab = ab_table.load(os.path.join(HERE, s + '.csv'))
        if nonstop_cols(s, tab): out.append(spec(s, 'lf'))
    return out
def use(s):
    nyc_lines.PROV.clear(); nyc_lines.PROV.update(s['prov']); nyc_lines._MAPX.clear()
if __name__ == '__main__':
    SPECS = specs()
    if os.environ.get('NYC_DRY'):
        for s in SPECS:
            if os.environ['NYC_DRY'] in ('1', s['key']) or (os.environ['NYC_DRY'].endswith('*') and s['key'].startswith(os.environ['NYC_DRY'][:-1])):
                use(s)
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', e)
    else:
        import json, csv
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith(('nycus', 'dm0', 'dmt'))]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        for ag, nm, url in (('NYC', 'New York Central Railroad', 'https://en.wikipedia.org/wiki/New_York_Central_Railroad'),):
            if not any(r[0] == ag for r in rows):
                with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow([ag, nm, url, 'America/Vancouver', 'en', ''])
        todo = list(SPECS)
        while todo:
            left = []
            for s in todo:
                use(s)
                try: build([s])
                except SystemExit as e: left.append((s, e))
            if len(left) == len(todo):
                for s, e in left: print('  NOT BUILT:', e)
                break
            todo = [s for s, _ in left]
