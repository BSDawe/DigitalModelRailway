"""The Central Railroad of New Jersey's trains (Official Guide, May 1948, pages 375 - 382; timetables_cnj/src, written by tools/cnj_gen/), put together and laid on lines with the Pennsylvania's tools, as
tools/rdg_lines.py does for the Reading (RAIL_SYS 'cnj'). A suffix (-k Saturday) only keeps variants of a train apart and comes off here. Also writes ferry.json: the boats New York (Liberty Street) -
Communipaw printed with the Jersey Central's, the Reading's and the B. & O.'s trains. Run: python3 -W ignore tools/cnj_lines.py [-v]"""
import collections, glob, json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'cnj'
if __name__ == '__main__': print(subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True).stdout)
import prr_lines as Q
from prr_lines import RUN, INFO, dist, build_lines, write
from prr_check import load
def ferry():
    F = collections.defaultdict(lambda: [set(), set(), []])         # (direction, time at Liberty Street) -> days, trains, minutes: one boat, the shortest printed crossing
    for fn in sorted(glob.glob(os.path.join(H, 'timetables_cnj', 'src', '*.txt')) + glob.glob(os.path.join(H, 'timetables_rdg', 'src', 'p36[45]_*.txt'))):
        who = 'cnj' if 'timetables_cnj' in fn else 'rdg'
        for t in load(fn):
            r = {x['st']: x['cells'] for x in t['rows']}
            if 'New York (Liberty Street)' not in r: continue
            for i, num in enumerate(t['cols']):
                a, b = r['New York (Liberty Street)'][i], r['Jersey City'][i]
                if not (isinstance(a, tuple) and isinstance(b, tuple)): continue
                d = 0 if a[2] < b[2] else 1; x, y = (a[2], b[2]) if d == 0 else (b[2], a[2])
                if '~' in a[0] + b[0]: continue
                n = re.sub(r'(?<=\d)-[a-z]$', '', num); v = F[d, (x if d == 0 else y) % 1440]; v[2].append(y - x)
                v[0] |= Q.dset(t['days'][i]); v[1].add('an unnumbered train' if n[-1] == 'x' else ('B. & O. ' if t['key'] in ('1be', '1bw') else 'Reading ' if who == 'rdg' else '') + 'No. ' + n)
    O = [[d, x, (x + (min(m) if d == 0 else -min(m))) % 1440,         # direction, time at Liberty Street, time at Communipaw
          ''.join('1' if k in D else '0' for k in range(7)), sorted(N)] for (d, x), (D, N, m) in sorted(F.items())]
    json.dump(O, open(os.path.join(H, 'timetables_cnj', 'ferry.json'), 'w'), indent=0); return O
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 70]
        if w: print('  fast:', r['num'], sorted(r['days']), w[:3])
    for r in RUN: r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: False), (lambda r: 'cnj')
    Q.BIG = {'Jersey City', 'Elizabethport', 'Elizabeth', 'Cranford', 'Westfield', 'Plainfield', 'Dunellen', 'Bound Brook', 'Somerville', 'Raritan', 'High Bridge', 'Hampton', 'Phillipsburg', 'Easton', 'Bethlehem', 'Bethlehem (Reading Sta.)', 'Allentown', 'Mauch Chunk', 'Lehighton', 'Palmerton', 'Walnutport (Slatington)', 'White Haven', 'Wilkes-Barre', 'Scranton', 'Flemington', 'Freehold', 'Barnegat', 'Toms River', 'Lakehurst', 'Lakewood', 'Newark (Broad Street)', 'Kearny', 'Highlands', 'Atlantic Highlands', 'Keansburg', 'Chrome', 'Carteret',
        'Perth Amboy', 'South Amboy', 'Matawan', 'Red Bank', 'Long Branch', 'Asbury Park-Ocean Grove', 'Belmar', 'Sea Girt', 'Manasquan', 'Point Pleasant', 'Bay Head Junction'}
    c0 = Q.cell
    Q.cell = lambda x: re.sub(r'(?<![\d.])(?=\d)', '~', c0(x)) if x['a'] is not None and x['sg'] == '~' else c0(x)
    L = build_lines(RUN); S = write(L, d='timetables_cnj', pfx='cnj')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_cnj', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations;', len(ferry()), 'ferry sailings')
    for s, l in zip(S, L): print(f"  {s['key']} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}")
