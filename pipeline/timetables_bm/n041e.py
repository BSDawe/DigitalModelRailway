HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 41, Saugus Branch (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Malden is printed Malden (E.).']
ROWS = [(0.0, 'Lynn, Mass.', 1, 'MA'),
        (1.7, 'Lynn Common, Mass.', 1, 'MA'),
        (2.3, 'Raddin, Mass.', 1, 'MA'),
        (2.9, 'East Saugus, Mass.', 1, 'MA'),
        (3.9, 'Saugus, Mass.', 1, 'MA'),
        (4.6, 'Pleasant Hill, Mass.', 1, 'MA'),
        (5.1, 'Cliftondale, Mass.', 1, 'MA'),
        (5.6, 'Franklin Park, Mass.', 1, 'MA'),
        (6.4, 'Linden, Mass.', 1, 'MA'),
        (7.2, 'Broadway, Mass.', 1, 'MA'),
        (7.5, 'Maplewood, Mass.', 1, 'MA'),
        (8.1, 'Faulkner, Mass.', 1, 'MA'),
        (8.6, 'Malden East, Mass.', 1, 'MA'),
        (9.4, 'Bell Rock, Mass.', 1, 'MA'),
        (9.8, 'West Everett, Mass.', 1, 'MA'),
        (10.3, 'West Street, Mass.', 1, 'MA'),
        (13.5, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 41); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('2106', '2106', 'Mon,Tue,Wed,Thu,Fri', 'a', '5.47 5.52 5.54 5.56 5.59 6.01 6.03 6.05 6.08 6.10 6.12 6.14 6.16 6.18 6.20 6.22 6.29'),
t('2110', '2110', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.21 6.25 6.27 6.29 6.31 6.34 6.36 6.38 6.41 6.43 6.45 6.47 6.49 6.51 6.53 6.55 7.04'),
t('2112', '2112', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.58 7.02 7.04 7.06 7.09 7.12 7.14 7.16 7.18 7.20 7.22 7.24 7.26 7.28 7.30 7.33 7.40'),
]
