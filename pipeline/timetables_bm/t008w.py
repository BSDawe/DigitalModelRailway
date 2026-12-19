HEAD = ['# Version 433: the additional trains to Reading Highlands (Boston 11.45 a.m., 3.55, 5.05, 5.17, 5.20, 8.55 p.m.) take their numbers and times from the 1949 timetable (same Boston departures).',
        '# Boston & Maine Table 8, Boston to Portland, via Dover (the Western Route), Official Guide, May 1948, page 102 (April 25, 1948; Brendan\'s image, 18 Dec 2026; private',
        '# repo scans/og1948_bm/). EASTERN STANDARD TIME. Miles as printed. Signs: * daily; dagger daily except Sunday; double dagger daily except Saturday; section Sunday only;',
        '# a daily except Saturday and Sunday; k Saturday only; c stops to leave from Worcester and south; d stops to discharge from Worcester and south beginning June 18; e flag stop',
        '# until June 13, regular stop until Sept. 12; h flag stop until June 17, regular stop until Sept. 12; o (read as e); x, z stops to leave from Boston; f on signal; natural sign',
        '# stops Saturday only, also the holidays (entered); square: will not run May 31, June 17, July 5, Sept. 6, Oct. 12; check: will not run May 31, July 5, Sept. 6; sharp: no',
        '# checked baggage. Through trains to the Maine Central (Kennebec 11, Flying Yankee 15, Pine Tree 19, Penobscot 27, the Gull 23, and Nos. 25, 1001) also appear in the MEC',
        '# tables already on the map. Additional trains printed with the Boston time only (Reading Highlands 11.45 a.m. Sun., 3.55 Sun., 5.05 ex Sun., 5.17 Sun., 5.20 Mon. - Fri.,',
        '# 8.55 p.m. Sun.): arrivals estimated (Claude).']
_N = ['Boston, Mass.', 'Malden, Mass.', 'Melrose, Mass.', 'Wakefield, Mass.', 'Reading, Mass.', 'Reading Highlands, Mass.', 'Andover, Mass.', 'Lawrence, Mass.', 'Haverhill, Mass.',
      'Newton Junction, N.H.', 'Exeter, N.H.', 'Rockingham, N.H.', 'Durham, N.H.', 'Dover, N.H.', 'North Berwick, Me.', 'Wells Beach, Me.', 'Kennebunk, Me.', 'Biddeford, Me.',
      'Old Orchard Beach, Me.', 'Portland, Me.']
