"""The Burlington Lines (Brendan, 27 Dec 2026), Official Guide, May 1948 (his images, pages 1027 - 1040; private repo scans/og1948_burlington/): the Chicago, Burlington & Quincy, Tables 1 - 67, and under their own labels the Colorado & Southern (Tables 74, 83), the Fort Worth & Denver City (Tables 75 - 77, 83) and the
Wichita Valley (Table 78), each with its own tables. Transcribed by train in tools/cbq_gen/tables*.txt, laid on lines by tools/cbq_lines.py (timetables_cbq/cbq_*.csv, specs.json): tools/cbq_gen/gen.py, pts.py, make_lines.py, then tools/cbq_lines.py. Track: cbq_track.py.
Run after the railways it shares stations with (steps.json)."""
import csv, json, os, re
import ab_lines, prr_build as P, cbq_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_cbq'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(cbq=('CQ', 'Burlington', 'CBQ', '6B7C8C', 'Chicago, Burlington and Quincy Railroad', _W + 'Chicago,_Burlington_and_Quincy_Railroad'), cbs=('CQ', 'Burlington', 'CBQ', '6B7C8C', 'Chicago, Burlington and Quincy Railroad', _W + 'Chicago,_Burlington_and_Quincy_Railroad'), cs=('CZ', 'Colorado & Southern', 'CS', '6B7C8C', 'Colorado and Southern Railway', _W + 'Colorado_and_Southern_Railway'),
         fwd=('FQ', 'Fort Worth & Denver City', 'FWDC', '6B7C8C', 'Fort Worth and Denver City Railway', _W + 'Fort_Worth_and_Denver_Railway'), wv=('WQ', 'Wichita Valley', 'WVR', '6B7C8C', 'Wichita Valley Railway', _W + 'Wichita_Valley_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='cbq', agency=ag, color=col, pfx='CBQ')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:cbq'] = cbq_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_cbq', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    S_ = L['road'] == 'cbs'
    return dict(key=L['key'], rail=L['road'], graph='sk:cbq', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src='Chicago, Burlington & Quincy Railroad suburban folder, July 2, 1949 (Tim Zukas collection, wx4.org), for 1948' if S_ else f"{R[L['road']][4].replace(' and ', ' & ')}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Printed in Chicago daylight time; shown in Pacific standard time, three hours earlier.' if S_ else ' Central and Mountain Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('CBQ_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'cbq_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): rows.append([a]); csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
