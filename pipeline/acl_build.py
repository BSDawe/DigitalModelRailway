"""The Atlantic Coast Line (Brendan's images, 29 Dec 2026; Official Guide, May 1948, pages 572 - 586), the Charleston & Western Carolina (page 589) and the Columbia, Newberry & Laurens, both its own, the Clinchfield (leased with the Louisville & Nashville), and short lines met by it: Georgia Northern, Georgia, Ashburn, Sylvester & Camilla, Albany & Northern, Atlantic & East Carolina, Apalachicola Northern, St. Marys, Mississippi & Alabama, Tennessee, Alabama & Georgia, Nelson & Albemarle, Atlantic & Western. Private repo scans/og1948_acl/, og1948_crr/, og1948_southeast_short/.
Transcribed by train in tools/acl_gen/tables1 - 3.txt, laid on lines by tools/acl_lines.py (timetables_acl/acl_*.csv, specs.json): gen.py, pts.py, make_lines.py, acl_lines.py. Track: acl_track.py (tools/acl_import.py, acl_hosts.py). The Coast Line's trains Washington - Richmond are rfp_build's. Run after rfp_build, wpr_build, nw_build, co_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, acl_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_acl'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(acl=('AC', 'Atlantic Coast Line', 'ACL', '7D2FA6', 'Atlantic Coast Line Railroad', _W + 'Atlantic_Coast_Line_Railroad'),
         cwc=('CWC', 'Charleston & Western Carolina', 'CHWC', '7D2FA6', 'Charleston & Western Carolina', _W + 'Charleston_and_Western_Carolina_Railway'),
         cnl=('CNL', 'Columbia, Newberry & Laurens', 'CNLR', '7D2FA6', 'Columbia, Newberry & Laurens', _W + 'Columbia,_Newberry_and_Laurens_Railroad'),
         cln=('CLN', 'Clinchfield', 'CLNF', '7A6A1E', 'Clinchfield', _W + 'Clinchfield_Railroad'),
         gnr=('GNR', 'Georgia Northern', 'GNRY', 'B0562A', 'Georgia Northern', _W + 'Georgia_Northern_Railway'),
         gas=('GAS', 'Georgia, Ashburn, Sylvester & Camilla', 'GASC', 'B0562A', 'Georgia, Ashburn, Sylvester & Camilla', _W + 'Georgia,_Ashburn,_Sylvester_and_Camilla_Railway'),
         aln=('ALN', 'Albany & Northern', 'ALBN', 'B0562A', 'Albany & Northern', _W + 'Albany_and_Northern_Railway'),
         aec=('AEC', 'Atlantic & East Carolina', 'AECR', '2B7A9B', 'Atlantic & East Carolina', _W + 'Atlantic_and_East_Carolina_Railway'),
         apn=('APN', 'Apalachicola Northern', 'APNR', '8F2F4A', 'Apalachicola Northern', _W + 'Apalachicola_Northern_Railroad'),
         stm=('STM', 'St. Marys Railroad', 'STMR', '4F7A2E', 'St. Marys Railroad', _W + 'St._Marys_Railroad'),
         mal=('MAL', 'Mississippi & Alabama', 'MSAL', '6A4FA3', 'Mississippi & Alabama', _W + 'Mississippi_and_Alabama_Railroad'),
         fec=('FEC', 'Florida East Coast', 'FEC', 'C4312F', 'Florida East Coast', _W + 'Florida_East_Coast_Railway'),
         tag=('TAG', 'Tennessee, Alabama & Georgia', 'TAGR', 'B8461F', 'Tennessee, Alabama & Georgia', _W + 'Tennessee,_Alabama_and_Georgia_Railway'),
         nal=('NAL', 'Nelson & Albemarle', 'NLAL', '3A7D7B', 'Nelson & Albemarle', _W + 'Nelson_and_Albemarle_Railway'),
         awn=('AWN', 'Atlantic & Western', 'ATWR', 'A3722A', 'Atlantic & Western', _W + 'Atlantic_and_Western_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx='ACLR' if r == 'acl' else ag)      # rfp_build has the trip ids ACL-n
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:acl'] = acl_track.graph; ab_lines.EXT_GRAPH['sk:acln'] = lambda: acl_track.graph('west')      # northbound into Broad Street Station, Richmond: the other side of its loop (counterclockwise, Brendan, 29 Dec 2026)
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L, way=''):
    fn = os.path.join('timetables_acl', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'] + way, rail=L['road'], graph='sk:acl' + way, legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] == 'acl' else ''), cols=[t['col'] for t in T['trains'] if (t['dir'] == 'up') == (way == 'n')] if loop(L) else None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
def loop(L): return 'Richmond (Broad Street Station)' in ' '.join(L['ends']) or L['ends'][0].startswith('Richmond')
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']] + [spec(L, 'n') for L in S['lines'] if loop(L)]
    if os.environ.get('ACL_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'acl_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
