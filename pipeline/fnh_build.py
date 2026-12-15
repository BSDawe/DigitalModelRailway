"""National Railroad of Honduras (Ferrocarril Nacional de Honduras), Puerto Cortes - San Pedro - Potrerillos (Brendan, 14 Dec 2026).
Source: Official Guide, May 1948, the railway's notice dated April 1948 (private repo scans/og1948_fnh/). It prints only end-point times:
  Puerto Cortes lv a5.30 (Mon., Wed., Fri.), *6.40 (daily), b6.45 a.m. (Tue., Thu., Sat.) for La Laguna, Chameleconcito, Baracoa Empalme, Rio Blanquito, Rio Bijao,
  Choloma, Rio Blanco, San Pedro, Chamelecon, Buffalo, Villanueva, Pimienta Puente and Potrerillos (59 miles); Potrerillos lv *12.15, a3.00, b4.30 p.m., San Pedro ar 1.35,
  7.00, 7.45 p.m.; San Pedro lv dagger 4.30 a.m. (daily except Sunday), *1.50 p.m., Puerto Cortes ar 9.00 a.m., 4.20 p.m.
Reading (Claude): the daily train goes out in the morning and back at noon, through San Pedro to Puerto Cortes (1.35 / 1.50 p.m.); the a / b trains go back only to San
Pedro, where they lie over and run on to Puerto Cortes at 4.30 next morning (daily except Sunday: the Saturday b train's cars on Monday). "Pimienta Puente" read as one station.
Estimated (shown est.): every intermediate time, and the outbound arrivals: the daily train with its own return running times (Puerto Cortes - San Pedro 2 h 30, San Pedro -
Potrerillos 1 h 20, 5 min at San Pedro); the a / b trains with the slow 4.30 a.m. run (4 h 30 to San Pedro) and their own return times San Pedro - Potrerillos (4 h, 3 h 15).
Stations: Puerto Cortes and Potrerillos at Brendan's points (the trace ends), San Pedro at the OSM station; Baracoa Empalme at the Tela line junction; Choloma, Chamelecon,
Villanueva at Claude's approximate town points on the line; the rest spaced evenly between them (points wanted). Local time (Central, UTC-6) shown two hours earlier (Pacific).
Unnumbered trains ("Train"). Livery: the FNH's present colour, from Brendan's swatch (#58C0DB).
Track: traces/honduras/fnh_route.geojson (routed from Brendan's Overpass export of the OSM Ferrocarril Nacional, private traces/honduras/Honduras_Export.kmz, with his traces)."""
import csv, json, math, os
from shapely.geometry import LineString, Point
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
ROUTE = json.load(open(os.path.join(HERE, 'traces', 'honduras', 'fnh_route.geojson')))['features'][0]['geometry']['coordinates']
KX, KY = 107000.0, 110700.0
L = LineString([(x * KX, y * KY) for x, y in ROUTE])
cum = [0.0]
for a, b in zip(ROUTE, ROUTE[1:]): cum.append(cum[-1] + math.hypot((a[0] - b[0]) * KX, (a[1] - b[1]) * KY))
R = [[round(p[0], 7), round(p[1], 7), round(c, 1)] for p, c in zip(ROUTE, cum)]
TOT = cum[-1]
def chain(p): return L.project(Point(p[0] * KX, p[1] * KY)) * (TOT / L.length)
def at(c):
    q = L.interpolate(c * L.length / TOT); return [round(q.x / KX, 6), round(q.y / KY, 6)]
ANCH = {'Puerto Cortes': 0.0, 'Baracoa Empalme': chain((-87.85019, 15.77768)), 'Choloma': chain((-87.953, 15.611)), 'San Pedro': chain((-88.0223384, 15.5062423)),
        'Chamelecon': chain((-87.996, 15.400)), 'Villanueva': chain((-87.985, 15.316)), 'Potrerillos': TOT}
NAMES = ['Puerto Cortes', 'La Laguna', 'Chameleconcito', 'Baracoa Empalme', 'Rio Blanquito', 'Rio Bijao', 'Choloma', 'Rio Blanco', 'San Pedro', 'Chamelecon', 'Buffalo',
         'Villanueva', 'Pimienta Puente', 'Potrerillos']
