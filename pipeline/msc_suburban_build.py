"""Montreal & Southern Counties, Suburban Division (Brendan, 14 Dec 2026).
Sources:
- Official Guide, May 1948 (schedule of April 25, 1948), under the M&SC interurban table: "Twenty-minute service connects Montreal, St. Lambert and Montreal South; also
  twenty and forty minute service to Greenfield Park and Mackayville" (private repo scans/og1948_cnq/msc_interurban.png).
- The gaps (hours, departures by day, where the cars turn) from the M&SC public timetable of April 1951 (Rolly Martin Country, D. J. Gagnon, 19 Feb 2022:
  https://rollymartincountry.blogspot.com/2022/02/nyc-m-public-timetables-1924-1951.html; Brendan's image, private repo scans/msc_1951/msc_suburban_1951.png), used as a
  stand-in for 1948 (Brendan: "we can use that to fill in the gaps"). It gives departures from the end points only (weekdays, Saturdays, Sundays).
  The 1951 folder has Mackayville every 20 minutes all day; the 1948 Guide's "twenty and forty minute service" may mean fewer Mackayville cars in 1948 (not modelled).
Reading (Claude):
- Montreal - St. Lambert - Montreal South: every listed Montreal departure runs to Montreal South (daily except Sunday; a Sunday list); the St. Lambert starts run from there.
- Greenfield Park - Mackayville: through cars Montreal - Mackayville outside the hours the folder says "will transfer at East End"; inside them, a shuttle East End - Mackayville
  meets the Montreal - Montreal South car at East End (outbound: the Montreal departure + 15 min; inbound: the listed Mackayville departure, to East End only).
- Mackayville (Cote Noire Road) - Mackayville (Elizabeth Street): the weekday and Saturday shuttle, as printed (including the folder's 4.29, 4.46, 4.39 order).
- Times: only the end-point departures are printed; the rest estimated (shown est.): Montreal - West End 4, - East End 15 (the interurban's time), - St. Lambert 17, - Elm Street 18,
  - Montreal South 25 min (fits the 20-minute cycle with a short layover); East End - Ranelagh 3, - Greenfield Park 6, - Cote Noire Road 9, - Mackayville 10 min (the shuttle
  turns in time for the next 20-minute departure); Cote Noire Road - Elizabeth Street 3 min. Times after midnight belong to the evening's service day.
- All stops (every stop in the KMZ on the routes); streetcars, shown as unnumbered cars ("Car").
Track: Brendan's M&SC KMZ (traces/quebec/msc.kmz): the routes are shortest paths over its lines between the stops (the Montreal South loop and the Mackayville loop joined to
the line at their nearest points, 51 and 55 m). Shared with the interurban (onmsc001) Montreal - East End - Cote Noire Road - Elizabeth Street: drawn once (owner none there)."""
import csv, glob, json, math, os, re, zipfile, io
import networkx as nx
HERE = os.path.dirname(os.path.abspath(__file__))
GT = os.path.join(HERE, 'gtfs')
def m(a, b): return math.hypot((a[0] - b[0]) * 78000.0, (a[1] - b[1]) * 111100.0)
with zipfile.ZipFile(os.path.join(HERE, 'traces', 'quebec', 'msc.kmz')) as z:
    K = z.read(next(n for n in z.namelist() if n.endswith('.kml'))).decode('utf-8')
lines, pts = [], {}
for pm in re.findall(r'<Placemark>(.*?)</Placemark>', K, re.S):
    n = re.search(r'<name>(.*?)</name>', pm, re.S); n = n.group(1).strip() if n else ''
    cs = re.search(r'<coordinates>(.*?)</coordinates>', pm, re.S)
    if not cs: continue
    c = [tuple(map(float, x.split(',')[:2])) for x in cs.group(1).split()]
    if '<LineString' in pm: lines.append(c)
    else: pts[n] = c[0]
G = nx.Graph()
for L in lines:
    for i in range(len(L) - 1): G.add_edge(L[i], L[i + 1], w=m(L[i], L[i + 1]))
nodes = list(G.nodes)
def nearest(p, pool): return min(pool, key=lambda q: m(p, q))
for L in lines:                                   # tie piece ends to track within 40 m
    for e in (L[0], L[-1]):
        for q in nodes:
            if q != e and m(e, q) < 40 and not G.has_edge(e, q): G.add_edge(e, q, w=m(e, q) + 5)
