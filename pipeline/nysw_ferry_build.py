"""The Chambers Street ferry (Erie Railroad), New York - Pavonia Terminal, Jersey City: the boats printed with the Erie's trains (timetables_erie/ferry.json, both times printed; V503) and with the New York,
Susquehanna & Western's (the Chambers Street time printed, 10 minutes across: Claude; Eastern Daylight time in its tables). Little boats, like the West Shore's (Brendan, 11 Dec 2026).
Pacific (standard) clock. Course straight, slip approximate (Claude). Run after nysw_build."""
import csv, json, math, os, sys
import ab_table
from nrwn_graph import fwd, MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
sys.path.insert(0, os.path.join(HERE, 'tools')); from nysw_gen import X, S, TF, TS, K, KH
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
JC = next((s for L in vd['lines'] if L['key'].startswith('nysw_') for s in L['stations'] if s.get('gid') == 'ERIE_JERSEY_CITY_N_J'), None)
if JC is None: raise SystemExit('no Jersey City station: run nysw_build first')
SLIP = ('New York (Chambers Street ferry)', (-74.0135, 40.7175), 'PORT_NEW_YORK_CHAMBERS_ST_ERIE'); CROSS = 600
# (train, days, 24-hour time printed at Chambers Street)
TO = [('907', X, 6.15), ('915', TF, 11.40), ('951', K, 12.30), ('953', K, 13.20), ('919', TS, 16.30), ('923', TF, 17.15), ('927', TF, 17.20), ('957', K, 17.38), ('929', TF, 17.48), ('931', X, 18.30),
      ('933', TS, 21.40), ('909', S, 9.10), ('937', S, 22.15)]
FROM = [('904', X, 6.39), ('906', X, 7.44), ('908', TF, 8.11), ('910', TF, 8.26), ('960', KH, 8.43), ('912', TF, 8.43), ('916', TS, 9.03), ('920', TS, 11.04), ('950', K, 16.34), ('924', TF, 17.02),
        ('934', 'Mon,Sun', 21.54), ('914', S, 7.54)]
sec = lambda h: int(h) * 3600 + round(h % 1 * 100) * 60
svc = lambda days: 'W_' + ''.join(map(str, ab_table.weekdays(days)))
def hm(x): return f"{(x // 3600 - 1) % 12 + 1}.{x % 3600 // 60:02d} {'a.m.' if x % 86400 < 43200 else 'p.m.'}"
EB = json.load(open(os.path.join(HERE, 'timetables_erie', 'ferry.json')))       # tools/erie_lines.py
NEW = []
for d, T in ((0, TO), (1, FROM)):
    pts = [SLIP[1], (JC['lon'], JC['lat'])][::1 if d == 0 else -1]; n = math.dist(fwd(*pts[0]), fwd(*pts[1])); r = [[*pts[0], 0.0], [*pts[1], round(n, 1)]]
    slip = dict(name=SLIP[0], lon=SLIP[1][0], lat=SLIP[1][1], principal=True, gid=SLIP[2], note='Erie Railroad ferry slip, foot of Chambers Street, Manhattan (Claude, approximate)')
    jc = {x: JC[x] for x in ('name', 'lon', 'lat', 'principal', 'gid', 'note') if x in JC}
    st = [dict(s, chain=(0.0 if i == 0 else r[-1][2]), mile=round((0.0 if i == 0 else n) / MI, 1), kml='', xy=[s['lon'], s['lat']]) for i, s in enumerate([slip, jc][::1 if d == 0 else -1])]
    by = {}
    for num, days, h in T:                      # one sailing per time, on every day any of its trains runs
        x = by.setdefault(sec(h), [[], '0' * 7]); x[0].append(num); x[1] = ''.join(max(a, b) for a, b in zip(x[1], svc(days)[2:]))
    for x in st:
        if x['gid'] == JC['gid']: x['name'] = 'Pavonia Terminal'
    trips = []; S = {}                                         # Pacific seconds at Chambers Street -> [seconds at the other end, days, the trains]: the Erie's sailings (both times printed), then the NYS&W's
    for dd, w, c, wk, nums in EB:
        if dd == d: S[w * 60] = [w * 60 + ((c - w) * 60 if d == 0 else -((w - c) % 1440) * 60), wk, ['Erie ' + ', '.join(n if n[0] == 'a' else n for n in nums)], True]
    for t, (nums, wk) in sorted(by.items()):
        h = (t - 3600) % 86400                                   # daylight to standard time
        x = S.setdefault(h, [h + CROSS if d == 0 else h - CROSS, '0' * 7, [], False]); x[1] = ''.join(max(a, b) for a, b in zip(x[1], wk)); x[2].append('New York, Susquehanna & Western No. ' + ', '.join(nums))
    for w, (c, wk, tr, both) in sorted(S.items()):
        t0, t1 = (w, c) if d == 0 else (c, w)
        note = (f"Erie Railroad ferry, {st[0]['name']} - {st[1]['name']}: leaves {hm(t0 % 86400)}, arrives {hm(t1 % 86400)} (Eastern standard time; " + ('both times printed' if both else 'the Chambers Street time printed, the other end estimated')
                + f"), with {' and '.join(tr)}. Only the boats printed with the trains are shown.")
        t0 -= 10800; t1 -= 10800
        if t0 < 0: t0 += 86400; t1 += 86400; wk = wk[1:] + wk[0]
        trips.append(dict(id=f"ERIEF-{d}-{w // 3600:02d}{w % 3600 // 60:02d}", num='Erie Ferry', name='Erie Ferry', svc='W_' + wk, dir=0, stops=[[0, t0, t0, 1], [1, t1, t1, 1]], vessel='', note=note))
    NEW.append(dict(key=f'erief_{d}', kind='v', label=f"{st[0]['name']} – {st[1]['name']} (Erie ferry)", mainline=True, water=True, livery='erief', owner='erie', route=r, stations=st,
                    dirLabels=['to ' + st[-1]['name'], ''], segments=[], trips=trips, src="Erie Railroad ferry: the sailings printed with the Erie's and the New York, Susquehanna & Western's trains (Official Guide, April 25, 1948)"))
    print(f"erief_{d}: {n / MI:.1f} mi, {len(trips)} sailings")
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('erief_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))) if r)
cal = have('calendar.txt'); new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - cal)
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
gseen = have('stops.txt')
for L in NEW:
    st = L['stations']
    app('routes.txt', [['' + L['key'].upper(), 'ERIE', 'Erie ferry', L['label'], 4, '2A7F62', 'FFFFFF', L['src'] + '. Course drawn straight (Claude). Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in gseen]
    if new: app('stops.txt', new); gseen |= {r[0] for r in new}
    fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
    for t in L['trips']:
        app('shapes.txt', [[t['id'], f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
        app('trips.txt', [['' + L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'Erie ferry', 0, t['id']]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", 1] for k, (i, a, b, _) in enumerate(t['stops'], 1)])
if 'ERIE' not in have('agency.txt'): app('agency.txt', [['ERIE', 'Erie Railroad', 'https://en.wikipedia.org/wiki/Erie_Railroad', 'America/Vancouver', 'en', '']])
