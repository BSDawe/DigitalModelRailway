"""The Lackawanna's Hudson ferries, Hoboken - Barclay Street and Christopher Street, New York (DL&W Ferry): the boats printed with the trains (Tables 3, 4, 6, 17; Official Guide, tables dated April 25,
1948; page 151 for the weekday afternoon boats from New York), drawn as little boats like the N.Y.C.'s and the Erie's. To Hoboken: leaves New York at the printed time; from Hoboken: reaches New York at the
printed time. Crossing 12 minutes from Barclay Street, 9 from Christopher Street (Claude). Only the boats printed: others ran between them. Course straight, slips at Brendan's points (Barclay Street Pier 15, Christopher Street Pier 44). Eastern standard time as printed.
Days as in tools/dlw_sub_gen.py: July 5 runs the Sunday service. Run after dlw_build."""
import csv, json, math, os, sys
import ab_table
from nrwn_graph import fwd, MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
DAY = {'X': 'Tue,Wed,Thu,Fri,Sat', 'T': 'Tue,Wed,Thu,Fri', 'K': 'Sat', 'S': 'Mon,Sun', 'A': 'daily', 'M': 'Tue,Wed,Thu,Fri,Sat,Sun', 'O': 'Mon'}
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
JC = next((s for L in vd['lines'] if L['key'].startswith('dlw_') for s in L['stations'] if s.get('gid') == 'DLW_HOBOKEN_N_J'), None)
if JC is None: raise SystemExit('no Hoboken station: run dlw_build first')
# day letter, then the times printed (24-hour; 24.25 = after midnight of a train that left the evening before)
BT = """X 3.00 5.00 5.28 5.43 5.58 6.28 6.43 6.58 7.18 7.38 8.00 8.08 8.28 8.38 8.48 9.00 9.10 9.28 9.43 9.58 10.13 10.28 10.43 10.58 11.13 11.28 11.58 12.28 12.43 12.58 13.13 13.28 13.43 14.00 14.15 14.30 14.43 14.58 15.15 15.28 17.28 18.00 18.13
18.28 18.43 19.00 19.13 19.28 19.43 19.58 20.13 20.28 20.43 21.13 21.43 22.13 22.43 23.15; T 5.28 6.43 11.43 12.13; K 10.52 11.00 11.15 11.30 11.45 11.52 12.15 12.22 13.15; A 22.43 23.15; O 0.30; M 1.00
S 6.00 6.30 7.00 7.30 7.45 8.15 8.45 9.15 9.30 9.45 10.15 10.45 11.15 11.45 12.15 12.45 13.15 13.45 14.15 14.30 14.45 15.15 15.45 16.15 16.45 17.15 17.45 18.15 18.45 19.15 19.45 20.15 20.45 21.15 21.45 22.15
T 15.28 15.37 15.45 15.52 16.00 16.07 16.15 16.22 16.30 16.37 16.45 16.50 17.00 17.15 17.28; K 15.28 15.45 16.00 16.15 16.30 16.45 17.00 17.15 17.28; O 15.28 15.45 16.00 16.15 16.30 16.45 17.00 17.15 17.28"""
CT = """M 0.30; X 2.30 5.00 5.30 5.42 5.54 6.28 6.42 6.52 7.15 7.45 7.55 8.30 8.37 8.42 9.00 9.24 9.36 10.00 10.12 10.30 10.47 11.00 11.24 12.00 12.34 12.42 13.00 13.12 13.24 13.42 13.57 14.48 15.22 17.24 18.00 18.24 18.48 19.00 19.12 19.24
20.00 20.12 20.25 20.48 21.12 21.35 21.58 22.18 22.42 23.05 23.30; T 5.30 11.46 14.22 14.47 15.02; K 10.48 11.36 11.48 12.24 14.36; A 23.05 23.30
S 3.00 7.36 9.12 9.36 11.36 12.00 13.18 13.45 16.45 18.18 18.45 19.18 19.45 20.18 20.42 21.06 21.30 22.18
T 15.32 15.40 15.48 15.57 16.05 16.12 16.20 16.28 16.35 16.42 16.50 17.04 17.12 17.24; K 15.36 16.00 16.24 16.48 17.12; O 15.32 15.45 15.56 16.06 16.18 16.32 16.45 16.56 17.06 17.18"""
BF = """X 5.42 6.27 6.57 7.04 7.12 7.27 7.57 8.07 8.17 8.37 8.57 9.17 9.27 9.42 9.57 10.12 10.27 10.42 10.57 11.12 11.27 11.42 12.12 12.27 12.42 13.42 13.57 14.12 14.27 14.42 15.12 15.34 15.42 16.32 16.42 17.12 17.42 17.57 18.12 18.57 19.27 19.42 19.57
20.27 20.42 21.12 21.42 22.12 22.42 23.12; T 7.12 7.19 7.34 7.42 7.49 7.57 8.17 8.27 9.10 18.42; K 7.45
S 7.25 8.25 9.25 10.25 11.25 12.25 13.40 13.55 15.25 16.25 17.25 17.25 18.10 18.25 19.25 19.40 20.25 21.40 22.40"""
CF = """M 0.55 2.25; A 1.25; X 5.40 6.28 6.52 7.02 7.10 7.25 7.55 8.05 8.10 8.20 8.40 9.00 9.17 9.25 9.45 9.58 10.10 10.28 10.35 11.00 11.10 11.25 11.45 12.10 12.32 12.40 13.34 13.40 13.55 14.12 14.30 14.45 15.16 15.34 15.40 16.32 16.40 17.02 17.46
17.58 18.10 18.58 19.34 19.46 19.58 20.34 20.45 21.10 21.34 22.18 22.40 23.02 23.25 23.55 24.25; T 7.10 7.17 7.32 7.40 7.47 7.55 8.20 8.27 9.10 18.46; K 7.25 7.45
S 7.34 8.46 9.34 10.22 10.46 11.34 12.28 13.42 13.55 15.28 16.16 16.28 17.16 17.28 18.06 18.16 19.28 19.42 20.40 21.28 22.40 23.25"""
SL = {'b': ('New York (Barclay Street ferry)', (-74.017256, 40.714769), 'PORT_NEW_YORK_BARCLAY_ST_DLW', 'Barclay Street', 720), 'c': ('New York (Christopher Street ferry)', (-74.013983, 40.733072), 'PORT_NEW_YORK_CHRISTOPHER_ST_DLW', 'Christopher Street', 540)}
sec = lambda h: int(h.split('.')[0]) * 3600 + int(h.split('.')[1]) * 60
svc = lambda days: 'W_' + ''.join(map(str, ab_table.weekdays(days)))
def hm(x): x %= 86400; return f"{(x // 3600 - 1) % 12 + 1}.{x % 3600 // 60:02d} {'a.m.' if x % 86400 < 43200 else 'p.m.'}"
NEW = []
for sl, d, T in (('b', 0, BT), ('b', 1, BF), ('c', 0, CT), ('c', 1, CF)):
    SLIP = SL[sl]; CROSS = SLIP[4]
    pts = [SLIP[1], (JC['lon'], JC['lat'])][::1 if d == 0 else -1]; n = math.dist(fwd(*pts[0]), fwd(*pts[1])); r = [[*pts[0], 0.0], [*pts[1], round(n, 1)]]
    slip = dict(name=SLIP[0], lon=SLIP[1][0], lat=SLIP[1][1], principal=True, gid=SLIP[2], note='Delaware, Lackawanna & Western ferry slip, foot of ' + SLIP[3] + ', Manhattan (Brendan)')
    jc = {x: JC[x] for x in ('name', 'lon', 'lat', 'principal', 'gid', 'note') if x in JC}
    jc['name'] = 'Hoboken'
    st = [dict(s, chain=(0.0 if i == 0 else r[-1][2]), mile=round((0.0 if i == 0 else n) / MI, 1), kml='', xy=[s['lon'], s['lat']]) for i, s in enumerate([slip, jc][::1 if d == 0 else -1])]
    by = {}
    for w in T.replace(';', ' ').split():      # one sailing per time, on every day any of its trains runs
        if w in DAY: wk = svc(DAY[w])[2:]; continue
        by[sec(w)] = ''.join(max(p, q) for p, q in zip(by.get(sec(w), '0' * 7), wk))
    trips = []
    for t, wk in sorted(by.items()):
        t0, t1 = (t, t + CROSS) if d == 0 else (t - CROSS, t)
        note = (f"Lackawanna ferry, {st[0]['name']} - {st[1]['name']}: leaves {hm(t0)}, arrives {hm(t1)} (Eastern standard time; the New York time printed, Hoboken estimated). Only the boats printed with the trains are "
                "shown; others ran between them. Shown in Pacific time, three hours earlier.")
        t0 -= 10800; t1 -= 10800
        if t0 < 0: t0 += 86400; t1 += 86400; wk = wk[1:] + wk[0]
        trips.append(dict(id=f"DLWF-{sl}{d}-{t // 3600:02d}{t % 3600 // 60:02d}-{wk}", num='DL&W Ferry', name='DL&W Ferry', svc='W_' + wk, dir=0, stops=[[0, t0, t0, 1], [1, t1, t1, 1]], vessel='', note=note))
    NEW.append(dict(key=f'dlwf_{sl}{d}', kind='v', label=f"{st[0]['name']} – {st[1]['name']} (DL&W ferry)", mainline=True, water=True, livery='dlwf', owner='dlw', route=r, stations=st,
                    dirLabels=['to ' + st[-1]['name'], ''], segments=[], trips=trips, src="Delaware, Lackawanna & Western ferry: the sailings printed with the trains and in the ferry notice (Official Guide, tables dated April 25, 1948)"))
    print(f"dlwf_{sl}{d}: {n / MI:.1f} mi, {len(trips)} sailings")
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('dlwf_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))) if r)
cal = have('calendar.txt'); new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - cal)
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
gseen = have('stops.txt')
for L in NEW:
    st = L['stations']
    app('routes.txt', [['' + L['key'].upper(), 'DLW', 'DL&W ferry', L['label'], 4, '8B1E54', 'FFFFFF', L['src'] + '. Course drawn straight (Claude). Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    if new: app('stops.txt', new); gseen |= {r[0] for r in new}
    fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
    for t in L['trips']:
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
        app('trips.txt', [['' + L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'DL&W ferry', 0, t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", 1] for k, (i, a, b, _) in enumerate(t['stops'], 1)])
