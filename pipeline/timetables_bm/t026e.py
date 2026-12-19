HEAD = ["# Boston & Maine Table 26, Bennington Branch, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        "# EASTERN STANDARD TIME. The Rutland's New York - Montreal trains over the B&M, Troy - North Bennington (the New York Central to Troy, the Rutland beyond: handed off).",
        '# Signs: * daily; f flag; ♆ flag (Eagle Bridge, No. 5600). Table 6 prints No. 5606 on Sundays at Eagle Bridge 11.43 (Table 26: 11.52 daily): Table 26 used.']
ROWS = [(0.0, 'North Bennington, Vt.', 1, 'VT'),
        (1.9, 'White Creek, N.Y.', 1, 'NY'),
        (6.0, 'North Hoosick, N.Y.', 1, 'NY'),
        (6.9, 'Hoosick Junction, N.Y.', 1, 'NY'),
        (9.5, 'Eagle Bridge, N.Y.', 1, 'NY'),
        (32.3, 'Troy, N.Y.', 1, 'NY')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 26, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('5603', '5603', 'daily', 'a', '2.05 - - - - 2.55', ' From Montreal 7.20 p.m. by the Rutland; on to New York (NYC from Troy).'),
t('5609', '5609', 'daily', 'p', '3.10 - f3.20 - 3.26 4.00', ' From Montreal 8.55 a.m. by the Rutland; on to New York (NYC from Troy).'),
]
