HEAD = ["# Boston & Maine Table 22, Boston and White River Junction, Official Guide, May 1948, page 105 (April 25, 1948; Brendan's image, private repo scans/og1948_bm/).",
        "# EASTERN STANDARD TIME. Concord - White River Jct. (the Boston - Concord legs are Table 7's trains). Signs: * daily; † ex Sun; § Sun only; f, v, y, w, x, q, i,  stop signs (stops).",
        '# No. 302 the New Englander (from Montreal as CP No. 210) and No. 332 the Ambassador (from Montreal as CV No. 332) handed off at White River Jct. Bus columns left out.']
ROWS = [(0.0, 'White River Jct., Vt.', 1, 'VT'),
        (4.6, 'Lebanon, N.H.', 1, 'NH'),
        (11.2, 'Enfield, N.H.', 1, 'NH'),
        (18.0, 'Canaan, N.H.', 1, 'NH'),
        (31.2, 'Danbury, N.H.', 1, 'NH'),
        (38.6, 'Potter Place, N.H.', 1, 'NH'),
        (40.4, 'Andover, N.H.', 1, 'NH'),
        (50.9, 'Franklin, N.H.', 1, 'NH'),
        (63.0, 'Penacook, N.H.', 1, 'NH'),
        (69.6, 'Concord, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 22, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('302', '302', 'daily', 'a', '3.00 3.20 - 3.47 - 4.16 - 4.35 - 5.00', ' From Montreal as CP No. 210; on to Boston, 7.05 a.m.', 'New Englander'),
t('310', '310', 'ex Sun', 'a', '6.05 6.21 6.34 6.47 7.08 7.23 7.28 7.46 8.04 8.15', ' On to Boston, 10.15 a.m.'),
t('320', '320', 'ex Sun', 'a', '11.05 11.20 11.32 11.44 12.03 12.17 12.21 12.40 - 1.05', ' On to Boston, 3.05 p.m.'),
t('332', '332', 'daily', 'p', '1.50 2.05 2.19 2.42 - 3.10 - 3.30 - 3.53', ' From Montreal as Central Vermont No. 332; on to Boston, 5.50 p.m.', 'Ambassador'),
t('3008', '3008', 'Sun', 'p', '5.25 5.37 5.48 6.00 6.22 6.35 - 6.55 - 7.20', ' On to Boston, 9.35 p.m.'),
]
