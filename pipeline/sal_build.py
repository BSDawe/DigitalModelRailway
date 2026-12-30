"""The Seaboard Air Line (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 605 - 616) with the Macon, Dublin & Savannah, its own, and short lines: Savannah & Atlanta, Aberdeen & Rockfish (its "rail-bus" a motor train: Brendan, 30 Dec 2026), Cadiz, Smoky Mountain, Fernwood, Columbia & Gulf, Rockdale, Sandow & Southern, Alabama, Tennessee & Northern, Tennessee Railroad. Private repo scans/og1948_sal/.
Transcribed by train in tools/sal_gen/tables1 - 3.txt, laid on lines by tools/sal_lines.py (timetables_sal/sal_*.csv, specs.json): gen.py, pts.py, make_lines.py, sal_lines.py. Track: sal_track.py (tools/sal_import.py, sal_hosts.py). The Seaboard's trains Washington - Richmond are rfp_build's. Run after rfp_build, acl_build, sou_build, cofg_build, nw_build, co_build, ln_build, ict_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, sal_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_sal'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(sal=('SL', 'Seaboard Air Line', 'SAL', '7F9A14', 'Seaboard Air Line Railroad', _W + 'Seaboard_Air_Line_Railroad'),
         mds=('MDS', 'Macon, Dublin & Savannah', 'MDSR', '7F9A14', 'Macon, Dublin & Savannah', _W + 'Macon,_Dublin_and_Savannah_Railroad'),
         sna=('SNA', 'Savannah & Atlanta', 'SVAT', 'A0432E', 'Savannah & Atlanta', _W + 'Savannah_and_Atlanta_Railway'),
         arf=('ARF', 'Aberdeen & Rockfish', 'ABRF', '2A6F97', 'Aberdeen & Rockfish', _W + 'Aberdeen_and_Rockfish_Railroad'),
         cadz=('CDZ', 'Cadiz Railroad', 'CADZ', '6B5B95', 'Cadiz Railroad', _W + 'Cadiz_Railroad'),
         smk=('SMK', 'Smoky Mountain Railroad', 'SMKY', '9A6A14', 'Smoky Mountain Railroad', _W + 'Smoky_Mountain_Railroad'),
         fcg=('FCG', 'Fernwood, Columbia & Gulf', 'FCGR', '7B5A1E', 'Fernwood, Columbia & Gulf', _W + 'Fernwood,_Columbia_and_Gulf_Railroad'),
         rss=('RSS', 'Rockdale, Sandow & Southern', 'RSSR', 'B04A6A', 'Rockdale, Sandow & Southern', _W + 'Rockdale,_Sandow_and_Southern_Railroad'),
         atn=('ATN', 'Alabama, Tennessee & Northern', 'ATNR', '2E7F86', 'Alabama, Tennessee & Northern', _W + 'Alabama,_Tennessee_and_Northern_Railroad'),
         tnrr=('TNRR', 'Tennessee Railroad', 'TNRR', '5D6B2A', 'Tennessee Railroad', _W + 'Tennessee_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx='SALR' if r == 'sal' else ag)      # rfp_build has the trip ids SAL-n
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:sals'] = sal_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_sal', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:sals', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] == 'sal' else ''), cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('SAL_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'sal_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
