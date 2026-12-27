"""The East Broad Top and the Piedmont & Northern (Official Guide, May 1948; Brendan's images and Mississippi Rails KMZs, 26 Dec 2026): writes timetables_shortlines/ebt_t001.csv, pn_t001.csv (Charlotte - Gastonia),
pn_t002.csv (Spartanburg - Greenwood) and, given the two or three doc.kml files, the traces. A stop printed "- -" or "f -" without a time gets one by the miles (estimated, '~', flag).
  python3 tools/ebt_pn_gen.py [EBT.kml PN_NC.kml PN_SC.kml]"""
import json, os, sys
import xml.etree.ElementTree as ET
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); H = os.path.join(B, 'timetables_shortlines')
def m(x): h, t = x[:-1].split('.'); return int(h) % 12 * 60 + int(t) + (720 if x[-1] == 'p' else 0)
def s(v): v = round(v) % 1440; return f"{(v // 60 - 1) % 12 + 1}.{v % 60:02d}{'a' if v < 720 else 'p'}"
EBT = '''0 +Mount Union|3.00p|8.25a||7.40a|2.00p|
1 Allenport|-|-||-|-|
4 Aughwick|-|-||-|-|
5 Pump Station|-|-||-|-|
7 Shirleysburg|3.35p|8.59a||7.14a|1.29p|
11 +Orbisonia|3.50p/4.15p|9.13a/9.38a|4.25a|7.00a|1.10p/1.15p|3.15p
14 Pogue|f4.25p|f9.49a|f4.34a||-|f3.07p
17 Three Springs|4.35p|10.00a|4.42a||12.48p|3.01p
19 Saltillo|4.45p|10.10a|4.49a||12.40p|2.55p
23 Kimmel||f10.24a|f5.06a||f12.23p|f2.40p
24 Coles||f10.29a|f5.10a||f12.15p|f2.37p
25 Rocky Ridge||-|f5.14a||-|f2.33p
27 Cooks||f10.41a|f5.21a||f12.05p|f2.29p
30 +Robertsdale||10.54a|5.30a||11.55a|2.20p
32 +Woodvale||11.05a|5.39a||11.05a|2.10p
33 +Alvan|||5.45a|||2.05p'''
NC = '''0 +Charlotte|6.00p|2.00p|10.00a|8.00a|7.55a|9.55a|1.25p|5.30p
3.6 Hoskins|f6.09p|f2.09p|f10.09a|f8.09a|f7.45a|f9.45a|f1.15p|f5.15p
4.2 +Pinoca|f6.11p|f2.11p|f10.11a|f8.11a|f7.43a|f9.43a|f1.13p|f5.13p
7.0 Thrift|6.16p|2.16p|10.16a|8.16a|7.39a|9.39a|1.09p|5.09p
8.6 Rhyne|-|-|-|-|-|-|-|-
10.7 +Sodyeco|f6.21p|f2.21p|f10.21a|f8.21a|f7.32a|f9.32a|f1.02p|f5.02p
11.2 +Mount Holly|6.25p|2.25p|10.25a|8.25a|7.30a|9.30a|1.00p|5.00p
12.2 Hutchison|-|-|-|-|-|-|-|-
13.6 +Belmont Junction|6.30p|2.30p|10.30a|8.30a|7.22a|9.22a|12.52p|4.52p
16.6 McAdenville Junction|f6.37p|f2.37p|f10.37a|f8.37a|f7.15a|f9.15a|f12.45p|f4.45p
18.0 Lowell|6.40p|2.40p|10.40a|8.40a|7.13a|9.13a|12.43p|4.43p
19.8 Ranlo|f6.43p|f2.43p|f10.43a|f8.43a|f7.09a|f9.09a|f12.39p|f4.39p
20.9 Groves|f6.46p|f2.46p|f10.46a|f8.46a|f7.07a|f9.07a|f12.37p|f4.37p
21.5 Ozark|-|-|-|-|-|-|-|-
23.4 +Gastonia|6.55p|2.55p|10.55a|8.55a|7.00a|9.00a|12.30p|4.30p'''
SC = '''0 +Spartanburg|1.30p|9.00a|12.30p|5.00p
4.9 Calvert|f1.40p|f9.10a|f12.12p|f4.47p
6.6 Clevedale|f1.43p|f9.13a|f12.08p|f4.45p
10.1 Tucapau|1.50p|9.20a|12.02p|4.36p
12.0 Lyman|1.56p|9.25a|11.57a|4.31p
13.3 Duncan|f2.00p|f9.29a|f11.52a|f4.26p
18.3 Greer|2.12p|9.40a|11.42a|4.16p
21.9 Chick Springs|f2.20p|f9.50a|f11.30a|f4.06p
23.0 Taylors|2.25p|f9.53a|11.27a|4.03p
27.0 Paris|f2.33p|f10.02a|f11.20a|f3.54p
31.5 +Greenville|3.05p|10.30a|11.00a|3.30p
42.1 Golden Grove|f3.33p|f10.56a|f10.20a|f2.58p
44.1 Piedmont|3.38p|11.00a|10.15a|2.54p
48.8 Pelzer|3.48p|11.10a|10.05a|2.44p
50.9 Williamston|3.53p|f11.15a|10.00a|f2.39p
54.4 Cheddar|f4.01p|f11.22a|f9.52a|f2.32p
58.4 +Belton|4.10p|11.30a|9.45a|2.25p
66.3 Honea Path|4.23p|11.43a|9.28a|2.10p
71.8 +Donalds|f4.33p|f11.53a|f9.18a|f2.00p
74.7 +Shoals Junction|f4.38p|f11.59a|f9.13a|f1.55p
80.6 +Hodges|f4.47p|f12.09p|f9.04a|f1.45p
89.4 +Greenwood|5.00p|12.30p|8.50a|1.30p'''
def write(fn, text, nums, st, days, road, head):
    rows = [l.split('|') for l in text.split('\n')]; mi = [float(r[0].split(' ', 1)[0]) for r in rows]; nm = [r[0].split(' ', 1)[1] for r in rows]; out = [[] for _ in rows]
    for c, (n, up) in enumerate(nums, 1):
        idx = [i for i, r in enumerate(rows) if r[c]]; known = [i for i in idx if r_ok(rows[i][c])]
        def first(i, up=up, c=c): a = rows[i][c].lstrip('f').split('/'); return m(a[0]), m(a[-1])       # arrive, leave (in the order the train runs: earlier, later)
        for i in range(len(rows)):
            v = rows[i][c]
            if not v: out[i].append(''); continue
            if v == '-':
                a = max(k for k in known if k < i); b = min(k for k in known if k > i); ta = first(a)[0 if up else 1]; tb = first(b)[1 if up else 0]
                out[i].append('~f' + s(ta + (tb - ta) * (mi[i] - mi[a]) / (mi[b] - mi[a]))); continue
            start, end = (idx[-1], idx[0]) if up else (idx[0], idx[-1])
            out[i].append(f"ar {v.split('/')[0]} / lv {v.split('/')[1]}" if '/' in v else 'lv ' + v if i == start else 'ar ' + v if i == end else v)
    with open(os.path.join(H, fn), 'w') as f:
        f.write(head)
        for n, up in nums: f.write(f'#train col=No{n} num={n} dir={"up" if up else "down"} days="{days}" kind=passenger note="{road} No. {n}, {"daily except Sunday" if "ex" in days else "daily"} (Official Guide, May 1948; Eastern time)."\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(f'No{n}' for n, _ in nums) + '\n')
        for x, y, o in zip(mi, nm, out): f.write(f'{x:g},"{y.lstrip("+")}, {st[0]}",{int(y[0] == "+")},{st[1]},E,' + ','.join(o) + '\n')
def r_ok(v): return v and v != '-'
if __name__ == '__main__':
    write('ebt_t001.csv', EBT, [(4, 0), (2, 0), (8, 0), (1, 1), (3, 1), (7, 1)], ('Pa.', 'PA'), 'ex Sun', 'East Broad Top', """# East Broad Top Railroad & Coal Co., Mount Union - Orbisonia - Robertsdale - Alvan (Official Guide, May 1948, table dated April 26, 1948; Brendan's image, 26 Dec 2026). Eastern Standard time. dagger daily except Sunday, f stops on
# signal. "- -" (no time printed): estimated by the miles. No. 7 is headed A M at Alvan, a misprint: the times are in heavy type and it reaches Orbisonia at 3.15 p.m. Narrow gauge (3 ft.).
""")
    write('pn_t001.csv', NC, [(9, 0), (7, 0), (5, 0), (3, 0), (2, 1), (4, 1), (6, 1), (8, 1)], ('N.C.', 'NC'), 'daily', 'Piedmont & Northern', """# Piedmont & Northern Railway, Charlotte - Gastonia (Official Guide, May 1948, table dated June 1, 1947; Brendan's image, 26 Dec 2026). Eastern time. An electric interurban. All daily, f stops on signal; "f -" (no time printed):
# estimated by the miles. The Belmont Branch is freight only.
""")
    write('pn_t002.csv', SC, [(5, 0), (3, 0), (4, 1), (6, 1)], ('S.C.', 'SC'), 'daily', 'Piedmont & Northern', """# Piedmont & Northern Railway, Spartanburg - Greenville - Greenwood (Official Guide, May 1948, table dated June 1, 1947; Brendan's image, 26 Dec 2026). Eastern time. All daily, f stops on signal. Belton - Anderson is freight only.
""")
    if len(sys.argv) == 4:
        def pieces(fn):
            r = []
            for e in ET.parse(fn).getroot().iter():
                if e.tag.endswith('}Placemark'):
                    ns = e.tag.split('}')[0] + '}'
                    for q in e.iter(ns + 'coordinates'): r.append(((e.findtext(ns + 'name') or '').strip(), [[round(float(x), 6) for x in p.split(',')[:2]] for p in q.text.split()]))
            return r
        def save(k, P): json.dump({'type': 'FeatureCollection', 'features': [{'type': 'Feature', 'properties': {'name': n}, 'geometry': {'type': 'LineString', 'coordinates': c}} for n, c in P]}, open(os.path.join(B, 'traces', 'shortlines', k + '.geojson'), 'w'))
        E = dict(pieces(sys.argv[1])); save('ebt', [(n, E[n]) for n in ('EBT Mt Union to Orbisonia', 'EBT Main - Orbisonia to Robertsdale', 'Robertsdale to Wood and Alvan')])
        N = [(n, c) for n, c in pieces(sys.argv[2]) if 'Belmont Jct' not in n]; S = dict(pieces(sys.argv[3])); save('pn', N + [(n, S[n]) for n in ('High Point SC to Spartanburg SC', 'Greenwood SC to High Point SC')])
