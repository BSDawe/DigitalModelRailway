"""The Chicago & North Western System with the Chicago, St. Paul, Minneapolis & Omaha (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 798 - 819). Private repo scans/og1948_cnw/.
Transcribed by train in tools/cnw_gen/tables1 - 8.txt, laid on lines by tools/cnw_lines.py (timetables_cnw/cnw_*.csv, specs.json): gen.py, pts.py, make_lines.py, cnw_lines.py. Track: cnw_track.py (tools/cnw_sys_import.py, cnw_hosts.py).
The Union Pacific's trains Chicago - Omaha are here (joined at Omaha Union Station) and the Mountaineer to Minneapolis. Run after up_build, sk_build, cbq_build, milw_build, ri_build, gnmw_build, wab_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, cnw_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_cnw'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
NAME = 'Chicago & North Western'
ab_lines.RAILS['cnw'] = dict(kind='x', label=NAME, own='cnw', agency='CNW', color='5C6E1A', pfx='CNW')
ab_lines.EXT_PLACE['cnw'] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:cnws'] = cnw_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_cnw', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Milwaukee Station)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail='cnw', graph='sk:cnws', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short='CNW', label=NAME, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{NAME}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Central and Mountain Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('CNW_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'cnw_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        if not any(x[0] == 'CNW' for x in rows):
            with open(ap, 'a', newline='') as fh: csv.writer(fh).writerow(['CNW', NAME, 'https://en.wikipedia.org/wiki/Chicago_and_North_Western_Transportation_Company', 'America/Vancouver', 'en', ''])
