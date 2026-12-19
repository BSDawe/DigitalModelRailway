HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Woodsville - Littleton - Whitefield - Berlin. No. 77: Jefferson (■, a bus time) and Randolph (unclear sign) left out. Whitefield - Groveton: buses except Sunday Nos. 6051 / 6056.']
ROWS = [(166.9, 'Woodsville, N.H.', 1, 'NH'),
        (171.4, 'Bath, N.H.', 1, 'NH'),
        (176.9, 'Lisbon, N.H.', 1, 'NH'),
        (178.9, 'Sugar Hill, N.H.', 1, 'NH'),
        (187.4, 'Littleton and Bethlehem, N.H.', 1, 'NH'),
        (198.7, 'Whitefield, N.H.', 1, 'NH'),
        (198.7, 'Whitefield, N.H.', 1, 'NH'),
        (206.3, 'Jefferson, N.H.', 1, 'NH'),
        (217.2, 'Randolph, N.H.', 1, 'NH'),
        (221.7, 'Gorham, N.H.', 1, 'NH'),
        (227.3, 'Berlin, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('77', '77', 'ex Sun', 'p', '4.50 5.00 5.11 5.16 5.35 5.55 6.00 - - 6.53 7.05'),
t('4301', '4301', 'ex Sun', 'a', '8.10 8.20 8.31 8.36 9.05 9.25 9.40 9.59 - 10.33 10.45'),
]
