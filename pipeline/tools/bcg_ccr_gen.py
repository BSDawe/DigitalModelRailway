"""Two West Virginia short lines (Brendan, 24 Dec 2026; Official Guide, May 1948; private repo scans/og1948_co/, traces/shortlines/): the Buffalo Creek & Gauley (Dundon - Widen; only the end times printed) and the Campbell's Creek Railroad (Reed - Putney, with the
branch up Point Lick to Rensford, which has no trace: a straight dashed line to Claude's approximate point for Rensford). Writes timetables_shortlines/bcg_t001.csv, ccr_t00*.csv and traces/shortlines/bcg.geojson, ccr.geojson. Run: python3 -I tools/bcg_ccr_gen.py"""
import json, os, re, zipfile
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); T = os.path.join(H, 'timetables_shortlines'); G = os.path.join(H, 'traces', 'shortlines')
def kmz(fn):
    t = zipfile.ZipFile(os.path.join(G, fn)); t = t.read(next(n for n in t.namelist() if n.endswith('.kml'))).decode()
    return [[[round(float(a), 6) for a in x.split(',')[:2]] for x in c.split()] for c in re.findall(r'<LineString>.*?<coordinates>(.*?)</coordinates>', t, re.S)]
ft = lambda n, c, own: dict(type='Feature', properties=dict(name=n, own=own), geometry=dict(type='LineString', coordinates=c))
def out(k, F): json.dump(dict(type='FeatureCollection', source='Mississippi Rails (Tony Howe and David Price)', features=F), open(os.path.join(G, k + '.geojson'), 'w'))
a, b, c = kmz('Buffalo_Creek__Gauley_RR.kmz'); out('bcg', [ft('Dundon - Widen', a + b[1:] + c[1:], 'bcg')])
m = kmz('Campbells_Creek_RR.kmz')[0][::-1]; J = [-81.509414, 38.322166]; i = min(range(len(m)), key=lambda i: (m[i][0] - J[0]) ** 2 + (m[i][1] - J[1]) ** 2)
out('ccr', [ft('Reed - Point Lick Junction', m[:i + 1], 'ccr'), ft('Point Lick Junction - Putney', m[i:], 'ccr'), ft('Point Lick branch to Rensford (approximate)', [m[i], [-81.4692, 38.3025]], 'est:ccr')])
def table(fn, head, cols, rows):
    with open(os.path.join(T, fn), 'w') as f:
        f.write(head)
        for c, num, d, days, note in cols: f.write(f'#train col={c} num={num} dir={d} days="{days}" kind=passenger note="{note}"\n')
        f.write('mile,station,principal,prov,tz,' + ','.join(c[0] for c in cols) + '\n')
        for m, s, p, *x in rows: f.write(f'{m},"{s}, W. Va.",{p},WV,E,' + ','.join(x) + '\n')
n = 'Buffalo Creek & Gauley (Official Guide, May 1948): only the times at Dundon and Widen are printed; Eastern time.'
table('bcg_t001.csv', '# Buffalo Creek & Gauley Railroad, Dundon - Widen, 18 miles (Official Guide, May 1948, note dated March, 1948). Eastern time; all daily, except Sunday. The 11.30 p.m. from Dundon reaches Widen at 1.30 a.m.\n',
      [('u1030a', 'Train', 'up', 'ex Sun', n), ('u1215p', 'Train', 'up', 'ex Sun', n), ('u730p', 'Train', 'up', 'ex Sun', n), ('d1000a', 'Train', 'down', 'ex Sun', n), ('d400p', 'Train', 'down', 'ex Sun', n), ('d1130p', 'Train', 'down', 'ex Sun', n)],
      [(0, 'Dundon', 1, 'ar 12.30p', 'ar 1.45p', 'ar 9.45p', 'lv 10.00a', 'lv 4.00p', 'lv 11.30p'), (18, 'Widen', 1, 'lv 10.30a', 'lv 12.15p', 'lv 7.30p', 'ar 11.45a', 'ar 6.00p', 'ar 1.30a')])
h = "# Campbell's Creek Railroad (Official Guide, May 1948, table dated November, 1947). Eastern time; all daily, except Sunday. Nos. 6, 2 and 1 run up the Point Lick branch to Rensford and back on their way: laid here in two pieces, joined at Rensford.\n"
q = lambda k: f"Campbell's Creek Railroad No. {k} (Official Guide, May 1948; Eastern time)."
E = 'ex Sun'
table('ccr_t001.csv', h, [('c5', 5, 'up', E, q(5))], [(0, 'Reed', 1, 'ar 5.00p'), (1.2, 'Spring Fork', 0, '4.56p'), (2.2, 'Coal Fork', 0, '4.53p'), (3, 'Point Lick Junction', 0, '4.50p'), (4, 'Tad', 0, '4.47p'), (7, 'Cinco', 0, '4.37p'), (9.2, 'Eight Mile', 0, '4.33p'), (13.5, 'Mill Hollow', 0, '4.23p'), (14, 'Putney', 1, 'lv 4.20p')])
table('ccr_t002.csv', h, [('c6', 6, 'down', E, q(6)), ('c2', 2, 'down', E, q(2)), ('c1', 1, 'up', E, q(1))],
      [(0, 'Reed', 1, 'lv 3.00p', 'lv 5.50a', 'ar 8.20a'), (1.2, 'Spring Fork', 0, '3.05p', '5.55a', '8.17a'), (2.2, 'Coal Fork', 0, '3.10p', '6.00a', '8.13a'), (3, 'Point Lick Junction', 0, '3.14p', '6.04a', '8.09a'), (4.5, 'Midway', 0, '3.19p', '6.09a', '8.05a'), (5.5, 'Rensford', 1, 'ar 3.22p', 'ar 6.12a', 'lv 8.02a')])
table('ccr_t003.csv', h, [('c6', 6, 'down', E, q(6)), ('c2', 2, 'down', E, q(2)), ('c1', 1, 'up', E, q(1))],
      [(0, 'Rensford', 1, 'lv 3.23p', 'lv 6.13a', 'ar 8.01a'), (1, 'Midway', 0, '3.27p', '6.17a', '7.56a'), (2.5, 'Point Lick Junction', 0, '3.34p', '6.24a', '7.51a'), (3.5, 'Tad', 0, '3.37p', '6.27a', '7.46a'), (6.5, 'Cinco', 0, '3.47p', '6.37a', '7.36a'), (8.7, 'Eight Mile', 0, '3.54p', '6.44a', '7.30a'), (13, 'Mill Hollow', 0, '4.06p', '6.56a', '7.18a'), (13.5, 'Putney', 1, 'ar 4.10p', 'ar 7.00a', 'lv 7.15a')])
