HEAD = ['# Boston & Maine Table 36, Gloucester Branch, Official Guide, May 1948, page 107 (April 25, 1948; Brendan\'s image, private repo scans/og1948_bm/p107_t36_gloucester.png).',
        '# EASTERN STANDARD TIME. Boston - Beverly via Salem (18.3 mi; the stations between are in Table 12). Signs: † ex Sun; § Sun only; a daily ex Sat and Sun; k Sat only;',
        '# h will not run May 31, June 17, July 5, Sept. 6, Oct. 12 (names the week\'s holiday: not Monday); f flag stop. No. 2535 does not call at Beverly.']
_N = ['Boston, Mass.', 'Beverly, Mass.', 'Beverly Farms, Mass.', 'Manchester, Mass.', 'Gloucester, Mass.', 'Rockport, Mass.']
_M = [0, 18.3, 22.9, 25.3, 31.6, 35.3]
ROWS = [(m, n, 1, 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 36, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
XS, MF, TF, TS = 'ex Sun', 'Mon,Tue,Wed,Thu,Fri', 'Tue,Wed,Thu,Fri', 'Tue,Wed,Thu,Fri,Sat'
def t(col, days, mer, cells, note=''): return (col, col.rstrip('s'), days, mer, 'passenger', '', SRC + note, cells)
T = [
t('2501', XS, 'a', '4.35 5.41 5.52 5.58 6.21 6.29'), t('2505', TF, 'a', '5.55 6.49 7.01 7.09 7.25 7.33', NX), t('2509', XS, 'a', '7.19 8.08 8.18 8.27 8.40 8.48'),
t('2515', XS, 'a', '8.45 9.30 9.39 9.44 9.59 10.07'), t('2517', MF, 'a', '10.45 11.28 11.37 11.44 11.59 12.07'), t('2519', 'Sat', 'a', '11.25 11.57 12.09 12.17 12.31 12.39'),
t('2521', 'Sat', 'p', '12.15 12.43 12.51 12.57 1.10 1.18'), t('2525', XS, 'p', '12.45 1.31 1.41 1.47 2.02 2.10'), t('2527', XS, 'p', '1.45 2.24 2.32 2.37 2.50 2.58'),
t('2529', 'Sat', 'p', '2.45 3.22 3.30 3.34 3.45 3.53'), t('2531', MF, 'p', '3.30 3.59 4.10 4.15 4.30 4.38'), t('2535', TF, 'p', '3.58 - 4.33 4.39 4.51 4.59', NX),
t('2537', TS, 'p', '4.03 4.43 4.54 4.59 5.12 5.20', NX), t('2539', XS, 'p', '4.33 5.04 5.15 5.21 5.34 5.42'), t('2541', XS, 'p', '5.25 6.01 6.12 6.17 6.29 6.37'),
t('2545', XS, 'p', '6.55 7.34 7.44 7.49 7.59 8.07'), t('2547', XS, 'p', '8.45 9.27 9.37 9.43 9.56 10.06'), t('2549', 'daily', 'p', '10.55 11.31 11.42 11.47 11.59 12.07'),
t('2555', 'Sun', 'a', '7.00 7.49 8.00 8.05 8.22 8.30'), t('2557', 'Sun', 'a', '9.25 10.02 10.11 10.15 10.28 10.36'), t('2559', 'Sun', 'a', '11.30 12.07 12.17 12.22 12.35 12.43'),
t('2561', 'Sun', 'p', '1.45 2.18 2.26 2.31 2.41 2.49'), t('2563', 'Sun', 'p', '2.45 3.18 3.28 3.32 3.42 3.50'), t('2565', 'Sun', 'p', '3.45 4.22 4.30 4.35 4.47 4.55'),
t('2567', 'Sun', 'p', '4.45 5.22 f5.32 5.37 5.48 5.54'), t('2569', 'Sun', 'p', '7.10 7.51 8.01 8.06 8.17 8.24'),
]
