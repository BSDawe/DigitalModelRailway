"""The Denver & Rio Grande Western's tables (Official Guide, May 1948, pages 769 - 771; Brendan's images, 27 Dec 2026) -> timetables_drg/*.csv. Rows: 'mile +Station|down|...|up|...' as printed, Mountain time; '/' between arrive and leave; f flag stop;
a cell with a letter only (stops for certain passengers: a, b, d, e, g, h, m, p, u, v, x, y, the circled dot ...) has no time and is not entered. Left out: every bus column (Rio Grande Trailways) and the branches without trains (freight service only, or buses).
Table 2's column "5-1" is No. 5 to Salt Lake City, where it met the Western Pacific's No. 39; on to Ogden it is No. 1, the same times as in Table 1. Run: python3 tools/drg_gen.py"""
import os
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); G = '(Official Guide, May 1948; Mountain time).'
UT = 'Utah'; CO = 'Colo.'; NM = 'N. Mex.'
T = {}
# Table 1 (January, 1948). U Union Station, D the Rio Grande's, A the Santa Fe's station: the letter beside each direction's trains; (S.F.) here = the Santa Fe's station.
T['ds'] = ('Denver - Pueblo, southbound (Table 1)', [('1', 'daily', 'Royal Gorge'), ('3', 'daily', ''), ('15', 'daily', '')], [], '''0 +Denver|8.50a|4.10p|7.30p
10.3 +Littleton|9.08a||7.49p
20.7 Louviers|9.22a||
24.5 Sedalia|||f8.10p
32.5 +Castle Rock (Santa Fe)|9.39a||f8.23p
43.0 Larkspur (Santa Fe)|||f8.40p
51.9 +Palmer Lake|||f8.57p
74.9 +Colorado Springs|10.42a/10.47a|5.50p|9.30p/9.45p
87.9 Fountain (Santa Fe)|||
119.4 +Pueblo|11.45a|6.40p|10.50p''')
T['dn'] = ('Pueblo - Denver, northbound (Table 1; Monument, No. 16, from Table 3)', [], [('2', 'daily', 'Royal Gorge'), ('4', 'daily', ''), ('16', 'daily', '')], '''0 +Denver|6.30p|9.25a|7.15a
10.3 +Littleton (Santa Fe)|6.08p||f6.50a
24.5 Sedalia (Santa Fe)|||f6.28a
32.5 +Castle Rock|||6.17a
43.0 Larkspur|||6.01a
51.9 +Palmer Lake|||f5.47a
55.9 Monument (Santa Fe)|||f5.40a
74.9 +Colorado Springs (Santa Fe)|4.30p/4.35p|7.45a|5.00a/5.05a
87.9 Fountain|||4.38a
119.4 +Pueblo|3.30p|6.55a|3.50a''')
T['rg'] = ('Pueblo - Salt Lake City - Ogden by the Royal Gorge (Table 1)', [('1', 'daily', 'Royal Gorge')], [('2', 'daily', 'Royal Gorge')], '''119.4 +Pueblo|12.05p|3.10p
145.8 Portland||f2.33p
151.9 +Florence|12.52p|2.25p
160.0 +Canon City|1.14p|2.13p
164.8 +Royal Gorge|1.28p/1.38p|1.46p/1.56p
184.1 Texas Creek|2.11p|1.10p
215.1 +Salida|3.00p/3.10p|12.05p/12.20p
240.3 +Buena Vista|3.53p|11.25a
271.0 +Malta|4.53p|10.45a
281.0 Tennessee Pass|5.23p|10.23a
288.7 Pando|f5.45p|f9.56a
302.0 +Minturn|6.35p|9.20a
329.0 Eagle|7.11p|f8.22a
360.1 +Glenwood Springs|8.05p|7.30a
386.6 +Rifle|8.43p|6.45a
449.6 +Grand Junction|10.05p/10.25p|5.10a/5.25a
460.5 +Fruita|10.41p|4.43a
465.6 Loma|f10.48p|f4.34a
468.9 +Mack|f10.52p|4.28a
488.4 Westwater, Utah|f11.20p|4.02a
504.4 +Cisco|f11.45p|3.40a
528.1 Thompson|12.20a|3.10a
555.2 +Green River|1.06a|2.23a
581.4 Woodside|f1.44a|1.44a
603.2 Mounds|f2.19a|f1.16a
619.1 +Price|2.44a|12.57a
626.5 +Helper|3.20a|12.35a
630.3 Castle Gate||f12.13a
644.5 Colton|f4.08a|f11.41p
651.5 Soldier Summit|f4.23a|f11.30p
661.0 Gilluly|f4.44a|f11.08p
680.9 +Thistle|5.24a|10.28p
695.8 +Springville|f5.46a|f9.58p
701.2 +Provo|5.58a|9.51p
734.5 Midvale|f6.38a|
745.1 +Salt Lake City|7.05a/7.35a|8.25p/8.50p
750.9 North Salt Lake|f7.51a|f8.07p
760.6 Farmington|f8.07a|f7.51p
764.4 Kaysville|f8.13a|f7.45p
767.2 Layton|f8.18a|f7.40p
770.8 Clearfield|f8.25a|f7.33p
782.0 +Ogden|8.50a|7.10p''')
# Table 2 (November, 1947). Granby: Nos. 5 and 6 stop for through passengers (note), no time.
T['mof'] = ('Denver - Salt Lake City by the Moffat Tunnel (Table 2)', [('5', 'daily', 'Exposition Flyer'), ('7', 'daily', 'Prospector'), ('19', 'daily', 'Mountaineer')], [('6', 'daily', 'Exposition Flyer'), ('8', 'daily', 'Prospector'), ('20', 'daily', 'Mountaineer')], '''0 +Denver|2.00p|5.30p|8.05p|11.50a|8.15a|7.20a
129.3 +Bond (Orestod)|6.50p/7.00p|9.50p/9.57p|12.57a/1.12a|7.08a/7.18a|3.43a/3.50a|2.23a/2.33a
134.9 Glen|||f1.21a|||f2.08a
144.6 Burns|||1.36a|||1.53a
148.8 Sylvan|||f1.44a|||f1.44a
157.7 Sweetwater|||f1.59a|||f1.18a
166.8 Dotsero|||2.16a|||12.55a
175.4 Shoshone|||f2.36a|||f12.35a
185.0 +Glenwood Springs|8.30p|11.22p|3.10a|5.35a|2.06a|12.10a
197.6 +New Castle|||3.55a|||11.27p
204.4 Silt|||4.10a|||11.10p
211.5 +Rifle|||4.35a|||10.55p
228.9 +Grand Valley|||5.05a|||10.16p
241.5 +De Beque|||5.23a|||9.52p
261.9 +Palisade|||6.10a|||9.17p
267.4 Clifton|||6.25a|||9.02p
274.5 +Grand Junction|10.50p/11.00p|1.10a/1.20a|6.40a|3.25a/3.35a|12.05a/12.15a|8.50p
444.0 +Price||4.37a|||8.49p|
451.4 +Helper|3.45a|4.57a||11.30p|8.37p|
526.1 +Provo|6.21a|7.19a||8.56p|6.22p|
570.0 +Salt Lake City|7.25a|8.15a||8.00p|5.30p|''')
T['mon'] = ('Grand Junction - Montrose (Tables 2 and 12)', [('320', 'daily', 'Mountaineer')], [('319', 'daily', 'Mountaineer')], '''274.5 +Grand Junction|7.10a|8.35p
325.9 +Delta|9.03a|6.45p
336.5 +Olathe|9.27a|6.20p
347.2 +Montrose|9.50a|6.00p''')
# Table 3 (November 27, 1947). Southern Junction: no time. Heading 15-115-215: No. 15 to Pueblo, 115 to Alamosa, 215 to Durango (the Guide does not say where the number changes: Claude).
T['ala'] = ('Pueblo - Alamosa (Table 3)', [('115', 'daily', '')], [('116', 'daily', '')], '''119.4 +Pueblo|11.25p|2.45a
121.4 Minnequa|f11.37p|f2.15a
122.9 Southern Junction||
133.6 Marnel|f11.58p|f1.52a
142.0 Cedarwood|f12.13a|f1.39a
149.6 Mustang|f12.25a|f1.25a
153.4 Lascar|f12.32a|f1.17a
164.2 Sandy|f12.50a|f12.57a
170.4 +Walsenburg|1.00a|12.45a
185.5 +La Veta|1.45a|12.15a
190.1 Francisco|f2.01a|f12.01a
191.4 Occidental|f2.07a|f11.56p
197.1 Codo|f2.27a|f11.37p
202.4 Fir (La Veta Pass)|2.45a|11.19p
209.8 Sierra|f3.07a|f10.52p
216.3 Mortimer|f3.23a|f10.35p
222.9 +Fort Garland|3.40a|10.23p
227.6 +Blanca|3.55a|10.13p
235.0 Baldy|f4.12a|f10.00p
243.7 Hays|f4.32a|f9.47p
246.9 +Alamosa|4.45a|9.40p''')
T['ng'] = ('Alamosa - Durango, narrow gauge (Table 3)', [('215', 'daily', '')], [('216', 'daily', '')], '''246.9 +Alamosa|7.00a|8.30p
252.2 Henry|f7.10a|f8.19p
255.1 Estrella|f7.15a|f8.14p
261.4 +La Jara|7.30a|7.59p
264.5 Bountiful|f7.37a|f7.49p
268.5 +Romeo|7.45a|7.42p
275.5 +Antonito|8.05a|7.25p
286.0 Lava, N. Mex.|f8.31a|f6.55p
294.6 Big Horn, N. Mex.|f8.52a|f6.35p
301.3 Sublette, N. Mex.|f9.09a|f6.15p
305.7 Toltec, N. Mex.|9.22a|6.01p
313.6 Osier|f9.45a|f5.35p
317.3 Los Pinos|f10.03a|f5.18p
325.8 Cumbres|10.20a|5.02p
330.7 Cresco, N. Mex.|f10.39a|f4.39p
335.2 Lobato, N. Mex.|f10.56a|f4.19p
339.3 +Chama, N. Mex.|11.15a|4.05p
344.4 Willow Creek, N. Mex.|f11.26a|f3.44p
358.7 Monero, N. Mex.|f11.59a|f3.04p
362.2 Amargo, N. Mex.|f12.10p|f2.53p
364.8 Lumberton, N. Mex.|12.18p|2.47p
368.6 Dulce, N. Mex.|12.27p|2.36p
372.9 Navajo, N. Mex.|f12.40p|f2.23p
381.9 Juanita|f1.03p|f1.59p
385.6 Gato|1.21p|1.49p
390.4 Carracas|f1.35p|f1.35p
398.8 Arboles|1.56p|1.13p
405.9 Allison|f2.15p|f12.56p
414.1 La Boca|f2.35p|f12.37p
420.9 +Ignacio|2.53p|12.22p
432.5 Florida|f3.23p|f11.53a
446.7 +Durango|4.09p|11.15a''')
T['sil'] = ('Durango - Silverton, narrow gauge (Table 3)', [('461', 'Thu', 'M')], [('462', 'Thu', 'M')], '''446.7 +Durango|9.15a|4.35p
455.9 Trimble|f9.50a|f4.01p
457.7 Hermosa|9.57a|3.54p
464.3 Rockwood|10.26a|3.28p
477.5 Needleton|f11.40a|f2.10p
485.7 Elk Park|f12.14p|f1.40p
491.9 +Silverton|12.40p|1.15p''')
# Table 4 (November, 1947). No. 23: c Monday, Wednesday and Friday from Denver (d Tuesday, Thursday and Saturday from Granby, after midnight); No. 24: d Tuesday, Thursday and Saturday from Craig (e Wednesday, Friday and Sunday from Kremmling).
T['crg'] = ('Denver - Craig (Table 4)', [('9', 'daily', ''), ('23', 'Mon,Wed,Fri', '')], [('10', 'daily', ''), ('24', 'Tue,Thu,Sat', '')], '''0 +Denver|8.50a|8.20p|2.55p|6.20a
4 Zuni|f9.03a|f8.38p|f2.38p|
7 Ralston|f9.08a||f2.34p|
12 Leyden Junction|f9.18a||f2.27p|
24 Plainview|f9.48a|f9.35p|f1.56p|4.55a
31 Crescent|f10.05a||f1.38p|
37 Pine Cliff|10.25a|10.19p|1.22p|4.12a
42 Rollinsville|10.38a|10.33p|1.10p|3.57a
47 Tolland|f10.50a|f10.48p|f1.00p|f3.45a
50 East Portal|10.57a|10.56p|12.54p|3.35a
57 Winter Park|11.12a|11.16p|12.38p|3.15a
62 Fraser|11.24a|11.32p|12.24p|2.50a
66 Tabernash|11.32a|11.40p|12.16p|2.40a
76 Granby|11.55a|12.06a|11.55a|2.10a
80 Drowsy Water|f11.58a||f11.43a|
86 Hot Sulphur Springs|12.07p|12.30a|11.35a|1.35a
91 Parshall|12.17p||11.21a|
103 +Kremmling|12.36p|1.21a|11.05a|12.55a
106 Gore|f12.39p||f10.58a|
117 Radium|1.05p|f2.00a|10.32a|f12.20a
126 State Bridge|f1.21p||f10.15a|
129 +Bond (Orestod)|1.29p|2.35a|10.10a|11.50p
134 McCoy|1.44p|f2.53a|9.51a|f11.20p
143 Volcano|f2.07p||f9.29a|
150 Egeria|f2.27p||f9.09a|
153 Toponas|2.32p|f3.51a|9.04a|f10.23p
162 Yampa|2.51p|4.13a|8.50a|10.00p
168 Phippsburg|3.10p|4.45a|8.35a|9.35p
171 Oak Creek|3.25p|5.05a|8.20a|9.18p
172 Oak Hills|f3.27p|f5.07a|f8.18a|f9.17p
175 Haybro|3.34p|5.16a|8.11a|f9.10p
184 Sidney|f3.48p|f5.30a|f7.56a|f8.53p
191 +Steamboat Springs|4.13p|6.01a|7.45a|8.40p
198 Brookston|f4.21p|f6.11a|f7.28a|f8.18p
201 Milner|4.26p|6.19a|7.23a|f8.12p
206 Bear River|f4.34p|f6.29a|f7.15a|f8.02p
208 Mt. Harris|4.42p|6.40a|7.12a|7.58p
215 +Hayden|4.55p|7.00a|7.00a|7.43p
219 Cary Ranch|f5.03p|f7.10a|f6.50a|f7.34p
231 +Craig|5.40p|7.45a|6.30a|7.15p''')
# Table 27 (June 8, 1947), with Table 1 between Thistle and Salt Lake City (miles: from Salt Lake City). a: stops on signal at certain stations, entered as f. Thistle: Table 1 has 3.47 a.m. and 5.30 p.m., Table 27 3.52 a.m. and 5.25 p.m.: arrival and departure.
T['mar'] = ('Salt Lake City - Thistle - Marysvale (Tables 1 and 27)', [('12', 'daily', '')], [('11', 'daily', '')], '''0 +Salt Lake City|1.30a|7.30p
2.6 Roper|f1.38a|f7.18p
6.7 Murray|f1.45a|f7.10p
10.6 Midvale|1.55a|7.04p
16.5 Riverton|f2.05a|f6.54p
28.1 Lehi|2.24a|f6.37p
31.4 +American Fork|2.31a|6.31p
37.9 Geneva|f2.43a|f6.20p
43.9 +Provo|3.04a|6.08p
49.3 +Springville|3.19a|5.54p
64.2 +Thistle|3.47a/3.52a|5.25p/5.30p
71.9 Pines|f4.10a|f5.04p
79.0 Indianola|f4.27a|4.49p
87.5 Hill Top|f4.47a|f4.31p
91.4 Milburn|f4.56a|f4.22p
92.7 Oak Creek|f4.59a|f4.19p
96.2 Fairview|5.08a|4.11p
102.8 +Mount Pleasant|5.26a|3.55p
108.3 Spring City|5.40a|3.41p
117.6 +Ephraim|6.06a|3.20p
125.0 +Manti|6.25a|3.03p
130.5 Sterling|6.38a|f2.46p
137.1 Gunnison|6.54a|2.32p
143.4 Axtell|7.08a|f2.18p
146.8 Redmond|7.15a|f2.10p
150.6 +Salina|7.27a|2.02p
155.8 Aurora|7.38a|f1.49p
160.5 Sigurd|7.52a|1.40p
164.3 Kema|f8.01a|f1.32p
167.9 +Richfield|8.15a|1.24p
175.9 +Elsinore|8.37a|1.05p
180.7 Joseph|8.48a|f12.52p
184.8 Sevier|f9.00a|12.43p
196.4 +Marysvale|9.35a|12.15p''')
XTRA = {'1': 'Stops ten minutes in the Royal Gorge.', '2': 'Stops ten minutes in the Royal Gorge.', '5': 'With the Burlington and the Western Pacific, Chicago - Oakland Pier.', '6': 'With the Western Pacific and the Burlington, Oakland Pier - Chicago.',
        '215': 'Narrow gauge (3 ft.).', '216': 'Narrow gauge (3 ft.).', '461': 'Thursdays only; narrow gauge (3 ft.).', '462': 'Thursdays only; narrow gauge (3 ft.).'}
