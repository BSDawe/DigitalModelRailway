HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 66, Lexington Branch (weekdays; no Sunday service) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Signs: ‡ except Saturdays; k Saturdays only; f flag. No. 3203 Arlington Heights printed f6.27 (as printed).']
ROWS = [(0.0, 'Bedford, Mass.', 1, 'MA'),
        (2.5, 'North Lexington, Mass.', 1, 'MA'),
        (3.7, 'Lexington, Mass.', 1, 'MA'),
        (4.7, 'Munroe, Mass.', 1, 'MA'),
        (5.1, 'Pierces Bridge, Mass.', 1, 'MA'),
        (5.8, 'East Lexington, Mass.', 1, 'MA'),
        (6.7, 'Arlington Heights, Mass.', 1, 'MA'),
        (7.6, 'Brattle, Mass.', 1, 'MA'),
        (8.5, 'Arlington, Mass.', 1, 'MA'),
        (9.3, 'Lake Street, Mass.', 1, 'MA'),
        (11.4, 'Cambridge, Mass.', 1, 'MA'),
        (14.8, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 66); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3202', '3202', 'Mon,Tue,Wed,Thu,Fri', 'a', '4.40 f4.44 4.49 f4.51 4.52 4.55 4.58 f5.01 5.04 5.07 5.11 5.20'),
t('3206', '3206', 'ex Sun', 'a', '6.00 f6.04 6.09 6.11 6.13 6.15 6.18 6.20 6.23 6.25 - 6.37'),
t('3210', '3210', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.27 6.31 6.37 6.39 6.41 6.43 6.46 6.48 6.50 6.52 6.57 7.06'),
t('3212', '3212', 'ex Sun', 'a', '7.01 7.06 7.11 7.13 7.15 7.17 7.20 7.22 7.25 7.27 7.33 7.41', '', 'Patriot'),
t('3218', '3218', 'Mon,Tue,Wed,Thu,Fri', 'p', '6.25 6.29 6.33 - - - f6.40 - 6.44 6.47 6.52 7.00'),
]
