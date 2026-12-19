HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 41, Saugus Branch (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Malden is printed Malden (E.).']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (3.2, 'West Street, Mass.', 1, 'MA'),
        (3.7, 'West Everett, Mass.', 1, 'MA'),
        (4.1, 'Bell Rock, Mass.', 1, 'MA'),
        (4.9, 'Malden East, Mass.', 1, 'MA'),
        (5.4, 'Faulkner, Mass.', 1, 'MA'),
        (6.0, 'Maplewood, Mass.', 1, 'MA'),
        (6.3, 'Broadway, Mass.', 1, 'MA'),
        (7.1, 'Linden, Mass.', 1, 'MA'),
        (7.9, 'Franklin Park, Mass.', 1, 'MA'),
        (8.4, 'Cliftondale, Mass.', 1, 'MA'),
        (8.9, 'Pleasant Hill, Mass.', 1, 'MA'),
        (9.6, 'Saugus, Mass.', 1, 'MA'),
        (10.6, 'East Saugus, Mass.', 1, 'MA'),
        (11.2, 'Raddin, Mass.', 1, 'MA'),
        (11.8, 'Lynn Common, Mass.', 1, 'MA'),
        (13.5, 'Lynn, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 41); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('2109', '2109', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.12 - 4.21 4.23 4.26 4.28 4.30 4.32 4.35 4.38 4.40 4.42 4.45 4.48 4.51 4.54 5.03'),
t('2113', '2113', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.38 4.45 4.46 4.48 4.51 4.53 4.56 4.58 5.01 5.03 5.06 5.08 5.11 5.14 5.16 5.19 5.25'),
]
