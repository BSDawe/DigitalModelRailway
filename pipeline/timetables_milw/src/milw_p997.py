import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
def full(s, start=0): return {start + k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(ST, s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
def H(t, title, img, extra=[]): return [f'Milwaukee Road, Table {t}, {title} (Official Guide, May 1948, page 997; table dated March 28, 1948; Brendan\'s image, 30 Nov 2026; scan in the',
  f'private repo, scans/og1948_milw/{img}). CENTRAL TIME. Miles from Chicago. NOT BUILT YET. Signs (legend, page 997): * daily; dagger daily except Sunday; double dagger daily',
  'except Saturday; section sign Sunday only; c Tuesday, Thursday and Saturday; natural sign Monday, Wednesday and Friday; sharp sign mixed train; bullet "Arrives 8.40 a.m."; f.'] + extra
def one(fn, t, title, img, spec, trains, extra=[]):
    ST = stations(spec, lambda i: ('Wis.', 'WI'), lambda i: 'C'); S = f'Official Guide, May 1948, Table {t}, March 28, 1948'
    T = [train(ST, c, n, dirn, days, h, '', cells(ST) if callable(cells) else cells, S, kind=k, links=l) for c, n, dirn, days, h, k, cells, l in trains]
    write(fn, H(t, title, img, extra), ST, T)
S85 = '''85 Milwaukee*
90 North Avenue
93 North Milwaukee
100 Granville
105 Germantown
110 Richfield
112 Rugby Junction
117 Slinger
122 Hartford
126 Rubicon
131 Woodland
132 Iron Ridge
139 Horicon*
144 Burnett
149 Atwater
154 Waupun
161 Brandon
169 Ripon*
175 Rush Lake
182 Berlin*'''
one('milw_t085.csv', 85, 'Chicago - Milwaukee - Ripon - Berlin - Oshkosh', 'milw_t085.png', S85,
 [('No35', '35', 'down', 'ex Sun', 'p', 'passenger', full('5.35,-,-,5.58,f6.08,-,-,6.30,6.41,-,f7.01,7.08,7.25,f7.33,-,7.55,8.07,8.26,-,8.55'), 'from Chicago as 23 (dagger 3.45 p.m., Table 24; column 23-35)'),
  ('No37', '37', 'down', 'Sun', 'p', 'passenger', full('5.20,-,-,-,-,-,-,6.09,6.17,-,-,-,6.43,-,-,7.06,7.16,7.27,-,7.50'), 'from Chicago as 23 (3.45 p.m., Table 24; column 23-37)'),
  ('No31', '31', 'down', 'ex Sun', 'a', 'passenger', full('6.55,-,-,7.18,7.28,7.35,f7.39,7.45,7.52,8.08,8.20,8.31,8.52,8.58,f9.05,9.18,9.30,9.50,10.05,10.20'), 'from Chicago as 55 (1.30 a.m., Table 1; column 55-31)'),
  ('No737', '737', 'down', 'MWF', 'a', 'mixed', full('10.00,10.25,10.45', 17), ''),
  ('No733', '733', 'down', 'TTS', 'a', 'mixed', full('11.40,12.01', 18), 'same 834 at Rush Lake (from Winneconne, Table 89)'),
  ('No30', '30', 'up', 'ex Sun', 'a', 'passenger', lambda ST: rev(ST, '6.40,-,7.08,7.22,7.35,-,-,8.00,8.15,8.20,-,8.35,8.43,-,-,f9.04,f9.14,-,-,9.45'), 'on to Chicago as 10 (Milwaukee 10.10, Chicago 11.30 a.m., Table 24; column 30-10)'),
  ('No36', '36', 'up', 'ex Sun', 'p', 'passenger', lambda ST: rev(ST, '4.05,4.15,4.42,4.53,5.10,f5.18,5.26,5.34,5.58,6.01,f6.08,6.18,6.30,-,f6.45,6.54,7.04,-,-,7.35'), 'joins 14 at Milwaukee (Chicago 9.40 p.m., Table 1; column 36-14)'),
  ('No8', '8', 'up', 'Sun', 'p', 'passenger', lambda ST: rev(ST, '7.50,-,8.11,8.22,8.32,-,-,8.56,9.07,-,-,9.23,9.31,-,-,-,-,-,-,10.20'), 'on to Chicago (Milwaukee 10.30, Chicago 11.50 p.m., Table 24)'),
  ('No738', '738', 'up', 'ex Sun', 'p', 'mixed', {19:'1.15', 18:'1.35', 17:'2.10'}, 'same 834 Rush Lake - Ripon (Table 89)')],
 ['The table ends at Berlin (no Oshkosh rows in the image). The Chicago row (Nos. 23 3.45 p.m., 55 1.30 a.m.; up Nos. 10 11.30 a.m., 14 9.40 p.m., 8 11.50 p.m.) is Tables 1 / 24.',
  'Mixed No. 733 (c) Ripon 8.15 - Rush Lake (bullet: arrives 8.40 a.m.) is Table 89\'s No. 835 to Winneconne; it leaves Rush Lake again 11.40 for Berlin 12.01 p.m.: entered from Rush',
  'Lake only. Mixed No. 738 (dagger) Berlin 1.15 - Rush Lake 1.35 - Ripon 2.10 p.m. is also Table 89\'s No. 834 (Rush Lake 1.35 - Ripon 2.10).'])
S88 = '139 Horicon*\n142 Minnesota Junction\n144 Rolling Prairie\n148 Beaver Dam Junction\n155 Fox Lake\n159 Randolph\n165 Cambria\n174 Pardeeville\n183 Portage*'
one('milw_t088.csv', 88, 'Horicon - Portage', 'milw_t088_089.png', S88,
 [('No531', '531', 'down', 'ex Sun', 'a', 'mixed', full('8.55,9.01,9.05,9.15,10.00,10.30,10.50,11.15,11.45'), 'connection from 31 at Horicon'),
  ('No536', '536', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.30,2.00,2.30,3.00,3.40,4.40,4.50,5.00,5.15'), 'connection to 36 at Horicon')],
 ['Mixed (sharp sign). The Chicago / Milwaukee rows (dagger 1.30 / 6.55 a.m.; arr. 7.35 / 9.40 p.m.) are Nos. 55-31 and 36-14 (Table 85). Columns A and B are buses Beaver Dam (Hotel',
  'Rogers) - Beaver Dam Junction - Portage: not entered.'])
one('milw_t089.csv', 89, 'Ripon - Winneconne', 'milw_t088_089.png', '169 Ripon*\n175 Rush Lake\n180 Waukau\n184 Omro\n190 Winneconne',
 [('No835', '835', 'down', 'TTS', 'a', 'mixed', full('8.15,ar 8.40 / lv 8.45,9.00,9.25,9.50'), ''),
  ('No834', '834', 'up', 'TTS', 'a', 'mixed', lambda ST: rev(ST, '10.30,10.45,11.05,11.30'), 'at Rush Lake to 733 (Berlin) and 738 (Ripon), Table 85')],
 ['Mixed (sharp sign), c. Miles printed from Rush Lake (0 - 15): entered as 175 + that. No. 834 Rush Lake prints arr. 11.30 a.m., lve. 1.35 p.m. for Ripon (2.10): the Rush Lake - Ripon',
  'part is No. 738 (Table 85).'])
one('milw_t090.csv', 90, 'Brandon - Markesan', 'milw_t090.png', '161 Brandon\n166 Fairwater\n173 Markesan',
 [('No633', '633', 'down', 'MWF', 'a', 'mixed', full('9.50,10.05,10.30'), ''), ('No636', '636', 'up', 'MWF', 'a', 'mixed', lambda ST: rev(ST, '11.30,11.55,12.15'), '')],
 ['Mixed, natural sign (Monday, Wednesday and Friday). Miles from Brandon (0 - 12): entered as 161 + that. Table 87 Iron Ridge - Fond du Lac: buses only, not entered.'])
