import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
def full(s, start=0): return {start + k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(ST, s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
def H(t, title, d, img, extra=[]): return [f'Milwaukee Road, Table {t}, {title} (Official Guide, May 1948, page 994; table dated {d}; Brendan\'s image, 30 Nov 2026; scan in the private repo,',
  f'scans/og1948_milw/{img}). CENTRAL TIME. NOT BUILT YET. Signs (legend, page 994): * daily; dagger daily except Sunday; section sign Sunday only; z Tuesday, Thursday and Saturday;',
  'bullet Monday, Wednesday and Friday; natural sign mixed train; small square motor train; f stops on signal; a, c stop for Savanna / Manilla passengers (Table 46).'] + extra
def ST_(spec, st): return stations(spec, lambda i: st, lambda i: 'C')
IA, MN = ('Iowa', 'IA'), ('Minn.', 'MN')
def one(fn, t, title, d, img, spec, st, trains, extra=[]):
    ST = ST_(spec, st); S = f'Official Guide, May 1948, Table {t}, {d}'
    T = [train(ST, 'No' + n, n, dirn, days, h, '', cells(ST) if callable(cells) else cells, S, kind=k, links=l) for n, dirn, days, h, k, cells, l in trains]
    write(fn, H(t, title, d, img, extra), ST, T)
one('milw_t037.csv', 37, 'Calmar - Decorah', 'February 22, 1948', 'milw_t037.png', '0 Calmar*\n3 Conover\n12 Decorah*', IA,
 [('205', 'down', 'ex Sun', 'p', 'mixed', full('4.00,4.10,4.45'), ''), ('222', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '6.00,6.29,6.35'), '')])
S38 = '''0 Des Moines*
7 Clive
10 Campbell
15 Waukee
19 Ortonville
22 Adel
28 Kennedy
32 Redfield
37 Linden
42 Panora
47 Yale
54 Herndon
59 Cooper
62 Winkelmans
66 Jefferson*
72 Farlin
76 Churdan
81 Adaza
87 Lohrville
91 Rands
97 Rockwell City*
103 Jolley
108 Knoke
114 Fonda
120 Varina
124 Albert City
134 Marathon
141 Webb
145 Gillett Grove
156 Spencer*
161 Fostoria
167 Milford
173 Arnold's Park
175 Okoboji
178 Spirit Lake*'''
one('milw_t038.csv', 38, 'Des Moines - Spencer - Spirit Lake', 'February 22, 1948', 'milw_t038.png', S38, IA,
 [('33', 'down', 'ex Sun', 'a', 'motor', full('7.40,f7.53,-,f8.10,-,8.24,-,8.41,8.54,9.03,9.13,9.25,9.34,-,9.52,f10.04,10.16,f10.22,10.32,-,ar 10.55 / lv 10.55,11.07,11.17,11.27,11.39,11.49,12.10,12.20,f12.31,ar 12.54 / lv 1.00,f1.12,1.22,1.32,f1.35,1.45'), ''),
  ('36', 'up', 'ex Sun', 'a', 'motor', lambda ST: rev(ST, '6.20,6.25,6.28,6.34,f6.44,ar 6.53 / lv 7.02,f7.23,f7.32,7.43,7.54,f8.08,8.19,f8.26,f8.36,ar 8.56 / lv 8.56,-,f9.13,f9.21,9.27,f9.42,9.55,-,f10.06,10.18,f10.25,10.38,f10.48,f10.58,-,11.13,-,f11.30,-,-,12.05'), '')],
 ['Motor trains (small square), dagger. "Trains 33 and 36 carry Air-Conditioned Lounge Coach." Rockwell City and Spencer print arr. / lve. rows: one row.'])
one('milw_t040.csv', 40, 'Albert Lea - St. Clair', 'February 22, 1948', 'milw_t040.png', '0 Albert Lea*\n13 Freeborn\n21 Matawan\n27 Waldorf\n34 Pemberton\n40 St. Clair', MN,
 [('461', 'down', 'Sun', 'a', 'mixed', full('10.00,10.45,-,11.35,12.10,12.30'), ''), ('460', 'up', 'Sun', 'p', 'mixed', lambda ST: rev(ST, '12.50,1.15,1.40,2.05,2.35,3.20'), '')],
 ['Mixed (natural sign). The day sign by Albert Lea 10.00 a.m. and St. Clair 12.50 p.m. reads as a section sign (Sunday only): entered Sunday as printed, TO CHECK. No. 461 Matawan: no',
  'time legible (between Freeborn 10.45 and Waldorf 11.35): not entered.'])
one('milw_t042.csv', 42, 'Farmington - Cologne', 'February 22, 1948', 'milw_t042.png', '0 Farmington*\n5 Lakeville\n16 Prior Lake\n24 Shakopee\n26 Chaska\n30 Carver\n38 Cologne', MN,
 [('205', 'down', 'ex Sun', 'a', 'mixed', full('10.10,10.25,10.50,11.35,12.05,-,12.30'), ''), ('206', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.30,f1.48,2.05,2.25,2.50,3.30,3.45'), '')],
 ['Mixed (Mix.), dagger. No. 205 Carver prints f11.55 (after Chaska 12.05): looks like a misprint or a misreading; not entered.'])
one('milw_t044.csv', 44, 'Hastings - Stillwater', 'February 22, 1948', 'milw_t044.png', '0 Hastings*\n8 Elevator Bay\n15 Afton\n18 Lakeland\n20 Lakeland Junction\n23 Bayport\n26 Stillwater*', MN,
 [('301', 'down', 'ex Sun', 'a', 'mixed', full('8.15,-,9.10,9.24,9.43,9.53,10.10'), ''), ('302', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '11.30,11.45,11.55,12.01,12.15,-,1.00'), '')])
one('milw_t045.csv', 45, 'Red Wing - Cannon Falls', 'February 22, 1948', 'milw_t045.png', '0 Red Wing*\n12 Welch\n21 Cannon Falls*', MN,
 [('315', 'down', 'ex Sun', 'p', 'mixed', full('7.00,8.00,8.45'), ''), ('356', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '10.30,11.00,11.45'), '')],
 ['No. 356 column headed P M at top and foot: Cannon Falls 10.30 - Red Wing 11.45 p.m., after No. 315 arrives 8.45 p.m.'])
S46 = '0 Des Moines*\n7 Clive\n14 Grimes\n17 Ingersoll\n19 Granger\n28 South Woodward\n34 Madrid*'
one('milw_t046.csv', 46, 'Des Moines - Madrid', 'February 22, 1948', 'milw_t046.png', S46, IA,
 [('209', 'down', 'daily', 'p', 'passenger', full('10.50,-,f11.12,-,f11.19,f11.38,11.50'), 'connection to 107 (The Arrow) at Madrid (Table 6)'),
  ('203', 'down', 'daily', 'p', 'motor', full('5.25,-,c5.46,-,c5.54,f6.08,6.20'), 'connection to 103 at Madrid (Table 6)'),
  ('201', 'down', 'daily', 'p', 'motor', full('2.05,-,a2.26,-,a2.35,f2.46,2.56'), 'connection to 102 at Madrid (Table 6)'),
  ('208', 'up', 'daily', 'a', 'passenger', lambda ST: rev(ST, '3.30,f3.39,3.54,-,4.06,-,4.35'), 'connection from 108 at Madrid (Table 6)'),
  ('200', 'up', 'daily', 'p', 'motor', lambda ST: rev(ST, '3.19,f3.27,c3.39,-,c3.48,-,4.10'), 'connection from 103 at Madrid (Table 6)'),
  ('202', 'up', 'daily', 'p', 'motor', lambda ST: rev(ST, '6.38,f6.47,a7.03,-,a7.11,-,7.35'), 'connection from 102 / 107 at Madrid (Table 6)')],
 ['Nos. 203, 201, 200, 202 motor (small square); Nos. 209, 208 no kind printed. All daily (*).'])
S47 = '0 Caledonia*\n10 Spring Grove\n15 Newhouse\n19 Mabel\n24 Prosper\n28 Canton\n33 Harmony\n37 Hutton\n44 Preston*\n50 Isinours'
one('milw_t047.csv', 47, 'Caledonia - Preston - Isinours', 'February 22, 1948', 'milw_t047.png', S47, MN,
 [('433', 'down', 'ex Sun', 'p', 'mixed', full('4.00,4.30,f4.45,5.10,5.30,5.45,6.10,f6.22,7.00'), ''),
  ('471', 'down', 'ex Sun', 'p', 'mixed', full('12.01,12.30,f12.45,1.15,1.30,1.45,2.40,f2.52,3.30'), ''),
  ('422', 'down', 'ex Sun', 'p', 'mixed', full('7.30,8.00', 8), ''), ('420', 'down', 'ex Sun', 'p', 'mixed', full('4.00,4.30', 8), ''),
  ('404', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '-,8.30,f8.45,9.00,9.20,9.35,10.05,f10.14,10.50,11.30'), ''),
  ('472', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '-,12.30,f12.50,1.15,1.45,1.55,2.15,f2.30,2.55,3.30'), ''),
  ('403', 'up', 'ex Sun', 'p', 'mixed', {9:'4.35', 8:'5.00'}, ''), ('405', 'up', 'ex Sun', 'p', 'mixed', {9:'8.30', 8:'9.00'}, '')],
 ['All mixed (natural sign / Mix.), dagger. Preston prints arr. / lve. rows; the Preston - Isinours trips (Nos. 422, 420, 403, 405) are separate trains.'])
