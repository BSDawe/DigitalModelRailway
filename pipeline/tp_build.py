"""The Texas & Pacific (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 759 - 765) with the Angelina & Neches River, the Warren & Ouachita Valley, the Manitou & Pike's Peak, the Ferdinand and the Louisville, New Albany & Corydon. Private repo scans/og1948_tp/.
Transcribed by train in tools/tp_gen/tables1 - 2.txt, laid on lines by tools/tp_lines.py (timetables_tp/tp_*.csv, specs.json): gen.py, pts.py, make_lines.py, tp_lines.py. Track: tp_track.py (tools/tp_import.py, tp_hosts.py). Run after the steps whose stations it shares."""
import csv, json, os, re
import ab_lines, prr_build as P, tp_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_tp'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(tp=('TX', 'Texas & Pacific', 'TP', '3A78C2', 'Texas & Pacific Railway', _W + 'Texas_and_Pacific_Railway'),      # in the Missouri Pacific's blue: it held most of the stock
         anr=('AV', 'Angelina & Neches River', 'ANR', '8A6420', 'Angelina & Neches River Railroad', _W + 'Angelina_and_Neches_River_Railroad'),
         wov=('OV', 'Warren & Ouachita Valley', 'WOV', '2F7D6D', 'Warren & Ouachita Valley Railway', _W + 'Warren_and_Ouachita_Valley_Railway'),
         mpp=('PK', "Manitou & Pike's Peak", 'MPP', 'A3442C', "Manitou & Pike's Peak Railway", _W + 'Manitou_and_Pikes_Peak_Railway'),
         fer=('FE', 'Ferdinand', 'FER', '6D4F94', 'Ferdinand Railroad', _W + 'Ferdinand_Railroad'),
         lnac=('LC', 'Louisville, New Albany & Corydon', 'LNAC', '4F7340', 'Louisville, New Albany & Corydon Railroad', _W + 'Louisville,_New_Albany_and_Corydon_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:tp'] = tp_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
CAR = {'7': 'Through cars for Los Angeles go on from El Paso in the Southern Pacific\'s No. 1.', '11': 'From New Orleans as No. 21. Through cars for Los Angeles go on from El Paso in the Southern Pacific\'s No. 43.', '21': 'Goes on from Marshall to El Paso as No. 11.',
       '2': 'Brings cars from Los Angeles, by the Southern Pacific\'s No. 44 to El Paso.', '8': 'Brings cars from Los Angeles, by the Southern Pacific\'s No. 2 to El Paso.'}      # Guide pages 759, 762; the trains keep their own ends (Brendan, 31 Dec 2026)
def spec(L):
    fn = os.path.join('timetables_tp', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:tp', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] == 'tp' else ''), cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={x['col']: (x.get('note', '').strip() + ' ' + CAR[str(x['num'])]).strip() for x in T['trains'] if L['road'] == 'tp' and str(x['num']) in CAR}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('TP_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'tp_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
