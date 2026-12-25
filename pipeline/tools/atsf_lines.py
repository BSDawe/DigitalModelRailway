"""The Santa Fe's trains (Official Guide, May 1948; timetables_atsf/src, written by tools/atsf_gen/gen.py from tools/atsf_gen/t*.txt), put together and laid on lines with the Pennsylvania's tools, as tools/nw_lines.py does for the Norfolk & Western (RAIL_SYS 'atsf').
Before it: python3 tools/atsf_gen/gen.py; python3 tools/atsf_gen/make_lines.py. Run: python3 -W ignore tools/atsf_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'atsf'
if __name__ == '__main__': subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True)
import prr_lines as Q
from prr_lines import RUN, INFO, T, dist, build_lines, write
MOTOR = {(k, n) for k, t in T.items() for x in t['notes'] if x.startswith('motor ') for n in x.split()[1:]}                 # "Motor." printed at the train
GCSF = {'t72d', 't72g', 't73', 't75', 't76', 't76_b', 't79', 't80', 't81', 't82', 't83', 't85', 't86', 't88', 't92d'}      # the Gulf, Colorado & Santa Fe's own tables and the Panhandle & Santa Fe's: the timetable names both railways
PSF = {'t92a', 't92b', 't92c', 't94', 't95', 't96', 't97', 't98', 't99', 't100', 't101', 't102', 't103', 't104'}
def road(r):
    b = set(r['bases'])
    if b <= {'t201', 't202', 't203', 't204'}: return 'kcmo'
    if b & GCSF and b <= GCSF | PSF: return 'gcsf' if b <= GCSF else 'psf' if b <= PSF else 'gcsf'
    return 'psf' if b <= PSF else 'atsf'
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 85]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    Q.motor, Q.road = (lambda r: any((k, r['num']) in MOTOR for k in r['tabs'])), road
    Q.BIG = {n for n in Q.PT if n not in ('Shopton', 'M. D. Jct.', 'Ottawa Jct.', 'Wilson Jct.', 'Hillsdale', 'Hanover Jct.')} | {x.replace('_', ' ') for x in open(os.path.join(H, 'tools', 'atsf_gen', 'principal.txt')).read().split()}
    L = build_lines(RUN); S = write(L, d='timetables_atsf', pfx='atsf')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_atsf', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']:4s} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")
