"""Mexico (Brendan, 28 Dec 2026), Official Guide, May 1948 (his images, pages 1181 - 1186 and the short lines; private repo scans/og1948_mexico/): the National Railways of Mexico, Tables 1 - 49, with the Tehuantepec National (12) and the Veracruz to Alvarado (14), the Mexican Railway, the Mexico North-Western, the Mexican Northern,
the Camargo & Western, the Coahuila & Zacatecas and the Minatitlan al Carmen, each in its own colour although the government had most of them by 1948 (Brendan). The National's tables carry dates of their own, 1935 - 1948, used as printed, the date in the source. Transcribed by train in tools/ndm_gen/tables*.txt, laid on lines by tools/ndm_lines.py
(timetables_ndm/ndm_*.csv, specs.json). Track: ndm_track.py (MexList). Run after the railways it shares stations with (steps.json)."""
import csv, json, os, re
import ab_lines, prr_build as P, ndm_track
from ab_lines import build, trace, report
HERE = P.HERE; D = os.path.join(HERE, 'timetables_ndm'); S = json.load(open(os.path.join(D, 'specs.json'))); ST = S['stations']
_W = 'https://en.wikipedia.org/wiki/'
R = dict(ndm=('XN', 'National Railways of Mexico', 'NDM', '006847', 'National Railways of Mexico', _W + 'Ferrocarriles_Nacionales_de_México', 'ndem'),
         fcm=('XF', 'Mexican Railway', 'FCM', '66023C', 'Mexican Railway (Ferrocarril Mexicano)', _W + 'Mexican_Railway', 'fcm'),
         mnw=('XW', 'Mexico North-Western', 'MNW', 'A8660F', 'Mexico North-Western Railway', _W + 'Mexico_North_Western_Railway', 'mnw'),
         tnr=('XT', 'Tehuantepec National', 'TNR', '0B6E8C', 'Tehuantepec National Railway', _W + 'Tehuantepec_Railway', 'tnr'),
         valv=('XV', 'Veracruz to Alvarado', 'VYA', 'B8407A', 'Veracruz to Alvarado Railway', _W + 'Rail_transport_in_Mexico', 'valv'),
         mxn=('XX', 'Mexican Northern', 'MXN', '3B5FA0', 'Mexican Northern Railway', _W + 'Mexican_Northern_Railway', 'mxn'),
         cyz=('XZ', 'Coahuila & Zacatecas', 'CYZ', '7A5230', 'Coahuila and Zacatecas Railway', _W + 'Rail_transport_in_Mexico', 'cyz'),
         cow=('XG', 'Camargo & Western', 'CYO', '5F7A1F', 'Camargo and Western Railway', _W + 'Rail_transport_in_Mexico', 'cow'),
         mac=('XM', 'Minatitlan al Carmen', 'MAC', 'C0501C', 'Ferrocarril de Minatitlán al Carmen', _W + 'Rail_transport_in_Mexico', 'mac'))
for r, (kind, label, ag, col, _n, _u, own) in R.items():
    ab_lines.RAILS[r] = dict(kind=kind, label=label, own=own, agency=ag, color=col, pfx='NDM')
    ab_lines.EXT_PLACE[r] = lambda name, own=None: (*ST[name.split('|')[1]]['p'], 'hand', 900)
ab_lines.EXT_GRAPH['sk:ndm'] = ndm_track.graph
TITLE = {}                                                       # table key -> its own title, with its date
for i in '1234':
    k = None
    for l in open(os.path.join(HERE, 'tools', 'ndm_gen', f'tables{i}.txt')):
        if l.startswith('= '): k = l[2:].split()[0].lower(); TITLE[k] = l
def date(b):
    k = re.sub(r'^([a-z])0*', r'\1', b).replace('_', '')
    m = re.findall(r'\(([^()]*\d{4})\)', TITLE.get(k, '')); return m[-1] if m else ''
def tab(b): return re.sub(r'^[a-z]0*(\d+).*', r'\1', b)
def spec(L):
    fn = os.path.join('timetables_ndm', L['key'] + '.csv'); T = ab_lines.ab_table.load(os.path.join(HERE, fn)); n = [r['station'] for r in T['rows']]; e = L['ends']; kind, label, ag, *_x = R[L['road']]
    short = lambda x: re.sub(r' \((Buenavista Station|San Lazaro Station|Union Station|North-Western)\)$', '', x); t = sorted({tab(b) for b in L['src']}, key=int)
    ds = sorted({(int(tab(b)), date(b)) for b in L['src']}); w = ', '.join(f'{a} ({d})' if d else str(a) for a, d in dict.fromkeys(ds)); own_t = L['road'] in ('ndm', 'tnr', 'valv')
    return dict(key=L['key'], rail=L['road'], graph='sk:ndm', legs=[dict(csv=fn)], dirs=['to ' + short(e[1]), 'to ' + short(e[0])], short=ag, label=label, long=f'{short(e[0])} – {short(e[1])}',
                src=f"{'National Railways of Mexico' if own_t else R[L['road']][4].replace(' and ', ' & ')}, Official Guide, May 1948" + (f" (Table{'s' if len(t) > 1 else ''} {w}, the dates printed over them)" if own_t and '(' in w else f" (Table{'s' if len(t) > 1 else ''} {w})" if own_t else ''), cols=None, shift=-10800, tzrows=True, tznote=' Central Standard Time as printed, shown two hours earlier, in Pacific time.',
                names={x['col']: x.get('name', '') for x in T['trains']}, notes={}, via=(), noplace=(), force=tuple(x for a, b in zip(n, n[1:]) for x in ((a, b), (b, a))), ends=True, realends=True)
if __name__ == '__main__':
    LS = [spec(L) for L in S['lines']]
    if os.environ.get('NDM_DRY'):
        for s in LS: rows, trains, pieces = trace(s); report(s, rows, pieces)
    else:
        vp = os.path.join(HERE, 'viz_data.json'); V = json.load(open(vp)); V['lines'] = [L for L in V['lines'] if not re.match(r'ndm_\d', L['key'])]
        open(vp, 'w').write(json.dumps(V, separators=(',', ':'))); build(LS); P.clean()
        ap = os.path.join(HERE, 'gtfs', 'agency.txt'); rows = [r for r in csv.reader(open(ap)) if r]
        with open(ap, 'a', newline='') as fh:
            for r, (_k, _l, a, _c, nm, u, _o) in R.items():
                if not any(x[0] == a for x in rows): rows.append([a]); csv.writer(fh).writerow([a, nm, u, 'America/Vancouver', 'en', ''])
