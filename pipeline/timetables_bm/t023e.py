HEAD = ["# Boston & Maine Table 23, Claremont Branch, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Concord - Claremont Junction (the Boston legs are Table 7 trains: Boston times noted). Bus columns left out. Signs: † ex Sun; § Sun only; f flag; e stops',
        '# to take passengers; z daily until June 20, then ex Sun (No. 3808). Newbury is printed Newbury (Lake Sunapee). No. 3858: first trip June 27.']
ROWS = [(0.0, 'Claremont Junction, N.H.', 1, 'NH'),
        (1.9, 'Claremont, N.H.', 1, 'NH'),
        (13.6, 'Newport, N.H.', 1, 'NH'),
        (16.6, 'Sunapee, N.H.', 1, 'NH'),
        (20.3, 'Edgemont, N.H.', 1, 'NH'),
        (22.9, 'Newbury, N.H.', 1, 'NH'),
        (29.3, 'Bradford, N.H.', 1, 'NH'),
        (37.9, 'Warner, N.H.', 1, 'NH'),
        (44.7, 'Contoocook, N.H.', 1, 'NH'),
        (56.7, 'Concord, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 23, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3802', '3802', 'ex Sun', 'a', '6.00 6.06 6.33 6.43 f6.51 6.57 7.10 7.28 7.42 8.05', ' On to Boston, 10.15 a.m.'),
t('3808', '3808', 'ex Sun', 'p', '2.20 2.26 2.53 3.03 f3.10 3.17 3.30 3.48 4.02 4.25', ' On to Boston, 6.35 p.m.'),
t('3858', '3858', 'Sun', 'p', '2.33 2.39 3.06 3.16 f3.23 3.31 3.44 4.02 4.17 4.40', ' On to Boston, 6.35 p.m. First trip June 27.'),
]