main = max(nx.connected_components(G), key=len)
for comp in list(nx.connected_components(G)):     # loose loops (Montreal South, Mackayville) joined at their nearest point, if within 250 m
    if main & comp: continue
    d, p, q = min((m(p, nearest(p, main)), p, nearest(p, main)) for p in comp)
    if d < 250: G.add_edge(p, q, w=d * 1.5)
KMZ = {'Montreal': 'Gare Montreal station', 'West End': 'Gare West End station', 'East End': 'Gare East End station', 'St. Lambert': 'Gare Saint-Lambert station',
       'Elm Street': 'Arreter Rue Elm street stop', 'Montreal South': 'Montreal Sud', 'Ranelagh': 'Arrêter Ranelagh stop', 'Greenfield Park': 'Arrêter Greenfield Parc stop',
       'Cote Noire Road': 'Arrêter Cote Noire stop', 'Mackayville': 'Arrêter Mackayville stop', 'Elizabeth Street': 'Arrêter Chemin Elizabeth street stop'}
SNAP = {k: nearest(pts[n], nodes) for k, n in KMZ.items()}
GID = {'Montreal': 'MSC_MONTREAL', 'East End': 'MSC_EAST_END'}           # the interurban's stations, shared
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
INTER = next(L for L in vd['lines'] if L['key'] == 'onmsc001')
IST = {s['gid']: s for s in INTER['stations']}
def build_route(seq):
    P = []
    for a, b in zip(seq, seq[1:]):
        p = nx.shortest_path(G, SNAP[a], SNAP[b], weight='w'); P += p if not P else p[1:]
    R, d = [], 0.0
    for i, p in enumerate(P):
        if i: d += m(P[i - 1], p)
        R.append([p[0], p[1], round(d, 1)])
    return P, R
from bisect import bisect_left
def near_inter(p):
    best = 9e9
    for a, b in zip(INTER['route'], INTER['route'][1:]):
        if abs(a[1] - p[1]) > 0.01 and abs(b[1] - p[1]) > 0.01: continue
        dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((p[0] - a[0]) * dx + (p[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1e-18)))
        best = min(best, m(p, (a[0] + t * dx, a[1] + t * dy)))
    return best
def segments(R):
    shared = [near_inter(p) < 25 for p in R]
    out, cur = [], None
    for i in range(len(R) - 1):
        own = 'none' if shared[i] and shared[i + 1] else 'msc'
        if cur and cur['owner'] == own: cur['b'] = R[i + 1][2]
        else: cur = dict(owner=own, a=R[i][2], b=R[i + 1][2]); out.append(cur)
    return out
def stations_for(seq, P, R):
    out = []
    for k in seq:
        i = P.index(SNAP[k]); gid = GID.get(k) or 'MSC_' + re.sub(r'[^A-Z]+', '_', k.upper()).strip('_')
        note = (IST[gid].get('note') if gid in IST else None) or "Montreal & Southern Counties, Suburban Division (stop from Brendan's M&SC KMZ)"
        name = IST[gid]['name'] if gid in IST else k
        out.append(dict(name=name, chain=R[i][2], lon=round(R[i][0], 6), lat=round(R[i][1], 6), mile=round(R[i][2] / 1609.34, 2),
                        principal=k in ('Montreal', 'East End', 'St. Lambert', 'Montreal South', 'Greenfield Park', 'Mackayville'), gid=gid, note=note))
    return out
SHIFT = -3 * 3600
def tm(x, ap, night=False):
    h, mm = map(int, x.split('.')); h = h % 12 + (12 if ap == 'p' else 0)
    return (h + (24 if night else 0)) * 3600 + mm * 60
def every(a, b, ap_a, ap_b, step=20):
    t, e, out = tm(a, ap_a), tm(b, ap_b), []
    while t <= e: out.append(t); t += step * 60
    return out
