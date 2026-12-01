import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
def full(s, start=0): return {start + k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(ST, s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
def H(t, title, d, img, tz, extra=[]): return [f'Milwaukee Road, Table {t}, {title} (Official Guide, May 1948, page 995; table dated {d}; Brendan\'s image, 30 Nov 2026; scan in the private repo,',
  f'scans/og1948_milw/{img}). {tz}. NOT BUILT YET. Signs (legend, page 995): * daily; dagger daily except Sunday; double dagger daily except Saturday; filled square mixed train;',
  'f stops on signal. Trains headed "Fht." carry passengers on signal (Brendan, 30 Nov 2026): entered as mixed.'] + extra
def one(fn, t, title, d, img, spec, stf, tz, trains, extra=[]):
    ST = stations(spec, stf, lambda i: tz); S = f'Official Guide, May 1948, Table {t}, {d}'
    T = [train(ST, c, n, dirn, days, h, '', cells(ST) if callable(cells) else cells, S, kind=k, links=l) for c, n, dirn, days, h, k, cells, l in trains]
    write(fn, H(t, title, d, img, 'MOUNTAIN TIME' if tz == 'M' else 'CENTRAL TIME', extra), ST, T)
MT = lambda i: ('Mont.', 'MT')
S54 = '''0 Harlowton*
8 Wright
15 Oka
22 Judith Gap
27 Garneill
34 Straw
39 Sipple
44 Moore
53 Glengarry
63 Lewistown*
69 McDonnell
70 Hanover
75 Amherst
78 Ware
81 Danvers
90 Hoosac
96 Denton
102 Coffee Creek
107 Arrow Creek
118 Pownal
130 Square Butte
137 Geraldine
149 Montague
158 Shonkin
165 Big Sag
169 Highwood
176 Waltham
186 Salem
196 Falls Yard
199 Great Falls*
207 Manchester
212 Vaughn
219 Dracut
224 Ashuelot
234 Fairfield
244 Eastham Junction
252 Choteau*
258 Farmington
265 Agawam'''
one('milw_t054.csv', 54, 'Harlowton - Lewistown - Great Falls - Agawam', 'February 22, 1948', 'milw_t054.png', S54, MT, 'M',
 [('No117', '117', 'down', 'daily', 'a', 'motor', full('7.15,f7.30,f7.42,f7.54,8.04,8.18,f8.28,8.37,f8.54,ar 9.15 / lv 9.25,f9.35,9.39,f9.48,f9.53,9.59,f10.17,10.31,10.43,f10.52,f11.12,11.36,11.50,12.09,12.24,f12.37,12.44,12.58,f1.23,f1.46,2.00'), ''),
  ('No195', '195', 'down', 'ex Sat', 'a', 'mixed', full('10.00,-,f10.30,f10.50,-,f11.10,-,12.01,f12.25,-,-,1.50,2.10,f2.30,f2.50,-,f3.25,f3.45,-,4.44', 9), ''),
  ('No403', '403', 'down', 'ex Sun', 'a', 'mixed', full('9.00,-,-,f9.55,f10.15,10.45,11.10,11.45,12.05,12.25', 29), ''),
  ('No118', '118', 'up', 'daily', 'p', 'motor', lambda ST: rev(ST, '-,-,-,-,-,-,-,-,-,4.35,f4.44,f4.59,5.23,5.35,f5.41,5.52,6.03,6.30,6.41,f7.01,f7.26,7.34,7.46,f7.58,8.16,f8.22,f8.28,f8.38,f8.42,ar 9.00 / lv 9.10,f9.31,9.49,f9.58,10.10,10.25,f10.38,f10.52,f11.04,11.30'), ''),
  ('No196', '196', 'up', 'ex Sun', 'a', 'mixed', {28:'5.00',26:'f6.10',25:'6.30',23:'f7.15',22:'f7.45',21:'8.25',20:'9.00',17:'f10.43',16:'11.05',14:'f11.50',12:'f12.15',11:'f12.35',9:'1.00'}, ''),
  ('No404', '404', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '12.35,12.55,1.15,1.40,2.20,f2.45,f3.00,-,-,3.50'), '')],
 ['Miles from Harlowton. Nos. 117 / 118 motor (*); Nos. 195, 196, 403, 404 headed "Fht.". No. 195 Lewistown double dagger 10.00 a.m. - Falls Yard 4.44 p.m. (the Great Falls cell reads',
  '"P M"); No. 196 Falls Yard dagger 5.00 a.m. - Lewistown 1.00 p.m. Lewistown prints arr. / lve. rows: one row. "See Table 2 for connections at Harlowton." The Great Falls -',
  'Agawam part (miles 199 - 265 from Harlowton) is a branch from Great Falls.'])
S57 = '0 Lewistown*\n9 Dunlap\n10 Heath\n13 Orange\n15 Piper\n21 Forest Grove\n27 Becket\n36 Grass Range\n47 Teigen\n59 Winnett*'
one('milw_t057.csv', 57, 'Lewistown - Winnett', 'February 22, 1948', 'milw_t057.png', S57, MT, 'M',
 [('No292', '292', 'down', 'ex Sun', 'a', 'mixed', full('9.45,f10.05,10.50,f11.00,f11.15,11.31,11.50,12.10,12.35,1.00'), ''),
  ('No291', '291', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.50,2.15,2.40,2.55,3.15,f3.31,f3.40,4.20,f4.31,5.00'), '')],
 ['Mixed (filled square), dagger. "See Table 54 for connections at Lewistown."'])
S58 = '0 Three Forks*\n4 Carpenter\n6 Logan\n12 Manhattan\n16 Camp Creek\n17 Belgrade Junction\n20 Holland\n24 West Gallatin\n27 Bozeman Hot Springs\n30 Blackwood\n31 Potter\n32 Balmont\n34 Matthews\n35 Patterson\n39 Bozeman*'
one('milw_t058.csv', 58, 'Three Forks - Bozeman Hot Springs - Bozeman', 'February 22, 1948', 'milw_t058.png', S58, MT, 'M',
 [('No593', '593', 'down', 'ex Sun', 'a', 'mixed', full('2.00,f2.15,f2.22,2.38,f2.51,f2.54,f3.03,f3.15,3.30,f3.38,f3.43,f3.49,f3.52,f3.58,4.15'), ''),
  ('No592', '592', 'up', 'ex Sat', 'p', 'mixed', lambda ST: rev(ST, '10.00,f10.15,f10.20,f10.25,f10.35,f10.40,f10.50,f11.05,f11.15,-,f11.36,12.08,f12.24,f12.30,12.45'), '')],
 ['Mixed (filled square). Nos. 593 (dagger) / 592 (double dagger) as printed in Table 58 (Three Forks, Manhattan, Bozeman Hot Springs - Bozeman) and Table 60 (Three Forks - Gallatin',
  'Gateway, page 995, scans/og1948_milw/milw_t060.png: the same two trains with Carpenter, Logan, Camp Creek, Belgrade Junction, Holland and West Gallatin): stations combined here.',
  'Table 60 Bozeman Hot Springs - Atkins - Gallatin Gateway: buses only ("See Note"; steam service in connection with the Olympian Hiawatha or Columbian whenever required for',
  'special equipment or more passengers than the buses seat): not entered. Bozeman - Menard (63): freight service only.'])
S59 = '0 Ortonville*\n13 Clinton\n20 Graceville\n26 Collis\n31 Dumont\n38 Wheaton\n47 White Rock\n51 Blackmer\n57 Fairmount\n63 Tyler\n71 Wahpeton*\n85 Abercrombie\n90 Enloe\n95 Christine\n98 Lithia\n102 Hickson\n107 Wild Rice\n117 Fargo*'
one('milw_t059.csv', 59, 'Ortonville - Fargo', 'February 22, 1948', 'milw_t059.png', S59, lambda i: ('Minn.', 'MN') if i <= 5 else ('S. Dak.', 'SD') if i == 6 else ('N. Dak.', 'ND'), 'C',
 [('No463', '463', 'down', 'ex Sun', 'a', 'mixed', full('9.45,10.30,11.00,f11.15,11.30,12.20,1.00,f1.15,1.35,f1.55,2.45,3.45,f4.00,4.30,f4.40,5.00,5.20,6.30'), ''),
  ('No464', '464', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '6.45,7.10,7.25,f7.35,7.50,f8.03,8.15,9.15,f9.45,10.25,f10.40,10.52,11.50,12.10,f12.30,1.00,1.45,2.30'), '')],
 ['Mixed. "See Table 2 for connections at Ortonville."'])
S61 = '0 McLaughlin*\n9 Maple Leaf\n17 Selfridge\n27 Chadwick\n35 Shields\n44 Freda\n51 Raleigh\n61 Brisbane\n68 Leith\n79 Elgin\n84 New Leipzig\n91 Bentley\n97 Watrous\n104 Mott*\n116 Regent\n126 Havelock\n134 New England*'
one('milw_t061.csv', 61, 'McLaughlin - New England', 'February 22, 1948', 'milw_t061.png', S61, lambda i: ('S. Dak.', 'SD') if i == 0 else ('N. Dak.', 'ND'), 'M',
 [('No305', '305', 'down', 'ex Sun', 'p', 'passenger', full('1.00,f1.20,1.40,f2.05,2.22,2.42,2.57,3.20,3.35,3.59,4.15,4.32,f4.45,5.05,5.30,6.00,6.20'), ''),
  ('No306', '306', 'up', 'ex Sun', 'a', 'passenger', lambda ST: rev(ST, '7.00,7.20,7.45,8.15,f8.30,8.44,8.59,f9.11,9.35,9.50,10.15,f10.30,10.50,f11.05,11.30,f11.50,12.10'), '')],
 ['Nos. 305 / 306 (dagger): no mixed sign printed, entered as passenger (probably mixed: to check).'])
S62 = '0 Roscoe*\n11 Hosmer\n18 Hillsview\n26 Eureka\n37 Greenway\n38 Madra\n45 Zeeland\n54 Hague\n65 Strasburg\n75 Linton*'
one('milw_t062.csv', 62, 'Roscoe - Linton', 'February 22, 1948', 'milw_t062.png', S62, lambda i: ('S. Dak.', 'SD') if i <= 5 else ('N. Dak.', 'ND'), 'C',
 [('No805', '805', 'down', 'ex Sun', 'a', 'mixed', full('9.00,9.40,10.10,11.10,11.35,11.50,12.10,12.50,1.30,2.00'), ''),
  ('No806', '806', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '8.00,8.35,9.20,10.00,10.20,10.30,11.50,12.20,12.50,1.15'), '')],
 ['Mixed (filled square), dagger. "See Table 2 for connections at Roscoe."'])
