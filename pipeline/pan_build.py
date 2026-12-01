"""Panama Railroad (Brendan, 1 Dec 2026): Colon - Panama, the Condensed Time-Table of February 3, 1946 (timetables_panrr/panrr_t001.csv; the nearest table to 1948 on hand),
local time (Eastern, UTC-5), shown in Pacific time. Track and places: pan_lines.py. Colour Claude's pick (a steel blue)."""
import csv, json, os
import pan_lines
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__))
TZ = ' Local time printed (Panama, Eastern time); shown in Pacific time, three hours earlier.'
SPEC = dict(key='panrr001', rail='panrr', graph='sk:panrr', legs=[dict(csv='timetables_panrr/panrr_t001.csv')], dirs=['to Panama', 'to Colon'], short='Panama Railroad',
            long='Colon – Gatun – Gamboa – Pedro Miguel – Panama', src='Panama Railroad, Condensed Time-Table between Colon and Panama, February 3, 1946 (Brendan)', cols=None,
            shift=-10800, tzrows=False, tznote=TZ, names={}, notes={}, via=(), noplace=(), force=(), ends=True, realends=True)
if __name__ == '__main__':
    if os.environ.get('PAN_DRY'):
        rows, trains, pieces = trace(SPEC); report(SPEC, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
        vd['lines'] = [L for L in vd['lines'] if not L['key'].startswith('panrr')]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
        build([SPEC])
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(r[0] == 'PANRR' for r in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['PANRR', 'Panama Railroad Company', 'https://en.wikipedia.org/wiki/Panama_Canal_Railway', 'America/Vancouver', 'en', ''])
