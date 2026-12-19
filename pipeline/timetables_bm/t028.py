HEAD = ["# Boston & Maine Table 28, Cheshire Branch, Boston - Bellows Falls - White River Junction, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's image).",
        '# EASTERN STANDARD TIME. Trains whose Boston - Fitchburg / South Ashburnham legs are in Table 6 start here where Table 6 leaves them (Fitchburg or South Ashburnham);',
        '# the others carry Boston and Fitchburg only (the stations between in Table 6). Nos. 5505 / 5506 / 5555 The Cheshire (streamlined, seats reserved, buffet). Bus left out.',
        '# Signs: * daily; † ex Sun; § Sun only; f flag; c, e, p, r, v stop signs (stops); No. 5505 (r) read ex Sun (No. 5555 is the Sunday Cheshire).']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (49.6, 'Fitchburg, Mass.', 1, 'MA'),
        (59.9, 'South Ashburnham, Mass.', 1, 'MA'),
        (67.9, 'Winchendon, Mass.', 1, 'MA'),
        (76.3, 'Fitzwilliam, N.H.', 1, 'NH'),
        (81.6, 'Troy, N.H.', 1, 'NH'),
        (91.3, 'Keene, N.H.', 1, 'NH'),
        (109.8, 'Walpole, N.H.', 1, 'NH'),
        (113.8, 'Bellows Falls, Vt.', 1, 'VT'),
        (113.8, 'Bellows Falls, Vt.', 1, 'VT'),
        (153.0, 'White River Jct., Vt.', 1, 'VT')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 28, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('5557', '5557', 'Sun', 'p', '- 8.20 - 8.50 9.02 f9.11 9.30 - 10.10 10.33 11.45'),
t('5511', '5511', 'ex Sun', 'p', '- 8.05 - 8.40 8.52 9.01 9.25 - 10.05 10.27 11.40'),
t('5555', '5555', 'Sun', 'p', '5.15 6.11 - 6.35 - - 7.08 - 7.40 7.40 8.40', '', 'The Cheshire'),
t('5509', '5509', 'daily', 'p', '- 5.20 - 5.52 f6.05 f6.14 6.38 - 7.15 - -'),
t('5505', '5505', 'ex Sun', 'p', '3.10 4.06 - 4.34 - - 5.06 - 5.37 5.37 6.35', '', 'The Cheshire'),
t('5507', '5507', 'ex Sun', 'p', '2.00 3.25 3.44 3.58 4.11 4.28 4.50 5.36 5.45 6.00 7.25'),
t('5503', '5503', 'daily', 'a', '- - f9.36 9.50 10.03 10.12 10.32 11.02 11.10 11.48 1.05'),
t('5551', '5551', 'Sun', 'p', '- - 4.23 4.45 4.59 5.08 5.30 6.03 6.12 - -'),
t('5501', '5501', 'ex Sun', 'a', '- - 3.44 4.10 4.24 4.33 4.57 5.30 5.38 6.12 7.20'),
]
