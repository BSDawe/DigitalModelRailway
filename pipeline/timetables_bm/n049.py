HEAD = ["# Nos. 2203, 2205, 2217, 2219, 2221, 2223 are in the May 1948 Guide's Table 12 to Swampscott: entered here from Swampscott only (joined by number) (Version 432).",
        '# Boston & Maine public timetable, April 24, 1949, Table 49, Swampscott Branch (weekdays; no Sunday service) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Signs: ‡ except Saturdays (Mon - Fri); k Saturdays only; x change trains at Lynn (those trains entered from / to Lynn).']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (11.6, 'Lynn, Mass.', 1, 'MA'),
        (12.3, 'East Lynn, Mass.', 1, 'MA'),
        (12.8, 'Swampscott, Mass.', 1, 'MA'),
        (14.3, 'Phillips Beach, Mass.', 1, 'MA'),
        (14.8, 'Beach Bluff, Mass.', 1, 'MA'),
        (15.3, 'Clifton, Mass.', 1, 'MA'),
        (16.4, 'Devereux, Mass.', 1, 'MA'),
        (17.2, 'Marblehead, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 49); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('2201', '2201', 'Mon,Tue,Wed,Thu,Fri', 'a', '- 5.09 - 5.12 5.16 5.18 5.20 5.23 5.26', ' From Boston 4.35 a.m., changing at Lynn.'),
t('2203', '2203', 'Tue,Wed,Thu,Fri', 'a', '- - - 8.38 8.42 8.44 8.46 8.49 8.52'),
t('2205', '2205', 'ex Sun', 'a', '- - - 10.44 10.48 10.50 10.52 10.55 10.58'),
t('2207', '2207', 'Sat', 'a', '11.35 11.55 - 11.59 12.03 12.05 12.07 12.10 12.13'),
t('2217', '2217', 'ex Sun', 'p', '- - - 3.20 3.24 3.26 3.28 3.31 3.34'),
t('2219', '2219', 'Tue,Wed,Thu,Fri', 'p', '- - - 4.24 4.28 4.31 4.34 4.37 4.41'),
t('2221', '2221', 'Mon,Tue,Wed,Thu,Fri', 'p', '- - - 4.46 4.51 4.54 4.56 4.59 5.03'),
t('2223', '2223', 'Tue,Wed,Thu,Fri,Sat', 'p', '- - - 5.17 5.21 5.24 5.26 5.29 5.32'),
t('2225', '2225', 'ex Sun', 'p', '- 7.18 - 7.21 7.25 7.27 7.29 7.32 7.35', ' From Boston 6.55 p.m., changing at Lynn.'),
t('2227', '2227', 'ex Sun', 'p', '- 9.11 - 9.15 9.19 9.21 9.23 9.26 9.29', ' From Boston 8.45 p.m., changing at Lynn.'),
t('2229', '2229', 'ex Sun', 'p', '- 11.17 - 11.21 11.25 11.27 11.29 11.32 11.36', ' From Boston 10.55 p.m., changing at Lynn.'),
]
