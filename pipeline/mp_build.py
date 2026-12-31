"""The Missouri Pacific Lines (Brendan's images, 30 Dec 2026; Official Guide, May 1948, pages 736 - 750): the Missouri Pacific, the International-Great Northern, the Gulf Coast Lines, the San Antonio, Uvalde & Gulf; its Missouri-Illinois (page 753) and Doniphan, Kensett & Searcy; the Rio Grande Southern. Private repo scans/og1948_mp/.
Transcribed by train in tools/mp_gen/tables1 - 3.txt, laid on lines by tools/mp_lines.py (timetables_mp/mp_*.csv, specs.json): gen.py, pts.py, make_lines.py, mp_lines.py. Track: mp_track.py (tools/mp_import.py, mp_hosts.py). Run after the steps whose stations it shares. The Texas & Pacific's stretches (Texarkana - Longview, Alexandria - New Orleans) wait for its own pages."""
import csv, json, os, re
import ab_lines, prr_build as P, mp_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_mp'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(mp=('MZ', 'Missouri Pacific', 'MP', '3A78C2', 'Missouri Pacific Lines', _W + 'Missouri_Pacific_Railroad'),
         mi=('MJ', 'Missouri-Illinois', 'MI', '3A78C2', 'Missouri-Illinois Railroad', _W + 'Missouri-Illinois_Railroad'),
         bslw=('BW', 'Beaumont, Sour Lake & Western', 'BSLW', '3A78C2', 'Beaumont, Sour Lake & Western Railway (Missouri Pacific Lines)', _W + 'Beaumont,_Sour_Lake_and_Western_Railway'),      # the Houston North Shore's interurban, under its lessee's name (Brendan, 30 Dec 2026)
         dks=('DJ', 'Doniphan, Kensett & Searcy', 'DKS', '3A78C2', 'Doniphan, Kensett & Searcy Railway', _W + 'Doniphan,_Kensett_and_Searcy_Railway'),
         rgs=('RS', 'Rio Grande Southern', 'RGS', '2F6F4F', 'Rio Grande Southern Railroad', _W + 'Rio_Grande_Southern_Railroad'))
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=r, agency=ag, color=col, pfx=ag)
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:mp'] = mp_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_mp', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Main Street Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:mp', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{R[L['road']][4]}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {', '.join(t)})" if L['road'] in ('mp', 'bslw') else ''), cols=None, shift=-10800, tzrows=True, tznote=' Eastern and Central Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={x['col']: "The Houston North Shore's electric line, leased to the Beaumont, Sour Lake & Western, a Missouri Pacific subsidiary. Four trains in all; the times between are estimated from the printed hour and a half a run." for x in T['trains']} if L['road'] == 'bslw' else {}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('MP_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'mp_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
