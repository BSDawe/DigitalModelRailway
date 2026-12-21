import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 1: the Rochester sections of the main-line trains, Rochester - Rochester Junction (joining the main-line train there; arrival at the junction = its time)."]
ROWS = [(0, 'Rochester, N.Y.', 1, 'NY'), (13.2, 'Rochester Junction, N.Y.', 1, 'NY')]
DIR = 'down'
t = mk(SRC.format(t='1'))
T = [t('R15', 'Train', 'Mon', 'a', 'x6.30 7.16', ' Rochester section of No. 15, The Star (to Buffalo).'),
     t('R11', 'Train', 'Tue,Wed,Thu,Fri,Sat,Sun', 'a', '7.40 8.17', ' Rochester section of No. 11, The Star (to Buffalo).'),
     t('R10', 'Train', 'daily', 'a', '10.00 10.31', ' Rochester section of No. 10, The Black Diamond (to New York).'),
     t('R4', 'Train', 'daily', 'p', '8.10 8.52', ' Rochester section of No. 4 (to New York).')]
