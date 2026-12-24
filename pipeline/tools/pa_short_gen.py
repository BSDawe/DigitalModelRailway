"""Transcriptions of three Pennsylvania short lines from the Official Guide, May 1948 (Brendan's images, 23 Dec 2026; private repo scans/og1948_shortlines_ne/): writes timetables_shortlines/mga_t001.csv, lgv_t001.csv,
unity_t001.csv. Monongahela: a flag stop printed "f -" without a time gets one by the miles (estimated, '~'). Run: python3 tools/pa_short_gen.py"""
import os
H = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'timetables_shortlines')
def m(x): h, t = x[:-1].split('.'); return int(h) % 12 * 60 + int(t) + (720 if x[-1] == 'p' else 0)
def s(v): v = round(v) % 1440; return f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}{'a' if v < 720 else 'p'}"
A = '''0 Brownsville|10.45a|5.10p
0.9 South Brownsville|-|-
4.4 Big Meadow Run|f10.55a|f4.58p
6.1 Maxwell|-|-
7.5 East Fredericktown|-|-
9.3 East Millsboro|f11.04a|f4.48p
11.3 East Rices Landing|-|-
13.9 Arensburg|-|-
15.2 Isabella|f11.14a|4.38p
16.0 East Riverside|-|-
17.5 Antram|-|-
18.8 Adah|f11.21a|-
19.2 Gates|-|-
20.5 Huron|-|-
21.3 Ronco|-|-
22.6 +Masontown|11.33a|4.21p
24.5 Grays Landing|f11.37a|f4.16p
26.3 Martin|f11.41a|-
28.1 New Geneva|f11.44a|f4.10p
30.2 +Poland|11.50a|4.06p
31.9 Dilliner|11.54a|4.01p
32.9 West Point Marion|f11.57a|f3.58p
38.1 West Van Voorhis|-|-
39.4 Maidsville|-|f3.49p
41.1 Randall|-|-
44.2 +Morgantown|12.20p|3.38p
47.2 Lock No. 11|-|-
48.9 Hilderbrand|-|-
49.6 Booth|-|-
51.4 Tice|-|-
52.9 Lock No. 12|-|-
54.3 Lock No. 13|-|-
55.5 Flaggy Meadow|-|-
56.5 National|-|-
57.5 Edna|-|-
58.5 +Lowsville|12.45p|3.10p
59.5 John Y|-|-
60.7 Byrne|f12.50p|f3.05p
63.0 Radcliffe|-|-
64.3 Prickett|-|-
66.1 North Fairmont|f1.04p|f2.53p
67.8 Fairmont|1.10p|2.50p'''
R = [(float(l.split()[0]), *l.split(' ', 1)[1].split('|')) for l in A.split('\n')]; assert len(R) == 42
def fill(j):
    k = [(r[0], m(r[j].lstrip('f'))) for r in R if r[j] != '-']; out = []
    for r in R:
        if r[j] != '-': out.append(r[j]); continue
        a = max(x for x in k if x[0] < r[0]); b = min(x for x in k if x[0] > r[0]); out.append('~f' + s(a[1] + (b[1] - a[1]) * (r[0] - a[0]) / (b[0] - a[0])))
    return out
d, u = fill(2), fill(3)
with open(os.path.join(H, 'mga_t001.csv'), 'w') as f:
    f.write('''# Monongahela Railway, Brownsville - Morgantown - Fairmont (Official Guide, May 1948, table dated September, 1947; Brendan's image, 23 Dec 2026). Eastern Standard Time.
# The table heads No. 806 from Pittsburgh (Penna. Station) 8.10 a.m. and No. 833 to Pittsburgh 7.40 p.m.: the Pennsylvania's Nos. 806 and 815 (its Table 115), joined at Brownsville. Flag stops printed "f -": times estimated by the miles.
#train col=No806 num=806 dir=down days="ex Sun" kind=passenger note="Monongahela Railway No. 806, daily except Sunday, from Pittsburgh by the Pennsylvania (Official Guide, May 1948; Eastern time). Most flag stops are printed without a time: estimated."
#train col=No833 num=833 dir=up days="ex Sun" kind=passenger note="Monongahela Railway No. 833, daily except Sunday, to Pittsburgh as the Pennsylvania's No. 815 (Official Guide, May 1948; Eastern time). Most flag stops are printed without a time: estimated."
mile,station,principal,prov,tz,No806,No833
''')
    for i, r in enumerate(R):
        n = r[1]; big = n[0] == '+' or i in (0, len(R) - 1); n = n.lstrip('+'); st = ('PA', 'Pa.') if r[0] < 34 else ('WV', 'W. Va.'); f.write(f'{r[0]:g},"{n}, {st[1]}",{int(big)},{st[0]},E,{"lv " if i == 0 else "ar " if i == len(R) - 1 else ""}{d[i]},{"ar " if i == 0 else "lv " if i == len(R) - 1 else ""}{u[i]}\n')
