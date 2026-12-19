HEAD = ['# Boston & Maine Table 6, Boston to Troy, N.Y. (Fitchburg Division), Official Guide, May 1948, page 100 (table dated April 25, 1948; Brendan\'s image, 18 Dec 2026;',
        '# private repo scans/og1948_bm/). EASTERN STANDARD TIME. Miles as printed. Troy - Albany over the New York Central (Troy (N.Y.C.R.R.) lv.).',
        '# Signs: * daily; dagger daily except Sunday; section Sunday only; c daily except Saturday and Sunday; k Saturday only; d stops only to take passengers; e stops to leave',
        '# passengers; f on signal; g stops to leave passengers from Boston or Cambridge; z stops to leave from Boston; triangle will not run May 31, June 17, July 5, Sept. 6, Oct. 12',
        '# (so not Monday 5 July 1948: the table names the week\'s holiday); dot: no checked baggage west of Ayer. Trains "for Bellows Falls" (5501, 5503 Green Mountain, 5509 Monadnock,',
        '# 5511 and 5557 Mount Royal, 5551) leave this table at Fitchburg / South Ashburnham for the Cheshire line (another table). No. 5205 leaves at South Acton (Marlboro branch?).',
        '# No. 5609 (from Eagle Bridge) meets No. 57 at Troy: Troy - Albany 4.55 - 5.20 p.m. printed in both columns, entered once under No. 57.']
_R = [(0, 'Boston, Mass.', 1), (3.4, 'Cambridge, Mass.', 0), (7.4, 'Waverley, Mass.', 0), (9.9, 'Waltham, Mass.', 1), (16.7, 'Lincoln, Mass.', 0), (20.1, 'Concord, Mass.', 0),
      (21.9, 'West Concord, Mass.', 1), (25.1, 'South Acton, Mass.', 1), (26.8, 'West Acton, Mass.', 0), (31.5, 'Littleton, Mass.', 0), (36.1, 'Ayer, Mass.', 1),
      (39.4, 'Shirley, Mass.', 0), (45.3, 'North Leominster, Mass.', 0), (49.6, 'Fitchburg, Mass.', 1), (59.9, 'South Ashburnham, Mass.', 0), (64.7, 'Gardner, Mass.', 1),
      (70.5, 'Baldwinville, Mass.', 1), (81.9, 'Athol, Mass.', 1), (86.3, 'Orange, Mass.', 0), (97.3, 'Millers Falls, Mass.', 1), (105.6, 'Greenfield, Mass.', 1),
      (105.6, 'Greenfield, Mass.', 1), (118.6, 'Shelburne Falls, Mass.', 0), (142.4, 'North Adams, Mass.', 1), (147.0, 'Williamstown, Mass.', 0), (163.4, 'Hoosick Falls, N.Y.', 0),
      (167.6, 'Eagle Bridge, N.Y.', 1), (174.1, 'Johnsonville, N.Y.', 1), (190.4, 'Troy, N.Y.', 1), (190.4, 'Troy, N.Y.', 1), (196.6, 'Albany, N.Y.', 1)]