one('milw_t048.csv', 48, 'Rockwell City - Storm Lake', 'February 22, 1948', 'milw_t048.png', '0 Rockwell City*\n6 Lavinia\n12 Lytton\n19 Sac City*\n27 Nemaha\n33 Juniata\n38 Storm Lake*', IA,
 [('263', 'down', 'ex Sun', 'a', 'mixed', full('8.00,8.20,8.50,9.30,10.00,10.15,10.50'), ''), ('260', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.00,1.15,1.35,2.30,2.50,3.10,3.30'), '')],
 ['Mixed Nos. 263 / 260 (dagger). The "Bus." and Psi columns are buses (Psi: bus service between Rockwell City and Storm Lake; y stops at intersecting highway 3/4 mile south',
  'of Lavinia), meeting Nos. 33 / 36 at Rockwell City: not entered.'])
S49 = '40 Farmington*\n51 Elko\n54 Webster\n59 Lonsdale\n68 Montgomery\n76 Le Center\n83 Cleveland\n91 Kasota\n96 Benning\n100 Mankato*\n107 Rapidan\n113 Good Thunder\n121 Mapleton\n130 Minnesota Lake\n138 Wells*'
one('milw_t049.csv', 49, 'Farmington - Mankato - Wells', 'February 22, 1948', 'milw_t049.png', S49, MN,
 [('40', 'down', 'ex Sun', 'a', 'motor', full('10.10,10.31,10.36,10.46,11.00,11.21,11.33,11.46,-,ar 12.05 / lv 12.10,12.27,12.38,12.54,1.09,1.30'), 'from Minneapolis as 118 (lv. 8.20, St. Paul 9.00 a.m., Table 14; column 118-40)'),
  ('41', 'up', 'ex Sun', 'p', 'motor', lambda ST: rev(ST, '2.00,2.16,2.31,2.46,2.58,ar 3.15 / lv 3.20,-,3.40,3.53,4.14,4.30,4.46,4.57,5.03,5.20'), 'on to Minneapolis as 121 (St. Paul 7.00, Minneapolis 7.50 p.m., Table 14; column 41-121)')],
 ['Miles from Minneapolis. Motor between Farmington and Wells (filled square), dagger. The Minneapolis / St. Paul rows are Table 14 trains: not entered.'])
one('milw_t050.csv', 50, 'Glencoe - Hutchinson', 'February 22, 1948', 'milw_t050_051.png', '0 Glencoe*\n7 Biscay\n14 Hutchinson*', MN,
 [('315', 'down', 'ex Sun', 'a', 'mixed', full('10.45,11.05,11.25'), ''), ('392', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '12.30,12.46,1.10'), '')])
one('milw_t051.csv', 51, 'Marquette - Beulah - Elkader', 'February 22, 1948', 'milw_t050_051.png', '0 Marquette*\n5 Giard\n9 Beulah\n10 Froelich\n15 Farmersburg\n18 St. Olaf\n28 Elkader*', IA,
 [('203', 'down', 'ex Sun', 'a', 'mixed', full('8.05,-,ar 8.40 / lv 10.15,10.20,10.40,11.00,11.35'), ''), ('316', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '12.30,1.05,1.20,1.37,1.47,f1.59,2.15'), '')],
 ['Mixed columns 203-305 and 316-214 (dagger), entered as Nos. 203 and 316 (no change point printed). Beulah double dagger 10.15: "Arrives 8.40 a.m." (legend).'])
