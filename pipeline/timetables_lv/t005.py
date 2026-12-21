import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 5, Cortland Branch, East Ithaca - Freeville - Cortland - Canastota: combination freight and passenger service (mixed), trains subject to delay."]
ROWS = [(0, 'East Ithaca, N.Y.', 1, 'NY'), (6.1, 'Etna, N.Y.', 0, 'NY'), (9.0, 'Freeville, N.Y.', 1, 'NY'), (12.9, 'McLean, N.Y.', 0, 'NY'), (19.4, 'Cortland, N.Y.', 1, 'NY'),
        (26.3, 'East Homer, N.Y.', 0, 'NY'), (31.3, 'Truxton, N.Y.', 0, 'NY'), (36.1, 'Cuyler, N.Y.', 0, 'NY'), (39.7, 'DeRuyter, N.Y.', 0, 'NY'), (44.3, 'Sheds Corners, N.Y.', 0, 'NY'),
        (47.9, 'New Woodstock, N.Y.', 0, 'NY'), (49.0, 'Delphi Falls, N.Y.', 0, 'NY'), (53.6, 'Cazenovia, N.Y.', 1, 'NY'), (60.4, 'Blakeslee, N.Y.', 0, 'NY'), (68.1, 'Canastota, N.Y.', 1, 'NY')]
DIR = 'down'
t = mk(SRC.format(t='5'))
T = [t('325', '325', 'Tue,Wed,Thu,Fri,Sat', 'a', '- - - - 10.00 f10.25 f10.35 f10.42 f10.50 f11.01 f11.12 f11.15 f11.55 f12.20 12.50', kind='mixed'),
     t('323', '323', 'ex Sun', 'p', '2.30 f2.42 f3.05 f3.13 3.30 - - - - - - - - - -', kind='mixed')]