ROWS = [(m, n, p, n.split(', ')[1].replace('.', '').upper()[:2].replace('MA', 'MA')) for m, n, p in _R]
ROWS = [(m, n, p, 'MA' if 'Mass' in n else 'NY') for m, n, p in _R]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_R) - start - len(t)))
X = 'Tue,Wed,Thu,Fri,Sat'          # daily except Sunday, and not Monday 5 July (triangle)
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 6, April 25, 1948).'
BF = ' Train for Bellows Falls (on by the Cheshire line beyond this table).'
T = [
('51', '51', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '1.15 - - 1.33 - 1.48 1.53 2.00 - z2.09 2.23 - 2.43 2.56 - 3.27 3.34 3.55 4.04 4.21 4.39 5.05 5.24 6.20 6.31 6.59 7.07 7.18 7.50')),
('5501', '5501', 'ex Sun', 'a', 'passenger', '', SRC + BF, C(13, '3.25 3.44')),
('501', '501', 'ex Sun', 'a', 'passenger', '', SRC, C(0, '5.25 5.33 5.39 5.48 6.05 6.16 6.21 6.27 6.31 6.39 7.00 7.09 7.25 7.35')),
('503', '503', X, 'a', 'passenger', '', SRC + ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.', C(0, '7.03 7.11 7.18 7.23 7.45 7.53 7.57 8.03')),
('55', '55', 'ex Sun', 'a', 'passenger', '', SRC + ' Ends at Troy (Union Station); the Albany times in the table are the connecting New York Central train, No. 724 (NYC Table 86).', C(0, '7.30 7.38 - 7.48 - 8.02 - - - - 8.20 - - 8.40 - 9.07 9.15 9.36 9.43 9.58 10.10 10.28 10.48 11.36 11.45 12.06 f12.12 f12.21 12.50')),
('5609', '5609', 'daily', 'p', 'passenger', '', SRC + ' At Troy with No. 57; Troy - Albany by New York Central No. 706 (NYC Table 86).', C(26, '3.26 - 4.00')),
('5503', '5503', 'daily', 'a', 'passenger', 'Green Mountain', SRC + BF, C(0, '8.00 8.08 - 8.19 - - - 8.38 - - 8.53 - 9.06 9.17 f9.36')),
('57', '57', 'ex Sun', 'a', 'passenger', '', SRC + ' Ends at Troy (Union Station); the Albany times in the table are the connecting New York Central train, No. 706 (NYC Table 86).', C(0, '10.15 10.23 - 10.36 10.49 10.56 11.02 11.09 11.13 11.21 11.33 11.40 11.52 12.04 12.21 12.36 12.45 1.08 1.15 1.32 1.47 2.05 2.25 3.13 3.23 3.52 4.05 4.17 4.45')),
('507', '507', X, 'a', 'passenger', '', SRC + ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.', C(0, '11.20 11.28 11.36 11.41 11.55 12.00 12.04 12.10')),
('509', '509', 'Sat', 'p', 'passenger', '', SRC + ' No checked baggage.', C(0, '12.00 - 12.13 12.19 12.35 12.41 12.45 12.51')),
('511', '511', 'Sat', 'p', 'passenger', '', SRC, C(0, '12.27 12.35 12.43 12.48 1.04 1.10 1.14 1.19 1.23 1.31 1.39 1.45 1.54 2.01')),
('505', '505', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '2.00 2.08 - 2.19 2.28 2.36 - e2.43 - - 2.58 e3.04 f3.13 3.20')),
('59', '59', 'daily', 'p', 'passenger', 'Minute Man', SRC, C(0, '3.00 3.07 - - - - - - - - - - - 4.00 - 4.25 - 4.48 4.54 - 5.20 5.28 5.48 6.30 6.38 6.59 - - 7.35 7.50 8.15')),
('513', '513', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '3.20 3.28 3.37 3.43 3.57 4.07 4.12 4.18 4.21 4.30 4.43 4.49 5.02 5.10')),
('5509', '5509', 'daily', 'p', 'passenger', 'Monadnock', SRC + BF, C(0, '4.10 d4.18 - - - - - - - - 4.57 e5.02 - 5.15')),
('515', '515', 'Tue,Wed,Thu,Fri', 'p', 'passenger', '', SRC + ' Daily except Saturday and Sunday; not on May 31, June 17, July 5, Sept. 6, Oct. 12.', C(0, '4.14 - - - 4.38 4.44 4.48 4.54 4.57 5.06 5.14 - 5.30 5.38')),
('517', '517', 'Tue,Wed,Thu,Fri', 'p', 'passenger', '', SRC + ' Daily except Saturday and Sunday; not on May 31, June 17, July 5, Sept. 6, Oct. 12.', C(0, '4.22 4.30 4.40 4.48 - 5.10 - 5.18')),
('5205', '5205', 'ex Sun', 'p', 'passenger', '', SRC + ' No checked baggage. Leaves this table at South Acton.', C(0, '4.35 d4.43 - 4.53 5.09 5.14 5.18 5.24')),
('61', '61', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '5.05 5.13 - 5.22 5.33 5.40 - 5.47 5.51 5.57 6.08 g6.13 6.21 6.40 6.59 7.16 7.25 7.54 8.03 8.20 8.35')),
('5511', '5511', 'ex Sun', 'p', 'passenger', 'Mount Royal', SRC + BF, C(0, '6.45 6.53 - 7.02 - 7.15 - - - - 7.40 - - 7.58')),
('519', '519', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '8.45 8.53 - 9.03 9.20 9.26 9.30 9.35 g9.39 g9.46 9.54 - - 10.12')),
('63', '63', 'ex Sun', 'p', 'passenger', '', SRC + ' No checked baggage west of Ayer.', C(0, '10.15 - - - - 10.43 - - - - 11.15 - - 11.34 - 12.03 - e12.27 g12.34 - 1.02 1.50 - 3.10 e3.17 - - - 4.45')),
('523', '523', 'ex Sun', 'p', 'passenger', '', SRC, C(0, '10.45 10.53 11.02 11.07 11.26 11.32 11.36 11.41 e11.44 e11.51 11.58 e12.04 12.13 12.23')),
('5551', '5551', 'Sun', 'a', 'passenger', '', SRC + BF, C(13, '4.05 4.23')),
('65', '65', 'Sun', 'a', 'passenger', '', SRC, C(21, '5.50 6.10 7.00 7.09 7.36 7.43 - 8.20')),
('67', '67', 'Sun', 'a', 'passenger', '', SRC + ' Ends at Troy (Union Station); the Albany times in the table are the connecting New York Central train, No. 724 (NYC Table 86).', C(0, '7.10 7.18 - 7.33 e7.42 7.48 f7.52 7.58 f8.02 e8.09 8.23 e8.29 8.39 8.53 - 9.22 f9.30 9.48 9.55 f10.10 10.23 10.35 10.54 11.40 11.48 12.09 e12.15 f12.25 12.50')),
('5003', '5003', 'Sun', 'p', 'passenger', '', SRC, C(0, '12.30 12.38 - 12.48 1.00 1.06 1.10 1.16 1.20 1.27 1.35 1.41 1.50 2.00')),
('95', '95', 'Sun', 'p', 'passenger', '', SRC, C(0, '5.20 5.28 - 5.38 - 5.52 - 6.00 - - 6.15 - - 6.34 e6.52 7.02 7.09 7.30 7.38 7.54 8.08')),
('5005', '5005', 'Sun', 'p', 'passenger', '', SRC, C(0, '5.50 5.58 - 6.08 6.23 6.29 6.32 6.37 f6.41 f6.48 6.55 f7.01 f7.11 7.19')),
('5557', '5557', 'Sun', 'p', 'passenger', 'Mount Royal', SRC + BF, C(0, '7.05 7.13 - 7.23 - 7.37 - - - - 7.58 - - 8.16')),
('97', '97', 'Sun', 'p', 'passenger', '', SRC + ' No checked baggage west of Ayer.', C(0, '10.30 10.38 - 10.48 11.03 11.08 e11.11 11.16 e11.20 e11.27 11.36 - e11.53 12.07 - 12.31 - e12.56 g1.03 - 1.30 1.35 e1.54 2.34 e2.46 - - - 4.10')),
]
