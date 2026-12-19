HEAD = ['# Boston & Maine Table 6, Troy, N.Y., to Boston (Fitchburg Division), Official Guide, May 1948, page 100 (table dated April 25, 1948; Brendan\'s image, 18 Dec 2026;',
        '# private repo scans/og1948_bm/). EASTERN STANDARD TIME. Miles as in the westbound table. Albany - Troy over the New York Central.',
        '# Signs as the westbound table; b stops to receive passengers for Cambridge or Boston only. Trains "from Bellows Falls" (5504 and 5502 Mount Royal, 5508, 5510 and 5512 Green',
        '# Mountain, 5550) join this table at South Ashburnham / Fitchburg from the Cheshire line. No. 5202 starts at South Acton (Marlboro branch?). No. 5606 (Troy - Eagle Bridge, on',
        '# toward Bennington) has the same Albany - Troy times as No. 58: entered once, under No. 58. No. 5606 runs Sundays to a slightly different time (Eagle Bridge 11.43).']
_N = ['Albany, N.Y.', 'Troy, N.Y.', 'Troy, N.Y.', 'Johnsonville, N.Y.', 'Eagle Bridge, N.Y.', 'Hoosick Falls, N.Y.', 'Williamstown, Mass.', 'North Adams, Mass.',
      'Shelburne Falls, Mass.', 'Greenfield, Mass.', 'Greenfield, Mass.', 'Millers Falls, Mass.', 'Orange, Mass.', 'Athol, Mass.', 'Baldwinville, Mass.', 'Gardner, Mass.',
      'South Ashburnham, Mass.', 'Fitchburg, Mass.', 'North Leominster, Mass.', 'Shirley, Mass.', 'Ayer, Mass.', 'Littleton, Mass.', 'West Acton, Mass.', 'South Acton, Mass.',
      'West Concord, Mass.', 'Concord, Mass.', 'Lincoln, Mass.', 'Waltham, Mass.', 'Waverley, Mass.', 'Cambridge, Mass.', 'Boston, Mass.']
_M = [196.6, 190.4, 190.4, 174.1, 167.6, 163.4, 147.0, 142.4, 118.6, 105.6, 105.6, 97.3, 86.3, 81.9, 70.5, 64.7, 59.9, 49.6, 45.3, 39.4, 36.1, 31.5, 26.8, 25.1, 21.9, 20.1,
      16.7, 9.9, 7.4, 3.4, 0]
_P = {'Albany, N.Y.', 'Troy, N.Y.', 'Eagle Bridge, N.Y.', 'Johnsonville, N.Y.', 'North Adams, Mass.', 'Greenfield, Mass.', 'Millers Falls, Mass.', 'Athol, Mass.', 'Baldwinville, Mass.',
      'Gardner, Mass.', 'Fitchburg, Mass.', 'Ayer, Mass.', 'South Acton, Mass.', 'West Concord, Mass.', 'Waltham, Mass.', 'Boston, Mass.'}
