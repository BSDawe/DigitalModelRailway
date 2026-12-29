"""The Chicago & Western Indiana's suburban trains, Dearborn Station - Dolton (Brendan, 28 Dec 2026), from its Suburban Time Table of September 28, 1947 (timetables_cwi/suburban_1947.txt; Jon Roma's collection). A terminal company owned by its tenants, so trains and track are in the joint colour (own cwi, the same as union).
Track: the C. & W. I. as drawn for the Monon to 81st Street, from there the Dolton Branch on Brendan's trace (traces/cwi/dolton_brendan.geojson). Station points (Claude): by their street on the track; Sheldon Park, Kensington and Dolton by the printed miles. The track ends at Dolton station (Brendan, 28 Dec 2026). Run after shortlines_build and wab_build."""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); MI = 1609.344
vp = os.path.join(HERE, 'viz_data.json'); vd = json.load(open(vp)); K = {L['key']: L for L in vd['lines']}
D = lambda a, b: math.hypot((b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), b[1] - a[1]) * 111195
END = 41.7490                                                             # 81st Street: the Dolton Branch leaves the main line
P = [p[:2] for p in K['monon']['route'] if p[1] > END and p[0] < -87.62]; P = P if P[0][1] > P[-1][1] else P[::-1]
B = [p for p in json.load(open(os.path.join(HERE, 'traces', 'cwi', 'dolton_brendan.geojson')))['features'][0]['geometry']['coordinates'][::-1] if p[1] < END - .0008]
STREET = {'55th Street': 41.7943, '59th Street': 41.7870, 'Normal Park': 41.7707, 'Hamilton Park': 41.7634, 'Auburn Park': 41.7507, 'Oakdale': 41.7288, 'Euclid Park': 41.7160, 'Fernwood': 41.7069, 'North Roseland': 41.6997, 'Roseland': 41.6924, '134th Street': 41.6505}
GID = {'Chicago': 'CN_CHICAGO_DEARBORN_ILL', '47th Street': 'WAB_FORTY_SEVENTH_STREET_IL', 'Englewood': 'WAB_ENGLEWOOD_63D_ST_IL'}
old = {s['gid']: s for k in ('monon', 'wab_t011') for s in K[k]['stations']}
def at_lat(y): a, b = next((a, b) for a, b in zip(R, R[1:]) if a[1] >= y >= b[1]); f = (a[1] - y) / ((a[1] - b[1]) or 1); return [round(a[0] + f * (b[0] - a[0]), 6), round(y, 6)]
rows = [[x.strip() for x in l.replace('||', '|').split('|')] for l in open(os.path.join(HERE, 'timetables_cwi', 'suburban_1947.txt')) if l[0] != '#' and '|' in l]
R, c = [], 0.0
for p in P + B:
    if R: c += D(R[-1], p)
    R.append([round(p[0], 6), round(p[1], 6), round(c, 1)])
def chain(q):
    k = math.cos(math.radians(q[1])); b = (9e9, 0)
    for u, v in zip(R, R[1:]):
        x, y = (v[0] - u[0]) * k, v[1] - u[1]; m = x * x + y * y or 1; t = max(0, min(1, ((q[0] - u[0]) * k * x + (q[1] - u[1]) * y) / m)); d = math.hypot((u[0] + t * (v[0] - u[0]) - q[0]) * k, u[1] + t * (v[1] - u[1]) - q[1]) * 111195
        b = min(b, (d, u[2] + t * (v[2] - u[2])))
    assert b[0] < 80, (q, b); return round(b[1], 1)
def at_mile(m):                                                       # printed miles on from Roseland
    c0 = chain(at_lat(STREET['Roseland'])) + (m - 12.7) * MI; u, v = next((u, v) for u, v in zip(R, R[1:]) if u[2] <= c0 <= v[2]); f = (c0 - u[2]) / (v[2] - u[2]); return [round(u[0] + f * (v[0] - u[0]), 6), round(u[1] + f * (v[1] - u[1]), 6)]
ST = []
for r in rows:
    n = r[0]; g = GID.get(n) or 'CWI_' + n.upper().replace(' ', '_') + '_IL'; q = (old[g]['lon'], old[g]['lat']) if g in old else at_lat(STREET[n]) if n in STREET else at_mile(float(r[1])); ch = chain(q)
    ST.append(dict(name=old[g]['name'] if g in old else n + (', Chicago' if 'Street' in n else ', Ill.'), chain=ch, lon=round(q[0], 6), lat=round(q[1], 6), mile=float(r[1]) if r[1] != '-' else round(13.7 + 2.9 * .82, 1), principal=n in ('Chicago', 'Englewood', 'Kensington', 'Dolton'), kml='', gid=g, note='Chicago & Western Indiana station'))