def T(x, ap='a'): return tm(x, ap)
def N(x): return tm(x, 'a', True)            # after midnight: the evening's service day
def hm(s): s %= 86400; h, mm = divmod(s // 60, 60); return f"{(h - 1) % 12 + 1}.{mm:02d} {'a.m.' if h < 12 else 'p.m.'}"
SRC = ("Montreal & Southern Counties Suburban Division: Official Guide May 1948 (frequency); departures, hours and turns from the M&SC public timetable of April 1951 "
       "(Rolly Martin Country / D. J. Gagnon), a stand-in for 1948; intermediate times estimated")
DAYS = {'wk': ('W_1111100', 'Monday to Friday'), 'sat': ('W_0000010', 'Saturday'), 'sun': ('W_0000001', 'Sunday'), 'xsun': ('W_1111110', 'daily except Sunday')}
def trip(line, tid, svc, d, stops, note):
    return dict(id=tid, num='Car', name='', svc=DAYS[svc][0], dir=d, stops=stops, note=note + ' ' + DAYS[svc][1] + '. From the M&SC timetable of April 1951 (a stand-in for 1948); '
                'only the end-point departure is printed, the other times estimated. Shown in Pacific time: three hours earlier than the Eastern time.')
LINES = []
# --- Montreal - St. Lambert - Montreal South
SEQ = ['Montreal', 'West End', 'East End', 'St. Lambert', 'Elm Street', 'Montreal South']
P, R = build_route(SEQ); ST = stations_for(SEQ, P, R)
OUT = [0, 4, 15, 17, 18, 25]; INB = [0, 7, 8, 10, 21, 25]          # minutes; INB from Montreal South: MS, Elm, St. L, East End, West End, Montreal
trips = []
def run(svc, d, start_idx, t0, n, last=None, tag=''):
    if d == 0:
        idx = list(range(start_idx, len(SEQ))); off = [OUT[i] - OUT[start_idx] for i in idx]
    else:
        idx = list(range(len(SEQ) - 1, -1, -1)); off = INB[:]
        if start_idx is not None: idx, off = [5 - i for i in range(start_idx, 6)], [INB[i] - INB[start_idx] for i in range(start_idx, 6)]
        if last is not None: k = idx.index(last) + 1; idx, off = idx[:k], off[:k]
    stops = [[i, t0 + o * 60 + SHIFT, t0 + o * 60 + SHIFT, 1 if j == 0 else 0] for j, (i, o) in enumerate(zip(idx, off))]
    a, b = ST[idx[0]]['name'], ST[idx[-1]]['name']
    trips.append(trip('sl', f'MSCS-SL{"OI"[d]}-{svc}-{n}{tag}', svc, d, stops, f'Suburban car {a} {hm(t0)} (as printed) to {b}{" (estimated " + hm(t0 + off[-1] * 60) + ")" if off[-1] else ""}.'))
MON = [T('4.57')] + every('5.17', '7.57', 'a', 'a') + every('8.20', '11.40', 'a', 'p') + [N('12.01'), N('12.30')]
MSUN = every('6.37', '7.57', 'a', 'a') + every('8.20', '11.40', 'a', 'p') + [N('12.01'), N('12.30')]
for n, t in enumerate([T('4.37'), T('4.57')]): run('xsun', 0, 3, t, f's{n}')
for n, t in enumerate(MON): run('xsun', 0, 0, t, n)
for n, t in enumerate([T('5.57'), T('6.37')]): run('sun', 0, 3, t, f's{n}')
for n, t in enumerate(MSUN): run('sun', 0, 0, t, n)
for svc, first in (('xsun', [T('4.47')]), ('sun', [T('6.07'), T('6.47')])):
    ms = first + every(('5.07' if svc == 'xsun' else '7.07'), '11.27', 'a', 'p')
    for n, t in enumerate(ms): run(svc, 1, None, t, n)
    run(svc, 1, 2, T('4.37') if svc == 'xsun' else T('6.37'), 'stl')                # from St. Lambert to Montreal
    run(svc, 1, None, tm('11.47', 'p'), 'l1', last=3); run(svc, 1, None, N('12.07'), 'l2')
    run(svc, 1, None, N('12.27'), 'l3', last=3); run(svc, 1, None, N('12.53'), 'l4', last=3)
LINES.append(dict(key='mscssl', kind='M', label='Montreal & Southern Counties (CN electric)', mainline=True, owner='msc', src=SRC,
                  long='Montreal – St. Lambert – Montreal South (Suburban Division)', route=R, stations=ST, dirLabels=['to Montreal South', 'to Montreal'],
                  segments=segments(R), trips=trips))
# --- Montreal - East End - Greenfield Park - Mackayville
SEQ = ['Montreal', 'West End', 'East End', 'Ranelagh', 'Greenfield Park', 'Cote Noire Road', 'Mackayville']
P, R = build_route(SEQ); ST = stations_for(SEQ, P, R)
OUT = [0, 4, 15, 18, 21, 24, 25]; INB = [0, 1, 4, 7, 10, 21, 25]   # INB from Mackayville: MK, CN, GP, Ran, EE, WE, Montreal
trips = []
def gp(svc, d, t0, n, shuttle):
    if d == 0:
        idx = list(range(2 if shuttle else 0, 7)); base = OUT[2] if shuttle else 0
        off = [OUT[i] - base for i in idx]
    else:
        idx = [6, 5, 4, 3, 2] + ([] if shuttle else [1, 0]); off = INB[:len(idx)]
    stops = [[i, t0 + o * 60 + SHIFT, t0 + o * 60 + SHIFT, 1 if j == 0 else 0] for j, (i, o) in enumerate(zip(idx, off))]
    a, b = ST[idx[0]]['name'], ST[idx[-1]]['name']
    tail = (' Passengers for Montreal change at East End.' if d == 1 else ' It meets the car from Montreal at East End.') if shuttle else ''
    trips.append(trip('gp', f'MSCS-GP{"OI"[d]}-{svc}-{n}', svc, d, stops, f'Suburban car {a} {hm(t0)} ({"estimated, from the Montreal departure + 15 min" if shuttle and d == 0 and n not in ("e0", "e1", "e2") else "as printed"}) to {b}.{tail}'))
def inwin(t, wins): return any(a <= t <= b for a, b in wins)
OUTD = {'wk': (MON[:], [(T('7.57'), T('2.20', 'p')), (T('6.40', 'p'), N('12.30'))], [T('3.40'), T('4.20'), T('4.30')]),
        'sat': (MON[:], [(T('7.57'), T('10.20')), (T('7.40', 'p'), N('12.30'))], [T('3.40'), T('4.20'), T('4.30')]),
        'sun': ([T('5.37'), T('6.37'), T('7.17'), T('7.57'), T('8.40')] + every('9.20', '11.20', 'a', 'p') + [N('12.01'), N('12.30')],
                [(T('6.37'), T('11.00')), (T('10.40', 'p'), N('12.30'))], [T('4.30'), T('6.20')])}
for svc, (mon, wins, ee) in OUTD.items():
    for n, t in enumerate(ee): gp(svc, 0, t, f'e{n}', True)
    for n, t in enumerate(mon):
        if inwin(t, wins): gp(svc, 0, t + 15 * 60, n, True)
        else: gp(svc, 0, t, n, False)
MK = {'wk': ([T(x) for x in '4.44 4.59 5.23 5.45 6.03 6.24 6.45 7.05 7.08 7.28 8.00'.split()] + every('8.25', '2.45', 'a', 'p')
             + [T(x, 'p') for x in '3.15 3.35 3.55 4.15 4.30 4.55 5.15 5.35 5.55'.split()] + every('6.05', '11.25', 'p', 'p') + [N('12.10')],
             [(T('8.00'), T('2.25', 'p')), (T('5.35', 'p'), N('12.10'))]),
      'sat': ([T(x) for x in '4.44 4.59 5.23 5.45 6.03 6.24 6.45 7.08 7.28 8.00'.split()] + every('8.25', '11.25', 'a', 'p') + [N('12.10')],
              [(T('8.00'), T('10.25')), (T('7.05', 'p'), N('12.10'))]),
      'sun': ([T(x) for x in '5.09 6.00 6.40 7.20 8.00 8.45'.split()] + every('9.25', '11.25', 'a', 'p') + [N('12.10')],
              [(T('6.00'), T('10.25')), (T('10.05', 'p'), N('12.10'))])}
for svc, (deps, wins) in MK.items():
    for n, t in enumerate(deps): gp(svc, 1, t, n, inwin(t, wins))
    for n, t in enumerate([N('12.29'), N('12.51')]): gp(svc, 1, t, f'x{n}', True)    # "to East End only"
LINES.append(dict(key='mscsgp', kind='M', label='Montreal & Southern Counties (CN electric)', mainline=True, owner='msc', src=SRC,
                  long='Montreal – East End – Greenfield Park – Mackayville (Suburban Division)', route=R, stations=ST, dirLabels=['to Mackayville', 'to Montreal'],
                  segments=segments(R), trips=trips))
# --- Mackayville (Cote Noire Road) - Mackayville (Elizabeth Street)
SEQ = ['Cote Noire Road', 'Elizabeth Street']
P, R = build_route(SEQ); ST = stations_for(SEQ, P, R)
for s in ST: s['name'] = 'Mackayville (' + s['name'] + ')'
trips = []
CN = {'wk': ('3.50 4.29 4.46 4.39 5.53 6.10 6.49', '3.08 3.24 3.44 4.07 4.24 4.49 5.04 5.05 5.25 5.45', '4.42 4.56 5.19 5.44 5.58 6.20 6.44 7.06 7.23', '3.10 3.30 3.50 4.03 4.13 4.30 4.53 5.10 5.30 5.50'),
      'sat': ('3.40 4.29 4.46 4.39 5.53 6.10 7.04 11.07 11.25 11.45', '12.05 12.25 12.45', '4.42 4.56 5.19 5.44 5.58 6.20 6.44 7.06 7.23 11.15 11.35 11.50', '12.15 12.35 12.50')}
for svc, (oa, op, ia, ip) in CN.items():
    for d, (am, pm) in ((0, (oa, op)), (1, (ia, ip))):
        for n, t in enumerate([T(x) for x in am.split()] + [T(x, 'p') for x in pm.split()]):
            idx = [0, 1] if d == 0 else [1, 0]
            stops = [[idx[0], t + SHIFT, t + SHIFT, 1], [idx[1], t + 180 + SHIFT, t + 180 + SHIFT, 0]]
            trips.append(trip('cn', f'MSCS-CN{"OI"[d]}-{svc}-{n}', svc, d, stops, f'Suburban car {ST[idx[0]]["name"]} {hm(t)} (as printed) to {ST[idx[1]]["name"]}.'))
LINES.append(dict(key='mscscn', kind='M', label='Montreal & Southern Counties (CN electric)', mainline=True, owner='msc', src=SRC,
                  long='Mackayville (Cote Noire Road) – Mackayville (Elizabeth Street) (Suburban Division)', route=R, stations=ST,
                  dirLabels=['to Elizabeth Street', 'to Cote Noire Road'], segments=segments(R), trips=trips))
for L in LINES: print(f"{L['key']}: {L['route'][-1][2] / 1609.34:.2f} mi, {len(L['stations'])} stations, {len(L['trips'])} trips, segments {[(s['owner'], round((s['b'] - s['a']) / 1000, 2)) for s in L['segments']]}")
if os.environ.get('MSCS_DRY'): raise SystemExit
keys = {L['key'] for L in LINES}
vd['lines'] = [x for x in vd['lines'] if x['key'] not in keys] + LINES
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))) if r)
cal, stp = have('calendar.txt'), have('stops.txt')
for v, _ in DAYS.values():
    if v not in cal: app('calendar.txt', [[v, *v[2:], '19490616', '19491231']]); cal.add(v)
for L in LINES:
    for s in L['stations']:
        if s['gid'] not in stp: app('stops.txt', [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']]]); stp.add(s['gid'])
    rid = L['key'].upper(); TOT = L['route'][-1][2]
    app('routes.txt', [[rid, 'MSC', 'Suburban', L['long'], 0, '', '', SRC + '. Times on the Pacific clock.']])
    app('shapes.txt', [[rid + '_0', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{p[2]:.1f}'] for i, p in enumerate(L['route'])])
    app('shapes.txt', [[rid + '_1', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{TOT - p[2]:.1f}'] for i, p in enumerate(L['route'][::-1])])
    S = L['stations']
    for t in L['trips']:
        if t['stops'][0][1] < -SHIFT - 3 * 3600: pass
        app('trips.txt', [[rid, t['svc'], t['id'], S[t['stops'][-1][0]]['name'], '', t['dir'], f"{rid}_{t['dir']}"]])
        app('stop_times.txt', [[t['id'], fmt(max(0, a)), fmt(max(0, b)), S[i]['gid'], j, f"{(S[i]['chain'] if t['dir'] == 0 else TOT - S[i]['chain']):.1f}", tp]
                               for j, (i, a, b, tp) in enumerate(t['stops'], 1)])
