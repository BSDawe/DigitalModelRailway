import os, sys; sys.path.insert(0, os.path.dirname(__file__)); from _common import *
HEAD = HEAD0 + ["# Table 1, Through and Local Trains, Main Line, eastward: Buffalo - Geneva - Ithaca - Sayre - Wilkes-Barre - Bethlehem - Easton - Newark - New York (Pennsylvania",
        "# Station). Miles: Claude's, from the westward table's. No. 128 Geneva - Sayre; Nos. 24 and 20 start at Lehighton, Nos. 28, 26, 32 at Pittston. No. 8 The Maple Leaf in lv_t001em.",
        "# Rochester: the Rochester sections in lv_t001r*. No. 210 (Hazleton Branch): through coaches Hazleton - New York on Sundays and July 5 (with No. 20)."]
W = [(0, 'New York (Pennsylvania Station), N.Y.', 1, 'NY'), (10.0, 'Newark (Pennsylvania Station), N.J.', 1, 'NJ'), (12.7, 'Hillside, N.J.', 0, 'NJ'), (19.4, 'Clark, N.J.', 0, 'NJ'),
     (26.5, 'South Plainfield, N.J.', 1, 'NJ'), (36.4, 'Manville, N.J.', 0, 'NJ'), (51.0, 'Flemington Junction, N.J.', 1, 'NJ'), (77.0, 'Easton, Pa.', 1, 'PA'),
     (88.6, 'Bethlehem, Pa.', 1, 'PA'), (88.6, 'Bethlehem, Pa.', 1, 'PA'), (93.3, 'Allentown, Pa.', 1, 'PA'), (109.5, 'Slatington, Pa.', 1, 'PA'),
     (119.1, 'Lehighton, Pa.', 1, 'PA'), (119.1, 'Lehighton, Pa.', 1, 'PA'), (122.7, 'Mauch Chunk, Pa.', 1, 'PA'), (145.7, 'White Haven, Pa.', 1, 'PA'),
     (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (176.0, 'Wilkes-Barre, Pa.', 1, 'PA'), (184.0, 'Pittston, Pa.', 1, 'PA'), (207.0, 'Tunkhannock, Pa.', 1, 'PA'),
     (254.8, 'Towanda, Pa.', 1, 'PA'), (271.0, 'Sayre, Pa.', 1, 'PA'), (286.6, 'Van Etten, N.Y.', 0, 'NY'), (289.1, 'Spencer, N.Y.', 0, 'NY'), (301.4, 'Newfield, N.Y.', 0, 'NY'),
     (307.1, 'Ithaca, N.Y.', 1, 'NY'), (313.7, 'Willow Creek, N.Y.', 0, 'NY'), (315.8, 'Taughannock Falls, N.Y.', 0, 'NY'), (317.9, 'Trumansburg, N.Y.', 0, 'NY'),
     (324.1, 'Interlaken, N.Y.', 0, 'NY'), (327.4, 'Sheldrake Springs, N.Y.', 0, 'NY'), (330.6, 'Hayts Corners, N.Y.', 0, 'NY'), (335.0, 'Romulus, N.Y.', 0, 'NY'),
     (339.7, 'MacDougall, N.Y.', 0, 'NY'), (344.5, 'Geneva, N.Y.', 1, 'NY'), (354.4, 'Clifton Springs, N.Y.', 0, 'NY'), (359.7, 'Manchester, N.Y.', 0, 'NY'),
     (379.5, 'Rochester Junction, N.Y.', 1, 'NY'), (392.9, 'Caledonia, N.Y.', 0, 'NY'), (410.5, 'Batavia, N.Y.', 1, 'NY'), (437.7, 'Depew, N.Y.', 0, 'NY'), (447.6, 'Buffalo, N.Y.', 1, 'NY')]
ROWS = [(round(447.6 - m, 1), n, p, s) for m, n, p, s in reversed(W)]
DIR = 'down'
t = mk(SRC.format(t='1'))
D = lambda n: ' '.join(['-'] * n)
# rows (42): Buffalo Depew Batavia Caledonia RochJct Manchester Clifton Geneva MacD Romulus Hayts Sheldrake Interlaken Trumansburg Taughannock WillowCk Ithaca Newfield Spencer
# VanEtten Sayre Towanda Tunkhannock Pittston WB WB WhiteHaven MauchChunk Leh Leh Slatington Allentown Beth Beth Easton FlemJct Manville SoPlainfield Clark Hillside Newark NY
T = [
t('10', '10', 'daily', 'a', '9.10 - r9.53 b10.13 10.31 - 10.59 11.15 - - - - - - - - 12.07 - - - 1.01 1.24 2.16 2.45 3.00 3.08 4.03 4.40 4.47 4.53 - 5.30 5.38 5.48 6.08 - - 7.05 - - h7.34 7.50',
  ' The Rochester section: Rochester 10.00 a.m. - Rochester Junction 10.31.', 'The Black Diamond'),
t('4', '4', 'daily', 'p', '7.30 - 8.14 d8.34 8.52 - r9.29 9.48 - - - - - - - - 10.49 - - - 11.45 12.09 - 1.28 1.43 1.58 - - 3.37 3.42 - 4.21 4.29 4.43 5.07 l5.42 - c6.11 - - h6.44 7.00',
  ' The Rochester section: Rochester 8.10 p.m. - Rochester Junction 8.52.'),
t('128', '128', 'daily', 'a', D(7) + ' 9.10 9.23 9.33 9.43 f9.48 9.53 10.05 f10.08 f10.13 10.30 10.38 11.07 11.13 11.40 ' + D(21)),
t('28', '28', 'daily', 'a', D(23) + ' 6.24 6.39 6.45 7.37 8.14 8.21 8.26 8.39 9.02 9.14 9.14 9.33 10.05 - 10.31 - - h10.59 11.15', '', 'The John Wilkes'),
t('24', '24', 'Tue,Wed,Thu,Fri', 'a', D(29) + ' 6.15 6.28 6.50 6.58 7.02 7.20 7.51 - 8.20 - - h8.49 9.05', ' Will not run Saturday, Sunday or May 31, July 5 or September 6.'),
t('26', '26', 'Tue,Wed,Thu,Fri,Sat', 'p', D(23) + ' 12.24 12.40 12.45 1.37 2.14 2.21 2.26 2.40 3.03 3.11 3.22 3.41 4.16 p4.32 4.48 - - h5.18 5.35',
  ' Will not run Sunday or May 31, July 5 or September 6.', 'The Asa Packer'),
t('20', '20', 'Sun,Mon', 'p', D(29) + ' 4.40 - 5.15 5.23 5.28 5.49 6.22 - 6.50 - - h7.19 7.35', ' Runs Sunday, except May 30, July 4 and September 5; will run May 31, July 5 and September 6.'),
t('32', '32', 'Sun,Mon', 'p', D(23) + ' 5.10 5.25 5.30 6.23 7.00 7.07 7.18 7.33 7.57 8.05 8.10 8.33 - - 9.39 - - h10.09 10.25', ' Runs Sunday and May 31, July 5 and September 6.', 'The Asa Packer'),
]
