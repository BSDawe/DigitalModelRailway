HEAD = ['# Boston & Maine Table 11, Portland to Boston via Portsmouth (the Eastern Route), Official Guide, May 1948, page 103 (April 25, 1948; Brendan\'s image, 18 Dec 2026).',
        '# EASTERN STANDARD TIME. Signs as the northbound table; p stops Saturday only (entered). The Dover rows (connections by train or bus) not entered; joint columns',
        '# ("10-236": Table 8 No. 10 to Dover, bus, No. 236 from Portsmouth) entered as the Portsmouth train only. Nos. 1044-2024 (until June 13 and after Sept. 12) left out;',
        '# No. 2024 entered from Portsmouth. Times printed in the Dover rows of Nos. 256 (8.15) and 2022 (5.55) do not fit and are left out. No. 22 (Penobscot) is a Maine',
        '# Central through train. Additional trains: Portsmouth 7.20 a.m., 2.10 p.m. (ex Sun.), 1.50 p.m. (Sun.), arriving Boston 8.57 a.m., 3.45 and 3.23 p.m.']
_N = ['Portland, Me.', 'Old Orchard Beach, Me.', 'Biddeford, Me.', 'Kennebunk, Me.', 'Wells Beach, Me.', 'North Berwick, Me.', 'Portsmouth, N.H.', 'North Hampton, N.H.', 'Hampton, N.H.',
      'Newburyport, Mass.', 'Ipswich, Mass.', 'Hamilton and Wenham, Mass.', 'Beverly, Mass.', 'Salem, Mass.', 'Swampscott, Mass.', 'Lynn, Mass.', 'Boston, Mass.']
_M = [111.8, 100.8, 96.2, 87.1, 82.0, 74.2, 56.9, 48.7, 46.5, 37.3, 27.8, 22.7, 18.3, 16.3, 12.8, 11.6, 0]
_P = {'Boston, Mass.', 'Lynn, Mass.', 'Swampscott, Mass.', 'Salem, Mass.', 'Beverly, Mass.', 'Newburyport, Mass.', 'Portsmouth, N.H.', 'North Berwick, Me.', 'Kennebunk, Me.', 'Portland, Me.'}
ROWS = [(m, n, int(n in _P), 'MA' if 'Mass' in n else 'NH' if 'N.H.' in n else 'ME') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 11, April 25, 1948).'
P = lambda s: C(6, s)
X = 'Tue,Wed,Thu,Fri,Sat'
T = [
('22', '22', 'daily', 'a', 'passenger', 'Penobscot', SRC, C(0, '2.50 - 3.15 - - - 4.13 - - 4.46 - - - 5.17 - 5.31 5.55')),
('206', '206', 'daily', 'a', 'passenger', '', SRC, P('3.40 - o3.55 4.10 4.26 4.35 4.45 4.51 4.58 5.03 5.21')),
('208', '208', X, 'a', 'passenger', '', SRC + ' Not on May 31, July 5, Sept. 6. No checked baggage.', P('4.47 - 5.02 5.18 5.34 5.43 5.56 6.03 6.10 6.15 6.41')),
('214', '214', 'ex Sun', 'a', 'passenger', '', SRC, P('5.18 5.30 5.36 5.57 6.14 6.22 6.35 6.43 - 6.53 7.11')),
('218', '218', 'ex Sun', 'a', 'passenger', '', SRC, P('6.28 6.41 6.46 7.02 7.16 7.23 - 7.35 - - 8.00')),
('226', '226', 'ex Sun', 'a', 'passenger', '', SRC, P('9.10 9.22 9.29 9.44 10.00 10.08 10.17 10.24 p10.30 10.35 10.52')),
('236', '236', 'daily', 'p', 'passenger', '', SRC + ' From Portland by Table 8 No. 10 to Dover and the bus to Portsmouth.', P('12.15 f12.26 12.32 12.50 1.05 1.12 1.21 1.26 - 1.36 1.55')),
('234', '234', 'ex Sun', 'p', 'passenger', 'Beach Comber', SRC + ' First trip June 18, last trip Sept. 25.', C(0, '1.00 - - - - - 2.05 - - 2.28 - - - - - - 3.15')),
('246', '246', 'ex Sun', 'p', 'passenger', '', SRC, P('4.07 4.20 4.26 4.42 4.58 5.05 5.15 5.22 5.28 5.33 5.52')),
('250', '250', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '4.30 4.54 5.06 5.18 f5.26 5.46 6.17 - 6.34 6.53 7.09 7.16 7.25 7.32 - 7.44 8.02')),
('256', '256', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '7.45 - - - - - 9.02 - - - - - - - - - 10.40')),
('2000', '2000', 'Sun', 'a', 'passenger', '', SRC, P('7.00 f7.12 7.17 7.30 7.46 7.53 8.02 8.07 8.13 8.17 8.34')),
('2006', '2006', 'Sun', 'a', 'passenger', '', SRC, P('10.00 - 10.16 10.31 10.46 10.54 11.04 11.10 - 11.19 11.36')),
('2018', '2018', 'Sun', 'p', 'passenger', '', SRC, P('3.50 f4.02 4.11 4.26 4.42 4.49 5.00 5.06 5.12 5.17 5.35')),
('2022', '2022', 'Sun,Mon', 'p', 'passenger', 'Beach Special', SRC + ' Sundays June 20 - Sept. 12; also July 5 and Sept. 6.', C(0, '5.35 5.56 6.05 6.19 - - 7.06 - 7.25 - - - - 8.06 - 8.17 8.35')),
('2024', '2024', 'Sun', 'p', 'passenger', '', SRC, P('7.55 o8.07 8.12 8.28 8.39 8.46 8.56 9.02 9.07 9.12 9.30')),
('A0720', '224', 'ex Sun', 'a', 'passenger', '', SRC + ' Additional train: Portsmouth 7.20 - Boston 8.57 a.m.'+' Times between and the number from the B&M April 1949 timetable (No. 224, the same end times).', P('7.20 7.31 7.36 7.55 8.10 8.18 8.26 8.31 - 8.40 8.57')),
('A0210', 'Train', 'ex Sun', 'p', 'passenger', '', SRC + ' Additional train: Portsmouth 2.10 - Boston 3.45 p.m.', P('2.10 - - - - - - - - - 3.45')),
('A0150', 'Train', 'Sun', 'p', 'passenger', '', SRC + ' Additional train: Portsmouth 1.50 - Boston 3.23 p.m., Sunday only.', P('1.50 - - - - - - - - - 3.23')),
]
