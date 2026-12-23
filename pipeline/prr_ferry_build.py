"""The Pennsylvania's Delaware River ferry, Philadelphia (Market Street Wharf) - Camden (Federal Street): the boats printed with the trains (P.R.R. Tables 32, 33; P.-R.S.L. Tables 2 - 9; Official Guide,
May 1948), both times as printed; written to timetables_prr/ferry.json by tools/prr_lines.py. Only those boats: others ran between them. The Camden slip is Brendan's (22 Dec 2026), the Philadelphia one
approximate (Claude); the course straight. Eastern standard time. Run after prr_build."""
import csv, json, math, os
from nrwn_graph import fwd, MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
CS = next((s for L in vd['lines'] if L['key'].startswith(('prr_', 'prsl_')) for s in L['stations'] if s.get('gid') == 'PRR_CAMDEN_FEDERAL_STREET_NJ'), None)
if CS is None: raise SystemExit('no Camden station: run prr_build first')
B = json.load(open(os.path.join(HERE, 'timetables_prr', 'ferry.json')))
def hm(x): return f"{(x // 60 - 1) % 12 + 1}.{x % 60:02d} {'a.m.' if x < 720 else 'p.m.'}"
NEW = []
WH = dict(name='Philadelphia (Market Street Wharf)', lon=-75.1407, lat=39.9497, principal=True, gid='PORT_PHILADELPHIA_MARKET_STREET_WHARF_PRR', note='Pennsylvania Railroad ferry slip, foot of Market Street, Philadelphia (Claude, approximate)')
CM = dict({x: CS[x] for x in ('principal', 'gid', 'note') if x in CS}, name='Camden (Federal Street)', lon=-75.13219, lat=39.94589)
for d in (0, 1):
    a, b = (WH, CM) if d == 0 else (CM, WH); n = math.dist(fwd(a['lon'], a['lat']), fwd(b['lon'], b['lat'])); r = [[a['lon'], a['lat'], 0.0], [b['lon'], b['lat'], round(n, 1)]]
    st = [dict(s, chain=c, mile=round(c / MI, 1), kml='', xy=[s['lon'], s['lat']]) for s, c in ((a, 0.0), (b, r[-1][2]))]; trips = []
    for dd, w, c, wk, nums in B:
        if dd != d: continue
        t0, t1 = (w, c) if d == 0 else (c, w)
        note = f"Pennsylvania Railroad ferry, {a['name']} - {b['name']}: leaves {hm(t0)}, arrives {hm(t1)} (Eastern standard time), with {'trains' if len(nums) > 1 else 'train'} {', '.join(nums)}. Only the boats printed with the trains are shown; others ran between them."
        t0, t1 = t0 * 60 - 10800, t1 * 60 - 10800
        if t0 < 0: t0 += 86400; t1 += 86400; wk = wk[1:] + wk[0]
        if t1 < t0: t1 += 86400
        trips.append(dict(id=f"PRRF-{d}-{w // 60:02d}{w % 60:02d}", num='PRR Ferry', name='PRR Ferry', svc='W_' + wk, dir=0, stops=[[0, t0, t0, 1], [1, t1, t1, 1]], vessel='', note=note))
    NEW.append(dict(key=f'prrf_{d}', kind='v', label=f"{a['name']} – {b['name']} (PRR ferry)", mainline=True, water=True, livery='prrf', owner='prr', route=r, stations=st, dirLabels=['to ' + b['name'], ''], segments=[], trips=trips,
                    src='Pennsylvania Railroad ferry: the sailings printed with the trains (Official Guide, May 1948, tables dated April 25, 1948)'))
    print(f"prrf_{d}: {n / MI:.1f} mi, {len(trips)} sailings")
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('prrf_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))) if r)
cal = have('calendar.txt'); new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - cal)
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
gseen = have('stops.txt')
for L in NEW:
    st = L['stations']
    app('routes.txt', [['' + L['key'].upper(), 'PRR', 'PRR ferry', L['label'], 4, '7C3030', 'FFFFFF', L['src'] + '. Course drawn straight (Claude). Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    if new: app('stops.txt', new); gseen |= {r[0] for r in new}
    fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
    for t in L['trips']:
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
        app('trips.txt', [['' + L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'PRR ferry', 0, t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", 1] for k, (i, a, b, _) in enumerate(t['stops'], 1)])
