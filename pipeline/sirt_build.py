"""The Staten Island Rapid Transit (Brendan, 23 Dec 2026), a Baltimore & Ohio subsidiary, all electrified: St. George - Tottenville (Perth Amboy Division), St. George - South Beach and St. George - Arlington.
Official Guide, May 1948 (timetables_sirt/schedule.txt): the Tottenville trains' leaving times at the two ends are printed; no running times, no intermediate times, and for South Beach and Arlington only "at frequent
intervals". Claude's choices: 40 minutes to Tottenville, 14 to South Beach, 16 to Arlington, stations in between by distance (all estimated); South Beach and Arlington SIMULATED every 10 minutes in the weekday heavy hours
(7 - 9.30 a.m., 4.30 - 7 p.m.), 15 by day, 20 in the evening and on Sundays, 30 from 10 p.m. to 1 a.m. and 5 to 6 a.m., none between. The first train of each day's print (2.59 a.m.) belongs to that day; the night's last trains
run after midnight. Monday July 5 as a holiday. Track: Brendan's Baltimore & Ohio KMZ. Station points: Claude's, on the track. Run after bo_build."""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); MI = 1609.344
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
F = {f['properties']['name'].split('#')[1]: [p[:2] for p in f['geometry']['coordinates']] for f in json.load(open(os.path.join(HERE, 'traces', 'bo', 'bo.geojson')))['features'] if f['properties']['own'] == 'sirt'}
D = lambda a, b: math.hypot((b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), b[1] - a[1]) * 111195   # metres on the ground
def proj(P, q):
    k = math.cos(math.radians(q[1])); best = None
    for i, (a, b) in enumerate(zip(P, P[1:])):
        ax, ay, bx, by = (a[0] - q[0]) * k, a[1] - q[1], (b[0] - q[0]) * k, b[1] - q[1]; l = (bx - ax) ** 2 + (by - ay) ** 2
        t = max(0, min(1, -(ax * (bx - ax) + ay * (by - ay)) / l)) if l else 0; d = math.hypot(ax + t * (bx - ax), ay + t * (by - ay)) * 111195
        if best is None or d < best[0]: best = (d, i, t, [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
    return best
SG = [-74.0742, 40.6431]
def chain(*pcs):
    """pieces end to end from St. George, each turned to begin where the last one ended"""
    R = [SG]
    for g in pcs:
        g = [list(p) for p in F[g]]; g = g[::-1] if D(R[-1], g[-1]) < D(R[-1], g[0]) else g
        i = proj(g, R[-1]); assert i[0] < 200, i; R += [i[3]] + g[i[1] + 1:]
    return R
def upto(R, q): i = proj(R, q); return R[:i[1] + 1] + [i[3]]
P = dict(t=chain('389', '392'), b=chain('389', '390', '391'), a=chain('388'))
S = dict(t=[('St. George', *SG), ('Tompkinsville', -74.0748, 40.6369), ('Stapleton', -74.0752, 40.6278), ('Clifton', -74.0714, 40.6212), ('Grasmere', -74.0840, 40.6031), ('Old Town', -74.0873, 40.5966), ('Dongan Hills', -74.0960, 40.5888), ('Grant City', -74.1092, 40.5789), ('New Dorp', -74.1171, 40.5734),
            ('Oakwood Heights', -74.1262, 40.5655), ('Bay Terrace', -74.1369, 40.5564), ('Great Kills', -74.1514, 40.5513), ('Eltingville', -74.1647, 40.5446), ('Annadale', -74.1782, 40.5404), ('Huguenot', -74.1916, 40.5336), ('Princess Bay', -74.2000, 40.5255), ('Pleasant Plains', -74.2178, 40.5224),
            ('Richmond Valley', -74.2291, 40.5196), ('Atlantic', -74.2456, 40.5155), ('Tottenville', -74.2519, 40.5128)],
         b=[('St. George', *SG), ('Tompkinsville', -74.0748, 40.6369), ('Stapleton', -74.0752, 40.6278), ('Clifton', -74.0714, 40.6212), ('Rosebank', -74.0687, 40.6137), ('Belair Road', -74.0668, 40.6090), ('Fort Wadsworth', -74.0655, 40.6040), ('Arrochar', -74.0657, 40.5972), ('Cedar Avenue', -74.0668, 40.5933), ('South Beach', -74.0684, 40.5900)],
         a=[('St. George', *SG), ('New Brighton', -74.0898, 40.6455), ('Sailors\' Snug Harbor', -74.1020, 40.6447), ('Livingston', -74.1085, 40.6441), ('West Brighton', -74.1165, 40.6420), ('Port Richmond', -74.1310, 40.6405), ('Tower Hill', -74.1385, 40.6385), ('Elm Park', -74.1452, 40.6374), ('Mariners\' Harbor', -74.1572, 40.6350), ('Arlington', -74.1652, 40.6336)])
RUN = dict(t=40, b=14, a=16)
SKIP = {'t': ('Tompkinsville', 'Clifton')}                                 # not among the Perth Amboy Division's stations in the table
def mm(x): h, m = x[:-1].split('.'); return int(h) % 12 * 60 + int(m) + dict(a=0, p=720, n=1440)[x[-1]]
def times(s):
    out = []
    for x in s.split():
        if '-' not in x: out.append(mm(x)); continue
        r, n = x.split('/'); a, b = map(mm, r.split('-'))
        if n == '*': k = round((b - a) / 15.5); out += [round(a + (b - a) * i / k) for i in range(k + 1)]
        else: k = (b - a) // int(n); v = [a + int(n) * i for i in range(k + 1)]; out += v + ([b] if v[-1] != b and b - v[-1] >= int(n) / 2 else [])
    return sorted(set(out))
T = {}
for ln in open(os.path.join(HERE, 'timetables_sirt', 'schedule.txt')):
    if ln[0] in 'WS' and ' | ' in ln: d, e, s = [x.strip() for x in ln.split('|')]; T[d, e] = times(s)
def grid(day, off):
    t, out = 300 + off, []
    while t < 1500:
        out.append(t); h = t - 0
        t += 30 if h < 360 or h >= 1320 else 20 if day == 'S' or h >= 1140 else 10 if 420 <= h < 570 or 990 <= h < 1140 and day == 'W' else 15
    return out
NIGHT = 240                                                               # a print before 4 a.m. on its own day
WD = {'W': '0111110', 'S': '1000001'}                                     # Monday 5 July is the holiday
clock = lambda t: (lambda x: f"{(x // 60 - 1) % 12 + 1}.{x % 60:02d} {'a.m.' if x < 720 else 'p.m.'}")(int(t) % 1440)
NEW = []
for br, far, off in (('t', 'Tottenville', 0), ('b', 'South Beach', 4), ('a', 'Arlington', 8)):
    for up in (0, 1):
        pts = [x for x in S[br] if x[0] not in SKIP.get(br, ())]; R0 = upto(P[br], pts[-1][1:]); R, c = [], 0.0
        for p in (R0[::-1] if up else R0):
            if R:
                dd = D(R[-1], p)
                if dd < .05: continue
                c += dd
            R.append([round(p[0], 6), round(p[1], 6), round(c, 1)])
        pts = pts[::-1] if up else pts; st = []
        for i, (nm, *q) in enumerate(pts):
            d, j, u, w = proj(R, q); ch = 0.0 if i == 0 else c if i == len(pts) - 1 else R[j][2] + u * (R[j + 1][2] - R[j][2]); assert d < 260, (nm, d)
            st.append(dict(name=nm, chain=round(ch, 1), lon=round(w[0], 6), lat=round(w[1], 6), mile=round(ch / MI, 2), principal=nm in ('St. George', 'Tottenville', 'South Beach', 'Arlington', 'Clifton', 'New Dorp', 'Great Kills', 'Port Richmond'), kml='', gid='SIRT_' + nm.replace("'", '').replace('.', '').upper().replace(' ', '_'), note='Staten Island Rapid Transit station'))
        ch = [s['chain'] for s in st]; assert ch == sorted(ch), (br, up, [(s['name'], s['chain']) for s in st])
        n = len(st); mins = [round((RUN[br] - .4 * (n - 1)) * x / c + .4 * i, 1) for i, x in enumerate(ch)]
        W = {}
        for d, mask in WD.items():
            for t in (T[d, 'Tottenville' if up else 'St. George'] if br == 't' else grid(d, off + (7 if up else 0))):
                m = W.setdefault(t, [0] * 7)
                for k, x in enumerate(mask):
                    if x == '1': m[k] = 1
        trips = []
        for t, wk in sorted(W.items()):
            s0 = t * 60 - 14400; w = ''.join(map(str, wk))                 # New York daylight time to Pacific
            if s0 < 0: s0 += 86400; w = w[1:] + w[0]                       # before 4 a.m. daylight: the evening before on the Pacific clock
            elif s0 >= 86400: s0 -= 86400; w = w[-1] + w[:-1]
            note = f'Staten Island Rapid Transit train, leaving {clock(t)} New York daylight time. ' + ('Leaving time printed; running times estimated.' if br == 't' else 'SIMULATED: the Guide says only "at frequent intervals".')
            trips.append(dict(id=f"SIRT-{br.upper()}{'N' if up else 'S'}-{t:04d}", num='Train', name='', svc='W_' + w, dir=0, stops=[[i, s0 + int(m * 60), s0 + int(m * 60), 1 if br == 't' and i == 0 else 0] for i, m in enumerate(mins)], note=note))
        key = f'sirt_{br}{up}'
        NEW.append(dict(key=key, kind='RT', label='Staten Island Rapid Transit', mainline=True, owner='sirt', route=R, stations=st, dirLabels=['to ' + st[-1]['name'], ''], segments=[dict(owner='sirt', a=0.0, b=round(c, 1))], trips=trips,
                        src='Official Guide, May 1948: Staten Island Rapid Transit Railway' + ('; running times estimated' if br == 't' else '; simulated')))
        print(key, f'{c / MI:.1f} mi', len(trips), 'trips', mins)
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('sirt_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name): return set(r[0] for r in csv.reader(open(os.path.join(GT, name))) if r)
new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - have('calendar.txt'))
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
if 'SIRT' not in have('agency.txt'): app('agency.txt', [['SIRT', 'Staten Island Rapid Transit Railway', 'https://en.wikipedia.org/wiki/Staten_Island_Railway', 'America/Vancouver', 'en', '']])
seen = have('stops.txt'); fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
for L in NEW:
    st = L['stations']; app('routes.txt', [[L['key'].upper(), 'SIRT', 'SIRT', L['stations'][0]['name'] + ' – ' + st[-1]['name'], 1, '1D3461', 'FFFFFF', L['src'] + '. Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in seen]
    if new: app('stops.txt', new); seen |= {r[0] for r in new}
    app('shapes.txt', [[L['key'].upper(), f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
    for t in L['trips']:
        app('trips.txt', [[L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'SIRT', 0, L['key'].upper()]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", e] for k, (i, a, b, e) in enumerate(t['stops'], 1)])
