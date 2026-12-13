"""Lehigh Valley Transit, Philadelphia Division: the Liberty Bell Route, Easton - Bethlehem - Allentown - Lansdale - Norristown (Brendan, 12 Dec 2026).
Sources:
- P&W Norristown - 69th St. (Brendan, 12 Dec 2026): the cars ran through over the Philadelphia & Western (mdasilva.bsky.social, bensh3.bsky.social); track SEPTA's Route M
  geometry (traces/lvt/pw_norristown_69th.geojson; no substantial realignment since); P&W times from the same 1946 table (timetables_lvt/lvt_*_pw.txt), drawn in the P&W's colour.
- Times: LVT timetable ISSUED DECEMBER 15, 1946 (form 33-A; private repo scans/lvt_1946/; photographs from an eBay listing), transcribed in timetables_lvt/ (Brendan chose the
  1946 table over the 1945 and 1950 ones). Eastern Standard time as printed; shown on the Pacific clock (three hours earlier). Monday 5 July is a weekday (the standing rule).
  Left out (Brendan): the Chestnut Hill row (italic connecting times), the "Bus, see note" trips.
- Easton - Bethlehem - Allentown (8th St.): Brendan's reconstruction of the missing LVT track (13 Dec 2026; traces/lvt/easton_allentown_brendan.geojson, KML in the
  private repo), drawn solid (was a dashed straight estimate, V396 - V398).
- Track: Mike Szilagyi's Google My Map "Liberty Bell High Speed Line" (traces/lvt/Liberty_Bell_High_Speed_Line.kml; https://www.google.com/maps/d/viewer?mid=1FMl_IdHTaDeurhUL6Ps0gBKaIoc),
  Allentown - Norristown and the Allentown street trackage to the 8th Street ticket office. Easton - Bethlehem - Allentown: no track on file, straight dashed estimates (Brendan:
  "Easton - Bethlehem is an interurban, dashed lines for now"); the Easton and Bethlehem points are Claude's (approximate).
- Stations: Szilagyi's station points where he has one; Center Valley, Coopersburg and Souderton by the town point; Center Square approximate (Claude).
Livery: dark red with a cream band (Claude's pick; to confirm)."""
import csv, json, math, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
GT = os.path.join(HERE, 'gtfs')
TT = os.path.join(HERE, 'timetables_lvt')
KML = open(os.path.join(HERE, 'traces', 'lvt', 'Liberty_Bell_High_Speed_Line.kml')).read()
C0 = math.cos(math.radians(40.4)); MI = 1609.34
def m(a, b): return math.hypot((a[0] - b[0]) * 111320 * C0, (a[1] - b[1]) * 110570)
def line(name):
    for pm in re.findall(r'<Placemark>(.*?)</Placemark>', KML, re.S):
        n = re.search(r'<name>(.*?)</name>', pm, re.S)
        if n and n.group(1).strip() == name and '<LineString' in pm:
            return [tuple(map(float, c.split(',')[:2])) for c in re.search(r'<coordinates>(.*?)</coordinates>', pm, re.S).group(1).split()]
    raise SystemExit('no line ' + name)
def point(name):
    for pm in re.findall(r'<Placemark>(.*?)</Placemark>', KML, re.S):
        n = re.search(r'<name>(.*?)</name>', pm, re.S)
        if n and n.group(1).strip() == name and '<Point' in pm:
            return tuple(map(float, re.search(r'<coordinates>(.*?)</coordinates>', pm, re.S).group(1).strip().split(',')[:2]))
    raise SystemExit('no point ' + name)
