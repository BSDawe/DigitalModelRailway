HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 38, Boston - Danvers - Topsfield via Wakefield Junction (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# No. 1311 Collins Street printed 4.18 (read 4.48).']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (9.4, 'Wakefield Junction, Mass.', 1, 'MA'),
        (9.9, 'Wakefield Center, Mass.', 1, 'MA'),
        (10.9, 'Lowell Street, Mass.', 1, 'MA'),
        (12.5, 'Lynnfield Center, Mass.', 1, 'MA'),
        (15.4, 'West Peabody, Mass.', 1, 'MA'),
        (17.5, 'Collins Street, Mass.', 1, 'MA'),
        (18.0, 'Tapleyville, Mass.', 1, 'MA'),
        (18.5, 'Danvers, Mass.', 1, 'MA'),
        (20.1, 'Putnamville, Mass.', 1, 'MA'),
        (24.1, 'Topsfield, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 38); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('1311', '1311', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.01 4.23 4.29 4.32 4.36 4.43 4.48 4.50 4.56 - -'),
t('1315', '1315', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.28 4.49 4.52 4.55 4.59 5.07 5.12 5.14 5.20 5.26 5.34'),
t('1317', '1317', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.38 5.05 5.09 - - - - - - - -'),
]
