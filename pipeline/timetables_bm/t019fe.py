HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Fabyan / Bretton Woods - Whitefield - Woodsville: No. 70 North Wind (to New York; Mon - Fri and Sundays: g and § columns), No. 76 Night White Mountains',
        '# Express (Sundays July 11 - Aug. 29, also July 5 and Sept. 6).']
ROWS = [(0.0, 'Fabyan-Bretton Woods, N.H.', 1, 'NH'),
        (14.5, 'Whitefield, N.H.', 1, 'NH'),
        (14.5, 'Whitefield, N.H.', 1, 'NH'),
        (25.8, 'Littleton and Bethlehem, N.H.', 1, 'NH'),
        (34.3, 'Sugar Hill, N.H.', 1, 'NH'),
        (36.3, 'Lisbon, N.H.', 1, 'NH'),
        (41.8, 'Bath, N.H.', 1, 'NH'),
        (46.3, 'Woodsville, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('70', '70', 'Sun,Mon,Tue,Wed,Thu,Fri', 'p', '12.20 12.50 12.50 1.10 1.25 - - 1.45', '', 'North Wind'),
t('76', '76', 'Sun,Mon', 'p', '8.30 8.57 9.05 9.32 9.48 - - 10.13', '', 'Night White Mountains Express'),
]
