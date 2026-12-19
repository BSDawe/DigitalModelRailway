HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 76, Boston - Lancaster (the Central Massachusetts line) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Signs: ‡ except Saturdays; k Saturdays only; □ (read as running); e, f, v stop signs. Waltham is printed Waltham (No.). Sunday No. 5000 runs via Ayer: left out.']
ROWS = [(0, 'Boston, Mass.', 1, 'MA'),
        (3.4, 'Cambridge, Mass.', 1, 'MA'),
        (6.4, 'Belmont, Mass.', 1, 'MA'),
        (7.4, 'Waverley, Mass.', 1, 'MA'),
        (8.3, 'Clematis Brook, Mass.', 1, 'MA'),
        (9.8, 'Waltham North, Mass.', 1, 'MA'),
        (10.4, 'Waltham Highlands, Mass.', 1, 'MA'),
        (12.9, 'Weston, Mass.', 1, 'MA'),
        (13.7, 'Cherry Brook, Mass.', 1, 'MA'),
        (15.2, 'Tower Hill, Mass.', 1, 'MA'),
        (16.5, 'Wayland, Mass.', 1, 'MA'),
        (18.6, 'East Sudbury, Mass.', 1, 'MA'),
        (19.7, 'South Sudbury, Mass.', 1, 'MA'),
        (23.8, 'Ordway, Mass.', 1, 'MA'),
        (25.4, 'Gleasondale, Mass.', 1, 'MA'),
        (27.7, 'Hudson, Mass.', 1, 'MA'),
        (31.4, 'Berlin, Mass.', 1, 'MA'),
        (37.0, 'Clinton, Mass.', 1, 'MA'),
        (38.3, 'Thayer, Mass.', 1, 'MA'),
        (39.4, 'Lancaster, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 76); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3105', '3105', 'Sat', 'p', '12.16 12.24 - - - 12.34 12.36 12.42 - - 12.49 - 12.54 f1.01 f1.03 1.08 e1.15 1.30 - -'),
t('3107', '3107', 'Mon,Tue,Wed,Thu,Fri', 'p', '12.55 1.03 - f1.13 f1.15 1.18 1.20 1.26 f1.28 - 1.34 f1.37 1.40 f1.47 f1.49 1.56 f2.04 2.22 e2.25 2.28'),
t('3109', '3109', 'Mon,Tue,Wed,Thu,Fri', 'p', '3.52 4.00 4.06 - - 4.12 4.15 4.21 - - 4.27 - 4.33 e4.40 e4.43 4.52 4.59 5.13 5.16 5.19'),
t('3111', '3111', 'Mon,Tue,Wed,Thu,Fri', 'p', '4.17 - 4.30 4.34 4.37 4.40 4.43 4.50 f4.53 e4.56 4.59 f5.02 5.05 f5.12 f5.15 5.26 - 5.50 - -'),
t('3117', '3117', 'ex Sun', 'p', '4.50 4.58 5.04 5.07 e5.09 5.12 5.15 5.20 e5.22 e5.25 5.28 e5.32 5.35 f5.42 e5.45 5.50 e5.58 6.14 - -'),
t('3159', '3159', 'Sun', 'p', '8.30 8.38 - - - 8.48 8.51 8.57 - - 9.05 - 9.11 e9.18 - 9.26 e9.33 9.48 - -'),
]
