import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 2, Hazleton Branch, Hazleton - Ashmore - Weatherly - Mauch Chunk - Lehighton. No. 210: on Sundays and July 5 through coaches to Philadelphia and New York."]
ROWS = [(0, 'Hazleton, Pa.', 1, 'PA'), (2.4, 'Stockton, Pa.', 0, 'PA'), (4.4, 'Ashmore, Pa.', 0, 'PA'), (9.5, 'Weatherly, Pa.', 1, 'PA'), (22.8, 'Mauch Chunk, Pa.', 1, 'PA'), (26.4, 'Lehighton, Pa.', 1, 'PA')]
DIR = 'down'
t = mk(SRC.format(t='2'))
T = [t('208', '208', 'ex Sun', 'a', '3.40 - 3.54 4.04 4.28 4.35'), t('228', '228', 'daily', 'a', '7.20 - 7.34 7.44 8.08 8.15'), t('202', '202', 'daily', 'a', '11.40 - 11.54 12.04 12.29 12.36'),
     t('226', '226', 'Tue,Wed,Thu,Fri,Sat', 'p', '1.15 - 1.29 1.39 2.03 2.10'),
     t('210', '210', 'daily', 'p', '3.35 - 3.49 3.59 4.25 4.32', ' On Sundays and July 5 through coaches Hazleton - Philadelphia (Reading Terminal 7.30 p.m.) and New York (Pennsylvania Station 7.35 p.m.).'),
     t('232', '232', 'Sun,Mon', 'p', '6.05 - 6.19 6.29 6.53 7.00'), t('200', '200', 'Tue,Wed,Thu,Fri,Sat', 'p', '8.10 - 8.24 8.34 8.58 9.05')]
