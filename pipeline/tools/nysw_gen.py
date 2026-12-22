"""New York, Susquehanna & Western Railroad, Official Guide (tables dated April 25, 1948; Brendan's images, 21 Dec 2026; private repo scans/og1948_nysw/): transcribed here
(Claude) and written as ab_table CSVs in timetables_nysw/. EASTERN DAYLIGHT SAVING TIME as printed. Holidays are named in the table (July 5 among them), so Monday 5 July runs
the holiday service. Day signs, westward: dagger ex Sun; section Sun; k Sat; d ex Sat, Sun and holidays; t ex Sun and holidays. Eastward: a ex Sat, Sun and holidays;
d ex Sun and holidays; e Sat and holidays; h holidays; k Sat; x Sat, Sun and holidays.
Six tables: nysw_w1 / e1 the trains that do not call at Paterson City; w2 / e2 the trains that run in and out of Paterson City (Straight St.) on their way; w3 / e3 Paterson City
- Susquehanna Transfer. Stops with a sign but no time (g, y, z, s, colon, natural, f) are left out. The Times Square motor coach is not drawn; the Chambers Street ferry is in
nysw_ferry_build.py. No. 829 does not run west of Paterson on Saturdays and holidays. Times: h.mm, a letter before = flag / conditional; '-' no time."""
import os
HERE = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); OUT = os.path.join(HERE, 'timetables_nysw')
X, S, TF, TS, K, H, KH = 'ex Sun', 'Sun', 'Tue,Wed,Thu,Fri', 'Tue,Wed,Thu,Fri,Sat', 'Sat', 'Mon', 'Mon,Sat'
SRC = 'New York, Susquehanna & Western; Official Guide, May 1948 (tables dated April 25, 1948).'
MILE = {'Jersey City': 1.0, 'Susquehanna Transfer': 5.9, 'North Bergen': 6.1, 'Babbitt': 8.5, 'Little Ferry': 11.1, 'Ridgefield Park': 11.8, 'Bogota': 13.2, 'Hackensack': 13.9,
        'Prospect Avenue': 14.6, 'Maywood': 15.4, 'Rochelle Park': 16.1, 'Passaic Junction': 17.4, 'East Paterson': 18.7, 'Vreeland Avenue': 19.3, 'Paterson (Broadway)': 20.5,
        'Paterson City (Straight St.)': 21.3, 'Riverside': 21.9, 'Hawthorne': 22.8, 'North Hawthorne': 23.4, 'Midland Park': 25.2, 'Wortendyke': 26.4, 'Wyckoff': 27.9, 'Campgaw': 29.6,
        'Crystal Lake': 30.7, 'Oakland': 32.0, 'West Oakland': 33.0, 'Pompton Lakes': 35.0, 'Pompton Junction': 35.5, 'Bloomingdale': 36.7, 'Butler': 37.9}
