HEAD = ['# Boston & Maine Table 33, Boston and Wolfeboro - Intervale - Whitefield - Littleton and Bethlehem (the Conway Branch), Official Guide, May 1948, page 107 (April 25, 1948).',
        '# EASTERN STANDARD TIME. Boston - Dover legs are Table 8 trains (147, 123, 107 / 168, 1044, 2914): the branch trains are entered from / to Dover and joined by number.',
        '# The Mountaineer (B&M Nos. 2909 weekdays June 18 - Oct. 12, 2951 Sundays June 20 - Oct. 10, 2924 back) runs Boston - Intervale on the B&M (no times printed Boston -',
        '# Sanbornville: "see note"), handed off to the Maine Central at Intervale (MEC Nos. 166 / 766 / 167). Signs: † ex Sun; § Sun only; k Sat only; f flag; c stop.']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (67.1, 'Dover, N.H.', 1, 'NH'),
        (72.5, 'Somersworth, N.H.', 1, 'NH'),
        (79.1, 'Rochester, N.H.', 1, 'NH'),
        (79.1, 'Rochester, N.H.', 1, 'NH'),
        (84.1, 'Hayes, N.H.', 1, 'NH'),
        (87.0, 'Milton, N.H.', 1, 'NH'),
        (92.6, 'Union, N.H.', 1, 'NH'),
        (97.0, 'Sanbornville, N.H.', 1, 'NH'),
        (97.0, 'Sanbornville, N.H.', 1, 'NH'),
        (110.4, 'Ossipee, N.H.', 1, 'NH'),
        (115.3, 'Mountainview, N.H.', 1, 'NH'),
        (120.9, 'Mt. Whittier, N.H.', 1, 'NH'),
        (125.7, 'Madison, N.H.', 1, 'NH'),
        (132.7, 'Conway, N.H.', 1, 'NH'),
        (138.0, 'North Conway, N.H.', 1, 'NH'),
        (139.6, 'Intervale, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 33, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name='', kind='passenger'): return (col, num, days, mer, kind, name, SRC + note, cells)
T = [
t('2951', '2951', 'Sun', 'a', '8.00 - - - - - - - 9.51 9.51 - - 10.31 - 10.49 11.00 11.05', ' On to Littleton by the Maine Central (MEC No. 766). Runs June 20 - Oct. 10.', 'The Mountaineer'),
t('2909', '2909', 'ex Sun', 'a', '11.15 - - - - - - - 1.06 1.06 - - 1.46 - 2.04 2.15 2.20', ' On to Littleton by the Maine Central (MEC No. 166). Runs June 18 - Oct. 12.', 'The Mountaineer'),
t('2917', '2917', 'ex Sun', 'p', '- 5.45 5.57 6.12 6.12 6.20 6.28 6.37 6.47 6.47 7.09 7.22 7.34 7.43 7.54 8.04 8.09', ' From Boston 3.55 p.m. by No. 147 (Table 8).'),
t('2915', '2915', 'Sat', 'p', '- 2.05 2.16 2.31 2.31 f2.39 2.47 3.02 3.11 3.11 3.33 3.41 3.52 4.00 4.11 4.21 4.25', ' From Boston 12.15 p.m. by No. 123 (Table 8).'),
t('2907', '2907', 'ex Sun', 'a', '- 9.20 9.32 9.48 9.48 9.56 10.01 10.10 10.21 10.21 10.44 10.52 11.04 11.13 11.25 11.35 11.39', ' From Boston 7.30 a.m. by No. 107 (Table 8).'),
]
