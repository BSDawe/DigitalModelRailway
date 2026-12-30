"""The Atlantic Coast Line's trains and its neighbours' (Official Guide, May 1948; timetables_acl/src, written by tools/acl_gen/gen.py from tools/acl_gen/tables*.txt), put together and laid on lines with the Pennsylvania's tools, as tools/nw_lines.py does for the Norfolk & Western (RAIL_SYS 'acl').
Before it: python3 tools/acl_gen/gen.py; python3 tools/acl_gen/pts.py; python3 tools/acl_gen/make_lines.py. Run: python3 -W ignore tools/acl_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'acl'
if __name__ == '__main__': subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True)
import prr_lines as Q
from prr_lines import RUN, INFO, T, dist, build_lines, write
MOTOR = {(k, n) for k, t in T.items() for x in t['notes'] if x.startswith('motor ') for n in x.split()[1:]}                 # "Diesel electric motor train"
ROAD = dict(t50='cwc', t51='cnl', t52='cln', t53='gnr', t54='gas', t55='aec', t56='aln', t57='apn', t58='stm', t59='mal', t60='tag', t61='nal', t62='awn', t63='fec', t64='fec')
def road(r): return ROAD.get(next(iter(r['bases']))[:3], 'acl')
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 85]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    for r in RUN: r['mot'] = any((k, r['num']) in MOTOR for k in r['tabs']); r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: r['mot']), road
    Q.BIG = {n for n in Q.PT if n not in ('Uceta', 'Micanopy Junction', 'Proctor', 'Tyler', 'Fort Mason', 'Sessoms', 'Grimes', 'Waterford', 'Alaga', 'Remini', 'Creston', 'Robbins', 'Drifton', 'Croom', 'Boone', 'Drivers', 'Ticknor', 'Sylvan Lake', 'Pee Dee', 'Elrod', 'Newville', 'Capps', 'Huntdale', 'Altapass', 'Lacoochee', 'Boardman', 'Kensington', 'Guthrie', 'Damon')} | {x.replace('_', ' ') for x in open(os.path.join(H, 'tools', 'acl_gen', 'principal.txt')).read().split()}
    L = build_lines(RUN); S = write(L, d='timetables_acl', pfx='acl')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_acl', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']:4s} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")
