"""The Atchison, Topeka & Santa Fe system (Brendan, 24 Dec 2026), Official Guide, May 1948 (his images, pages 939 - ; private repo scans/og1948_atsf/), Tables 1 - 104, and the Ferrocarril Kansas City, Mexico y Oriente (Ojinaga - Chihuahua, La Junta - Creel, San Pedro - Topolobampo; his image and KMZs), transcribed in tools/atsf_gen/t*.txt and laid on lines by tools/atsf_lines.py
(timetables_atsf/atsf_*.csv, specs.json): tools/atsf_gen/gen.py, make_lines.py, then tools/atsf_lines.py. The Gulf, Colorado & Santa Fe and the Panhandle & Santa Fe, named in the timetable, have their own labels. Track: atsf_track.py. Run after up_build,
sp_build, milw_build, ssw_build, on_build, nkp_build (shared stations)."""
import csv, json, os, re
import ab_lines, prr_build as P, atsf_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_atsf'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_U = 'https://en.wikipedia.org/wiki/Atchison,_Topeka_and_Santa_Fe_Railway'
R = dict(atsf=('SF', 'Santa Fe', 'ATSF', '1F4E9C', 'Atchison, Topeka and Santa Fe Railway', _U), gcsf=('GF', 'Gulf, Colorado & Santa Fe', 'GCSF', '1F4E9C', 'Gulf, Colorado and Santa Fe Railway', 'https://en.wikipedia.org/wiki/Gulf,_Colorado_and_Santa_Fe_Railway'), psf=('PF', 'Panhandle & Santa Fe', 'PSF', '1F4E9C', 'Panhandle and Santa Fe Railway', _U),
         kcmo=('KO', 'Kansas City, México y Oriente', 'KCMO', '0E7F86', 'Ferrocarril Kansas City, México y Oriente', 'https://en.wikipedia.org/wiki/Kansas_City,_Mexico_and_Orient_Railway'))       # tools/kcmo_import.py; teal: Claude's pick
for r, (kind, label, ag, col, *_x) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own='kcmo' if r == 'kcmo' else 'atsf', agency=ag, color=col, pfx='KCMO' if r == 'kcmo' else 'ATSF')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:atsf'] = atsf_track.graph
def tab(b): return re.sub(r'^t0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_atsf', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Terminal Station|Union Station|Union Terminal)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    return dict(key=L['key'], rail=L['road'], graph='sk:atsf', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"Ferrocarril Kansas City, México y Oriente, Official Guide, May 1948 (table dated February 16, 1948)" if L['road'] == 'kcmo' else f"{R[L['road']][4].replace(' and ', ' & ')}, Official Guide, May 1948 (Table{'s' if len(t) > 1 else ''} {', '.join(t)})", cols=None, shift=-10800, tzrows=True, tznote=' Central, Mountain and Pacific Standard Time as printed, shown in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('ATSF_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'atsf_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u) in R.items():
                if not any(x[0] == a for x in rows): csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
