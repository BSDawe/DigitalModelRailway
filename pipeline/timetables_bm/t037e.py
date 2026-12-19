HEAD = ['# Boston & Maine Table 37, Manchester and Lawrence Branch, Manchester - Boston, Official Guide, May 1948, page 107 (April 25, 1948; Brendan\'s image).',
        '# EASTERN STANDARD TIME. Rail trains only; signs as the outbound file. No. 1502 starts at Derry; No. 1500 runs Manchester - Methuen without stops printed.',
        '# Boston arrivals marked □ (change at Lawrence) are other trains: Nos. 1500 and 1556 entered to Lawrence; No. 1502 (no □) runs through to Boston.']
_N = ['Manchester, N.H.', 'Derry, N.H.', 'Canobie Lake, N.H.', 'Salem, N.H.', 'Methuen, Mass.', 'Lawrence, Mass.', 'Boston, Mass.']
_M = [0, 11.2, 18.4, 20.2, 24.7, 27.2, 53.2]
_P = {'Lawrence, Mass.': 'MA', 'Methuen, Mass.': 'MA', 'Boston, Mass.': 'MA'}
ROWS = [(m, n, 1, _P.get(n, 'NH')) for m, n in zip(_M, _N)]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 37, April 25, 1948).'
NX = ' Not on May 31, June 17, July 5, Sept. 6, Oct. 12.'
def t(col, days, mer, cells, note=''): return (col, col, days, mer, 'passenger', '', SRC + note, cells)
T = [
t('1500', 'Tue,Wed,Thu,Fri,Sat', 'a', '5.40 - - - 6.05 6.13 -', NX + ' On to Boston 6.59 a.m., changing at Lawrence.'),
t('1502', 'daily', 'a', '- 6.10 6.24 6.29 6.37 6.45 7.40'),
t('1556', 'Sun', 'p', '6.55 7.17 7.32 7.37 7.47 7.55 -', ' On to Boston 8.50 p.m., changing at Lawrence.'),
]
