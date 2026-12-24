"""The Hudson & Manhattan Railroad (Brendan, 23 Dec 2026): Hudson Terminal - Newark (joint with the Pennsylvania), Hudson Terminal - Hoboken, 33rd Street - Hoboken and 33rd Street - Journal Square.
SIMULATED: the Official Guide, May 1948, prints running times between stations and headways, no trains: 3 minutes in the weekday heavy hours (Newark 6), 5 to 10 at other hours until midnight, "day and night".
The four services are the pairs of stations with no transfer sign (A, B) in its running-time table. Claude's choices (offered to Brendan 23 Dec 2026): heavy hours 7.00 - 9.30 a.m. and 4.30 - 7.00 p.m. (Saturdays
the morning only), otherwise 6 minutes by day (Newark 10, as its printed times run) and 10 in the evening, before 7 a.m. and on Sundays; every 30 minutes from midnight to 5 (the Newark connections printed at night are 30 minutes
apart); Monday July 5 as a Sunday, as the connections are signed. Clock: New York daylight time. The Newark trains are fitted to the real times in timetables_hm/newark_connections.txt, others spaced evenly between.
Track: NJDOT's PATH line (NJGIN / NJDOT open data, Brendan); at Hudson Terminal the pre-1971 loop at Church Street, from the ends of the two tubes, is Claude's estimate. As far as Journal
Square they have their own track beside the Pennsylvania (Brendan, 23 Dec 2026), on its south-west side ('par': moved aside where the two traces lie together); west of there they run on the Pennsylvania's track. Times between Hoboken / Erie and 33rd Street are divided by distance (estimated). Run after prr_build and dlw_build (shared stations)."""
import csv, json, math, os
from nrwn_graph import MI
HERE = os.path.dirname(os.path.abspath(__file__)); GT = os.path.join(HERE, 'gtfs')
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
F = [f['geometry']['coordinates'] for f in json.load(open(os.path.join(HERE, 'traces', 'hm', 'njdot_path_rail_line.geojson')))['features']]
D = lambda a, b: math.hypot((b[0] - a[0]) * math.cos(math.radians((a[1] + b[1]) / 2)), b[1] - a[1]) * 111195   # metres on the ground (fwd's projection stretches the east by a fifth)
def proj(P, q):
    k = math.cos(math.radians(q[1])); best = None
    for i, (a, b) in enumerate(zip(P, P[1:])):
        ax, ay, bx, by = (a[0] - q[0]) * k, a[1] - q[1], (b[0] - q[0]) * k, b[1] - q[1]; l = (bx - ax) ** 2 + (by - ay) ** 2
        t = max(0, min(1, -(ax * (bx - ax) + ay * (by - ay)) / l)) if l else 0; d = math.hypot(ax + t * (bx - ax), ay + t * (by - ay)) * 111195
        if best is None or d < best[0]: best = (d, i, t, [a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1])])
    return best
def cut(P, a, b):
    """the part of P between the points nearest a and b, in that direction"""
    A, B = proj(P, a), proj(P, b)
    if (A[1], A[2]) > (B[1], B[2]): return cut(P, b, a)[::-1]
    return [A[3]] + [list(p[:2]) for p in P[A[1] + 1:B[1] + 1]] + [B[3]]
