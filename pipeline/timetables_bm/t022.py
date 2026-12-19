HEAD = ["# Boston & Maine Table 22, Boston and White River Junction, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        "# EASTERN STANDARD TIME. Concord - White River Jct. (the Boston - Concord legs are Table 7's trains). Signs: * daily; † ex Sun; § Sun only; f, v, y, w, x, q, i, ♯ stop signs (stops).",
        "# No. 325 the New Englander (the Red Wing's B&M name) and No. 307 the Ambassador hand off at White River Jct. (CP No. 209, CV No. 307). Nos. 305 and 3005 leave Boston",
        '# with No. 5 (8.00 a.m., Table 7) and run on from Concord. Bus columns left out.']
ROWS = [(73.3, 'Concord, N.H.', 1, 'NH'),
        (79.9, 'Penacook, N.H.', 1, 'NH'),
        (92.0, 'Franklin, N.H.', 1, 'NH'),
        (102.5, 'Andover, N.H.', 1, 'NH'),
        (104.3, 'Potter Place, N.H.', 1, 'NH'),
        (111.7, 'Danbury, N.H.', 1, 'NH'),
        (124.9, 'Canaan, N.H.', 1, 'NH'),
        (131.7, 'Enfield, N.H.', 1, 'NH'),
        (138.3, 'Lebanon, N.H.', 1, 'NH'),
        (142.9, 'White River Jct., Vt.', 1, 'VT')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 22, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3005', '3005', 'Sun', 'a', '9.50 - 10.15 - 10.35 - 11.00 - 11.19 11.30', ' From Boston 8.00 a.m. with No. 5 (Table 7).'),
t('325', '325', 'daily', 'p', '9.45 - 10.13 - - - q11.08 - 11.28 11.45', ' On to Montreal as CP No. 209.', 'New Englander'),
t('313', '313', 'ex Sun', 'p', '5.17 5.26 5.47 y6.04 6.09 y6.22 6.43 6.55 7.07 7.20'),
t('307', '307', 'daily', 'p', '1.20 - 1.45 - w2.04 - - - x2.49 3.05', ' On to Montreal as Central Vermont No. 307.', 'Ambassador'),
t('305', '305', 'ex Sun', 'a', '10.00 v10.09 10.34 f10.52 11.01 f11.14 11.37 11.56 12.10 12.25', ' From Boston 8.00 a.m. with No. 5 (Table 7).'),
]
