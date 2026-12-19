HEAD = ['# Nos. 3404 / 3408 (Stoneham trains) start here at Winchester; their Stoneham - Winchester legs are in n067e (1949 Table 67; the Guide prints Winchester Highlands 6.30 / 7.00, left out: the trace\'s branch joins at Winchester). Version 432.',
        '# Boston & Maine Table 7, Concord, N.H., to Boston, week-day schedules, Official Guide, May 1948, page 101 (April 25, 1948; Brendan\'s image, 18 Dec 2026; private repo',
        '# scans/og1948_bm/). EASTERN STANDARD TIME. Signs as the southbound table; c on signal Monday only, x stops to receive passengers Friday only, y Saturday and holidays',
        '# only: entered as stops. g (holidays only): left out (No. 326 at Woburn). 34xx trains start at Winchester Highlands. No. 4 "Winnipesaukee" runs July 5 and Sept. 6 only:',
        '# entered for Monday 5 July. Additional trains printed with the Woburn time only (d7.53 a.m., 5.00 p.m.): Boston arrivals estimated (Claude).']
_N = ['Concord, N.H.', 'Manchester, N.H.', 'Nashua (Union Station), N.H.', 'Tyngsboro, Mass.', 'Lowell, Mass.', 'North Billerica, Mass.', 'Silver Lake, Mass.', 'Wilmington, Mass.',
      'Winchester Highlands, Mass.', 'North Woburn, Mass.', 'Woburn, Mass.', 'Woburn Highlands, Mass.', 'Winchester, Mass.', 'Wedgemere, Mass.', 'West Medford, Mass.', 'Boston, Mass.']
