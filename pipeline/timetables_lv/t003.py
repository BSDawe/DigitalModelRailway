import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 3, Auburn and Ithaca Branch, Ithaca - Auburn (eastward page). Triangle: non-agency stations."]
ROWS = [(0, 'Ithaca, N.Y.', 1, 'NY'), (3.6, "McKinney's, N.Y.", 0, 'NY'), (6.9, 'Portland Point, N.Y.', 0, 'NY'), (8.0, 'Ludlowville, N.Y.', 0, 'NY'), (12.2, 'Lansing, N.Y.', 0, 'NY'),
        (14.5, 'Lake Ridge, N.Y.', 0, 'NY'), (18.9, 'Kings Ferry, N.Y.', 0, 'NY'), (23.2, 'Willets, N.Y.', 0, 'NY'), (26.2, 'Aurora, N.Y.', 1, 'NY'), (28.8, 'Levanna, N.Y.', 0, 'NY'),
        (31.4, "Farley's, N.Y.", 0, 'NY'), (32.9, 'Union Springs, N.Y.', 1, 'NY'), (35.2, 'Cayuga Junction, N.Y.', 0, 'NY'), (36.2, 'Cross Roads, N.Y.', 0, 'NY'),
        (38.3, 'Oakwood, N.Y.', 0, 'NY'), (39.9, 'Half Acre, N.Y.', 0, 'NY'), (42.8, 'Auburn, N.Y.', 1, 'NY')]
DIR = 'down'
t = mk(SRC.format(t='3'))
T = [t('301', '301', 'ex Sun', 'a', '6.45 f6.55 7.01 7.05 f7.13 f7.18 7.27 - 7.43 7.48 - 7.57 f8.03 - f8.14 f8.17 8.25')]
