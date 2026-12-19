HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 42, Medford Branch (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.']
ROWS = [(0.0, 'Medford, Mass.', 1, 'MA'),
        (0.5, 'Park Street, Mass.', 1, 'MA'),
        (0.9, 'Glenwood, Mass.', 1, 'MA'),
        (1.9, 'Wellington, Mass.', 1, 'MA'),
        (5.1, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 42); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('1104', '1104', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.31 6.33 6.35 6.39 6.47'),
]
