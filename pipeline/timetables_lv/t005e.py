import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
import t005
HEAD = HEAD0 + ["# Table 5, Cortland Branch, Canastota - Cortland - Freeville - East Ithaca: combination freight and passenger service (mixed)."]
ROWS = [(round(68.1 - m, 1), n, p, s) for m, n, p, s in reversed(t005.ROWS)]
DIR = 'down'
t = mk(SRC.format(t='5'))
T = [t('322', '322', 'ex Sun', 'a', '- - - - - - - - - - 11.30 f11.45 12.05 f12.15 12.30', kind='mixed'),
     t('324', '324', 'Tue,Wed,Thu,Fri,Sat', 'p', '2.50 f3.15 f3.55 f4.06 f4.15 f4.25 f4.35 f4.45 f4.55 f5.05 5.25 - - - -', kind='mixed')]
