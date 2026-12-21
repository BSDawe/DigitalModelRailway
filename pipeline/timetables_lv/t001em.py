import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 1 eastward: No. 8 The Maple Leaf (Toronto 6.30 p.m. by the CN; handed off at Suspension Bridge), Suspension Bridge - Niagara Falls - Buffalo - Geneva - Sayre",
        "# (not via Ithaca) - Wilkes-Barre - Bethlehem - New York (Pennsylvania Station). Miles: Claude's (westward miles, Suspension Bridge 0)."]
W = [(0, 'New York (Pennsylvania Station), N.Y.', 1, 'NY'), (10.0, 'Newark (Pennsylvania Station), N.J.', 1, 'NJ'), (12.7, 'Hillside, N.J.', 0, 'NJ'), (19.4, 'Clark, N.J.', 0, 'NJ'),
     (26.5, 'South Plainfield, N.J.', 1, 'NJ'), (36.4, 'Manville, N.J.', 0, 'NJ'), (51.0, 'Flemington Junction, N.J.', 1, 'NJ'), (77.0, 'Easton, Pa.', 1, 'PA'),
     (88.6, 'Bethlehem, Pa.', 1, 'PA'), (88.6, 'Bethlehem, Pa.', 1, 'PA'), (93.3, 'Allentown, Pa.', 1, 'PA'), (109.5, 'Slatington, Pa.', 1, 'PA'),
     (119.1, 'Lehighton, Pa.', 1, 'PA'), (119.1, 'Lehighton, Pa.', 1, 'PA'), (122.7, 'Mauch Chunk, Pa.', 1, 'PA'), (145.7, 'White Haven, Pa.', 1, 'PA'),
     (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (184.0, 'Pittston, Pa.', 1, 'PA'), (207.0, 'Tunkhannock, Pa.', 1, 'PA'),
     (254.8, 'Towanda, Pa.', 1, 'PA'), (271.0, 'Sayre, Pa.', 1, 'PA'), (344.5, 'Geneva, N.Y.', 1, 'NY'), (354.4, 'Clifton Springs, N.Y.', 0, 'NY'), (359.7, 'Manchester, N.Y.', 0, 'NY'),
     (379.5, 'Rochester Junction, N.Y.', 1, 'NY'), (392.9, 'Caledonia, N.Y.', 0, 'NY'), (410.5, 'Batavia, N.Y.', 1, 'NY'), (437.7, 'Depew, N.Y.', 0, 'NY'),
     (447.6, 'Buffalo, N.Y.', 1, 'NY'), (461.7, 'Niagara Falls, N.Y.', 1, 'NY'), (463.5, 'Suspension Bridge, N.Y.', 1, 'NY')]
ROWS = [(round(463.5 - m, 1), n, p, s) for m, n, p, s in reversed(W)]
DIR = 'down'
t = mk(SRC.format(t='1'))
# rows: SB NF Buffalo Depew Batavia Caledonia RochJct Manchester Clifton Geneva Sayre Towanda Tunkhannock Pittston WB WB WhiteHaven MauchChunk Leh Leh Slatington Allentown Beth Beth
# Easton FlemJct Manville SoPlainfield Clark Hillside Newark NY
T = [t('8', '8', 'daily', 'p', '9.00 9.10 9.40 10.03 - - - - - 11.44 1.14 - - - 3.07 3.13 - 4.45 4.52 4.59 - 5.35 5.43 5.53 6.13 6.47 - 7.15 - - h7.44 8.00',
       ' From Chicago and Toronto (6.30 p.m.) by the CN.', 'The Maple Leaf')]
