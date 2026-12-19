HEAD = ['# Trains also in Table 12 end here at Beverly (on to Boston in Table 12, joined by number) (Version 432).',
        '# Boston & Maine Table 36, Gloucester Branch, Rockport - Boston, Official Guide, May 1948, page 107 (April 25, 1948; Brendan\'s image, private repo scans/og1948_bm/).',
        '# EASTERN STANDARD TIME. Signs as the outbound file; e stops to discharge. No. 2508 does not call at Beverly. No. 2506: h (and read ex Sun, the dagger unclear);',
        '# No. 2514 Gloucester read 8.11 (blurred). No. 2528 is printed in both the weekday (ex Sun) and Sunday sections: entered once, daily.']
_N = ['Rockport, Mass.', 'Gloucester, Mass.', 'Manchester, Mass.', 'Beverly Farms, Mass.', 'Beverly, Mass.', 'Boston, Mass.']
_M = [0, 3.7, 10.0, 12.4, 17.0, 35.3]
ROWS = [(m, n, 1, 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 36, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
XS, TF, TS = 'ex Sun', 'Tue,Wed,Thu,Fri', 'Tue,Wed,Thu,Fri,Sat'
def t(col, days, mer, cells, note=''): return (col, col, days, mer, 'passenger', '', SRC + note, cells)
T = [
t('2500', XS, 'a', '4.51 4.59 5.10 5.15 5.27 -'), t('2504', XS, 'a', '6.04 6.13 6.25 6.31 6.44 -'), t('2506', TS, 'a', '6.31 6.39 6.50 6.56 7.11 -', NX),
t('2508', TF, 'a', '6.54 7.01 7.11 7.17 - 7.56', NX), t('2510', XS, 'a', '7.11 7.19 7.30 7.36 7.48 -'), t('2514', TS, 'a', '8.03 8.11 8.21 8.26 8.35 -', NX),
t('2516', XS, 'a', '9.06 9.15 9.26 9.31 9.44 -'), t('2520', XS, 'a', '11.26 11.34 11.46 11.50 12.00 -'), t('2526', XS, 'p', '12.13 12.24 12.38 12.44 12.54 -'),
t('2528', 'daily', 'p', '1.38 1.47 1.59 2.04 2.13 -'), t('2534', XS, 'p', '2.58 3.05 3.13 3.18 3.30 -'), t('2536', XS, 'p', '3.53 4.06 4.19 4.24 4.40 -'),
t('2538', XS, 'p', '5.22 5.32 5.45 5.51 6.03 -'), t('2544', XS, 'p', '7.23 7.35 7.47 7.52 8.01 -'), t('2546', XS, 'p', '9.18 9.26 9.36 9.41 9.51 -'),
t('2550', 'Sun', 'a', '5.42 5.51 6.02 6.07 6.17 -'), t('2556', 'Sun', 'a', '9.00 9.08 9.19 9.23 9.35 -'), t('2558', 'Sun', 'a', '11.05 11.13 11.22 11.26 11.36 -'),
t('2560', 'Sun', 'a', '11.55 12.03 12.15 12.20 12.30 -'), t('2564', 'Sun', 'p', '3.13 3.21 3.31 3.36 3.48 -'), t('2562', 'Sun', 'p', '4.20 4.28 4.38 4.43 4.52 -'),
t('2566', 'Sun', 'p', '5.20 5.29 5.42 5.48 6.00 -'), t('2568', 'Sun', 'p', '6.42 6.50 7.01 7.07 7.15 -'), t('2570', 'Sun', 'p', '8.50 8.58 9.09 e9.14 9.26 -'),
]
