import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
def full(s, start=0): return {start + k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(ST, s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
def H(t, title, img, tz, extra=[]): return [f'Milwaukee Road, Table {t}, {title} (Official Guide, May 1948, page 996, "Branch Lines in South Dakota and Washington"; table dated February 22, 1948',
  f'unless noted; Brendan\'s image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/{img}). {tz}. NOT BUILT YET. Signs (legend, page 996): * daily; dagger daily except',
  'Sunday; a Tuesday, Thursday and Saturday; c Monday, Wednesday and Friday; d Tuesday and Saturday; f stops on signal; triangle motor; filled square mixed train.'] + extra
def one(fn, t, title, img, spec, stf, tz, trains, extra=[], date='February 22, 1948'):
    ST = stations(spec, stf, lambda i: tz); S = f'Official Guide, May 1948, Table {t}, {date}'
    T = [train(ST, c, n, dirn, days, h, '', cells(ST) if callable(cells) else cells, S, kind=k, links=l) for c, n, dirn, days, h, k, cells, l in trains]
    write(fn, H(t, title, img, 'MOUNTAIN TIME' if tz == 'M' else 'CENTRAL TIME', extra), ST, T)
SD = lambda i: ('S. Dak.', 'SD'); IMG = 'milw_p996.png'
one('milw_t063.csv', 63, 'Andover - Brampton', IMG, '0 Andover*\n7 Pierpont\n15 Langford\n22 Spain\n28 Britton*\n38 Newark\n43 Brampton', lambda i: ('N. Dak.', 'ND') if i == 6 else ('S. Dak.', 'SD'), 'C',
 [('No605', '605', 'down', 'ex Sun', 'a', 'mixed', full('8.30,9.00,9.35,9.57,10.50,11.20,11.35'), ''),
  ('No606', '606', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '11.45,11.59,1.10,1.25,2.05,2.40,3.00'), '')])
one('milw_t064.csv', 64, 'Roscoe - Orient', IMG, '0 Roscoe*\n12 Loyalton\n20 Norbeck\n23 Millard\n32 Faulkton*\n41 Orient', SD, 'C',
 [('No972', '972', 'down', 'TS', 'p', 'mixed', full('2.10,f2.45,f3.10,-,4.00,4.25'), ''),
  ('No971', '971', 'up', 'TS', 'p', 'mixed', lambda ST: rev(ST, '4.40,5.10,-,f5.40,f6.10,6.45'), '')], ['Mixed, d (Tuesday and Saturday).'])
one('milw_t065.csv', 65, 'Aberdeen - Edgeley', IMG, '0 Aberdeen*\n8 Gage\n13 Westport\n19 Barnard\n26 Frederick\n32 Winship\n37 Ellendale*\n42 Duane\n49 Monango Crossing\n50 Monango\n57 Potts\n64 Edgeley*',
 lambda i: ('S. Dak.', 'SD') if i <= 4 else ('N. Dak.', 'ND'), 'C',
 [('No705', '705', 'down', 'ex Sun', 'a', 'mixed', full('8.15,f8.35,8.50,9.07,9.30,f9.48,10.15,f10.31,10.48,10.55,f11.13,11.30'), ''),
  ('No706', '706', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.20,f1.38,1.58,2.03,f2.19,2.41,f2.55,3.14,3.36,3.52,f4.07,4.30'), '')])
one('milw_t066.csv', 66, 'Marion Junction - Menno', IMG, '0 Marion Junction*\n10 Freeman\n21 Menno', SD, 'C',
 [('No465', '465', 'down', 'MWF', 'p', 'mixed', full('9.30,10.02,10.40'), ''), ('No466', '466', 'up', 'MWF', 'p', 'mixed', lambda ST: rev(ST, '11.00,11.35,12.10'), '')],
 ['Mixed, c (Monday, Wednesday and Friday). No. 465 Marion Junction 9.30 - Menno 10.40 p.m.; No. 466 back from Menno 11.00 p.m., arriving Marion Junction 12.10 a.m. (Brendan, 30 Nov 2026).'])
one('milw_t066a.csv', '66a', 'Tyndall - Springfield', IMG, '0 Tyndall*\n7 Kingsburg\n12 Springfield', SD, 'C',
 [('No497', '497', 'down', 'MWF', 'a', 'mixed', full('8.00,8.20,8.35'), ''), ('No498', '498', 'up', 'MWF', 'a', 'mixed', lambda ST: rev(ST, '9.00,9.25,9.50'), '')], ['Mixed, c.'])
S67 = '0 Mobridge*\n13 Snake Creek\n26 Trail City*\n33 Du Charme\n39 Promise\n46 Virginia\n56 La Plant\n66 Ridgeview\n74 Thatcher\n83 Parade\n90 Eagle Butte*\n100 Lantry\n109 Dupree\n118 Red Elm\n132 Faith*'
one('milw_t067.csv', 67, 'Mobridge - Trail City - Faith', IMG, S67, SD, 'M',
 [('No205', '205', 'down', 'MWF', 'a', 'mixed', full('11.30,f12.10,ar 12.35 / lv 1.10,f1.35,f1.55,f2.15,2.55,f3.25,f3.45,f4.10,4.45,5.15,5.45,6.10,6.50'), ''),
  ('No405', '405', 'down', 'TTS', 'p', 'motor', full('2.15,f2.35,f2.50,f3.05,3.30,3.53,f4.11,4.33,4.50,5.12,5.35,5.55,6.25', 2), 'from Mobridge (10.30 a.m., arr. Trail City 11.30 a.m., as in Table 69: entered there)'),
  ('No406', '406', 'up', 'MWF', 'a', 'motor', lambda ST: rev(ST, '6.30,6.59,7.21,7.43,8.07,f8.23,f8.43,f9.01,9.23,f9.43,f9.59,f10.13,ar 10.33 / lv 10.36,f11.03,11.30'), ''),
  ('No206', '206', 'up', 'TTS', 'a', 'mixed', {14:'8.00',13:'8.35',12:'9.05',11:'9.35',10:'10.20',9:'f10.38',8:'f11.01',7:'f11.22',6:'12.01',5:'f12.30',4:'f12.50',3:'f1.10',2:'1.35'}, 'on to Mobridge with 408 (Trail City 2.20, Table 69, column 408-206)')],
 ['Nos. 205, 206 mixed; Nos. 405, 406 motor (triangle). Days: No. 205 c, No. 405 a, No. 406 c, No. 206 a. Trail City prints arr. / lve. rows. No. 405 Mobridge a10.30 - Trail City',
  'arr. 11.30 a.m. is the same run as Table 69\'s No. 405 (to Isabel 12.55): entered there; here from Trail City 2.15 p.m. No. 206 Trail City lve. 2.20 - Snake Creek f3.01 - Mobridge',
  '3.45 p.m. is Table 69\'s column 408-206: entered there.'])
one('milw_t069.csv', 69, 'Mobridge - Isabel', IMG, '0 Mobridge*\n4 Moreau Junction\n26 Trail City*\n36 Glencross\n44 Timber Lake\n54 Firesteel\n62 Isabel', SD, 'M',
 [('No105', '105', 'down', 'MWF', 'a', 'mixed', full('10.30,10.40,11.35,12.01,12.20,12.50,1.15'), ''),
  ('No405', '405', 'down', 'TTS', 'a', 'motor', full('10.30,10.40,11.30,11.50,12.10,12.35,12.55'), ''),
  ('No408', '408', 'up', 'TTS', 'p', 'motor', lambda ST: rev(ST, '12.55,1.15,1.38,1.55,2.20,3.30,3.45'), 'joined by 206 (from Faith, Table 67) at Trail City; column 408-206'),
  ('No106', '106', 'up', 'MWF', 'p', 'mixed', lambda ST: rev(ST, '1.20,1.40,2.15,2.35,3.05,3.55,4.05'), '')],
 ['Nos. 105, 106 mixed (c); Nos. 405, 408 motor (triangle, a). The Trail City - Isabel line leaves the Faith line (Table 67) at Trail City. As printed: No. 408-206 Moreau Junction',
  '3.30 after Trail City 2.20 (22 miles in 70 min) and No. 105 Moreau Junction 10.40.'])
one('milw_t070.csv', 70, 'Tripp - Stickney', IMG, '0 Tripp*\n11 Delmont\n20 Armour*\n29 Corsica\n41 Stickney', SD, 'C',
 [('No203', '203', 'down', 'ex Sun', 'a', 'mixed', full('7.30,8.15,9.00,9.45,10.30'), ''), ('No208', '208', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '11.00,11.40,12.15,12.45,1.15'), '')])
one('milw_t071.csv', 71, 'Milbank - Sisseton', IMG, '0 Milbank*\n10 Corona\n17 Wilmot\n27 Peever\n37 Sisseton*', SD, 'C',
 [('No505', '505', 'down', 'ex Sun', 'a', 'mixed', full('10.00,10.30,11.05,11.35,12.15'), ''), ('No516', '516', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.30,2.00,2.30,2.55,3.45'), '')])
one('milw_t072.csv', 72, 'Yankton - Platte', IMG, '0 Yankton*\n6 Napa\n16 Tabor\n27 Tyndall*\n38 Avon\n52 Wagner*\n66 Lake Andes\n76 Geddes\n88 Platte*', SD, 'C',
 [('No503', '503', 'down', 'ex Sun', 'p', 'motor', full('5.15,5.30,5.56,ar 6.22 / lv 6.22,6.50,7.27,8.03,8.27,9.00'), ''),
  ('No597', '597', 'down', 'ex Sun', 'a', 'mixed', full('6.15,6.30,7.05,ar 7.35 / lv 10.00,10.45,11.45,1.01,1.55,2.35'), ''),
  ('No598', '598', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '7.45,8.30,9.00,10.20,11.40,ar 12.20 / lv 12.20,1.00,1.45,2.00'), ''),
  ('No508', '508', 'up', 'ex Sun', 'a', 'motor', lambda ST: rev(ST, '11.05,11.36,12.01,12.31,1.06,ar 1.30 / lv 1.30,1.50,2.16,2.25'), '')],
 ['Nos. 503, 508 motor (triangle); Nos. 597, 598 mixed (filled square); all dagger. Tyndall prints arr. / lve. rows.'])
one('milw_t073.csv', 73, 'Sioux Falls - Egan', IMG, '593 Sioux Falls Junction\n591 Egan', SD, 'C',
 [('No395', '395', 'down', 'ex Sun', 'p', 'mixed', full('12.10,12.15'), 'same 395 from Sioux Falls (Table 5)'), ('No396', '396', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '2.50,3.00'), 'same 396 to Sioux Falls (Table 5)')],
 ['(Table dated March 1948.) Table 73 prints Sioux City - Canton - Sioux Falls - Renner - Baltic - Dell Rapids - Trent - Egan for motor Nos. 315 / 316 and mixed Nos. 395 / 396: the same',
  'trains as Table 5 (Sioux Falls - Sioux Falls Junction), where Table 5\'s notes give No. 395 "arrives Egan 12.15 p.m." and No. 396 "leaves Egan 2.50 p.m.". Entered here only the',
  'Sioux Falls Junction - Egan hop (miles as Table 12: Egan 591, Sioux Falls Junction 593), times from Table 5 (12.10 / 3.00) and Table 73 (12.15 / 2.50).'], date='March 1948')