L = '''0 Latrobe|6.30a 9.12a 2.00p 4.00p 5.30p|6.05a 7.25a 11.40a 3.20p 5.15p
1.1 Oakville|f6.35a f9.17a f2.05p f4.05p f5.35p|f6.00a f7.20a f11.35a f3.15p f5.10p
3.5 Kingston|f6.40a 9.22a 2.10p 4.10p 5.40p|5.55a 7.15a 11.30a 3.10p 5.05p
6.6 Long Bridge|- f9.28a f2.16p f4.16p f5.46p|f5.49a f7.09a f11.24a f3.04p f4.59p
7.4 Darlington|6.47a 9.30a 2.18p 4.18p 5.48p|5.47a 7.07a 11.22a 3.02p 4.57p
7.9 Idlewild|f6.49a 9.32a 2.20p 4.20p 5.50p|f5.45a 7.05a f11.20a 3.00p 4.55p
8.2 Millbank|f6.50a f9.33a f2.21p f4.21p f5.51p|f5.44a f7.04a f11.19a f2.59p f4.54p
9.4 Bells|- f9.35a f2.23p f4.23p f5.53p|f5.42a f7.02a f11.17a f2.57p f4.52p
10.5 Ligonier|6.53a 9.37a 2.25p 4.25p 5.55p|5.40a 7.00a 11.15a 2.55p 4.50p'''
Q = [l.split('|') for l in L.split('\n')]; Q = [(float(a.split()[0]), a.split(' ', 1)[1], b.split(), c.split()) for a, b, c in Q]; assert all(len(q[2]) == len(q[3]) == 5 for q in Q)
frac = [(m(q[2][1].lstrip('f')) - m('9.12a')) / 25 for q in Q]                                # the additional trains: end times printed (25 minutes both ways, as No. 4 and No. 1), stops by No. 4's times
ex = {'SL658': [s(m('6.58p') + 25 * x) for x in frac], 'SL830': [s(m('8.55a') - 25 * x) for x in frac], 'SL550': [s(m('6.15p') - 25 * x) for x in frac]}
with open(os.path.join(H, 'lgv_t001.csv'), 'w') as f:
    f.write('''# Ligonier Valley Railroad, Latrobe - Ligonier (Official Guide, May 1948, table dated April 25, 1948; Brendan's image, 23 Dec 2026). Eastern time. * daily, dagger daily except Sunday, z daily except Sunday and holidays, section Sundays only,
# y Sundays and holidays only: holidays not taken into account (no word of July 5). Idlewild and Bells have no printed mile (by the running time). Additional trains: only the end times printed, stops estimated ('~').
''')
    for n, days in (('2', 'ex Sun'), ('4', 'daily'), ('6', 'ex Sun'), ('8', 'ex Sun'), ('10', 'ex Sun')): f.write(f'#train col=No{n} num={n} dir=down days="{days}" kind=passenger note="Ligonier Valley No. {n} (Official Guide, May 1948; Eastern time)."\n')
    f.write('#train col=SL658 num=Train dir=down days="Sun" kind=passenger note="Ligonier Valley additional train, Sundays (Official Guide, May 1948): only the times at Latrobe and Ligonier printed, the stops estimated."\n')
    for n in '13579': f.write(f'#train col=No{n} num={n} dir=up days="ex Sun" kind=passenger note="Ligonier Valley No. {n} (Official Guide, May 1948; Eastern time)."\n')
    for c in ('SL830', 'SL550'): f.write(f'#train col={c} num=Train dir=up days="Sun" kind=passenger note="Ligonier Valley additional train, Sundays (Official Guide, May 1948): only the times at Ligonier and Latrobe printed, the stops estimated."\n')
    f.write('mile,station,principal,prov,tz,No2,No4,No6,No8,No10,SL658,No1,No3,No5,No7,No9,SL830,SL550\n')
    for i, (mi, n, b, c) in enumerate(Q):
        a1, a2 = ('lv ', 'ar ') if i == 0 else ('ar ', 'lv ') if i == 8 else ('', ''); e = '' if i in (0, 8) else '~f'; g = lambda x, p: '' if x == '-' else p + x
        f.write(f'{mi:g},"{n}, Pa.",{int(n in ("Latrobe", "Ligonier"))},PA,E,' + ','.join([g(x, a1) for x in b] + [a1 + e + ex['SL658'][i]] + [g(x, a2) for x in c] + [a2 + e + ex[k][i] for k in ('SL830', 'SL550')]) + '\n')
with open(os.path.join(H, 'unity_t001.csv'), 'w') as f:
    f.write('''# Unity Railways Company, Unity Junction - Renton (Official Guide, May 1948, note dated March, 1948; Brendan's image, 23 Dec 2026). Eastern time. "Train leaves Unity Junction 6.00 a.m. for McLaughlin, New Texas, arriving Renton
# (4 miles) 6.12 a.m. Returning, leaves Renton 7.25 a.m., arriving Unity Junction 7.37 a.m.", daily except Sunday. McLaughlin and New Texas: no miles or times printed, placed at thirds of the way (Claude).
#train col=out num=Train dir=down days="ex Sun" kind=passenger note="Unity Railways train, daily except Sunday (Official Guide, May 1948; Eastern time); times at McLaughlin and New Texas estimated."
#train col=back num=Train dir=up days="ex Sun" kind=passenger note="Unity Railways train, daily except Sunday (Official Guide, May 1948; Eastern time); times at McLaughlin and New Texas estimated."
mile,station,principal,prov,tz,out,back
0,"Unity Junction, Pa.",1,PA,E,lv 6.00a,ar 7.37a
1.4,"McLaughlin, Pa.",0,PA,E,~6.04a,~7.33a
2.8,"New Texas, Pa.",0,PA,E,~6.08a,~7.29a
4,"Renton, Pa.",1,PA,E,ar 6.12a,lv 7.25a
''')
