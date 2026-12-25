"""The Chesapeake & Ohio (Brendan, 24 Dec 2026), Official Guide, May 1948 (his images, pages 484 - 493; private repo scans/og1948_co/), Tables 1 - 53 (no page 486), with the Pere Marquette District under its own label, transcribed in tools/co_gen/t*.txt and laid on
lines by tools/co_lines.py (timetables_co/co_*.csv, specs.json): tools/co_gen/gen.py, make_lines.py, then tools/co_lines.py. Track: co_track.py. Run after atsf_build, bo_build, prr_build, nw_build, wab_build, nyc_build, on_build, ic_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, co_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_co'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_U = 'https://en.wikipedia.org/wiki/Chesapeake_and_Ohio_Railway'
R = dict(co=('CO', 'Chesapeake & Ohio', 'CO', 'E8B400', 'Chesapeake and Ohio Railway', _U), pm=('PM', 'Pere Marquette', 'PM', 'E8B400', 'Pere Marquette District, Chesapeake and Ohio Railway', 'https://en.wikipedia.org/wiki/Pere_Marquette_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='co', agency=ag, color=col, pfx='CO')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:co'] = co_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_co', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:co', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Chesapeake & Ohio Railway{', Pere Marquette District' if L['road'] == 'pm' else ''}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('CO_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'co_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
        rp = os.path.join(HERE, 'gtfs', 'routes.txt'); rows = list(csv.reader(open(rp)))      # dark blue lettering on the yellow (Brendan, 25 Dec 2026)
        for r in rows:
            if re.match(r'CO_\d', r[0]): r[6 if r[5] == 'E8B400' else 7] = '16265C'
        with open(rp, 'w', newline='') as fh: csv.writer(fh, lineterminator='\n').writerows(rows)
