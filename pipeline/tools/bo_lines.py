"""The Baltimore & Ohio's trains (Official Guide, May 1948, Tables 1 - 58; timetables_bo/src, written by tools/bo_gen/bo.py), put together and laid on lines with the Pennsylvania's tools (RAIL_SYS 'bo').
New York - Philadelphia is rbo_001 (the Reading's step). Run: python3 -W ignore tools/bo_lines.py [-v]"""
import json, os, re, subprocess, sys
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [H, os.path.join(H, 'tools')]; os.environ['RAIL_SYS'] = 'bo'
if __name__ == '__main__': print(subprocess.run([sys.executable, '-W', 'ignore', os.path.join(H, 'tools', 'prr_places.py')], capture_output=True, text=True, check=True).stdout)
import prr_lines as Q
from prr_lines import RUN, INFO, dist, build_lines, write
NAME = {'511': 'Washington Night Express', '528': 'New York Night Express', '27': 'Royal Blue', '28': 'Royal Blue', '5': 'The Capitol Limited', '6': 'The Capitol Limited', '1': 'The National Limited', '2': 'The National Limited', '523': 'The Marylander', '504': 'The Marylander', '3': 'The Diplomat', '4': 'The Diplomat',
        '7': 'The Shenandoah', '8': 'The Shenandoah', '75': 'The Cincinnatian', '76': 'The Cincinnatian', '21': 'The Washingtonian', '22': 'The Washingtonian', '25': 'The Columbian', '26': 'The Columbian', '19': 'The Ambassador', '20': 'The Ambassador', '15': 'Blue Ridge Limited', '17': 'Cleveland Night Express',
        '18': 'Cleveland Night Express', '23': 'The West Virginian', '9': 'Washington-Pittsburgh-Chicago Express', '10': 'Chicago-Pittsburgh-Washington Express'}
MOTOR = {('012', '60'), ('012', '61'), ('006', '47'), ('006', '48'), ('06b', '71'), ('06b', '74'), ('017', '73'), ('017', '74'), ('043', '43'), ('043', '44'), ('044', '55'), ('044', '56'), ('051', '42'), ('051', '43'), ('055', '40'), ('055', '41'), ('058', '48'), ('058', '49'), ('054', '48'), ('054', '49'),
         ('027', '211'), ('027', '212'), ('027', '215'), ('027', '216')}     # headed or signed "Motor" in the tables: nothing else is
if __name__ == '__main__':
    if '-v' in sys.argv: print('\n'.join(Q.LOG + Q.LOG0))
    for r in RUN:
        k = [x for x in r['M'] if x['a'] is not None]
        if r['num'] in NAME and not set(r['bases']) & {'050', '051', '055', '06b'}: r['name'] = NAME[r['num']]
        w = [(a['s'], b['s'], round(dist(a['s'], b['s']), 1), b['a'] - a['d']) for a, b in zip(k, k[1:]) if b['a'] < a['d'] or dist(a['s'], b['s']) > 3 and dist(a['s'], b['s']) / max((b['a'] - a['d']) / 60, .01) > 78]
        if w: print('  fast:', r['num'], ' '.join(r['tabs']), w[:3])
    Q.motor, Q.road = (lambda r: any((b, r['num']) in MOTOR for b in r['bases'])), (lambda r: 'bo')
    Q.BIG = {n for n in Q.PT} | {'Aberdeen', 'Havre de Grace', 'Laurel', 'Keyser', 'Piedmont, W. Va.', 'Oakland', 'Rowlesburg', 'Meyersdale', 'Rockwood', 'West Newton', 'Zelienople', 'Kent', 'Ravenna', 'Lodi', 'Tiffin', 'Defiance', 'Auburn', 'Nappanee', 'Claysville', 'Barnesville', 'Cambridge', 'Washington C. H.', 'Wilmington, Ohio', 'Morgantown', 'Point Marion',
        'Moundsville', 'New Martinsville', 'Sistersville', "St. Mary's", 'Williamstown', 'Mason City', 'Point Pleasant', 'Gallipolis', 'Uhrichsville', 'New Philadelphia', 'Dover', 'Massillon', 'Barberton', 'Ridgway', 'Johnsonburg', 'Mt. Jewett', 'Bradford', 'Springville', 'Warsaw', 'LeRoy', 'Brockway', 'Mt. Vernon', 'Salem', 'West Union', 'Pennsboro', 'Philippi', 'Gassaway', 'Cowen',
        'Greenfield', 'Wellston', 'Jackson', 'Malta (McConnelsville)', 'Lawrenceburg', 'Seymour', 'Mitchell', 'Washington, Ind.', 'Olney', 'Middletown, Ohio', 'Troy', 'Piqua', 'Sidney', 'Wapakoneta', 'Ottawa', 'Fairfield', 'Connersville', 'Rushville', 'Virginia', 'Taylorville', 'Pana', 'Altamont', 'Roachdale', 'Tuscola', 'Mannington', 'Cameron', 'Charles Town', 'Elkland', 'Westfield'}
    L = build_lines(RUN); S = write(L, d='timetables_bo', pfx='bo')
    json.dump(dict(lines=S, stations={s: dict(name=I['name'], p=I['p']) for s, I in INFO.items()}), open(os.path.join(H, 'timetables_bo', 'specs.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(RUN), 'trains;', sum(Q.motor(r) for r in RUN), 'motor;', len(S), 'lines;', len(INFO), 'stations')
    for s, l in zip(S, L): print(f"  {s['key']} {s['n']:3d} runs {l['c'][-1]:6.1f} mi {len(l['s']):3d} st  {s['ends'][0]} - {s['ends'][1]}  {' '.join(s['src'])}  {' '.join(r['num'] for r, _ in l['runs'][:14])}")
