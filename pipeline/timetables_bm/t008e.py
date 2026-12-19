HEAD = ['# Boston & Maine Table 8, Portland to Boston, via Dover (the Western Route), Official Guide, May 1948, page 102 (April 25, 1948; Brendan\'s image, 18 Dec 2026; private',
        '# repo scans/og1948_bm/). EASTERN STANDARD TIME. Miles as printed. Signs: * daily; dagger daily except Sunday; double dagger daily except Saturday; section Sunday only;',
        '# a daily except Saturday and Sunday; k Saturday only; c stops to leave from Worcester and south; d stops to discharge from Worcester and south beginning June 18; e flag stop',
        '# until June 13, regular stop until Sept. 12; h flag stop until June 17, regular stop until Sept. 12; o (read as e); x, z stops to leave from Boston; f on signal; natural sign',
        '# stops Saturday only, also the holidays (entered); square: will not run May 31, June 17, July 5, Sept. 6, Oct. 12; check: will not run May 31, July 5, Sept. 6; sharp: no',
        '# checked baggage. Through trains to the Maine Central (Kennebec 11, Flying Yankee 15, Pine Tree 19, Penobscot 27, the Gull 23, and Nos. 25, 1001) also appear in the MEC',
        '# tables already on the map. Additional train Reading Highlands 12.31 p.m. Sun. (Boston arrival estimated). Dot: stops only on the',
        '# holidays (left out); heart: on signal on the holidays (left out); square-box: regular stop June 18 - Sept. 13 (entered); p flag stop until June 17, then regular (entered).',
        '# No. 82 State of Maine (last trip June 17) left out; No. 88 (first trip June 18) entered. No. 1050 runs Sundays June 20 - Sept. 19 and July 5, Sept. 6.']
_N = ['Portland, Me.', 'Old Orchard Beach, Me.', 'Biddeford, Me.', 'Kennebunk, Me.', 'Wells Beach, Me.', 'North Berwick, Me.', 'Dover, N.H.', 'Durham, N.H.', 'Rockingham, N.H.',
      'Exeter, N.H.', 'Newton Junction, N.H.', 'Haverhill, Mass.', 'Lawrence, Mass.', 'Andover, Mass.', 'Reading Highlands, Mass.', 'Reading, Mass.', 'Wakefield, Mass.',
      'Melrose, Mass.', 'Malden, Mass.', 'Boston, Mass.']