MAJOR = {'Jersey City', 'Susquehanna Transfer', 'Hackensack', 'Paterson (Broadway)', 'Paterson City (Straight St.)', 'North Hawthorne', 'Butler'}   # the bold stations
ALL = list(MILE); NOPC = [s for s in ALL if s != 'Paterson City (Straight St.)']
SHORT = ['Susquehanna Transfer', 'Hackensack', 'Maywood', 'Rochelle Park', 'Passaic Junction', 'East Paterson', 'Vreeland Avenue', 'Paterson (Broadway)', 'Paterson City (Straight St.)']
SHORTW = SHORT + ['Riverside', 'Hawthorne', 'North Hawthorne']
# westward, main table: rows Jersey City ... Butler (without Paterson City)
W1 = [('907', X, 'a', '6.38 - - f6.51 6.56 6.59 - 7.04 - 7.18 7.22 7.25 7.28 7.31 7.35 f7.43 7.46 7.58 8.05 8.11 8.18 8.23 f8.26 8.30 f8.31 8.40 - - 8.48'),
      ('915', TF, 'a', '11.55 - f12.05 12.08 12.13 12.15 12.18 12.21 f12.29 12.31 12.33 f12.36 12.38 12.41 12.44 f12.48 12.52 12.55 12.59 1.04 1.08 1.12 f1.15 1.19 f1.21 1.27 - - 1.33'),
      ('951', K, 'p', '12.50 1.00 - f1.05 1.09 1.12 1.15 1.18 1.26 1.28 1.30 1.33 1.35 1.39 1.43 1.47 1.50 1.52 1.57 2.00 2.03 2.06 f2.09 2.12 f2.13 2.19 - - 2.25'),
      ('953', K, 'p', '1.35 1.45 - - - - - 1.56 1.58 2.00 2.03 - 2.08 2.10 2.13 - 2.18 2.20 2.24 2.28 2.31 2.34 2.36 2.39 f2.40 2.46 - - 2.51'),
      ('919', TS, 'p', '4.50 5.00 - f5.04 5.10 5.12 5.15 5.21 5.23 5.26 5.28 5.30 5.33 5.35 5.38 5.41 5.44 5.47 5.51 5.55 5.59 6.03 f6.05 6.09 f6.12 6.17 - - 6.25'),
      ('923', TF, 'p', '5.30 5.40 - - - - - - - 5.55 - - - - 6.05 - 6.12 6.15 6.20 6.25 6.30 6.35 6.38 6.41 f6.44 6.50 - - 6.58'),
      ('927', TF, 'p', '5.35 5.45 - 5.49 5.52 5.54 5.58 6.00 6.02 6.05 6.07 6.10 6.13 6.15 6.18 6.21 6.23 6.25 - - - - - - - - - - -'),
      ('929', TF, 'p', '6.05 6.15 - - - 6.25 6.28 6.32 6.34 6.36 6.38 6.41 6.44 6.46 6.50 6.54 6.57 7.01 7.06 7.10 7.14 7.18 f7.21 7.25 f7.27 7.32 - - 7.40'),
      ('933', TS, 'p', '10.00 10.10 - - 10.18 10.20 10.22 10.24 - 10.28 10.30 f10.32 10.35 10.37 10.40 10.43 10.45 10.47 10.51 10.55 10.58 11.02 - 11.07 f11.10 11.15 - - 11.21'),
      ('909', S, 'a', '9.30 - - - 9.48 f9.50 f9.53 9.57 - f10.00 f10.02 - - - 10.09 - 10.14 10.16 10.19 10.22 10.25 10.28 f10.30 10.32 f10.33 10.40 - - 10.46'),
      ('937', S, 'p', '10.30 10.40 - - 10.48 10.50 10.52 10.55 - 10.59 11.01 f11.04 11.07 11.09 11.12 11.15 11.17 11.19 11.22 11.25 11.28 11.31 - 11.36 f11.37 11.42 - - 11.48')]
# westward, in and out of Paterson City: rows as ALL
W2 = [('957', K, 'p', '5.50 6.00 - 6.04 6.07 6.09 6.12 6.14 f6.16 6.19 6.22 6.25 6.28 6.30 6.33 6.36 6.45 6.47 6.49 - - - - - - - - - - -'),
      ('931', X, 'p', '6.50 7.00 - f7.04 7.08 7.10 7.12 7.14 7.16 7.18 7.20 f7.22 7.24 7.26 7.29 7.32 7.46 7.48 7.50 7.53 7.56 7.59 8.02 - 8.09 f8.10 8.14 - - 8.21')]
# the additional service, westward: rows as SHORTW
W2S = [('829', TF, 'p', '3.30 3.40 - f3.44 - 3.48 3.50 3.54 3.57 - 4.17 -'), ('843', X, 'p', '8.30 8.40 8.42 8.44 - - 8.50 8.53 8.56 9.10 9.12 -'),
       ('843S', S, 'p', '8.30 8.40 8.42 8.44 - - 8.50 8.53 8.56 9.10 9.12 -'), ('851', X, 'a', '12.45 12.55 12.57 12.59 - 1.03 1.05 1.08 1.11 - - 1.25'),
       ('851S', S, 'a', '12.45 12.55 12.57 12.59 - 1.03 1.05 1.08 1.11 - - 1.25')]
