"""The Erie Railroad and the New Jersey & New York (Brendan, 24 Dec 2026), Official Guide, May 1948, pages 435 - 445 (April 25, 1948; his images, private repo scans/og1948_erie/), transcribed in
tools/erie_gen/*.txt (tools/erie_gen/gen.py writes timetables_erie/src) and laid on lines by tools/erie_lines.py (timetables_erie/erie_*.csv, specs.json). Track: erie_track.py. Its own Cleveland station
(till September 1948), Youngstown (Commerce Street) shared with the P. & L. E., the Lehigh Valley's Buffalo terminal, Akron Union Depot, Marion Union Station, Dearborn Station (Brendan). Run after bo_build."""
import csv, json, os, re
import ab_lines, prr_build as P, erie_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_erie'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(erie=('ER', 'Erie', 'ERIE', '2A7F62', 'Erie Railroad', 'https://en.wikipedia.org/wiki/Erie_Railroad'),
         njny=('NJ', 'New Jersey & New York', 'NJNY', '2A7F62', 'New Jersey and New York Railroad', 'https://en.wikipedia.org/wiki/New_Jersey_and_New_York_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='erie', agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:erie'] = erie_track.graph
TAB = {'002': '2, 3, 27, 29, 33', '028': '2, 3, 28', '004': '4', '008': '8', '012': '12', '013': '13', '018': '18', '020': '20', '021': '21', '034': '34', '035': '35, 36', '35c': '35', '037': '37', '055': '55'}
def spec(L):
    fn = os.path.join('timetables_erie', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Broad Street)\)$', '', x); t = sorted({x for b in L['src'] for x in TAB[b].split(', ')}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:erie', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Erie Railroad, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)}, April 25, 1948)", cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time, shown in Pacific time, three hours earlier.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('ERIE_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'erie_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
