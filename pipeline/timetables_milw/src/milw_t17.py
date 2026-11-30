import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
SRC = 'Official Guide, May 1948, Table 17, March 1948'
H0 = ['Milwaukee Road, Table 17, Chicago - Milwaukee - Watertown - Madison (Official Guide, May 1948, page 990; table dated March 1948; Brendan\'s image, 30 Nov 2026; scan in the',
 'private repo, scans/og1948_milw/milw_t017.png). CENTRAL TIME. Miles from Chicago. NOT BUILT YET. Entered as milw_t017 (Milwaukee - Watertown - Madison) and milw_t017c',
 '(Chicago - Milwaukee, the trains not in Table 1). "On Wisconsin" is printed down the narrow columns beside Nos. 55-33 and 14: which trains it names is unclear, so no name is entered.',
 'Columns marked "Via Waukesha" (23-7-11, 55-21-117, 20-8-28, 118-6-58) are Table 13 trains.']
S = '''85 Milwaukee*
90 Wauwatosa
95 Elm Grove
99 Brookfield
102 Duplainville
105 Pewaukee
110 Hartland
113 Nashotah
115 Okauchee
118 Oconomowoc*
124 Ixonia
131 Watertown*
139 Hubbellton
144 Waterloo
148 Marshall
150 Deansville
156 Sun Prairie
160 Burke
167 Madison (Franklin Street)
168 Madison*'''
ST = stations(S, lambda i: ('Wis.', 'WI'), lambda i: 'C')
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(s): L = s.split(','); return {len(L) - 1 - k: v for k, v in enumerate(L) if v != '-'}   # running order from Madison
T = [
 train(ST, 'No111', '111', 'down', 'daily', 'p', '', {0:'7.55',1:'8.04',9:'8.33',11:'ar 8.48 / lv 8.49',13:'j9.05',16:'j9.16',18:'9.35',19:'9.40'}, SRC, links='from Chicago as No. 7 (milw_t017c); joins 11 (The Sioux) at Madison (Table 13; column 7-111)'),
 train(ST, 'No27', '27', 'down', 'Sun', 'p', '', {0:'7.05',1:'7.17',5:'7.39',9:'7.55',11:'ar 8.10 / lv 8.10',13:'8.27',16:'f8.40',18:'8.59',19:'9.08'}, SRC, links='from Chicago as No. 19 (milw_t017c; column 19-27)'),
 train(ST, 'No23', '23', 'down', 'ex Sun', 'p', '', full('5.30,5.41,5.48,f5.57,f6.01,6.07,6.17,6.22,6.26,6.36,6.43,ar 6.55 / lv 6.57,-,7.16,-,-,7.28,-,7.46,7.55'), SRC, links='from Chicago (No. 23 *3.45 p.m., milw_t017c)'),
 train(ST, 'No47', '47', 'down', 'Sat', 'p', '', full('2.18,f2.28,-,-,-,j2.43,j2.49,j2.53,j2.56,3.02,-,ar 3.15 / lv 3.16,-,3.29,j3.33,-,j3.43,-,4.02,4.07'), SRC, links='connection from 101 (The Afternoon Hiawatha) at Milwaukee (Table 1; column 101-47)'),
 train(ST, 'No29', '29', 'down', 'ex Sat Sun', 'p', '', {0:'2.18',9:'2.53',11:'ar 3.06 / lv 3.07',16:'j3.31',18:'3.48',19:'3.53'}, SRC, links='connection from 101 (The Afternoon Hiawatha) at Milwaukee (Table 1; column 101-29)'),
 train(ST, 'No33', '33', 'down', 'daily', 'a', '', {0:'7.35',1:'7.45',5:'8.03',9:'8.18',11:'ar 8.33 / lv 8.34',13:'8.49',14:'8.55',16:'9.08',18:'9.30',19:'9.35'}, SRC, links='connection to 33 (Madison dagger 9.50 - Marquette, Table 13; column 55-33)'),
 train(ST, 'No12', '12', 'up', 'ex Sun', 'a', '', {11:'7.00',10:'7.10',9:'7.20',8:'7.25',7:'7.29',6:'7.35',5:'7.42',4:'f7.45',3:'7.50',2:'7.58',1:'8.06',0:'8.20'}, SRC, links='on to Chicago (Milwaukee 9.15 a.m., milw_t017c)'),
 train(ST, 'No28', '28', 'up', 'daily', 'a', '', {19:'10.10',18:'10.16',16:'c10.32',13:'10.45',11:'ar 10.59 / lv 11.00',9:'11.14',0:'11.50'}, SRC, links='on to Chicago (Milwaukee *12.01 p.m., milw_t017c)'),
 train(ST, 'No46', '46', 'up', 'daily', 'p', '', {19:'2.15',18:'2.21',11:'ar 3.00 / lv 3.01',9:'3.15',1:'3.41',0:'3.51'}, SRC, links='on to Chicago (Milwaukee 4.00 p.m., milw_t017c)'),
 train(ST, 'No14', '14', 'up', 'ex Sun', 'p', '', {19:'4.51',18:'4.56',16:'5.14',14:'v5.24',13:'5.30',11:'ar 5.45 / lv 5.46',9:'6.01',6:'6.11',1:'6.32',0:'6.42'}, SRC, links='joins 14 (from Minneapolis, lv. Milwaukee 8.05 p.m., Table 1) at Milwaukee'),
 train(ST, 'No40', '40', 'up', 'Sun', 'p', '', rev('6.35,6.40,-,6.57,-,7.07,7.12,f7.21,ar 7.30 / lv 7.32,f7.41,7.51,7.56,8.01,8.06,8.13,n8.18,n8.22,-,8.36,8.50'), SRC, links='connection to 58 (Milwaukee *9.00 p.m. - Chicago, milw_t017c; column 40-58)'),
]
write('milw_t017.csv', H0 + ['This file: Milwaukee - Watertown - Madison. Watertown prints arr. / lve. rows: one row; up trains read the lower row as the arrival.',
 'Days: * daily; dagger daily except Sunday; section sign Sunday only; k Saturday only (No. 47); b daily except Saturday and Sunday (No. 29). No. 12 starts at Watertown (dagger 7.00 a.m.).',
 'Signs kept as printed where a letter (legend, page 990): c stops to take revenue passengers for Milwaukee or beyond; f; j stops to leave revenue passengers from Milwaukee or',
 'beyond; n stops to leave revenue passengers from Watertown or beyond; v stops to take revenue passengers for Chicago. Dropped: bullet (No. 111 Wauwatosa 8.04: stops Sundays',
 'to take revenue passengers for Madison); No. 40 w (Elm Grove, no time: stops to leave revenue passengers from west of Brookfield): not entered.'], ST, T)
