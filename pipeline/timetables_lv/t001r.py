import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 1: the Rochester sections of the main-line trains, Rochester Junction - Rochester (Rochester 392.7 mi, Rochester Junction 379.5: 13.2 mi).",
        "# Unnumbered (Brendan, 8 Dec 2026: a section without a number of its own is shown without one; the train it runs with is named in the note)."]
ROWS = [(0, 'Rochester Junction, N.Y.', 1, 'NY'), (13.2, 'Rochester, N.Y.', 1, 'NY')]
DIR = 'down'
t = mk(SRC.format(t='1'))
T = [t('R9', 'Train', 'daily', 'p', '7.10 7.36', ' Rochester section of No. 9, The Black Diamond (from New York).'),
     t('R15', 'Train', 'Mon', 'a', '7.16 7.45', ' Rochester section of No. 15, The Star (from New York Sunday night).'),
     t('R11', 'Train', 'Tue,Wed,Thu,Fri,Sat,Sun', 'a', '8.17 8.46', ' Rochester section of No. 11, The Star (from New York).'),
     t('R10', 'Train', 'daily', 'a', '10.31 11.11', ' Rochester section of No. 10, The Black Diamond (from Buffalo).'),
     t('R4', 'Train', 'daily', 'p', '8.52 9.26', ' Rochester section of No. 4 (from Buffalo).')]
