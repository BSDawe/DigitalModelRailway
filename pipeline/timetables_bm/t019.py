HEAD = ["# Boston & Maine Table 19, Boston, Concord, Whitefield, Berlin and Groveton, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Signs: * daily; † ex Sun; § Sun only; g daily ex Sat and Sun; d, e, y stops to leave / take passengers; f flag; h stops Friday and Saturday. Buses (■) left out.',
        '# Concord - Plymouth - Woodsville. Nos. 3, 413, 49, 77, 4301 continue Table 7 trains (3, 313, 325, 307, 1) from Concord; No. 5 (the Alouette) goes on to Montreal',
        '# as CP No. 211 (handed off at Woodsville). No. 3 Winnipesaukee: Sundays June 20 - Sept. 5, also July 5. The Red Wing (No. 325) runs via White River Jct. (Table 22).']
ROWS = [(73.3, 'Concord, N.H.', 1, 'NH'),
        (91.7, 'Tilton, N.H.', 1, 'NH'),
        (100.9, 'Laconia, N.H.', 1, 'NH'),
        (102.3, 'Lakeport, N.H.', 1, 'NH'),
        (107.1, 'Weirs, N.H.', 1, 'NH'),
        (111.0, 'Meredith, N.H.', 1, 'NH'),
        (119.1, 'Ashland, N.H.', 1, 'NH'),
        (124.6, 'Plymouth, N.H.', 1, 'NH'),
        (124.6, 'Plymouth, N.H.', 1, 'NH'),
        (132.3, 'Rumney, N.H.', 1, 'NH'),
        (140.2, 'Wentworth, N.H.', 1, 'NH'),
        (143.9, 'Warren, N.H.', 1, 'NH'),
        (148.7, 'Glencliff, N.H.', 1, 'NH'),
        (155.6, 'Pike, N.H.', 1, 'NH'),
        (166.9, 'Woodsville, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 19, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3', '3', 'Mon', 'a', '9.35 10.02 10.18 - 10.27 10.35 10.47 10.55 - - - - - - -', ' Runs Sundays June 20 - Sept. 5, also July 5 and Sept. 6.', 'Winnipesaukee'),
t('3s', '3', 'Sun', 'a', '9.35 10.02 10.18 - 10.27 10.35 10.47 10.55 - - - - - - -', ' Runs Sundays June 20 - Sept. 5, also July 5 and Sept. 6.', 'Winnipesaukee'),
t('5', '5', 'daily', 'a', '9.55 10.22 10.41 - 10.51 11.00 11.12 11.20 11.25 - - d11.56 - - 12.35', ' On to Montreal as CP No. 211 (the Alouette); from Boston 8.00 a.m. (Table 7).', 'The Alouette'),
t('4001', '4001', 'Sun', 'a', '3.30 4.00 4.19 4.24 4.31 4.40 4.56 5.03 5.08 5.23 5.37 5.45 f5.55 f6.08 6.30'),
t('49', '49', 'daily', 'p', '9.50 10.21 10.38 - h10.49 y10.57 y11.12 11.20 11.25 - - - - - 12.50', ' From Boston 7.45 p.m. by No. 325 (Table 7). No checked baggage.'),
t('413', '413', 'ex Sun', 'p', '5.25 5.53 6.11 6.14 y6.30 6.38 6.50 7.00 - - - - - - -', ' From Boston 3.30 p.m. by No. 313 (Table 7).'),
t('77', '77', 'ex Sun', 'p', '1.30 1.58 2.16 2.19 2.27 2.35 2.47 2.55 3.05 3.20 3.34 3.42 3.52 4.03 4.30', ' From Boston 11.30 a.m. with the Ambassador, No. 307 (Table 7).'),
t('4301', '4301', 'ex Sun', 'a', '4.20 4.49 5.14 5.17 5.25 5.35 5.49 5.57 6.10 6.25 6.39 6.47 6.58 7.12 7.35', ' From Boston 1.50 a.m. by No. 1 (Table 7).'),
]
