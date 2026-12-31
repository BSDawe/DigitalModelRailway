"""The Missouri-Kansas-Texas, the Katy (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 704 - 710, tables of May 16, 1948), the Kansas City Southern with its Louisiana & Arkansas (page 714 and after, tables of June 22 and December 17, 1947), and the Nacogdoches & Southeastern, Louisiana & North West, Mississippi & Skuna Valley and Kansas, Oklahoma & Gulf. Private repo scans/og1948_mkt/, og1948_kcs/.
Transcribed by train in tools/mkt_gen/tables1 - 3.txt, laid on lines by tools/mkt_lines.py (timetables_mkt/mkt_*.csv, specs.json): gen.py, pts.py, make_lines.py, mkt_lines.py. Track: mkt_track.py (tools/mkt_import.py, mkt_hosts.py). Run after the steps whose stations it shares."""
import csv, json, os, re
import ab_lines, prr_build as P, mkt_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_mkt'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(mkt=('KT', 'Katy', 'MKT', '5E7D2A', 'Missouri-Kansas-Texas Lines', _W + 'Missouri%E2%80%93Kansas%E2%80%93Texas_Railroad'),
         kcs=('KCS', 'Kansas City Southern', 'KCS', 'D9730D', 'Kansas City Southern Railway', _W + 'Kansas_City_Southern_Railway'),
         lna=('LNA', 'Louisiana & Arkansas', 'LNA', 'D9730D', 'Louisiana & Arkansas Railway', _W + 'Louisiana_and_Arkansas_Railway'),
         nse=('NSE', 'Nacogdoches & Southeastern', 'NSE', '4F6D7A', 'Nacogdoches & Southeastern Railroad', 'https://www.tshaonline.org/handbook/entries/nacogdoches-and-southeastern-railroad'),
         lnw=('LNW', 'Louisiana & North West', 'LNW', '7A4FA0', 'Louisiana & North West Railroad', _W + 'Louisiana_and_North_West_Railroad'),
         msv=('MSV', 'Mississippi & Skuna Valley', 'MSV', 'B5560C', 'Mississippi & Skuna Valley Railroad', _W + 'Mississippi_and_Skuna_Valley_Railroad'),
         kog=('KOG', 'Kansas, Oklahoma & Gulf', 'KOG', '2C7A7B', 'Kansas, Oklahoma & Gulf Railway', _W + 'Kansas,_Oklahoma_and_Gulf_Railway'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:mkt'] = mkt_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_mkt', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:mkt', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] == 'mkt' else ''), cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('MKT_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'mkt_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
