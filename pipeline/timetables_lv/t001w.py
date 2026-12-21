import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 1, Through and Local Trains, Main Line, westward: New York (Pennsylvania Station) - Newark - Easton - Bethlehem - Wilkes-Barre - Sayre - Ithaca - Geneva - Buffalo.",
        "# New York - Newark over the Pennsylvania R.R. (Newark not given a mileage: 10.0 is Claude's). No. 31 ends at Lehighton; No. 127 (a number printed mid-column) runs Sayre - Geneva.",
        "# Rochester: the Rochester sections run Rochester Junction - Rochester (lv_t001r*). No. 7 The Maple Leaf (not via Ithaca) in lv_t001wm."]
ROWS = [(0, 'New York (Pennsylvania Station), N.Y.', 1, 'NY'), (10.0, 'Newark (Pennsylvania Station), N.J.', 1, 'NJ'), (12.7, 'Hillside, N.J.', 0, 'NJ'), (19.4, 'Clark, N.J.', 0, 'NJ'),
        (26.5, 'South Plainfield, N.J.', 1, 'NJ'), (36.4, 'Manville, N.J.', 0, 'NJ'), (51.0, 'Flemington Junction, N.J.', 1, 'NJ'), (77.0, 'Easton, Pa.', 1, 'PA'),
        (88.6, 'Bethlehem, Pa.', 1, 'PA'), (88.6, 'Bethlehem, Pa.', 1, 'PA'), (93.3, 'Allentown, Pa.', 1, 'PA'), (109.5, 'Slatington, Pa.', 1, 'PA'),
        (119.1, 'Lehighton, Pa.', 1, 'PA'), (119.1, 'Lehighton, Pa.', 1, 'PA'), (122.7, 'Mauch Chunk, Pa.', 1, 'PA'), (145.7, 'White Haven, Pa.', 1, 'PA'),
        (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (184.0, 'Pittston, Pa.', 1, 'PA'), (207.0, 'Tunkhannock, Pa.', 1, 'PA'),
        (254.8, 'Towanda, Pa.', 1, 'PA'), (271.0, 'Sayre, Pa.', 1, 'PA'), (286.6, 'Van Etten, N.Y.', 0, 'NY'), (289.1, 'Spencer, N.Y.', 0, 'NY'), (301.4, 'Newfield, N.Y.', 0, 'NY'),
        (307.1, 'Ithaca, N.Y.', 1, 'NY'), (313.7, 'Willow Creek, N.Y.', 0, 'NY'), (315.8, 'Taughannock Falls, N.Y.', 0, 'NY'), (317.9, 'Trumansburg, N.Y.', 0, 'NY'),
        (324.1, 'Interlaken, N.Y.', 0, 'NY'), (327.4, 'Sheldrake Springs, N.Y.', 0, 'NY'), (330.6, 'Hayts Corners, N.Y.', 0, 'NY'), (335.0, 'Romulus, N.Y.', 0, 'NY'),
        (339.7, 'MacDougall, N.Y.', 0, 'NY'), (344.5, 'Geneva, N.Y.', 1, 'NY'), (354.4, 'Clifton Springs, N.Y.', 0, 'NY'), (359.7, 'Manchester, N.Y.', 0, 'NY'),
        (379.5, 'Rochester Junction, N.Y.', 1, 'NY'), (392.9, 'Caledonia, N.Y.', 0, 'NY'), (410.5, 'Batavia, N.Y.', 1, 'NY'), (437.7, 'Depew, N.Y.', 0, 'NY'),
        (447.6, 'Buffalo, N.Y.', 1, 'NY'), (461.7, 'Niagara Falls, N.Y.', 1, 'NY'), (463.5, 'Suspension Bridge, N.Y.', 1, 'NY')]
DIR = 'down'
t = mk(SRC.format(t='1'))
D = lambda n: ' '.join(['-'] * n)
T = [
t('25', '25', 'ex Sun', 'a', '6.50 n7.05 - - 7.34 y7.47 8.05 8.42 8.58 9.07 9.30 9.52 10.06 10.16 10.25 11.03 11.56 12.07 12.22 ' + D(25), '', 'The Asa Packer'),
t('21', '21', 'Sun', 'a', '7.50 n8.05 - - 8.35 - 9.01 9.35 9.51 9.56 10.07 10.28 10.41 10.46 10.54 r11.31 12.26 12.26 12.41 ' + D(25), '', 'The Asa Packer'),
t('9', '9', 'daily', 'a', '9.55 n10.10 - - 10.39 - 11.06 11.40 11.56 12.05 12.17 - 12.48 12.53 1.01 - 2.28 2.34 2.49 3.16 4.12 4.38 - - - 5.30 - - - - - - - - 6.26 6.39 - 7.10 - g7.44 - 8.25 - -',
  ' The Rochester section: Rochester Junction 7.10 - Rochester 7.36 p.m.', 'The Black Diamond'),
t('31', '31', 'Sat', 'p', '12.15 n12.30 g12.45 - 1.02 - 1.29 2.05 2.21 2.26 2.36 r2.57 3.10 ' + D(31), ' Ends at Lehighton (on to Mauch Chunk by the Hazleton Branch trains).'),
t('127', '127', 'daily', 'p', D(21) + ' 2.20 2.47 2.53 3.12 3.26 f3.38 f3.42 3.48 3.59 f4.04 4.10 4.16 4.27 4.40 ' + D(9)),
t('23', '23', 'Tue,Wed,Thu,Fri', 'p', '3.10 n3.24 - - 3.52 - 4.19 4.50 5.06 5.09 5.18 5.42 5.55 ' + D(31), ' Will not run Saturday, Sunday or May 31, July 5 or September 6.'),
t('29', '29', 'ex Sun', 'p', '4.31 n4.48 - - 5.18 - 5.46 6.21 6.37 6.42 6.53 7.14 7.28 7.34 7.42 g8.19 9.11 9.18 9.33 ' + D(25), '', 'The John Wilkes'),
t('39', '39', 'Sun', 'p', '5.20 n5.35 - - 6.05 - 6.32 7.07 7.23 7.28 7.39 8.00 8.13 8.18 8.26 g9.03 9.55 9.58 10.13 ' + D(25), '', 'The John Wilkes'),
t('19', '19', 'Sun', 'p', '9.10 n9.25 - - i9.55 - - 10.56 11.12 11.17 11.28 - 11.59 ' + D(31), ' Runs Sundays only, except May 30, July 4 and September 5.'),
t('15', '15', 'Sun', 'p', '9.25 n9.40 - - i10.10 - - 11.12 11.28 x11.37 11.51 - 12.23 12.28 12.37 - 2.09 2.19 2.37 3.08 4.06 4.33 - - - q5.25 - - - - - - - - 6.23 r6.37 6.47 7.16 r7.32 r7.54 - x8.35 - -',
  ' Sunday nights (Monday mornings west of Lehighton). The Rochester section: Rochester Junction 7.16 - Rochester 7.45 a.m.', 'The Star'),
t('11', '11', 'ex Sun', 'p', '10.45 n11.00 - - - - - 12.28 12.44 12.55 1.13 - 1.45 1.50 - - 3.28 3.38 - - 5.14 5.44 - - - q6.38 - - - - - - - - 7.30 a7.43 - 8.17 - - - 9.30 - -',
  ' The Rochester section: Rochester Junction 8.17 - Rochester 8.46 a.m.', 'The Star'),
]
