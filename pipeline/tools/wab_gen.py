"""Wabash Railroad, Official Guide, May 1948 (tables dated April 25, 1948; Brendan's images, 22 Dec 2026; private repo scans/og1948_wab/), transcribed here (Claude) and written as ab_table CSVs. Central standard time; light a.m., bold p.m.
Every lettered sign on page 249 (a b f h i j n r t u y z and the square, sharp, natural) is a stop on signal: entered [f]. q Tuesday, Thursday, Saturday; the check mark Monday, Wednesday, Friday.
FREIGHT: the columns headed "Fht." (Nos. 70, 71, 74, 75, 76, 99) are transcribed but written only when Brendan has ruled on them. Printed 'Roddick' is Reddick. Table 11, p. 249: Nos. 1, 2, 3, 4 go on to and from Detroit by Table 12."""
import os, re
H = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); FREIGHT = False
S = """0 St. Louis|5.6 Delmar Boulevard|8.3 Granite City|11.3 Nameoki|13.8 Mitchell|21.8 Edwardsville|32.6 Worden|38.5 Staunton|44.2 Mt. Olive|52.3 Litchfield|63.3 Raymond|66.6 Harvel|72.6 Morrisonville|76.4 Palmer|84.8 Taylorville|93.5 Stonington|99.0 Blue Mound|104.9 Boody|113.2 Decatur|
114.3 East Decatur|121.0 Oakley|125.1 Cerro Gordo|133.4 Bement|140.7 Monticello|146.4 Lodge|149.6 Galesville|154.5 Mansfield|158.4 Blue Ridge|160.6 Osman|162.3 Lotus|165.5 Foosland|173.6 Gibson City|181.7 Sibley|186.3 Strawn|193.3 Forrest|198.3 Wing|203.3 Saunemin|209.1 Emington|213.5 Campus|
219.7 Reddick|225.9 Essex|231.5 Custer Park|232.8 Ritchie|238.7 Symerton|246.1 Manhattan|251.1 Brisbane|252.1 Steele|255.6 Marley|262.5 Orland Park|264.5 Southmoor|265.8 Palos Park|267.9 Worth|269.3 Chicago Ridge|270.9 Oak Lawn|273.5 Ashburn|274.9 Landers|275.6 Western Avenue|276.6 Ashland Avenue|
277.1 Racine Avenue|277.6 Halsted Street|279.1 Englewood (63d St.)|281.1 Forty-seventh Street|285.7 Chicago"""
S = [(float(x.split(' ', 1)[0]), x.split(' ', 1)[1]) for x in S.replace('\n', '').split('|')]; N = [n for _, n in S]
MAJOR = {'St. Louis', 'Granite City', 'Litchfield', 'Taylorville', 'Decatur', 'Bement', 'Monticello', 'Gibson City', 'Forrest', 'Englewood (63d St.)', 'Chicago'}
# number, direction, days, name, first station, cells in the train's order ('x/y' arrive / leave, 'f' on signal, '-' passes); a time takes the half of the day by running on from the first
T = [(12, 'down', 'ex Sun', '', 'Decatur', '12.45a - - f12.59 1.10 1.25 f1.33 f1.38 1.48 f1.54 f1.57 f2.00 f2.06 2.24 f2.36 f2.44 2.56/3.06 f3.17 f3.28 f3.39 f3.49 f4.00 f4.11 f4.22 f4.26 f4.37 4.59 f5.09 f5.11 f5.19 5.55 - 6.01 6.05 6.08 6.16 6.22 6.25 6.27 6.30 6.32 6.35 6.39 6.44 6.57'),
     (18, 'down', 'daily', '', 'St. Louis', '11.30p 11.46 f12.14 - - f12.32 - - - 1.15 - - - - 1.59 - - - 2.35/2.45 - - - - f3.22 - - - - - - - f4.05 - - 4.32/4.36 - - - - - - - - - - - - - f6.18 - - - - - - - - - - - 6.54 f6.59 7.10'),
     (2, 'down', 'daily', '', 'St. Louis', '6.15p 6.30 f6.56 - - 7.14 - - - 7.53 - - - - 8.30 - - - 9.05'),
     (24, 'down', 'daily', 'Blue Bird', 'St. Louis', '4.45p 4.58 f5.22 - - - - - - f6.04 - - - - f6.33 - - - 7.02/7.05' + ' -' * 41 + ' 9.55 - 10.10'),
     (10, 'down', 'daily', 'Banner Blue', 'St. Louis', '12.00p 12.13 f12.37 - - f12.50 - - - f1.19 - - - - f1.49 - - - 2.17/2.22 - - - - f2.53' + ' -' * 10 + ' 3.50' + ' -' * 25 + ' 5.25 - 5.40'),
     (4, 'down', 'daily', '', 'St. Louis', '9.15a 9.29 f9.54 - - 10.10 - f10.27 - 10.44 - - - - 11.19 - - - 11.52'),
     (11, 'up', 'daily', 'Banner Blue', 'Chicago', '11.15a - 11.29' + ' -' * 25 + ' 12.57' + ' -' * 10 + ' f1.49 - - - - 2.22/2.27 - - - f2.55 - - - - f3.25 - - - f3.56 - - f4.10 4.37 4.55'),
     (21, 'up', 'daily', 'Blue Bird', 'Chicago', '4.35p - f4.49' + ' -' * 41 + ' 7.34/7.37 - - - f8.05 - - - - f8.34 - - - - - - f9.16 9.42 10.00'),
     (13, 'up', 'ex Sun', '', 'Chicago', '4.40p 4.49 4.54 4.57 4.59 5.03 5.06 5.08 5.12 5.16 5.19 5.22 5.26 - 5.32 f5.41 - f5.46 f5.52 f6.00 f6.06 f6.08 f6.14 f6.20 f6.26 f6.30 f6.36 f6.41 6.46/6.49 f7.00 f7.07 7.18 f7.38 f7.42 f7.53 f7.56 f8.00 f8.05 f8.09 8.17 8.27 f8.36 - - 8.50'),
     (17, 'up', 'daily', '', 'Chicago', '11.15p - 11.29' + ' -' * 25 + ' 1.15/1.22 - - 1.49 - - - - - - - 2.44 - - - - 3.35/3.45 - - - 4.25 - - - - 5.11 f5.22 f5.33 - 6.02 - - f6.23 6.51 7.15'),
     (3, 'up', 'daily', '', 'Decatur', '5.05a - - - f5.42 - - - - 6.27 f6.38 f6.45 - f7.05 - - f7.23 7.51 8.15'),
     (1, 'up', 'daily', '', 'Decatur', '3.57p - - - 4.33 - - - - 5.12 f5.22 f5.29 - f5.51 - - f6.08 6.34 7.00')]
