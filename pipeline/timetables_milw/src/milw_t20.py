import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
SRC = 'Official Guide, May 1948, Table 20, March 17, 1948'
H0 = ['Milwaukee Road, Table 20, Chicago - Milwaukee - Green Bay - Iron Mountain - Ontonagon - Houghton - Calumet (Official Guide, May 1948, page 991; table dated March 17, 1948;',
 "Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t020.png, printed sideways; the page gutter covers column 10). CENTRAL TIME. Miles from Chicago.",
 'NOT BUILT YET. Entered as milw_t020 (Milwaukee - Green Bay - Channing - Champion - Calumet) and milw_t020o (Channing - Ontonagon).',
 'Chicago - Milwaukee rows not entered (No. 9 *7.40 - 9.05 p.m., No. 19 *5.15 - 6.35, No. 21 *12.30 - 1.50 p.m.; up No. 2 Milwaukee 5.05 - Chicago 6.50 a.m., Nos. 10 / 12 10.10 - 11.30 a.m.,',
 'No. 14 8.05 - 9.40 p.m.: Table 1 has Nos. 14 and the main-line trains; the others to check at the build). Marinette / Menominee rows (square: via connecting bus from Coleman):',
 'not entered. Champion - Calumet is the Duluth, South Shore & Atlantic and Mineral Range ("D.S.S.& Atl.& M.R."; Calumet Mineral Range Station): track to find at the build.',
 'No. 10 (dagger, daily except Sunday; Green Bay Washington St. 7.00 - Milwaukee 10.00 a.m.) is under the page gutter in the May Guide: its times are taken from Brendan\'s image',
 'of the same table in an April 1948 timetable (30 Nov 2026; private repo scans/og1948_milw/milw_t020_april_no10.png), matching what shows of the May column. No. 12 (section sign,',
 'Sunday) Green Bay 7.25 - Milwaukee 10.00 a.m. is the Sunday run.']
