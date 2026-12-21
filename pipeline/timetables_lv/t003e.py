import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
import t003
HEAD = HEAD0 + ["# Table 3, Auburn and Ithaca Branch, Auburn - Ithaca."]
ROWS = [(round(42.8 - m, 1), n, p, s) for m, n, p, s in reversed(t003.ROWS)]
DIR = 'down'
t = mk(SRC.format(t='3'))
T = [t('302', '302', 'ex Sun', 'a', '10.05 f10.10 f10.13 - f10.20 10.25 - 10.34 10.41 - 10.57 f11.07 f11.12 11.21 11.24 f11.31 11.45')]
