HEAD = ["# Boston & Maine Table 16, Connecticut River Line, Official Guide, May 1948, page 104 (April 25, 1948; Brendan's images, private repo scans/og1948_bm/p104_t16_*).",
        "# EASTERN STANDARD TIME. B&M track only (the New Haven / Pennsylvania legs to New York and Washington and the CV legs north of White River Jct. are other railways' trains). Signs: * daily; † ex Sun; § Sun only; f flag; d, k, p, x, y, z, g, #, ♆ stop signs (stops).",
        "# White River Jct. - Springfield. No. 732: the Washingtonian (from Montreal by the CV). No. 78: the Red Wing's Springfield cars (from Wells River). No. 744: the Ambassador's",
        '# New York section (June 21 - Sept. 10; No. 74 otherwise). No. 70 North Wind, last printed at East Northfield; No. 76 Night White Mountains Express (Sundays July 11 -',
        '# Aug. 29, also July 5: here leaving White River Jct. after midnight, Mon and Tue), last printed at Brattleboro.']
ROWS = [(0.0, 'White River Jct., Vt.', 1, 'VT'),
        (14.1, 'Windsor, Vt.', 1, 'VT'),
        (22.0, 'Claremont Junction, N.H.', 1, 'NH'),
        (32.1, 'Charlestown, N.H.', 1, 'NH'),
        (39.2, 'Bellows Falls, Vt.', 1, 'VT'),
        (39.2, 'Bellows Falls, Vt.', 1, 'VT'),
        (53.9, 'Putney, Vt.', 1, 'VT'),
        (62.9, 'Brattleboro, Vt.', 1, 'VT'),
        (62.9, 'Brattleboro, Vt.', 1, 'VT'),
        (73.5, 'East Northfield, Mass.', 1, 'MA'),
        (87.1, 'Greenfield, Mass.', 1, 'MA'),
        (94.8, 'South Deerfield, Mass.', 1, 'MA'),
        (106.1, 'Northampton, Mass.', 1, 'MA'),
        (115.3, 'Holyoke, Mass.', 1, 'MA'),
        (123.2, 'Springfield, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine; Official Guide, May 1948 (Table 16, April 25, 1948).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('732', '732', 'daily', 'a', '12.45 - - - 1.42 1.42 - 2.15 2.20 - - - - - 3.45', ' The Washingtonian: from Montreal by the Central Vermont, on to New York and Washington.', 'The Washingtonian'),
t('78', '78', 'daily', 'a', '3.00 3.23 3.40 p3.54 4.06 4.18 - 4.52 4.58 p5.14 5.45 z5.58 6.23 6.39 7.00', " The Red Wing's Springfield cars."),
t('712', '712', 'ex Sun', 'a', '7.20 7.45 8.00 8.18 8.29 8.35 9.02 9.16 9.23 9.50 10.30 10.42 10.58 11.12 11.30'),
t('72', '72', 'ex Sun', 'a', '11.15 11.41 11.55 12.11 12.22 12.30 12.52 1.05 1.10 1.28 2.05 - 2.33 2.50 3.10'),
t('744', '744', 'daily', 'p', '1.53 2.25 2.37 2.49 3.00 3.05 d3.24 3.37 3.42 3.57 4.22 - 4.50 5.05 5.23', " The Ambassador's New York section (runs June 21 - Sept. 10)."),
t('70', '70', 'Sun,Mon,Tue,Wed,Thu,Fri', 'p', '3.20 - 3.56 - 4.23 4.23 - 4.57 5.03 k5.18 - - - - -', '', 'North Wind'),
t('728', '728', 'ex Sun', 'p', '6.10 6.47 7.01 7.14 7.25 7.38 f7.57 8.10 8.25 8.43 9.30 - 9.59 10.14 10.30'),
t('7060', '7060', 'Sun', 'p', '6.45 7.10 7.23 7.38 7.48 7.53 - 8.27 8.32 8.47 9.10 9.22 9.40 9.55 10.15'),
t('76', '76', 'Mon,Tue', 'a', '12.20 - - - - - - 1.55 1.55 - - - - - -', '', 'Night White Mountains Express'),
]
