HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 42, Medford Branch (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (3.2, 'Wellington, Mass.', 1, 'MA'),
        (4.2, 'Glenwood, Mass.', 1, 'MA'),
        (4.6, 'Park Street, Mass.', 1, 'MA'),
        (5.1, 'Medford, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 42); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('1105', '1105', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.05 - - - 6.19'),
t('1115', '1115', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.23 4.30 4.34 4.37 4.39'),
]