_M = [73.3, 55.7, 39.0, 32.1, 25.6, 21.8, 16.6, 15.2, 9.0, 12.2, 10.0, 9.5, 7.8, 7.3, 5.5, 0]
_P = {'Boston, Mass.', 'Winchester, Mass.', 'Woburn, Mass.', 'Wilmington, Mass.', 'Lowell, Mass.', 'Nashua (Union Station), N.H.', 'Manchester, N.H.', 'Concord, N.H.'}
ROWS = [(m, n, int(n in _P), 'NH' if 'N.H.' in n else 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 7, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NM = ' Not on May 31, July 5, Sept. 6.'
NB = ' No checked baggage.'
X, D = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri'
E = '{} {} {} - {} - - - - - - - - - - {}'           # Concord, Manchester, Nashua, Lowell, Boston
T = [
('3302', '3302', 'ex Sun', 'a', 'passenger', '', SRC, C(4, '4.24 4.32 4.42 4.45 - 4.51 4.57 4.59 5.04 - 5.10 5.26')),
('3306', '3306', 'ex Sun', 'a', 'passenger', '', SRC + NB, C(4, '5.30 5.38 5.47 5.51 - 5.57 6.04 - 6.09 - - 6.23')),
('3308', '3308', D, 'a', 'passenger', '', SRC + NX + NB, C(7, '6.04 - 6.10 6.16 6.18 6.23 6.25 6.29 6.44')),
('3404', '3404', X, 'a', 'passenger', '', SRC + NX + NB, C(8, '- - - - 6.33 6.35 6.39 6.53')),
('3310', '3310', 'ex Sun', 'a', 'passenger', '', SRC, C(4, '6.00 6.08 6.17 y6.20 - 6.27 6.34 6.36 6.42 - 6.47 6.58')),
('312', '312', X, 'a', 'passenger', '', SRC + NX, C(4, '6.23 6.30 - - - - - - - - - 7.01')),
('302', '302', 'ex Sun', 'a', 'passenger', '', SRC, E.format('5.10', '5.41', '6.05', '6.28', '7.05')),
('304', '304', X, 'a', 'passenger', '', SRC + NX, C(7, '6.46 - - - - 6.59 7.01 7.05 7.15')),
('3408', '3408', D, 'a', 'passenger', '', SRC + NX, C(8, '- - - - 7.04 - 7.09 7.25')),
('3312', '3312', X, 'a', 'passenger', '', SRC + NM + NB, C(7, '6.49 - 6.56 7.04 7.06 7.12 7.14 7.20 7.31')),
('306', '306', 'ex Sun', 'a', 'passenger', '', SRC + NB, C(2, '6.36 6.46 6.59 - - 7.11 - - - - - - - 7.35')),
('3314', '3314', 'ex Sun', 'a', 'passenger', '', SRC, C(7, '7.05 - 7.18 7.25 7.27 7.32 7.34 7.38 7.51')),
('308', '308', 'ex Sun', 'a', 'passenger', '', SRC, E.format('6.50', '7.13', '7.34', '7.54', '8.25')),
('3318', '3318', 'ex Sun', 'a', 'passenger', '', SRC, C(4, '8.15 8.23 8.32 8.36 - 8.42 8.50 - 8.55 8.57 9.01 9.12')),
('310', '310', 'ex Sun', 'a', 'passenger', '', SRC, E.format('8.30', '8.56', '9.19', '9.40', '10.15')),
('3320', '3320', D, 'a', 'passenger', '', SRC, C(10, '10.00 10.02 10.08 10.10 10.14 10.25')),
('3322', '3322', 'ex Sun', 'a', 'passenger', '', SRC, C(4, '10.30 10.37 c10.43 10.46 - 10.51 10.56 - 11.01 - 11.06 11.17')),
('3324', '3324', 'ex Sun', 'a', 'passenger', '', SRC, C(4, '11.20 - - 11.34 - 11.39 11.45 11.47 11.52 11.54 11.58 12.09')),
('316', '316', 'ex Sun', 'a', 'passenger', '', SRC, E.format('10.45', '11.10', '11.33', '11.55', '12.30')),
('3326', '3326', X, 'p', 'passenger', '', SRC + NX + NB, C(7, '12.57 - 1.02 1.09 1.11 1.16 1.18 1.22 1.33')),
('3412', '3412', 'Sat', 'p', 'passenger', '', SRC + NB, C(8, 'f1.28 - - - 1.31 - - 1.45')),
('3330', '3330', 'ex Sun', 'p', 'passenger', '', SRC, C(4, '1.05 1.12 - 1.21 - 1.26 1.32 f1.34 1.39 - 1.44 1.56')),
('318', '318', 'Sat', 'p', 'passenger', '', SRC + NB, C(4, '1.50 - - - - - - - 2.14 - - 2.28')),
('3332', '3332', 'ex Sun', 'p', 'passenger', '', SRC + NB, C(7, '2.07 - 2.12 2.18 f2.20 2.25 - 2.30 2.41')),
('320', '320', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '1.20 1.47 2.10 x2.19 2.30 - - - - - - - - - - 3.05')),
('3334', '3334', D, 'p', 'passenger', '', SRC + NX + NB, C(7, '3.08 - 3.13 3.20 3.22 3.27 3.29 3.33 3.46')),
('3336', '3336', 'ex Sun', 'p', 'passenger', '', SRC, C(4, '3.25 3.34 - 3.44 - 3.49 3.58 - 4.04 - 4.09 4.19')),
('322', '322', X, 'p', 'passenger', '', SRC + NX, C(7, '4.01 - - - - 4.14 - 4.19 4.31')),
('326', '326', 'ex Sun', 'p', 'passenger', '', SRC, C(4, '4.15 4.24 f4.33 4.37 - - - - 4.48 - 4.53 5.05')),
('332', '332', 'ex Sun', 'p', 'passenger', '', SRC, E.format('4.00', '4.27', '4.53', '5.15', '5.50')),
('3342', '3342', D, 'p', 'passenger', '', SRC + NM, C(7, '5.50 - 5.56 6.03 6.05 6.10 6.12 6.16 6.27')),
('20', '20', 'ex Sun', 'p', 'passenger', '', SRC, E.format('4.50', '5.16', '5.38', '6.00', '6.35')),
('3350', '3350', 'ex Sun', 'p', 'passenger', '', SRC, C(7, '6.20 - f6.25 6.31 - 6.37 6.39 6.43 6.55')),
('3344', '3344', 'ex Sun', 'p', 'passenger', '', SRC + NB, C(7, '7.27 - f7.33 7.39 f7.41 7.45 - 7.51 8.02')),
('4', '4', 'Mon', 'p', 'passenger', 'Winnipesaukee', SRC + ' Runs July 5 and Sept. 6 only.', E.format('7.00', '7.24', '7.45', '8.05', '8.40')),
('24', '24', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '7.20 7.53 8.18 - 8.52 - - - - - - - 9.15 - - 9.30')),
('3346', '3346', 'ex Sun', 'p', 'passenger', '', SRC, C(7, '9.11 - - 9.23 9.25 9.29 - 9.35 9.47')),
('A0753', '3316', D, 'a', 'passenger', '', SRC + ' Additional train: Woburn 7.53 a.m. for Boston, daily except Saturday and Sunday (times on from the B&M April 1949 timetable, No. 3316, the same Woburn departure).' + NX, C(10, '7.53 7.55 8.00 8.02 8.06 8.17')),
('A0500', '3338', X, 'p', 'passenger', '', SRC + ' Additional train: Woburn 5.00 p.m. for Boston (times on from the B&M April 1949 timetable, No. 3338, the same Woburn departure).' + NX + NB, C(10, '5.00 5.02 5.07 5.09 5.13 5.24')),
]

# Winchester Highlands (main line) printed before the Woburn loop rows: moved after them so the miles run in order
_O = list(range(0, 8)) + [9, 10, 11, 8] + list(range(12, len(_N)))
ROWS = [ROWS[i] for i in _O]
T = [t[:7] + (' '.join(t[7].split()[i] for i in _O),) for t in T]
