HEAD = ["# Boston & Maine Table 28, Cheshire Branch, Boston - Bellows Falls - White River Junction, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's image).",
        '# EASTERN STANDARD TIME. Trains whose Boston - Fitchburg / South Ashburnham legs are in Table 6 start here where Table 6 leaves them (Fitchburg or South Ashburnham);',
        '# the others carry Boston and Fitchburg only (the stations between in Table 6). Nos. 5505 / 5506 / 5555 The Cheshire (streamlined, seats reserved, buffet). Bus left out.',
        '# Signs: * daily; † ex Sun; § Sun only; f flag; c, e, p, r, v stop signs (stops); No. 5505 (r) read ex Sun (No. 5555 is the Sunday Cheshire).']
ROWS = [(0.0, 'White River Jct., Vt.', 1, 'VT'),
        (39.2, 'Bellows Falls, Vt.', 1, 'VT'),
        (39.2, 'Bellows Falls, Vt.', 1, 'VT'),
        (43.2, 'Walpole, N.H.', 1, 'NH'),
        (61.7, 'Keene, N.H.', 1, 'NH'),
        (71.4, 'Troy, N.H.', 1, 'NH'),
        (76.7, 'Fitzwilliam, N.H.', 1, 'NH'),
        (85.1, 'Winchendon, Mass.', 1, 'MA'),
        (93.1, 'South Ashburnham, Mass.', 1, 'MA'),
        (103.4, 'Fitchburg, Mass.', 1, 'MA'),
        (153.0, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 28, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('5502', '5502', 'ex Sun', 'a', '- - 3.50 - 4.31 f4.50 5.00 5.14 f5.27 5.42 7.45'),
t('5502s', '5502', 'Sun', 'a', '3.00 4.06 4.20 - 5.02 f5.31 f5.41 5.55 - 6.22 -'),
t('5504', '5504', 'ex Sun', 'a', '3.00 4.06 5.55 6.02 6.38 6.55 7.05 7.23 7.35 - -'),
t('5506', '5506', 'ex Sun', 'a', '6.00 6.54 7.00 - 7.31 - - 8.03 - 8.27 9.25', '', 'The Cheshire'),
t('5550', '5550', 'Sun', 'a', '- - 8.40 8.47 9.18 f9.35 9.44 10.05 10.15 - -'),
t('5508', '5508', 'ex Sun', 'a', '11.15 12.22 12.35 f12.43 1.17 1.36 1.46 2.02 2.15 - -'),
t('5512', '5512', 'Sun', 'p', '1.50 2.57 3.05 - 3.44 f4.01 f4.11 4.25 - 4.51 -'),
t('5510', '5510', 'ex Sun', 'p', '1.50 2.57 3.05 3.12 3.46 4.05 4.15 4.31 - 4.55 -'),
]