_M = [114.7, 103.7, 99.1, 90.0, 84.9, 77.4, 67.1, 61.7, 55.4, 50.4, 40.8, 32.9, 26.0, 22.7, 12.5, 12.0, 9.9, 6.7, 4.7, 0]
_P = {'Boston, Mass.', 'Lawrence, Mass.', 'Haverhill, Mass.', 'Exeter, N.H.', 'Rockingham, N.H.', 'Dover, N.H.', 'North Berwick, Me.', 'Kennebunk, Me.', 'Portland, Me.', 'Reading, Mass.'}
ROWS = [(m, n, int(n in _P), 'MA' if 'Mass' in n else 'NH' if 'N.H.' in n else 'ME') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
def PB(p, b): return C(0, p + ' -' * 18 + ' ' + b)
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 8, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NB = ' No checked baggage.'
X, D, MF = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri', 'Mon,Tue,Wed,Thu,Fri'
H = lambda s: C(11, s)          # from Haverhill
RH = lambda s: C(14, s)         # from Reading Highlands
T = [
('106', '106', 'ex Sun', 'a', 'passenger', '', SRC, H('4.15 4.32 4.39 - 5.00 5.04 5.14 5.21 5.34')),
('110', '110', X, 'a', 'passenger', '', SRC + ' Not on May 31, July 5, Sept. 6.' + NB, RH('5.34 5.37 5.41 5.51 6.00 6.11')),
('112', '112', X, 'a', 'passenger', '', SRC + NX + NB, C(12, '5.37 5.46 - 6.05 6.10 - - 6.29')),
('114', '114', 'ex Sun', 'a', 'passenger', '', SRC + NB, RH('6.18 6.22 6.26 6.35 6.43 6.55')),
('116', '116', 'ex Sun', 'a', 'passenger', '', SRC, C(6, '4.50 - - 5.10 5.26 6.00 6.18 6.25 - - - - - 6.59')),
('118', '118', X, 'a', 'passenger', '', SRC + NX + NB, RH('6.38 6.42 6.47 6.57 - 7.12')),
('120', '120', 'ex Sun', 'a', 'passenger', '', SRC + NB, C(12, '6.22 6.30 - 6.52 6.57 - 7.12 7.22')),
('122', '122', D, 'a', 'passenger', '', SRC + NX + NB, RH('6.52 6.56 7.01 7.10 - 7.28')),
('124', '124', 'ex Sun', 'a', 'passenger', '', SRC, C(6, '5.30 5.40 - 5.59 6.14 6.40 6.58 7.09 - - - - - 7.40')),
('8', '8', 'Sun,Tue,Wed,Thu,Fri,Sat', 'a', 'passenger', 'Gull', SRC + ' Daily except Monday, June 21 to Sept. 6.', C(0, '5.15 - - - - - 6.15 - - - - 6.58 7.10 - - - - - - 7.45')),
('126', '126', X, 'a', 'passenger', '', SRC + NX, RH('7.30 7.33 7.38 7.47 7.55 8.05')),
('128', '128', 'ex Sun', 'a', 'passenger', '', SRC, H('7.21 7.34 7.43 - 8.01 8.05 8.15 8.22 8.31')),
('130', '130', 'ex Sun', 'a', 'passenger', '', SRC, C(12, '8.05 8.14 - 8.27 8.32 8.39 8.45 8.55')),
('132', '132', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '5.50 6.13 6.26 6.42 6.51 7.05 7.25 7.35 7.50 7.59 - 8.20 8.31 8.37 - - - - - 9.05')),
('134', '134', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '7.20 7.36 7.43 7.54 - - 8.16 - - - - - - - - - - - - 9.30')),
('136', '136', X, 'a', 'passenger', '', SRC + NX + NB, RH('9.12 9.16 9.20 9.29 9.36 9.45')),
('2914', '2914', 'ex Sun', 'a', 'passenger', '', SRC, C(6, '8.20 - - - 8.55 9.06 9.18 9.24 - - - - - 9.55')),
('140', '140', 'ex Sun', 'a', 'passenger', '', SRC + NB, H('10.00 10.13 10.19 - 10.35 10.39 10.48 10.55 11.04')),
('146', '146', 'ex Sun', 'a', 'passenger', '', SRC, H('10.55 11.11 11.17 - 11.30 11.34 11.44 11.51 12.00')),
('142', '142', 'ex Sun', 'a', 'passenger', '', SRC, C(12, '11.45 11.54 - 12.10 12.15 - - 12.32')),
('14', '14', 'ex Sun', 'a', 'passenger', 'Pine Tree', SRC, PB('10.10', '12.10')),
('148', '148', 'ex Sun', 'p', 'passenger', '', SRC, RH('12.12 12.15 12.19 12.29 12.35 12.44')),
('10', '10', 'daily', 'a', 'passenger', '', SRC, C(0, '10.20 10.38 10.49 11.02 p11.09 11.22 11.41 f11.50 - 12.04 - 12.26 12.38 - - - - - - 1.15')),
('150', '150', MF, 'p', 'passenger', '', SRC, C(12, '1.05 1.13 - 1.30 1.35 - 1.47 1.56')),
('152', '152', 'ex Sun', 'p', 'passenger', '', SRC + NB, RH('2.00 2.03 2.07 2.18 2.26 2.35')),
('156', '156', 'ex Sun', 'p', 'passenger', '', SRC, H('2.10 2.23 2.31 - 2.45 2.50 3.00 3.05 3.14')),
('160', '160', 'ex Sun', 'p', 'passenger', '', SRC + ' Wakefield, Melrose and Malden: Saturdays (and the holidays) only.', H('3.15 3.31 3.42 - 4.00 4.03 4.07 4.10 4.19')),
('162', '162', D, 'p', 'passenger', '', SRC + NX + NB, C(15, '4.08 4.14 4.24 4.31 4.41')),
('164', '164', 'ex Sun', 'p', 'passenger', '', SRC, H('4.14 4.29 4.39 - 4.58 5.03 5.09 5.14 5.23')),
('168', '168', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '2.15 2.40 2.51 3.05 3.14 3.27 3.54 4.05 - 4.20 - 4.41 4.52 - - - - - - 5.26')),
('12', '12', 'ex Sun', 'p', 'passenger', 'Kennebec', SRC, PB('4.20', '6.20')),
('176', '176', MF, 'p', 'passenger', '', SRC + NB, RH('6.19 6.23 6.28 6.38 6.45 6.54')),
('174', '174', 'ex Sun', 'p', 'passenger', '', SRC, C(6, '4.10 4.25 4.46 4.57 5.17 5.45 6.03 6.13 - 6.29 6.36 6.47 6.57 7.06')),
('178', '178', 'ex Sun', 'p', 'passenger', '', SRC, H('7.05 7.23 7.31 - 7.49 7.54 8.02 8.09 8.18')),
('16', '16', 'ex Sun', 'p', 'passenger', 'Flying Yankee', SRC, C(0, '7.15 - - - - - 8.04 - - - - - - - - - - - - 9.15')),
('182', '182', 'ex Sun', 'p', 'passenger', '', SRC, H('9.20 9.31 9.37 - 9.55 9.59 10.08 10.13 10.22')),
('88', '88', 'daily', 'p', 'passenger', 'State of Maine', SRC + ' First trip June 18; on from Lawrence to Worcester and New York (Table 30); no Boston connection.', C(0, '8.30 8.50 9.01 r9.16 f9.22 - 9.48 - - 10.07 - 10.46 10.57')),
('1000', '1000', 'Sun', 'a', 'passenger', '', SRC, H('5.42 5.55 6.01 - 6.20 6.24 6.33 6.41 6.53')),
('1006', '1006', 'Sun', 'a', 'passenger', '', SRC, C(6, '7.00 7.11 - 7.27 f7.40 7.55 8.07 8.16 - 8.33 8.37 8.45 8.51 9.00')),
('1010', '1010', 'Sun', 'a', 'passenger', '', SRC, C(0, '7.55 8.12 8.21 8.33 8.40 8.52 9.10 - - 9.32 - 9.52 10.02 - - - - - - 10.35')),
('1008', '1008', 'Sun', 'a', 'passenger', '', SRC, RH('10.30 10.33 10.37 10.45 10.51 11.00')),
('1016', '1016', 'Sun', 'a', 'passenger', '', SRC, H('11.00 11.13 11.20 - 11.38 11.42 11.49 11.56 12.06')),
('1018', '1018', 'Sun', 'p', 'passenger', '', SRC, H('1.20 1.30 1.36 - 1.53 1.57 2.04 2.10 2.20')),
('1028', '1028', 'Sun', 'p', 'passenger', '', SRC, C(6, '1.35 f1.44 - 2.02 2.18 2.33 2.49 2.56 - 3.13 3.17 3.25 3.32 3.41')),
('1030', '1030', 'Sun', 'p', 'passenger', '', SRC, RH('4.27 4.30 4.35 4.43 4.49 4.58')),
('1040', '1040', 'Sun', 'p', 'passenger', '', SRC, C(0, '2.15 2.40 2.50 3.04 3.13 3.24 3.43 3.53 - 4.07 - 4.27 4.37 - - - - - - 5.10')),
('1034', '1034', 'Sun', 'p', 'passenger', '', SRC, H('5.00 5.12 5.19 - 5.37 5.41 5.49 5.56 6.05')),
('1036', '1036', 'Sun', 'p', 'passenger', '', SRC, RH('6.40 6.43 6.48 6.56 7.02 7.11')),
('1042', '1042', 'Sun', 'p', 'passenger', '', SRC, PB('5.30', '7.30')),
('1044', '1044', 'Sun', 'p', 'passenger', '', SRC, C(0, '5.45 6.05 6.15 6.31 e6.38 6.54 7.15 7.25 - 7.40 - 8.02 8.15 - - - - - - 8.50')),
('1556', '1556', 'Sun', 'p', 'passenger', '', SRC, C(12, '8.18 8.25 - 8.44 8.48 8.57 9.04 9.13')),
('1046', '1046', 'Sun', 'p', 'passenger', 'Flying Yankee', SRC, C(0, '7.25 - - - - - 8.14 - - - - - - - - - - - - 9.25')),
('1050', '1050', 'Sun,Mon', 'p', 'passenger', '', SRC + ' Sundays June 20 - Sept. 19; also July 5 and Sept. 6.' + NB, PB('8.45', '10.45')),
('1048', '1048', 'Sun', 'p', 'passenger', '', SRC, H('9.15 9.29 9.38 - 9.58 10.03 10.12 10.19 10.28')),
('A1231', '1020', 'Sun', 'p', 'passenger', '', SRC + ' Additional train: Reading Highlands 12.31 p.m. for Boston, Sunday only; number and running times from the B&M April 1949 timetable (No. 1020, Reading Highlands 12.33 - Boston 1.08 p.m.), taken back two minutes.', RH('12.31 12.34 12.38 12.48 12.55 1.06')),
]
