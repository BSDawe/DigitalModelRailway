"""The Reading's trains (Official Guide, May 1948, pages 357 - 371; timetables_rdg/src), put together and laid on lines with the Pennsylvania's tools: tools/prr_places.py and tools/prr_lines.py read timetables_rdg
when RAIL_SYS is 'rdg'. A column's suffix (-k Saturday, -s Sunday, -h July 5, -p the Pottsville cars) only keeps variants of a train apart and comes off here. Writes timetables_rdg/places.json, rdg_*.csv, specs.json.
Run: python3 -W ignore tools/rdg_lines.py [-v]"""
import collections, contextlib, io, json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'rdg'
if __name__ == '__main__': print(subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True).stdout)
import prr_lines as Q
from prr_lines import RUN, INFO, PL, NODES, TREE, fwd, inv, dist, build_lines, write
MU = {'002', '003', '004', '006'}                                 # Philadelphia - Norristown (Elm Street), Chestnut Hill, Hatboro, Lansdale and Doylestown: electric cars (since 1931 - 33)
# Reading's station lies in the wye: the Allentown - Harrisburg trains call on the north-west leg
R_ = 'RDG_READING_PA'
n_ = NODES[TREE.query(fwd(*PL['009'][[r[0] for r in PL['009']].index('Reading')][2]))[1]]; INFO[R_ + '~U'] = dict(INFO[R_], node=n_, p=tuple(round(x, 6) for x in inv(*n_)))
for r in RUN:
    if set(r['bases']) == {'009'}:
        for x in r['M']:
            if x['s'] == R_: x['s'] = R_ + '~U'
E_ = 'RDG_EMMAUS_PA'                                              # Emmaus: the Perkiomen trains call on their own line, a quarter of a mile east
n_ = NODES[TREE.query(fwd(*PL['019'][[r[0] for r in PL['019']].index('Emmaus')][2]))[1]]; INFO[E_ + '~U'] = dict(INFO[E_], node=n_, p=tuple(round(x, 6) for x in inv(*n_)))
for r in RUN:
    if '019' in r['bases']:
        for x in r['M']:
            if x['s'] == E_: x['s'] = E_ + '~U'
B_, W_ = 'RDG_BIRDSBORO_PA', 'RDG_BIRDSBORO_WILMINGTON_LINE_PA'        # Birdsboro: two stations (Brendan, 23 Dec 2026), the main line's north of the Schuylkill and the Wilmington line's in town, both at his points; pointed out by Charles Fulton
n_ = NODES[TREE.query(fwd(-75.808056, 40.263333))[1]]; INFO[W_] = dict(INFO[B_], node=n_, p=tuple(round(x, 6) for x in inv(*n_)))
for r in RUN:
    if '017' in r['bases']:
        for x in r['M']:
            if x['s'] == B_: x['s'] = W_
for (a, c), v in list(Q.PM.items()):
    if B_ in (a, c): Q.PM.setdefault(tuple(W_ if q == B_ else q for q in (a, c)), v)
for Z_ in (R_, E_):
  for (a, c), v in list(Q.PM.items()):
    if Z_ in (a, c): Q.PM.setdefault(tuple(q + '~U' if q == Z_ else q for q in (a, c)), v)
def motor(r):
    b = set(r['bases'])
    if b == {'001'}: return re.fullmatch(r'2?5[3-7]\d', r['num'][-4:]) is not None      # the West Trenton locals
    return b <= MU
def road(r): return 'bo' if '01b' in r['bases'] else 'rdg'
if __name__ == '__main__':
    V = '-v' in sys.argv
    if V: print('\n'.join(Q.LOG))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 2 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 76]
        if w: print('  fast:', r['num'], sorted(r['days']), w[:3])
    for r in RUN: r['num'] = re.sub(r'(?<=\d)-[a-z]$', '', r['num'])
    Q.motor, Q.road = motor, road
    Q.BIG = {n for n in Q.PT if n not in ('North Broad Street', 'Glenside', 'Lorberry Junction', 'Williams Valley Junction', 'Good Spring', 'Emmaus', 'Olney', 'East Mahanoy Junction', 'Mahanoy Plane', 'Gordon', 'Sinking Spring')} | {'Ambler', 'Conshohocken', 'Manayunk', 'Germantown', 'Hershey', 'Hopewell', 'Royersford', 'Hamburg', 'Schuylkill Haven', 'Mahanoy City', 'Mt. Carmel Junction', 'Lewisburg', 'Muncy', 'Ephrata', 'Manheim', 'Perkasie', 'Souderton', 'North Wales', 'Langhorne (Penndel)', 'Collegeville', 'East Greenville', 'Tower City', 'Williamstown'}
    c0 = Q.cell; EST = {(c['num'], x['s'], x['a'] % 1440) for c in Q.C for x in c['calls'] if x['a'] is not None and x['sg'] == '~'}
    Q.cell = lambda x: re.sub(r'(?<![\d.])(?=\d)', '~', c0(x)) if x['a'] is not None and x['sg'] == '~' else c0(x)
    A = build_lines([r for r in RUN if road(r) == 'rdg']); B = build_lines([r for r in RUN if road(r) == 'bo']); L = A + B
    S = write(A, d='timetables_rdg', pfx='rdg') + write(B, d='timetables_rdg', pfx='rbo')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_rdg', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', sum(motor(r) for r in RUN), 'motor;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}")