MAIN = line('Liberty Bell High Speed Line')                     # Norristown -> Allentown (Aineyville end)
STREET = line('Street Trackage used by Liberty Bell High Speed Line Cars')   # Aineyville end -> the 8th Street ticket office
OFFICE = point('Allentown Ticket Office and Waiting Room')
EASTON_TOWN, BETHLEHEM = (-75.2102, 40.6912), (-75.3779, 40.6228)   # Easton, Center Square; Bethlehem, Broad & New Streets (Claude, approximate: projected onto Brendan's track)
def dense(a, b, step=400):
    n = max(1, int(m(a, b) // step)); return [(a[0] + (b[0] - a[0]) * k / n, a[1] + (b[1] - a[1]) * k / n) for k in range(n)]
PW = json.load(open(os.path.join(HERE, 'traces', 'lvt', 'pw_norristown_69th.geojson')))['features'][0]['geometry']['coordinates']   # 69th St. -> Norristown
PW = [tuple(c[:2]) for c in PW][::-1]
EA = [tuple(c[:2]) for c in json.load(open(os.path.join(HERE, 'traces', 'lvt', 'easton_allentown_brendan.geojson')))['features'][0]['geometry']['coordinates']][::-1]   # Easton -> the ticket office
pts = EA[:-1] + [OFFICE] + STREET[::-1][1:] + MAIN[::-1][1:] + PW[1:]
route, d = [], 0.0
for k, p in enumerate(pts):
    if k: d += m(pts[k - 1], p)
    route.append([p[0], p[1], round(d, 1)])
TOT = route[-1][2]
def proj(q):
    best = None
    for a, b in zip(route, route[1:]):
        dx, dy = b[0] - a[0], b[1] - a[1]; t = max(0, min(1, ((q[0] - a[0]) * dx + (q[1] - a[1]) * dy) / ((dx * dx + dy * dy) or 1e-18)))
        f = (a[0] + t * dx, a[1] + t * dy); dd = m(q, f)
        if best is None or dd < best[0]: best = (dd, a[2] + t * (b[2] - a[2]))
    return best
def at(ch):
    for a, b in zip(route, route[1:]):
        if a[2] <= ch <= b[2]:
            t = (ch - a[2]) / ((b[2] - a[2]) or 1); return (a[0] + t * (b[0] - a[0]), a[1] + t * (b[1] - a[1]))
    return tuple(route[-1][:2])
OFFICE_CH = proj(OFFICE)[1]
SZ = "Lehigh Valley Transit station (Mike Szilagyi's map)"
TOWN = 'Lehigh Valley Transit station; placed at the town (approximate)'
# timetable name: (gid, display name, point, principal, note)
ST = {
 'Easton': ('LVT_EASTON_PA', 'Easton (Center Square)', EA[0], True, "Lehigh Valley Transit, Center Square (at the end of Brendan's track, his placing, 13 Dec 2026)"),
 'Bethlehem': ('LVT_BETHLEHEM_PA', 'Bethlehem (Broad & New)', BETHLEHEM, True, "Lehigh Valley Transit, Broad and New Streets (approximate point, Claude, on Brendan's track)"),
 'Allentown (L.V.T. Co.)': ('LVT_ALLENTOWN_PA', 'Allentown (8th Street)', OFFICE, True, "Lehigh Valley Transit ticket office and waiting room, 8th Street (Mike Szilagyi's map)"),
 'Summit Lawn': ('LVT_SUMMIT_LAWN_PA', 'Summit Lawn', point('Summit Lawn'), False, SZ),
 'Center Valley': ('LVT_CENTER_VALLEY_PA', 'Center Valley', (-75.424208, 40.539594), False, TOWN),
 'Coopersburg': ('LVT_COOPERSBURG_PA', 'Coopersburg', (-75.388778, 40.507553), False, TOWN),
 'Quakertown': ('LVT_QUAKERTOWN_PA', 'Quakertown', point('Quakertown trolley station'), True, SZ),
 'Perkasie': ('LVT_PERKASIE_PA', 'Perkasie', point('Perkasie Station'), False, SZ),
 'Sellersville': ('LVT_SELLERSVILLE_PA', 'Sellersville', point('Sellersville Station'), False, SZ),
 'Telford': ('LVT_TELFORD_PA', 'Telford', point('Telford Station'), False, SZ),
 'Souderton': ('LVT_SOUDERTON_PA', 'Souderton', (-75.321339, 40.312796), False, TOWN),
 'Hatfield': ('LVT_HATFIELD_PA', 'Hatfield', point('Hatfield station'), False, SZ),
 'Lansdale': ('LVT_LANSDALE_PA', 'Lansdale', point('Lansdale passenger station'), True, SZ),
 'Wales Jct.': ('LVT_WALES_JCT_PA', 'Wales Junction', point('Wales Junction'), False, SZ + '; the Chestnut Hill Division junction'),
 'West Point': ('LVT_WEST_POINT_PA', 'West Point', point('West Point'), False, SZ),
 'Center Square': ('LVT_CENTER_SQUARE_PA', 'Center Square', (-75.300, 40.160), False, 'Lehigh Valley Transit station (approximate, Claude)'),
 'Washington Square': ('LVT_WASHINGTON_SQUARE_PA', 'Washington Square', point('Electrical Substation at Washington Square'), False, SZ + ' (the substation)'),
 'Norristown': ('LVT_NORRISTOWN_PA', 'Norristown', point('Norristown Station'), True, SZ + '; through cars run on over the P&W to 69th Street'),
 'Villa Nova': ('PW_VILLANOVA_PA', 'Villa Nova', (-75.345866, 40.039875), False, 'Philadelphia & Western station; placed at the town (approximate)'),
 'Bryn Mawr': ('PW_BRYN_MAWR_PA', 'Bryn Mawr', (-75.329487, 40.023618), False, 'Philadelphia & Western station; placed at the town (approximate)'),
 '69th Street': ('PW_69TH_STREET_PA', 'Philadelphia (69th Street Terminal)', PW[-1], True, 'Philadelphia & Western 69th Street Terminal, Upper Darby (the end of the SEPTA trace)'),
}
CH = {}
for nm, v in ST.items():
    dd, ch = proj(v[2]); CH[nm] = ch
    if dd > 600: print(f'  !! {nm}: {dd:.0f} m from the line')
    if nm in ('Easton', 'Bethlehem'): print(f'   {nm}: {dd:.0f} m from the track')
ST['Allentown'] = ST['Allentown (L.V.T. Co.)']; CH['Allentown'] = CH['Allentown (L.V.T. Co.)']
NAMES = sorted((n for n in ST if n != 'Allentown'), key=lambda n: CH[n]); IDX = {n: i for i, n in enumerate(NAMES)}
IDX['Allentown'] = IDX['Allentown (L.V.T. Co.)']
def read(fn):
    head, rows = None, {}
    for ln in open(os.path.join(TT, fn)):
        if ln.startswith('#') or not ln.strip(): continue
        if ln.startswith('STATIONS'): head = [s.strip() for s in ln.split('=', 1)[1].split(';')]; continue
        x = [y.strip() for y in ln.split('|')]
        if len(x) == 5: rows[x[0]] = dict(num=x[0], days=x[1], ap=x[3], times=x[4].split())
        else: rows[x[0]] = dict(num=x[0], ap=x[1], times=x[2].split())
    return head, rows
def read_pw(fn):
    head, rows = None, {}
    for ln in open(os.path.join(TT, fn)):
        if ln.startswith('#') or not ln.strip(): continue
        if ln.startswith('STATIONS'): head = [x.strip() for x in ln.split('=', 1)[1].split(';')]; continue
        n, x, ap, t = [y.strip() for y in ln.split('|')]
        rows.setdefault(n, []).append(dict(days=x, ap=ap, times=t.split()))
    return head, rows
PWDAYS = {'': None, 'd': '0000011', 'x': '1111101', 's': '0000001', 'f': '1111100'}
def secs(seq, ap):
    """[(name, 'h.mm')] in running order -> [(name, seconds)], times rolling forward"""
    out, prev = [], None
    for nm, x in seq:
        h, mm = map(int, x.lstrip('~').split('.')); t = (h % 12) * 3600 + mm * 60
        if prev is None: t += {'AM': 0, 'PM': 12, 'NT': 24}[ap] * 3600
        else:
            while t < prev: t += 12 * 3600
        prev = t; out.append((nm, t))
    return out
DAYS = {'D': '1111111', 'W': '1111110', 'X': '1111100', 'S': '0000011', 'U': '0000001'}
DAYTXT = {'D': 'daily', 'W': 'daily except Sunday', 'X': 'Monday to Friday', 'S': 'Saturday and Sunday', 'U': 'Sunday only'}
SHIFT = -3 * 3600
def ampm(s): h, mm = divmod(s // 60, 60); h %= 24; return f"{(h - 1) % 12 + 1}.{mm:02d} {'a.m.' if h < 12 else 'p.m.'}"
trips = []
for main_fn, ext_fn, pw_fn, south in (('lvt_south.txt', 'lvt_south_easton.txt', 'lvt_south_pw.txt', True), ('lvt_north.txt', 'lvt_north_easton.txt', 'lvt_north_pw.txt', False)):
    head, rows = read(main_fn); ehead, erows = read(ext_fn); phead, prows = read_pw(pw_fn)
    for num, tr in rows.items():
        base = DAYS[tr['days']]
        main = [(head[i], x) for i, x in enumerate(tr['times']) if x != '-']
        ext = [(ehead[i], x) for i, x in enumerate(erows[num]['times'])] if num in erows else []
        variants, rest = [], base                                   # the P&W leg by its own days: one trip per day pattern
        for pw in prows.get(num, []):
            mask = PWDAYS[pw['days']] or base
            on = ''.join('1' if b == '1' and c == '1' else '0' for b, c in zip(base, mask))
            if '1' in on: variants.append((on, [(phead[i], x) for i, x in enumerate(pw['times'])], pw))
            rest = ''.join('1' if b == '1' and c == '0' else '0' for b, c in zip(rest, mask))
        if '1' in rest: variants.append((rest, [], None))
        for vi, (svc, pwl, pw) in enumerate(variants):
            if south: seq, ap = ext + main + pwl, (erows[num]['ap'] if ext else tr['ap'])
            else: seq, ap = pwl + main + ext, (pw['ap'] if pwl else tr['ap'])
            tt = secs(seq, ap); rows_, merged = [], {}
            est = {nm for nm, x in seq if x.startswith('~')}
            for nm, t in tt:                               # Allentown (8th St. ar. / L.V.T. Co. lv.) and Norristown (P&W / LVT): one stop with arrival and departure
                k = IDX[nm]
                if k in merged: rows_[merged[k]][2] = t + SHIFT
                else: merged[k] = len(rows_); rows_.append([k, t + SHIFT, t + SHIFT, 0 if nm in est else 1])
            assert all(x[2] <= y[1] for x, y in zip(rows_, rows_[1:])), (num, rows_)
            frm, to = NAMES[rows_[0][0]], NAMES[rows_[-1][0]]
            local = len(main) < 16
            dn = re.sub(r'[bs]$', '', num)
            daytxt = {v: k for k, v in DAYS.items()}.get(svc)
            note = (f"Trip {dn}: {ST[frm][1]} {ampm(tt[0][1])} to {ST[to][1]} {ampm(tt[-1][1])} (Eastern Standard time, as printed); "
                    + (DAYTXT[daytxt] if daytxt else 'on these days only') + '. '
                    + ('Through from Easton by the Easton - Bethlehem - Allentown line. ' if ext else '')
                    + ('Through over the Philadelphia & Western between Norristown and 69th Street. ' if pwl else ('Philadelphia & Western local trains connect at Norristown. ' if prows.get(num) else ''))
                    + ('Mondays to Fridays it leaves Norristown at 6.12 p.m. for 69th Street (the other P&W times estimated). ' if pw and pw['days'] == 'f' else '')
                    + 'Lehigh Valley Transit timetable of December 15, 1946. Shown in Pacific time.')
            trips.append(dict(id=f"LVT-{'S' if south else 'N'}{num}" + (f'v{vi}' if len(variants) > 1 else ''), num=dn, name='Liberty Bell Route' + (' (local)' if local else ''),
                              svc='W_' + svc, dir=0 if south else 1, stops=rows_, motor=True, note=note))
stations = []
for nm in NAMES:
    gid, disp, p, pr, note = ST[nm]; ch = CH[nm]; q = at(ch)
    stations.append(dict(name=disp, chain=round(ch, 1), lon=round(q[0], 6), lat=round(q[1], 6), mile=round(ch / MI, 2), principal=pr, gid=gid, note=note))
SRC = ("Lehigh Valley Transit, Liberty Bell Route: LVT timetable of December 15, 1946 (via Brendan); track: Mike Szilagyi's map \"Liberty Bell High Speed Line\"; "
       "Easton - Allentown: Brendan's reconstruction; P&W Norristown - 69th St.: SEPTA's Norristown High Speed Line geometry (via Brendan; unchanged since, mdasilva.bsky.social and bensh3.bsky.social)")
LINE = dict(key='lvt', kind='LB', label='Easton – Allentown – Norristown – 69th Street (Liberty Bell Route)', mainline=True, owner='lvt', livery='lvt', src=SRC,
            route=[[p[0], p[1], p[2]] for p in route], stations=stations, dirLabels=['to Norristown and 69th Street', 'to Allentown and Easton'],
            segments=[dict(owner='pw', a=round(CH['Norristown'], 1), b=round(TOT, 1))], trips=trips)
print(f'lvt: {TOT / MI:.2f} mi ({OFFICE_CH / MI:.2f} Easton - Allentown), {len(stations)} stations, {len(trips)} trips')
if os.environ.get('LVT_DRY'):
    for s in stations: print(f"   {s['mile']:6.2f} {s['name']}")
    raise SystemExit
vd = json.load(open(os.path.join(HERE, 'viz_data.json')))
vd['lines'] = [x for x in vd['lines'] if x['key'] != 'lvt'] + [LINE]
open(os.path.join(HERE, 'viz_data.json'), 'w').write(json.dumps(vd, separators=(',', ':')))
def fmt(x): return f'{x // 3600:02d}:{x % 3600 // 60:02d}:{x % 60:02d}'
def app(name, rows_):
    with open(os.path.join(GT, name), 'a', newline='') as fh: csv.writer(fh).writerows(rows_)
def have(name, col=0): return set(r[col] for r in csv.reader(open(os.path.join(GT, name))))
cal = have('calendar.txt')
for dd in sorted({t['svc'] for t in trips} - cal): app('calendar.txt', [[dd, *dd[2:], '19490616', '19491231']])
if 'LVT' not in have('agency.txt'): app('agency.txt', [['LVT', 'Lehigh Valley Transit Company', 'https://en.wikipedia.org/wiki/Lehigh_Valley_Transit_Company', 'America/Vancouver', 'en', '']])
seen = have('stops.txt')
app('stops.txt', [[s['gid'], s['name'], f"{s['lat']:.6f}", f"{s['lon']:.6f}", s['note']] for s in stations if s['gid'] not in seen])
app('routes.txt', [['LVT', 'LVT', 'Liberty Bell Route', LINE['label'], 0, '9B1B30', 'FFFFFF', SRC + '. Times on the Pacific clock.']])
app('shapes.txt', [['LVT_S', f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{p[2]:.1f}'] for k, p in enumerate(route)])
app('shapes.txt', [['LVT_N', f'{p[1]:.6f}', f'{p[0]:.6f}', k, f'{TOT - p[2]:.1f}'] for k, p in enumerate(route[::-1])])
for t in trips:
    app('trips.txt', [['LVT', t['svc'], t['id'], stations[t['stops'][-1][0]]['name'], 'Liberty Bell Route', t['dir'], 'LVT_' + 'SN'[t['dir']]]])
    app('stop_times.txt', [[t['id'], fmt(a), fmt(b), stations[i]['gid'], k, f"{(stations[i]['chain'] if t['dir'] == 0 else TOT - stations[i]['chain']):.1f}", tp]
                           for k, (i, a, b, tp) in enumerate(t['stops'], 1)])