CH = {}
ai = [i for i, n in enumerate(NAMES) if n in ANCH]
for a, b in zip(ai, ai[1:]):
    for k in range(a, b + 1): CH[NAMES[k]] = ANCH[NAMES[a]] + (ANCH[NAMES[b]] - ANCH[NAMES[a]]) * (k - a) / (b - a)
PRIN = {'Puerto Cortes', 'San Pedro', 'Choloma', 'Villanueva', 'Potrerillos', 'Baracoa Empalme'}
def note(n):
    if n in ('Puerto Cortes', 'Potrerillos'): return "National Railroad of Honduras station (Brendan's point)"
    if n == 'San Pedro': return 'National Railroad of Honduras station (San Pedro Sula; OpenStreetMap station)'
    if n == 'Baracoa Empalme': return 'National Railroad of Honduras station (the junction for the Tela line; position approximate)'
    return 'National Railroad of Honduras station (position approximate)'
ST = []
for n in NAMES:
    c = CH[n]; lon, lat = at(c)
    ST.append(dict(name=n, chain=round(c, 1), lon=lon, lat=lat, mile=round(c / 1609.34, 2), principal=n in PRIN, gid='FNH_' + n.upper().replace(' ', '_'), note=note(n)))
IX = {n: i for i, n in enumerate(NAMES)}
SHIFT = -2 * 3600
def t(h, mm, pm=False): return ((h % 12) + (12 if pm else 0)) * 3600 + mm * 60
def hm(s): h, mm = divmod(s // 60, 60); return f"{(h - 1) % 12 + 1}.{mm:02d} {'a.m.' if h < 12 else 'p.m.'}"
SRC = 'National Railroad of Honduras (Ferrocarril Nacional de Honduras), notice dated April 1948 (Official Guide, May 1948; Brendan)'
DAYS = {'d': ('W_1111111', 'Daily'), 'a': ('W_1010100', 'Monday, Wednesday and Friday'), 'b': ('W_0101010', 'Tuesday, Thursday and Saturday'), 'x': ('W_1111110', 'Daily except Sunday')}
TRIPS = []
def run(tid, d, days, legs, note_):
    """legs: [(from, to, t_from, t_to, printed_from, printed_to)], consecutive; times interpolated by chain between them."""
    stops = []
    for j, (a, b, ta, tb, pa, pb) in enumerate(legs):
        ia, ib = IX[a], IX[b]; step = 1 if ib > ia else -1
        rng = list(range(ia, ib + step, step))
        for k in rng:
            if j and k == ia:
                stops[-1][2] = ta + SHIFT; continue
            f = (ST[k]['chain'] - ST[ia]['chain']) / ((ST[ib]['chain'] - ST[ia]['chain']) or 1)
            tt = round((ta + f * (tb - ta)) / 60) * 60
            tp = 1 if (k == ia and pa) or (k == ib and pb) else 0
            stops.append([k, tt + SHIFT, tt + SHIFT, tp])
    TRIPS.append(dict(id=tid, num='Train', name='', svc=DAYS[days][0], dir=d, stops=stops,
                      note=note_ + f' {DAYS[days][1]}. National Railroad of Honduras notice, April 1948 (Official Guide, May 1948): only the times marked as printed are printed, '
                           'the rest estimated. Local (Central) time as printed; shown two hours earlier, on the Pacific clock.'))
# outbound
run('FNH-O-D', 0, 'd', [('Puerto Cortes', 'San Pedro', t(6, 40), t(9, 10), 1, 0), ('San Pedro', 'Potrerillos', t(9, 15), t(10, 35), 0, 0)],
    'Puerto Cortes 6.40 a.m. (as printed) to Potrerillos (estimated 10.35 a.m.).')
run('FNH-O-A', 0, 'a', [('Puerto Cortes', 'San Pedro', t(5, 30), t(10, 0), 1, 0), ('San Pedro', 'Potrerillos', t(10, 5), t(2, 5, True), 0, 0)],
    'Puerto Cortes 5.30 a.m. (as printed) to Potrerillos (estimated 2.05 p.m.).')
run('FNH-O-B', 0, 'b', [('Puerto Cortes', 'San Pedro', t(6, 45), t(11, 15), 1, 0), ('San Pedro', 'Potrerillos', t(11, 20), t(2, 35, True), 0, 0)],
    'Puerto Cortes 6.45 a.m. (as printed) to Potrerillos (estimated 2.35 p.m.).')
# return
run('FNH-I-D', 1, 'd', [('Potrerillos', 'San Pedro', t(12, 15, True), t(1, 35, True), 1, 1), ('San Pedro', 'Puerto Cortes', t(1, 50, True), t(4, 20, True), 1, 1)],
    'Potrerillos 12.15 p.m. to San Pedro 1.35 p.m., on 1.50 p.m. to Puerto Cortes 4.20 p.m. (as printed).')
run('FNH-I-A', 1, 'a', [('Potrerillos', 'San Pedro', t(3, 0, True), t(7, 0, True), 1, 1)],
    'Potrerillos 3.00 p.m. to San Pedro 7.00 p.m. (as printed); on to Puerto Cortes next morning at 4.30 a.m.')
run('FNH-I-B', 1, 'b', [('Potrerillos', 'San Pedro', t(4, 30, True), t(7, 45, True), 1, 1)],
    'Potrerillos 4.30 p.m. to San Pedro 7.45 p.m. (as printed); on to Puerto Cortes at 4.30 a.m. the next weekday.')
run('FNH-I-SP', 1, 'x', [('San Pedro', 'Puerto Cortes', t(4, 30), t(9, 0), 1, 1)], 'San Pedro 4.30 a.m. to Puerto Cortes 9.00 a.m. (as printed).')
LINE = dict(key='fnh', kind='HN', label='National Railroad of Honduras', mainline=True, owner='fnh', src=SRC, route=R, stations=ST,
            dirLabels=['to San Pedro and Potrerillos', 'to San Pedro and Puerto Cortes'], segments=[dict(owner='fnh', a=0.0, b=round(TOT, 1))], trips=TRIPS)
print(f"fnh: {TOT / 1609.34:.1f} mi (59 printed), {len(ST)} stations, {len(TRIPS)} trips; " + ', '.join(f"{s['name']} {s['mile']}" for s in ST))
if os.environ.get('FNH_DRY'): raise SystemExit
vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
vd['lines'] = [x for x in vd['lines'] if x['key'] != 'fnh'] + [LINE]
open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows)
def have(name): return set(r[0] for r in csv.reader(open(os.path.join(GT, name))) if r)
if 'FNH' not in have('agency.txt'): app('agency.txt', [['FNH', 'National Railroad of Honduras (Ferrocarril Nacional de Honduras)', 'https://es.wikipedia.org/wiki/Ferrocarril_Nacional_de_Honduras', 'America/Vancouver', 'en', '']])
cal, stp = have('calendar.txt'), have('stops.txt')
for v, _ in DAYS.values():
    if v not in cal: app('calendar.txt', [[v, *v[2:], '19480705', '19480711']])
for s in ST:
    if s['gid'] not in stp: app('stops.txt', [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']]])
app('routes.txt', [['FNH', 'FNH', 'FNH', 'Puerto Cortes – San Pedro – Potrerillos', 2, '58C0DB', '1A2A30', SRC + '. Times on the Pacific clock.']])
app('shapes.txt', [['FNH_0', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{p[2]:.1f}'] for i, p in enumerate(R)])
app('shapes.txt', [['FNH_1', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{TOT - p[2]:.1f}'] for i, p in enumerate(R[::-1])])
for tr in TRIPS:
    app('trips.txt', [['FNH', tr['svc'], tr['id'], ST[tr['stops'][-1][0]]['name'], '', tr['dir'], f"FNH_{tr['dir']}"]])
    app('stop_times.txt', [[tr['id'], fmt(a), fmt(b), ST[i]['gid'], j, f"{(ST[i]['chain'] if tr['dir'] == 0 else TOT - ST[i]['chain']):.1f}", tp]
                           for j, (i, a, b, tp) in enumerate(tr['stops'], 1)])
