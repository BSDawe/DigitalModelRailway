"""Milwaukee Road east of Washington (Brendan, 30 Nov 2026): the Official Guide, May 1948, pages 984 - 998 (Tables 1 - 109, of February - April 1948), transcribed in
timetables_milw/*.csv (times as printed, by the row's zone; shown in Pacific time; generator scripts in timetables_milw/src/). Machinery: ab_lines.py with the track and
places of milw_lines.py. The main lines are built first, one file at a time, so the branches find their junction stations on the map; a file whose end stations are
not placed yet is tried again after the others. Through trains join the Washington line (milw_main, built in October) at Spokane: Table 3 is built Missoula - Spokane."""
import glob, os, re
import milw_lines, ab_table, ab_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Shown in Pacific time: two hours earlier than the Central time printed, an hour earlier than the Mountain time.'
SRC = 'Official Guide, May 1948'
FIRST = ['milw_t001', 'milw_t024', 'milw_t002', 'milw_t003', 'milw_t006', 'milw_t009', 'milw_t008', 'milw_t004', 'milw_t005', 'milw_t013', 'milw_t013m', 'milw_t011',
         'milw_t014', 'milw_t016', 'milw_t017', 'milw_t020', 'milw_t021', 'milw_t012', 'milw_t015']
OVER = {'milw_t003': dict(b='Spokane, Wash.', long='Missoula – Avery – St. Maries – Spokane'),
        'milw_t012': dict(force=[('Brownsdale, Minn.', 'Austin, Minn.'), ('Austin, Minn.', 'Oakland, Minn.'), ('La Crosse, Wis.', 'La Crescent, Minn.'), ('La Crescent, Minn.', 'Hokah, Minn.')]),   # Austin is reached from Ramsey: 389 printed, Oakland 393 only (in and out by the same 3.5 miles)
        'milw_t011': dict(force=[('Marquette, Iowa', 'Monona, Iowa')]), 'milw_t015': dict(force=[('La Crescent, Minn.', 'La Crosse, Wis.'), ('Brownsville, Minn.', 'La Crescent, Minn.')]),
        'milw_t026': dict(drop=['Latham Park, Ill.']),                  # Latham Park is printed 109 between Ruby 97 and Roscoe 103, and no train stops there
        'milw_t093': dict(b='Eau Claire, Wis.'), 'milw_t027a': dict(a='Bridge Junction, Ind.', b='Maple Avenue, Ind.'),   # 27a: trains only Bridge Junction - Maple Avenue                       # no train runs on to Chippewa Falls
        'milw_t002': dict(force=[('Minneapolis, Minn.', 'St. Louis Park, Minn.')]), 'milw_t045': dict(force=[('Red Wing, Minn.', 'Cannon Falls, Minn.')]),
        'milw_t046': dict(force=[('Clive, Iowa', 'Granger, Iowa')]), 'milw_t053': dict(force=[('Zumbro Falls, Minn.', 'Mazeppa, Minn.')]),
        'milw_t066a': dict(force=[('Tyndall, S. Dak.', 'Springfield, S. Dak.')]), 'milw_t038': dict(force=[('Des Moines, Iowa', 'Clive, Iowa')]),
        'milw_t020': dict(force=[('Champion, Mich.', 'Michigamme, Mich.')])}   # 7.5 mi by the track from the Union Depot, 6 printed
_ST = r',\s*(' + '|'.join(re.escape(k) for k in milw_lines.STATES) + r')$'
sh = lambda s: re.sub(_ST, '', s)
def spec(stem):
    o = OVER.get(stem, {}); fn = os.path.join('timetables_milw', stem + '.csv'); tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    a = o.get('a') or R[0]['station']; b = o.get('b') or R[-1]['station']
    m = re.match(r'milw_t0*(\d+\w*)', stem)
    short = o.get('short', 'MILW Table ' + m.group(1))
    names = {t['col']: t['name'] for t in tab['trains'] if t.get('name')}
    leg = dict(csv=fn, **{k: o[k] for k in ('a', 'b') if o.get(k)})
    return dict(key='milwmw' + m.group(1), rail='milwmw', graph='sk:milwmw', legs=[leg], dirs=['to ' + sh(b), 'to ' + sh(a)], short=short,
                long=o.get('long', f'{sh(a)} – {sh(b)}'), src=f"{short} ({SRC})", cols=o.get('cols'), shift=-7200, tzrows=True, tznote=TZ, names=names, notes={},
                via=o.get('via', ()), noplace=(), force=o.get('force', ()), drop=o.get('drop'), ends=True, realends=True)
STEMS = sorted(os.path.basename(f)[:-4] for f in glob.glob(os.path.join(HERE, 'timetables_milw', 'milw_t*.csv')))
SPECS = [spec(s) for s in FIRST] + [spec(s) for s in STEMS if s not in FIRST]
if __name__ == '__main__':
    if os.environ.get('MILW_DRY'):
        for s in SPECS:
            if os.environ['MILW_DRY'] in ('1', s['key']) or (os.environ['MILW_DRY'].endswith('*') and s['key'].startswith(os.environ['MILW_DRY'][:-1])):
                try: rows, trains, pieces = trace(s); report(s, rows, pieces)
                except SystemExit as e: print(' ', e)
    else:
        import json
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('milwmw')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        todo = list(SPECS)
        while todo:
            left = []
            for s in todo:
                milw_lines._MAPX.clear(); milw_lines.ANCH.clear()
                try: build([s])
                except SystemExit as e: left.append((s, e))
            if len(left) == len(todo):
                for s, e in left: print('  NOT BUILT:', e)
                break
            todo = [s for s, _ in left]
