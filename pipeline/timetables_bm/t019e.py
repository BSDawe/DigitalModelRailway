HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Woodsville - Plymouth - Concord. No. 20 (the Alouette, from Montreal as CP No. 212, handed off at Woodsville) and Nos. 402, 404, 4308, 26, 4 run on to Boston',
        '# under Table 7 numbers (20, 310, 320, 24, 26, 4). No. 4: Sundays June 20 - Sept. 5, also July 5. The Red Wing (No. 302) runs via White River Jct. (Table 22).']
ROWS = [(0.0, 'Woodsville, N.H.', 1, 'NH'),
        (11.3, 'Pike, N.H.', 1, 'NH'),
        (18.2, 'Glencliff, N.H.', 1, 'NH'),
        (23.0, 'Warren, N.H.', 1, 'NH'),
        (26.7, 'Wentworth, N.H.', 1, 'NH'),
        (34.6, 'Rumney, N.H.', 1, 'NH'),
        (42.3, 'Plymouth, N.H.', 1, 'NH'),
        (42.3, 'Plymouth, N.H.', 1, 'NH'),
        (47.8, 'Ashland, N.H.', 1, 'NH'),
        (55.9, 'Meredith, N.H.', 1, 'NH'),
        (59.8, 'Weirs, N.H.', 1, 'NH'),
        (64.6, 'Lakeport, N.H.', 1, 'NH'),
        (66.0, 'Laconia, N.H.', 1, 'NH'),
        (75.2, 'Tilton, N.H.', 1, 'NH'),
        (93.6, 'Concord, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('402', '402', 'ex Sun', 'a', '5.10 5.33 5.48 5.58 6.06 6.20 6.40 6.45 6.55 7.09 7.17 7.25 7.30 7.49 8.20', ' On to Boston as No. 310 (Table 7).'),
t('404', '404', 'ex Sun', 'a', '- - - - - - - 11.30 11.40 11.54 12.01 12.08 12.14 12.30 1.00', ' On to Boston as No. 320 (Table 7).'),
t('20', '20', 'daily', 'p', '1.55 - - d2.35 - - 3.05 3.10 3.20 3.35 b3.42 - 3.55 4.12 4.40', ' From Montreal as CP No. 212 (the Alouette); on to Boston, 6.35 p.m. (Table 7).', 'The Alouette'),
t('4308', '4308', 'ex Sun', 'p', '4.10 4.33 4.48 4.58 f5.05 5.22 5.35 5.40 5.50 6.05 y6.13 - 6.26 6.41 7.10', ' On to Boston as No. 24 (Table 7).'),
t('26', '26', 'Sun', 'p', '4.35 - - e5.17 e5.23 5.36 5.49 6.00 6.10 6.25 6.32 - 6.43 6.57 7.25', ' On to Boston (Table 7).'),
t('4', '4', 'Mon,Sun', 'p', '- - - - - - - 5.30 5.40 5.53 6.01 - 6.12 6.26 6.55', ' Runs Sundays June 20 - Sept. 5, also July 5 and Sept. 6.', 'Winnipesaukee'),
]
