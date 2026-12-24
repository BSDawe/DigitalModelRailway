"""The Norfolk & Western Railway (Brendan, 24 Dec 2026), Official Guide, May 1948 (April 25, 1948; his images, private repo scans/og1948_nw/), transcribed in tools/nw_gen/*.txt (tools/nw_gen/gen.py writes timetables_nw/src) and laid on
lines by tools/nw_lines.py (timetables_nw/nw_*.csv, specs.json). Track: nw_track.py. The Southern's trains Lynchburg (Kemper Street) - Bristol are the N.&W.'s here until the Southern comes in. Run after erie_build."""
import csv, json, os, re
import ab_lines, prr_build as P, nw_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_nw'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(nw=('NW', 'Norfolk & Western', 'NW', '6E1F2F', 'Norfolk and Western Railway', 'https://en.wikipedia.org/wiki/Norfolk_and_Western_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='nw', agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:nw'] = nw_track.graph
TAB = {'001': '1', '01r': '1', '035': '1', '002': '2', '004': '1, 4', '005': '5', '006': '6', '06a': '6a', '007': '7', '008': '8', '009': '9', '09g': '9', '011': '11', '012': '12', '014': '14', '016': '16', '017': '17', '023': '23', '024': '24', '24a': '24a', '025': '25', '026': '26', '027': '27', '27f': '27'}
def spec(L):
    fn = os.path.join('timetables_nw', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({x for b in L['src'] for x in TAB[b].split(', ')}, key=lambda x: (int(re.match(r'\d+', x)[0]), x))
    return dict(key=L['key'], rail=L['road'], graph='sk:nw', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Norfolk & Western Railway, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)}, April 25, 1948)", cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time, shown in Pacific time, three hours earlier.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('NW_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'nw_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
