HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 38, Boston - Danvers - Topsfield via Wakefield Junction (Monday through Friday) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# No. 1311 Collins Street printed 4.18 (read 4.48).']
ROWS = [(0.0, 'Topsfield, Mass.', 1, 'MA'),
        (4.0, 'Putnamville, Mass.', 1, 'MA'),
        (5.6, 'Danvers, Mass.', 1, 'MA'),
        (6.1, 'Tapleyville, Mass.', 1, 'MA'),
        (6.6, 'Collins Street, Mass.', 1, 'MA'),
        (8.7, 'West Peabody, Mass.', 1, 'MA'),
        (11.6, 'Lynnfield Center, Mass.', 1, 'MA'),
        (13.2, 'Lowell Street, Mass.', 1, 'MA'),
        (14.2, 'Wakefield Center, Mass.', 1, 'MA'),
        (14.7, 'Wakefield Junction, Mass.', 1, 'MA'),
        (24.1, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 38); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('1300', '1300', 'Mon,Tue,Wed,Thu,Fri', 'a', '- - 5.45 5.49 5.51 5.56 6.02 6.06 6.09 6.11 6.43'),
t('1304', '1304', 'Mon,Tue,Wed,Thu,Fri', 'a', '- - - - - - - - 6.40 6.43 7.09'),
t('1306', '1306', 'Mon,Tue,Wed,Thu,Fri', 'a', '- - - - - - - - 7.01 7.06 7.33'),
t('1308', '1308', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.33 6.42 6.49 6.53 6.55 6.59 7.05 7.09 7.12 7.18 7.36'),
t('1310', '1310', 'Mon,Tue,Wed,Thu,Fri', 'p', '- - - - - - - - 5.23 5.26 6.03'),
]
