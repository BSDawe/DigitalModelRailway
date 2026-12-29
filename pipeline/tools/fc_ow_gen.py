"""The Frankfort & Cincinnati and the Oneida & Western (Official Guide, May 1948, page 555; Brendan's images, 29 Dec 2026): writes timetables_shortlines/{fcin,onw}_t001.csv and, given the unpacked files, the traces (Mississippi Rails).
  python3 -I tools/fc_ow_gen.py [fc/doc.kml ow/doc.kml]"""
import json, os, re, sys
B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def table(fn, head, road, S, T):
    """T: (number, kind, 'down'|'up', first half, times in the order of running; '.' for a stop without a time)"""
    o = ['# ' + head]
    for n, k, d, ap, t in T: o.append(f'#train col=No{n} num={n} dir={d} days="ex Sun" kind={k} note="{road} {"motor car" if k == "motor" else "mixed train"} No. {n}, daily except Sunday (Official Guide, May 1948; Central time)."')
    o.append('mile,station,principal,prov,tz,' + ','.join(f'No{x[0]}' for x in T)); cols = []
    for n, k, d, ap, t in T:
        t = t.split(); assert len(t) == len(S), (n, len(t), len(S)); r = []; last = -1
        for i, x in enumerate(t):
            f = 'f' if x[0] == 'f' else ''; h, m = map(int, x.strip('f').split('.')); v = h % 12 * 60 + m
            if v < last % 720 and last >= 0: ap = 'p' if ap == 'a' else 'a'
            last = v; r.append(('lv ' if not i else 'ar ' if i == len(t) - 1 else '') + f + x.strip('f') + ap)
        cols.append(r if d == 'down' else r[::-1])
    for i, (m, s, p) in enumerate(S): o.append(f'{m},"{s}",{p},{"KY" if s.endswith("Ky.") else "TN"},C,' + ','.join(c[i] for c in cols))
    open(os.path.join(B, 'timetables_shortlines', fn), 'w').write('\n'.join(o) + '\n')
table('fcin_t001.csv', "Frankfort & Cincinnati Railway, Frankfort - Georgetown - Paris (Official Guide, May 1948, page 555, table dated March, 1948; Brendan's image, 29 Dec 2026). Central time. Motor cars, daily except Sunday (dagger). C. S. Depot, printed at 23 miles as Georgetown, is the Southern's (Cincinnati Southern) station: 23.6 by the track.",
      'Frankfort & Cincinnati', [(0, 'Frankfort, Ky.', 1), (5, 'Elsinore, Ky.', 0), (9, 'Switzer, Ky.', 0), (14, 'Stamping Ground, Ky.', 0), (23, 'Georgetown (F&C), Ky.', 1), (23.6, 'Georgetown (Southern), Ky.', 0), (29, 'Newtown, Ky.', 0), (33, 'Centerville, Ky.', 0), (35, 'Elizabeth, Ky.', 0), (41, 'Paris, Ky.', 1)],
      [(4, 'motor', 'down', 'p', '3.45 3.57 4.05 4.15 4.35 4.38 f4.48 4.55 f4.58 5.12'), (2, 'motor', 'down', 'a', '6.45 6.57 7.05 7.15 7.35 7.38 f7.48 7.55 f7.58 8.12'), (1, 'motor', 'up', 'a', '9.10 f9.24 9.27 f9.34 9.44 10.03 10.21 10.30 10.38 10.50'), (3, 'motor', 'up', 'p', '5.20 f5.34 5.37 f5.44 5.54 5.57 6.15 6.24 6.32 6.45')])
table('onw_t001.csv', "Oneida & Western Railroad, Oneida - Jamestown (Official Guide, May 1948, page 555, table dated March, 1948; Brendan's image, 29 Dec 2026). Central time. Daily except Sunday (dagger). Nos. 5 and 6 motor cars, 3 and 4 mixed.",
      'Oneida & Western', [(0, 'Oneida, Tenn.', 1), (2, 'Verdun, Tenn.', 0), (6, 'Toomey, Tenn.', 0), (15, 'Gernt, Tenn.', 0), (17, 'Zenith, Tenn.', 0), (20, 'Brier Point, Tenn.', 0), (26, 'Stockton, Tenn.', 0), (30, 'East Jamestown, Tenn.', 0), (38, 'Jamestown, Tenn.', 1)],
      [(3, 'mixed', 'down', 'a', '7.00 7.30 7.45 8.20 8.25 8.35 9.00 9.20 10.00'), (5, 'motor', 'down', 'a', '8.00 8.08 8.20 8.52 8.55 9.04 9.20 9.35 10.00'), (6, 'motor', 'up', 'a', '10.30 10.55 11.10 11.26 11.34 11.40 12.10 12.25 12.35'), (4, 'mixed', 'up', 'a', '11.00 11.25 11.50 12.15 12.25 12.35 1.20 2.00 2.20')])
if len(sys.argv) > 2:
    for k, a in zip(('fcin', 'onw'), sys.argv[1:]):
        F = []
        for m in re.findall(r'<Placemark.*?</Placemark>', open(a, encoding='utf8').read(), re.S):
            n = re.search('<name>([^<]*)', m)[1]
            for c in re.findall(r'<coordinates>([^<]*)', m):
                c = [[round(float(v), 6) for v in x.split(',')[:2]] for x in c.split()]
                if len(c) > 1: F.append(dict(type='Feature', properties=dict(name=n), geometry=dict(type='LineString', coordinates=c)))
        json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(B, 'traces', 'shortlines', k + '.geojson'), 'w')); print(k, len(F), 'pieces')
