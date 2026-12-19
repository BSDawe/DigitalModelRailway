HEAD = ['# Boston & Maine Table 17, additional service between Springfield, Northampton and Greenfield (Connecticut River line), Official Guide, May 1948, page 104 (April 25,',
        '# 1948; Brendan\'s image, 18 Dec 2026; private repo scans/og1948_bm/). EASTERN STANDARD TIME. Signs: * daily; dagger daily except Sunday; section Sunday only; k Saturday',
        '# only; f on signal; sharp stops to leave passengers; r regular stop week-days, on signal Sundays (entered).']
_N = ['Springfield, Mass.', 'Brightwood, Mass.', 'Chicopee, Mass.', 'Willimansett, Mass.', 'Holyoke, Mass.', 'Mount Tom, Mass.', 'Northampton, Mass.', 'Northampton, Mass.',
      'North Hatfield, Mass.', 'Whately, Mass.', 'South Deerfield, Mass.', 'Greenfield, Mass.']
_M = [0, 2.0, 3.4, 6.9, 7.9, 14.7, 17.1, 17.1, 23.8, 26.2, 28.4, 36.1]
_P = {'Springfield, Mass.', 'Chicopee, Mass.', 'Holyoke, Mass.', 'Northampton, Mass.', 'South Deerfield, Mass.', 'Greenfield, Mass.'}
ROWS = [(m, n, int(n in _P), 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 17, April 25, 1948).'
def t(c, d, m, s): return (c, c, d, m, 'passenger', '', SRC, C(0, s))
T = [
t('705', 'ex Sun', 'a', '6.00 6.04 6.08 6.15 6.23 f6.34 6.38 6.41 - - 6.57 7.10'),
t('707', 'ex Sun', 'a', '7.00 7.04 7.09 7.15 7.21 - 7.34'),
t('709', 'ex Sun', 'a', '9.21 - - - 9.34 - 9.46'),
t('711', 'Sat', 'a', '11.20 11.24 11.28 11.33 11.38 - 11.55'),
t('715', 'ex Sun', 'p', '12.55 - f1.02 - 1.10 - 1.25 1.25 f1.36 - 1.43 1.55'),
t('719', 'ex Sun', 'p', '4.10 4.14 4.18 4.23 4.29 4.40 4.47 4.47 f4.57 5.01 5.05 5.18'),
t('721', 'ex Sun', 'p', '4.45 - - - 5.00 - 5.15'),
t('723', 'daily', 'p', '5.35 r5.39 r5.43 r5.49 5.53 r6.04 6.08'),
t('725', 'ex Sun', 'p', '8.25 - - - 8.38 - 8.53'),
t('729', 'daily', 'p', '10.45 - - 10.56 11.01 - 11.17'),
t('7053', 'Sun', 'a', '7.45 - - - 8.02 - 8.20 8.30 - - f8.46 8.58'),
t('7057', 'Sun', 'a', '10.00 - - - 10.13 - 10.25'),
t('7065', 'Sun', 'p', '12.55 - - - 1.13 - 1.28 1.28 - - f1.43 1.55'),
t('7067', 'Sun', 'p', '4.53 - - - 5.10 - 5.25'),
t('7063', 'Sun', 'p', '6.30 - - - 6.45 - 7.00 7.00 - - 7.15 7.35'),
t('7061', 'Sun', 'p', '9.45 - - - 9.58 - 10.12 10.12 - - 10.27 10.38'),
]