W3 = [('805', TS, 'a', '7.00 7.10 - - - - 7.20 7.23 7.26'), ('807', X, 'a', '7.30 7.40 7.42 - - 7.48 7.50 7.53 7.56'), ('809', TS, 'a', '8.00 8.10 - 8.14 - f8.18 8.20 8.23 8.26'),
      ('811', X, 'a', '8.30 8.40 f8.42 - - - 8.50 8.53 8.56'), ('813', TS, 'a', '9.00 9.10 - f9.14 - f9.18 9.20 9.23 9.26'), ('815', X, 'a', '9.30 9.40 f9.42 - - - 9.50 9.53 9.56'),
      ('819', X, 'a', '10.30 10.40 f10.42 - - f10.48 10.50 10.53 10.56'), ('821', X, 'a', '11.30 11.40 - f11.44 - - 11.50 11.53 11.56'), ('823', X, 'p', '12.30 12.40 f12.42 - - f12.48 12.50 12.53 12.56'),
      ('825', X, 'p', '1.30 1.40 - f1.44 - - 1.50 1.53 1.56'), ('827', X, 'p', '2.30 2.40 f2.42 - - 2.48 2.50 2.53 2.56'), ('829H', KH, 'p', '3.30 3.40 - f3.44 - 3.48 3.50 3.54 3.57'),
      ('831', X, 'p', '4.30 4.40 f4.42 f4.44 - - 4.50 4.53 4.56'), ('833', X, 'p', '5.30 - - - - - 5.49 - 5.55'), ('835', TF, 'p', '6.00 6.10 - - - 6.18 6.20 6.23 6.26'),
      ('837', X, 'p', '6.30 6.40 6.42 6.44 - - 6.50 6.53 6.56'), ('841', X, 'p', '7.30 7.40 7.42 - - - 7.50 7.53 7.56'), ('845', X, 'p', '9.30 9.40 - 9.44 - 9.48 9.50 9.53 9.56'),
      ('847', X, 'p', '10.30 10.40 10.42 10.44 - - 10.50 10.53 10.56'), ('849', X, 'p', '11.45 11.55 11.57 11.59 - 12.03 12.05 12.08 12.11'),
      ('807S', S, 'a', '7.30 7.40 7.42 - - 7.48 7.50 7.53 7.56'), ('811S', S, 'a', '8.30 8.40 f8.42 - - - 8.50 8.53 8.56'), ('815S', S, 'a', '9.30 9.40 f9.42 - - - 9.50 9.53 9.56'),
      ('819S', S, 'a', '10.30 10.40 f10.42 - - f10.48 10.50 10.53 10.56'), ('821S', S, 'a', '11.30 11.40 - f11.44 - - 11.50 11.53 11.56'), ('823S', S, 'p', '12.30 12.40 f12.42 - - f12.48 12.50 12.53 12.56'),
      ('825S', S, 'p', '1.30 1.40 - f1.44 - - 1.50 1.53 1.56'), ('827S', S, 'p', '2.30 2.40 f2.42 - - 2.48 2.50 2.53 2.56'), ('829S', S, 'p', '3.30 3.40 - f3.44 - 3.48 3.50 3.54 3.57'),
      ('831S', S, 'p', '4.30 4.40 f4.42 f4.44 - - 4.50 4.53 4.56'), ('833S', S, 'p', '5.30 5.40 - 5.44 - 5.48 5.50 5.53 5.56'), ('837S', S, 'p', '6.30 6.40 6.42 6.44 - - 6.50 6.53 6.56'),
      ('841S', S, 'p', '7.30 7.40 7.42 - - - 7.50 7.53 7.56'), ('845S', S, 'p', '9.30 9.40 - 9.44 - 9.48 9.50 9.53 9.56'), ('847S', S, 'p', '10.30 10.40 10.42 10.44 - - 10.50 10.53 10.56'),
      ('849S', S, 'p', '11.45 11.55 11.57 11.59 - 12.03 12.05 12.08 12.11')]
