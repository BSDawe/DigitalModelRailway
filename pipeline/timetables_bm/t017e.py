HEAD = ['# Boston & Maine Table 17, additional service Greenfield - Northampton - Springfield, Official Guide, May 1948, page 104 (April 25, 1948; Brendan\'s image, 18 Dec 2026).',
        '# EASTERN STANDARD TIME. Signs as the outbound table.']
_N = ['Greenfield, Mass.', 'South Deerfield, Mass.', 'Whately, Mass.', 'North Hatfield, Mass.', 'Northampton, Mass.', 'Northampton, Mass.', 'Mount Tom, Mass.', 'Holyoke, Mass.',
      'Willimansett, Mass.', 'Chicopee, Mass.', 'Brightwood, Mass.', 'Springfield, Mass.']
_M = [36.1, 28.4, 26.2, 23.8, 17.1, 17.1, 14.7, 7.9, 6.9, 3.4, 2.0, 0]
_P = {'Springfield, Mass.', 'Chicopee, Mass.', 'Holyoke, Mass.', 'Northampton, Mass.', 'South Deerfield, Mass.', 'Greenfield, Mass.'}
ROWS = [(m, n, int(n in _P), 'MA') for m, n in zip(_M, _N)]
DIR = 'down'
def C(start, s):
    t = s.split(); return ' '.join(['-'] * start + t + ['-'] * (len(_N) - start - len(t)))
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 17, April 25, 1948).'
def t(c, d, m, st, s): return (c, c, d, m, 'passenger', '', SRC, C(st, s))
N = 5          # Northampton (leave)
T = [
t('704', 'ex Sun', 'a', N, '4.50 f4.53 5.06 f5.09 5.14 5.19 5.27'),
t('706', 'ex Sun', 'a', N, '5.55 - 6.11 6.14 6.19 6.22 6.30'),
t('78', 'ex Sun', 'a', 0, '5.45 5.58 f6.02 6.06 6.17 6.23 6.27 6.39 6.41 - - 7.00'),
t('710', 'ex Sun', 'a', 0, '6.45 6.56 - - 7.10 7.10 - 7.25 - - 7.34 7.40'),
t('720', 'ex Sun', 'a', 0, '8.00 8.23 f8.26 - 8.42 8.42 - 8.55 - - - 9.08'),
t('714', 'ex Sun', 'a', N, '10.05 - 10.17 - - - 10.30'),
t('716', 'ex Sun', 'p', N, '12.00 f12.04 12.15 f12.18 12.25 f12.29 12.35'),
t('718', 'Sat', 'p', N, '12.50 - 1.05 - - - 1.20'),
t('724', 'ex Sun', 'p', 0, '3.10 3.32 - f3.39 3.50 3.50 3.54 4.06 4.09 4.14 4.18 4.25'),
t('726', 'ex Sun', 'p', N, '5.45 - 6.02 - - - 6.25'),
t('730', 'ex Sun', 'p', N, '9.23 - 9.43 - - - 9.58'),
t('708', 'Sun', 'a', N, '5.40 - 5.54 5.57 6.01 6.04 6.10'),
t('7064', 'Sun', 'a', N, '8.55 - 9.07 - - - 9.24'),
t('7050', 'Sun', 'a', 0, '10.35 10.57 - - 11.13 11.13 - 11.26 - - - 11.40'),
t('7066', 'Sun', 'p', N, '12.10 - 12.23 - - - 12.40'),
t('7068', 'Sun', 'p', 0, '3.10 f3.32 - - 3.47 3.47 - 4.02 - - - 4.17'),
t('7054', 'Sun', 'p', 0, '4.15 - - - 4.43 4.43 - 4.58 - - - 5.15'),
t('7058', 'Sun', 'p', N, '6.55 - 7.09 f7.11 f7.17 f7.20 7.25'),
t('7056', 'Sun', 'p', 0, '8.25 8.37 - - 8.52 8.52 - 9.06 - - - 9.25'),
]
