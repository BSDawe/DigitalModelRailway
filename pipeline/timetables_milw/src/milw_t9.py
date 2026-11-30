import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Milwaukee*
23 Sturtevant*
31 Union Grove
34 Kansasville
43 Burlington*
47 Lyons
49 Springfield
57 Elkhorn*
62 Delavan*
66 Darien
68 Bardwell
75 Clinton Junction
85 Beloit*
88 Rockton
94 Shirland
101 Durand
106 Davis
109 Rock City
112 Dakota
120 Freeport*
127 Florence
133 Shannon
135 Kittredge
139 Lanark
146 Mount Carroll
157 Savanna*'''
ST = stations(S, lambda i: ('Wis.', 'WI') if i <= 12 else ('Ill.', 'IL'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 9, February 22, 1948'
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
T = [
 train(ST, 'No25', '25', 'down', 'daily', 'p', 'The Southwest Limited', {0:'5.15',1:'ar 5.45 / lv 5.47',2:'n5.58',4:'6.13',7:'6.38',8:'6.45',12:'7.30',19:'8.28',21:'f8.50',23:'r9.05',24:'9.14',25:'9.30'}, SRC,
   links='Milwaukee section: at Savanna to No. 25 (Kansas City, Table 8, lv. 10.15 p.m.) and The Arrow No. 107 (Omaha, Table 6, lv. 10.20 p.m.)'),
 train(ST, 'No21', '21', 'down', 'ex Sun', 'a', '', seq(0, '8.45,ar 9.25 / lv 9.28,9.39,9.43,10.01,10.06,f10.10,10.24,10.31,10.41,11.05,11.14,11.31,11.37,11.47,11.58,12.05,12.10,12.17,12.35'), SRC, extra=' (No. 210 Milwaukee - Sturtevant)', links='same 210 Milwaukee - Sturtevant (column 210-21)'),
 train(ST, 'No27', '27', 'down', 'Sun', 'a', '', seq(0, '9.20,ar 9.50 / lv 9.53,10.03,10.08,10.21,f10.26,f10.30,10.39,10.45,10.50,11.05,11.14,11.31'), SRC, extra=' (No. 270 Milwaukee - Sturtevant)', links='same 270 Milwaukee - Sturtevant (column 270-27)'),
 train(ST, 'No26', '26', 'up', 'daily', 'a', 'The Southwest Limited', {25:'5.25',24:'5.42',23:'5.51',21:'f5.59',19:'6.27',12:'7.23',8:'7.58',7:'8.06',4:'8.27',2:'8.44',1:'ar 8.57 / lv 9.00',0:'9.30'}, SRC,
   links='Milwaukee section of No. 26 (from Kansas City, Table 8, arr. Savanna 4.45 a.m.) and The Arrow No. 108 (from Omaha, Table 6, arr. Savanna 5.00 a.m.)'),
 train(ST, 'No36', '36', 'up', 'ex Sun', 'p', '', seq(0, '8.10,ar 7.35 / lv 7.37,7.21,7.16,7.03,f6.55,f6.50,6.38,6.22,6.13,6.09,6.01,5.48,5.31,5.22,5.13,5.06,5.01,4.55,4.45'), SRC, extra=' (No. 361 Sturtevant - Milwaukee)', links='same 361 Sturtevant - Milwaukee (column 36-361)'),
 train(ST, 'No20', '20', 'up', 'Sun', 'p', '', seq(0, '8.10,ar 7.35 / lv 7.37,7.21,7.16,7.03,f6.55,f6.50,6.38,6.22,6.13,6.09,6.01,5.48'), SRC, extra=' (No. 201 Sturtevant - Milwaukee)', links='same 201 Sturtevant - Milwaukee (column 20-201)'),
]
head = ['Milwaukee Road, Table 9, Milwaukee - Beloit - Savanna - Kansas City - Des Moines - Omaha - Sioux City - Sioux Falls (Official Guide, May 1948, page 987; table dated February 22,',
 "1948; Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t009.png, printed sideways). CENTRAL TIME. Miles from Milwaukee. NOT BUILT YET.",
 'Milwaukee - Sturtevant is the Chicago main line (Table 1); the branch leaves at Sturtevant. Sturtevant prints arr. / lve. rows: entered as one row.',
 'Columns 270-27 (section sign, Sunday only), 210-21 (dagger, daily except Sunday), 36-361 (dagger), 20-201 (section sign): one trip each, numbered by the branch train.',
 'Racine (Bus) - Sturtevant rows (Nos. 270, 210 lv. 8.20, arr. 8.50; No. 25 lv. *5.00 p.m., arr. 5.30; No. 26 lv. Sturtevant 9.20, arr. Racine 9.50 a.m.): bus, not entered.',
 'Through times printed at the foot for Nos. 25 / 26 (Savanna - Des Moines, Omaha, Sioux City, Sioux Falls, Davenport, Ottumwa, Chillicothe, Excelsior Springs, Kansas City) repeat',
 'Tables 4, 5, 6, 8: not entered. "See Table 6 for complete service west of Savanna." Mt. Carroll here is Mount Carroll of Table 6 (same station).',
 'Signs kept as printed where a letter (legend, page 987): f; n stops to leave revenue passengers from Chicago or Milwaukee; r stops to take passengers for beyond Savanna and to',
 'leave from Beloit or beyond. Dropped from the time: sharp sign (No. 25 Mt. Carroll 9.14: stops to leave from Freeport and beyond and take for beyond Savanna); square-root',
 '(No. 26 Lanark 5.51) and Psi (No. 26 Mt. Carroll 5.42); natural sign (No. 26 Union Grove 8.44: stops to take revenue passengers for Chicago or Milwaukee).']
write('milw_t009.csv', head, ST, T)
