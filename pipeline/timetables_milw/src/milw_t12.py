import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''281 La Crosse*
284 La Crescent
289 Hokah
295 Mound Prairie
302 Houston
306 Perkins
313 Rushford
318 Peterson
327 Whalan
331 Lanesboro
337 Isinours
342 Fountain
350 Wykoff
357 Spring Valley
366 Grand Meadow
373 Dexter
381 Brownsdale
389 Austin*
393 Oakland
398 Hollandale Junction
401 Hayward
408 Albert Lea*
418 Alden
427 Wells
436 Easton
442 Delavan
449 Winnebago
454 Huntley
460 Granada
466 Fairmont*
474 Welcome
480 Sherburn
487 Alpha
493 Jackson*
504 Lakefield
512 Okabena
515 Miloma
523 Kinbrae
529 Fulda
539 Iona Lake
548 Chandler
558 Edgerton
565 Hatfield
572 Pipestone*
578 Airlie
587 Flandreau*
591 Egan
593 Sioux Falls Junction
601 Colman
609 Wentworth
617 Madison*
623 Junius
630 Winfred
638 Howard
642 Vilas
647 Roswell
651 Fedora
658 Artesian
667 Forestburg
676 Woonsocket*
684 Lane
692 Wessington Springs*'''
ST = stations(S, lambda i: ('Wis.', 'WI') if i == 0 else ('Minn.', 'MN') if i <= 43 else ('S. Dak.', 'SD'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 12, March 1948'
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
T = [
 train(ST, 'No105', '105', 'down', 'ex Sun', 'p', '', seq(0, '4.00,4.10,4.45,f4.55,5.30,f5.40,6.15,6.30,f6.50,7.45,8.30,9.00,9.15,9.35,10.10,10.35,10.50,11.15'), SRC, kind='mixed', links='connection from 5 at La Crosse (The Morning Hiawatha, arr. 3.32 p.m., Table 1)'),
 train(ST, 'No157', '157', 'down', 'ex Sun', 'a', '', seq(0, '3.05,3.15,3.25,3.35,3.48,f3.54,4.08,4.17,4.35,4.45,f4.55,5.15,5.28,5.45,6.05,6.19,6.36,6.55'), SRC, kind='motor'),
 train(ST, 'No203', '203', 'down', 'ex Sun', 'a', '', seq(17, '7.50,8.08,-,8.21,8.50,9.08,9.27,9.44,9.55,10.08,10.16,10.27,10.42,10.58,11.08,11.20,ar 11.35 / lv 11.42,12.05,12.21,12.28,12.40,12.53,1.10,1.30,1.47,f2.00,2.13,f2.25,2.40,2.46,-,3.05,3.20,3.35'), SRC,
   links='from Chicago as 3-103 (The Marquette, Chicago *10.30 p.m. - Austin *7.30 a.m., Tables 11 and 14); same 303 at Madison (column 3-103-203-303)'),
 train(ST, 'No303', '303', 'down', 'ex Sun', 'p', '', seq(50, '3.45,4.02,4.18,4.50,5.00,5.12,5.25,5.45,6.09,ar 6.35 / lv 8.00,8.25,8.45'), SRC, links='same 203 at Madison'),
 train(ST, 'No322', '322', 'up', 'ex Sun', 'a', '', seq(50, '8.35,8.10,7.45,7.20,6.55,6.42,6.30,6.15,5.50,5.25,4.20,4.00'), SRC, links='same 222 at Madison (column 322-222-122-22)'),
 train(ST, 'No222', '222', 'up', 'ex Sun', 'a', '', seq(17, '6.45,f6.20,-,6.00,5.35,5.10,4.50,4.25,4.10,3.50,3.40,3.25,3.10,2.50,2.40,2.22,ar 1.50 / lv 2.10,1.20,12.59,12.53,12.40,12.22,11.58,11.40,11.18,11.01,10.44,f10.31,10.15,10.04,ar 9.59 / lv 10.00,9.40,9.25,9.10'), SRC,
   links='same 322 at Madison; on as 122-22 Austin *10.40 p.m. - Chicago *8.50 a.m. (The Marquette and The Sioux, Tables 14 and 11)'),
 train(ST, 'No158', '158', 'up', 'ex Sun', 'a', '', seq(0, '1.05,12.50,12.38,12.27,12.16,f12.06,11.56,11.46,11.30,11.20,f11.06,10.53,10.38,10.22,10.05,9.53,9.37,9.20'), SRC, kind='motor', links='connection to 100 at La Crosse (The Afternoon Hiawatha, lv. 3.08 p.m., Table 1)'),
 train(ST, 'No172', '172', 'up', 'ex Sun', 'p', '', seq(0, '8.00,7.00,6.45,f6.20,6.00,f5.40,5.20,4.45,4.15,4.00,f3.05,2.40,2.15,1.50,1.25,1.05,12.40,12.15'), SRC, kind='mixed'),
]
head = ['Milwaukee Road, Table 12, Chicago - La Crosse - Austin - Sioux Falls - Wessington Springs (Official Guide, May 1948, page 988; table dated March 1948; Brendan\'s image,',
 '30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t012.png, printed sideways). CENTRAL TIME. Miles from Chicago. All trains dagger (daily except Sunday). NOT BUILT YET.',
 'Not entered: the Chicago / Milwaukee - La Crosse rows (No. 5 Chicago 10.30, Milwaukee 11.52, La Crosse 3.32 p.m.; No. 100 La Crosse 3.08 - Milwaukee 5.55 - Chicago 7.15 p.m.:',
 'Table 1); Chicago - Austin (Nos. 3-103 *10.30 p.m. - *7.30 a.m.; 122-22 *10.40 p.m. - *8.50 a.m.: Tables 11 and 14); motor Nos. 315 / 316 Sioux Falls - Sioux Falls Junction -',
 'Madison and mixed Nos. 395 / 396 Sioux Falls - Sioux Falls Junction - Egan (Table 5 has them; here No. 315 Madison 10.50, Table 5 10.55).',
 'Column 3-103-203-303 entered as No. 203 Austin - Madison and No. 303 Madison - Wessington Springs; column 322-222-122-22 as No. 322 Wessington Springs - Madison and No. 222',
 'Madison - Austin: the split of numbers at Madison is a guess (the column prints no change point). Both pass Sioux Falls Junction (No. 222 arr. 9.59, lve. 10.00; No. 203 no time).',
 'Nos. 105 and 172 mixed (square); Nos. 157 and 158 motor (natural sign); column 158 headed 100 (connects with No. 100 at La Crosse).',
 'Psi (No. 303 Woonsocket 8.00): "Arrives 6.35 p.m.": entered ar 6.35 / lv 8.00. f stops on signal. Jackson prints arr. / lve. rows: one row.']
write('milw_t012.csv', head, ST, T)
