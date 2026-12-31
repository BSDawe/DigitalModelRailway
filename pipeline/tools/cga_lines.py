"""The Central of Georgia's trains and its neighbours' (Official Guide, May 1948, pages 667 - 673 and after; timetables_cga/src, written by tools/cga_gen/gen.py from tools/cga_gen/tables*.txt), put together and laid on lines with the Pennsylvania's tools, as tools/sal_lines.py does for the Seaboard (RAIL_SYS 'cga').
Before it: python3 tools/cga_gen/gen.py; pts.py; make_lines.py. Run: python3 -W ignore tools/cga_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'cga'
if __name__ == '__main__': subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True)
import prr_lines as Q
from prr_lines import RUN, INFO, T, dist, build_lines, write
MOTOR = {(k, n) for k, t in T.items() for x in t['notes'] if x.startswith('motor ') for n in x.split()[1:]}
ROAD = dict(t60='sylc', t61='wrt', t62='wads', t63='lwad', t70='gaf', t71='gaf', t72='gaf', t73='cgr')
def road(r): return ROAD.get(next(iter(r['bases']))[:3], 'cofg')
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 95]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    for r in RUN: r['mot'] = any((k, r['num']) in MOTOR for k in r['tabs']); r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: r['mot']), road
    Q.BIG = set(open(os.path.join(H, 'tools', 'cga_gen', 'principal.txt')).read().split('\n'))
    L = build_lines(RUN); S = write(L, d='timetables_cga', pfx='cga')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_cga', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']:4s} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")
    # the move between the two stations of Atlanta (V579): times by Claude, marked as estimates
    for s in S:
        fn = os.path.join(H, 'timetables_cga', s['key'] + '.csv'); X = open(fn).read()
        if 'LN_ATLANTA_GA' not in X: continue
        O = X.split('\n'); D = [re.search(r' dir=(\w+)', x)[1] for x in O if x.startswith('#train')]
        for i, l in enumerate(O):
            m = re.match(r'(.*?\|(LN_ATLANTA_GA|CGA_ATLANTA_GA)",\d,\w,)(.*)', l)
            if m: O[i] = m[1] + ','.join(('~' + c if c else c) if m[2][0] == 'L' else re.sub('ar ' if d == 'down' else 'lv ', lambda q: q[0] + '~', c) for c, d in zip(m[3].split(','), D))
        open(fn, 'w').write('\n'.join(O))
