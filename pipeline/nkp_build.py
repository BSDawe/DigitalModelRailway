"""The Nickel Plate Road (Brendan, 24 Dec 2026), Official Guide, May 1948, pages 474 - 475 (April 25, 1948; his images, private repo scans/og1948_nkp/), transcribed in tools/nkp_gen/p474_475.txt (tools/nkp_gen/gen.py writes
timetables_nkp/src) and laid on lines by tools/nkp_lines.py (timetables_nkp/nkp_*.csv, specs.json). Track: nkp_track.py. Run after nw_build."""
import csv, json, os, re
import ab_lines, prr_build as P, nkp_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_nkp'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(nkp=('NK', 'Nickel Plate', 'NKP', '8A6F1F', 'New York, Chicago and St. Louis Railroad (Nickel Plate Road)', 'https://en.wikipedia.org/wiki/New_York,_Chicago_and_St._Louis_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='nkp', agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:nkp'] = nkp_track.graph
TAB = {'001': '1', '002': '2', '003': '3'}
def spec(L):
    fn = os.path.join('timetables_nkp', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({x for b in L['src'] for x in TAB[b].split(', ')}, key=lambda x: (int(re.match(r'\d+', x)[0]), x))
    return dict(key=L['key'], rail=L['road'], graph='sk:nkp', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"New York, Chicago & St. Louis Railroad (Nickel Plate Road), Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)}, April 25, 1948)", cols=None, shift=-10800, tzrows=True, tznote=' Printed in Central Standard Time in Illinois, Missouri and Indiana and in Eastern Standard Time beyond; shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('NKP_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'nkp_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
