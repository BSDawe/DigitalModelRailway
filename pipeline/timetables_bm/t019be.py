HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Berlin - Whitefield - Littleton - Woodsville. No. 72 on to White River Jct. (arr. 10.50 a.m.) and Boston (Table 22); No. 4308 on from Woodsville (t019e).']
ROWS = [(0.0, 'Berlin, N.H.', 1, 'NH'),
        (5.6, 'Gorham, N.H.', 1, 'NH'),
        (10.1, 'Randolph, N.H.', 1, 'NH'),
        (21.0, 'Jefferson, N.H.', 1, 'NH'),
        (28.6, 'Whitefield, N.H.', 1, 'NH'),
        (28.6, 'Whitefield, N.H.', 1, 'NH'),
        (39.9, 'Littleton and Bethlehem, N.H.', 1, 'NH'),
        (48.4, 'Sugar Hill, N.H.', 1, 'NH'),
        (50.4, 'Lisbon, N.H.', 1, 'NH'),
        (55.9, 'Bath, N.H.', 1, 'NH'),
        (60.4, 'Woodsville, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('72', '72', 'ex Sun', 'a', '7.10 7.20 7.31 7.52 8.08 8.15 8.40 8.55 9.00 9.10 9.20', ' On to White River Jct. and Boston (Table 22).'),
t('4308', '4308', 'ex Sun', 'p', '1.40 1.50 f2.01 2.22 2.38 2.45 3.10 3.25 3.30 3.40 3.50', ' On to Concord and Boston.'),
]
