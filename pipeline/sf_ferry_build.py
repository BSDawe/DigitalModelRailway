"""The Southern Pacific ferry, San Francisco (Ferry Building) - Oakland Pier (Brendan, 4 Dec 2026: "we need to build the SF Oakland ferry. We should use the times in the timetables
from individual Oakland Pier trains"). Each sailing is the ferry printed with a train at Oakland Pier (the trains' notes and San Francisco rows in timetables_sp/, timetables_wp/,
timetables_up/): 20 minutes across, as the tables print it where both ends are given. SP tables print California Daylight Saving time (entered here as printed, shown an
hour earlier); the WP and UP tables print Pacific Standard time. One sailing estimated: the Owl (No. 57) arrives at Oakland Pier 8.15 a.m. with no ferry time printed (taken as
the 8.30 boat). Passengers only (not a train ferry; Brendan, 2 Dec 2026). Boats unnamed. Oakland Pier is the SP station (one stop, rail and ferry); San Francisco at the Ferry
Building (the Union Ferry Depot, Brendan's point). Course: straight across, south of Yerba Buena Island (Claude). Run after sp_build (the Oakland Pier station)."""
import csv, json, math, os
from nrwn_graph import fwd, MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
dms = lambda d, m, s: d + m / 60 + s / 3600
PIER = next(s for L in vd['lines'] for s in L['stations'] if s.get('gid') == 'SP_OAKLAND_PIER_CA')
SF = (-dms(122, 23, 35.99), dms(37, 47, 43.80))
LANE = [(PIER['lon'], PIER['lat']), (-122.3365, 37.8072), (-122.372, 37.7995), SF]       # from the pier slip past the south end of Yerba Buena Island
DAILY, EXSUN, SUN = 'W_1111111', 'W_1111110', 'W_0000001'
# (leaves, arrives, days, trains, printed in): to San Francisco, then from San Francisco. D = California Daylight Saving (SP), P = Pacific Standard (WP, UP)
TO_SF = [('6.30a', '6.50a', DAILY, 'No. 21 Pacific', 'D'), ('8.30a', '8.50a', DAILY, 'No. 57 Owl (estimated: no ferry time printed)', 'D'),
         ('9.00a', '9.20a', DAILY, 'No. 19 Klamath', 'D'), ('9.30a', '9.50a', DAILY, 'No. 23 Gold Coast, No. 73 Oakland Lark, No. 247 El Dorado, WP No. 39 Exposition Flyer', 'D'),
         ('9.55a', '10.15a', DAILY, 'No. 101 City of San Francisco', 'D'), ('12.00p', '12.20p', DAILY, 'No. 11 Cascade', 'D'), ('12.30p', '12.50p', DAILY, 'No. 13 Beaver', 'D'),
         ('4.30p', '4.50p', EXSUN, 'No. 243 Governor', 'D'), ('5.00p', '5.20p', EXSUN, 'No. 229 Governor', 'D'), ('6.30p', '6.50p', DAILY, 'No. 255, WP No. 1 Feather River Express', 'D'),
         ('7.00p', '7.20p', DAILY, 'No. 55', 'D'), ('7.30p', '7.50p', DAILY, 'No. 27 San Francisco Overland, No. 223 Senator', 'D'),
         ('8.10p', '8.30p', DAILY, 'No. 51 San Joaquin Daylight', 'D'), ('10.30p', '10.50p', SUN, 'No. 245 Sierra (Sundays)', 'D'), ('10.50p', '11.10p', EXSUN, 'No. 241 Sierra', 'D')]
FROM_SF = [('7.00a', '7.20a', DAILY, 'No. 250', 'D'), ('7.20a', '7.40a', DAILY, 'No. 224 Senator', 'D'), ('8.00a', '8.20a', DAILY, 'No. 52 San Joaquin Daylight', 'D'),
           ('10.00a', '10.20a', DAILY, 'No. 56', 'D'), ('10.00a', '10.20a', DAILY, 'WP No. 2 Feather River Express', 'P'), ('12.00p', '12.20p', DAILY, 'No. 28 San Francisco Overland', 'D'),
           ('1.30p', '1.50p', EXSUN, 'No. 246', 'D'), ('2.00p', '2.20p', EXSUN, 'No. 244', 'D'), ('5.00p', '5.20p', DAILY, 'No. 14 Beaver', 'D'), ('5.30p', '5.50p', DAILY, 'No. 248 El Dorado', 'D'),
           ('6.00p', '6.20p', DAILY, 'No. 102 City of San Francisco, No. 12 Cascade', 'D'), ('6.30p', '6.50p', DAILY, 'No. 58 Owl', 'D'), ('6.00p', '6.20p', DAILY, 'WP No. 40 Exposition Flyer', 'P'),
           ('8.00p', '8.20p', DAILY, 'No. 24 Gold Coast, No. 74 Oakland Lark', 'D'), ('8.35p', '8.55p', DAILY, 'No. 22 Pacific', 'D'), ('9.00p', '9.20p', DAILY, 'No. 20 Klamath, No. 26', 'D')]
