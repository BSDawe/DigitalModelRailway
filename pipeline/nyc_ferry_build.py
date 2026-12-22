"""The New York Central's West Shore ferries, New York (Cortlandt Street and West 42d Street) - Weehawken (Brendan, 11 Dec 2026: "connecting ferries ... not train ferries,
so they should show a little boat rather than the train running through"). Each sailing is the ferry printed with a West Shore train in NYC Tables 79 and 80 (the New York rows of
on_nycfull_t079.csv, t080.csv, t080r.csv): leaving the slip at the printed time and reaching Weehawken in time for the train (Claude: 10 minutes from West 42d Street, 15 from
Cortlandt Street, and at least 4 minutes before the train leaves); from Weehawken 5 minutes after the train arrives, reaching the slip at the printed time. Passengers only.
Boats unnamed. Course: straight across the Hudson (Claude). Eastern standard time as printed, shown on the Pacific clock. Run after nyc_build (the Weehawken station)."""
import csv, json, math, os, re
import ab_table
from nrwn_graph import fwd, MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
WEE = next((s for L in vd['lines'] if L['key'].startswith('nycus') for s in L['stations'] if s.get('gid') == 'NYC_WEEHAWKEN_N_J'), None)
if WEE is None: raise SystemExit('no Weehawken station: run nyc_build first')
SLIPS = {'c': ('New York (Cortlandt Street ferry)', (-74.0135, 40.7105), 'PORT_NEW_YORK_CORTLANDT_ST_WEST_SHORE', 15 * 60,
               [(-74.0135, 40.7105), (-74.0205, 40.7160), (-74.0215, 40.7450)]),
         'w': ('New York (West 42d Street ferry)', (-74.0035, 40.7615), 'PORT_NEW_YORK_WEST_42D_ST_WEST_SHORE', 10 * 60, [(-74.0035, 40.7615)])}
ROW = {'New York (Foot Cortlandt St.)': 'c', 'New York (Cortlandt Street)': 'c', 'New York (Foot West 42d St.)': 'w', 'New York (West 42d Street)': 'w'}
WK = ab_table.weekdays
def svc(days): return 'W_' + ''.join(map(str, WK(days)))
def hm(x): x %= 86400; return f"{(x // 3600 - 1) % 12 + 1}.{x % 3600 // 60:02d} {'a.m.' if x % 86400 < 43200 else 'p.m.'}"
out = {'c0': [], 'c1': [], 'w0': [], 'w1': []}
for fn in ('on_nycfull_t079.csv', 'on_nycfull_t080.csv', 'on_nycfull_t080r.csv'):
    tab = ab_table.load(os.path.join(HERE, fn)); R = tab['rows']
    for tr in tab['trains']:
        wee = next((ab_table.cell(r.get(tr['col'], '')) for r in R if r['station'] == 'Weehawken'), None)
        if not wee: continue
        for r in R:
            k = ROW.get(r['station']); c = ab_table.cell(r.get(tr['col'], '')) if k else None
            if not c: continue
            name = (tr.get('name') + ' ' if tr.get('name') else '') + f"No. {tr['num']}"
            if tr['dir'] == 'down':                     # to Weehawken for the train
                t0 = c[1]; t1 = min(t0 + SLIPS[k][3], wee[1] - 240)
                if t1 <= t0 + 300: t1 = t0 + 300
                out[k + '0'].append((t0, t1, svc(tr['days']), name, fn))
            else:                                        # from Weehawken after the train
                t1 = c[0]; t0 = max(wee[0] + 300, t1 - SLIPS[k][3])
                if t0 >= t1 - 300: t0 = t1 - 300
                out[k + '1'].append((t0, t1, svc(tr['days']), name, fn))
# the New York, Ontario & Western's trains, Table 1 (April 25, 1948; Brendan's image, 22 Dec 2026): (slip, time at the slip, time at Weehawken, days, train)
_t = lambda h, m: h * 3600 + m * 60
for k, d, ts, tw, days, n in (('c', 0, _t(6, 50), _t(7, 25), 'ex Sun', 11), ('w', 0, _t(7, 15), _t(7, 25), 'ex Sun', 11), ('w', 0, _t(6, 55), _t(7, 10), 'Sun', 37),
                              ('w', 1, _t(20, 20), _t(20, 4), 'Sun', 12), ('w', 1, _t(21, 38), _t(21, 20), 'ex Sun', 6)):
    a, b = (ts, min(ts + SLIPS[k][3], tw - 240)) if d == 0 else (max(tw + 300, ts - SLIPS[k][3]), ts)
    out[k + str(d)].append((a, max(b, a + 300), svc(days), f'New York, Ontario & Western No. {n}', 'nyow'))
