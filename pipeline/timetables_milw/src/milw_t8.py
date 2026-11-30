import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''138 Savanna*
141 Sabula
147 Elk River Junction
155 Lyons
158 Clinton*
163 Camanche
173 Princeton
179 Le Claire
184 Pleasant Valley
190 Bettendorf
193 Davenport*
197 Nahant
201 Linwood
202 Buffalo
207 Montpelier
213 Fairport
221 Muscatine*
229 Ardon
233 Cranston
238 Cone
242 Gladwin
248 Haskins
256 Washington*
262 Titus
265 Wellston
271 Rubio
274 Richland
282 Linby
289 Farson
298 Rutledge
301 Ottumwa (Sherman St.)
302 Ottumwa*
308 Bidwell
315 Blakesburg
321 Brompton
326 Moravia
334 Rathbun
338 Mystic
344 Jerome
350 Seymour*
358 Sewal
366 Powersville
372 Lucerne
379 Newtown
384 Harris
391 Osgood
397 Galt
405 Laredo
412 Chula
416 Sturges
422 Chillicothe*
432 Dawn
436 Ludlow
442 Braymer
450 Cowgill
456 Polo
463 Elmira
469 Lawson
475 Excelsior Springs*
480 Moseby
483 Stockdale
488 Liberty
493 Birmingham
504 Kansas City*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i == 0 else ('Iowa', 'IA') if i <= 40 else ('Mo.', 'MO'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 8, April 25, 1948'
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
T = [
 train(ST, 'No25', '25', 'down', 'daily', 'p', 'The Southwest Limited', {0:'10.15',4:'10.58',5:'x11.06',6:'x11.20',7:'x11.27',9:'y11.41',10:'ar 11.51 / lv 12.01',16:'12.30',22:'1.12',30:'ar 2.32 / lv 2.42',37:'3.32',39:'3.48',44:'4.25',50:'5.22',53:'5.43',58:'6.31',63:'7.30'}, SRC,
   links='section of 107 at Savanna (Chicago *6.25 p.m., Table 6; column 107-25)'),
 train(ST, 'No3', '3', 'down', 'ex Sun', 'a', '', seq(10, '7.35,7.48,f7.56,-,f8.08,-,8.40,9.00,9.07,9.15,f9.22,9.34,9.48,f10.00,f10.05,10.14,10.23,10.40,10.53,f11.12,-,ar 11.28 / lv 11.40,f12.02,12.17,f12.29,12.40,12.51,1.00,1.15,1.25,1.47,1.59,2.10,2.22,2.31,2.43,2.53,3.07,3.19,f3.25,3.38,3.52,4.00,4.14,4.32,4.46,4.58,5.10,5.25,f5.33,f5.40,5.49,-,6.40'), SRC, kind='motor'),
 train(ST, 'No26', '26', 'up', 'daily', 'p', 'The Southwest Limited', {63:'7.25',58:'8.07',53:'8.53',50:'9.24',44:'10.15',39:'10.55',37:'11.12',30:'ar 12.08 / lv 12.18',22:'1.12',16:'2.15',10:'ar 2.55 / lv 3.05',7:'u3.23',6:'u3.30',5:'u3.42',4:'4.00',1:'4.36',0:'4.45'}, SRC,
   links='joins 108 at Savanna (to Chicago, Table 6; column 26-108)'),
 train(ST, 'No8', '8', 'up', 'ex Sun', 'a', '', seq(10, '7.10,f6.55,f6.49,-,f6.38,f6.29,6.17,5.58,f5.51,5.42,f5.34,5.26,5.14,f5.00,f4.54,4.43,4.37,4.25,4.14,f3.59,-,ar 3.22 / lv 3.40,f3.03,2.54,f2.44,2.36,2.25,2.20,2.09,2.00,1.47,1.32,1.21,1.05,1.00,12.47,12.36,12.22,12.07,f12.01,11.50,11.23,11.15,11.03,10.51,10.41,10.28,10.18,10.05,f9.50,f9.44,9.33,-,9.00'), SRC, kind='motor'),
]
head = ['Milwaukee Road, Table 8, Chicago - Savanna - Davenport - Ottumwa - Excelsior Springs - Kansas City (Official Guide, May 1948, page 987; table dated April 25, 1948;',
 "Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t008.png, printed sideways). CENTRAL TIME. Miles from Chicago. NOT BUILT YET.",
 'The Chicago - Savanna rows (No. 107-25 Chicago *6.25 p.m., Elgin v7.16, Davis Junction 8.22, Lanark 9.18, Mount Carroll 9.31, Savanna 9.50; No. 26-108 Savanna 5.28 a.m. -',
 'Chicago 9.10 a.m., Elgin (bullet) 8.10) repeat Table 6: not entered. Milwaukee rows (No. 25 lv. *5.15 p.m.; No. 26 arr. 9.30 a.m.) are connections (Table 9): not entered.',
 'No. 25 Savanna lv. 10.15 p.m.; No. 26 arr. Savanna 4.45 a.m. (Sabula 4.36, square: connects with No. 35, Table 15).',
 'Ottumwa: the table prints Ottumwa, Sherman St. (301) above and below arr. / lve. Ottumwa, Jefferson St. (302). The Southwest Limited calls at Sherman St. only (ar 2.32 / lv',
 '2.42 down, ar 12.08 / lv 12.18 up); the motor trains run in to Jefferson St. and back out (No. 3: Sherman St. 11.21, Jefferson St. arr. 11.28, lve. 11.40, Sherman St. 11.46;',
 'No. 8: Sherman St. 3.16, Jefferson St. arr. 3.22, lve. 3.40, Sherman St. 3.50): entered at Jefferson St. only.',
 'Nos. 3 and 8 are motor trains (dagger, daily except Sunday). Signs kept as printed (legend, page 987): f stops on signal to take or leave passengers; u stops for passengers',
 'from stations that are schedule stops between Kansas City and Davenport, also for passengers north and east of Sabula; x stops to leave passengers from Savanna and beyond, also',
 'for passengers to stations that are schedule stops between Davenport and Kansas City; y stops to discharge passengers from Chicago, St. Paul, Milwaukee or beyond.']
write('milw_t008.csv', head, ST, T)
