HEAD = ["# Boston & Maine Table 27, Worcester and Peterboro via Winchendon, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: † ex Sun; § Sun only; f flag.']
ROWS = [(0.0, 'Peterboro, N.H.', 1, 'NH'),
        (6.5, 'East Jaffrey, N.H.', 1, 'NH'),
        (15.9, 'Winchendon, Mass.', 1, 'MA'),
        (15.9, 'Winchendon, Mass.', 1, 'MA'),
        (24.7, 'Heywood, Mass.', 1, 'MA'),
        (25.7, 'Gardner, Mass.', 1, 'MA'),
        (25.7, 'Gardner, Mass.', 1, 'MA'),
        (31.9, 'Hubbardston, Mass.', 1, 'MA'),
        (36.0, 'Princeton, Mass.', 1, 'MA'),
        (51.9, 'Worcester, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 27, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('8118', '8118', 'ex Sun', 'p', '1.05 1.29 1.52 2.05 2.26 2.30 2.40 2.52 3.00 3.40'),
t('8164', '8164', 'Sun', 'p', '3.35 3.54 4.17 4.30 4.50 4.55 4.55 f5.07 f5.15 5.50'),
]
