"""The Central Railroad of New Jersey (Brendan, 23 Dec 2026), Official Guide, May 1948, pages 375 - 382 (April 25, 1948; his images, private repo scans/og1948_cnj/), transcribed in timetables_cnj/src and laid
on lines by tools/cnj_lines.py (timetables_cnj/cnj_*.csv, specs.json). Perth Amboy - Bay Head Junction is the New York & Long Branch, joint with the Pennsylvania (own union). Track: cnj_track.py. Shares
stations with the Reading (Allentown, Communipaw ...), the Lehigh Valley (Bethlehem) and the Pennsylvania (the Long Branch line). Run after rdg_build."""
import csv, json, os, re
import ab_lines, prr_build as P, cnj_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_cnj'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(cnj=('CJ', 'Jersey Central', 'CNJ', '2456B8', 'Central Railroad Company of New Jersey', 'https://en.wikipedia.org/wiki/Central_Railroad_of_New_Jersey'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='cnj', agency=ag, color=col, pfx='CNJ')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:cnj'] = cnj_track.graph
TAB = {'01p': '1', '01s': '1', '02n': '2', '02m': '2', '02k': '2', '02l': '2', '13n': '13', '13k': '13', '14w': '14'}
def spec(L):
    fn = os.path.join('timetables_cnj', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Broad Street)\)$', '', x); t = sorted({TAB.get(b, str(int(re.sub(r'\D', '', b)))) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:cnj', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Central Railroad Company of New Jersey, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)}, April 25, 1948)", cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time, shown in Pacific time, three hours earlier.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('CNJ_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'cnj_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
