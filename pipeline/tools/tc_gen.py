"""The Tennessee Central, Eastern Division (Official Guide, May 1948; Brendan's images and Mississippi Rails KMZ, 26 Dec 2026): writes timetables_shortlines/tc_t001.csv and, given the doc.kml, traces/shortlines/tc.geojson.
"f -" (a flag stop without a time) gets a time by the miles, estimated ('~'); "- -" is no stop.   python3 tools/tc_gen.py [TC.kml]"""
import json, os, sys
import xml.etree.ElementTree as ET
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def m(x): h, t = x[:-1].split('.'); return int(h) % 12 * 60 + int(t) + (720 if x[-1] == 'p' else 0)
def s(v): v = round(v) % 1440; return f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}{'a' if v < 720 else 'p'}"
T = '''0 +Nashville|8.45p|8.30a|6.30p|6.00a
1.8 Shops||f8.35a|f6.25p|
7.8 Donelson||f8.47a|f6.08p|f5.37a
10.6 Hermitage||f|f|
12.7 Tulip Grove||f|f|
15.0 Green Hill||f9.01a|f5.52p|
17.0 Mount Juliet|f|||f
20.9 Beckwith||f|f|
23.4 Martha||f9.16a|f5.36p|f5.07a
26.9 Horn Springs||f|f|
28.6 Egan||f|f|
32.0 +Lebanon|9.50p|9.40a|5.20p|4.50a
37.5 Greenwood||f|f|
39.3 Shop Springs||f9.54a|f5.04p|f4.31a
43.4 Cherry Valley||f|f|
45.0 Watertown|10.15p|10.08a|4.53p|4.20a
49.5 Holmes Gap||f|f|
52.6 North Alexandria|f10.28p|10.23a|4.37p|f4.05a
55.7 Sykes||f|f|f
58.6 Hickman|f|||f
60.9 +Carthage Junction|10.50p|10.40a|4.20p|3.47a
64.4 Sebowisha||f|f|
65.6 Lancaster|f11.01p|10.52a|4.08p|f3.35a
69.0 Caney Fork||f|f|
70.0 Buffalo Valley|f11.09p|11.02a|3.58p|f3.25a
75.0 Silver Point|f11.21p|11.16a|3.45p|3.12a
79.3 Boma||f|f|
82.4 Baxter|f11.34p|11.30a|3.32p|f2.57a
85.1 Double Springs|f11.39p|11.35a|3.27p|f2.50a
90.3 +Cookeville|12.01a|11.55a|3.15p|2.40a
94.5 +Algood|12.11a|12.10p|2.57p|2.20a
97.9 Parragon||f12.21p|f2.45p|
99.9 Brotherton||f|f|
104.1 Bilbrey||f|f|
108.4 +Monterey|12.50a|12.50p|2.25p|1.45a
112.9 Dripping Springs||f|f|
117.3 Mayland|f1.08a|1.08p|2.04p|f1.24a
121.9 Pomona Road||f1.16p|f1.55p|
125.7 Creston||f1.26p|f1.45p|f1.00a
130.8 Crossville|1.40a|1.40p|1.33p|12.50a
135.0 Dorton||f1.50p|f1.20p|
137.2 Otter Creek||f|f|
141.6 Crab Orchard|2.03a|2.03p|1.08p|12.16a
146.0 Ozone||f2.13p|f12.56p|
149.4 Daysville||f2.20p|f12.48p|
152.8 Westel||f|f|
156.9 Rockwood|2.40a|2.40p|12.33p|11.37p
160.1 Cardiff||f|f|
163.5 +Emory Gap|2.53a|2.53p|12.21p|11.22p
165.8 +Harriman|3.00a|3.00p|12.15p|11.15p'''
rows = [l.split('|') for l in T.split('\n')]; mi = [float(r[0].split(' ', 1)[0]) for r in rows]; nm = [r[0].split(' ', 1)[1] for r in rows]; out = [[] for _ in rows]; NUM = [(4, 0), (2, 0), (1, 1), (3, 1)]
for c, (n, up) in enumerate(NUM, 1):
    known = [i for i, r in enumerate(rows) if len(r[c]) > 1]; tm = {i: m(rows[i][c].lstrip('f')) for i in known}
    for i, r in enumerate(rows):
        v = r[c]
        if v == 'f':
            a = max(k for k in known if k < i); b = min(k for k in known if k > i); d = tm[b] - tm[a]; d += 1440 if d < -720 else -1440 if d > 720 else 0
            v = '~f' + s(tm[a] + d * (mi[i] - mi[a]) / (mi[b] - mi[a]))
        elif i in (known[0], known[-1]): v = ('ar ' if (i == known[0]) == bool(up) else 'lv ') + v
        out[i].append(v)
KNOX = {4: ' Goes on over the Southern Railway to Knoxville, 6.50 a.m. Eastern time (not on the map yet).', 3: ' From Knoxville 9.40 p.m. Eastern time over the Southern Railway (not on the map yet).'}
with open(os.path.join(B, 'timetables_shortlines', 'tc_t001.csv'), 'w') as f:
    f.write("""# Tennessee Central Railway, Eastern Division, Nashville - Harriman (Official Guide, May 1948, table dated July 13, 1947; Brendan's images, 26 Dec 2026). Central time. All daily (*). f flag stop; "f -" (no time printed) estimated by
# the miles; "- -" no stop: Stone River (9.9) and Campbell Junction (118.8), where nothing stops, are left out. Mount Juliet, No. 4: stops on flag to discharge passengers from Nashville or to receive for Cookeville or beyond.
# Nos. 3 and 4 run in connection with the Southern, Harriman - Knoxville (50.0 miles), and by it to Washington and New York. The Western Division (Nashville - Clarksville - Hopkinsville) is a table of its own, not on file.
""")
    for n, up in NUM: f.write(f'#train col=No{n} num={n} dir={"up" if up else "down"} days="daily" kind=passenger note="Tennessee Central No. {n}, daily (Official Guide, May 1948; Central time).{KNOX.get(n, "")}"\n')
    f.write('mile,station,principal,prov,tz,' + ','.join(f'No{n}' for n, _ in NUM) + '\n')
    for x, y, o in zip(mi, nm, out): f.write(f'{x:g},"{y.lstrip("+")}, Tenn.",{int(y[0] == "+")},TN,C,' + ','.join(o) + '\n')
if len(sys.argv) > 1:
    P = {}
    for e in ET.parse(sys.argv[1]).getroot().iter():
        if e.tag.endswith('}Placemark'):
            ns = e.tag.split('}')[0] + '}'
            for q in e.iter(ns + 'coordinates'): P[(e.findtext(ns + 'name') or '').strip()] = [[round(float(x), 6) for x in p.split(',')[:2]] for p in q.text.split()]
    W = ('Nashville Terminal', 'Nashville TN to Lebanon TN', 'Lebanon TN to Monterey TN', 'Monterey TN to Crossville TN', 'Crossville TN to Crab Orchard TN', 'Crab Orchard TN to Emory Gap TN', 'Emory Gap TN to Harriman TN', 'Harriman TN existing')
    json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'name': n}, 'geometry': {'type': 'LineString', 'coordinates': P[n]}} for n in W]}, open(os.path.join(B, 'traces', 'shortlines', 'tc.geojson'), 'w'))