NEW = []
for k in ('c', 'w'):
    nm, pt, g, _, lane = SLIPS[k]
    pts = lane + [(WEE['lon'], WEE['lat'])]; route = []; acc = 0.0; prev = None
    for lon, lat in pts:
        xy = fwd(lon, lat)
        if prev: acc += math.dist(xy, prev)
        prev = xy; route.append([round(lon, 6), round(lat, 6), round(acc, 1)])
    slip = dict(name=nm, lon=pt[0], lat=pt[1], principal=True, gid=g, note=f'{nm}: the West Shore ferry slip, Manhattan (Claude, approximate)')
    wee = {x: WEE[x] for x in ('name', 'lon', 'lat', 'principal', 'gid', 'note') if x in WEE}
    for d in (0, 1):
        r = route if d == 0 else [[p[0], p[1], round(route[-1][2] - p[2], 1)] for p in route[::-1]]
        st = [slip, wee] if d == 0 else [wee, slip]
        st = [dict(s, chain=(0.0 if i == 0 else r[-1][2]), mile=round((0.0 if i == 0 else r[-1][2]) / MI, 1), kml='', xy=[s['lon'], s['lat']]) for i, s in enumerate(st)]
        trips = []; seen = {}
        for t0, t1, sv, train, fn in sorted(out[k + str(d)]):     # one sailing per departure time, on every day any of its trains runs (Brendan, 12 Dec 2026: duplicates)
            if t0 in seen:
                x = seen[t0]; x['t1'] = min(x['t1'], t1); x['with'].append(train)
                x['sv'] = 'W_' + ''.join('1' if a == '1' or b == '1' else '0' for a, b in zip(x['sv'][2:], sv[2:])); continue
            seen[t0] = dict(t0=t0, t1=t1, sv=sv, **{'with': [train]})
        for x in seen.values():
            t0, t1 = x['t0'] - 10800, x['t1'] - 10800
            if t0 < 0: t0 += 86400; t1 += 86400
            note = (f"West Shore ferry, {st[0]['name']} - {st[1]['name']}: leaves {hm(x['t0'])}, arrives {hm(x['t1'])} (Eastern standard time; "
                    f"{'the slip time printed' if d == 0 else 'the slip arrival printed'}, the other end estimated), with {', '.join(dict.fromkeys(x['with']))}. Shown in Pacific time.")
            trips.append(dict(id=f"NYCF-{k.upper()}{d}-{x['t0'] // 3600:02d}{x['t0'] % 3600 // 60:02d}-{x['sv'][2:]}", num='NYC Ferry', name='NYC Ferry', svc=x['sv'], dir=0,
                              stops=[[0, t0, t0, 1], [1, t1, t1, 1]], vessel='', note=note))
        key = f'nycf_{k}{d}'
        NEW.append(dict(key=key, kind='v', label=f"{st[0]['name']} – {st[1]['name']} (NYC ferry)", mainline=True, water=True, livery='nycf', owner='nyc', route=r, stations=st,
                        dirLabels=['to ' + st[-1]['name'], ''], segments=[], trips=trips,
                        src='New York Central (West Shore) ferry: the sailings printed with the West Shore trains (Official Guide, April 25, 1948, NYC Tables 79 and 80)'))
        print(f"{key}: {r[-1][2] / MI:.1f} mi, {len(trips)} sailings")
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('nycf_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))) if r)
cal = have('calendar.txt'); new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - cal)
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
gseen = have('stops.txt')
for L in NEW:
    st = L['stations']
    app('routes.txt', [['NYCF_' + L['key'].upper(), 'NYC', 'NYC ferry', L['label'], 4, '3D3D3D', 'FFFFFF', L['src'] + '. Course drawn straight (Claude). Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    if new: app('stops.txt', new); gseen |= {r[0] for r in new}
    fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
    for t in L['trips']:
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
        app('trips.txt', [['NYCF_' + L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'NYC ferry', 0, t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", 1] for k, (i, a, b, _) in enumerate(t['stops'], 1)])
