"""The Reading (Brendan, 23 Dec 2026), Official Guide, May 1948, pages 357 - 371 (April 25, 1948; his images, private repo scans/og1948_rdg/), transcribed in timetables_rdg/src and laid on lines by
tools/rdg_lines.py (timetables_rdg/rdg_*.csv, rbo_*.csv, specs.json). Green (Brendan, 22 Dec 2026). The Baltimore & Ohio's trains to and from 24th and Chestnut Streets, Philadelphia, are in the B. & O.'s colour.
Bound Brook - Communipaw is the Central R.R. of N.J.'s track. Track: rdg_track.py. Stations by themselves but for Bethlehem (the Lehigh Valley's)."""
import csv, json, os, re
import ab_lines, prr_build as P, rdg_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_rdg'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(rdg=('RD', 'Reading', 'RDG', '3A8A2E', 'Reading Company', 'https://en.wikipedia.org/wiki/Reading_Company'), bo=('BO', 'Baltimore & Ohio', 'BO', '1D3461', 'Baltimore and Ohio Railroad', 'https://en.wikipedia.org/wiki/Baltimore_and_Ohio_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='rdg', agency=ag, color=col, pfx='RDG' if r == 'rdg' else 'BO')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:rdg'] = rdg_track.graph
TAB = {'01b': '1', '01t': '1', '04h': '4', '13p': '13'}
def spec(L):
    fn = os.path.join('timetables_rdg', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Reading Terminal|24th.*?|Elm Street)\)$', '', x); t = sorted({TAB.get(b, str(int(re.sub(r'\D', '', b)))) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:rdg', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Reading Railway System, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)}, April 25, 1948)", cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time, shown in Pacific time, three hours earlier.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('RDG_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'(rdg|rbo)_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        V = json.load(open(vp))                                   # a joint between two of the Jersey Central's pieces is its track too
        for L in V['lines']:
            if re.match(r'(rdg|rbo)_\d', L['key']):
                c = sorted((x for x in L['segments'] if x['owner'] == 'cnj'), key=lambda x: x['a'])
                for x, y in zip(c, c[1:]):
                    if 0 < y['a'] - x['b'] < 200: x['b'] = y['a']
        open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
