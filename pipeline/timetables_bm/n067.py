HEAD = ['# Nos. 3413 / 3417 are the Guide\'s additional trains Boston 4.30 / 5.00 p.m. (Table 7, "for Winchester Highlands"; not July 5): days as the Guide.',
        '# Boston & Maine public timetable, April 24, 1949, Table 67, Stoneham Branch (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (7.8, 'Winchester, Mass.', 1, 'MA'),
        (9.9, 'Grape Street, Mass.', 1, 'MA'),
        (11.0, 'Lindenwood, Mass.', 1, 'MA'),
        (11.4, 'Farm Hill, Mass.', 1, 'MA'),
        (11.8, 'Pleasant Street, Mass.', 1, 'MA'),
        (12.1, 'Stoneham, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 67); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3417', '3417', 'Tue,Wed,Thu,Fri', 'p', '5.00 5.21 5.27 5.32 5.34 5.36 5.38'),
t('3413', '3413', 'Tue,Wed,Thu,Fri', 'p', '4.30 4.50 4.56 5.01 5.03 5.05 5.08'),
]
