"""The Pennsylvania Railroad (Brendan, 22 Dec 2026: "we is doing the big'un"), Official Guide, May 1948, pages 270 - 341 (April 25, 1948; his images, private repo scans/og1948_prr/), transcribed in
timetables_prr/src. tools/prr_places.py lays the stations along the track by the printed miles, tools/prr_lines.py puts each train together from its division tables and lays the trains on lines
(timetables_prr/prr_*.csv, specs.json); this step draws them. Track: prr_track.py (Brendan's Mississippi Rails KMZ and traces).
The southern railways' trains New York - Washington (Table 20) bear their own railway's colour the whole way (Brendan, 22 Dec 2026): Atlantic Coast Line, Seaboard, Southern. The Pennsylvania-Reading Seashore Lines (pages 351 - 356, timetables_prsl/src) are built here too, with the New York - Atlantic City trains. Shown on the Pacific clock."""
import csv, json, os, re
import ab_lines, handoffs, prr_track
from ab_lines import build, trace, report
HERE = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(HERE, 'timetables_prr')
ab_lines.TZ_SHIFT['E'] = -10800
R = dict(prsl=('PS', 'Pennsylvania-Reading Seashore Lines', 'PRSL', '6E5A22', 'Pennsylvania-Reading Seashore Lines', 'https://en.wikipedia.org/wiki/Pennsylvania-Reading_Seashore_Lines'), prr=('PR', 'Pennsylvania', 'PRR', '7C3030', 'Pennsylvania Railroad', 'https://en.wikipedia.org/wiki/Pennsylvania_Railroad'), acl=('AC', 'Atlantic Coast Line', 'ACL', '7D2FA6', 'Atlantic Coast Line Railroad', 'https://en.wikipedia.org/wiki/Atlantic_Coast_Line_Railroad'),
         sal=('SL', 'Seaboard Air Line', 'SAL', '7F9A14', 'Seaboard Air Line Railroad', 'https://en.wikipedia.org/wiki/Seaboard_Air_Line_Railroad'), sou=('SR', 'Southern', 'SOU', '1E6B3A', 'Southern Railway', 'https://en.wikipedia.org/wiki/Southern_Railway_(U.S.)'))
S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_g0 = ab_lines.EXT_GID.get
class _G(dict):
    def get(self, k, d=None): return k[1].split('|')[1].split('~')[0] if '|' in k[1] else _g0(k, d)
ab_lines.EXT_GID = _G()
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='prsl' if r == 'prsl' else 'prr', agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:prr'] = prr_track.graph
ab_lines.IGNORE_DRAWN |= set(handoffs.HANDOFF) | set(handoffs.MID)
def spec(L):
    fn = os.path.join('timetables_prr', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    F = tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))); short = lambda x: re.sub(r' \((Pennsylvania|Union|Broad Street|Suburban|Fort Street|Union Terminal).*?\)$', '', x)
    tabs = ', '.join(sorted({re.sub(r'^0*(\d+).*', r'\1', b) for b in L['src'] if b[0] != 'p'}, key=int)); tp = ', '.join(sorted({re.sub(r'^p(\d+).*', r'\1', b) for b in L['src'] if b[0] == 'p'}, key=int))
    srcs = [f'{n_} (Table{"s" if "," in t_ else ""} {t_}, April 25, 1948)' for n_, t_ in (('Pennsylvania Railroad', tabs), ('Pennsylvania-Reading Seashore Lines', tp)) if t_]
    return dict(key=L['key'], rail=L['road'], graph='sk:prr', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}', src='Official Guide, May 1948: ' + '; '.join(srcs),
                cols=None, shift=-10800, tzrows=True, tznote=' Eastern Standard Time, shown in Pacific time, three hours earlier.', names={t['col']: t.get('name', '') for t in T['trains']}, notes={}, via=(), noplace=(), force=F, ends=True, realends=True)
def clean():
    """the station ids carried in the names come off again"""
    vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp))
    for L in V['lines']:
        if re.match(r'(prr|prsl|lirr|rdg|rbo|cnj|bo|erie|nw|nkp|atsf|co|ri|sou|cbq|ndm|ln|nc|wpr|acl|cnw|sal|gmo|cga|slsf|mkt|mp|tp|cei|slr|cgw|mstl)_\d', L['key']):
            for s in L['stations']: s['name'] = s['name'].split('|')[0]
    open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
    for f in ('stops.txt', 'trips.txt', 'routes.txt'):
        p = os.path.join(HERE, 'gtfs', f); s = open(p, newline='').read(); open(p, 'w', newline='').write(re.sub(r'\|[A-Z0-9_~]+', '', s))
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines'] if re.fullmatch(os.environ.get('PRR_ONLY', '.*'), L['key'])]
    if os.environ.get('PRR_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'(prr|prsl)_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