# eastward, main table: rows Butler, Bloomingdale, Pompton Junction, ... Jersey City (without Paterson City)
E1 = [('904', X, 'a', '4.59 - - 5.04 f5.09 5.10 - 5.14 5.17 5.20 5.23 5.27 5.29 5.31 5.34 5.37 5.39 f5.41 5.43 5.45 - 5.48 5.50 5.54 5.57 - - 6.06 6.15'),
      ('906', X, 'a', '6.03 - - 6.09 f6.14 6.16 - 6.22 6.25 6.28 6.31 6.34 6.37 6.40 6.45 6.48 6.50 6.53 6.56 6.58 - 7.02 7.05 7.08 7.10 - - 7.20 7.30'),
      ('908', TF, 'a', '6.31 - - 6.36 f6.42 6.45 f6.48 6.52 6.56 6.59 7.02 7.06 7.08 7.10 7.13 7.16 7.18 7.21 7.24 7.26 7.28 7.30 7.32 7.35 7.37 7.42 7.46 7.47 7.57'),
      ('910', TF, 'a', '6.56 - - 7.01 f7.05 7.08 7.12 7.16 7.20 7.23 7.26 7.30 7.33 - 7.39 7.42 - - - - - - - - - - - 8.01 8.12'),
      ('960', KH, 'a', '7.04 f7.06 - 7.10 f7.15 7.16 7.19 7.22 7.25 7.28 7.31 7.35 7.37 7.39 7.43 7.46 7.48 7.50 7.53 7.55 7.57 7.59 8.01 8.04 8.06 8.10 - 8.15 8.25'),
      ('912', TF, 'a', '- - - - - - - - - - - 7.35 - 7.38 7.42 7.45 7.47 7.50 7.53 7.55 7.57 8.00 8.02 8.05 8.07 8.13 - 8.17 8.27'),
      ('916', TS, 'a', '7.27 - - 7.32 f7.36 7.39 f7.42 7.46 7.49 7.52 7.55 7.59 8.02 - 8.07 8.10 8.13 - 8.18 8.20 8.22 8.25 - - - - - 8.38 8.47'),
      ('920', TS, 'a', '9.20 - - 9.26 f9.30 9.33 f9.35 9.38 9.42 9.45 9.48 9.51 9.56 f9.58 10.06 10.09 10.11 f10.13 10.16 10.18 10.20 10.23 f10.25 f10.28 10.30 - - - 10.47'),
      ('950', K, 'p', '2.59 - - 3.04 - 3.10 - 3.14 3.17 3.20 3.23 3.27 3.30 - 3.36 f3.39 3.41 - 3.44 3.46 - 3.59 - f4.02 f4.04 f4.08 - - 4.22'),
      ('934', 'Mon,Sun', 'p', '8.20 - - 8.25 f8.30 8.33 8.37 8.41 8.44 8.47 8.50 8.53 8.56 8.58 9.03 9.06 9.08 - - 9.12 - 9.15 - - - - - 9.25 9.35')]
E2 = [('924', TF, 'p', '3.12 - - 3.20 - 3.25 - 3.29 3.33 3.36 3.39 3.43 3.47 f3.49 4.00 4.03 4.06 4.08 f4.09 4.13 4.16 - 4.22 - f4.25 4.27 f4.31 - 4.35 4.44'),
      ('914', S, 'a', '6.16 - - 6.21 f6.25 6.26 f6.29 6.32 6.35 6.38 6.41 6.45 6.47 6.49 7.00 7.03 7.06 7.08 f7.11 7.14 7.16 f7.18 7.20 f7.22 f7.24 7.26 f7.29 - 7.33 7.43')]