S2 = stations('0 Chicago*\n3 Western Avenue\n85 Milwaukee*', lambda i: ('Ill.', 'IL') if i < 2 else ('Wis.', 'WI'), lambda i: 'C')
T2 = [train(S2, 'No7', '7', 'down', 'daily', 'p', '', {0:'6.20',2:'7.40'}, SRC, links='same 111 at Milwaukee (column 7-111)'),
 train(S2, 'No19', '19', 'down', 'Sun', 'p', '', {0:'5.15',2:'6.35'}, SRC, links='same 27 at Milwaukee (column 19-27)'),
 train(S2, 'No23', '23', 'down', 'daily', 'p', '', {0:'3.45',2:'5.10'}, SRC, links='has sections at Milwaukee: 23 via Waukesha (*5.40, Table 13) and 23 via Watertown (dagger 5.30, milw_t017)'),
 train(S2, 'No12', '12', 'up', 'ex Sun', 'a', '', {2:'9.15',0:'10.40'}, SRC, links='same 12 from Watertown (milw_t017)'),
 train(S2, 'No28', '28', 'up', 'daily', 'p', '', {2:'12.01',0:'1.21'}, SRC, links='from 28 (via Watertown, milw_t017) and 20 (via Waukesha, Table 13) at Milwaukee'),
 train(S2, 'No46', '46', 'up', 'daily', 'p', '', {2:'4.00',0:'5.20'}, SRC, links='same 46 from Madison (milw_t017)'),
 train(S2, 'No58', '58', 'up', 'daily', 'p', '', {2:'9.00',1:'10.20',0:'10.30'}, SRC, links='from 118 / 6 (via Waukesha, Table 13) and 40 (Sundays, via Watertown) at Milwaukee')]
write('milw_t017c.csv', H0 + ['This file: Chicago - Milwaukee for the Table 17 trains not in Table 1 (Nos. 101, 55 and 14 are there). Only Chicago, Western Avenue and Milwaukee are printed;',
 'the trains run over the main line (Table 1). No. 58 Western Avenue 10.20 carries a double dagger (daily except Saturday): entered as a plain time.',
 'Nos. 12, 28, 46: their Milwaukee arrival from Madison / Watertown and departure for Chicago differ (No. 12 arr. 8.20, lve. 9.15 a.m.; No. 28 arr. 11.50, lve. 12.01; No. 46 arr. 3.51,',
 'lve. 4.00 p.m.; No. 58 lve. 9.00 p.m.). No. 23 *3.45 p.m. is printed in both columns 23-7-11 and 23 (dagger): entered once, daily.'], S2, T2)
