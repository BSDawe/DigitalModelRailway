HEAD = ['# Boston & Maine Table 33, Boston and Wolfeboro - Intervale - Whitefield - Littleton and Bethlehem (the Conway Branch), Official Guide, May 1948, page 107 (April 25, 1948).',
        '# EASTERN STANDARD TIME. Boston - Dover legs are Table 8 trains (147, 123, 107 / 168, 1044, 2914): the branch trains are entered from / to Dover and joined by number.',
        '# The Mountaineer (B&M Nos. 2909 weekdays June 18 - Oct. 12, 2951 Sundays June 20 - Oct. 10, 2924 back) runs Boston - Intervale on the B&M (no times printed Boston -',
        '# Sanbornville: "see note"), handed off to the Maine Central at Intervale (MEC Nos. 166 / 766 / 167). Signs: † ex Sun; § Sun only; k Sat only; f flag; c stop.']
ROWS = [(0.0, 'Intervale, N.H.', 1, 'NH'),
        (1.6, 'North Conway, N.H.', 1, 'NH'),
        (6.9, 'Conway, N.H.', 1, 'NH'),
        (13.9, 'Madison, N.H.', 1, 'NH'),
        (18.7, 'Mt. Whittier, N.H.', 1, 'NH'),
        (24.3, 'Mountainview, N.H.', 1, 'NH'),
        (29.2, 'Ossipee, N.H.', 1, 'NH'),
        (42.6, 'Sanbornville, N.H.', 1, 'NH'),
        (42.6, 'Sanbornville, N.H.', 1, 'NH'),
        (47.0, 'Union, N.H.', 1, 'NH'),
        (52.6, 'Milton, N.H.', 1, 'NH'),
        (55.5, 'Hayes, N.H.', 1, 'NH'),
        (60.5, 'Rochester, N.H.', 1, 'NH'),
        (60.5, 'Rochester, N.H.', 1, 'NH'),
        (67.1, 'Somersworth, N.H.', 1, 'NH'),
        (72.5, 'Dover, N.H.', 1, 'NH'),
        (139.6, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 33, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name='', kind='passenger'): return (col, num, days, mer, kind, name, SRC + note, cells)
T = [
t('2924', '2924', 'daily', 'p', '6.41 6.46 6.55 - 7.14 - - 7.51 7.51 - - - - - - c8.34 9.40', ' From Littleton by the Maine Central (MEC No. 167). Runs June 18 - Oct. 12 (Sundays June 20 - Oct. 10).', 'The Mountaineer'),
t('2914', '2914', 'ex Sun', 'a', '5.50 5.55 6.05 6.14 6.23 6.33 6.41 7.05 7.05 7.13 7.22 7.27 7.38 7.38 7.48 8.00 -', ' On to Boston (Table 8).'),
t('2918', '2918', 'ex Sun', 'p', '1.05 1.12 1.26 1.36 1.46 2.00 2.08 2.32 2.32 2.41 2.50 2.57 3.10 3.10 3.23 3.34 -', ' On to Boston as No. 168 (Table 8).'),
t('2956', '2956', 'Sun', 'p', '4.35 4.46 4.55 5.06 5.14 5.24 5.32 5.55 5.55 6.03 6.11 - 6.26 6.26 6.41 6.53 -', ' On to Boston as No. 1044 (Table 8).'),
]
