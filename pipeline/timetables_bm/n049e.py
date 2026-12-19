HEAD = ['# Days of the trains shared with Table 12 follow the 1948 Guide (its holiday signs name July 5).',
        "# Nos. 2204, 2206, 2208, 2210, 2214, 2220 are in the Guide's Table 12 from Swampscott: entered here to Swampscott only (Version 432).",
        '# Boston & Maine public timetable, April 24, 1949, Table 49, Swampscott Branch (weekdays; no Sunday service) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Signs: ‡ except Saturdays (Mon - Fri); k Saturdays only; x change trains at Lynn (those trains entered from / to Lynn).']
ROWS = [(0.0, 'Marblehead, Mass.', 1, 'MA'),
        (0.8, 'Devereux, Mass.', 1, 'MA'),
        (1.9, 'Clifton, Mass.', 1, 'MA'),
        (2.4, 'Beach Bluff, Mass.', 1, 'MA'),
        (2.9, 'Phillips Beach, Mass.', 1, 'MA'),
        (4.4, 'Swampscott, Mass.', 1, 'MA'),
        (4.9, 'East Lynn, Mass.', 1, 'MA'),
        (5.6, 'Lynn, Mass.', 1, 'MA'),
        (17.2, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 49); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('2200', '2200', 'Mon,Tue,Wed,Thu,Fri', 'a', '5.50 5.53 5.56 5.58 6.00 6.04 6.06 6.09 -', ' On to Boston 6.41 a.m., changing at Lynn.'),
t('2204', '2204', 'Tue,Wed,Thu,Fri,Sat', 'a', '6.25 6.28 6.32 6.35 6.38 6.45 - - -'),
t('2206', '2206', 'ex Sun', 'a', '6.57 7.00 7.04 7.07 7.09 7.15 - - -'),
t('2208', '2208', 'Tue,Wed,Thu,Fri', 'a', '7.28 7.31 7.34 7.37 7.39 - - - -'),
t('2210', '2210', 'Mon,Tue,Wed,Thu,Fri', 'a', '9.10 9.13 9.16 9.18 9.20 9.24 - - -'),
t('2214', '2214', 'ex Sun', 'a', '11.39 11.42 11.45 11.47 11.49 11.53 - - -'),
t('2220', '2220', 'Tue,Wed,Thu,Fri', 'p', '3.53 3.56 3.59 4.01 4.03 4.07 - - -'),
t('2222', '2222', 'ex Sun', 'p', '5.54 5.57 6.00 6.02 6.05 6.08 - 6.12 -', ' On to Boston 6.40 p.m., changing at Lynn.'),
t('2226', '2226', 'ex Sun', 'p', '7.53 7.56 7.59 8.01 8.03 8.07 - 8.10 -', ' On to Boston 8.31 p.m., changing at Lynn.'),
t('2228', '2228', 'ex Sun', 'p', '9.43 9.46 9.49 9.51 9.53 9.57 - 10.00 -', ' On to Boston 10.24 p.m., changing at Lynn.'),
]