F = [('70', 'down', 'Mon,Wed,Fri', 'East Decatur', '7.20a 7.40 7.48 8.10'), ('76', 'down', 'Tue,Thu,Sat', 'Mt. Olive', '8.10a 9.00 9.45 10.00 10.20 10.30 12.15 12.50 1.15 1.30 2.00'),
     ('74', 'down', 'Mon,Wed,Fri', 'Bement', '7.50a 8.20 8.35 8.50 9.05 9.20 9.30 9.40 9.55 10.35 11.05 11.20 11.50'),
     ('74', 'down', 'Tue,Thu,Sat', 'Forrest', '6.00a 6.30 6.45 6.59 7.15 7.30 7.45 f7.59 8.05 8.25 8.45 9.05 - f9.25 9.55 - 10.05 10.15 10.30 f10.40 10.50 11.15'),
     ('99', 'up', 'ex Sun', 'Decatur', '6.00a 6.16 6.26 6.36 6.52 7.08 7.18 7.30 7.40 8.10 8.30 8.42 8.52 10.35 f10.50 f10.58 11.05'),
     ('75', 'up', 'Mon,Wed,Fri', 'Landers', '8.00a 8.05 8.15 8.20 8.25 8.30 - 8.38 f8.50 - 9.20 9.45 10.08 10.27 f10.35 10.50 11.05 11.25 11.35 11.45 11.55 12.30'),
     ('75', 'up', 'Tue,Thu,Sat', 'Forrest', '7.30a 7.55 8.31 9.20 9.40 9.46 9.50 9.56 10.30 10.40 10.50 11.05 11.45'), ('71', 'up', 'Tue,Thu,Sat', 'Bement', '10.15a 11.20 11.40 12.20')]
def m(x): k = re.match(r'(\d+)\.(\d\d)([ap]?)$', x); return (int(k[1]) % 12) * 60 + int(k[2]) + (720 if k[3] == 'p' else 0), k[3]
def tx(t): t %= 1440; return f"{(t // 60 - 1) % 12 + 1}.{t % 60:02d}{'p' if t >= 720 else 'a'}"
def cells(d, first, s):
    R = N if d == 'down' else N[::-1]; i = R.index(first); out, last = {}, None
    v = s.split(); assert i + len(v) <= len(R), (first, len(v))
    for n, c in zip(R[i:], v):
        if c == '-': out[n] = '-'; continue
        fl = c[0] == 'f'; q = []
        for x in c.lstrip('f').split('/'):
            t, half = m(x)
            if last is not None:
                while t < last: t += 720
                assert t - last < 480, (first, n, c)
            last = t; q.append(tx(t))
        out[n] = (f'ar {q[0]} / lv {q[1]}' if len(q) == 2 else q[0]) + ('[f]' if fl else '')
    return out, R[i + len(v) - 1]
if __name__ == '__main__':
    C = []
    for num, d, days, name, first, s in T: o, end = cells(d, first, s); C.append((str(num), num, d, days, name, 'passenger', o)); print(num, first, '-', end)
    for k, (num, d, days, first, s) in enumerate(F): o, end = cells(d, first, s); print('Fht', num, first, '-', end); C += [(f'M{num}_{k}', num, d, days, '', 'mixed', o)] if FREIGHT else []
    L = ['# Wabash, Official Guide, May 1948, Table 11 (April 25, 1948), page 249. Written by tools/wab_gen.py (notes and signs there).']
    L += [f'#train col={c} num={n} dir={d} days="{y}" kind={k}' + (f' name="{a}"' if a else '') for c, n, d, y, a, k, _ in C]
    L.append('mile,station,principal,prov,tz,' + ','.join(c[0] for c in C))
    for mi, n in S: L.append(f'{mi:g},"{n}, {"Mo." if n in ("St. Louis", "Delmar Boulevard") else "Ill."}",{int(n in MAJOR)},{"MO" if n in ("St. Louis", "Delmar Boulevard") else "IL"},C,' + ','.join(c[6].get(n, '') for c in C))
    open(os.path.join(H, 'timetables_wab', 'wab_t011.csv'), 'w').write('\n'.join(L) + '\n')
