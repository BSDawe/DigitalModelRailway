"""CN Cartierville short trains, Montreal (Brendan, 13 Dec 2026).
Source: Alexander Rapp's list of the departures in a 1950 CN Montreal suburban timetable (formerly on Flickr, since gone; his list via Brendan, 13 Dec 2026): ten
Central Station - Cartierville trains each way, used as a stand-in for 1948 (the rest of the 1950 list matches the April 1948 Official Guide closely; the 1948 sources
show no Cartierville trains, as they start the line at Val Royal). Brendan's rulings: all stops; motor trains (EMUs; the line is electrified); the trains marked
"via Cartierville" in the 1950 list (St. Eustache trains) are left as they are (on the main line), pending a timetable.
Days: the list gives none; it has the Saturday-only No. 399 and none of the Sunday-only trains, so read as Monday - Saturday (Claude).
Times: outbound, the Central departure is the listed time; inbound, the Mount Royal time is the listed time. The other stops are estimated (shown est.) at the running times
of the 1948 all-stop locals (No. 355 out: Central - Mount Royal 10, - Vertu 5, - Monklands 3, - Val Royal 4 min), plus 3 min Val Royal - Cartierville (Claude).
Track: CN Central - Val Royal as drawn by the CN Table 77 line (oncn077; reused, not redrawn), then the Cartierville station spur from Paul Delamere's map file (sent by Brendan, 13 Dec 2026;
traces/cn_montreal/cartierville_spur_brendan.geojson), leaving the main line just west of Val Royal. Cartierville station at the spur's end."""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__))
GT = os.path.join(HERE, 'gtfs')
C0 = math.cos(math.radians(45.5))
def m(a, b): return math.hypot((a[0] - b[0]) * 111320 * C0, (a[1] - b[1]) * 110570)
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
BASE = next(L for L in vd['lines'] if L['key'] == 'oncn077')
SPUR = [tuple(c[:2]) for c in json.load(open(os.path.join(HERE, 'traces', 'cn_montreal', 'cartierville_spur_brendan.geojson')))['features'][0]['geometry']['coordinates']][::-1]   # junction -> Cartierville
R = BASE['route']
best = None                                                    # where the spur leaves the main line
for k, (a, b) in enumerate(zip(R, R[1:])):
    dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((SPUR[0][0] - a[0]) * dx + (SPUR[0][1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1e-18)))
    f = (a[0] + t * dx, a[1] + t * dy); dd = m(SPUR[0], f)
    if best is None or dd < best[0]: best = (dd, k, f, a[2] + t * (b[2] - a[2]))
_, k, JUNC, JCH = best
route = [list(p[:3]) for p in R[:k + 1]] + [[JUNC[0], JUNC[1], round(JCH, 1)]]
for p in SPUR:
    route.append([p[0], p[1], round(route[-1][2] + m(route[-1][:2], p), 1)])
TOT = route[-1][2]
ORDER = ['CN_MONTREAL_CENTRAL', 'CN_MOUNT_ROYAL', 'CN_VERTU', 'CN_MONKLANDS', 'CN_VAL_ROYAL']
byg = {s['gid']: s for s in BASE['stations']}
stations = [dict(byg[g]) for g in ORDER]
assert all(s['chain'] <= JCH for s in stations)
CART = dict(name='Cartierville', chain=round(TOT, 1), lon=round(SPUR[-1][0], 6), lat=round(SPUR[-1][1], 6), mile=round(TOT / 1609.34, 2), principal=False,
            gid='CN_CARTIERVILLE_QUE', note="Canadian National, Cartierville station (at the end of the spur in Paul Delamere's map file); the short trains from Central Station")
