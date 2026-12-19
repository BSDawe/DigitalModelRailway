HEAD = ["# Boston & Maine Table 16, Connecticut River Line, Official Guide, May 1948, page 104 (April 25, 1948; Brendan's images, private repo scans/og1948_bm/p104_t16_*).",
        "# EASTERN STANDARD TIME. B&M track only (the New Haven / Pennsylvania legs to New York and Washington and the CV legs north of White River Jct. are other railways' trains). Signs: * daily; † ex Sun; § Sun only; f flag; d, k, p, x, y, z, g, #, ♆ stop signs (stops).",
        '# Woodsville - Wells River - White River Jct. No. 302 the New Englander from Wells River (from Montreal as CP No. 210). No. 76: Sundays July 11 - Aug. 29, also July 5.']
ROWS = [(0.0, 'Woodsville, N.H.', 1, 'NH'),
        (0.3, 'Wells River, Vt.', 1, 'VT'),
        (5.5, 'Newbury, Vt.', 1, 'VT'),
        (8.5, 'Conicut, Vt.', 1, 'VT'),
        (12.4, 'Bradford, Vt.', 1, 'VT'),
        (19.3, 'Fairlee, Vt.', 1, 'VT'),
        (22.1, 'Ely, Vt.', 1, 'VT'),
        (24.4, 'Northboro, Vt.', 1, 'VT'),
        (26.6, 'Thetford, Vt.', 1, 'VT'),
        (31.2, 'Kendall, Vt.', 1, 'VT'),
        (36.6, 'Norwich-Hanover, Vt.', 1, 'VT'),
        (40.7, 'White River Jct., Vt.', 1, 'VT')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 16, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('302', '302', 'daily', 'a', '- 1.20 - - f1.37 - - - - - - 2.20', ' From Montreal as CP No. 210 (the Red Wing).', 'New Englander'),
t('72', '72', 'ex Sun', 'a', '9.30 - y9.40 g9.45 9.53 10.05 f10.11 f10.15 10.21 f10.29 10.39 10.50'),
t('70', '70', 'Sun,Mon,Tue,Wed,Thu,Fri', 'p', '1.50 - - k2.04 - 2.20 - - - - - 3.05', '', 'North Wind'),
t('728', '728', 'ex Sun', 'p', '4.15 - 4.30 g4.35 4.43 5.00 5.06 5.11 5.16 k5.24 5.34 5.45'),
t('7060', '7060', 'Sun', 'p', '5.10 - f5.20 g5.25 5.32 5.45 f5.51 f5.56 f6.01 - 6.19 6.30'),
t('76', '76', 'Sun,Mon', 'p', '10.20 - - 10.35 - 10.53 - - - - - 11.35', '', 'Night White Mountains Express'),
]
