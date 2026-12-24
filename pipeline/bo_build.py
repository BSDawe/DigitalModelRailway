"""The Baltimore & Ohio (Brendan, 23 Dec 2026), Official Guide, May 1948, Tables 1 - 58 (his images, private repo scans/og1948_bo/), transcribed in timetables_bo/src (tools/bo_gen/bo.py) and laid on
lines by tools/bo_lines.py (timetables_bo/bo_*.csv, specs.json). Track: bo_track.py (his Mississippi Rails KMZ). Communipaw - Philadelphia is rbo_001 (rdg_build); joined by number in real_ends. Run after cnj_build."""
import csv, json, os, re
import ab_lines, prr_build as P, bo_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_bo'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(bo=('BO', 'Baltimore & Ohio', 'BO', '1D3461', 'Baltimore and Ohio Railroad', 'https://en.wikipedia.org/wiki/Baltimore_and_Ohio_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='bo', agency=ag, color=col, pfx='BO')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:bo'] = bo_track.graph
TAB = {'06b': '6', '08p': '8', '13b': '13', '13c': '13', '13d': '13', '13t': '13', '19b': '19', '25r': '25'}
def spec(L):
    fn = os.path.join('timetables_bo', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((24th and Chestnut|Union Terminal|Union Station|Grand Central Station|Camden|B\. & O\. Station|P\. & L\. E\. Station|D\. L\. & W\. Station|Michigan Central Station|Erie Station|Main Street|6th Street|Market Street|B\. & O\.)\)$', '', x); t = sorted({TAB.get(b, str(int(re.sub(r'\D', '', b)))) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:bo', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Baltimore & Ohio Railroad, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time, shown in Pacific time, three hours earlier.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('BO_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'bo_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
