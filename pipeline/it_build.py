"""Illinois Terminal (Brendan, 29 Nov 2026): Official Guide, May 1948, Tables 1 - 5 (timetables_it/*.csv; tables dated as printed, 1941 - 1947), Central Standard Time
printed, shown in Pacific time. Track and places: it_lines.py. Train names Local / Limited as the Guide marks them (Loc. / Ltd.), and The Capitol Limited and The Illini
Limited (Brendan, 29 Nov 2026). Table 4 (St. Louis - Alton) and Table 5 (Grafton - Alton, the steam division's rail motor buses) print departures only: the other times
are Claude's estimates, shown "est."."""
import csv, glob, json, os
import it_lines, ab_table
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Central Standard Time printed; shown in Pacific time, two hours earlier.'
LONG = {'it_t001': 'Peoria – Springfield – St. Louis', 'it_t002': 'Springfield – Decatur – Champaign – Danville', 'it_t003': 'Peoria – Bloomington – Decatur',
        'it_t004': 'St. Louis – Alton', 'itsd_t005': 'Grafton – Alton'}
TITLE = {'it_t001': 'Table 1', 'it_t002': 'Table 2', 'it_t003': 'Table 3', 'it_t004': 'Table 4', 'itsd_t005': 'Table 5, Alton & Eastern Division'}
def spec(stem):
    fn = f'timetables_it/{stem}.csv'; tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']; sd = stem.startswith('itsd')
    a, b = [r['station'].split(',')[0] for r in (R[0], R[-1])]
    return dict(key=stem.replace('_t0', '_'), rail='itsd' if sd else 'it', graph='sk:itsd' if sd else 'sk:it', legs=[dict(csv=fn)], dirs=['to ' + b, 'to ' + a],
                short='IT', long=LONG[stem], src=f'Illinois Terminal, {TITLE[stem]} (Official Guide, May 1948)', cols=None, shift=-7200, tzrows=True, tznote=TZ,
                names={t['col']: t['name'] for t in tab['trains']}, notes={}, via=(), noplace=(), force=(), ends=True, realends=False)
SPECS = [spec(s) for s in LONG]
if __name__ == '__main__':
    if os.environ.get('IT_DRY'):
        for s in SPECS:
            try: rows, trains, pieces = trace(s); report(s, rows, pieces)
            except SystemExit as e: print(' ', e)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('it_') and not L['key'].startswith('itsd_')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        for s in SPECS:
            it_lines._MAPX.clear(); build([s])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'IT' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['IT', 'Illinois Terminal Railroad', 'https://en.wikipedia.org/wiki/Illinois_Terminal_Railroad', 'America/Vancouver', 'en', ''])
