"""The West Point Route (Atlanta & West Point Rail Road, Western Railway of Alabama) and the Georgia Railroad (Brendan, 29 Dec 2026: effectively one company, one colour), Official Guide, May 1948 (his images, pages 565 - 567; private repo scans/og1948_wpr/). Transcribed by train in tools/wpr_gen/tables1.txt, laid on lines by tools/wpr_lines.py (timetables_wpr/wpr_*.csv, specs.json): tools/wpr_gen/gen.py, pts.py, make_lines.py, then tools/wpr_lines.py.
Track: wpr_track.py (tools/wpr_import.py, tools/wpr_hosts.py). Run after cofg_build, sou_build and ln_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, wpr_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_wpr'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(wpr=('WPR', 'West Point Route', 'AWP', 'A8325E', 'West Point Route (Atlanta & West Point - Western Railway of Alabama)', _W + 'Atlanta_and_West_Point_Railroad'),
         gar=('GAR', 'Georgia Railroad', 'GARR', 'A8325E', 'Georgia Railroad', _W + 'Georgia_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:wpr'] = wpr_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_wpr', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:wpr', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948 (pages 566 and 567)", cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('WPR_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'wpr_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
