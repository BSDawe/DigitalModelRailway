HEAD = ["# Boston & Maine Table 27, Worcester and Peterboro via Winchendon, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: † ex Sun; § Sun only; f flag.']
ROWS = [(0, 'Worcester, Mass.', 1, 'MA'),
        (15.9, 'Princeton, Mass.', 1, 'MA'),
        (20.0, 'Hubbardston, Mass.', 1, 'MA'),
        (26.2, 'Gardner, Mass.', 1, 'MA'),
        (26.2, 'Gardner, Mass.', 1, 'MA'),
        (27.2, 'Heywood, Mass.', 1, 'MA'),
        (36.0, 'Winchendon, Mass.', 1, 'MA'),
        (36.0, 'Winchendon, Mass.', 1, 'MA'),
        (45.4, 'East Jaffrey, N.H.', 1, 'NH'),
        (51.9, 'Peterboro, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 27, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('8159', '8159', 'Sun', 'a', '8.20 f8.56 9.05 9.17 9.21 9.24 9.45 9.53 10.18 10.35'),
t('8111', '8111', 'ex Sun', 'a', '8.00 8.38 8.48 9.00 9.15 9.18 9.39 9.53 10.20 10.38'),
]
