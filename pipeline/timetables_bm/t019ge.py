HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Lancaster - Whitefield - Woodsville, Sunday No. 6056 (on from Woodsville as No. 26).']
ROWS = [(0.0, 'Lancaster, N.H.', 1, 'NH'),
        (14.6, 'Whitefield, N.H.', 1, 'NH'),
        (25.9, 'Littleton and Bethlehem, N.H.', 1, 'NH'),
        (34.4, 'Sugar Hill, N.H.', 1, 'NH'),
        (36.4, 'Lisbon, N.H.', 1, 'NH'),
        (41.9, 'Bath, N.H.', 1, 'NH'),
        (46.4, 'Woodsville, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('6056', '6056', 'Sun', 'p', '2.55 3.30 3.52 f4.05 4.10 - 4.30', ' On to Concord and Boston as No. 26.'),
]