ROWS = [(m, n, int(n in _P), 'MA' if 'Mass' in n else 'NY') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
X = 'Tue,Wed,Thu,Fri,Sat'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 6, April 25, 1948).'
BF = ' Train from Bellows Falls (by the Cheshire line, beyond this table).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
T = [
('502', '502', 'ex Sun', 'a', 'passenger', '', SRC, C(17, '4.50 - 5.02 5.13 5.20 5.27 5.31 5.37 5.41 5.47 6.05 6.10 6.17 6.25')),
('506', '506', 'ex Sun', 'a', 'passenger', '', SRC, C(17, '5.35 5.42 5.52 5.59 6.07 6.16 6.20 6.25 6.30 6.36 6.54 7.01 7.09 7.17')),
('5202', '5202', 'ex Sun', 'a', 'passenger', '', SRC + ' No checked baggage. Joins this table at South Acton.', C(23, '6.42 6.47 6.52 6.59 7.15 7.20 7.27 7.35')),
('510', '510', 'ex Sun', 'a', 'passenger', '', SRC, C(17, '6.20 6.27 6.36 6.42 6.49 6.57 7.01 7.06 7.11 7.17 7.27 - 7.37 7.45')),
('508', '508', 'ex Sun', 'a', 'passenger', '', SRC, C(10, '5.15 5.31 5.51 6.01 6.20 6.30 6.40 6.58 7.05 d7.13 7.20 7.27 7.33 - - 7.43 - 7.57 - 8.07 8.15')),
('5504', '5504', 'ex Sun', 'a', 'passenger', 'Mount Royal', SRC + BF, C(16, '7.35 7.55 8.02 d8.10 8.16 - - 8.29 8.34 8.38 8.44 8.57 - 9.07 9.15')),
('52', '52', 'ex Sun', 'a', 'passenger', '', SRC, C(2, '4.40 - - 5.20 5.41 5.57 6.39 6.56 7.20 - 7.48 7.58 f8.17 8.30 - 8.58 - - 9.17 - - - - 9.38 - 9.55 - 10.06 10.15')),
('512', '512', X, 'a', 'passenger', '', SRC + NX, C(23, '10.30 10.35 10.39 10.45 11.00 11.04 11.12 11.20')),
('54', '54', 'ex Sun', 'a', 'passenger', '', SRC + ' Starts at Troy (Union Station); the Albany times in the table are the connecting New York Central train, No. 705 (NYC Table 86).', C(2, '6.50 7.22 7.34 7.43 8.14 8.27 9.17 9.34 10.00 f10.23 10.29 10.40 11.00 11.10 f11.19 11.38 - - 12.00 - - - - 12.21 - 12.37 - 12.47 12.55')),
('520', '520', 'ex Sun', 'p', 'passenger', '', SRC, C(17, '12.30 f12.37 f12.46 12.54 1.01 f1.07 1.11 1.16 1.20 1.26 1.37 - 1.47 1.55')),
('522', '522', X, 'p', 'passenger', '', SRC + NX, C(23, '2.25 2.30 2.34 2.40 2.55 2.59 3.07 3.15')),
('5508', '5508', 'ex Sun', 'p', 'passenger', '', SRC + BF, C(16, '2.15 2.32 2.40 2.51 3.03 - - 3.21 3.27 3.32 3.40 3.54 - 4.07 4.15')),
('5606', '5606', 'ex Sun', 'a', 'passenger', '', SRC + ' On from Eagle Bridge toward Bennington (another table); Albany - Troy by New York Central No. 711 (NYC Table 86).', C(2, '11.10 - 11.52')),
('58', '58', 'daily', 'p', 'passenger', 'Minute Man', SRC + ' Starts at Troy (Union Station); the Albany times in the table are the connecting New York Central train, No. 711 (NYC Table 86).', C(2, '12.00 - - 12.38 12.58 1.08 f1.45 2.02 2.05 - - 2.37 - 3.05 - 3.29 - - - - - - - - - - - 4.22 4.30')),
('5510', '5510', 'ex Sun', 'p', 'passenger', 'Green Mountain', SRC + BF, C(17, '5.01 - - 5.18 - - - - 5.38 - 5.56 - 6.06 6.15')),
('524', '524', X, 'p', 'passenger', '', SRC + NX, C(23, '6.00 6.05 6.09 6.15 6.28 6.39 6.47 6.55')),
('526', '526', 'ex Sun', 'p', 'passenger', '', SRC, C(17, '5.55 6.02 - 6.15 - - 6.29 f6.34 6.38 - 6.52 - 7.02 7.10')),
('60', '60', 'ex Sun', 'p', 'passenger', '', SRC, C(2, '1.20 1.48 2.09 2.19 2.47 3.00 3.45 4.02 4.20 4.38 4.57 5.06 5.26 5.40 - 6.07 6.14 - 6.48 - - 7.06 f7.11 7.18 - 7.36 - 7.47 7.55')),
('62', '62', 'ex Sun', 'p', 'passenger', '', SRC, C(2, '4.10 4.40 4.52 5.01 5.25 5.42 f6.20 6.38 7.05 - - 7.41 - 8.10 - 8.40 - - 9.05 - - - - - - - - 9.46 9.55')),
('5502', '5502', 'Sun', 'a', 'passenger', 'Mount Royal', SRC + BF, C(17, '6.30 6.37 - 6.51 - - 7.06 - 7.13 - 7.27 - 7.37 7.45')),
('5004', '5004', 'Sun', 'a', 'passenger', '', SRC, C(10, '6.10 f6.23 6.38 6.45 - 7.11 - 7.37 - - 7.55 - - 8.09 - 8.16 - 8.32 - 8.42 8.50')),
('5550', '5550', 'Sun', 'a', 'passenger', '', SRC + BF, C(16, '10.15 10.28')),
('64', '64', 'Sun', 'a', 'passenger', '', SRC, C(2, '6.30 - - 7.10 7.31 7.47 8.28 8.45 9.03 - 9.31 9.40 - 10.12 - 10.42 - - 11.00 - - 11.15 - 11.23 - 11.37 - 11.47 11.55')),
('5006', '5006', 'Sun', 'p', 'passenger', '', SRC, C(17, '2.00 2.07 - 2.22 2.28 - 2.38 2.43 2.47 2.53 3.05 - 3.15 3.23')),
('5606s', '5606', 'Sun', 'a', 'passenger', '', SRC + ' On from Eagle Bridge toward Bennington (another table); Albany - Troy by New York Central No. 711 (NYC Table 86).', C(2, '11.10 - 11.43')),
('5008', '5008', 'Sun', 'p', 'passenger', '', SRC, C(17, '4.05 4.12 4.20 4.28 4.35 - 4.44 4.49 4.54 5.00 5.12 5.18 5.25 5.33')),
('5512', '5512', 'Sun', 'p', 'passenger', 'Green Mountain', SRC + BF, C(17, '4.51 - - - - - - - - - 5.37 - 5.47 5.55')),
('68', '68', 'Sun', 'p', 'passenger', '', SRC, C(2, '1.50 - f2.23 2.30 2.53 3.04 f3.45 4.02 4.20 f4.35 4.53 5.02 5.22 5.33 d5.42 6.03 - b6.18 6.24 - 6.35 6.39 6.44 6.48 - 7.02 - 7.12 7.20')),
('66', '66', 'Sun', 'p', 'passenger', '', SRC, C(2, '4.10 4.34 4.55 5.05 5.28 5.42 f6.20 6.38 7.05 - f7.36 7.45 - 8.15 - 8.40 - - 9.00 - - - - - - 9.32 - 9.42 9.50')),
]
