"""The Nickel Plate's trains (Official Guide, May 1948; timetables_nkp/src, written by tools/nkp_gen/gen.py), put together and laid on lines with the Pennsylvania's tools, as tools/erie_lines.py does for the Erie (RAIL_SYS 'nkp').
A suffix (-b) only keeps pieces of one train apart and comes off here. Run: python3 -W ignore tools/nkp_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'nkp'
if __name__ == '__main__': print(subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True).stdout)
import prr_lines as Q
from prr_lines import RUN, INFO, dist, build_lines, write
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 70]
        if w: print('  fast:', r['num'], sorted(r['days']), w[:3])
    for r in RUN: r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: False), (lambda r: 'nkp')
    Q.BIG = set(Q.PT) - {'Washington Avenue', 'East St. Louis', 'Madison'} | {'Valparaiso', 'Fostoria', 'Bellevue', 'Painesville', 'Conneaut', 'Dunkirk', 'Rocky River (Lakewood)', 'East Cleveland (Superior Avenue)', 'Continental', 'Leipsic Junction', 'Hibbard (Culver)', 'South Whitley', 'Ramsey', 'Sorento', 'Linden', 'Elwood', 'Alexandria', 'Celina', 'Coldwater', 'Bluffton', 'Cowden', 'Neoga', 'Rankin', 'Westfield (Chautauqua Lake)', 'Willoughby', 'Geneva', 'North East', 'Argos'}
    L = build_lines(RUN); S = write(L, d='timetables_nkp', pfx='nkp')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_nkp', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")
