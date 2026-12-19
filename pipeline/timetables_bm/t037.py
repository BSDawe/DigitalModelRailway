HEAD = ['# Boston & Maine Table 37, Manchester and Lawrence Branch, Official Guide, May 1948, page 107 (April 25, 1948; Brendan\'s image, private repo scans/og1948_bm/).',
        '# EASTERN STANDARD TIME. Rail trains only (the bus columns left out). □ change trains at Lawrence: the Boston - Lawrence legs are other trains (Table 8), so these',
        '# trains are entered Lawrence - Manchester. Signs: † ex Sun; § Sun only; h will not run May 31, June 17, July 5, Sept. 6, Oct. 12 (not Monday).',
        '# Manchester: the railroad station (the B&M Terminal is the bus stop). No. 1500 (Manchester 5.40, Methuen 6.05) prints no times between: read as running non-stop.',
        '# No. 1502 starts at Derry (6.10 a.m.; the Manchester time in the row below belongs to the bus beside it).']
_N = ['Lawrence, Mass.', 'Methuen, Mass.', 'Salem, N.H.', 'Canobie Lake, N.H.', 'Derry, N.H.', 'Manchester, N.H.']
_M = [26.0, 28.5, 33.0, 34.8, 42.0, 53.2]
_P = {'Lawrence, Mass.': 'MA', 'Methuen, Mass.': 'MA'}
ROWS = [(m, n, 1, _P.get(n, 'NH')) for m, n in zip(_M, _N)]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 37, April 25, 1948).'
def t(col, days, mer, cells, note=''): return (col, col, days, mer, 'passenger', '', SRC + note, cells)
T = [
t('1511', 'ex Sun', 'p', '5.00 5.10 5.18 5.23 5.40 6.00', ' From Boston 4.14 p.m., changing at Lawrence.'),
t('1557', 'Sun', 'p', '5.00 5.09 5.18 5.23 5.39 6.00', ' From Boston 4.10 p.m., changing at Lawrence.'),
]
