import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''281 Calmar*
284 Conover
291 Ridgeway
299 Cresco*
310 Lime Springs
315 Chester
323 Le Roy
331 Taopi
335 Adams
341 Rose Creek
349 Austin*
352 Ramsey
364 Blooming Prairie
370 Bixby
376 Pratt
382 Owatonna*
387 Medford
397 Faribault*
407 Dundas
410 Northfield*
416 Castle Rock
423 Farmington
430 Rosemount
443 Mendota
449 St. Paul*
460 Minneapolis*'''
ST = stations(S, lambda i: ('Iowa', 'IA') if i <= 5 else ('Minn.', 'MN'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 14, February 22, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
T = [
 train(ST, 'No123', '123', 'down', 'Sun', 'p', '', full('2.45,-,f3.01,3.15,f3.29,f3.36,3.45,f3.55,4.00,4.10,ar 4.20 / lv 4.25,-,4.41,f4.48,f4.54,5.05,f5.11,5.25,f5.38,5.45,f5.52,6.05,f6.19,6.35,7.00,7.50'), SRC),
 train(ST, 'No121', '121', 'down', 'ex Sun', 'p', '', full('1.55,2.00,2.11,2.25,2.39,2.47,2.57,3.07,3.14,3.24,ar 3.35 / lv 3.50,-,4.09,4.18,f4.26,4.36,4.45,5.00,5.15,5.20,5.30,6.05,6.15,6.35,7.00,7.50'), SRC),
 train(ST, 'No103', '103', 'down', 'daily', 'a', '', full('5.50,-,6.06,6.21,6.36,f6.43,6.53,f7.03,7.09,-,ar 7.30 / lv 7.45,-,8.04,-,-,8.29,-,8.50,-,9.07,-,9.27,-,9.53,10.10,10.50'), SRC,
   links='section of 3 (The Marquette, Chicago *10.30 p.m.) at Calmar (arr. 5.21 a.m.; Tables 13, 11; column 3-103); cars 203 at Austin (Table 12)'),
 train(ST, 'No118', '118', 'up', 'daily', 'a', 'The Marquette', {25:'8.20',24:'9.00',22:'9.35',21:'9.42',19:'10.09',17:'10.30',15:'10.53',12:'11.17',10:'ar 11.35 / lv 11.45',6:'12.20',3:'12.49',0:'1.15'}, SRC,
   links='joins 118 (from Mason City, Table 11) at Calmar (lv. *1.27 p.m.)'),
 train(ST, 'No122', '122', 'up', 'daily', 'p', '', full('12.25,-,12.07,11.55,11.36,f11.28,11.18,f11.06,11.01,f10.52,ar 10.25 / lv 10.40,-,10.03,-,-,9.38,f9.25,9.13,-,8.49,-,8.27,-,-,7.45,7.00'), SRC,
   links='joins 22 (The Sioux, from Canton, Table 11) at Calmar (lv. *12.40 a.m.; column 122-22); cars from 222 at Austin (Table 12)'),
]
head = ['Milwaukee Road, Table 14, Chicago - Milwaukee - Calmar - Austin - St. Paul - Minneapolis (Official Guide, May 1948, page 989; table dated February 22, 1948; Brendan\'s',
 "image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t014.png). CENTRAL TIME. Miles from Chicago. NOT BUILT YET.",
 'Calmar - Minneapolis only: the Chicago / Milwaukee - Madison - Marquette - Calmar rows repeat Tables 16, 17, 13 and 11 (No. 3-103: Chicago *10.30 p.m., Madison 1.24 / *1.34,',
 'Marquette 4.03, arr. Calmar 5.21 a.m., where Table 11 prints No. 3 at 5.35 going on to Mason City; Milwaukee *7.55 - Madison 9.40 p.m. via Watertown; No. 118 lve. Calmar *1.27,',
 'Marquette *2.39, Madison *4.38, arr. Chicago *7.50 p.m., Madison †4.51 - Milwaukee †6.42; No. 122-22 lve. Calmar *12.40, Marquette 2.25, Madison 5.11 / 5.26, Chicago 8.50 a.m.).',
 'Days: section sign No. 123 Sunday only; dagger No. 121 daily except Sunday; others daily. Austin prints arr. / lve. rows: one row.',
 'Signs: f stops on signal. No. 118 stops with a sign and no time not entered: square (Conover, Ridgeway, Lime Springs, Chester, Taopi, Adams, Rose Creek, Bixby, Pratt, Medford:',
 'stops to take revenue passengers for points beyond Marquette and south of Calmar and to leave from St. Paul and beyond) and square-root (Dundas, Castle Rock, Mendota: stops',
 'to take revenue passengers for points beyond Marquette and south of Calmar).']
write('milw_t014.csv', head, ST, T)
