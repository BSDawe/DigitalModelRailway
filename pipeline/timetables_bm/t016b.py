HEAD = ["# Boston & Maine Table 16, Connecticut River Line, Official Guide, May 1948, page 104 (April 25, 1948; Brendan's images, private repo scans/og1948_bm/p104_t16_*).",
        "# EASTERN STANDARD TIME. B&M track only (the New Haven / Pennsylvania legs to New York and Washington and the CV legs north of White River Jct. are other railways' trains). Signs: * daily; † ex Sun; § Sun only; f flag; d, k, p, x, y, z, g, #, ♆ stop signs (stops).",
        "# White River Jct. - Wells River - Woodsville. No. 325 the New Englander (the Red Wing's B&M name): on to Montreal as CP No. 209 from Wells River. The 6.20 a.m. train",
        '# (no number printed in its column) is entered unnumbered. Kendall is printed Kendall (Pompanoosuc).']
ROWS = [(123.2, 'White River Jct., Vt.', 1, 'VT'),
        (127.3, 'Norwich-Hanover, Vt.', 1, 'VT'),
        (132.7, 'Kendall, Vt.', 1, 'VT'),
        (137.3, 'Thetford, Vt.', 1, 'VT'),
        (139.5, 'Northboro, Vt.', 1, 'VT'),
        (141.8, 'Ely, Vt.', 1, 'VT'),
        (144.6, 'Fairlee, Vt.', 1, 'VT'),
        (151.5, 'Bradford, Vt.', 1, 'VT'),
        (155.4, 'Conicut, Vt.', 1, 'VT'),
        (158.4, 'Newbury, Vt.', 1, 'VT'),
        (163.6, 'Wells River, Vt.', 1, 'VT'),
        (163.9, 'Woodsville, N.H.', 1, 'NH')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 16, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('325', '325', 'daily', 'a', '12.30 - - - - - - f1.12 - - 1.40 -', ' On to Montreal as CP No. 209 (the Red Wing).', 'New Englander'),
t('7055', '7055', 'Sun', 'p', '7.15 f7.24 - f7.38 f7.43 - f7.55 f8.07 - f8.19 - 8.30'),
t('71', '71', 'Sat', 'a', '4.00 - - - - - - - - - - 5.10', '', 'Night White Mountains Express'),
t('75', '75', 'Mon,Tue,Wed,Thu,Fri,Sat', 'p', '2.45 - - - - - 3.20 - - 3.36 - 3.50', '', 'North Wind'),
t('777', '777', 'daily', 'p', '3.20 3.29 3.36 3.43 f3.48 3.53 4.00 4.17 f4.23 x4.29 - 4.40'),
t('Train', 'Train', 'ex Sun', 'a', '6.20 6.30 f6.37 6.44 6.49 6.54 7.03 7.21 f7.27 7.34 - 7.45'),
]
