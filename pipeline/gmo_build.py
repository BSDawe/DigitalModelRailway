"""The Gulf, Mobile & Ohio (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 637 - 641), with the old Alton Railroad, and the Chicago & Illinois Midland (table of October 1947). Private repo scans/og1948_gmo/.
Transcribed by train in tools/gmo_gen/tables1 - 2.txt, laid on lines by tools/gmo_lines.py (timetables_gmo/gmo_*.csv, specs.json): gen.py, pts.py, make_lines.py, gmo_lines.py. Track: gmo_track.py (tools/gmo_import.py, gmo_hosts.py). Run after the steps whose stations it shares."""
import csv, json, os, re
import ab_lines, prr_build as P, gmo_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_gmo'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(gmo=('GMO', 'Gulf, Mobile & Ohio', 'GMO', 'A8123A', 'Gulf, Mobile and Ohio Railroad', _W + 'Gulf,_Mobile_and_Ohio_Railroad'),
         cim=('CIM', 'Chicago & Illinois Midland', 'CIM', '2F6B4F', 'Chicago & Illinois Midland Railway', _W + 'Illinois_and_Midland_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx='GMOR' if r == 'gmo' else ag)      # rfp_build has the trip ids GMO-n
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:gmos'] = lambda: gmo_track.graph('other'); ab_lines.EXT_GRAPH['sk:gmom'] = lambda: gmo_track.graph('merchants')
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_gmo', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:gmom' if any('GRANITE' in x for x in n) and not any('VENICE' in x for x in n) else 'sk:gmos', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] == 'gmo' else ''), cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('GMO_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'gmo_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