one('milw_t052.csv', 52, 'Marquette - Waukon Junction - Waukon', 'March 28, 1948', 'milw_t052_053.png', '0 Marquette*\n8 Waukon Junction\n17 Waterville\n22 Rossville\n31 Waukon*', IA,
 [('303', 'down', 'ex Sun', 'a', 'mixed', full('6.15,6.35,7.20,f7.37,8.15'), ''), ('368', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '11.55,f12.21,12.36,1.05,1.25'), '')],
 ['Waukon Junction is on Table 15 (miles 247 from Chicago). Table 52a Kirkland - De Kalb: freight service only.'])
S53 = '0 Zumbro Falls\n10 Mazeppa\n18 Zumbrota*\n23 Barr\n25 Wanamingo\n31 Bombay\n36 Kenyon*\n39 Epsom\n44 Ruskin\n53 Faribault*'
one('milw_t053.csv', 53, 'Zumbro Falls - Faribault', 'February 22, 1948', 'milw_t052_053.png', S53, MN,
 [('641', 'down', 'TTS', 'a', 'mixed', full('8.30,9.05,9.40,f9.51,10.05,10.20,10.35,f10.44,f10.57,11.30'), ''),
  ('602', 'up', 'MWF', 'a', 'mixed', lambda ST: rev(ST, '11.15,f11.40,f11.55,12.15,12.35,1.10,f1.20,1.45,2.30,3.20'), '')],
 ['Mixed. No. 641 z (Tuesday, Thursday and Saturday); No. 602 bullet (Monday, Wednesday and Friday).'])
