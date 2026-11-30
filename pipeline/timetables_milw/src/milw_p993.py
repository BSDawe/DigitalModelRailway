import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
def full(ST, s, start=0): return {start + k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(ST, s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
def src(t, d): return f'Official Guide, May 1948, Table {t}, {d}'
def H(t, title, d, img, extra): return [f'Milwaukee Road, Table {t}, {title} (Official Guide, May 1948, page 993; table dated {d}; Brendan\'s image, 30 Nov 2026; scan in the private repo,',
  f'scans/og1948_milw/{img}). NOT BUILT YET.'] + extra
# ---- 26
ST = stations('92 Rockford*\n97 Ruby\n109 Latham Park\n103 Roscoe\n107 Rockton\n110 Beloit*\n120 Afton\n126 Janesville*', lambda i: ('Wis.', 'WI') if i >= 5 else ('Ill.', 'IL'), lambda i: 'C')
S = src(26, 'February 22, 1948')
T = [train(ST, 'No330', '330', 'down', 'daily', 'a', '', full(ST, '6.30,-,-,-,6.58,ar 7.04 / lv 7.25,f7.45,8.05'), S, kind='motor', links='same 33 at Janesville (lv. 8.20, Madison 9.30 a.m., Table 16; column 330-33)'),
     train(ST, 'No325', '325', 'up', 'daily', 'p', '', rev(ST, '6.32,f6.41,ar 7.00 / lv 7.33,7.45,-,-,-,8.15'), S, kind='motor', links='from 26 at Janesville (Madison *5.25, arr. Janesville 6.30 p.m., Table 16; column 26-325)')]
write('milw_t026.csv', H(26, 'Chicago - Rockford - Janesville - Madison', 'February 22, 1948', 'milw_t026.png', ['CENTRAL TIME. Miles from Chicago (via Davis Junction).',
 'Rail: motor No. 330 Rockford *6.30 - Janesville 8.05 a.m. (column 330-33: on as No. 33 to Madison 9.30 a.m., Table 16, entered there) and motor No. 325 Janesville 6.32 - Rockford 8.15',
 'p.m. (column 26-325: No. 26 Madison *5.25 - Janesville 6.30 p.m., Table 16). Janesville - Madison rows: Table 16. Not entered: Chicago - Davis Junction (Nos. 107, 103, 108, 102, Table',
 '6) and the buses Davis Junction - Camp Grant - Rockford ("Bus." columns: *8.23 - 8.55 p.m. after No. 107, *7.45 - 8.15 p.m., *2.10 - 2.40 p.m. after No. 103, *7.05 - 7.35 a.m.;',
 'Rockford *6.25 / *1.30 / *7.00 / *7.40 - Davis Junction 6.55 / 2.00 / 7.30 / 8.10 for Nos. 108, 102). Latham Park printed 109 miles between Ruby 97 and Roscoe 103: as printed.',
 'Beloit and Janesville print arr. / lve. rows: one row. "See Table 6 for Midwest Hiawatha connections at Davis Junc."']), ST, T)
# ---- 29
ST = stations('0 St. Maries*\n9 Lotus\n11 Alder Creek\n14 Rover\n20 Mashburn\n23 Santa\n25 Tyson Creek\n27 Fernwood\n31 Emerald Creek\n37 Clarkia\n45 Sherwin\n50 Purdue\n52 Bovill*', lambda i: ('Idaho', 'ID'), lambda i: 'P')
S = src(29, 'February 22, 1948')
T = [train(ST, 'No103', '103', 'down', 'ex Sun', 'a', '', full(ST, '9.30,f10.00,f10.10,f10.25,f10.50,f11.05,f11.12,11.20,f11.35,12.10,f12.40,f12.58,1.05'), S, kind='mixed'),
     train(ST, 'No102', '102', 'up', 'ex Sun', 'p', '', rev(ST, '1.15,f1.20,f1.40,2.05,f2.23,f2.39,f2.46,f2.53,f3.05,f3.25,f3.35,f3.41,4.15'), S, kind='mixed')]
write('milw_t029.csv', H(29, 'St. Maries - Bovill - Elk River', 'February 22, 1948', 'milw_t029.png', ['PACIFIC TIME (P. T.). Miles from St. Maries. Mixed Nos. 103 / 102, dagger (daily except Sunday).',
 'Bovill - Neva (61) - Jersey (70) - Elk River (72): rows printed with no trains: not entered. f stops on signal.']), ST, T)
# ---- 31
ST = stations('0 De Witt*\n7 Welton\n14 Delmar*\n20 Maquoketa*', lambda i: ('Iowa', 'IA'), lambda i: 'C')
S = src(31, 'February 22, 1948')
T = [train(ST, 'No272', '272', 'down', 'ex Sun', 'a', '', full(ST, '11.00,11.25,ar 11.50 / lv 12.40,1.00'), S, kind='mixed'),
     train(ST, 'No261', '261', 'up', 'ex Sun', 'a', '', rev(ST, '9.10,ar 9.30 / lv 9.50,10.10,10.40'), S, kind='mixed')]
write('milw_t031.csv', H(31, 'De Witt - Delmar - Maquoketa', 'February 22, 1948', 'milw_t031.png', ['CENTRAL TIME. Miles from De Witt. Mixed service (small square), dagger. Delmar prints arr. / lve. rows: one row.']), ST, T)
# ---- 34
S34 = '''0 Cedar Rapids*
6 Marion*
14 Paralta
17 Springville
20 Viola
23 Stone City
27 Anamosa*
34 Langworthy
38 Monticello*
41 Junction Switch
46 Hopkinton
54 Delhi
58 Delaware
63 Oneida
66 Greeley
71 Edgewood
79 Strawberry Point
87 Arlington
97 Fayette
107 Donnan
109 Hawkeye
118 Waucoma
123 Jackson Junction
128 Fort Atkinson
134 Calmar*'''
ST = stations(S34, lambda i: ('Iowa', 'IA'), lambda i: 'C')
S = src(34, 'February 22, 1948')
T = [train(ST, 'No94', '94', 'down', 'ex Sun', 'a', '', full(ST, '-,6.20,f6.35,7.05,f7.15,f7.25,7.58,f8.15,9.05,ar 9.20 / lv 10.35,11.10,11.35,f11.50,12.05,12.30,12.55,1.25,1.50,2.20,f2.35,2.53,3.45,4.05,-,4.40'), S, kind='mixed', links='out and back to Worthington from Junction Switch (milw_t034w)'),
     train(ST, 'No24', '24', 'down', 'ex Sun', 'a', '', full(ST, '6.30,7.00,f7.13,7.20,7.29,7.36,7.48,8.03,8.20,-,8.37,8.56,9.06,9.15,9.22,9.35,9.53,10.11,10.31,10.47,10.59,11.21,11.33,11.45,12.05'), S, kind='motor'),
     train(ST, 'No93', '93', 'up', 'ex Sun', 'a', '', rev(ST, '6.00,-,6.35,6.50,7.20,f7.35,8.05,8.35,9.05,9.35,9.55,10.10,f10.25,10.40,11.10,-,12.20,f12.35,1.05,f1.20,f1.35,f1.50,f2.00,2.15,-'), S, kind='mixed'),
     train(ST, 'No23', '23', 'up', 'ex Sun', 'p', '', rev(ST, '1.55,2.06,2.22,2.32,2.53,3.04,3.18,3.38,3.59,4.12,4.23,4.30,4.40,4.49,5.06,-,5.25,5.32,5.47,5.55,6.01,6.09,6.17,6.38,6.55'), S, kind='motor')]
HD = H(34, 'Cedar Rapids - Monticello - Calmar', 'February 22, 1948', 'milw_t034.png', ['CENTRAL TIME. Miles from Cedar Rapids. Nos. 94 and 93 mixed (Mix.); Nos. 24 and 23 motor (filled',
 'square); all dagger (daily except Sunday). Entered as milw_t034 (Cedar Rapids - Calmar) and milw_t034w (Junction Switch - Sand Springs - Worthington).',
 'No. 94 leaves Marion dagger 6.20, arr. Junction Switch 9.20, lve. dagger 9.25 for Worthington (arr. 9.55), back from Worthington dagger 10.05 (printed in the No. 93 column, read up:',
 'Sand Springs f10.25, Junction Switch 10.35) and on to Hopkinton 11.10 a.m. and Calmar 4.40 p.m.: entered as one trip with Junction Switch ar 9.20 / lv 10.35 and the Worthington',
 'trip in milw_t034w (a reading of the table, not printed as such). No. 93 Calmar dagger 6.00 a.m. - Marion 2.15 p.m. (ends at Marion). Marion prints lve. / arr. f stops on signal.'])
write('milw_t034.csv', HD, ST, T)
SW = stations('41 Junction Switch\n44 Sand Springs\n51 Worthington', lambda i: ('Iowa', 'IA'), lambda i: 'C')
TW = [train(SW, 'No94w', '94', 'down', 'ex Sun', 'a', '', full(SW, '9.25,f9.35,9.55'), S, kind='mixed', links='part of 94 (Junction Switch, milw_t034)'),
      train(SW, 'No94r', '94', 'up', 'ex Sun', 'a', '', {2:'10.05', 1:'f10.25', 0:'10.35'}, S, kind='mixed', links='part of 94 (Junction Switch, milw_t034)')]
write('milw_t034w.csv', HD, SW, TW)
# ---- 35, 35a
ST = stations('0 Davenport*\n3 Oakton\n8 Mount Joy\n11 Eldridge\n17 Donahue\n23 Dixon', lambda i: ('Iowa', 'IA'), lambda i: 'C')
S = 'Official Guide, May 1948, Table 35, April 25, 1948'
write('milw_t035.csv', H(35, 'Davenport - Dixon (Iowa)', 'April 25, 1948', 'milw_t035.png', ['CENTRAL TIME. Mixed service (small square), dagger.']), ST,
 [train(ST, 'No90', '90', 'down', 'ex Sun', 'a', '', full(ST, '9.30,f9.42,f9.55,10.15,10.28,10.45'), S, kind='mixed'),
  train(ST, 'No97', '97', 'up', 'ex Sun', 'a', '', rev(ST, '11.15,11.30,11.50,f12.10,f12.35,1.00'), S, kind='mixed')])
ST = stations('0 Oxford Junction*\n6 Wyoming\n13 Center Junction\n17 Scotch Grove\n23 Monticello*', lambda i: ('Iowa', 'IA'), lambda i: 'C')
S = src('35a', 'February 22, 1948')
write('milw_t035a.csv', H('35a', 'Oxford Junction - Monticello', 'February 22, 1948', 'milw_t035.png', ['CENTRAL TIME. Mixed service (small square), dagger.']), ST,
 [train(ST, 'No190', '190', 'down', 'ex Sun', 'a', '', full(ST, '8.00,8.25,f8.40,8.55,9.15'), S, kind='mixed'),
  train(ST, 'No197', '197', 'up', 'ex Sun', 'p', '', rev(ST, '12.30,12.45,f1.00,1.20,1.40'), S, kind='mixed')])
# ---- 27, 27a
S27 = '''0 Terre Haute (Hulman St.)*
8 Keller
11 Blackhawk
15 Lewis
20 Coalmont
23 Jasonville
24 Latta
26 Midland
28 Vicksburg
32 Linton*
35 Sponsler
38 Beehunter
40 Ilene
44 Elnora
50 Odon
56 Crane
60 Blankenship
64 Indian Springs
65 Cale
68 Mt. Olive
72 Williams
77 Coxton
82 Bedford*
90 Heltonville
95 Zelma
97 Norman
101 Kurtz
105 Freetown
110 Surprise
115 Cortland
120 Seymour*'''
ST = stations(S27, lambda i: ('Ind.', 'IN'), lambda i: 'C')
S = src(27, 'February 22, 1948')
B = '-,' * 22
T = [train(ST, 'No4', '4', 'down', 'ex Sun', 'a', '', full(ST, '6.45,f7.00,f7.05,7.12,7.22,7.30,7.33,f7.37,f7.41,7.57,8.03,f8.09,f8.11,8.20,8.35,8.50,f8.57,9.07,f9.09,f9.17,9.25,f9.37,10.00'), S, kind='motor'),
     train(ST, 'No182', '182', 'down', 'TTS', 'a', '', full(ST, '7.30,f7.50,f8.05,f8.10,f8.25,f8.40,f8.55,f9.10,10.50', 22), S, kind='mixed', links='same 182 at Seymour (to Westport, milw_t027w)'),
     train(ST, 'No82', '82', 'down', 'SMWF', 'a', '', full(ST, '7.30,f7.50,f8.05,f8.10,f8.25,f8.40,f8.55,f9.10,9.30', 22), S, kind='mixed'),
     train(ST, 'No71', '71', 'up', 'SMWF', 'p', '', {30:'1.00',29:'f1.25',28:'f1.35',27:'f1.45',26:'f1.55',25:'f2.05',24:'f2.15',23:'f2.25',22:'3.00'}, S, kind='mixed'),
     train(ST, 'No1', '1', 'up', 'ex Sun', 'a', '', rev(ST, '-,-,-,-,-,-,-,-,11.30,f11.41,11.52,f11.59,f12.08,12.10,f12.12,12.36,12.47,12.59,f1.06,f1.08,1.15,1.23,f1.33,f1.38,f1.42,1.46,1.52,2.01,f2.08,f2.13,2.30'), S, kind='motor'),
     train(ST, 'No171', '171', 'up', 'TTS', 'p', '', {30:'3.20',29:'f3.40',28:'f3.55',27:'f4.10',26:'f4.25',25:'f4.40',24:'f4.45',23:'f5.00',22:'5.30'}, S, kind='mixed', links='same 171 from Westport (milw_t027w)')]
HD = H(27, 'Terre Haute - Seymour - Westport', 'February 22, 1948', 'milw_t027.png', ['CENTRAL TIME. Miles from Terre Haute (Hulman St.). Entered as milw_t027 (Terre Haute - Bedford -',
 'Seymour) and milw_t027w (Seymour Jn. - Westport, miles restart). Nos. 4 and 1 motor (filled square), dagger. Nos. 182, 82, 71, 171 are headed "Fht." (freight): they take passengers',
 'on signal (Brendan, 30 Nov 2026), entered as mixed. Days: a Tuesday, Thursday and Saturday (Nos. 182, 171); c Sunday, Monday, Wednesday and Friday only (Nos. 82, 71).',
 'f stops on signal. As printed: No. 71 has no days sign by its first time (Seymour c1.00 p.m.: c).'])
write('milw_t027.csv', HD, ST, T)
SW = stations('120 Seymour Junction\n125 Reddington\n128 Azalia\n132 Elizabethtown\n137 Grammer\n139 Alert\n142 Sardinia\n145 Westport', lambda i: ('Ind.', 'IN'), lambda i: 'C')
write('milw_t027w.csv', HD + ['This file: Seymour Jn. - Westport (miles printed 0 - 25 from Seymour Jn., entered as 120 + that). No time printed at Seymour Jn.: the trips start / end at Reddington.'], SW,
 [train(SW, 'No182w', '182', 'down', 'TTS', 'a', '', full(SW, '-,f11.05,f11.20,f11.35,f11.50,f12.01,f12.10,12.15'), S, kind='mixed', links='same 182 from Seymour (milw_t027)'),
  train(SW, 'No171w', '171', 'up', 'TTS', 'p', '', rev(SW, '12.50,f1.00,f1.10,f1.20,f1.35,f1.50,f2.10,-'), S, kind='mixed', links='same 171 to Seymour (milw_t027)')])
ST = stations('0 St. Bernice\n7 Bradshaw\n13 Fayette\n15 Bridge Junction\n18 Grover\n19 Maple Avenue\n28 Hulman Street\n30 Terre Haute', lambda i: ('Ind.', 'IN'), lambda i: 'C')
S = src('27a', 'February 22, 1948')
write('milw_t027a.csv', H('27a', 'St. Bernice - Terre Haute', 'February 22, 1948', 'milw_t027a.png', ['CENTRAL TIME. Miles from St. Bernice; Terre Haute has no mileage printed (entered 30).',
 'Only Bridge Junction - Grover - Maple Avenue has trains (Nos. 104 / 101, dagger, no kind printed).']), ST,
 [train(ST, 'No104', '104', 'down', 'ex Sun', 'p', '', {3:'4.02',4:'4.07',5:'4.10'}, S),
  train(ST, 'No101', '101', 'up', 'ex Sun', 'a', '', {5:'5.55',4:'6.00',3:'6.07'}, S)])
