"""The Central of Georgia (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 666 - 670) with its short lines, the Sylvania Central, Louisville & Wadley, Wadley Southern and Wrightsville & Tennille, in its colour; the Georgia & Florida (page 673, tables of May 4, 1947) and the Columbus & Greenville (January 1, 1948). Private repo scans/og1948_cg/. In place of cofg_build (V418: the through Pullman only).
Transcribed by train in tools/cga_gen/tables1 - 2.txt, laid on lines by tools/cga_lines.py (timetables_cga/cga_*.csv, specs.json): gen.py, pts.py, make_lines.py, cga_lines.py. Track: cga_track.py (tools/cga_import.py, cga_hosts.py). Run after the steps whose stations it shares."""
import csv, json, os, re
import ab_lines, prr_build as P, cga_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_cga'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(cofg=('CG', 'Central of Georgia', 'CGA', 'B5560C', 'Central of Georgia Railway', _W + 'Central_of_Georgia_Railway'),
         sylc=('SYC', 'Sylvania Central', 'SYLC', 'B5560C', 'Sylvania Central Railway', _W + 'Sylvania_Central_Railway'),
         lwad=('LWA', 'Louisville & Wadley', 'LWRR', 'B5560C', 'Louisville & Wadley Railroad', _W + 'Louisville_and_Wadley_Railroad'),
         wads=('WSR', 'Wadley Southern', 'WSRY', 'B5560C', 'Wadley Southern Railway', _W + 'Wadley_Southern_Railway'),
         wrt=('WRT', 'Wrightsville & Tennille', 'WTRR', 'B5560C', 'Wrightsville & Tennille Railroad', _W + 'Wrightsville_and_Tennille_Railroad'),
         gaf=('GAF', 'Georgia & Florida', 'GAFR', '1F7F86', 'Georgia & Florida Railroad', _W + 'Georgia_and_Florida_Railway'),
         cgr=('CGR', 'Columbus & Greenville', 'CAGV', '2B5FA8', 'Columbus & Greenville Railway', _W + 'Columbus_and_Greenville_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:cgas'] = cga_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_cga', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:cgas', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] == 'cofg' else ''), cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('CGA_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'cga_\d|cofg$', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
