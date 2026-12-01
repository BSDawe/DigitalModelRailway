import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
SRC = 'Official Guide, May 1948, Table 11, February 22, 1948'
H0 = ["Milwaukee Road, Table 11, Chicago - Milwaukee - Madison - Mason City - Sioux Falls, Mitchell, Rapid City (Official Guide, May 1948, page 988; table dated February 22, 1948;",
 "Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t011.png, printed sideways). CENTRAL TIME; MOUNTAIN TIME west of Murdo. NOT BUILT YET.",
 'The table is entered as two files; the Chicago / Milwaukee - Madison rows left to Tables 16, 17 and 13 (full stops there),',
 'milw_t011 (Marquette - Mason City - Canton - Mitchell - Rapid City) and milw_t011s (Canton - Sioux Falls, mixed No. 98 only). Only the stations printed are entered;',
 '"See Table 13 for complete service between Chicago - Milwaukee - Madison and Marquette" (and Tables 16-17): the Madison - Marquette and Chicago / Milwaukee - Madison trips may',
 'duplicate Table 13 / 16 / 17 trips; to sort out at the build.']
# ---- main line
S = '''140 Madison*
239 Marquette*
253 Monona
264 Postville
274 Ossian
281 Calmar*
287 Fort Atkinson
292 Jackson Junction
299 Lawler
308 New Hampton
328 Charles City*
345 Nora Springs
346 Nora Junction
356 Mason City*
365 Clear Lake
376 Garner
386 Britt
408 Algona*
419 Whittemore
432 Emmetsburg
443 Ruthven
456 Spencer*
465 Everly
473 Hartley
482 Sanborn
492 Sheldon*
499 Boyden
506 Hull
514 Rock Valley
525 Inwood
534 Canton*
543 Worthing
550 Lennox
562 Parker
569 Marion Junction
584 Bridgewater
600 Alexandria
613 Mitchell*
625 Mount Vernon
636 Plankinton
648 White Lake
660 Kimball
680 Chamberlain*
697 Reliance
710 Kennebec
720 Presho
732 Vivian
745 Draper
755 Murdo*
766 Okaton
788 Belvidere
801 Kadoka
827 Interior
838 Conata
848 Imlay
857 Scenic
870 Creston
880 Farmingdale
886 Caputa
899 Rapid City*'''
ST = stations(S, lambda i: ('Wis.', 'WI') if i == 0 else ('Iowa', 'IA') if i <= 29 else ('S. Dak.', 'SD'), lambda i: 'C' if i < 48 else 'C/M' if i == 48 else 'M')
T = [
 train(ST, 'No3', '3', 'down', 'daily', 'a', 'The Marquette', {1:'ar 3.55 / lv 4.03',2:'4.32',3:'4.52',4:'5.11',5:'5.35',6:'5.45',7:'t5.54',8:'6.04',9:'6.21',10:'6.56',11:'7.21',12:'f7.22',13:'7.45'}, SRC, links='from Chicago (milw_t011a); on to Austin, St. Paul and Minneapolis by Table 14?'),
 train(ST, 'No11', '11', 'down', 'daily', 'p', 'The Sioux', {1:'ar 12.48 / lv 12.55',2:'d1.23',3:'1.39',4:'d1.54',5:'2.12',8:'d2.39',9:'2.54',10:'3.21',12:'3.44',13:'ar 4.05 / lv 4.20',14:'4.37',15:'5.02',16:'5.27',17:'6.04',18:'6.21',19:'6.45',20:'7.05',21:'7.30',22:'7.43',23:'7.56',24:'8.15',25:'8.28',26:'8.48',27:'8.58',28:'9.12',29:'9.28',30:'ar 9.45 / lv 10.05',31:'f10.17',32:'10.27',33:'10.47',34:'10.59',35:'11.23',36:'11.51',37:'ar 12.15 / lv 12.45',38:'1.05',39:'1.24',40:'1.45',41:'2.06',42:'2.45',43:'3.17',44:'3.43',45:'4.02',46:'4.22',47:'4.46',48:'ar 5.05p / lv 4.07p',49:'4.25',50:'5.06',51:'5.50',52:'6.39',53:'6.59',54:'7.15',55:'7.32',56:'f7.53',57:'f8.13',58:'8.23',59:'9.00'}, SRC, extra=' Mountain time',
   links='from Chicago (milw_t011a) and Milwaukee (milw_t011b, section 11m) joined at Madison; has section 11 at Canton (Canton 10.10 - Sioux Falls 10.45 a.m., Table 5)'),
 train(ST, 'No65', '65', 'down', 'ex Sun', 'p', '', {24:'7.30',25:'8.10',26:'8.35',27:'9.00',28:'9.50',29:'10.20',30:'12.01'}, SRC, kind='mixed'),
 train(ST, 'No3x', '3', 'down', 'ex Sun', 'p', '', {30:'4.45',31:'f4.58',32:'f5.08',33:'5.29',34:'5.40',35:'f6.03',36:'f6.32',37:'6.55'}, SRC, kind='mixed', links='connection from No. 22 (Sioux Falls 4.05 - Canton 4.40 p.m., Table 5; column 22-3)'),
 train(ST, 'No2', '2', 'up', 'daily', 'p', '', {59:'8.30',58:'9.05',57:'9.15',56:'f9.31',55:'9.53',54:'f10.10',53:'f10.30',52:'10.51',51:'11.30',50:'12.01',49:'f12.40',48:'ar 1.04a / lv 2.12a',47:'f2.33',46:'f2.55',45:'3.15',44:'3.35',43:'4.00',42:'4.32',41:'5.11',40:'5.32',39:'5.52',38:'f6.11',37:'ar 6.40 / lv 7.00',36:'f7.21',35:'f7.52',34:'8.22',33:'8.34',32:'8.55',31:'f9.05',30:'9.20'}, SRC, extra=' Central time',
   links='column 2-22: No. 22 (The Sioux) leaves Canton 4.50 p.m.'),
 train(ST, 'No22', '22', 'up', 'daily', 'p', 'The Sioux', {30:'4.50',29:'5.04',28:'5.18',27:'5.33',26:'5.43',25:'6.01',24:'6.18',23:'6.34',22:'6.44',21:'7.10',20:'7.32',19:'7.53',18:'8.14',17:'8.32',16:'9.10',15:'9.25',14:'9.45',13:'ar 10.00 / lv 10.20',12:'10.35',10:'11.02',9:'11.33',8:'f11.46',5:'ar 12.15 / lv 12.40',4:'12.50',3:'1.18',2:'1.50',1:'ar 2.25 / lv 2.32'}, SRC,
   links='same 22 from Sioux Falls (Table 5, arr. Canton 4.40 p.m.); has sections at Madison to Chicago (milw_t011a) and Milwaukee (milw_t011c)'),
 train(ST, 'No118', '118', 'up', 'daily', 'a', 'The Marquette', {13:'11.50',10:'12.22',9:'12.45',8:'u12.55',5:'1.27',4:'1.37',3:'1.53',2:'2.07',1:'ar 2.39 / lv 2.42'}, SRC,
   links='from Minneapolis and Austin (Table 14?); has sections at Madison to Chicago (milw_t011a) and Milwaukee (milw_t011c)'),
 train(ST, 'No98', '98', 'up', 'ex Sun', 'p', '', {37:'12.45',36:'1.10',35:'1.50',34:'2.30',33:'2.50',32:'3.20',31:'3.30',30:'3.55'}, SRC, kind='mixed', links='same 98 Canton 5.20 - Sioux Falls 5.55 p.m. (milw_t011s)'),
 train(ST, 'No66', '66', 'up', 'MWF', 'p', '', {37:'7.05',36:'f7.30',35:'t8.20',34:'ar 9.20 / lv 12.35',33:'f12.55',32:'2.00',31:'f2.20',30:'4.05',29:'f4.35',28:'f5.10',27:'f5.35',26:'f6.05',25:'f6.40',24:'7.15'}, SRC, kind='mixed'),
 train(ST, 'No64', '64', 'up', 'TTS', 'p', '', {37:'10.00',36:'f10.45',35:'f11.50',34:'f12.50',33:'f1.20',32:'f2.15',31:'f2.35',30:'4.05',29:'f4.35',28:'f5.10',27:'f5.35',26:'f6.05',25:'f6.40',24:'7.15'}, SRC, kind='mixed'),
]
write('milw_t011.csv', H0 + [
 'This file: Marquette - Rapid City (Madison - Marquette is in milw_t013m, Table 13; the Madison row is left empty). Murdo prints arr. (C.T.) and lve. (M.T.) rows: tz C/M. Marquette, Mason City, Canton, Mitchell print arr. / lve. rows: one row each.',
 'No. 11 (The Sioux) divides at Canton: Sioux Falls section Canton *10.10 - Sioux Falls 10.45 a.m. (already in Table 5); main train to Mitchell and Rapid City. Up, the column',
 'headed 2-22: No. 2 Rapid City *8.30 p.m. - Mitchell 6.40 / 7.00 a.m. - Canton 9.20 a.m.; No. 22 leaves Canton 4.50 p.m. (from Sioux Falls *4.05, Table 5). Entered as two trips.',
 'No. 33 Milwaukee *7.35 a.m. (daily) - Madison 9.35; Madison dagger 9.50 - Marquette 2.00 p.m. "See Table 13".',
 'Freight and mixed trains: No. 65 "Fht." (freight; dagger) Sanborn 7.30 p.m. - Canton 12.01 a.m., entered as mixed; mixed No. 3 (column 22-3, dagger) Canton 4.45 - Mitchell',
 '6.55 p.m.; mixed No. 98 (dagger) Mitchell 12.45 - Canton 3.55 p.m., then Canton 5.20 - Sioux Falls 5.55 p.m. ("Connects with No. 22 leaving Canton 4.50 p.m."); mixed No. 66',
 '(a: Monday, Wednesday and Friday) and No. 64 (v: Tuesday, Thursday and Saturday) Mitchell 7.05 / 10.00 p.m. - Canton 4.05 - Sanborn 7.15 a.m.; No. 66 Marion Junction y12.35',
 '("y arrives 9.20 p.m."): entered ar 9.20 p.m. / lv 12.35 a.m.',
 'Connection rows not entered: Sioux Falls / Canton (Nos. 11, 22 with Table 5 trains), Chicago - Des Moines - Sioux City - Canton - Sioux Falls (columns 107-217, 103-133, 218-108),',
 'Sioux City *8.50 - Mitchell 12.10 (Table 4). "Fast thru service to Chicago via Sioux City, see Table 4." "The Black Hills" printed under Rapid City.',
 'Signs kept as printed where a letter (legend, page 988): d stops to leave revenue passengers from points between Milwaukee and Madison (not Madison) and to receive for Clear',
 'Lake and beyond; f; t stops on flag to leave passengers from Marquette or beyond; u stops for passengers destined north and south of Calmar or beyond Marquette.',
 'Dropped from the time: colon (No. 22 Calmar 12.40: "Arrives 12.15 a.m.", entered ar 12.15 / lv 12.40), bullet (Nos. 22, 118 Ossian: stops to leave from beyond Calmar and take',
 'for beyond Marquette), raised dot (No. 11 Calmar 2.12).'], ST, T)
# Chicago / Milwaukee - Madison rows: Tables 16, 17 and 13 have the same trains with all their stops (milw_t011a/b/c dropped).
Ss = stations('534 Canton*\n555 Sioux Falls*', lambda i: ('S. Dak.', 'SD'), lambda i: 'C')
Ts = [train(Ss, 'No98', '98', 'down', 'ex Sun', 'p', '', {0:'5.20',1:'5.55'}, SRC, kind='mixed', links='same 98 from Mitchell (milw_t011)')]
write('milw_t011s.csv', H0 + ['This file: mixed No. 98 Canton dagger 5.20 - Sioux Falls 5.55 p.m. (the up column under "lve. Sioux Falls arr. / arr. Canton lve.").'], Ss, Ts)
