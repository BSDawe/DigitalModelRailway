HEAD = ['# Boston & Maine Table 12, Hamilton and Wenham - Boston local trains, Official Guide, May 1948, page 103 (April 25, 1948; Brendan\'s image, 18 Dec 2026).',
        '# EASTERN STANDARD TIME. Signs as the outbound table; e stops on signal daily except Saturday and Sunday; p stops Saturday only (entered). The Danvers trains (24xx) are',
        '# in bm_t014.']
_N = ['Hamilton and Wenham, Mass.', 'Beverly, Mass.', 'Salem, Mass.', 'Swampscott, Mass.', 'Lynn, Mass.', 'Chelsea, Mass.', 'Boston, Mass.']
_M = [22.7, 18.3, 16.3, 12.8, 11.6, 4.6, 0]
ROWS = [(m, n, 1, 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 12, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
NB = ' No checked baggage.'
X, D, MF = 'Tue,Wed,Thu,Fri,Sat', 'Tue,Wed,Thu,Fri', 'Mon,Tue,Wed,Thu,Fri'
def t(c, d, m, st, s, note=''): return (c, c, d, m, 'passenger', '', SRC + note, C(st, s))
T = [
t('2500', 'ex Sun', 'a', 1, '5.27 5.32 5.38 5.43 5.55 6.09'),
t('2204', X, 'a', 3, '6.45 6.49 - 7.08', NX + NB),
t('2504', 'ex Sun', 'a', 1, '6.44 6.50 - 7.02 - 7.19', NB),
t('2206', 'ex Sun', 'a', 3, '7.15 7.20 - 7.38'),
t('2506', X, 'a', 1, '7.11 7.17 - - - 7.43', NX + NB),
t('216', X, 'a', 0, '7.05 7.15 7.22 7.29 7.34 - 7.52', NX + NB),
t('2208', D, 'a', 4, '7.47 - 8.04', NX + NB),
t('2510', 'ex Sun', 'a', 1, '7.48 7.54 8.00 8.05 - 8.23'),
t('2514', X, 'a', 1, '8.35 8.40 - 8.49 - 9.06', NX),
t('2210', MF, 'a', 3, '9.24 9.29 9.40 9.49'),
t('2516', 'ex Sun', 'a', 1, '9.44 9.50 9.56 10.00 - 10.18'),
t('228', 'ex Sun', 'a', 1, '11.14 11.19 11.26 11.30 p11.38 11.47'),
t('2214', 'ex Sun', 'a', 3, '11.53 11.57 - 12.14'),
t('2520', 'ex Sun', 'p', 1, '12.00 12.06 12.12 12.18 - 12.36'),
t('2526', 'ex Sun', 'p', 1, '12.54 1.00 1.06 1.13 - 1.30'),
t('2528', 'daily', 'p', 1, '2.13 2.18 2.23 2.33 - 2.50'),
t('2534', 'ex Sun', 'p', 1, '3.30 3.35 3.41 3.46 3.56 4.07'),
t('2220', D, 'p', 3, '4.07 4.11 4.24 4.36', NX + NB),
t('2536', 'ex Sun', 'p', 1, '4.40 4.50 4.58 5.05 e5.15 5.27'),
t('2538', 'ex Sun', 'p', 1, '6.03 6.09 6.15 6.21 - 6.40'),
t('2544', 'ex Sun', 'p', 1, '8.01 8.07 8.13 8.19 - 8.36'),
t('2546', 'ex Sun', 'p', 1, '9.51 9.56 10.01 10.05 10.14 10.24'),
t('2550', 'Sun', 'a', 1, '6.17 6.22 6.29 6.34 6.44 6.55'),
t('2556', 'Sun', 'a', 1, '9.35 9.40 - 9.48 - 10.05'),
t('2004', 'Sun', 'a', 1, '10.15 10.20 10.26 10.29 10.39 10.49'),
t('2558', 'Sun', 'a', 1, '11.36 11.42 - 11.52 - 12.09'),
t('2560', 'Sun', 'p', 1, '12.30 12.37 12.42 12.47 - 1.05'),
t('2564', 'Sun', 'p', 1, '3.48 3.54 - 4.04 - 4.21'),
t('2562', 'Sun', 'p', 1, '4.52 4.57 5.03 5.06 - 5.23'),
t('2566', 'Sun', 'p', 1, '6.00 6.06 6.12 6.18 - 6.36'),
t('2568', 'Sun', 'p', 1, '7.15 7.22 - 7.33 - 7.52'),
t('2570', 'Sun', 'p', 1, '9.26 9.32 9.38 9.43 - 10.02'),
]
