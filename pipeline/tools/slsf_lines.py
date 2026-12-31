"""The Frisco's trains (Official Guide, May 1948, pages 690 - 696; timetables_slsf/src, written by tools/slsf_gen/gen.py from tools/slsf_gen/tables*.txt), put together and laid on lines with the Pennsylvania's tools, as tools/cga_lines.py does for the Central of Georgia (RAIL_SYS 'slsf').
Before it: python3 tools/slsf_gen/gen.py; pts.py; make_lines.py. Run: python3 -W ignore tools/slsf_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'slsf'
if __name__ == '__main__': subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True)
import prr_lines as Q
from prr_lines import RUN, INFO, T, dist, build_lines, write
MOTOR = {(k, n) for k, t in T.items() for x in t['notes'] if x.startswith('motor ') for n in x.split()[1:]}
ROAD = dict(t60='qap')
def road(r): return ROAD.get(next(iter(r['bases']))[:3], 'slsf')
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 95]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    for r in RUN: r['mot'] = any((k, r['num']) in MOTOR for k in r['tabs']); r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: r['mot']), road
    Q.BIG = set(open(os.path.join(H, 'tools', 'slsf_gen', 'principal.txt')).read().split('\n'))
    L = build_lines(RUN); S = write(L, d='timetables_slsf', pfx='slsf')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_slsf', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']:4s} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")

    # the Texas Special from Monett to Vinita, where it goes over to the Katy: no Frisco time is printed there (page 686 has the Katy's); Claude's, marked as estimates
    for s in S:
        fn = os.path.join(H, 'timetables_slsf', s['key'] + '.csv'); X = open(fn).read()
        if '_VINITA_OK' not in X or 'Texas Special' not in X: continue
        O = X.split('\n'); N = [re.search(r' num=(\S+)', x)[1] for x in O if x.startswith('#train')]; I = [re.search(r' name="([^"]*)', x) for x in O if x.startswith('#train')]
        for i, l in enumerate(O):
            m = re.match(r'(.*?\|\w*_VINITA_OK",\d,\w,)(.*)', l)
            if m: O[i] = m[1] + ','.join({'1': '~1.51a', '2': '~4.58a'}[n] if n in '12' and w and w[1] == 'Texas Special' else c for c, n, w in zip(m[2].split(','), N, I))
        open(fn, 'w').write('\n'.join(O))