stations.append(CART)
OUT = [0, 10, 15, 18, 22, 25]           # minutes from Central: Central, Mount Royal, Vertu, Monklands, Val Royal, Cartierville
INB = [0, 3, 7, 10, 13, 23]             # minutes from Cartierville: Cartierville, Val Royal, Monklands, Vertu, Mount Royal, Central
OUT_T = ['06:00', '06:50', '08:00', '11:10', '11:40', '12:50', '13:30', '14:30', '15:45', '16:20']   # Central dep. (the list)
IN_T = ['07:00', '07:35', '08:40', '11:50', '12:50', '13:30', '14:10', '15:10', '16:45', '17:10']    # Mount Royal (the list)
SHIFT = -3 * 3600
SVC = 'W_1111110'
def hm(s): h, mm = divmod(s // 60, 60); return f"{(h - 1) % 12 + 1}.{mm:02d} {'a.m.' if h % 24 < 12 else 'p.m.'}"
trips = []
for n, x in enumerate(OUT_T, 1):
    h, mm = map(int, x.split(':')); t0 = (h * 60 + mm) * 60
    stops = [[i, t0 + o * 60 + SHIFT, t0 + o * 60 + SHIFT, 1 if i == 0 else 0] for i, o in enumerate(OUT)]
    trips.append(dict(id=f'CNCART-O{n}', num='Train', name='', svc=SVC, dir=0, stops=stops, motor=1,
                      note=(f"Cartierville short train: Central Station {hm(t0)} (as listed) to Cartierville {hm(t0 + OUT[-1] * 60)} (estimated), all stops, Monday to Saturday. "
                            "From Alexander Rapp's list of a 1950 CN Montreal suburban timetable, used for 1948; times other than the listed one estimated. Motor train. "
                            "Shown in Pacific time: three hours earlier than the Eastern time.")))
for n, x in enumerate(IN_T, 1):
    h, mm = map(int, x.split(':')); tm = (h * 60 + mm) * 60; t0 = tm - INB[4] * 60
    seq = [5, 4, 3, 2, 1, 0]
    stops = [[seq[j], t0 + o * 60 + SHIFT, t0 + o * 60 + SHIFT, 1 if j == 4 else 0] for j, o in enumerate(INB)]
    trips.append(dict(id=f'CNCART-I{n}', num='Train', name='', svc=SVC, dir=1, stops=stops, motor=1,
                      note=(f"Cartierville short train: Cartierville {hm(t0)} (estimated), Mount Royal {hm(tm)} (as listed), Central Station {hm(t0 + INB[-1] * 60)} (estimated), "
                            "all stops, Monday to Saturday. From Alexander Rapp's list of a 1950 CN Montreal suburban timetable, used for 1948. Motor train. "
                            "Shown in Pacific time: three hours earlier than the Eastern time.")))
SRC = ("CN Cartierville short trains: Alexander Rapp's list of a 1950 CN Montreal suburban timetable (stand-in for 1948; days and intermediate times estimated); "
       "Cartierville spur: Paul Delamere's map file")
LINE = dict(key='cncart', kind=BASE['kind'], label='Canadian National', mainline=True, owner='cn', src=SRC, long='Montreal (Central Station) – Cartierville',
            route=route, stations=stations, dirLabels=['to Cartierville', 'to Montreal (Central Station)'],
            segments=[dict(owner='none', a=0.0, b=round(JCH, 1)), dict(owner='cn', a=round(JCH, 1), b=round(TOT, 1))], trips=trips)
print(f'cncart: {TOT / 1609.34:.2f} mi (spur {(TOT - JCH) / 1000:.2f} km), {len(trips)} trips')
vd['lines'] = [x for x in vd['lines'] if x['key'] != 'cncart'] + [LINE]
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))) if r)
if SVC not in have('calendar.txt'): app('calendar.txt', [[SVC, *SVC[2:], '19490616', '19491231']])
if 'CN_CARTIERVILLE_QUE' not in have('stops.txt'): app('stops.txt', [[CART['gid'], CART['name'], f"{CART['lat']:.6f}", f"{CART['lon']:.6f}", CART['note']]])
app('routes.txt', [['CNCART', 'CN', 'Cartierville', LINE['long'], 2, '', '', SRC + '. Times on the Pacific clock.']])
app('shapes.txt', [['CNCART_O', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{p[2]:.1f}'] for i, p in enumerate(route)])
app('shapes.txt', [['CNCART_I', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{TOT - p[2]:.1f}'] for i, p in enumerate(route[::-1])])
for t in trips:
    app('trips.txt', [['CNCART', t['svc'], t['id'], stations[t['stops'][-1][0]]['name'], '', t['dir'], 'CNCART_' + 'OI'[t['dir']]]])
    app('stop_times.txt', [[t['id'], fmt(a), fmt(b), stations[i]['gid'], j, f"{(stations[i]['chain'] if t['dir'] == 0 else TOT - stations[i]['chain']):.1f}", tp]
                           for j, (i, a, b, tp) in enumerate(t['stops'], 1)])
