HEAD = ["# Boston & Maine Table 20, Ashuelot Branch, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: † ex Sun; § Sun only; f flag. No. 7302 is printed in both the weekday and Sunday columns: entered once, daily. No. 7305 Westport read f5.25.']
ROWS = [(0.0, 'Keene, N.H.', 1, 'NH'),
        (5.5, 'West Swanzey, N.H.', 1, 'NH'),
        (8.1, 'Westport, N.H.', 1, 'NH'),
        (13.5, 'Winchester, N.H.', 1, 'NH'),
        (15.7, 'Ashuelot, N.H.', 1, 'NH'),
        (19.2, 'Hinsdale, N.H.', 1, 'NH'),
        (24.0, 'East Northfield, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 20, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('7300', '7300', 'ex Sun', 'a', '8.40 8.52 f8.57 9.07 9.12 9.20 9.34'),
t('7302', '7302', 'daily', 'p', '2.45 2.59 f3.05 3.16 3.22 3.30 3.44'),
t('7350', '7350', 'Sun', 'p', '7.40 f7.52 f7.57 8.07 f8.12 8.20 8.34'),
]
