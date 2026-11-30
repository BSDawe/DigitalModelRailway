import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Chicago*
3 Western Avenue
6 Healy
8 Grayland
9 Mayfair
10 Forest Glen
11 Edgebrook
14 Morton Grove
16 Golf
18 Glenview
20 Techny
21 Northbrook
24 Deerfield*
28 West Lake Forest
32 Rondout
37 Wilson
39 Gurnee
43 Wadsworth
47 Russell
52 Ranney
53 Truesdell
58 Somers
62 Sturtevant*
66 Franksville
70 Caledonia
73 Oakwood
78 Lake
83 Stowell
85 Milwaukee*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i <= 18 else ('Wis.', 'WI'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 24, April 25, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
T = [
 train(ST, 'No27', '27', 'down', 'daily', 'a', '', {0:'8.10',22:'ar 9.10 / lv 9.10',28:'9.35'}, SRC, links='connection at Sturtevant to 21 / 27 for Beloit and Freeport (Table 9; Table 25a columns 27-21, 27)'),
 train(ST, 'No29', '29', 'down', 'daily', 'a', '', {0:'9.10',28:'10.30'}, SRC),
 train(ST, 'No21', '21', 'down', 'daily', 'p', 'The Chippewa', {0:'12.30',12:'y12.53',28:'1.50'}, SRC, links='same 21 at Milwaukee (Table 20)'),
 train(ST, 'No23', '23', 'down', 'daily', 'p', '', {0:'3.45',22:'ar 4.41 / lv 4.41',28:'5.10'}, SRC, links='has sections at Milwaukee (Tables 13, 17); connection at Sturtevant to 25 (The Southwest Limited, Table 9; Table 25a column 23-25)'),
 train(ST, 'No19', '19', 'down', 'daily', 'p', '', {0:'5.15',28:'6.35'}, SRC, links='same 19 at Milwaukee (Table 20, to Green Bay); same 27 at Milwaukee (Sundays, Table 17)'),
 train(ST, 'No7', '7', 'down', 'daily', 'p', '', {0:'6.20',28:'7.40'}, SRC, links='same 111 at Milwaukee (Table 17)'),
 train(ST, 'No9', '9', 'down', 'daily', 'p', 'The Copper Country Limited', {0:'7.40',12:'b8.06',28:'9.05'}, SRC, links='same 9 at Milwaukee (Table 20)'),
 train(ST, 'No51', '51', 'down', 'daily', 'p', '', {0:'9.25',28:'10.45'}, SRC),
 train(ST, 'No133', '133', 'down', 'Sun', 'a', '', full('7.13,7.21,7.26,7.29,7.31,7.34,7.37,7.42,7.46,7.49,7.54,7.57,8.02,f8.07,8.13'), SRC),
 train(ST, 'No2', '2', 'up', 'daily', 'a', 'The Copper Country Limited', {28:'5.05',22:'a5.30',12:'a6.03',1:'6.40',0:'6.50'}, SRC, links='from Calumet (Table 20)'),
 train(ST, 'No24', '24', 'up', 'daily', 'a', 'The Traveler', {28:'7.45',0:'9.05'}, SRC),
 train(ST, 'No12', '12', 'up', 'daily', 'a', '', {28:'9.15',22:'ar 9.42 / lv 9.42',0:'10.40'}, SRC, links='from Green Bay on Sundays (No. 12, Table 20) and Watertown on weekdays (No. 12, Table 17); connection at Sturtevant from 26 (Table 25a column 26-12)'),
 train(ST, 'No10', '10', 'up', 'daily', 'a', '', {28:'10.10',0:'11.30'}, SRC, links='from Green Bay (No. 10, Table 20, weekdays)'),
 train(ST, 'No28', '28', 'up', 'daily', 'p', '', {28:'12.01',0:'1.21'}, SRC, links='from Madison (No. 28 via Watertown, Table 17; No. 20 via Waukesha, Table 13)'),
 train(ST, 'No46', '46', 'up', 'daily', 'p', '', {28:'4.00',0:'5.20'}, SRC, links='from Madison (Table 17)'),
 train(ST, 'No58', '58', 'up', 'daily', 'p', '', {28:'9.00',1:'10.20',0:'10.30'}, SRC, links='from Madison (No. 118-6 via Waukesha, Table 13; No. 40 Sundays via Watertown, Table 17)'),
 train(ST, 'No8', '8', 'up', 'Sun', 'p', '', {28:'10.30',0:'11.50'}, SRC),
]
for k, (a, b, d, h, g) in enumerate([('12.33?', '1.37', 'Sat', 'p', 1), ('3.58', '4.51', 'ex Sun', 'p', 0), ('4.21', '5.12', 'ex Sat Sun', 'p', 0), ('4.24', '5.20', 'ex Sun', 'p', 0), ('4.45', '5.40', 'ex Sun', 'p', 0)]):
    T.append(train(ST, f'AddD{k+1}', 'additional', 'down', d, h, '', {0:a.rstrip('?'), 12:b}, SRC, extra=' (an additional train printed under the table, no number' + ('; the Chicago minute is hidden by the gutter, 12.33 a guess' if g else '') + ')'))
for k, (a, b, h, g) in enumerate([('5.52', '6.47', 'a', 1), ('6.27', '7.22', 'a', 0), ('6.36', '7.33', 'a', 0), ('5.10', '6.20', 'p', 0)]):
    T.append(train(ST, f'AddU{k+1}', 'additional', 'up', 'ex Sun', h, '', {12:a, 0:b}, SRC, extra=' (an additional train printed under the table, no number' + ('; the Deerfield minute is hidden by the gutter, 5.52 a guess' if g else '') + ')'))
head = ['Milwaukee Road, Table 24, Chicago - Milwaukee and Milwaukee - Chicago (Official Guide, May 1948, page 992; table dated April 25, 1948; Brendan\'s images, 30 Nov 2026; scans in',
 'the private repo, scans/og1948_milw/milw_t024a/b.png). CENTRAL STANDARD TIME. Miles from Chicago Union Station. NOT BUILT YET.',
 'Entered here: the Chicago - Milwaukee trains NOT in Table 1 (Table 1 has Nos. 55, 5, 15, 101, 1, 17 down and 16, 6, 14, 100, 56, 18, 4 up; Table 24 prints the same times except',
 'as noted at the build), the Sunday Chicago - Rondout No. 133, and the additional Chicago - Deerfield trains. This file replaces milw_t017c.',
 'Not entered here (already in other files, which hold them in full): the Fox Lake line trains (Nos. 135, 145-113, 137, 143, 155, 139, 153, 141, 131, 151, 147 down; 130, 132, 134,',
 '142, 136, 138, 146, 140, 144, 152, 154, 156, 158 up), entered in Table 16 with these intermediate stops (milw_t016); the Milwaukee - Sturtevant connections of the Beloit line',
 '(No. 261 Sturtevant *9.00 - Milwaukee 9.30 a.m. and No. 361-201 Sturtevant *7.37 - Franksville f7.42 - Caledonia f7.47 - Oakwood f7.52 - Lake f7.57 - Milwaukee 8.10 p.m.,',
 'down; Nos. 210 Milwaukee dagger 8.45 - Lake f8.58 - Oakwood 9.05 - Caledonia 9.10 - Franksville 9.17 - Sturtevant 9.25 a.m., 270 section-sign 9.20 - f9.30 - f9.36 - f9.40 -',
 'f9.45 - 9.50 a.m. and 250 *5.15 - Sturtevant 5.45 p.m., up: Table 9 has them as the Milwaukee ends of Nos. 26, 36 / 20, 21, 27 and 25, without the four local stops).',
 'Days: * daily; dagger daily except Sunday; section sign Sunday only; k Saturday only; small square (Nos. 143, 155 b; the 4.21 additional train) daily except Saturday and',
 'Sunday. Signs kept where a letter (legend, page 992): a stops to leave passengers from Superior Division points; b stops to take passengers for Green Bay or beyond; y stops',
 'to take passengers for beyond Milwaukee. Dropped: Psi (No. 56 Sturtevant 5.12, Deerfield 5.47: stops to leave passengers from points beyond Milwaukee) - No. 56 is in Table 1.',
 'Additional trains (no numbers; two stops each): leave Chicago k12.?3 (gutter), dagger 3.58, small-square 4.21, dagger 4.24, dagger 4.45 p.m., arrive Deerfield 1.37, 4.51, 5.12,',
 '5.20, 5.40 p.m.; leave Deerfield dagger 5.5? (gutter), 6.27, 6.36 a.m., 5.10 p.m., arrive Chicago 6.47, 7.22, 7.33 a.m., 6.20 p.m. Also printed: leaves Chicago k12.13 p.m.,',
 'arrives Rondout 1.16 p.m., and leave West Lake Forest section-sign 2.40, k2.45 p.m., arrive Chicago 3.35, 3.50 p.m.: the Table 16 additional Fox Lake trains.',
 'Table 25a (Chicago - Sturtevant - Bardwell - Beloit - Freeport, February 22, 1948) prints no train of its own: its columns are these Chicago trains (23, 27, 12, 14) joined at',
 'Sturtevant to the Table 9 branch trains, and Table 16 / 19 trains via Walworth (117-27, 117-21): no file.']
write('milw_t024.csv', head, ST, T)