S = '''85 Milwaukee*
93 North Milwaukee
102 Thiensville
107 Cedarburg
109 Grafton
113 Saukville
120 Fredonia
125 Random Lake
130 Adell
134 Waldo
139 Plymouth*
146 Elkhart Lake
152 Kiel
156 New Holstein
163 Chilton
170 Hilbert
175 Forest Junction
183 Greenleaf
192 De Pere
196 Green Bay (Washington St.)*
198 Green Bay (Oakland Ave.)
213 Sobieski
217 Abrams
224 Stiles Junction
229 Lena
237 Coleman
239 Pound
242 Beaver
248 Crivitz
253 Middle Inlet
259 Wausaukee
268 Amberg
278 Pembine*
291 Iron Mountain*
305 Randville
312 Sagola
315 Channing*
327 Witch Lake
330 Witbeck
337 Republic
347 Champion*
353 Michigamme
358 Nestoria
378 L'Anse*
410 Houghton*
411 Hancock*
424 Calumet*'''
ST = stations(S, lambda i: ('Wis.', 'WI') if i <= 31 else ('Mich.', 'MI'), lambda i: 'C')
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
T = [
 train(ST, 'No9', '9', 'down', 'daily', 'p', 'The Copper Country Limited', full('9.15,-,-,-,-,-,-,-,-,-,10.26,-,b10.48,-,11.03,-,-,-,b11.48,ar 11.59 / lv 12.12,ar 12.20 / lv 12.35,f1.00,f1.10,f1.20,1.30,1.43,f1.48,f1.53,2.10,f2.19,2.30,-,ar 3.25 / lv 3.25,3.55,f4.19,f4.30,ar 4.40 / lv 5.00,f5.23,f5.27,5.40,ar 6.05 / lv v6.20,f6.34,6.55,7.27,8.30,8.40,9.15'), SRC,
   links='from Chicago (*7.40 p.m.); cars to Sault Ste. Marie by Soo Line No. 8 at Pembine (Table 23; on_soo_t007)'),
 train(ST, 'No19', '19', 'down', 'daily', 'p', '', full('6.45,-,7.13,7.23,f7.30,f7.37,7.45,7.55,f8.01,f8.07,8.15,8.27,8.37,8.44,8.55,9.07,f9.18,f9.28,9.41,9.55'), SRC, links='from Chicago (*5.15 p.m.)'),
 train(ST, 'No21', '21', 'down', 'daily', 'p', 'The Chippewa', full('2.00,-,-,-,-,-,-,-,-,-,3.03,c3.15,-,-,3.33,3.44,-,-,-,ar 4.23 / lv 4.28,ar 4.35 / lv 4.42,-,-,f5.22,-,5.40,-,-,6.04,-,6.18,f6.33,ar 6.50 / lv 6.50,7.10,-,7.45,7.55'), SRC,
   links='from Chicago (*12.30 p.m.); same 21 at Channing (to Ontonagon, milw_t020o)'),
 train(ST, 'No2', '2', 'up', 'daily', 'p', 'The Copper Country Limited', rev('4.45,5.10,5.27,6.23,7.10,7.28,ar 7.42 / lv 7.55,8.16,f8.29,f8.34,ar 8.55 / lv 9.15,9.21,f9.31,10.00,ar 10.20 / lv 10.45,f11.00,11.15,f11.24,11.40,f11.50,f11.55,12.01,12.15,f12.22,f12.33,f12.40,ar 1.10 / lv 1.30,ar 1.40 / lv 1.50,2.00,-,-,2.34,2.47,b2.57,-,-,3.27,-,-,-,-,-,-,-,-,-,4.55'), SRC,
   links='on to Chicago (6.50 a.m.); cars from Sault Ste. Marie by Soo Line No. 7 at Pembine (Table 23)'),
 train(ST, 'No10', '10', 'up', 'ex Sun', 'a', '', rev('-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,7.00,7.08,7.20,7.29,7.38,7.50,8.00,8.07,8.17,8.30,8.38,8.42,8.51,9.00,9.08,9.14,9.21,9.31,-,10.00'), SRC + '; No. 10 times from the same table in the April 1948 timetable',
   links='on to Chicago (11.30 a.m.; Milwaukee lve. 10.10)'),
 train(ST, 'No12', '12', 'up', 'Sun', 'a', '', rev('-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,-,7.25,7.33,f7.44,f7.53,f8.00,8.11,8.20,8.25,f8.35,f8.47,f8.54,f8.58,9.05,f9.12,f9.20,f9.25,f9.28,f9.34,-,10.00'), SRC,
   links='on to Chicago (11.30 a.m.; column 12-10)'),
 train(ST, 'No14', '14', 'up', 'daily', 'p', 'The Chippewa', rev('-,-,-,-,-,-,-,-,-,-,2.00,2.08,-,2.45,ar 3.05 / lv 3.05,-,3.32,-,3.55,-,-,4.11,-,f4.26,-,-,ar 5.00 / lv 5.10,ar 5.19 / lv 5.25,-,-,-,6.02,6.13,e6.22,e6.27,e6.34,6.48,-,-,-,-,-,-,-,-,-,7.55'), SRC,
   links='same 14 at Channing (from Ontonagon, milw_t020o); on to Chicago (9.40 p.m., Table 1)'),
]
write('milw_t020.csv', H0 + ['This file: Milwaukee - Channing - Champion - Calumet. Green Bay prints four rows: arr. / lve. Washington St. (196) and arr. / lve. Oakland Ave. (198): two stations.',
 'Pembine, Channing and Champion print arr. / lve. rows: one row each; up trains read the lower row as the arrival.',
 'Signs kept as printed where a letter (legend, page 991): b stops to leave from or take for Milwaukee and beyond; c stops to leave from Milwaukee or beyond or take for Green Bay or',
 'beyond; e stops to leave from Green Bay or beyond or take for Milwaukee and beyond; f; v will wait 30 minutes for passengers from No. 9 (No. 9 Champion v6.20). Psi at Pound',
 '(Nos. 21, 14, no time: connection by bus to and from Coleman, Table 105): not entered.'], ST, T)
So = stations('315 Channing*\n323 Kelso Junction\n335 Amasa\n348 Parks Siding\n362 Sidnaw\n381 Pori\n388 McKeever\n389 Mass\n396 Rockland\n408 Ontonagon*', lambda i: ('Mich.', 'MI'), lambda i: 'C')
To = [train(So, 'No21', '21', 'down', 'daily', 'p', 'The Chippewa', full('8.02,-,8.39,f8.59,x9.23,f9.56,-,10.10,10.25,10.50'), SRC, links='same 21 at Channing (milw_t020)'),
 train(So, 'No14', '14', 'up', 'daily', 'a', 'The Chippewa', {9:'11.10',8:'f11.33',7:'11.48',5:'f12.01',4:'12.28',3:'f12.53',2:'1.13',0:'1.50'}, SRC, links='same 14 at Channing (milw_t020)')]
write('milw_t020o.csv', H0 + ['This file: Channing - Ontonagon. No. 21 arr. Channing 7.55, lve. 8.02 p.m.; No. 14 arr. Channing 1.50, lve. *2.00 p.m.',
 'x (No. 21 Sidnaw 9.23): will wait until 10.00 p.m. for passengers from D.S.S.& A. Ry. train No. 7.'], So, To)
