"""Delaware, Lackawanna & Western Railroad, Official Guide, May 1948, pages 146 - 151 (tables dated April 25, 1948; Brendan's images, 22 Dec 2026; private repo scans/og1948_dlw/): the main line and its
branches (Tables 1, 8, 9, 10, 11), transcribed here (Claude) and written as ab_table CSVs in timetables_dlw/. The suburban tables (3, 4, 6, 16, 17) are in tools/dlw_sub_gen.py.
Eastern STANDARD time as printed. Light type a.m., bold p.m. Holidays are named (July 5 among them): Monday runs what the signs give for Sundays and holidays.
Table 1 has two ways Hoboken - Dover (by Morristown, by Boonton) and two Dover - Stroudsburg (the cut-off by Blairstown, the old road by Washington): one file for each way a train runs. A train whose
Morristown and Boonton rows are both blank or dashed runs by the rows that are dashed ("- -" = passes without stopping).
Left out: the columns of trains that only connect at Dover (they are in the suburban tables); Ithaca (Table 12: by bus); the Hudson Tubes; other railways' connections. No. 1301 / 1306, the Interstate Express, print
no Scranton time: ~ = estimated from Nos. 15 and 10. Nos. 585 / 586 are the Pennsylvania's Philadelphia trains, here only over the Lackawanna (Delaware - Stroudsburg).
Signs that change with the day are split into columns: No. 5 (h July 5 only; d Sunday and holidays; n Friday, Sunday and holidays), No. 7 (z Friday and Saturday), No. 8 (Cresco Sunday and Monday mornings, 4.01 a.m.),
No. 1906 (Jamesville Sunday only). Other letters (on notice, or for certain passengers only) are kept as stops. Table 1, No. 15, B. & O. Junction: 10.59 is printed after 10.35 and before 10.55: read 10.50."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(HERE, 'timetables_dlw')
SRC = 'Delaware, Lackawanna & Western, Official Guide, May 1948 (tables dated April 25, 1948).'
ALL, XS, SU, XH = 'daily', 'ex Sun', 'Sun', 'Tue,Wed,Thu,Fri,Sat'
# station: printed miles, bold
MORRIS = [('Hoboken', 1.0, 1), ('Newark', 8.8, 1), ('Brick Church', 11.6, 0), ('Summit', 21.1, 1), ('Morristown', 30.8, 1), ('Dover', 39.1, 1)]
BOONTON = [('Hoboken', 1.0, 1), ('Kingsland', 8.5, 0), ('Passaic', 11.6, 1), ('Paterson', 16.1, 1), ('Boonton', 30.2, 0), ('Rockaway', 36.6, 1), ('Dover', 39.1, 1)]
CUT = [('Greendell', 58.6, 0), ('Johnsonburg', 61.7, 0), ('Blairstown', 65.8, 0), ('Delaware Water Gap', 78.2, 1)]
OLD = [('Netcong', 49.0, 1), ('Hackettstown', 57.8, 0), ('Washington', 67.6, 1), ('Oxford Furnace', 72.0, 0), ('Delaware', 80.2, 0), ('Portland', 83.6, 1), ('Delaware Water Gap', 89.0, 1)]
WEST = [('East Stroudsburg', 82.6, 1), ('Henryville', 90.2, 0), ('Cresco', 95.6, 0), ('Mount Pocono', 101.3, 0), ('Pocono Summit', 103.6, 0), ('Tobyhanna', 108.6, 0), ('Gouldsboro', 113.9, 0), ('Moscow', 121.5, 0),
        ('Scranton', 134.1, 1), ("Clark's Summit", 141.5, 0), ('Dalton', 145.0, 0), ('Nicholson', 153.1, 0), ('Foster', 158.6, 0), ('Kingsley', 162.9, 0), ('Alford', 166.4, 1), ('New Milford', 172.6, 0),
        ('Hallstead', 178.5, 0), ('Binghamton', 192.7, 1), ('Johnson City', 195.4, 0), ('Vestal (Endicott)', 200.7, 0), ('Apalachin', 206.6, 0), ('Owego', 213.4, 1), ('Nichols', 221.7, 0), ('Waverly', 232.0, 0),
        ('Elmira', 249.7, 1), ('Corning', 267.7, 1), ('Campbell', 276.7, 0), ('Savona', 281.2, 1), ('Bath', 286.6, 1), ('Avoca', 294.2, 1), ('Cohocton', 302.0, 0), ('Atlanta', 306.4, 0), ('Wayland', 312.3, 1),
        ('Dansville', 319.5, 1), ('Groveland', 326.8, 0), ('Mount Morris', 333.7, 1), ('Leicester', 336.8, 0), ('Greigsville', 340.3, 0), ('B. & O. Junction', 351.1, 1), ('East Bethany', 355.0, 0), ('Lancaster', 384.2, 0),
        ('East Buffalo', 390.7, 0), ('Buffalo', 396.2, 1)]
OLDW = [(n, round(m + 10.8, 1), b) for n, m, b in WEST]           # by the old road (10.8 miles longer: Claude, from the trace)
# train: number, days, name, note, {station: time}; two times a / b = arrives / leaves
def T(num, days, name, note, s, kind='passenger', col=None):
    d = {}
    for p in s.split(';'):
        k, v = p.rsplit('=', 1); d[k.strip()] = v.strip()
    return dict(num=num, days=days, name=name, note=note, d=d, kind=kind, col=col or f'No{num}')
D_, BUF = ' Diesel-powered.', ' Connection at Buffalo for Chicago.'
W5 = 'Hoboken=3.40p; Newark=v3.54p; Brick Church=v4.01p; Summit=n4.15p; Dover=v4.43p; Blairstown=t5.11p; {}East Stroudsburg=5.32p; {}Scranton=6.48p/7.00p; New Milford=7.43p; Binghamton=8.05p/8.20p; Vestal (Endicott)=8.32p; Owego=8.58p; Waverly=9.26p; Elmira=10.02p; Corning=10.30p; Bath=10.59p; Dansville=11.34p; Mount Morris=11.55p; Buffalo=1.10a'
P5 = {'h': 'Henryville=h5.42p; ', 'n': 'Cresco=n5.53p; ', 'H': 'Mount Pocono=h6.06p; ', 'N': 'Pocono Summit=n6.10p; ', 'd': 'Tobyhanna=d6.16p; Gouldsboro=d6.22p; Moscow=d6.30p; '}
W7 = 'Hoboken=7.45p; Newark=v7.59p; Brick Church=v8.06p; Summit=v8.20p; Dover=v8.47p; Blairstown=x9.16p; East Stroudsburg=9.41p; {}Scranton=11.00p/11.10p; Binghamton=12.12a/12.21a; Owego=f12.45a; Waverly=1.06a; Elmira=1.29a; Corning=1.48a; Mount Morris=2.51a; Buffalo=4.00a'
C5, C7 = 'The Chicagoan', 'The Westerner'
WM = [T(3, ALL, 'Lackawanna Limited', D_, 'Hoboken=9.30a; Newark=v9.44a; Brick Church=v9.51a; Summit=v10.05a; Dover=v10.32a; Blairstown=f11.01a; East Stroudsburg=11.26a; Cresco=11.49a; Pocono Summit=c12.08p; Scranton=12.47p/12.54p; Binghamton=1.56p/2.05p; Vestal (Endicott)=2.15p; Owego=2.33p; Waverly=2.53p; Elmira=3.16p; Corning=3.37p; Bath=3.58p; Dansville=4.32p; Mount Morris=4.51p; Buffalo=6.00p'),
      T(23, 'Sat', '', 'Saturday only: first trip July 3, last trip September 4.', 'Hoboken=1.20p; Newark=v1.35p; Brick Church=v1.42p; Summit=b1.56p; Morristown=b2.08p; Dover=b2.24p; Johnsonburg=2.52p; Blairstown=2.59p; Delaware Water Gap=3.16p; East Stroudsburg=3.30p; Henryville=f3.43p; Cresco=3.56p; Mount Pocono=4.10p; Pocono Summit=4.16p; Tobyhanna=4.24p; Gouldsboro=4.31p; Moscow=4.45p; Scranton=5.05p'),
      T(11, XH, 'The Scrantonian', 'Daily, except Sunday and holidays.', 'Hoboken=2.35p; Newark=v2.49p; Brick Church=v2.56p; Summit=a3.10p; Dover=v3.37p; Blairstown=4.09p; Delaware Water Gap=4.25p; East Stroudsburg=4.43p; Henryville=f4.55p; Cresco=5.08p; Mount Pocono=5.21p; Pocono Summit=5.28p; Tobyhanna=5.37p; Gouldsboro=5.45p; Moscow=5.57p; Scranton=6.15p'),
      T(5, 'Tue,Wed,Thu,Sat', C5, D_, W5.format('', '')), T(5, 'Fri', C5, D_, W5.format('', P5['n'] + P5['N']), col='No5f'), T(5, SU, C5, D_, W5.format('', P5['n'] + P5['N'] + P5['d']), col='No5s'),
      T(5, 'Mon', C5, D_ + ' July 5: the holiday stops.', W5.format('Delaware Water Gap=h5.24p; ', ''.join(P5[k] for k in 'hnHNd')), col='No5m'),
      T(7, 'Mon,Tue,Wed,Thu,Sun', C7, D_, W7.format('')), T(7, 'Fri,Sat', C7, D_, W7.format('Cresco=z10.03p; Pocono Summit=z10.20p; '), col='No7f')]
WB = [T(15, ALL, 'The Owl', D_, 'Hoboken=12.25a; East Stroudsburg=2.17a; Scranton=3.47a/4.00a; New Milford=4.56a; Hallstead=5.05a; Binghamton=5.25a/6.05a; Johnson City=6.11a; Vestal (Endicott)=6.24a; Apalachin=f6.30a; Owego=6.48a; Nichols=7.02a; Waverly=7.20a; Elmira=7.55a; Corning=8.32a; Campbell=l8.43a; Bath=9.01a; Avoca=9.12a; Cohocton=9.26a; Atlanta=9.34a; Wayland=9.45a; Dansville=9.59a; Mount Morris=10.23a; Greigsville=10.35a; B. & O. Junction=c10.50a; East Bethany=f10.55a; Buffalo=11.50a'),
      T(21, 'Sat,Sun', 'Mountain Special', 'Saturday and Sunday only: first trips July 3 and July 11. Dining car and coaches.', 'Hoboken=9.15a; Blairstown=10.34a; Delaware Water Gap=10.49a; East Stroudsburg=11.00a; Cresco=11.25a; Mount Pocono=11.37a; Pocono Summit=11.42a; Scranton=12.20p'),
      T(9, 'Sat', '', 'Saturday only.', 'Hoboken=9.25p; East Stroudsburg=11.20p; Scranton=12.42a')]
WO = [T(47, ALL, '', 'Mixed train.', 'Dover=6.41a; Hackettstown=f7.22a; Washington=f7.42a; Oxford Furnace=f7.53a; Delaware=f8.11a; Portland=f8.30a; Delaware Water Gap=f8.39a; East Stroudsburg=9.02a; Cresco=f9.29a; Mount Pocono=f9.44a; Pocono Summit=f9.51a; Tobyhanna=f10.00a; Gouldsboro=f10.10a; Moscow=f10.22a; Scranton=10.47a/11.02a; '
        "Clark's Summit=f11.27a; Dalton=f11.34a; Nicholson=f11.52a; Foster=f12.01p; Kingsley=f12.09p; New Milford=f12.32p; Hallstead=f12.42p; Binghamton=1.27p", 'mixed'),
      T(585, SU, '', 'From Philadelphia (Broad Street 8.05 a.m., Trenton 8.46) over the Pennsylvania.', 'Delaware=f10.44a; Portland=10.48a; Delaware Water Gap=10.56a; East Stroudsburg=11.05a')]
WX = [T(1301, ALL, 'Interstate Express', 'Philadelphia (Reading Terminal 10.45 p.m.) - Syracuse and Buffalo cars, by the Reading and the Central of New Jersey (Wilkes-Barre 3.32 a.m.). The Scranton time is estimated.', 'Scranton=~4.17a; Binghamton=5.42a')]
EX = [T(1306, ALL, 'Interstate Express', 'Syracuse - Philadelphia (Reading Terminal 6.45 a.m.) cars, by the Central of New Jersey (Wilkes-Barre 1.54 a.m.) and the Reading. The Scranton time is estimated.', 'Binghamton=11.20p; Scranton=~12.36a')]
E8 = 'Buffalo=10.00p; Mount Morris=f11.03p; Dansville=f11.20p; Bath=11.56p; Corning=12.15a; Elmira=12.38a; Waverly=12.58a; Binghamton=1.38a/1.45a; Scranton=2.52a/3.02a; {}East Stroudsburg=4.20a; Blairstown=4.45a; Dover=a5.19a; Summit=a5.50a; Brick Church=a6.07a; Newark=a6.16a; Hoboken=6.30a'
EM = [T(26, XH, 'Merchants Express', 'Daily, except Sunday and holidays.', 'Scranton=6.15a; Moscow=o6.37a; Gouldsboro=o6.49a; Tobyhanna=6.56a; Pocono Summit=7.05a; Mount Pocono=7.10a; Cresco=7.21a; Henryville=7.29a; East Stroudsburg=7.42a; Blairstown=f8.04a; Johnsonburg=f8.11a; Dover=8.37a; Newark=a9.20a; Hoboken=9.35a'),
      T(2, ALL, 'Pocono Express', D_ + ' Sleeping car from Detroit.', "Buffalo=3.20a; Mount Morris=4.28a; Dansville=4.49a; Bath=5.36a; Corning=6.01a; Elmira=6.30a; Waverly=6.50a; Nichols=7.02a; Owego=7.21a; Apalachin=7.32a; Vestal (Endicott)=7.43a; Binghamton=7.56a/8.06a; Hallstead=8.21a; New Milford=8.32a; Clark's Summit=9.05a; Scranton=9.18a/9.28a; Moscow=9.51a; Gouldsboro=10.05a; Tobyhanna=10.13a; Pocono Summit=10.21a; Mount Pocono=10.27a; Cresco=10.39a; East Stroudsburg=11.05a; Delaware Water Gap=11.12a; Blairstown=11.28a; Dover=a11.58a; Morristown=u12.12p; Summit=u12.25p; Brick Church=a12.38p; Newark=a12.46p; Hoboken=1.00p"),
      T(22, 'Sat,Sun', 'Mountain Special', 'Saturday and Sunday only: first trip July 3, not July 4. Dining car and coaches.', 'Scranton=1.30p; Pocono Summit=2.17p; Mount Pocono=2.23p; Cresco=2.34p; East Stroudsburg=3.04p; Delaware Water Gap=3.12p; Blairstown=3.27p; Dover=a4.00p; Summit=a4.30p; Brick Church=a4.43p; Newark=a4.51p; Hoboken=5.05p'),
      T(6, ALL, 'Lackawanna Limited', D_, 'Buffalo=8.45a; Mount Morris=9.48a; Dansville=10.06a; Bath=10.41a; Corning=11.03a; Elmira=11.27a; Waverly=11.47a; Owego=12.10p; Vestal (Endicott)=12.26p; Binghamton=12.36p/12.48p; Scranton=1.50p/2.00p; Pocono Summit=q2.44p; Cresco=2.56p; East Stroudsburg=3.19p; Blairstown=f3.43p; Dover=a4.14p; Summit=a4.39p; Brick Church=a4.52p; Newark=a5.01p; Hoboken=5.15p'),
      T(24, 'Mon,Sun', 'The Twilight', 'Sundays; Monday July 5 instead of Sunday July 4.', 'Scranton=6.20p; Gouldsboro=6.57p; Tobyhanna=7.05p; Pocono Summit=7.12p; Mount Pocono=7.17p; Cresco=7.27p; Henryville=f7.36p; East Stroudsburg=7.53p; Delaware Water Gap=8.03p; Blairstown=8.20p; Johnsonburg=f8.26p; Dover=a8.56p; Summit=a9.22p; Brick Church=a9.34p; Newark=a9.40p; Hoboken=9.55p'),
      T(8, 'Mon,Tue,Wed,Thu,Fri', 'The New Yorker', D_, E8.format('')), T(8, 'Sat,Sun', 'The New Yorker', D_ + ' Cresco: Sunday and Monday mornings only, on notice.', E8.format('Cresco=f4.01a; '), col='No8s')]
EB = [T(10, ALL, 'New York Mail', D_, 'Buffalo=5.00p; Lancaster=f5.18p; East Bethany=f5.44p; B. & O. Junction=5.50p; Mount Morris=6.15p; Groveland=6.25p; Dansville=6.45p; Wayland=7.02p; Atlanta=7.09p; Cohocton=7.18p; Avoca=7.29p; Bath=7.49p; Corning=8.15p; Elmira=8.55p; Waverly=9.18p; Nichols=9.30p; Owego=9.45p; Vestal (Endicott)=10.08p; Binghamton=10.23p/10.59p; Scranton=12.15a/12.30a; East Stroudsburg=2.25a; Dover=3.25a; Paterson=3.58a; Hoboken=4.30a')]
EO = [T(586, 'Mon,Sun', '', 'Sundays and holidays. To Philadelphia (Trenton 5.50 p.m., Broad Street 6.49) over the Pennsylvania.', 'East Stroudsburg=3.30p; Delaware Water Gap=3.38p; Portland=3.46p; Delaware=f3.50p')]
SYR = [('Binghamton', 192.7, 1), ('Chenango Bridge', 197.8, 0), ('Chenango Forks', 203.7, 0), ('Whitney Point', 213.1, 0), ('Lisle', 215.3, 0), ('Killawog', 218.9, 0), ('Marathon', 221.9, 0), ('Messengerville', 225.8, 0),
       ('Blodgett Mills', 232.1, 0), ('Cortland', 235.7, 1), ('Homer', 238.3, 0), ('Tully', 250.0, 0), ('Apulia', 252.2, 0), ('Jamesville', 265.4, 0), ('Syracuse', 272.1, 1), ('Baldwinsville', 284.1, 0), ('Lamson', 288.7, 0),
       ('South Granby', 291.3, 0), ('Fulton', 296.0, 0), ('Minetto', 302.5, 0), ('Oswego', 307.1, 1)]
BL = 'Buffet-lounge car.'
S6 = 'Oswego=8.55a; Minetto=9.05a; Fulton=9.20a; South Granby=f9.28a; Lamson=9.34a; Baldwinsville=9.42a; Syracuse=10.05a/10.20a; {}Tully=10.59a; Homer=11.14a; Cortland=11.23a; Marathon=11.42a; Whitney Point=11.56a; Binghamton=12.25p'
SW = [T(1903, ALL, '', BL + ' Also stopped to leave passengers at Chenango Forks, Lisle, Killawog, Messengerville, Blodgett Mills and Apulia (no times printed).', 'Binghamton=2.30p; Whitney Point=2.58p; Marathon=3.11p; Cortland=3.35p; Homer=3.40p; Tully=3.56p; Jamesville=e4.17p; Syracuse=4.35p/4.50p; Baldwinsville=5.15p; Lamson=f5.23p; South Granby=f5.28p; Fulton=5.39p; Minetto=5.55p; Oswego=6.10p'),
      T(1915, ALL, '', BL + ' Sleeping car from Philadelphia. Also stopped to leave passengers at Chenango Forks, Lisle, Killawog, Messengerville and Blodgett Mills (no times printed).', 'Binghamton=7.00a; Whitney Point=7.31a; Marathon=7.45a; Cortland=8.10a; Homer=8.16a; Tully=8.32a; Apulia=8.37a; Jamesville=8.58a; Syracuse=9.15a')]
SE = [T(1906, 'Mon,Tue,Wed,Thu,Fri,Sat', '', BL, S6.format('')), T(1906, SU, '', BL, S6.format('Jamesville=f10.34a; '), col='No1906s'),
      T(1910, ALL, '', BL + ' Sleeping car to Philadelphia.', 'Syracuse=8.20p; Jamesville=h8.34p; Apulia=f8.55p; Tully=f8.59p; Homer=f9.15p; Cortland=9.25p; Blodgett Mills=h9.31p; Messengerville=h9.38p; Marathon=9.44p; Killawog=h9.48p; Lisle=h9.52p; Whitney Point=h9.55p; Chenango Forks=h10.06p; Chenango Bridge=h10.13p; Binghamton=10.30p')]
UTI = [('Binghamton', 192.7, 1), ('Chenango Bridge', 197.8, 0), ('Chenango Forks', 203.7, 0), ('Greene', 211.7, 0), ('Brisben', 217.6, 0), ('Coventry', 221.1, 0), ('Oxford', 225.7, 0), ('Norwich', 233.9, 1), ('Galena', 239.6, 0),
       ('Sherburne', 245.0, 0), ('Earlville', 250.1, 1), ('Poolville', 252.6, 0), ('Hubbardsville', 256.8, 0), ('North Brookfield', 260.7, 0), ('Waterville', 266.3, 0), ('Paris', 270.6, 0), ('Richfield Junction', 274.2, 1),
       ('Clayville', 276.5, 0), ('Sauquoit', 278.5, 0), ('Chadwicks', 280.0, 0), ('New Hartford', 283.7, 0), ('Utica', 287.8, 1)]
def L(num, s, rows):                                              # a full column in the order of the rows
    v = s.split(); assert len(v) == len(rows), (num, len(v), len(rows)); return T(num, ALL, '', '', '; '.join(f'{r[0]}={x}' for r, x in zip(rows, v) if x != '-'))
UW = [L(1803, '2.15p f2.24p 2.31p 2.41p - - 3.01p 3.16p f3.24p 3.32p 3.40p 3.46p 3.53p 3.59p 4.07p f4.13p 4.21p f4.26p f4.30p 4.35p 4.43p 5.00p', UTI),
      L(1815, '9.05a 9.15a 9.23a 9.35a f9.44a f9.52a 9.59a 10.17a f10.25a 10.34a 10.44a 10.50a 10.59a 11.06a 11.19a 11.25a 11.33a 11.38a 11.43a 11.47a 11.55a 12.15p', UTI)]
UE = [L(1806, '12.20p 12.07p 12.00p 11.47a - - 11.24a 11.12a f11.02a 10.54a 10.44a 10.39a 10.32a 10.26a 10.15a f10.08a 10.01a f9.54a f9.50a f9.47a 9.40a 9.25a', UTI),
      L(1816, '7.50p 7.35p 7.25p 7.13p - f6.56p 6.49p 6.36p f6.24p 6.15p 6.06p 6.01p 5.54p 5.48p 5.38p f5.30p 5.21p 5.11p 5.06p 5.02p 4.55p 4.40p', UTI)]
BLO = [('Scranton', 134.1, 1), ('Taylor', 137.7, 0), ('Old Forge', 141.0, 0), ('Duryea', 142.0, 0), ('West Pittston', 145.0, 0), ('Wyoming', 147.0, 0), ('Luzerne', 150.6, 0), ('Kingston', 151.7, 1), ('Plymouth', 154.9, 0),
       ('West Nanticoke', 158.4, 0), ('Hunlock Creek', 161.9, 0), ('Shickshinny', 167.5, 1), ('Berwick', 178.4, 1), ('Bloomsburg', 191.0, 1), ('Catawissa', 194.3, 0), ('Danville', 202.7, 1), ('Northumberland', 214.5, 1), ('Sunbury', 216.4, 1)]
BW = [L(1705, '5.40p 5.48p 5.53p f5.55p 6.04p 6.08p 6.14p 6.30p 6.37p 6.44p f6.50p 6.58p 7.35p 8.02p 8.12p 8.26p 8.59p 9.10p', BLO)]
BE = [L(1702, '10.45a 10.30a 10.18a 10.13a 10.02a 9.58a 9.49a 9.45a 9.18a 9.10a f9.03a 8.53a 8.27a 7.54a 7.41a 7.27a 7.05a 6.55a', BLO)]
BW[0]['note'] = 'Sleeping car to Pittsburgh by the Pennsylvania No. 37 (Harrisburg 10.50 p.m.).'; BE[0]['note'] = 'Sleeping car from Pittsburgh by the Pennsylvania No. 16 (Harrisburg 4.05 a.m.).'
def cell(c):
    if c.startswith('~'): return c
    g = c[0] if c[0].isalpha() else ''; c = c[1:] if g else c
    if '/' in c: a, b = c.split('/'); return f'ar {a} / lv {b}'
    return c + (f'[{g}]' if g else '')
NJ = {r[0] for r in MORRIS + BOONTON + CUT[:3] + OLD[:5]}; PA = {'Delaware Water Gap', 'Portland'} | {r[0] for r in WEST[:17]} | {r[0] for r in BLO}
state = lambda n: 'N.J.' if n in NJ else 'Pa.' if n in PA else 'N.Y.'
def write(fn, title, rows, trains, rev=False, src=SRC):
    seen = [r for r in rows if any(r[0] in t['d'] for t in trains)]; i0, i1 = rows.index(seen[0]), rows.index(seen[-1]); R = rows[i0:i1 + 1]
    for t in trains: assert not set(t['d']) - {r[0] for r in R}, (t['num'], set(t['d']) - {r[0] for r in R})
    if rev: top = R[-1][1] + R[0][1]; R = [(n, round(top - m, 1), b) for n, m, b in R[::-1]]
    O = [f'# {src} Written by tools/{os.path.basename(__file__) if fn.startswith("dlw_t0") else "dlw_sub_gen.py"} (notes and signs there).', '# ' + title]
    for t in trains: O.append(f'#train col={t["col"]} num={t["num"]} dir=down days="{t["days"]}" kind={t["kind"]}' + (f' name="{t["name"]}"' if t['name'] else '') + (f' note="{t["note"].strip()}"' if t['note'] else ''))
    O.append('mile,station,principal,prov,tz,' + ','.join(t['col'] for t in trains))
    for n, m, b in R: O.append(','.join([str(m), f'"{n}, {state(n)}"', str(b), 'NY', 'E'] + [cell(t['d'][n]) if n in t['d'] else ('-' if on(t, n, R) else '') for t in trains]))
    open(os.path.join(OUT, fn), 'w').write('\n'.join(O) + '\n')
def on(t, n, R):
    k = [i for i, r in enumerate(R) if r[0] in t['d']]; i = next(i for i, r in enumerate(R) if r[0] == n); return k[0] < i < k[-1]
if __name__ == '__main__':
    write('dlw_t001wm.csv', 'Table 1 westward, by Morristown and the cut-off', MORRIS + CUT + WEST, WM); write('dlw_t001wb.csv', 'Table 1 westward, by Boonton and the cut-off', BOONTON + CUT + WEST, WB)
    write('dlw_t001wo.csv', 'Table 1 westward, the old road by Washington', [MORRIS[-1]] + OLD + OLDW, WO); write('dlw_t001wx.csv', 'Tables 1 and 9, Interstate Express westward', WEST, WX)
    write('dlw_t001em.csv', 'Table 1 eastward, by the cut-off and Morristown', MORRIS + CUT + WEST, EM, True); write('dlw_t001eb.csv', 'Table 1 eastward, by the cut-off and Boonton', BOONTON + CUT + WEST, EB, True)
    write('dlw_t001eo.csv', 'Table 1 eastward, the old road', OLD + OLDW, EO, True); write('dlw_t001ex.csv', 'Tables 1 and 9, Interstate Express eastward', WEST, EX, True)
    write('dlw_t008w.csv', 'Table 8, Binghamton - Syracuse - Oswego', SYR, SW); write('dlw_t008e.csv', 'Table 8, Oswego - Syracuse - Binghamton', SYR, SE, True)
    write('dlw_t010w.csv', 'Table 10, Binghamton - Utica', UTI, UW); write('dlw_t010e.csv', 'Table 10, Utica - Binghamton', UTI, UE, True)
    write('dlw_t011w.csv', 'Table 11, Scranton - Northumberland - Sunbury', BLO, BW); write('dlw_t011e.csv', 'Table 11, Sunbury - Northumberland - Scranton', BLO, BE, True)