def T(s_, tz):
    h, m = map(int, s_[:-1].split('.')); h = h % 12 + (12 if s_[-1] == 'p' else 0); return h * 3600 + m * 60 - (3600 if tz == 'D' else 0)
def txt(s_): return s_[:-1] + (' a.m.' if s_[-1] == 'a' else ' p.m.')
route = []; acc = 0.0; prev = None
for lon, lat in LANE:
    xy = fwd(lon, lat)
    if prev: acc += math.dist(xy, prev)
    prev = xy; route.append([round(lon, 6), round(lat, 6), round(acc, 1)])
SRC = ('Southern Pacific ferry: the sailings printed with the Oakland Pier trains (Official Guide, May 1948: SP Tables 15, 35, 104, 119, 135, 888; WP and UP tables). '
       '20 minutes across. Shown on the Pacific clock')
def stations(rev):
    pier = dict(PIER); pier = {k: pier[k] for k in ('name', 'lon', 'lat', 'principal', 'gid', 'note') if k in pier}
    sf = dict(name='San Francisco (Ferry Building)', lon=SF[0], lat=SF[1], principal=True, gid='PORT_SAN_FRANCISCO_FERRY_BUILDING',
              note='San Francisco, the Ferry Building (Union Ferry Depot), foot of Market Street (Brendan)')
    out = []
    for s_, i in ((pier, 0), (sf, len(route) - 1)):
        out.append(dict(s_, chain=route[i][2], mile=round(route[i][2] / MI, 1), lmile=round(route[i][2] / MI, 1), kml='', xy=[s_['lon'], s_['lat']]))
    return out
NEW = []
for key, label, sched, back in (('spf_w', 'Oakland Pier – San Francisco (SP ferry)', TO_SF, False), ('spf_e', 'San Francisco – Oakland Pier (SP ferry)', FROM_SF, True)):
    st = stations(back); r = route
    if back:
        r = [[p[0], p[1], round(route[-1][2] - p[2], 1)] for p in route[::-1]]; st = st[::-1]
        for s_ in st: s_['chain'] = round(route[-1][2] - s_['chain'], 1); s_['mile'] = s_['lmile'] = round(s_['chain'] / MI, 1)
    trips = []; seen = set()
    for a, b, svc, trains, tz in sched:
        ta, tb = T(a, tz), T(b, tz)
        if (ta, svc) in seen: continue
        seen.add((ta, svc))
        same = [x[3] for x in sched if T(x[0], x[4]) == ta and x[2] == svc]
        zone = 'California Daylight Saving time as the SP prints it' if tz == 'D' else 'Pacific Standard time as printed'
        note = (f"Southern Pacific ferry, {label.split(' (')[0]}: leaves {txt(a)}, arrives {txt(b)} ({zone}), with {'; '.join(same)}. "
                f"{'Sundays only' if svc == SUN else 'Daily except Sunday' if svc == EXSUN else 'Daily'}. Shown in Pacific Standard time.")
        trips.append(dict(id=f'SPF-{key[4:].upper()}-{ta // 3600:02d}{ta % 3600 // 60:02d}', num='SP Ferry', name='SP Ferry', svc=svc, dir=0,
                          stops=[[0, ta, ta, 1], [1, tb, tb, 1]], vessel='', note=note))
    NEW.append(dict(key=key, kind='v', label=label, mainline=True, water=True, livery='spf', src=SRC, owner='sp', route=r, stations=st,
                    dirLabels=['to ' + st[-1]['name'], ''], segments=[], trips=trips))
    print(f"{key}: {r[-1][2] / MI:.1f} mi, {len(trips)} sailings")
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('spf_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))))
cal = have('calendar.txt')
for c, d in ((DAILY, '1111111'), (EXSUN, '1111110'), (SUN, '0000001')):
    if c not in cal: app('calendar.txt', [[c, *d, '19480101', '19491231']])
gseen = have('stops.txt')
for L in NEW:
    st = L['stations']
    app('routes.txt', [['SPF_' + L['key'].upper(), 'SP', L['label'], 'SP ferry', 4, 'B22234', 'FFFFFF',
                        'Southern Pacific ferry San Francisco - Oakland Pier: the sailings printed with the Oakland Pier trains. Course drawn straight (Claude). Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    app('stops.txt', new); gseen |= {r[0] for r in new}
    for t in L['trips']:
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
        app('trips.txt', [['SPF_' + L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'SP ferry', 0, t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", 1] for k, (i, a, b, _) in enumerate(t['stops'], 1)])