assert [s['chain'] for s in ST] == sorted(s['chain'] for s in ST); R[:] = [q for q in R if q[2] < ST[-1]['chain'] - 1] + [[ST[-1]['lon'], ST[-1]['lat'], ST[-1]['chain']]]; TOT = R[-1][2]; brk = next(p[2] for p in R if p[1] <= P[-1][1])
DAY = dict(X=('W_1111110', 'daily except Sunday'), W=('W_1111100', 'daily except Saturday and Sunday'), S=('W_0000010', 'Saturday only'))
def tm(x): h, m = x[:-1].split('.'); return ((int(h) % 12) + (12 if x[-1] == 'p' else 0) - 2) * 3600 + int(m) * 60
SRC = 'Chicago & Western Indiana Railroad, Suburban Time Table, September 28, 1947 (collection of Jon Roma)'; TR = []
for j, (n, d) in enumerate([(69, 'X'), (71, 'W'), (73, 'W'), (75, 'X'), (105, 'S'), (66, 'X'), (68, 'X'), (72, 'W'), (100, 'S')]):
    s = [[i, tm(r[2 + j]), tm(r[2 + j]), 1] for i, r in enumerate(rows) if r[2 + j] != '-']; up = j > 4; s = s[::-1] if up else s; assert all(a[1] <= b[1] for a, b in zip(s, s[1:])), n
    TR.append(dict(id=f'CWI-{n}', num=str(n), name='', svc=DAY[d][0], dir=int(up), stops=s, note=f'Chicago & Western Indiana suburban train, {DAY[d][1]}. ' + ('The 26 minutes from Sheldon Park to Kensington are as printed. ' if n == 71 else '') + 'Timetable of September 28, 1947. Central Standard Time as printed, shown two hours earlier, in Pacific time.'))
cut = lambda a, b, o, **k: dict(owner=o, a=round(a, 1), b=round(b, 1), **k)
LINE = dict(key='cwi', kind='QW', label='Chicago & Western Indiana', mainline=True, owner='cwi', src=SRC, route=R, stations=ST, dirLabels=['to Dolton', 'to Chicago'], segments=[cut(0, brk, 'none'), cut(brk, TOT, 'cwi')], trips=TR)
print(f'cwi: {TOT / MI:.1f} mi (16.6 printed);', ', '.join(f"{s['name'].split(',')[0]} {s['chain'] / MI:.1f}/{s['mile']}" for s in ST), len(TR), 'trips')
if os.environ.get('CWI_DRY'): raise SystemExit
vd['lines'] = [x for x in vd['lines'] if x['key'] != 'cwi'] + [LINE]; open(vp, 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name): return set(r[0] for r in csv.reader(open(os.path.join(GT, name))) if r)
if 'CWI' not in have('agency.txt'): app('agency.txt', [['CWI', 'Chicago & Western Indiana Railroad', 'https://en.wikipedia.org/wiki/Chicago_and_Western_Indiana_Railroad', 'America/Vancouver', 'en', '']])
cal, stp = have('calendar.txt'), have('stops.txt')
for v, _ in DAY.values():
    if v not in cal: app('calendar.txt', [[v, *v[2:], '19480705', '19480711']])
app('stops.txt', [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in ST if s['gid'] not in stp])
app('routes.txt', [['CWI', 'CWI', 'C&WI', 'Dearborn Station – Englewood – Dolton', 2, '8C8279', 'FFFFFF', SRC + '. Times on the Pacific clock.']])
app('shapes.txt', [['CWI_0', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{p[2]:.1f}'] for i, p in enumerate(R)] + [['CWI_1', f'{p[1]:.6f}', f'{p[0]:.6f}', i, f'{TOT - p[2]:.1f}'] for i, p in enumerate(R[::-1])])
for t in TR:
    app('trips.txt', [['CWI', t['svc'], t['id'], ST[t['stops'][-1][0]]['name'], 'No. ' + t['num'], t['dir'], f"CWI_{t['dir']}"]])
    app('stop_times.txt', [[t['id'], fmt(a), fmt(b), ST[i]['gid'], k, f"{(TOT - ST[i]['chain'] if t['dir'] else ST[i]['chain']):.1f}", tp] for k, (i, a, b, tp) in enumerate(t['stops'], 1)])
