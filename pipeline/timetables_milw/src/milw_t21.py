import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''221 New Lisbon*
233 Necedah
247 Finley
254 Babcock
267 Nekoosa
270 Port Edwards
274 Wisconsin Rapids*
281 Rudolph
287 Junction City
296 Dancy
298 Knowlton
304 Mosinee
311 Rothschild
313 Schofield
317 Wausau*
322 Brokaw
336 Merrill*
349 Irma
358 Tomahawk*
364 Heafford Junction
368 Deer Trail
373 Harshaw
375 Goodnow
384 Hazelhurst
386 Rantz
388 Kawaga
389 Minocqua*
391 Woodruff'''
ST = stations(S, lambda i: ('Wis.', 'WI'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 21, February 22, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
T = [
 train(ST, 'No217', '217', 'down', 'daily', 'a', 'The Tomahawk', full('4.15,4.33,-,5.07,5.31,5.43,6.10,6.24,6.38,6.50,6.55,7.10,7.25,7.30,ar 7.50 / lv 8.00,8.13,8.43,f9.10,9.29,9.43,-,10.00,f10.09,10.25,f10.30,-,ar 10.40 / lv 10.45,10.50'), SRC,
   links='section of 17 (The Tomahawk with The Columbian, Chicago *11.15 p.m., Table 1) at New Lisbon (arr. 3.49 a.m.; column 17-217)'),
 train(ST, 'No201', '201', 'down', 'daily', 'p', 'The Hiawatha-North Woods Service', full('4.15,f4.30,-,f5.00,-,5.18,5.30,-,5.55,-,-,6.20,f6.30,-,ar 6.45 / lv 6.50,-,7.25,-,8.02,8.10,-,u8.24,-,f8.47,-,-,9.00'), SRC,
   links='section of 101 (The Afternoon Hiawatha, Chicago *1.00 p.m., Table 1) at New Lisbon (arr. 4.11 p.m.; column 101-201)'),
 train(ST, 'No200', '200', 'up', 'daily', 'a', 'The Hiawatha-North Woods Service', rev('10.40,ar 10.45 / lv 10.50,-,-,10.59,-,f11.19,-,f11.33,11.44,11.58,12.15,f12.42,ar 12.56 / lv 1.01,-,1.14,1.25,-,-,1.48,-,2.15,2.23,-,2.40,-,3.10,3.35'), SRC,
   links='joins 100 (The Afternoon Hiawatha) at New Lisbon (lv. 3.57 p.m., Chicago 7.15 p.m., Table 1; column 200-100)'),
 train(ST, 'No256', '256', 'up', 'daily', 'p', 'The Tomahawk', rev('-,6.30,f6.33,f6.36,6.39,f6.52,7.00,f7.08,7.15,7.29,f7.46,8.10,8.40,ar 9.00 / lv 9.15,9.24,9.29,9.42,9.51,9.57,10.07,10.21,10.40,10.48,11.00,11.27,-,12.01,12.20'), SRC,
   links='joins 56 (The Tomahawk with the Fast Mail, New Lisbon 1.53 a.m., Chicago 6.30 a.m., Table 1) at New Lisbon (column 256-56)'),
]
head = ['Milwaukee Road, Table 21, Chicago - Wisconsin Rapids - Wausau - Merrill - Tomahawk - Minocqua - Woodruff (Official Guide, May 1948, page 991; table dated February 22, 1948;',
 "Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t021.png, printed sideways). CENTRAL TIME. Miles from Chicago. All trains daily (*). NOT BUILT YET.",
 'New Lisbon - Woodruff only: Chicago - Milwaukee - Watertown - Portage - New Lisbon rows repeat Table 1 ("For complete service between Chicago-Milwaukee and New Lisbon, see',
 'Table 1"): No. 17 Chicago *11.15 p.m., Deerfield d11.45, Milwaukee 12.45 / 12.55, Portage 2.52, arr. New Lisbon 3.49 a.m.; No. 101 Chicago *1.00 p.m., Milwaukee 2.15, Portage 3.34,',
 'Wisconsin Dells (triangle: connection made by bus from Portage), arr. New Lisbon 4.11 p.m.; No. 100 New Lisbon 3.57 - Portage 4.32 - Watertown 5.10 - Milwaukee 5.55 / 6.00 -',
 'Chicago 7.15 p.m.; No. 56 New Lisbon 1.53 a.m. - Wisconsin Dells y2.20 - Portage 2.48 - Watertown 3.38 - Milwaukee 4.32 / 4.45 - Deerfield (natural sign) 5.47 - Chicago 6.30 a.m.',
 'Minocqua and Wausau print arr. / lve. rows: one row; up trains read the lower row as the arrival. No. 201 ends at Minocqua 9.00 p.m.; No. 256 starts there (*6.30 p.m.).',
 'Signs: f; u stops to leave revenue passengers from Wausau or beyond (No. 201 Harshaw).']
write('milw_t021.csv', head, ST, T)
S2 = stations('315 Channing*\n323 Kelso Junction\n330 Crystal Falls*\n333 Fortune Lake\n349 Stambaugh\n350 Iron River*', lambda i: ('Mich.', 'MI'), lambda i: 'C')
S22 = 'Official Guide, May 1948, Table 22, February 22, 1948'
T2 = [train(S2, 'No709', '709', 'down', 'daily', 'a', '', full('5.20,5.40,6.05,f6.25,7.00,7.10'), S22, kind='mixed', links='connection from 9 (The Copper Country Limited, arr. Channing 4.40 a.m., Table 20; column 9-709)'),
 train(S2, 'No714', '714', 'up', 'daily', 'a', '', rev('8.00,8.05,f8.40,9.05,9.30,10.00') if False else {5:'8.00',4:'8.05',3:'f8.40',2:'9.05',1:'9.30',0:'10.00'}, S22, kind='mixed')]
write('milw_t022.csv', ['Milwaukee Road, Table 22, Chicago - Channing - Crystal Falls - Iron River (Official Guide, May 1948, page 991; table dated February 22, 1948; Brendan\'s image,',
 '30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t022.png). CENTRAL TIME. Miles from Chicago. NOT BUILT YET.',
 'Rail: No. 709 (crescent sign: mixed train, Table 23 legend) Channing *5.20 - Iron River 7.10 a.m. and No. 714 (Mix.) Iron River *8.00 - Channing 10.00 a.m. The other columns are',
 'Milwaukee Road buses, not entered: No. 21 (The Chippewa) arr. Channing 7.55, bus (double dagger) Channing 8.05 - Crystal Falls 8.28 - Stambaugh 8.55 - Iron River 9.00 p.m.;',
 '"Bus." column Sagola z2.10 - Crystal Falls 2.30 - Iron River 3.00 p.m. (z: bus service between Sagola and Iron River); No. 14 Iron River z12.45 - Crystal Falls 1.30 - Sagola',
 'z2.00 p.m. (lve. Channing *2.00, Table 20); No. 2 Iron River (double dagger) 6.45 - Crystal Falls 7.18 - Channing 8.00 p.m. (lve. Channing 9.15, Table 20).',
 'The Chicago / Milwaukee / Green Bay / Iron Mountain / Sagola rows repeat Table 20. f stops on signal.'], S2, T2)