_M = [0, 4.7, 6.7, 9.9, 12.0, 12.5, 22.7, 26.0, 32.9, 40.8, 50.4, 55.4, 61.7, 67.1, 77.4, 84.9, 90.0, 99.1, 103.7, 114.7]
_P = {'Boston, Mass.', 'Lawrence, Mass.', 'Haverhill, Mass.', 'Exeter, N.H.', 'Rockingham, N.H.', 'Dover, N.H.', 'North Berwick, Me.', 'Kennebunk, Me.', 'Portland, Me.', 'Reading, Mass.'}
ROWS = [(m, n, int(n in _P), 'MA' if 'Mass' in n else 'NH' if 'N.H.' in n else 'ME') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
def BP(b, p): return C(0, b + ' -' * 18 + ' ' + p)
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 8, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NB = ' No checked baggage.'
X, D = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri'
L1 = '{} {} {} {} {} - {} {}'                   # Boston .. Reading, R.H., Andover, Lawrence
T = [
('101', '101', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '1.30 - - 1.50 1.56 - 2.16 2.31 2.53 - 3.20 - - 4.05 4.25 f4.35 4.44 5.03 5.14 5.32')),
('81', '81', 'ex Sun', 'a', 'passenger', 'State of Maine', SRC + ' From New York by Worcester (Table 30).', C(7, '3.46 3.58 - c4.19 - - 4.43 - e5.05 5.14 5.26 d5.33 5.50')),
('83', '83', 'Sun', 'a', 'passenger', 'State of Maine', SRC + ' From New York by Worcester (Table 30).', C(7, '4.40 4.55 - c5.18 - - 5.40 - 5.59 6.05 6.18 c6.25 6.45')),
('2907', '2907', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '5.30 5.41 5.47 6.04 6.16 - 6.38 6.54 7.20 7.35 7.57 8.12 8.28 8.40')),
('105', '105', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '6.45 6.59 7.06 7.15 7.19 - 7.38 7.47')),
('107', '107', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '7.30 - - - - - - 8.07 8.22 - 8.42 - 8.57 9.13 9.28 h9.38 9.46 10.02 10.12 10.30')),
('109', '109', X, 'a', 'passenger', '', SRC + NX, C(0, '8.04 8.16 8.21 8.33 8.37 8.40')),
('11', '11', 'ex Sun', 'a', 'passenger', 'Kennebec', SRC, BP('8.45', '10.45')),
('113', '113', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '9.15 9.25 9.30 9.39 9.43 - 9.59 10.10 10.20')),
('115', '115', 'Mon,Tue,Wed,Thu,Fri', 'a', 'passenger', '', SRC, C(0, '9.55 10.05 10.10 10.20 10.25 - 10.46 10.54')),
('117', '117', X, 'a', 'passenger', '', SRC + NX, C(0, '10.40 10.50 10.55 11.06 11.10 11.13')),
('15', '15', 'ex Sun', 'a', 'passenger', 'Flying Yankee', SRC, BP('11.00', '1.00')),
('191', '191', 'Sat', 'a', 'passenger', '', SRC, C(0, '11.26 - 11.41 11.49 11.54 11.57')),
('119', '119', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '11.30 11.40 - 11.53 11.58 - 12.14 12.25 12.40 12.52 1.08 - 1.27 1.40')),
('123', '123', 'daily', 'p', 'passenger', '', SRC, C(0, '12.15 - - - - - - 12.53 1.06 - 1.28 - - 1.55 2.09 h2.19 2.26 2.41 2.50 3.10')),
('125', '125', 'Sat', 'p', 'passenger', '', SRC + NB, C(0, '12.25 12.34 - 12.45 12.50 - 1.09 1.18')),
('131', '131', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '12.40 12.56 1.06 1.19 1.24 1.26')),
('133', '133', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '1.30 1.39 - 1.51 1.57 - 2.13 2.22 2.35')),
('139', '139', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '2.28 2.39 2.45 2.55 2.59 - 3.17 3.26')),
('141', '141', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '2.55 - - - - - 3.25 3.33 3.52 4.26 4.44 5.01 5.18 5.28')),
('143', '143', D, 'p', 'passenger', '', SRC + NX, C(0, '3.00 3.13 3.21 3.33 3.37 3.40')),
('19', '19', 'ex Sun', 'p', 'passenger', 'Pine Tree', SRC, C(0, '3.30 - - - - - - - - - - - - - - - - 5.09 - 5.32')),
('145', '145', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '3.32 3.43 3.49 3.58 4.03 - 4.20 4.27')),
('147', '147', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '3.55 - - - - - - 4.33 4.47 - 5.13 - 5.26 5.50 6.07 6.17 6.25 6.40 6.50 7.10')),
('149', '149', X, 'p', 'passenger', '', SRC + NX + NB, C(0, '3.58 x4.07 x4.11 4.22 4.27 4.30')),
('151', '151', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '4.14 - - - - - 4.45 4.54 5.10 5.32 5.49 - e6.07 6.15')),
('153', '153', D, 'p', 'passenger', '', SRC + NX + NB, C(0, '4.16 - 4.32 4.44 4.49 4.52')),
('155', '155', 'ex Sun', 'p', 'passenger', '', SRC + NB, C(0, '4.17 4.31 4.38 4.48 4.53 4.57')),
('157', '157', D, 'p', 'passenger', '', SRC + NX + NB, C(0, '4.32 - - 4.56 5.01 - 5.19 5.26')),
('159', '159', X, 'p', 'passenger', '', SRC + ' Not on May 31, July 5, Sept. 6.' + NB, C(0, '4.35 - - 4.59 5.05 5.08')),
('161', '161', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '4.55 - - - 5.14 - 5.33 5.43 5.56')),
('167', '167', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '5.55 6.10 6.17 6.25 6.30 - 6.47 6.57 7.09')),
('25', '25', 'daily', 'p', 'passenger', '', SRC, C(0, '6.30 - - - - - - 7.04 7.16 - 7.35 - 7.46 7.56 - - - - z8.37 8.55')),
('169', '169', 'ex Sun', 'p', 'passenger', '', SRC + NB, C(0, '6.50 6.59 7.05 7.15 7.19 - 7.34 7.42')),
('171', '171', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '7.40 7.50 7.56 8.06 8.11 - 8.28 8.35 8.47')),
('27', '27', 'Sun,Mon,Tue,Wed,Thu,Fri', 'p', 'passenger', 'Penobscot', SRC + ' Daily except Saturday; first trip June 18.', BP('8.30', '10.45')),
('175', '175', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '8.40 8.50 8.58 9.10 9.15 - 9.32 9.42 9.53')),
('23', '23', 'daily', 'p', 'passenger', 'Gull', SRC + ' Daily June 19 to Sept. 4.', C(0, '9.30 - - - - - - - - - z10.34 - - 10.55 - - - - - 11.50')),
('177', '177', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '9.55 10.05 10.11 10.21 10.26 - 10.42 10.50 11.01')),
('183', '183', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '10.55 11.05 11.13 11.23 11.28 - 11.44 11.58 12.10')),
('1001', '1001', 'Sun', 'a', 'passenger', '', SRC + NB, BP('12.05', '2.30')),
('1013', '1013', 'Sun', 'a', 'passenger', '', SRC, C(0, '6.55 7.06 7.12 7.23 7.29 - 7.46 7.56 8.13 8.27 8.43 - 9.13 9.22')),
('1005', '1005', 'Sun', 'a', 'passenger', '', SRC, C(0, '8.10 - - - 8.30 - - 8.47 8.59 - 9.19 - - 9.39 9.58 e10.09 10.17 10.30 10.41 11.00')),
('1007', '1007', 'Sun', 'a', 'passenger', '', SRC, C(0, '9.30 9.42 9.49 9.57 10.02 - 10.18 10.26 10.39')),
('1043', '1043', 'Sun', 'p', 'passenger', '', SRC, C(0, '1.00 1.09 1.14 1.23 1.27 - 1.43 1.52')),
('1019', '1019', 'Sun', 'p', 'passenger', '', SRC, C(0, '2.30 2.40 2.45 2.54 2.59 - 3.14 3.21 3.34')),
('1023', '1023', 'Sun', 'p', 'passenger', '', SRC, C(0, '4.10 - - - 4.31 - 4.47 4.55 5.16 5.32 5.48 - 6.08 6.19')),
('1027', '1027', 'Sun', 'p', 'passenger', '', SRC, C(0, '5.10 - - - - - - 5.43 5.55 - 6.16 - - 6.40 6.58 f7.08 7.15 7.30 7.41 8.00')),
('1029', '1029', 'Sun', 'p', 'passenger', '', SRC, C(0, '6.55 7.05 7.11 7.21 7.25 - 7.42 7.53 8.04')),
('1035', '1035', 'Sun', 'p', 'passenger', '', SRC, C(0, '7.45 7.55 8.02 8.11 8.17 - 8.35 8.43 8.55')),
('1039', '1039', 'Sun', 'p', 'passenger', '', SRC, C(0, '10.30 10.41 10.46 10.58 11.03 - 11.21 11.30 11.43')),
('A1145', '1009', 'Sun', 'a', 'passenger', '', SRC + ' Additional train: Boston 11.45 a.m. for Reading Highlands, Sunday only; times between from the B&M April 1949 timetable (No. 1009, the same Boston departure).', C(0, '11.45 11.55 12.01 12.11 12.15 12.18')),
('A0355', '1021', 'Sun', 'p', 'passenger', '', SRC + ' Additional train: Boston 3.55 p.m. for Reading Highlands, Sunday only; times between from the B&M April 1949 timetable (No. 1021, the same Boston departure).', C(0, '3.55 4.05 4.11 4.19 4.24 4.27')),
('A0505', '163', 'ex Sun', 'p', 'passenger', '', SRC + ' Additional train: Boston 5.05 p.m. for Reading Highlands; times between from the B&M April 1949 timetable (No. 163, the same Boston departure). Workingmen\'s train; no checked baggage.', C(0, '5.05 5.17 5.26 5.38 5.44 5.47')),
('A0517', '1025', 'Sun', 'p', 'passenger', '', SRC + ' Additional train: Boston 5.17 p.m. for Reading Highlands, Sunday only; times between from the B&M April 1949 timetable (No. 1025, the same Boston departure).', C(0, '5.17 5.28 5.34 5.44 5.49 5.52')),
('A0520', '165', 'Mon,Tue,Wed,Thu,Fri', 'p', 'passenger', '', SRC + ' Additional train: Boston 5.20 p.m. for Reading Highlands, daily except Saturday and Sunday; times between from the B&M April 1949 timetable (No. 165, the same Boston departure).', C(0, '5.20 5.32 5.39 5.51 5.56 5.59')),
('A0855', '1037', 'Sun', 'p', 'passenger', '', SRC + ' Additional train: Boston 8.55 p.m. for Reading Highlands, Sunday only; times between from the B&M April 1949 timetable (No. 1037, the same Boston departure).', C(0, '8.55 9.05 9.13 9.23 9.28 9.31')),
]
