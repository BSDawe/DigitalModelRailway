HEAD = ["# Boston & Maine Table 23, Claremont Branch, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        '# EASTERN STANDARD TIME. Concord - Claremont Junction (the Boston legs are Table 7 trains: Boston times noted). Bus columns left out. Signs: † ex Sun; § Sun only; f flag; e stops',
        '# to take passengers; z daily until June 20, then ex Sun (No. 3808). Newbury is printed Newbury (Lake Sunapee). No. 3858: first trip June 27.']
ROWS = [(73.3, 'Concord, N.H.', 1, 'NH'),
        (85.3, 'Contoocook, N.H.', 1, 'NH'),
        (92.1, 'Warner, N.H.', 1, 'NH'),
        (100.7, 'Bradford, N.H.', 1, 'NH'),
        (107.1, 'Newbury, N.H.', 1, 'NH'),
        (109.7, 'Edgemont, N.H.', 1, 'NH'),
        (113.4, 'Sunapee, N.H.', 1, 'NH'),
        (116.4, 'Newport, N.H.', 1, 'NH'),
        (128.1, 'Claremont, N.H.', 1, 'NH'),
        (130.0, 'Claremont Junction, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 23, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3859', '3859', 'Sun', 'p', '6.50 7.12 7.25 7.42 7.57 e8.02 f8.10 8.20 8.44 8.50', ' From Boston 5.00 p.m.'),
t('3807', '3807', 'ex Sun', 'p', '5.20 5.45 5.58 6.15 6.31 f6.36 6.45 6.55 7.25 7.33', ' From Boston 3.30 p.m.'),
t('3803', '3803', 'ex Sun', 'a', '9.15 9.40 9.53 10.12 10.26 f10.31 10.40 10.51 11.17 11.22', ' From Boston 6.33 a.m.'),
]
