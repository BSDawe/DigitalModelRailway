"""The Southern Railway System (Brendan, 27 Dec 2026), Official Guide, May 1948 (his images, pages 513 - 526; private repo scans/og1948_southern/), Tables 1 - 98, with the subsidiaries of page 526, the Danville & Western and the Blue Ridge, under their own labels. The Alabama Great Southern,
the Cincinnati, New Orleans & Texas Pacific, the New Orleans & Northeastern and the Georgia Southern & Florida, named beside the tables of page 519 - 521, run through trains with the rest and bear the Southern's name. Transcribed by train in tools/sou_gen/tables*.txt, laid on lines by
tools/sou_lines.py (timetables_sou/sou_*.csv, specs.json): tools/sou_gen/gen.py, make_lines.py, then tools/sou_lines.py. Track: sou_track.py. Run after co_build, nw_build, prr_build, bo_build, ic_build, ssw_build, ri_build, cofg_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, sou_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_sou'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_U = 'https://en.wikipedia.org/wiki/Southern_Railway_(U.S.)'
R = dict(sou=('SR', 'Southern', 'SOU', '1E6B3A', 'Southern Railway', _U), dw=('DV', 'Danville & Western', 'DW', '1E6B3A', 'Danville and Western Railway', 'https://en.wikipedia.org/wiki/Danville_and_Western_Railway'),
         brr=('BZ', 'Blue Ridge', 'BRRY', '1E6B3A', 'Blue Ridge Railway', 'https://en.wikipedia.org/wiki/Blue_Ridge_Railway_(1901%E2%80%931951)'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='sou', agency=ag, color=col, pfx='SOU')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:sou'] = sou_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_sou', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:sou', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4].replace(' and ', ' & ')}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('SOU_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'sou_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
