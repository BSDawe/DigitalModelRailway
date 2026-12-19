HEAD = ["# Boston & Maine Table 16, Connecticut River Line, Official Guide, May 1948, page 104 (April 25, 1948; Brendan's images, private repo scans/og1948_bm/p104_t16_*).",
        "# EASTERN STANDARD TIME. B&M track only (the New Haven / Pennsylvania legs to New York and Washington and the CV legs north of White River Jct. are other railways' trains). Signs: * daily; † ex Sun; § Sun only; f flag; d, k, p, x, y, z, g, #, ♆ stop signs (stops).",
        "# Springfield - White River Jct. Nos. 79 / 7059: the Red Wing's Springfield section (on from White River Jct. with No. 325). No. 733: the Montrealer (from Washington and",
        "# New York, on to Montreal by the CV). No. 777: the Ambassador's New York section (runs June 21 - Sept. 10; No. 77, the same times otherwise, does not). No. 727 Valley",
        '# Express: runs June 25 - Sept. 3 (Fridays), first time printed East Northfield. No. 75 North Wind and No. 71 Night White Mountains Express (from New York Fridays July 2',
        '# - Sept. 3) first printed at East Northfield and Brattleboro.']
ROWS = [(0, 'Springfield, Mass.', 1, 'MA'),
        (7.9, 'Holyoke, Mass.', 1, 'MA'),
        (17.1, 'Northampton, Mass.', 1, 'MA'),
        (28.4, 'South Deerfield, Mass.', 1, 'MA'),
        (36.1, 'Greenfield, Mass.', 1, 'MA'),
        (49.7, 'East Northfield, Mass.', 1, 'MA'),
        (60.3, 'Brattleboro, Vt.', 1, 'VT'),
        (60.3, 'Brattleboro, Vt.', 1, 'VT'),
        (69.3, 'Putney, Vt.', 1, 'VT'),
        (84.0, 'Bellows Falls, Vt.', 1, 'VT'),
        (84.0, 'Bellows Falls, Vt.', 1, 'VT'),
        (91.1, 'Charlestown, N.H.', 1, 'NH'),
        (101.2, 'Claremont Junction, N.H.', 1, 'NH'),
        (109.1, 'Windsor, Vt.', 1, 'VT'),
        (123.2, 'White River Jct., Vt.', 1, 'VT')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 16, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('7059', '7059', 'Sun', 'p', '7.45 8.00 8.15 - 8.58 9.20 9.34 9.39 f9.54 10.15 10.33 10.44 10.59 11.16 11.45', " The Red Wing's Springfield cars, on from White River Jct. with No. 325."),
t('79', '79', 'ex Sun', 'p', '7.40 7.55 8.12 - 8.55 9.17 9.36 9.36 - 10.09 10.27 10.39 10.54 11.10 11.40', " The Red Wing's Springfield cars, on from White River Jct. with No. 325."),
t('7055', '7055', 'Sun', 'p', '3.00 3.17 3.34 3.49 4.13 4.34 4.48 4.53 - 5.27 5.27 5.38 5.52 6.04 6.28'),
t('7051', '7051', 'Sun', 'p', '3.55 - - - 4.47 5.07 5.20 5.25 f5.37 5.55 6.00 6.12 6.25 6.37 7.00'),
t('71', '71', 'Sat', 'a', '- - - - - - 2.00 2.00 - 2.35 2.35 - - - 3.50', '', 'Night White Mountains Express'),
t('727', '727', 'Fri', 'p', '- - - - - 7.55 8.06 8.11 - 8.45 8.45 - 9.11 9.22 9.55', ' Runs June 25 - Sept. 3.', 'Valley Express'),
t('717', '717', 'ex Sun', 'p', '3.00 3.17 3.34 3.49 4.15 4.39 5.02 5.07 5.22 5.45 6.00 6.14 6.29 6.58 7.25'),
t('75', '75', 'Mon,Tue,Wed,Thu,Fri,Sat', 'p', '- - - - - 12.43 12.56 1.02 - 1.35 1.35 - 2.01 - 2.35', '', 'North Wind'),
t('777', '777', 'daily', 'a', '11.32 11.51 12.06 - 12.32 12.54 1.08 1.13 - 1.48 1.48 2.01 2.16 2.28 2.50', " The Ambassador's New York section (runs June 21 - Sept. 10)."),
t('73', '73', 'ex Sun', 'a', '8.30 8.50 9.12 9.27 10.15 10.37 10.52 10.57 f11.11 11.32 11.48 12.01 12.16 12.34 1.05'),
t('703', '703', 'ex Sun', 'p', '3.55 - - - 4.50 5.09 5.26 5.32 - 6.02 6.12 6.24 6.37 6.54 7.20'),
t('733', '733', 'daily', 'p', '11.40 - - - - - 1.06 1.11 - 1.50 1.50 - - - 2.53', ' The Montrealer: from Washington and New York, on to Montreal by the Central Vermont.', 'The Montrealer'),
]
