HEAD = ['# Boston & Maine Table 11, Portland Division, Boston and Portland via Portsmouth (the Eastern Route), Boston to Portland, Official Guide, May 1948, page 103 (April 25,',
        '# 1948; Brendan\'s image, 18 Dec 2026; private repo scans/og1948_bm/). EASTERN STANDARD TIME. Miles as printed (North Berwick 74.2 by Portsmouth). Signs: * daily; dagger',
        '# daily except Sunday; section Sunday only; double dagger daily except Saturday and Sunday; psi will not run May 31, July 5 or Sept. 6; square no checked baggage; a stops to',
        '# leave passengers; f on signal; j stops to discharge June 18 - Sept. 12; n stops to discharge Fridays and Saturdays June 18 - Sept. 11; o stops to receive passengers;',
        '# q, t flag / regular stops (entered); r stops only on the holidays (left out); y stops to discharge from Salem and west; z flag until June 17, then regular.',
        '# The Dover rows (arr. / lve. Dover, the Portsmouth - Dover connections by train (Table 48, not printed here) or by bus, triangle) are not entered. Joint columns ("235-147",',
        '# "217-123", "207-107", "2003-1005") are a train to Portsmouth and a Table 8 train from Dover: only the Portsmouth train is entered here. Additional trains (Boston k12.00 noon',
        '# and Sun. 8.45 p.m., arriving Portsmouth 1.37 and 10.19 p.m.) entered with the two times printed.']
_N = ['Boston, Mass.', 'Lynn, Mass.', 'Swampscott, Mass.', 'Salem, Mass.', 'Beverly, Mass.', 'Hamilton and Wenham, Mass.', 'Ipswich, Mass.', 'Newburyport, Mass.', 'Hampton, N.H.',
      'North Hampton, N.H.', 'Portsmouth, N.H.', 'North Berwick, Me.', 'Wells Beach, Me.', 'Kennebunk, Me.', 'Biddeford, Me.', 'Old Orchard Beach, Me.', 'Portland, Me.']
_M = [0, 11.6, 12.8, 16.3, 18.3, 22.7, 27.8, 37.3, 46.5, 48.7, 56.9, 74.2, 82.0, 87.1, 96.2, 100.8, 111.8]
_P = {'Boston, Mass.', 'Lynn, Mass.', 'Swampscott, Mass.', 'Salem, Mass.', 'Beverly, Mass.', 'Newburyport, Mass.', 'Portsmouth, N.H.', 'North Berwick, Me.', 'Kennebunk, Me.', 'Portland, Me.'}
ROWS = [(m, n, int(n in _P), 'MA' if 'Mass' in n else 'NH' if 'N.H.' in n else 'ME') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 11, April 25, 1948).'
TD = ' Passengers for Dover and beyond by connection at Portsmouth (Table 8 train from Dover).'
T = [
('207', '207', 'ex Sun', 'a', 'passenger', '', SRC + TD, C(0, '6.20 6.49 - 6.59 7.08 7.17 7.28 7.51 8.11 8.17 8.28')),
('209', '209', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '8.00 8.20 - 8.31 8.37 8.44 8.54 9.11 9.24 f9.31 9.43')),
('217', '217', 'ex Sun', 'a', 'passenger', '', SRC + TD, C(0, '11.30 11.48 z11.51 11.58 12.04 12.15 12.27 12.47 1.01 1.06 1.17')),
('235', '235', 'ex Sun', 'p', 'passenger', '', SRC + TD, C(0, '2.30 2.48 - 2.57 3.02 3.10 3.18 3.34 3.51 f3.55 4.08')),
('233', '233', 'ex Sun', 'p', 'passenger', 'Beach Comber', SRC + ' First trip June 18, last trip Sept. 25.', C(0, '3.50 - - - - - - - 4.51 - 5.08 - 5.40 5.48 6.00 6.11 6.30')),
('241', '241', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '3.55 - - - - 4.29 4.37 4.53 5.06 5.10 5.21')),
('247', '247', 'Tue,Wed,Thu,Fri', 'p', 'passenger', '', SRC + ' Daily except Saturday and Sunday; not on May 31, July 5, Sept. 6.', C(0, '4.36 4.59 5.04 5.10 5.16 5.26 5.35 5.51 6.04 - 6.20')),
('251', '251', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '5.01 5.19 - 5.27 5.32 5.41 5.49 6.06 6.19 f6.31 6.42')),
('21', '21', 'daily', 'p', 'passenger', '', SRC, C(0, '6.00 6.20 - 6.29 6.34 6.41 6.47 7.01 7.14 - 7.33 a7.57 n8.04 - 8.20 f8.30 8.50')),
('259', '259', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '7.45 8.07 8.10 8.20 8.25 8.33 8.40 8.55 9.13 - 9.30')),
('269', '269', 'daily', 'p', 'passenger', '', SRC, C(0, '9.45 10.03 10.06 10.13 10.18 10.28 10.35 11.00 11.13 - 11.28')),
('265', '265', 'daily', 'p', 'passenger', '', SRC, C(0, '10.45 - - o11.08 - - 11.23 11.34 y11.45 - 12.02 a12.25 - j12.39 12.50 q12.57 1.15')),
('2003', '2003', 'Sun', 'a', 'passenger', '', SRC + TD, C(0, '7.20 7.40 - 7.50 7.56 8.03 8.13 8.31 8.46 - 9.03')),
('2005', '2005', 'Sun,Mon', 'a', 'passenger', 'Beach Special', SRC + ' Sundays June 20 - Sept. 12; also July 5 and Sept. 6.', C(0, '8.00 8.18 - 8.27 - - - - 9.05 - 9.20 a9.44 - 9.59 10.11 10.20 10.35')),
('2013', '2013', 'Sun', 'p', 'passenger', '', SRC, C(0, '12.45 1.03 1.06 1.13 1.18 1.27 1.35 1.50 2.04 f2.08 2.21')),
('2027', '2027', 'Sun', 'p', 'passenger', '', SRC, C(0, '5.45 6.03 6.06 6.13 6.19 f6.26 6.33 6.43 - - 7.10')),
('A1200', 'Train', 'Sat', 'p', 'passenger', '', SRC + ' Additional train: Boston 12.00 noon - Portsmouth 1.37 p.m., Saturday only. No checked baggage.', C(0, '12.00 - - - - - - - - - 1.37')),
('A0845', '2025', 'Sun', 'p', 'passenger', '', SRC + ' Additional train: Boston 8.45 - Portsmouth 10.19 p.m., Sunday only.'+' Times between and the number from the B&M April 1949 timetable (No. 2025, the same end times).', C(0, '8.45 9.03 - 9.13 9.20 9.29 9.36 9.52 10.05 f10.08 10.19')),
]
