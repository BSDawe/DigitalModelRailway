"""The Southern Railway's trains (Official Guide, May 1948; timetables_sou/src, written by tools/sou_gen/gen.py from tools/sou_gen/tables*.txt), put together and laid on lines with the Pennsylvania's tools, as tools/nw_lines.py does for the Norfolk & Western (RAIL_SYS 'sou').
Before it: python3 tools/sou_gen/gen.py; python3 tools/sou_gen/make_lines.py. Run: python3 -W ignore tools/sou_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'sou'
if __name__ == '__main__': subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True)
import prr_lines as Q
from prr_lines import RUN, INFO, T, dist, build_lines, write
MOTOR = {(k, n) for k, t in T.items() for x in t['notes'] if x.startswith('motor ') for n in x.split()[1:]}                 # "Motor." printed at the train
def road(r): b = {x[:4] for x in r['bases']}; return 'dw' if b == {'t126'} else 'brr' if b == {'t127'} else 'sou'      # the Danville & Western and the Blue Ridge under their own names (page 526)
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 85]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    for r in RUN: r['mot'] = any((k, r['num']) in MOTOR for k in r['tabs']); r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: r['mot']), road
    Q.BIG = {n for n in Q.PT if n not in ('Lockhart Junction', 'Coran', 'Barber', 'Hardeeville', 'Alston', 'Burstall', 'Cohutta', 'Ooltewah', 'Corryton', 'Marion Junction', 'Kingville')} | {x.replace('_', ' ') for x in open(os.path.join(H, 'tools', 'sou_gen', 'principal.txt')).read().split()}
    L = build_lines(RUN); S = write(L, d='timetables_sou', pfx='sou')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_sou', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']:4s} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")
