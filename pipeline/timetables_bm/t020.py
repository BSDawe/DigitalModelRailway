HEAD = ["# Boston & Maine Table 20, Ashuelot Branch, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: † ex Sun; § Sun only; f flag. No. 7302 is printed in both the weekday and Sunday columns: entered once, daily. No. 7305 Westport read f5.25.']
ROWS = [(0, 'East Northfield, Mass.', 1, 'MA'),
        (4.8, 'Hinsdale, N.H.', 1, 'NH'),
        (8.3, 'Ashuelot, N.H.', 1, 'NH'),
        (10.5, 'Winchester, N.H.', 1, 'NH'),
        (15.9, 'Westport, N.H.', 1, 'NH'),
        (18.5, 'West Swanzey, N.H.', 1, 'NH'),
        (24.0, 'Keene, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 20, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('7353', '7353', 'Sun', 'p', '4.37 f4.48 f4.56 f5.02 f5.12 f5.18 5.30'),
t('7351', '7351', 'Sun', 'a', '8.45 f8.56 f9.04 f9.10 f9.20 f9.26 9.40'),
t('7305', '7305', 'ex Sun', 'p', '4.52 5.04 5.12 5.18 f5.25 5.34 5.46'),
t('7301', '7301', 'ex Sun', 'a', '10.49 11.00 11.08 11.14 f11.25 11.31 11.45'),
]