for k, (ti, dn, up, t) in T.items():
    rows = [l.split('|') for l in t.split('\n')]; n = len(dn) + len(up); st = UT if k == 'mar' else CO; out = []
    for r in rows:
        assert len(r) == n + 1, (k, r); mi, nm = r[0].split(' ', 1)
        if nm in ('Cisco', '+Cisco') or k == 'rg' and float(mi) > 488: st = UT
        if k == 'mof' and float(mi) > 280: st = UT
        nm2 = nm.lstrip('+'); s = st
        if nm2.endswith(', Utah'): nm2, s = nm2[:-6], UT
        if nm2.endswith(', N. Mex.'): nm2, s = nm2[:-9], NM
        out.append((float(mi), f'{nm2}, {s}', int(nm[0] == '+'), {UT: 'UT', CO: 'CO', NM: 'NM'}[s], r[1:]))
    cells = [[''] * n for _ in out]
    for j in range(n):
        idx = [i for i, o in enumerate(out) if o[4][j]]; d = j < len(dn); a, b = (idx[0], idx[-1]) if d else (idx[-1], idx[0])
        for i in idx:
            c = out[i][4][j]
            if '/' in c: x, y = c.split('/'); c = f'ar {x} / lv {y}'
            elif i == a: c = 'lv ' + c
            elif i == b: c = 'ar ' + c
            cells[i][j] = c
    with open(os.path.join(H, 'timetables_drg', f'drg_{k}.csv'), 'w') as f:
        f.write(f'# Denver & Rio Grande Western, {ti} (Official Guide, May 1948; Brendan\'s images, 27 Dec 2026). Mountain time. Written by tools/drg_gen.py: change it there.\n')
        for q, dr in ((dn, 'down'), (up, 'up')):
            for num, days, nm in q:
                mixed = nm == 'M'; nm = '' if mixed else nm; no = ('M' if mixed else '') + num
                f.write(f'#train col=No{num} num={num} dir={dr} days="{days}" kind={"mixed" if mixed else "passenger"}' + (f' name="{nm}"' if nm else '') + f' note="{nm + ", " if nm else ""}Rio Grande No. {num} {G}{" " + XTRA[num] if num in XTRA else ""}"\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(f'No{q[0]}' for q in dn + up) + '\n')
        for (mi, nm, p, pv, _), c in zip(out, cells): f.write(f'{mi:g},"{nm}",{p},{pv},M,' + ','.join(c) + '\n')
    print(k, len(rows), n)
