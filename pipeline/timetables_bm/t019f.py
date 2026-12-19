HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Woodsville - Whitefield - Bretton Woods / Fabyan: the New York trains of the Connecticut River line (Table 16): No. 71 Night White Mountains Express (leaves New York',
        '# Fridays July 2 - Sept. 3: here Saturday), No. 75 North Wind (leaves New York except Sundays, June 21 - Sept. 10: here Mon - Sat).']
ROWS = [(166.9, 'Woodsville, N.H.', 1, 'NH'),
        (171.4, 'Bath, N.H.', 1, 'NH'),
        (176.9, 'Lisbon, N.H.', 1, 'NH'),
        (178.9, 'Sugar Hill, N.H.', 1, 'NH'),
        (187.4, 'Littleton and Bethlehem, N.H.', 1, 'NH'),
        (198.7, 'Whitefield, N.H.', 1, 'NH'),
        (198.7, 'Whitefield, N.H.', 1, 'NH'),
        (213.2, 'Fabyan-Bretton Woods, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('71', '71', 'Sat', 'a', '5.20 - - 5.45 6.05 6.30 6.30 7.00', '', 'Night White Mountains Express'),
t('75', '75', 'Mon,Tue,Wed,Thu,Fri,Sat', 'p', '3.55 - - 4.19 4.37 4.57 5.00 5.30', '', 'North Wind'),
]
