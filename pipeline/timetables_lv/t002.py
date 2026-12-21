import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 2, Hazleton Branch, Lehighton - Mauch Chunk - Weatherly - Ashmore - Hazleton. Stockton (24.0): f, no times. No. 219: Mondays only (from No. 15 at Lehighton)."]
ROWS = [(0, 'Lehighton, Pa.', 1, 'PA'), (3.6, 'Mauch Chunk, Pa.', 1, 'PA'), (16.9, 'Weatherly, Pa.', 1, 'PA'), (22.0, 'Ashmore, Pa.', 0, 'PA'), (24.0, 'Stockton, Pa.', 0, 'PA'), (26.4, 'Hazleton, Pa.', 1, 'PA')]
DIR = 'down'
t = mk(SRC.format(t='2'))
T = [t('219', '219', 'Mon', 'a', '12.33 12.41 1.04 1.16 - 1.30'), t('211', '211', 'ex Sun', 'a', '5.10 5.22 5.51 6.08 - 6.22'),
     t('225', '225', 'ex Sun', 'a', '10.30 10.40 11.06 11.21 - 11.35'), t('221', '221', 'Sun', 'a', '10.50 10.58 11.23 11.35 - 11.49'),
     t('209', '209', 'daily', 'p', '1.00 1.08 1.36 1.54 - 2.08'), t('231', '231', 'Sat', 'p', '3.15 3.23 3.47 4.02 - 4.16'),
     t('229', '229', 'ex Sun', 'p', '7.37 7.45 8.09 8.24 - 8.38'), t('239', '239', 'Sun', 'p', '8.20 8.28 8.52 9.07 - 9.21'), t('207', '207', 'daily', 'p', '9.30 9.38 10.03 10.15 - 10.29')]
