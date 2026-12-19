HEAD = ['# Boston & Maine Table 38, Portsmouth Branch, Portsmouth - Manchester - Concord, Official Guide, May 1948, page 107 (April 25, 1948; Brendan\'s image).',
        '# EASTERN STANDARD TIME. Signs: † ex Sun; f flag stop (Candia, No. 3605). No. 3605 entered to Manchester (its Concord time, 9.30 p.m., a connection).']
_N = ['Portsmouth, N.H.', 'Greenland, N.H.', 'Rockingham, N.H.', 'Rockingham, N.H.', 'Epping, N.H.', 'Raymond, N.H.', 'Candia, N.H.', 'Manchester, N.H.', 'Concord, N.H.']
_M = [0, 3.9, 9.9, 9.9, 17.2, 22.9, 29.1, 40.4, 58.1]
ROWS = [(m, n, 1, 'NH') for m, n in zip(_M, _N)]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 38, April 25, 1948).'
def t(col, days, mer, cells, note=''): return (col, col, days, mer, 'passenger', '', SRC + note, cells)
T = [
t('3601', 'ex Sun', 'a', '7.10 7.20 7.34 8.15 8.28 8.40 8.54 9.19 9.50'),
t('3605', 'ex Sun', 'p', '4.12 4.22 4.33 5.01 5.15 5.26 f5.38 6.02 -', ' Connection on to Concord, 9.30 p.m.'),
]
