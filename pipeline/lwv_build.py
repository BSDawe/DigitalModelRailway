"""The Lackawanna & Wyoming Valley Railroad, the Laurel Line (Brendan, 24 Dec 2026), third-rail interurban Scranton - Pittston - Wilkes-Barre. Official Guide, May 1948 (timetables_lwv/laurel_line.txt): one specimen
train each way with every stop, and the leaving times of all the weekday trains; the other trains' times are the specimen's, moved. Sundays: the Guide says only "Frequent Sunday Service": SIMULATED hourly, 6.00 a.m. to
midnight (Claude). Monday July 5 as a weekday (the page says nothing of holidays). Eastern Standard Time. Track: OpenStreetMap with Brendan's pieces (tools/lwv_import.py). Stations at their printed miles, scaled to the
track (18.0 miles, 19 printed); those printed without a mile by the running time."""
import csv, json, math, os
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs'); MI = 1609.344
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
RT = json.load(open(os.path.join(HERE, 'traces', 'lwv', 'laurel_line.geojson')))['features'][0]['geometry']['coordinates']
D = lambda a, b: math.hypot((b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), b[1] - a[1]) * 111195
def mm(x): h, m = x.strip(' f')[:-1].split('.'); return int(h) % 12 * 60 + int(m) + dict(a=0, p=720, n=1440)[x.strip()[-1]]
ST, LV = [], {}
for ln in open(os.path.join(HERE, 'timetables_lwv', 'laurel_line.txt')):
    if ln[0] == '#' or '|' not in ln: continue
    f = [x.strip() for x in ln.split('|')]
    if len(f) == 4: ST.append([f[1].lstrip('+'), None if f[0] == '-' else float(f[0]), *((lambda h: int(h[0]) * 60 + int(h[1]))(x.strip('fa').split('.')) for x in f[2:]), f[1][0] == '+'])
    else:
        t = []
        for x in f[1].split():
            if '-' in x: r, n = x.split('/'); a, b = map(mm, r.split('-')); assert (b - a) % int(n) == 0; t += range(a, b + 1, int(n))
            else: t.append(mm(x))
        LV[f[0]] = sorted(t)
assert (len(ST), len(LV['Scranton']), len(LV['Wilkes-Barre'])) == (18, 36, 37), (len(ST), [len(v) for v in LV.values()])
for i, s in enumerate(ST):                                                      # no mile printed: by the running time, both ways
    if s[1] is None:
        a = max(k for k in range(i) if ST[k][1] is not None); b = min(k for k in range(i, len(ST)) if ST[k][1] is not None)
        s[1] = ST[a][1] + (ST[b][1] - ST[a][1]) * sum((s[j] - ST[a][j]) / ((ST[b][j] - ST[a][j]) or 1) for j in (2, 3)) / 2
SUN = {'Scranton': list(range(360, 1441, 60)), 'Wilkes-Barre': list(range(345, 1426, 60))}
clock = lambda t: (lambda x: f"{(x // 60 - 1) % 12 + 1}.{x % 60:02d} {'a.m.' if x < 720 else 'p.m.'}")(int(t) % 1440)
NEW = []
for up in (0, 1):
    R, c = [], 0.0
    for p in (RT[::-1] if up else RT):
        if R: c += D(R[-1], p)
        R.append([round(p[0], 6), round(p[1], 6), round(c, 1)])
    S = ST[::-1] if up else ST; st, mins = [], []
    for s in S:
        ch = (19 - s[1] if up else s[1]) / 19 * c; i = max(0, min(len(R) - 2, next((k for k, q in enumerate(R) if q[2] > ch), len(R)) - 1)); u = (ch - R[i][2]) / ((R[i + 1][2] - R[i][2]) or 1); u = max(0, min(1, u))
        st.append(dict(name=('River Street, Wilkes-Barre' if s[0].startswith('River') else s[0]) + ', Pa.', chain=round(ch, 1), lon=round(R[i][0] + u * (R[i + 1][0] - R[i][0]), 6), lat=round(R[i][1] + u * (R[i + 1][1] - R[i][1]), 6), mile=round(s[1], 1),
                       principal=s[4], kml='', gid='LWV_' + s[0].upper().replace('(', '').replace(')', '').replace(' ', '_').replace('-', '_') + '_PA', note='Lackawanna & Wyoming Valley (Laurel Line) station'))
        mins.append(s[3 if up else 2] - S[0][3 if up else 2])
    assert mins == sorted(mins) and [x['chain'] for x in st] == sorted(x['chain'] for x in st)
    e = S[0][0]; W = {}
    for ts, mask, sim in ((LV[e], '1111110', 0), (SUN[e], '0000001', 1)):
        for t in ts: W[t, sim] = mask
    trips = []
    for (t, sim), w in sorted(W.items()):
        s0 = t * 60 - 10800
        if s0 < 0: s0 += 86400; w = w[1:] + w[0]                                # before 3 a.m. Eastern: the evening before on the Pacific clock
        spec = not sim and t == S[0][3 if up else 2]
        note = f'Laurel Line train, leaving {clock(t)} Eastern Standard Time. ' + ('SIMULATED: the Guide says only "Frequent Sunday Service".' if sim else 'The specimen train: every time printed.' if spec else "Leaving time printed; the other times by the Guide's specimen train.")
        trips.append(dict(id=f"LWV-{'N' if up else 'S'}{t:04d}{'S' if sim else ''}", num='Train', name='', svc='W_' + w, dir=0, stops=[[i, s0 + m * 60, s0 + m * 60, 1 if spec or (i == 0 and not sim) else 0] for i, m in enumerate(mins)], note=note))
    NEW.append(dict(key=f'lwv_{"n" if up else "s"}', kind='LW', label='Laurel Line', mainline=True, owner='lwv', route=R, stations=st, dirLabels=['to ' + S[-1][0], ''], segments=[dict(owner='none' if up else 'lwv', a=0.0, b=round(c, 1))], trips=trips,
                    src='Official Guide, May 1948: Lackawanna & Wyoming Valley Railroad (the Laurel Line), April, 1948; Sundays simulated'))
    print(NEW[-1]['key'], f'{c / MI:.1f} mi', len(trips), 'trips', [(s['name'][:12], s['mile'], m) for s, m in zip(st, mins)])
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('lwv_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name): return set(r[0] for r in csv.reader(open(os.path.join(GT, name))) if r)
new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - have('calendar.txt'))
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
if 'LWV' not in have('agency.txt'): app('agency.txt', [['LWV', 'Lackawanna & Wyoming Valley Railroad (Laurel Line)', 'https://en.wikipedia.org/wiki/Lackawanna_and_Wyoming_Valley_Railroad', 'America/Vancouver', 'en', '']])
seen = have('stops.txt'); fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
for L in NEW:
    st = L['stations']; app('routes.txt', [[L['key'].upper(), 'LWV', 'LWV', L['stations'][0]['name'] + ' – ' + st[-1]['name'], 2, '566B2F', 'FFFFFF', L['src'] + '. Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in seen]
    if new: app('stops.txt', new); seen |= {r[0] for r in new}
    app('shapes.txt', [[L['key'].upper(), f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
    for t in L['trips']:
        app('trips.txt', [[L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'LWV', 0, L['key'].upper()]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", e] for k, (i, a, b, e) in enumerate(t['stops'], 1)])
