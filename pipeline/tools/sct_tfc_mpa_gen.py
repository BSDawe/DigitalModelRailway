"""The Live Oak, Perry & Gulf, the Birmingham & Southeastern, the Sumter & Choctaw, the Trans Florida Central (the Fellsmere Railroad in the KMZ; Brendan) and the Maryland & Pennsylvania (Official Guide, May 1948; Brendan's images and Mississippi Rails KMZs, 27 Dec 2026): writes
timetables_shortlines/sct_t001.csv, tfc_t001.csv, mpa_t001.csv, lop_t001 / t002.csv, bhse_t001.csv and, given the KMZs, the traces.
  python3 -I tools/sct_tfc_mpa_gen.py [Sumter__Choctaw.kmz Fellsmere_RR.kmz Maryland__Pennsylvania_RR_MA.kmz Maryland__Pennsylvania_RR_PA.kmz Live_Oak_Perry__Gulf_RR.kmz Birmingham__Southeastern.kmz]"""
import json, math, os, re, sys, zipfile
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); H = os.path.join(B, 'timetables_shortlines')
MPA = '''0 +Baltimore|1.50|7.10|10.35|5.20
2.6 Evergreen|f1.57|f7.17|f10.23|f5.06
3.2 Notre Dame|f2.00|f7.20|f10.21|f5.04
4.3 Homeland|f2.04|f7.24|f10.18|f5.01
5.1 Woodbrook|f2.06|f7.26|f10.16|f4.59
6.2 Sheppard|f2.08|f7.28|f10.14|f4.57
7.0 +Towson|2.14|7.35|10.12|4.55
7.7 Towson Heights|f2.17|f7.38|f10.04|f4.43
9.6 Oakleigh|f2.21|f7.42|f9.59|f4.38
11.2 Loch Raven|f2.25|7.46|f9.55|4.34
11.9 Maryland School|f2.26|f7.47|f9.53|f4.32
12.6 Summerfield|f2.27|f7.48|f9.52|f4.31
13.4 Notch Cliff|f2.29|f7.50|f9.50|f4.29
14.5 Glenarm|2.34|7.56|9.48|4.27
15.8 Long Green|f2.38|f8.00|f9.43|f4.23
16.8 Hyde|2.41|8.03|9.40|4.20
18.4 Baldwin|2.45|8.07|9.37|4.17
21.2 Laurel Brook|f2.51|f8.13|f9.29|f4.09
22.3 Fallston|2.56|8.19|9.26|4.06
24.2 Vale|f3.01|f8.23|f9.20|f4.00
26.5 +Bel Air|3.12|8.35|9.15|3.55
28.5 Bynum|f3.17|f8.40|f9.05|f3.45
30.3 Forest Hill|3.23|8.46|9.01|3.41
32.3 Sharon|f3.28|f8.51|f8.53|f3.32
33.7 Fern Cliff|f3.33|f8.54|f8.49|f3.29
35.3 Rocks|3.38|9.00|8.45|3.25
37.3 Minefield|f3.46|f9.08|f8.39|f3.19
38.6 Street|3.50|9.12|8.36|3.16
40.3 Pylesville|3.54|9.16|8.31|3.11
42.4 Whiteford|4.00|9.22|8.26|3.06
43.3 Cardiff|4.03|9.25|8.22|3.02
43.8 +Delta|4.07|9.30|8.20|3.00
45.9 Bryansville|f4.12|f9.35|f8.10|f2.50
46.9 Castle Fin|f4.15|f9.38|f8.07|f2.47
49.4 Southside|f4.21|f9.44|f8.01|f2.41
50.6 Woodbine|4.25|9.48|7.57|2.37
51.6 Bridgeton|4.28|9.51|7.54|2.34
53.5 Bruce|f4.33|f9.56|f7.49|f2.29
56.5 Muddy Creek Forks|4.40|10.03|7.42|2.22
57.1 High Rock|4.43|10.06|7.39|2.19
59.4 Laurel|4.49|10.12|7.33|2.13
60.9 Fenmore|f4.53|f10.16|f7.29|f2.09
61.3 Brogueville|4.55|10.18|7.28|2.08
63.6 Felton|5.01|10.24|7.22|2.02
64.8 Brownton|f5.04|f10.27|f7.17|f1.57
66.8 Springvale|f5.09|f10.32|f7.13|f1.53
68.3 +Red Lion|5.16|10.42|7.10|1.50
70.5 Dallastown|5.24|10.49|6.58|1.38
70.3 Yoe|5.32|10.57|6.48|1.28
70.8 Relay|f5.33|f10.58|f6.46|f1.26
72.1 Ore Valley|f5.36|f11.01|f6.43|f1.23
72.8 Ben Roy|f5.37|f11.02|f6.41|f1.21
73.3 Enterprise|f5.38|f11.03|f6.40|f1.20
74.4 Paper Mill|f5.40|f11.05|f6.38|f1.18
75.3 Plank Road|f5.42|f11.07|f6.36|f1.16
77.2 +York|5.55|11.20|6.30|1.10'''
SCT = '''0 +Lilita|11.30|7.40||7.25|11.15|
3 +Bellamy|11.40|7.50|7.50|7.15|11.00|11.00
6 Soctum Hill||f8.00|f8.00||f10.50|f10.50
10 Whitfield||8.10|8.10||10.40|10.40
14 Persimmon Grove||f8.25|f8.25||f10.25|f10.25
16 Edna||8.30|8.30||10.20|10.20
19 Indian Springs||f8.40|f8.40||f10.10|f10.10
21 Deas||f8.45|f8.45||f10.05|f10.05
23 +Choctaw City||8.50|8.50||10.00|10.00'''
TFC = '''0 +Fellsmere|9.00|2.45|11.50|4.50
9.93 +Sebastian|9.35|3.20|11.15|4.15'''
LOP = '''0 +Live Oak|2.30|5.00||12.48|8.40
3.0 Slade|2.40|5.10||12.38|8.30
6.5 Starr|f2.52|f5.22||f12.25|f8.13
8.5 Mercer|f2.57|f5.27||f12.21|f8.08
10.0 Newburn|f3.00|f5.30||f12.17|f8.04
14.0 Lancaster|f3.08|f5.38||f12.08|f7.54
17.0 Dowling Park|3.15|5.45||12.01|7.45
18.0 Chancey|f3.23|f5.53||f11.49|f7.33
20.7 +Mayo Junction|f3.28|f5.58|10.15|11.43|f7.24
22.0 Day|3.33|6.03|10.11||7.20
28.0 Townsend|f3.49|f6.19|f9.53||f7.05
33.0 Smith|f4.02|f6.32|f9.40||f6.50
40.0 Foley Junction|4.24|6.54|9.24||6.29
41.0 Foley|4.51|7.25|9.15||6.21
44.0 +Perry|5.06|7.45|8.45||5.36'''
MAYO = '''20.7 +Mayo Junction|10.15|11.43
25.5 Dell|f10.29|f11.29
29.0 Peterson|f10.39|f11.18
32.7 +Mayo|10.51|11.08'''
BSE = '''0 +Milstead|7.15|4.50|11.30|10.20|4.35|6.55
7 +Tallassee|7.35|5.10|11.50|10.00|4.15|6.35'''
def out(fn, head, cols, T, st, tz, kind='passenger'):
    rows = [l.split('|') for l in T.split('\n')]
    with open(os.path.join(H, fn), 'w') as f:
        f.write(head)
        for c, n, up, days, ap, nt in cols: f.write(f'#train col={c} num={n} dir={"up" if up else "down"} days="{days}" kind={kind} note="{nt}"\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(c[0] for c in cols) + '\n')
        for i, r in enumerate(rows):
            mi, y = r[0].split(' ', 1); S = st(float(mi)); v = []
            for k, (c, n, up, days, ap, nt) in enumerate(cols, 1):
                x = r[k]; have = [j for j, q in enumerate(rows) if q[k]]
                if not x: v.append(''); continue
                h, m = map(int, x.lstrip('f').split('.')); fl = 'f' if x[0] == 'f' else ''
                a = ('a' if h in (10, 11) else 'p' if h == 12 else ap) if fn[:3] in ('lop', 'mpa') and n == 2 else ap; t = f'{fl}{h}.{m:02d}{a}'
                v.append((('ar ' if (i == have[0]) == bool(up) else 'lv ') if i in (have[0], have[-1]) else '') + t)
            f.write(f'{mi},"{y.lstrip("+")}, {S[0]}",{int(y[0] == "+")},{S[1]},{tz},' + ','.join(v) + '\n')
def note(road, n, days, z): return f'{road} {n}, {days} (Official Guide, May 1948; {z} time).'
M = lambda n: note('Maryland & Pennsylvania', f'No. {n}', 'daily except Sunday', 'Eastern')
out('mpa_t001.csv', """# Maryland & Pennsylvania Railroad, Baltimore - York (Official Guide, May 1948, table dated April 25, 1948; Brendan's image, 27 Dec 2026). Eastern time. All daily except Sunday (dagger). f flag stop.
# Miles as printed: Dallastown 70.5, before Yoe 70.3: it is at the end of a branch of 0.7 mile, run in and back out of. "Minefield" as printed (a broken letter).
""", [('No7', 7, 0, 'ex Sun', 'p', M(7)), ('No3', 3, 0, 'ex Sun', 'a', M(3)), ('No8', 8, 1, 'ex Sun', 'a', M(8)), ('No12', 12, 1, 'ex Sun', 'p', M(12))], MPA, lambda m: ('Md.', 'MD') if m < 43.5 else ('Pa.', 'PA'), 'E')
S = lambda n, d='daily except Sunday': note('Sumter & Choctaw', f'No. {n}', d, 'Central')
out('sct_t001.csv', """# Sumter & Choctaw Railway, Lilita - Bellamy - Choctaw City (Official Guide, May 1948, table dated March, 1948; Brendan's image, 27 Dec 2026). Central time. "Passenger service for Alabama intrastate traffic only."
# Nos. 3 and 4: daily (*) between Bellamy and Choctaw City, daily except Sunday (dagger) to and from Lilita: the Sunday trains have columns of their own. f stops on signal.
""", [('No5', 5, 0, 'ex Sun', 'a', S(5)), ('No3', 3, 0, 'ex Sun', 'a', S(3)), ('No3S', 3, 0, 'Sun', 'a', S(3, 'Sunday, from Bellamy')), ('No2', 2, 1, 'ex Sun', 'a', S(2)), ('No4', 4, 1, 'ex Sun', 'a', S(4)), ('No4S', 4, 1, 'Sun', 'a', S(4, 'Sunday, to Bellamy'))], SCT, lambda m: ('Ala.', 'AL'), 'C')
F = lambda t, d: note('Trans Florida Central', t, d, 'Eastern')
out('tfc_t001.csv', """# Trans Florida Central Railroad, Fellsmere - Sebastian (Official Guide, May 1948, note dated March, 1948; Brendan's image, 27 Dec 2026). Eastern time. The trains have no numbers. Connection at Sebastian with the Florida East Coast.
""", [('TrainA', 'Train', 0, 'ex Sun', 'a', F('9.00 a.m. from Fellsmere', 'daily except Sunday')), ('TrainB', 'Train', 0, 'daily', 'p', F('2.45 p.m. from Fellsmere', 'daily')), ('TrainC', 'Train', 1, 'ex Sun', 'a', F('11.15 a.m. from Sebastian', 'daily except Sunday')), ('TrainD', 'Train', 1, 'daily', 'p', F('4.15 p.m. from Sebastian', 'daily'))], TFC, lambda m: ('Fla.', 'FL'), 'E')
L = lambda n, x='': note('Live Oak, Perry & Gulf mixed train', f'No. {n}', 'daily except Sunday', 'Eastern') + x
out('lop_t001.csv', """# Live Oak, Perry & Gulf Railroad, Live Oak - Perry (Official Guide, May 1948, table dated April, 1948; Brendan's image, 27 Dec 2026). Eastern time. All mixed trains, daily except Sunday (dagger). f flag stop.
# No. 2 stands at Mayo Junction 10.15 - 11.43 a.m. while its train makes the run to Mayo and back as Nos. 5 and 6 (the second table's column is headed 6-2): cut there, in two columns. Freight service only: Fenholloway (38.0), Perry - Springdale (47.0).
""", [('No3', 3, 0, 'ex Sun', 'p', L(3)), ('No1', 1, 0, 'ex Sun', 'a', L(1)), ('No2', 2, 1, 'ex Sun', 'a', L(2, ' On to Mayo as No. 5.')), ('No2B', 2, 1, 'ex Sun', 'p', L(2, ' From Mayo as No. 6.')), ('No4', 4, 1, 'ex Sun', 'p', L(4))], LOP, lambda m: ('Fla.', 'FL'), 'E', 'mixed')
out('lop_t002.csv', """# Live Oak, Perry & Gulf Railroad, Live Oak and Mayo (Official Guide, May 1948, table dated March, 1948; Brendan's image, 27 Dec 2026). Eastern time. Mixed trains, daily except Sunday (dagger). f flag stop. Mayo Junction - Live Oak: No. 2 of the first table.
""", [('No5', 5, 0, 'ex Sun', 'a', L(5, ' From Perry as No. 2.')), ('No6', 6, 1, 'ex Sun', 'a', L(6, ' On to Live Oak as No. 2.'))], MAYO, lambda m: ('Fla.', 'FL'), 'E', 'mixed')
W = lambda n: note('Birmingham & Southeastern motor train', f'No. {n}', 'daily', 'Central')
out('bhse_t001.csv', """# Birmingham & Southeastern Railroad, Milstead - Tallassee (Official Guide, May 1948, table dated March, 1948; Brendan's image, 27 Dec 2026). Central time. All daily (*), motor trains (the sign). No times at Tuckabatchie (mile 4): left out.
""", [('No28', 28, 0, 'daily', 'p', W(28)), ('No26', 26, 0, 'daily', 'p', W(26)), ('No22', 22, 0, 'daily', 'a', W(22)), ('No21', 21, 1, 'daily', 'a', W(21)), ('No25', 25, 1, 'daily', 'p', W(25)), ('No27', 27, 1, 'daily', 'p', W(27))], BSE, lambda m: ('Ala.', 'AL'), 'C', 'motor')
if len(sys.argv) > 1:
    P = {}
    for a in sys.argv[1:]:
        z = zipfile.ZipFile(a); s = z.read(next(n for n in z.namelist() if n.endswith('.kml'))).decode('utf8', 'replace')
        for m in re.findall(r'<Placemark.*?</Placemark>', s, re.S):
            c = re.search(r'<coordinates>([^<]*)', m)
            if c: P[os.path.basename(a).split('-')[-1][:6] + '|' + re.search(r'<name>([^<]*)', m)[1]] = [[round(float(x), 6) for x in p.split(',')[:2]] for p in c[1].split()]
    def ft(n, c, **k): return dict(type='Feature', properties=dict(name=n, **k), geometry=dict(type='LineString', coordinates=c))
    w = lambda k, F: json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(B, 'traces', 'shortlines', k + '.geojson'), 'w'))
    w('sct', [ft('Lilita AL to Choctaw City AL', P['Sumter|Untitled Path'])]); w('tfc', [ft('Sebastian FL to Fellsmere FL', P['Fellsm|Sebastian FL to Fellsmere FL'])])
    q = [P['Live_O|' + n] for n in ('Live Oak FL existing', 'Live Oak FL to Milepost 31', 'Milepost 31 to Blue Creek Jct', 'Blue Creek Jct to Perry existing', 'Mayo Jct to Alton FL')]
    km = lambda a, b: math.hypot((a[0] - b[0]) * 111.3 * math.cos(math.radians(a[1])), (a[1] - b[1]) * 111)
    c = q[3][::-1]; d = 0
    for u, v in zip(c, c[1:]):                                       # Foley Junction: 2.0 miles from Perry (41.0 - 44.0, less the mile in and out)
        e = km(u, v) / 1.609
        if d + e > 2: t = (2 - d) / e; fj = [round(u[k] + t * (v[k] - u[k]), 6) for k in (0, 1)]; break
        d += e
    m = [-83.5300, 30.0660]; t = 1.609 / km(fj, m); fo = [round(fj[k] + t * (m[k] - fj[k]), 6) for k in (0, 1)]; print('Foley Junction', fj, 'Foley', fo)
    w('lop', [ft(n, x) for n, x in zip(('Live Oak FL existing', 'Live Oak FL to Milepost 31', 'Milepost 31 to Blue Creek Jct', 'Blue Creek Jct to Perry existing', 'Mayo Jct to Alton FL'), q)] + [ft('Foley Junction - Foley (Claude: no track on file; the printed mile, towards the mill)', [fj, fo], own='est:lop')])
    w('bhse', [ft('Milstead to Tallassee', P['Birmin|Mistead to Tallassee'])])
    b = P['Maryla|Baltimore MD to MD/PA State Line']
    t = [[round(float(x), 6) for x in p.split(',')[:2]] for p in re.search(r'<coordinates>([^<]*)', open(os.path.join(B, 'traces', 'shortlines', 'mpa_baltimore_brendan.kml')).read())[1].split()]
    P['Maryla|Baltimore MD to MD/PA State Line'] = t[:0:-1] + b[2:]                # the terminal by Brendan's trace (27 Dec 2026), without its 40 m tick at the junction; the KMZ's first two points gave way
    w('mpa', [ft(n, P['Maryla|' + n]) for n in ('Baltimore MD to MD/PA State Line', 'Delta PA to PA/MD State Line', 'York PA to Delta PA', 'Dallstown Jct to Dallstown PA', 'York existing')])
