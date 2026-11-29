"""International Railways of Central America (Brendan, 28 Nov 2026): Official Guide, May 1948 (no table numbers), timetables_irca/*.csv, local time entered as Central
(Brendan: Central time is fine), shown in Pacific time. Track and places: irca_lines.py. Livery banana yellow (Brendan: a United Fruit client)."""
import csv, glob, json, os, re
import irca_lines, ab_table
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Local time printed (entered as Central time); shown in Pacific time, two hours earlier.'
SRC = 'Official Guide, May 1948'
FIRST = ['irca_ayutla', 'irca_barrios', 'irca_zacapa', 'irca_cutuco']
sh = lambda s: re.sub(r',\s*(Guat\.|Salv\.)$', '', s)
def spec(path):
    stem = os.path.basename(path)[:-4]; fn = os.path.relpath(path, HERE); tab = ab_table.load(path); R = tab['rows']
    a, b = R[0]['station'], R[-1]['station']; title = re.search(r'\(I\.R\.C\.A\.\), (.*?) \(Official', open(path).read()).group(1)
    return dict(key='irca' + stem[5:], rail='irca', graph='sk:irca', legs=[dict(csv=fn)], dirs=['to ' + sh(b), 'to ' + sh(a)], short='IRCA', long=f'{sh(a)} – {sh(b)}',
                src=f'IRCA, {title} ({SRC})', cols=None, shift=-7200, tzrows=True, tznote=TZ, names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True)
BY = {os.path.basename(f)[:-4]: f for f in sorted(glob.glob(os.path.join(HERE, 'timetables_irca', 'irca_*.csv')))}
SPECS = [spec(BY[s]) for s in FIRST] + [spec(f) for s, f in BY.items() if s not in FIRST]
if __name__ == '__main__':
    if os.environ.get('IRCA_DRY'):
        for s in SPECS:
            try: rows, trains, pieces = trace(s); report(s, rows, pieces)
            except SystemExit as e: print(' ', e)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('irca')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        for s in SPECS:
            irca_lines._MAPX.clear()
            try: build([s])
            except SystemExit as e: print('  NOT BUILT:', e)
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'IRCA' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['IRCA', 'International Railways of Central America', 'https://en.wikipedia.org/wiki/International_Railways_of_Central_America', 'America/Vancouver', 'en', ''])