E2S = [('834', TF, 'p', '5.15 5.17 5.18 5.30 5.33 5.36 5.38 - - f5.42 5.45 5.55')]     # rows as SHORTW reversed
# the additional service, eastward: rows Paterson City, Broadway, Vreeland, East Paterson, Passaic Jct, Rochelle Park, Maywood, Hackensack, Susquehanna Transfer
E3 = [('850', X, 'a', '12.15 12.18 12.21 12.23 - - - 12.30 -'), ('804', TS, 'a', '6.25 6.28 6.31 - - 6.35 6.37 6.40 6.50'), ('806', X, 'a', '7.00 7.03 7.06 - - 7.10 7.12 7.15 7.25'),
      ('808', TS, 'a', '7.30 f7.33 f7.36 - - - - - 7.50'), ('810', TS, 'a', '8.00 8.03 - - - - - - 8.20'), ('810H', H, 'a', '8.00 8.03 8.06 - - - 8.12 8.15 8.25'),
      ('812', TS, 'a', '8.30 8.33 8.36 8.38 - 8.41 - 8.45 8.55'), ('814', X, 'a', '9.00 9.03 9.06 - - - 9.12 9.15 9.25'), ('816', TS, 'a', '9.30 9.33 9.36 - - 9.40 - 9.45 9.55'),
      ('818', X, 'a', '10.00 10.03 10.06 10.08 - f10.11 f10.13 10.15 10.25'), ('820', X, 'a', '11.00 11.03 11.06 11.08 - f11.11 - 11.15 11.25'), ('822', X, 'p', '12.00 12.03 12.06 - - - f12.12 12.15 12.25'),
      ('824', X, 'p', '1.00 1.03 1.06 1.08 - f1.11 - 1.15 1.25'), ('826', X, 'p', '2.00 2.03 2.06 - - f2.10 f2.12 2.15 2.25'), ('828', X, 'p', '3.00 3.03 3.06 3.08 - f3.11 - 3.15 3.25'),
      ('830', KH, 'p', '4.00 4.03 4.06 4.08 - - f4.12 4.15 4.25'), ('832', X, 'p', '5.00 5.03 5.06 5.08 - f5.11 - 5.15 5.25'), ('836', X, 'p', '6.00 6.03 6.06 - - f6.10 - 6.15 6.25'),
      ('838', TF, 'p', '6.30 6.33 6.36 - - - f6.42 6.45 6.55'), ('840', X, 'p', '7.00 7.03 7.06 7.08 - f7.11 f7.13 7.15 7.25'), ('842', X, 'p', '8.00 8.03 8.06 - - 8.10 - 8.15 8.25'),
      ('844', TS, 'p', '9.00 9.03 9.06 9.08 - - 9.12 9.15 9.25'), ('844H', H, 'p', '9.00 9.03 - - - - - - -'), ('846', X, 'p', '10.00 10.03 10.06 - - 10.10 - 10.15 10.25'),
      ('848', X, 'p', '11.15 11.18 11.21 11.23 - - 11.27 11.30 11.40'),
      ('850S', S, 'a', '12.15 12.18 12.21 12.23 - - - 12.30 -'), ('810S', S, 'a', '8.00 8.03 8.06 - - - 8.12 8.15 8.25'), ('814S', S, 'a', '9.00 9.03 9.06 - - - 9.12 9.15 9.25'),
      ('818S', S, 'a', '10.00 10.03 10.06 10.08 - f10.11 f10.13 10.15 10.25'), ('820S', S, 'a', '11.00 11.03 11.06 11.08 - f11.11 - 11.15 11.25'), ('822S', S, 'p', '12.00 12.03 12.06 - - - f12.12 12.15 12.25'),
      ('824S', S, 'p', '1.00 1.03 1.06 1.08 - f1.11 - 1.15 1.25'), ('826S', S, 'p', '2.00 2.03 2.06 - - f2.10 f2.12 2.15 2.25'), ('828S', S, 'p', '3.00 3.03 3.06 3.08 - f3.11 - 3.15 3.25'),
      ('830S', S, 'p', '4.00 4.03 4.06 4.08 - - f4.12 4.15 4.25'), ('832S', S, 'p', '5.00 5.03 5.06 5.08 - f5.11 - 5.15 5.25'), ('836S', S, 'p', '6.00 6.03 6.06 - - - f6.12 6.15 6.25'),
      ('840S', S, 'p', '7.00 7.03 7.06 7.08 - f7.11 f7.13 7.15 7.25'), ('842S', S, 'p', '8.00 8.03 8.06 - - 8.10 - 8.15 8.25'), ('934C', S, 'p', '9.00 9.03 - - - - - - -'),
      ('846S', S, 'p', '10.00 10.03 10.06 - - 10.10 - 10.15 10.25'), ('848S', S, 'p', '11.15 11.18 11.21 11.23 - - 11.27 11.30 11.40')]
