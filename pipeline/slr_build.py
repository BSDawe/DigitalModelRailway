"""Short lines, second lot (Brendan's images, 30 Dec 2026; Official Guide, May 1948). Private repo scans/og1948_slr/.
Transcribed by train in tools/slr_gen/tables1.txt, laid on lines by tools/slr_lines.py (timetables_slr/slr_*.csv, specs.json): gen.py, pts.py, make_lines.py, slr_lines.py. Track: slr_track.py (tools/slr_import.py, slr_hosts.py). Run after the steps whose stations it shares."""
import csv, json, os, re
import ab_lines, prr_build as P, slr_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_slr'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(els=('ES', 'Escanaba & Lake Superior', 'ELS', 'A8541C', 'Escanaba & Lake Superior Railroad', _W + 'Escanaba_and_Lake_Superior_Railroad'),
         mtw=('MW', 'Montana Western', 'MTW', '5A6B2C', 'Montana Western Railway', 'https://bsdawe.github.io/DigitalModelRailway/'),
         ris=('RX', 'Rock Island Southern', 'RIS', '8A3F6B', 'Rock Island Southern Railway', _W + 'Rock_Island_Southern_Railway'),
         wfs=('WF', 'Wichita Falls & Southern', 'WFS', '2D6F8E', 'Wichita Falls & Southern Railroad', _W + 'Wichita_Falls_and_Southern_Railroad'),
         rsp=('RO', 'Roscoe, Snyder & Pacific', 'RSP', '9B2F2F', 'Roscoe, Snyder & Pacific Railway', _W + 'Roscoe,_Snyder_and_Pacific_Railway'),
         dnr=('DN', 'Dardanelle & Russellville', 'DR', '7A5230', 'Dardanelle & Russellville Railroad', _W + 'Dardanelle_and_Russellville_Railroad'),
         edw=('EW', 'El Dorado & Wesson', 'EDW', '3F7A52', 'El Dorado & Wesson Railway', 'https://bsdawe.github.io/DigitalModelRailway/'),
         mcs=('MK', 'Moscow, Camden & San Augustine', 'MCSA', '6A5A9C', 'Moscow, Camden & San Augustine Railroad', 'https://bsdawe.github.io/DigitalModelRailway/'),
         apa=('AP', 'Apache', 'APACHE', 'B04A32', 'Apache Railway', _W + 'Apache_Railway'),
         pmt=('PP', 'Paris & Mt. Pleasant', 'PMTP', '2F6E8A', 'Paris & Mt. Pleasant Railroad', 'https://bsdawe.github.io/DigitalModelRailway/'),
         toe=('TE', 'Texas, Oklahoma & Eastern', 'TOE', '54702A', 'Texas, Oklahoma & Eastern Railroad', _W + 'Texas,_Oklahoma_and_Eastern_Railroad'),
         dqe=('DQ', 'De Queen & Eastern', 'DQE', '54702A', 'De Queen & Eastern Railroad', _W + 'De_Queen_and_Eastern_Railroad'),
         nez=('NZ', 'Nezperce', 'NEZPERCE', '7D4B8C', 'Nezperce Railroad', 'https://bsdawe.github.io/DigitalModelRailway/'),
         wbt=('WT', 'Waco, Beaumont, Trinity & Sabine', 'WBTS', '94642A', 'Waco, Beaumont, Trinity & Sabine Railway', 'https://bsdawe.github.io/DigitalModelRailway/'),
         fom=('FO', 'Western Railway of Mexico', 'WOFM', '3B7F7A', 'Western Railway of Mexico', 'https://bsdawe.github.io/DigitalModelRailway/'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:slr'] = slr_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_slr', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({'8' if tab(b) == '9' else tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:slr', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948", cols=None, shift=-10800, tzrows=True, tznote=' Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('SLR_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'slr_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