_, T2, T33, WYE, T5, _, HOB, GROVE = F
JX, J1, JB, JC, JD, WALDO = [-74.032187999977097, 40.716785], HOB[0], WYE[0], T33[0], WYE[-1], T2[0]
n_end = next(i for i, p in enumerate(T2) if abs(p[0] + 74.012035) < 2e-6); s_beg = next(i for i, p in enumerate(T2) if abs(p[0] + 74.013008) < 2e-6)
HT = [-74.01128, 40.71125]                                              # Hudson Terminal, west side of Church Street between Cortlandt and Fulton (Claude, approximate)
jx = proj(T2, JX)[1]
north = [list(p) for p in T2[jx:n_end + 1]]; south = [list(p) for p in T2[s_beg:]]
A_w = [HT, [-74.01113, 40.71152], [-74.01107, 40.71167], [-74.01110, 40.71180], [-74.01124, 40.71189], [-74.0115, 40.71199]] + north[::-1]
A_e = [JX] + south[::-1] + [[-74.0126, 40.7105], [-74.0122, 40.71038], [-74.01195, 40.71036], [-74.01177, 40.71044], [-74.0116, 40.71068], HT]
PRR = next(L for L in vd['lines'] if L['key'].startswith('prr_') and L['stations'][0].get('gid') == 'PRR_JERSEY_CITY_EXCHANGE_PLACE_NJ' and any(s.get('gid') == 'PRR_NEWARK_N_J' for s in L['stations']))
NWK = next(s for s in PRR['stations'] if s['gid'] == 'PRR_NEWARK_N_J'); HOBS = next(s for L in vd['lines'] for s in L['stations'] if s.get('gid') == 'DLW_HOBOKEN_N_J')
MEET = proj(PRR['route'], (-74.0636, 40.7321))[3]                         # just west of Journal Square: where the H.&M.'s own track comes into the Pennsylvania's
EXP = next(s for s in PRR['stations'] if s['gid'] == 'PRR_JERSEY_CITY_EXCHANGE_PLACE_NJ')
P = dict(A_w=A_w, A_e=A_e, B=cut(T2, JX, J1), C=cut(T2, J1, WALDO), S=cut(T5, WALDO, MEET) + [MEET], P=cut(PRR['route'], MEET, (NWK['lon'], NWK['lat'])), D=cut(HOB, J1, JB), E=cut(HOB, JB, JC), H=cut(HOB, JC, HOB[-1]),
         W=[list(p) for p in WYE], X=cut(T33, JC, JD), G=cut(T33, JD, T33[-1]), S0=cut(T5, (-74.0629, 40.7322), WALDO), K0=cut(T2, WALDO, GROVE[-1]), K=[list(p) for p in GROVE[::-1]], K1=cut(HOB, GROVE[0], JB))
ST = {'ht': ('Hudson Terminal', HT, 'HM_HUDSON_TERMINAL', 1), 'ex': ('Exchange Place', (-74.0326, 40.7168), 'HM_EXCHANGE_PLACE', 0), 'er': ('Erie Station', (-74.0350, 40.7266), 'HM_ERIE_STATION', 0),
      'ho': ('Hoboken, N.J.', tuple(HOB[-1]), 'HM_HOBOKEN', 1), 'gr': ('Grove Street', (-74.0431, 40.7196), 'HM_GROVE_STREET', 0), 'js': ('Journal Square', (-74.0629, 40.7322), 'HM_JOURNAL_SQUARE', 1),
      'ha': ('Harrison, N.J.', (-74.1557, 40.7394), 'HM_HARRISON', 0), 'nk': (NWK['name'], (NWK['lon'], NWK['lat']), 'PRR_NEWARK_N_J', 1), 'ch': ('Christopher Street', (-74.0071, 40.7329), 'HM_CHRISTOPHER_STREET', 0),
      '9': ('9th Street', (-73.9990, 40.7342), 'HM_9TH_STREET', 0), '14': ('14th Street', (-73.9969, 40.7374), 'HM_14TH_STREET', 0), '19': ('19th Street', (-73.9947, 40.7402), 'HM_19TH_STREET', 0),
      '23': ('23rd Street', (-73.9928, 40.7429), 'HM_23RD_STREET', 0), '33': ('33rd Street', tuple(T33[-1]), 'HM_33RD_STREET', 1)}
