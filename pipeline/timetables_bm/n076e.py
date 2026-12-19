HEAD = ['# Boston & Maine public timetable, April 24, 1949, Table 76, Boston - Lancaster (the Central Massachusetts line) (Wikimedia Commons; private repo scans/bm_1949_04/).',
        '# The 1949 timetable stands in for 1948 (Brendan: used only where the May 1948 Guide prints no schedule). EASTERN STANDARD TIME. Holiday signs (the 1949 list names July 4) ignored.',
        '# Signs: ‡ except Saturdays; k Saturdays only; □ (read as running); e, f, v stop signs. Waltham is printed Waltham (No.). Sunday No. 5000 runs via Ayer: left out.']
ROWS = [(0.0, 'Lancaster, Mass.', 1, 'MA'),
        (1.1, 'Thayer, Mass.', 1, 'MA'),
        (2.4, 'Clinton, Mass.', 1, 'MA'),
        (8.0, 'Berlin, Mass.', 1, 'MA'),
        (11.7, 'Hudson, Mass.', 1, 'MA'),
        (14.0, 'Gleasondale, Mass.', 1, 'MA'),
        (15.6, 'Ordway, Mass.', 1, 'MA'),
        (19.7, 'South Sudbury, Mass.', 1, 'MA'),
        (20.8, 'East Sudbury, Mass.', 1, 'MA'),
        (22.9, 'Wayland, Mass.', 1, 'MA'),
        (24.2, 'Tower Hill, Mass.', 1, 'MA'),
        (25.7, 'Cherry Brook, Mass.', 1, 'MA'),
        (26.5, 'Weston, Mass.', 1, 'MA'),
        (29.0, 'Waltham Highlands, Mass.', 1, 'MA'),
        (29.6, 'Waltham North, Mass.', 1, 'MA'),
        (31.1, 'Clematis Brook, Mass.', 1, 'MA'),
        (32.0, 'Waverley, Mass.', 1, 'MA'),
        (33.0, 'Belmont, Mass.', 1, 'MA'),
        (36.0, 'Cambridge, Mass.', 1, 'MA'),
        (39.4, 'Boston, Mass.', 1, 'MA')]
DIR = 'down'
SRC = 'Boston & Maine public timetable, April 24, 1949 (Table 76); standing in for 1948 (no schedule in the May 1948 Guide).'
def t(col, num, days, mer, cells, note='', name=''): return (col, num, days, mer, 'passenger', name, SRC + note, cells)
T = [
t('3100', '3100', 'ex Sun', 'a', '- - 5.18 f5.29 5.36 f5.40 f5.43 5.49 f5.52 5.56 - - 6.03 6.07 6.09 v6.12 6.14 - 6.21 6.29'),
t('3104', '3104', 'ex Sun', 'a', '- - 6.10 6.23 6.31 f6.35 f6.38 6.45 f6.48 6.52 f6.55 f6.58 7.01 7.06 7.08 7.11 - 7.15 7.22 7.30'),
t('3106', '3106', 'Mon,Tue,Wed,Thu,Fri', 'a', '6.50 6.53 6.56 - 7.18 - - 7.30 - 7.35 7.38 - 7.43 7.48 7.50 - - 7.56 8.02 8.10'),
t('3112', '3112', 'Mon,Tue,Wed,Thu,Fri', 'a', '- - 8.43 f8.54 9.02 f9.05 f9.08 9.16 - 9.21 - f9.27 9.29 9.33 9.35 - f9.40 - 9.47 9.55'),
t('3160', '3160', 'Sun', 'p', '- - 6.11 f6.28 6.36 f6.41 f6.44 6.50 f6.53 6.57 - - 7.04 7.08 7.10 - 7.15 - 7.22 7.30'),
]
