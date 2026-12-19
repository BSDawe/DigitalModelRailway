HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 67, Stoneham Branch (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.']
ROWS = [(0.0, 'Stoneham, Mass.', 1, 'MA'),
        (0.3, 'Pleasant Street, Mass.', 1, 'MA'),
        (0.7, 'Farm Hill, Mass.', 1, 'MA'),
        (1.1, 'Lindenwood, Mass.', 1, 'MA'),
        (2.2, 'Grape Street, Mass.', 1, 'MA'),
        (4.3, 'Winchester, Mass.', 1, 'MA'),
        (12.1, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 67); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3404', '3404', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.17 f6.20 6.22 6.24 6.26 6.33 6.53'),
t('3408', '3408', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.47 f6.49 6.51 6.53 6.56 7.04 7.25'),
]
