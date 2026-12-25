"""The Chesapeake & Ohio's trains with the Pere Marquette District's (Official Guide, May 1948; timetables_co/src, written by tools/co_gen/gen.py from tools/co_gen/t*.txt), put together and laid on lines with the Pennsylvania's tools, as tools/atsf_lines.py does
for the Santa Fe (RAIL_SYS 'co'). A suffix (-a) only keeps the pieces of one train apart and comes off here. Before it: python3 tools/co_gen/gen.py; python3 tools/co_gen/make_lines.py. Run: python3 -W ignore tools/co_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'co'
if __name__ == '__main__': subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True)
import prr_lines as Q
from prr_lines import RUN, INFO, T, dist, build_lines, write
MOTOR = {(k, n) for k, t in T.items() for x in t['notes'] if x.startswith('motor ') for n in x.split()[1:]}                 # gas-electric motor trains, by the page's signs
PM = {'t47', 't48', 't49', 't50', 't51', 't53'}
def road(r): return 'pm' if set(r['bases']) <= PM else 'co'
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 85]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    for r in RUN: r['mot'] = any((k, r['num']) in MOTOR for k in r['tabs']); r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = (lambda r: r['mot']), road
    Q.BIG = {n for n in Q.PT if n not in ('Open Fork Jct.', 'West Jct.', 'South Side Jct.', 'Rum Jct.', 'Clear Creek Jct.', 'Wheelwright Jct.', 'Beckley Jct.', 'G. & E. Jct.', 'Colcord', 'Decota', 'Red Warrior Jct.', 'Anchorage', 'Lindsay', 'Bremo')} | {x.replace('_', ' ') for x in '''Hampton Williamsburg Louisa Mineral Crozet Covington White_Sulphur_Springs
        Ronceverte Alderson Montgomery Barboursville Vanceburg Augusta Mt._Sterling Winchester Morehead Olive_Hill Frankfort Shelbyville Delaware Upper_Sandusky Carey Fostoria Richmond_(Ind.) Muncie Marion_(Ind.) Peru North_Judson Griffith Scottsville Natural_Bridge Buchanan Marlinton Cass Logan Lorado Pikeville Prestonsburg
        Paintsville Louisa Elkhorn_City Jenkins Lancaster Nelsonville Gallipolis McArthur Middleport New_Buffalo St._Joseph Benton_Harbor Hartford Bangor Holland Plymouth Lansing Grand_Ledge Lake_Odessa Howell Brighton Sparta Newaygo White_Cloud Baldwin Kaleva Thompsonville Traverse_City Bellaire Charlevoix Petoskey
        Flint Milford Grand_Haven Muskegon Midland Clare Evart Reed_City Buena_Vista Whitesville Beckley Lester'''.split()}
    L = build_lines(RUN); S = write(L, d='timetables_co', pfx='co')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_co', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['road']:4s} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:16])}")
