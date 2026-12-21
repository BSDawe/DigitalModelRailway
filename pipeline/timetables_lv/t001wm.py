import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 1 westward: No. 7 The Maple Leaf (\"does not run via Ithaca\": the main line Sayre - Geneva), New York - Depew - Buffalo;",
        "# through passengers change at Depew to the CN Maple Leaf (Brendan, 21 Dec 2026): the Niagara Falls 5.11 and Suspension Bridge 5.18 rows are the CN train's times, left to on_build."]
ROWS = [(0, 'New York (Pennsylvania Station), N.Y.', 1, 'NY'), (10.0, 'Newark (Pennsylvania Station), N.J.', 1, 'NJ'), (12.7, 'Hillside, N.J.', 0, 'NJ'), (19.4, 'Clark, N.J.', 0, 'NJ'),
        (26.5, 'South Plainfield, N.J.', 1, 'NJ'), (36.4, 'Manville, N.J.', 0, 'NJ'), (51.0, 'Flemington Junction, N.J.', 1, 'NJ'), (77.0, 'Easton, Pa.', 1, 'PA'),
        (88.6, 'Bethlehem, Pa.', 1, 'PA'), (88.6, 'Bethlehem, Pa.', 1, 'PA'), (93.3, 'Allentown, Pa.', 1, 'PA'), (109.5, 'Slatington, Pa.', 1, 'PA'),
        (119.1, 'Lehighton, Pa.', 1, 'PA'), (119.1, 'Lehighton, Pa.', 1, 'PA'), (122.7, 'Mauch Chunk, Pa.', 1, 'PA'), (145.7, 'White Haven, Pa.', 1, 'PA'),
        (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (184.0, 'Pittston, Pa.', 1, 'PA'), (207.0, 'Tunkhannock, Pa.', 1, 'PA'),
        (254.8, 'Towanda, Pa.', 1, 'PA'), (271.0, 'Sayre, Pa.', 1, 'PA'), (344.5, 'Geneva, N.Y.', 1, 'NY'), (354.4, 'Clifton Springs, N.Y.', 0, 'NY'), (359.7, 'Manchester, N.Y.', 0, 'NY'),
        (379.5, 'Rochester Junction, N.Y.', 1, 'NY'), (392.9, 'Caledonia, N.Y.', 0, 'NY'), (410.5, 'Batavia, N.Y.', 1, 'NY'), (437.7, 'Depew, N.Y.', 0, 'NY'),
        (447.6, 'Buffalo, N.Y.', 1, 'NY')]
DIR = 'down'
t = mk(SRC.format(t='1'))
T = [t('7', '7', 'daily', 'p', '6.20 n6.36 - - 7.06 - e7.33 8.09 8.25 8.39 8.51 - 9.22 9.27 9.37 - 11.06 11.18 11.34 j12.01 12.56 1.23 2.49 - - - - - 4.22 4.42',
       ' Through passengers change at Depew to the CN Maple Leaf for Hamilton, Toronto (7.55 a.m.) and Chicago (Niagara Falls, N.Y. 5.11, Suspension Bridge 5.18 a.m., printed in this column, are the CN train).', 'The Maple Leaf')]
