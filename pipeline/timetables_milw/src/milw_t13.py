import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
SRC = 'Official Guide, May 1948, Table 13, February 22, 1948'
H0 = ["Milwaukee Road, Table 13, Chicago - Milwaukee - Waukesha - Madison - Prairie du Chien - Marquette (Official Guide, May 1948, page 989; table dated February 22, 1948;",
 "Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t013.png). CENTRAL TIME. Miles from Chicago (via Milwaukee and Waukesha). NOT BUILT YET.",
 'Entered as two files: milw_t013 (Milwaukee - Waukesha - Milton - Janesville) and milw_t013m (Madison - Prairie du Chien - Marquette). Not entered: the Chicago - Milwaukee rows',
 '(Nos. 3 ... 58; their Chicago - Milwaukee trains, e.g. No. 23 Chicago *3.45 - Milwaukee 5.10 p.m., No. 7 *6.20 - 7.40, No. 19 section sign 5.15 - 6.35, Nos. 101 1.00 - 2.15,',
 'No. 55 *1.30 - 3.05 a.m.; up No. 28 Milwaukee *12.01 - Chicago 1.21, No. 46 *4.00 - 5.20, No. 14 *8.05 - 9.40, No. 58 *9.00 / section 9.00 - 10.30 p.m., are in Table 1 or',
 'milw_t017c, Table 17); the Janesville - Madison rows (Table 16 has every train with all its stops); the columns marked "Via Watertown, See Table 17".']
S = '''85 Milwaukee*
90 Wauwatosa
99 Brookfield
106 Waukesha*
113 Genesee
116 North Prairie
122 Eagle
127 Palmyra
136 Whitewater*
142 Lima Center
147 Milton
156 Janesville*'''
ST = stations(S, lambda i: ('Wis.', 'WI'), lambda i: 'C')
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
T = [train(ST, 'No21', '21', 'down', 'daily', 'a', '', full('8.20,8.31,8.50,9.04,9.17,f9.21,9.28,9.36,9.50,9.58,10.10,10.30'), SRC, links='joins 117 at Janesville (to Mineral Point, Table 19, column 117-21)'),
 train(ST, 'No23', '23', 'down', 'daily', 'p', '', full('5.40,f5.52,6.15,6.32,6.47,6.54,7.04,7.14,7.30,f7.40,7.50,8.15'), SRC, links='joins 11 (The Sioux) at Janesville (column 7-11; lv. Janesville *8.49, Table 16)'),
 train(ST, 'No20', '20', 'up', 'daily', 'a', '', full('11.26,11.13,11.00,10.45,10.31,10.25,10.14,10.05,9.50,9.36,9.26,9.05'), SRC, links='connection from 28 / 20 (The Varsity) at Janesville (Table 16); on to Chicago as No. 28 (Milwaukee *12.01 - Chicago 1.21 p.m.; column 20-8)'),
 train(ST, 'No118m', '118', 'up', 'daily', 'p', '', full('8.15,8.00,7.45,7.32,7.17,7.12,7.04,6.54,6.37,f6.26,6.18,5.58'), SRC, links='Milwaukee section of 118 (The Marquette) at Janesville (column 118-6; Table 16)')]
write('milw_t013.csv', H0 + ['This file: Milwaukee - Janesville (Madison Division). Milton prints arr. / lve. rows (same times): one row. The Milton Jn. row (no mileage printed; No. 20 "f" with',
 'no time) is not entered. Brookfield 6.15 (No. 23) has a square: "Will wait for passengers from Train 23" (legend). f stops on signal.'], ST, T)
S2 = '''197 Madison*
204 Middleton
212 Cross Plains
216 Black Earth
220 Mazomanie
226 Arena
234 Spring Green
240 Lone Rock*
247 Avoca
253 Muscoda
259 Blue River
267 Boscobel*
273 Woodman
277 Wauzeka
287 Bridgeport
294 Prairie du Chien*
296 Marquette*'''
S2T = stations(S2, lambda i: ('Iowa', 'IA') if i == 16 else ('Wis.', 'WI'), lambda i: 'C')
T2 = [train(S2T, 'No3', '3', 'down', 'daily', 'a', 'The Marquette', {0:'1.34',7:'2.25',11:'2.56',15:'3.40',16:'3.55'}, SRC, links='from Chicago (Table 16); same 3 at Marquette (Table 11)'),
 train(S2T, 'No11', '11', 'down', 'daily', 'p', 'The Sioux', full('10.00,-,-,-,10.29,-,10.46,11.02,b11.11,11.21,b11.31,11.46,-,12.01,-,12.30,12.48'), SRC, links='from Chicago (Table 16), joined by 23 at Janesville and 111 (via Watertown, Table 17) at Madison; same 11 at Marquette (Table 11)'),
 train(S2T, 'No33', '33', 'down', 'ex Sun', 'a', '', full('9.50,10.25,10.47,10.59,11.09,11.19,11.33,11.59,12.09,12.22,12.37,12.57,1.07,1.17,1.37,1.45,2.00'), SRC, links='connection from 33 (Milwaukee *7.35 a.m. via Watertown, Table 17; column 55-33)'),
 train(S2T, 'No22', '22', 'up', 'daily', 'a', 'The Sioux', {16:'2.32',15:'2.46',11:'3.23',7:'4.07',0:'5.11'}, SRC, links='same 22 at Marquette (Table 11); on to Chicago (Table 16)'),
 train(S2T, 'No32', '32', 'up', 'ex Sun', 'a', '', full('9.15,8.58,8.38,8.28,8.20,8.06,7.49,7.35,7.18,7.03,6.48,6.32,6.17,6.08,5.48,5.35,5.15'), SRC),
 train(S2T, 'No118', '118', 'up', 'daily', 'p', 'The Marquette', {16:'2.42',15:'2.51',11:'3.19',9:'3.33',7:'3.48',6:'r3.56',0:'4.38'}, SRC, links='same 118 at Marquette (Table 11); on to Chicago (Table 16) and Milwaukee (milw_t013)')]
write('milw_t013m.csv', H0 + ['This file: Madison - Marquette (Iowa). Nos. 3, 11, 33 and 22 / 118 continue by Table 11 at Marquette; Table 11 is entered from Marquette west only.',
 'Columns 7 (111-11) and 23 (7-11) both show No. 11 from Madison 10.00 p.m. (via Watertown and via Waukesha / Janesville): one trip.',
 'Signs kept as printed where a letter (legend, page 989): b stops to leave revenue passengers from Madison and east or take for west of Marquette; r stops Sunday to leave from',
 'west of Marquette. No. 22: r and j stops with no time (Middleton ... Bridgeport) not entered. Dropped: sharp (No. 3 Boscobel 2.56: stops Sunday only to leave revenue',
 'passengers), bullet (No. 118 Muscoda 3.33: stops to take passengers for Madison, Milwaukee and Chicago).'], S2T, T2)
