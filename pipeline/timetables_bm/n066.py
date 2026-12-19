HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 66, Lexington Branch (weekdays; no Sunday service) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Signs: ‡ except Saturdays; k Saturdays only; f flag. No. 3203 Arlington Heights printed f6.27 (as printed).']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (3.4, 'Cambridge, Mass.', 1, 'MA'),
        (5.5, 'Lake Street, Mass.', 1, 'MA'),
        (6.3, 'Arlington, Mass.', 1, 'MA'),
        (7.2, 'Brattle, Mass.', 1, 'MA'),
        (8.1, 'Arlington Heights, Mass.', 1, 'MA'),
        (9.0, 'East Lexington, Mass.', 1, 'MA'),
        (9.7, 'Pierces Bridge, Mass.', 1, 'MA'),
        (10.1, 'Munroe, Mass.', 1, 'MA'),
        (11.1, 'Lexington, Mass.', 1, 'MA'),
        (12.3, 'North Lexington, Mass.', 1, 'MA'),
        (14.8, 'Bedford, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 66); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3223', '3223', 'Mon,Tue,Wed,Thu,Fri', 'p', '5.24 5.32 5.38 5.41 5.43 5.46 5.49 5.51 5.53 5.57 6.01 6.06'),
t('3217', '3217', 'ex Sun', 'p', '4.43 4.51 4.57 5.00 5.03 5.06 5.09 5.11 5.14 5.17 5.21 5.26'),
t('3215', '3215', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.20 - 4.33 4.37 4.40 4.45 4.47 4.49 4.51 4.55 5.00 5.05', '', 'Paul Revere'),
t('3211', '3211', 'Mon,Tue,Wed,Thu,Fri', 'p', '3.31 3.39 3.45 3.48 3.50 3.53 3.56 3.58 4.00 4.05 4.10 4.14'),
t('3207', '3207', 'Sat', 'p', '12.32 - 12.45 12.48 12.51 12.55 12.58 1.00 1.02 1.06 1.10 1.15'),
t('3203', '3203', 'Mon,Tue,Wed,Thu,Fri', 'a', '5.57 - 6.09 6.11 - f6.27 - - - 6.35 6.41 6.45'),
]
