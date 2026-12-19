HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 77, South Acton - Maynard (weekdays) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# No. 5205 from Boston and No. 5202 to Boston: their Boston - South Acton legs are Guide Table 6 trains (joined by number).']
ROWS = [(25.1, 'South Acton, Mass.', 1, 'MA'),
        (27.3, 'Maynard, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 77); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('5205', '5205', 'ex Sun', 'p', '5.24 5.33'),
]