NOTE = {'934': ' Runs Sundays and holidays (Monday 5 July). With the 9.00 p.m. car from Paterson City from Paterson (Broadway).',
        '934C': ' Printed in the column of No. 934 (Sunday): Paterson City 9.00 p.m., joining No. 934 at Paterson (Broadway) 9.03.',
        '844H': ' On holidays (Monday 5 July) shown to Paterson (Broadway) only: from there No. 934 runs at the same times.',
        '829': ' Does not run west of Paterson on Saturdays and holidays.', '829H': ' Saturdays and holidays: ends at Paterson City.', '850': ' No passengers east of Hackensack.', '850S': ' No passengers east of Hackensack.',
        '920': ' Connects with No. 818 at Paterson (Broadway) for Times Square.', '833': ' On Saturdays and holidays also stops at Hackensack, Rochelle Park and Paterson (Broadway) (no times printed).'}
COACH = ' Motor coach connection, Susquehanna Transfer - Times Square.'
def write(name, title, groups):
    rows = groups[0][0]; T = []
    for rs, trains in groups:
        for num, days, mer, cells in trains:
            tk = cells.split(); assert len(tk) == len(rs), (name, num, len(tk), len(rs)); T.append((num, days, mer, dict(zip(rs, tk))))
    L = ['# ' + x for x in ('New York, Susquehanna & Western, Official Guide, May 1948 (tables dated April 25, 1948). Written by tools/nysw_gen.py (notes and signs there).', title)]
    out = {s: {} for s in rows}
    for num, days, mer, c in T:
        last = None; cur = mer; st = []
        for s in rows:
            t = c.get(s, '-')
            if t == '-': continue
            f = t[0] if t[0].isalpha() else ''; h, m = t[len(f):].split('.'); v = int(h) % 12 * 60 + int(m)
            if last is not None and v < last: cur = 'p' if cur == 'a' else 'a'
            last = v; st.append((s, f + t[len(f):] + cur))
        for i, (s, t) in enumerate(st): out[s][num] = ('lv ' if i == 0 else 'ar ' if i == len(st) - 1 else '') + t
        n = 'Train' if num == '934C' else num.rstrip('SH')
        # the 800 numbers, Paterson City - Susquehanna Transfer (a few on to Hawthorne), are motor trains (Brendan, 22 Dec 2026)
        L.append(f'#train col={num} num={n} dir=down days="{days}" kind={"motor" if str(n).startswith("8") or str(n) == "Train" else "passenger"} note="{SRC}{NOTE.get(num, "")}{COACH if "Susquehanna Transfer" in dict(st) else ""}"')
    L.append(','.join(['mile', 'station', 'principal', 'prov', 'tz'] + [t[0] for t in T])); m0 = MILE[rows[0]]
    for s in rows: L.append(','.join([f'{abs(MILE[s] - m0):.1f}', f'"{s}, N.J."', str(int(s in MAJOR)), 'NJ', 'E'] + [out[s].get(t[0], '') for t in T]))
    open(os.path.join(OUT, name + '.csv'), 'w').write('\n'.join(L) + '\n')
R = lambda x: x[::-1]
if __name__ == '__main__':
    write('nysw_w1', 'Jersey City - Butler, direct trains', [(NOPC, W1)])
    write('nysw_w2', 'Westward trains that run in and out of Paterson City (Straight St.)', [(ALL, W2), (SHORTW, W2S)])
    write('nysw_w3', 'Susquehanna Transfer - Paterson City', [(SHORT, W3)])
    write('nysw_e1', 'Butler - Jersey City, direct trains', [(R(NOPC), E1)])
    write('nysw_e2', 'Eastward trains that run in and out of Paterson City (Straight St.)', [(R(ALL), E2), (R(SHORTW), E2S)])
    write('nysw_e3', 'Paterson City - Susquehanna Transfer', [(R(SHORT), E3)])
