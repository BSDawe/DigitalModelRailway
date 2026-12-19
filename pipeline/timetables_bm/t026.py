HEAD = ["# Boston & Maine Table 26, Bennington Branch, Official Guide, May 1948, page 106 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        "# EASTERN STANDARD TIME. The Rutland's New York - Montreal trains over the B&M, Troy - North Bennington (the New York Central to Troy, the Rutland beyond: handed off).",
        '# Signs: * daily; f flag; ♆ flag (Eagle Bridge, No. 5600). Table 6 prints No. 5606 on Sundays at Eagle Bridge 11.43 (Table 26: 11.52 daily): Table 26 used.']
ROWS = [(148.4, 'Troy, N.Y.', 1, 'NY'),
        (171.2, 'Eagle Bridge, N.Y.', 1, 'NY'),
        (173.8, 'Hoosick Junction, N.Y.', 1, 'NY'),
        (174.7, 'North Hoosick, N.Y.', 1, 'NY'),
        (178.8, 'White Creek, N.Y.', 1, 'NY'),
        (180.7, 'North Bennington, Vt.', 1, 'VT')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 26, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('5606', '5606', 'daily', 'a', '11.10 11.52 - f11.59 - 12.11', ' From New York 7.10 a.m. (NYC to Troy); on to Rutland and Montreal by the Rutland.'),
t('5600', '5600', 'daily', 'a', '1.05 f1.38 - - - 1.58', ' From New York 9.45 p.m. (NYC to Troy); on to Rutland and Montreal by the Rutland.'),
]
