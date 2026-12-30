"""The Nashville, Chattanooga & St. Louis (Brendan, 29 Dec 2026), Official Guide, May 1948 (his images, pages 560 - 562; private repo scans/og1948_nc/). Transcribed by train in tools/nc_gen/tables1.txt, laid on lines by tools/nc_lines.py (timetables_nc/nc_*.csv, specs.json): tools/nc_gen/gen.py, pts.py, make_lines.py, then tools/nc_lines.py.
Track: nc_track.py (tools/nc_import.py, tools/nc_hosts.py). A subsidiary of the Louisville & Nashville: its colour, under its own name. Run after ln_build, sou_build and ic_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, nc_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_nc'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_U = 'https://en.wikipedia.org/wiki/Nashville,_Chattanooga_and_St._Louis_Railway'
R = dict(nc=('NC', 'Nashville, Chattanooga & St. Louis', 'NCSL', '4D5A8C', 'Nashville, Chattanooga & St. Louis Railway', _U))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='nc', agency=ag, color=col, pfx='NCSL')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:nc'] = nc_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_nc', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:nc', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('NC_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'nc_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
