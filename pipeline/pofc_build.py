"""Prescott & Ogdensburg Ferry Co. Ltd., Prescott, Ont. - Ogdensburg, N.Y., across the St. Lawrence (Brendan, 14 Dec 2026, from a column in the
Ogdensburg Journal, 14 August 1948, marking the company's 100 years of service (service details, not a timetable): https://www.nyshistoricnewspapers.org/?a=d&d=oj19480814-01.1.31). Brendan's summary: half-hourly departures, span of service Prescott
5.45 a.m. to 12.30 a.m. (arrive Ogdensburg 12.45), 5.45 a.m. to 11.30 p.m. being the main service period; a 15-minute crossing. Landings at Brendan's points.
Reading (Claude; the column itself not seen): Prescott every 30 minutes from 5.45 a.m. to 11.15 p.m., then a last boat at 12.30 a.m.; Ogdensburg departures estimated, the
boat turning round on arrival (6.00 a.m. to 11.30 p.m., every 30 minutes). Daily. Times read as Eastern Daylight Saving time (Brendan, 14 Dec 2026: likely, an August issue), shown four hours
earlier, on the Pacific clock. Boat unnamed. Course drawn straight across (Claude). Livery colour Claude's pick."""
import csv, json, math, os
from nrwn_graph import fwd, MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
PRESCOTT = dict(name='Prescott (ferry dock)', lon=-75.5168145159204, lat=44.706231208401675, gid='PORT_PRESCOTT_FERRY_DOCK',
                note='Prescott, Ont.: the Prescott & Ogdensburg Ferry Co. landing (Brendan)')
OGDENSBURG = dict(name='Ogdensburg (ferry dock)', lon=-75.49614541542876, lat=44.69973414775748, gid='PORT_OGDENSBURG_FERRY_DOCK',
                  note='Ogdensburg, N.Y.: the Prescott & Ogdensburg Ferry Co. landing (Brendan)')
DAILY = 'W_1111111'
SHIFT = -4 * 3600
CROSS = 15 * 60
SRC = ('Prescott & Ogdensburg Ferry Co. Ltd., column in the Ogdensburg Journal, 14 August 1948, on the company\'s 100 years of service (Brendan\'s summary): half-hourly, 15 minutes across; Ogdensburg times estimated. '
       'Shown on the Pacific clock')
def hm(s): s %= 86400; h, m = divmod(s // 60, 60); return f"{(h - 1) % 12 + 1}.{m:02d} {'a.m.' if h < 12 else 'p.m.'}"
FROM_P = list(range(5 * 3600 + 45 * 60, 23 * 3600 + 15 * 60 + 1, 1800)) + [24 * 3600 + 30 * 60]
FROM_O = [t + CROSS for t in FROM_P[:-1]]
def line(key, a, b, deps, printed):
    pts = [(a['lon'], a['lat']), (b['lon'], b['lat'])]
    route = [[round(pts[0][0], 6), round(pts[0][1], 6), 0.0], [round(pts[1][0], 6), round(pts[1][1], 6), round(math.dist(fwd(*pts[0]), fwd(*pts[1])), 1)]]
    st = [dict(s, chain=route[i][2], mile=round(route[i][2] / MI, 2), lmile=round(route[i][2] / MI, 2), principal=True, kml='', xy=[s['lon'], s['lat']]) for i, s in ((0, a), (1, b))]
    trips = []
    for t in deps:
        late = t >= 24 * 3600
        note = (f"Prescott & Ogdensburg Ferry, {a['name'].split(' (')[0]} {hm(t)} to {b['name'].split(' (')[0]} {hm(t + CROSS)} "
                + ('(as printed: the last boat of the day). ' if late else '(as printed). ' if printed else '(estimated: the boat turning round on arrival). ')
                + 'Daily, every 30 minutes; 15 minutes across. From a column in the Ogdensburg Journal, 14 August 1948, on the company\'s 100 years of service. Eastern Daylight Saving time (taken as printed in August); shown four hours earlier, on the Pacific clock.')
        trips.append(dict(id=f"POFC-{key[-1].upper()}-{t // 3600:02d}{t % 3600 // 60:02d}", num='', name='Prescott & Ogdensburg ferry', svc=DAILY, dir=0, vessel='',
                          stops=[[0, t + SHIFT, t + SHIFT, 1 if printed else 0], [1, t + CROSS + SHIFT, t + CROSS + SHIFT, 1 if printed and late else 0]], note=note))
    return dict(key=key, kind='v', label=f"{a['name'].split(' (')[0]} – {b['name'].split(' (')[0]} (Prescott & Ogdensburg Ferry)", mainline=True, water=True, livery='pofc',
                src=SRC, owner='pofc', route=route, stations=st, dirLabels=['to ' + b['name'], ''], segments=[], trips=trips)
NEW = [line('pofc_s', PRESCOTT, OGDENSBURG, FROM_P, True), line('pofc_n', OGDENSBURG, PRESCOTT, FROM_O, False)]
for L in NEW: print(f"{L['key']}: {L['route'][-1][2] / MI:.2f} mi, {len(L['trips'])} sailings, {hm(L['trips'][0]['stops'][0][1] - SHIFT)} - {hm(L['trips'][-1]['stops'][0][1] - SHIFT)}")
vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp))
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('pofc_')] + NEW
open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name): return set(r[0] for r in csv.reader(open(os.path.join(GT, name))) if r)
if 'POFC' not in have('agency.txt'): app('agency.txt', [['POFC', 'Prescott & Ogdensburg Ferry Co. Ltd.', 'https://en.wikipedia.org/wiki/Ogdensburg-Prescott_International_Bridge', 'America/Vancouver', 'en', '']])
gseen = have('stops.txt')
for L in NEW:
    st = L['stations']; rid = 'POFC_' + L['key'][-1].upper()
    app('routes.txt', [[rid, 'POFC', L['label'], 'Prescott & Ogdensburg ferry', 4, '2B5F75', 'FFFFFF', SRC + '. Course drawn straight (Claude).']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    app('stops.txt', new); gseen |= {r[0] for r in new}
    app('shapes.txt', [[rid, f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
    for t in L['trips']:
        app('trips.txt', [[rid, t['svc'], t['id'], st[-1]['name'], 'Prescott & Ogdensburg ferry', 0, rid]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", tp] for k, (i, a, b, tp) in enumerate(t['stops'], 1)])
