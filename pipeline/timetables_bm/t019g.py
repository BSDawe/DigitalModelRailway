HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Woodsville - Whitefield - Lancaster, Sunday No. 6051 (with the Alouette at Woodsville). Lancaster mile as printed (by Whitefield).']
ROWS = [(166.9, 'Woodsville, N.H.', 1, 'NH'),
        (171.4, 'Bath, N.H.', 1, 'NH'),
        (176.9, 'Lisbon, N.H.', 1, 'NH'),
        (178.9, 'Sugar Hill, N.H.', 1, 'NH'),
        (187.4, 'Littleton and Bethlehem, N.H.', 1, 'NH'),
        (198.7, 'Whitefield, N.H.', 1, 'NH'),
        (213.3, 'Lancaster, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('6051', '6051', 'Sun', 'p', '12.40 - 1.01 f1.06 1.28 1.50 2.25'),
]
