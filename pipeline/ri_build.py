"""The Rock Island system (Brendan, 26 Dec 2026), Official Guide, May 1948 (his images, pages 920 - 931; private repo scans/og1948_rock_island/), Tables 1 - 54, and the Burlington-Rock Island (Table 57; owned half and half with the Burlington), transcribed in tools/ri_gen/
(timetables_ri/ri_*.csv, specs.json): tools/ri_gen/gen.py, make_lines.py, then tools/ri_lines.py. Livery: the sky blue of the late "Route Rock" (Brendan), not the red, which was too near the S.P.'s. Track: ri_track.py. Run after atsf_build and the others with shared stations."""
import csv, json, os, re
import ab_lines, prr_build as P, ri_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_ri'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
R = dict(ri=('RK', 'Rock Island', 'RI', '3FA9DC', 'Chicago, Rock Island and Pacific Railroad', 'https://en.wikipedia.org/wiki/Chicago,_Rock_Island_and_Pacific_Railroad'), bri=('BK', 'Burlington-Rock Island', 'BRI', '3FA9DC', 'Burlington-Rock Island Railroad', 'https://en.wikipedia.org/wiki/Trinity_and_Brazos_Valley_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='rock', agency=ag, color=col, pfx='RI')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:ri'] = ri_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_ri', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:ri', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4].replace(' and ', ' & ')}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Central, Mountain and Pacific Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('RI_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'ri_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        # track of its own beside another railway's, hidden by the 20 m rule: drawn once (Brendan, 26 Dec 2026: beside the N.Y.C. into La Salle Street); at Des Moines beside the Fort Dodge's
        V = json.load(open(vp))
        for key, (x0, x1, y0, y1) in (('ri_002', (-87.64, -87.62, 41.77, 41.88)), ('ri_001', (-93.59, -93.57, 41.58, 41.64))):
            L = next(l for l in V['lines'] if l['key'] == key); C = [p[2] for p in L['route'] if x0 < p[0] < x1 and y0 < p[1] < y1]; a, b = min(C), max(C); new = []
            for s in L['segments']:
                if s['owner'] != 'none' or s['b'] <= a or s['a'] >= b: new.append(s); continue
                if s['a'] < a: new.append(dict(s, b=a))
                if s['b'] > b: new.append(dict(s, a=b))
            L['segments'] = new
        open(vp, 'w').write(json.dumps(V, separators=(',', ':')))
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
