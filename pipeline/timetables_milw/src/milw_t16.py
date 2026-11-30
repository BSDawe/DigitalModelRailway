import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Chicago*
3 Western Avenue
23 Deerfield
32 Rondout
36 Libertyville
41 Gray's Lake
44 Round Lake
46 Long Lake
48 Ingleside
50 Fox Lake*
54 Spring Grove
56 Solon Mills
68 Zenda
74 Walworth*
82 Bardwell
89 Avalon
99 Janesville*
107 Milton Junction
115 Edgerton
124 Stoughton
127 Lake Kegonsa
133 McFarland
134 Lake Waubesa
140 Madison*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i <= 11 else ('Wis.', 'WI'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 16, April 25, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
def up(s): return full(','.join(reversed(s.split(','))))   # given in running order (from the far end), stations top-down reversed
D = [('147','daily','p','10.40,10.48,11.32,f11.45,11.53,12.01,12.06,12.10,12.15,12.20'),
 ('151','daily','p','8.20,8.28,9.12,-,9.30,9.38,9.43,9.48,9.53,10.00'),
 ('131','ex Sun','p','5.45,5.53,6.37,6.50,6.55,7.03,7.12,7.20,7.26,7.32'),
 ('141','ex Sun','p','4.42,4.50,5.24,-,5.41,5.48,5.54,f6.00,6.06,6.12'),
 ('139','ex Sun','p','4.15,4.23,4.59,o5.12,5.18,5.26,5.32,5.37,5.44,5.53'),
 ('143','ex Sat Sun','p','3.48,3.56,-,-,-,-,4.42,-,-,4.50,f4.55,f4.58,f5.12,5.23'),
 ('159','Sat','p','3.00,3.08,-,-,3.45,3.53,3.59,4.04,4.11,4.17,f4.22,f4.25,f4.39,4.50'),
 ('137','ex Sun','p','2.05,2.13,3.02,3.15,3.21,3.29,3.35,3.41,3.48,3.55'),
 ('145','daily','a','11.15,11.23,12.08,f12.20,12.26,12.33,12.38,12.42,12.48,12.58'),
 ('135','ex Sun','a','6.20,6.28,7.28,7.43,7.59,8.10,8.18,f8.24,8.33,8.45')]
T = [train(ST, 'No' + n, n, 'down', d, h, '', full(s), SRC) for n, d, h, s in D]
T += [train(ST, 'No113', '113', 'down', 'Sun', 'p', '', seq(9, '12.58,1.04,f1.08,f1.29,1.40'), SRC, links='same 145 at Fox Lake (column 145-113)'),
 train(ST, 'No3', '3', 'down', 'daily', 'p', 'The Marquette', {0:'10.30',13:'11.56',16:'ar 12.28 / lv 12.32',18:'u12.53',19:'a1.04',23:'1.24'}, SRC, links='same 3 at Madison (Table 13)'),
 train(ST, 'No11', '11', 'down', 'daily', 'p', 'The Sioux', {0:'6.45',13:'8.11',16:'ar 8.45 / lv 8.49',17:'f9.01',18:'9.13',19:'9.28',21:'u9.38',23:'9.49'}, SRC, links='joined by 23 (from Milwaukee, Table 13) at Janesville; same 11 at Madison (Table 13)'),
 train(ST, 'No117', '117', 'down', 'daily', 'a', 'The Varsity', {0:'9.20',9:'10.20',13:'10.50',14:'g11.00',15:'f11.10',16:'ar 11.25 / lv 11.29',18:'11.51',19:'12.04',23:'12.25'}, SRC, links='has section 117 to Mineral Point at Janesville (Table 19, column 117-21)'),
 train(ST, 'No33', '33', 'down', 'daily', 'a', '', {16:'8.20',17:'8.40',18:'8.51',19:'9.04',20:'f9.08',21:'9.16',23:'9.30'}, SRC, kind='motor'),
 train(ST, 'No130', '130', 'up', 'ex Sun', 'a', '', up('4.17,4.20,f4.24,4.28,4.32,4.39,f4.46,4.55,5.32,5.42'), SRC),
 train(ST, 'No134', '134', 'up', 'ex Sun', 'a', '', up('5.30,5.34,5.40,-,5.51,-,o6.04,-,6.55,7.05'), SRC),
 train(ST, 'No136', '136', 'up', 'ex Sun', 'a', '', up('5.48,-,-,5.57,-,6.10,-,6.24,7.04,7.14'), SRC),
 train(ST, 'No138', '138', 'up', 'ex Sun', 'a', '', up('6.15,6.19,6.22,-,6.30,6.38,-,-,7.28,7.38'), SRC),
 train(ST, 'No146', '146', 'up', 'ex Sun', 'a', '', up('6.05,f6.14,f6.28,f6.32,6.37,-,-,6.45,-,-,-,7.11,7.35,7.45'), SRC),
 train(ST, 'No140', '140', 'up', 'ex Sun', 'a', '', up('7.02,7.05,7.11,7.16,7.22,7.30,f7.35,7.46,8.30,8.40'), SRC),
 train(ST, 'No152', '152', 'up', 'ex Sat Sun', 'p', '', up('1.45,1.49,1.54,1.58,2.03,2.12,f2.18,2.30,3.20,3.30'), SRC),
 train(ST, 'No156', '156', 'up', 'Sun', 'p', '', {13:'7.00',12:'f7.10',11:'f7.24',10:'7.28',9:'7.42'}, SRC, links='same 158 at Fox Lake (column 156-158)'),
 train(ST, 'No158', '158', 'up', 'daily', 'p', '', up('7.42,-,7.50,7.55,8.00,8.05,8.15,8.16,8.27,9.10,9.20'.replace('7.42,-,','7.42,')), SRC, links='same 156 at Fox Lake (Sundays)'),
 train(ST, 'No22', '22', 'up', 'daily', 'a', 'The Sioux', {23:'5.26',19:'5.49',18:'6.02',16:'ar 6.31 / lv 6.36',13:'7.09',9:'e7.42',2:'t8.14',1:'8.40',0:'8.50'}, SRC, links='from Marquette (Table 13)'),
 train(ST, 'No20', '20', 'up', 'daily', 'a', 'The Varsity', {23:'8.00',21:'v8.08',19:'8.17',18:'8.30',17:'f8.40',16:'ar 8.53 / lv 8.55',13:'9.23',9:'9.54',0:'10.50'}, SRC, links='connection to 20 (Janesville *9.05 - Milwaukee, Table 13)'),
 train(ST, 'No118', '118', 'up', 'daily', 'p', 'The Marquette', {23:'4.55',19:'5.15',18:'5.29',16:'ar 5.53 / lv 5.57',13:'6.26',9:'6.55',0:'7.50'}, SRC, links='from Marquette (Table 13); has section 118 to Milwaukee at Janesville (lv. *5.58, Table 13)'),
 train(ST, 'No26', '26', 'up', 'daily', 'p', '', {23:'5.25',21:'5.37',19:'5.49',18:'6.00',17:'6.11',16:'6.30'}, SRC, kind='motor'),
]
XD = [('7.53','8.53','Sun'),('12.13','2.00','Sat'),('3.51','5.06','ex Sat Sun'),('4.17','5.55','Sun')]
XU = [('4.40','6.21','ex Sun','a'),('5.35','7.05','Sun','a'),('10.35','12.15','daily','a'),('2.05','3.35','Sun','p'),('2.05','3.50','Sat','p'),('4.20','6.00','Sun','p')]
for k, (a, b, d) in enumerate(XD):
    T.append(train(ST, f'Add{k+1}', 'additional', 'down', d, 'a' if k == 0 else 'p', '', {0:a, 9:b}, SRC, extra=' (an additional train printed under the table, no number)'))
for k, (a, b, d, h) in enumerate(XU):
    T.append(train(ST, f'AddU{k+1}', 'additional', 'up', d, h, '', {9:a, 0:b}, SRC, extra=' (an additional train printed under the table, no number)'))
head = ['Milwaukee Road, Table 16, Chicago - Fox Lake - Walworth - Janesville - Madison (Official Guide, May 1948, page 990; table dated April 25, 1948; Brendan\'s image, 30 Nov 2026;',
 'scan in the private repo, scans/og1948_milw/milw_t016.png; the page gutter hides the left edge of column 137 and the first time of the additional trains). CENTRAL TIME.',
 'Miles from Chicago. NOT BUILT YET.',
 'Days from the sign by the first time (legend, page 990): * daily; dagger daily except Sunday; b daily except Saturday and Sunday (Nos. 143, 152); k Saturday only (No. 159);',
 'section sign Sunday only. No. 137: the day sign is hidden by the gutter: entered dagger (daily except Sunday) as a GUESS, to confirm with Brendan.',
 'Column 145-113: No. 145 *11.15 a.m. Chicago - Fox Lake *12.58 p.m. daily; No. 113 on to Walworth Sundays only (section sign Spring Grove 1.04, Walworth 1.40). Column 156-158:',
 'No. 156 Walworth section sign 7.00 - Fox Lake (Sundays); No. 158 Fox Lake *7.42 - Chicago 9.20 p.m. daily. Column 135 / 33: No. 135 dagger Chicago 6.20 - Fox Lake 8.45 a.m.; No. 33',
 'motor (Psi) Janesville *8.20 - Madison 9.30 a.m. Column 152 / 26: No. 152 b Fox Lake 1.45 - Chicago 3.30 p.m.; No. 26 motor Madison *5.25 - Janesville 6.30 p.m.',
 'Additional Trains (printed under the table, no numbers, Chicago and Fox Lake times only): leave Chicago section sign 7.53 a.m. (the hour is hidden by the gutter; 7.53 is',
 'Brendan\'s reading), k 12.13, b 3.51, section sign 4.17 p.m., arrive Fox Lake 8.53 a.m., 2.00, 5.06, 5.55 p.m.; leave Fox Lake dagger 4.40, section 5.35, * 10.35 a.m., section',
 '2.05, k 2.05, section 4.20 p.m., arrive Chicago 6.21, 7.05 a.m., 12.15, 3.35, 3.50, 6.00 p.m. Entered as two-stop trips (Add1-4, AddU1-6); intermediate calls unknown.',
 'Signs kept as printed where a letter: a stops to leave from Chicago or take for Calmar or beyond; e stops Sunday and holidays to take or leave revenue passengers; f; g stops to',
 'take or leave revenue passengers for or from Nos. 21 and 27 (Table 9); o stops on flag to leave or take revenue passengers; t stops to leave revenue passengers from Madison or',
 'beyond; u stops to leave revenue passengers from Chicago and take for west of Marquette; v stops to take revenue passengers for Chicago. Dropped: square (No. 118 Fox Lake',
 '6.55: stops daily except Sunday and holidays), filled square (No. 158 Rondout 8.16: flag stop week-days, regular stop Sunday; as printed, a minute after',
 'Libertyville 8.15, 4 miles away).',
 'Janesville prints arr. / lve. rows: one row.']
write('milw_t016.csv', head, ST, T)
