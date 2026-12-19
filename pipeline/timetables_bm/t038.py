HEAD = ['# Boston & Maine Table 38, Portsmouth Branch (Concord - Manchester - Portsmouth), Official Guide, May 1948, page 107 (April 25, 1948; Brendan\'s image).',
        '# EASTERN STANDARD TIME. Signs: † ex Sun. Miles from Manchester as printed (Concord - Manchester 17.7 from Table 7). No. 3600\'s Concord time (5.10 a.m., 82 min',
        '# to Manchester) and No. 3605\'s (Concord 9.30 p.m., 3 1/2 hours after Manchester) read as connections: those trains are entered from / to Manchester.',
        '# Both directions: outbound Concord - Portsmouth, inbound (file t038e).']
_N = ['Concord, N.H.', 'Manchester, N.H.', 'Candia, N.H.', 'Raymond, N.H.', 'Epping, N.H.', 'Rockingham, N.H.', 'Rockingham, N.H.', 'Greenland, N.H.', 'Portsmouth, N.H.']
_M = [0, 17.7, 29.0, 35.2, 40.9, 48.2, 48.2, 54.2, 58.1]
ROWS = [(m, n, 1, 'NH') for m, n in zip(_M, _N)]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 38, April 25, 1948).'
def t(col, days, mer, cells, note=''): return (col, col, days, mer, 'passenger', '', SRC + note, cells)
T = [
t('3600', 'ex Sun', 'a', '- 6.32 7.00 7.14 7.27 7.42 8.15 8.30 8.43', ' Connection from Concord 5.10 a.m.'),
t('3604', 'ex Sun', 'p', '2.55 3.28 3.55 4.09 4.22 4.36 5.02 5.17 5.30'),
]