UP = ['ch', '9', '14', '19', '23']
# key: label, pieces ('-' reversed), stations with printed minutes (None: divided by distance)
rv = lambda pc: [('-' + x).replace('--', '') for x in pc[::-1]]
N, H, U, J = ['A_w', 'B', 'C', 'S', 'P'], ['A_w', 'B', 'D', 'E', 'H'], ['-H', 'X', 'G'], ['S0', 'K0', 'K', 'K1', 'W', 'G']
sw = lambda pc: [('A_e' if x == '-A_w' else x) for x in rv(pc)]
def back(st): m = st[-1][1]; return [(c, None if t is None else m - t) for c, t in st[::-1]]
sN = [('ht', 0), ('ex', 3), ('gr', 5), ('js', 9), ('ha', 18), ('nk', 20)]; sH = [('ht', 0), ('ex', 3), ('er', 6), ('ho', 9)]
sU = [('ho', 0)] + [(c, None) for c in UP] + [('33', 14)]; sJ = [('js', 0), ('gr', 4), ('er', 6)] + [(c, None) for c in UP] + [('33', 20)]
def beside(R):
    """[distance, metres right (+) or left (-) of the Pennsylvania, taper] along the stretch Grove Street - Journal Square: on its south-west side, at least 6 m by this count (parallel.py keeps it)"""
    out = []; west = proj(R, MEET)
    for i, (p, q) in enumerate(zip(R, R[1:])):
        if p[0] > -74.0405 and q[0] > -74.0405 or p[0] < MEET[0] - 1e-6 or (q[2] - p[2]) < 1: continue
        n = max(1, int((q[2] - p[2]) // 60))
        for j in range(n):
            w = [p[m] + (q[m] - p[m]) * j / n for m in range(3)]; d = proj(PRR['route'], w)[0]
            if d < 90 and w[0] >= MEET[0]: out.append([w[2], max(6.0, d)])
    if not out: return None
    a, b = out[0][0], out[-1][0]; side = 1 if R[proj(R, WALDO)[1]][0] < R[min(len(R) - 1, proj(R, WALDO)[1] + 3)][0] else -1   # eastward: the south-west side is on the right
    return [[[round(c), round(side * d, 1), round(max(0, min(1, (c - a) / 250, (b - c) / 250)), 2)] for c, d in out]]
LINES = [('hm_nw', 'Hudson Terminal – Newark', N, sN), ('hm_ne', 'Newark – Hudson Terminal', sw(N), back(sN)), ('hm_hw', 'Hudson Terminal – Hoboken', H, sH), ('hm_he', 'Hoboken – Hudson Terminal', sw(H), back(sH)),
         ('hm_ue', 'Hoboken – 33rd Street', U, sU), ('hm_uw', '33rd Street – Hoboken', rv(U), back(sU)), ('hm_je', 'Journal Square – 33rd Street', J, sJ), ('hm_jw', '33rd Street – Journal Square', rv(J), back(sJ))]
# headways, minutes of Eastern STANDARD time (daylight an hour later)
def headway(day, t, nwk):
    if t < 240 or t >= 1380: return 30
    if t < 360: return 10
    if day in 'Ms': return 10
    if 360 <= t < 510 or (day == 'w' and 930 <= t < 1080): return 6 if nwk else 3
    return 10 if nwk or t >= 1080 or (day == 'a' and t >= 1080) else 6
def hm(x):
    h, m = x[:-1].split('.'); return (int(h) % 12 + (12 if x[-1] == 'p' else 0)) * 60 + int(m)
PRINTED = {}
for ln in open(os.path.join(HERE, 'timetables_hm', 'newark_connections.txt')):
    if ln[0] in 'WE':
        for x in ln[2:].strip().split('|'):
            t, d = x.split()
            for c in d: PRINTED.setdefault((ln[0], c), set()).add(hm(t))
def grid(day, off):
    t, out = off, []
    while t < 1440: out.append(t); t += headway(day, t, False)
    return out
def newark(side, day):
    """(minute at Hudson Terminal, printed?)"""
    A = sorted(PRINTED[side, day]); out = [(a, 1) for a in A]
    for a, b in zip([A[-1] - 1440] + A, A + [A[0] + 1440]):
        w, t = 0.0, a
        while t < b: w += 1 / headway(day, t % 1440, True); t += 1
        n = max(1, round(w)); acc, k, t = 0.0, 1, a
        while t < b and k < n:
            acc += 1 / headway(day, t % 1440, True); t += 1
            if acc >= k * w / n - 1e-9:
                if 0 <= t < 1440 and a < t < b: out.append((t, 0))
                k += 1
    return sorted(set(out))
OFF = dict(hm_hw=1, hm_he=2, hm_ue=0, hm_uw=1, hm_je=1.5, hm_jw=2.5)
MASK = dict(M='1000000', w='0111100', a='0000010', s='0000001')
clock = lambda t: (lambda x: f"{(x // 60 - 1) % 12 + 1}.{x % 60:02d} {'a.m.' if x < 720 else 'p.m.'}")(int(t) % 1440)
drawn, NEW = set(), []
for key, label, pcs, stn in LINES:
    R, segs, c = [], [], 0.0
    for x in pcs:
        g = P[x.lstrip('-')]; g = g[::-1] if x[0] == '-' else g; a = c
        for p in g:
            if R:
                dd = D(R[-1], p)
                if dd < 0.05: continue
                c += dd
            R.append([round(p[0], 6), round(p[1], 6), round(c, 1)])
        own = 'none' if x.lstrip('-') in drawn | {'P', 'S0', 'K0', 'K1'} else 'hm'; drawn.add(x.lstrip('-')); segs.append(dict(owner=own, a=round(a, 1), b=round(c, 1)))
    st, pos = [], []
    for q, (code, t) in enumerate(stn):
        nm, pt, gid, big = ST[code]; d, i, u, w = proj(R, pt); ch = 0.0 if q == 0 else c if q == len(stn) - 1 else R[i][2] + u * (R[i + 1][2] - R[i][2]); pos.append(ch)
        assert d < 120, (key, nm, d)
        st.append(dict(name=nm, chain=round(ch, 1), lon=round(w[0], 6), lat=round(w[1], 6), mile=round(ch / MI, 2), principal=bool(big), kml='', gid=gid, note='Hudson & Manhattan station' if gid[:3] == 'HM_' else NWK.get('note', '')))
    assert pos == sorted(pos), (key, pos)
    mins, est = [], []
    for q, (code, t) in enumerate(stn):
        if t is None:
            a = max(k for k in range(q) if stn[k][1] is not None); b = min(k for k in range(q, len(stn)) if stn[k][1] is not None); t = stn[a][1] + (stn[b][1] - stn[a][1]) * (pos[q] - pos[a]) / (pos[b] - pos[a]); est.append(q)
        mins.append(round(t * 2) / 2)
    if key[:4] == 'hm_n': per = {d: newark('W' if key[-1] == 'w' else 'E', d) for d in MASK}
    else: per = {d: [(t, 0) for t in grid(d, OFF[key])] for d in MASK}
    if key == 'hm_ne': per = {d: [(t - 20, p) for t, p in v] for d, v in per.items()}
    W = {}
    for d, v in per.items():
        for t, p in v: m = W.setdefault((t, p), [0] * 7); [m.__setitem__(i, 1) for i, x in enumerate(MASK[d]) if x == '1']
    trips = []
    for (t, p), wk in sorted(W.items()):
        t0 = round(t * 60) - 10800; w = ''.join(map(str, wk))
        if t0 < 0: t0 += 86400; w = w[1:] + w[0]
        note = f"Hudson & Manhattan train, leaving {clock(t + 60)} New York daylight time. " + ("Time printed in the Pennsylvania's or Lehigh Valley's table as a connection at Newark." if p else 'SIMULATED from the printed headways and running times.')
        trips.append(dict(id=f"HM-{key[3:].upper()}-{t0 // 60:04d}{'H' if t0 % 60 else ''}{'P' if p else ''}", num='Train', name='', svc='W_' + w, dir=0, stops=[[i, t0 + int(m * 60), t0 + int(m * 60), 1 if p and i not in est else 0] for i, m in enumerate(mins)], note=note))
    ids = [x['id'] for x in trips]; assert len(ids) == len(set(ids)), key
    NEW.append(dict(key=key, **({'par_hand': beside(R)} if beside(R) else {}), kind='HM', label='Hudson & Manhattan', mainline=True, owner='hm', route=R, stations=st, dirLabels=['to ' + st[-1]['name'], ''], segments=segs, trips=trips,
                    src='Official Guide, May 1948: Hudson & Manhattan Railroad, running times and headways; simulated'))
    print(f"{key}: {c / MI:.1f} mi, {len(trips)} trips;", ', '.join(f'{d}: {len(v)} trains' for d, v in per.items()), mins)
vd['lines'] = [x for x in vd['lines'] if not x['key'].startswith('hm_')] + NEW
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name): return set(r[0] for r in csv.reader(open(os.path.join(GT, name))) if r)
new_cal = sorted({t['svc'] for L in NEW for t in L['trips']} - have('calendar.txt'))
if new_cal: app('calendar.txt', [[c, *c[2:], '19480101', '19491231'] for c in new_cal])
if 'HM' not in have('agency.txt'): app('agency.txt', [['HM', 'Hudson & Manhattan Railroad', 'https://en.wikipedia.org/wiki/Hudson_and_Manhattan_Railroad', 'America/Vancouver', 'en', '']])
seen = have('stops.txt'); fmt = lambda x: f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
for L in NEW:
    st = L['stations']; app('routes.txt', [[L['key'].upper(), 'HM', 'H&M', L['stations'][0]['name'] + ' – ' + st[-1]['name'], 1, '46505A', 'FFFFFF', L['src'] + '. Times on the Pacific clock.']])
    new = [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in st if s['gid'] not in seen]
    if new: app('stops.txt', new); seen |= {r[0] for r in new}
    app('shapes.txt', [[L['key'].upper(), f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(L['route'])])
    for t in L['trips']:
        app('trips.txt', [[L['key'].upper(), t['svc'], t['id'], st[-1]['name'], 'H&M', 0, L['key'].upper()]])
        app('stop_times.txt', [[t['id'], fmt(a), fmt(b), st[i]['gid'], k, f"{st[i]['chain']:.1f}", e] for k, (i, a, b, e) in enumerate(t['stops'], 1)])
