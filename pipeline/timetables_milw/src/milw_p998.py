import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
def full(s, start=0): return {start + k: v for k, v in enumerate(s.split(',')) if v != '-'}
def rev(ST, s): L = s.split(','); n = len(ST); return {n - 1 - k: v for k, v in enumerate(L) if v != '-'}
def H(t, title, img, d, extra=[]): return [f'Milwaukee Road, Table {t}, {title} (Official Guide, May 1948, page 998; table dated {d}; Brendan\'s image, 30 Nov 2026; scan in the private',
  f'repo, scans/og1948_milw/{img}). CENTRAL TIME. NOT BUILT YET. Signs (legend, page 998): * daily; dagger daily except Sunday; pilcrow daily except Monday; section sign Sunday',
  'only; a Monday, Wednesday and Friday; e Monday, Wednesday and Saturday only; n Tuesday only; diamond mixed train; triangle motor; f stops on signal.'] + extra
def one(fn, t, title, img, spec, stf, trains, extra=[], d='February 22, 1948'):
    ST = stations(spec, stf, lambda i: 'C'); S = f'Official Guide, May 1948, Table {t}, {d}'
    T = [train(ST, c, n, dirn, days, h, '', cells(ST) if callable(cells) else cells, S, kind=k, links=l) for c, n, dirn, days, h, k, cells, l in trains]
    write(fn, H(t, title, img, d, extra), ST, T)
WI = lambda i: ('Wis.', 'WI')
one('milw_t091.csv', 91, 'Granville - North Lake', 'milw_t091.png', '100 Granville\n104 Menomonee Falls\n108 Lannon\n111 Sussex\n112 West Sussex\n117 Merton\n120 North Lake', WI,
 [('No333', '333', 'down', 'MWF', 'a', 'mixed', full('7.00,7.30,7.45,8.30,8.45,9.30,9.45'), ''),
  ('No332', '332', 'up', 'MWF', 'a', 'mixed', lambda ST: rev(ST, '10.00,10.15,10.40,10.55,11.15,11.35,11.50'), '')],
 ['Mixed (diamond). Miles printed from Granville (0 - 20): entered as 100 + that (Granville is mile 100 of Table 85). No. 333 a (Monday, Wednesday and Friday); No. 332\'s sign',
  'at North Lake 10.00 looks like a section sign: entered a like No. 333 (TO CHECK).'], d='March 28, 1948')
one('milw_t092.csv', 92, 'Madison - Portage', 'milw_t092.png', '0 Madison*\n1 Franklin Street\n5 Darwin\n12 Windsor\n13 DeForest\n16 Morrisonville\n20 Arlington\n25 Poynette\n37 Portage*', WI,
 [('No711', '711', 'down', 'daily', 'p', 'motor', full('10.30,10.35,f10.45,10.54,10.58,11.03,11.12,11.20,11.45'), ''),
  ('No701', '701', 'down', 'daily', 'p', 'motor', full('2.00,2.07,f2.17,2.28,2.32,2.36,2.45,2.52,3.15'), ''),
  ('No718', '718', 'up', 'daily', 'a', 'motor', lambda ST: rev(ST, '6.40,7.03,7.13,7.20,7.26,7.29,f7.41,7.55,8.05'), ''),
  ('No700', '700', 'up', 'daily', 'p', 'motor', lambda ST: rev(ST, '4.45,5.06,5.15,5.22,5.26,-,f5.45,5.57,6.05'), '')],
 ['Motor (triangle), daily. Miles from Madison (Madison station, then Franklin Street, as in Table 17 read the other way).'])
one('milw_t093.csv', 93, 'Wabasha - Chippewa Falls', 'milw_t093.png', '0 Wabasha*\n4 Trevino\n19 Durand*\n25 Red Cedar\n30 Meridean\n37 Caryville\n43 Porter\'s Mills\n48 Eau Claire*\n60 Chippewa Falls*',
 lambda i: ('Minn.', 'MN') if i == 0 else ('Wis.', 'WI'),
 [('No561', '561', 'down', 'ex Sun', 'a', 'mixed', full('2.00,f2.15,3.05,3.20,3.45,4.05,f4.25,5.00'), ''),
  ('No555', '555', 'down', 'ex Sun', 'a', 'mixed', full('11.45,12.05', 2), 'connection to 557 at Red Cedar (Table 95)'),
  ('No506', '506', 'up', 'ex Sun', 'a', 'mixed', {3:'9.30', 2:'9.50'}, 'connection from 508 at Red Cedar (Table 95)'),
  ('No550', '550', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '-,5.00,f5.13,5.29,5.46,6.00,6.35,f7.15,8.00'), '')],
 ['Mixed (diamond), dagger. No trains print a Chippewa Falls time: No. 561 ends and No. 550 starts at Eau Claire.'])
one('milw_t094.csv', 94, 'Sparta - Viroqua', 'milw_t094.png', '0 Sparta*\n6 Leon\n12 Melvina\n19 Cashton\n22 Newry\n27 Westby\n35 Viroqua*', WI,
 [('No655', '655', 'down', 'ex Sun', 'a', 'mixed', full('9.00,f9.08,9.25,9.55,f10.05,10.35,11.15'), ''),
  ('No658', '658', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.45,2.00,f2.15,2.30,2.45,f3.00,3.15'), '')],
 ['Mixed (diamond), dagger. Entered as milw_t094 (Sparta - Westby - Viroqua) and milw_t094c (Sparta - Westby Junction - Coon Valley - Chaseburg).'])
one('milw_t094c.csv', 94, 'Sparta - Westby Junction - Chaseburg', 'milw_t094.png', '0 Sparta*\n27 Westby Junction\n37 Coon Valley\n43 Chaseburg', WI,
 [('No955', '955', 'down', 'MWF', 'a', 'mixed', full('10.00,11.20,11.50,12.10'), ''),
  ('No958', '958', 'up', 'MWF', 'p', 'mixed', lambda ST: rev(ST, '12.50,1.15,1.45,2.50'), '')],
 ['Mixed (diamond), a (Monday, Wednesday and Friday). Nos. 955 / 958 run through Sparta - Westby Junction without stopping (Leon - Newry "--"); the Chaseburg branch miles are printed',
  'from Westby Junction (0 - 16). Westby Junction\'s mileage from Sparta is not printed: entered 27 (as Westby), a guess.'])
one('milw_t095.csv', 95, 'Red Cedar - Menomonie', 'milw_t095.png', '0 Red Cedar\n3 Dunnville\n8 Downsville\n17 Menomonie*', WI,
 [('No557', '557', 'down', 'ex Sun', 'p', 'mixed', full('12.05,f12.20,12.40,1.15'), 'connection from 555 at Red Cedar (Table 93)'),
  ('No508', '508', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '8.35,9.00,f9.15,9.30'), 'connection to 506 at Red Cedar (Table 93)')])
one('milw_t098.csv', 98, 'Brodhead - New Glarus', 'milw_t098.png', '0 Brodhead*\n7 Albany\n16 Monticello\n23 New Glarus', WI,
 [('No591', '591', 'down', 'ex Sun', 'a', 'mixed', full('8.30,9.10,9.55,10.20'), ''), ('No506', '506', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '1.00,1.25,1.55,2.15'), '')])
one('milw_t100.csv', 100, 'Calamine - Platteville', 'milw_t100.png', '0 Calamine\n10 Belmont\n17 Platteville*', WI,
 [('No721', '721', 'down', 'ex Sun', 'p', 'mixed', full('2.45,3.10,3.40'), ''), ('No767', '767', 'down', 'Tue', 'a', 'mixed', full('11.55,12.20', 1), ''),
  ('No766', '766', 'up', 'Tue', 'a', 'mixed', {2:'10.30', 1:'10.55'}, ''), ('No706', '706', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '12.50,1.15,1.45'), '')],
 ['Mixed (diamond). Nos. 767 / 766 n (Tuesday only), Belmont - Platteville.'])
one('milw_t102.csv', 102, 'Gratiot - Shullsburg', 'milw_t102.png', '0 Gratiot\n6 Dunbarton\n11 Shullsburg', WI,
 [('No665', '665', 'down', 'MWF', 'a', 'mixed', full('8.30,8.56,9.17'), ''), ('No666', '666', 'up', 'MWF', 'a', 'mixed', lambda ST: rev(ST, '9.30,9.51,10.16'), '')])
one('milw_t104.csv', 104, 'Babcock - Pittsville', 'milw_t104.png', '0 Babcock\n5 Dexterville\n10 Pittsville', WI,
 [('No491', '491', 'down', 'MWS', 'p', 'mixed', full('12.55,1.10,1.25'), ''), ('No492', '492', 'up', 'MWS', 'p', 'mixed', lambda ST: rev(ST, '1.35,1.50,2.05'), '')],
 ['Mixed, e (Monday, Wednesday and Saturday only). "See Table 21 for connections at Babcock."'])
one('milw_t105.csv', 105, 'Coleman - Crivitz - Menominee', 'milw_t105.png', '0 Crivitz*\n6 Loomis\n12 Porterfield\n20 Marinette*\n22 Menominee*', lambda i: ('Mich.', 'MI') if i == 4 else ('Wis.', 'WI'),
 [('No469', '469', 'down', 'daily', 'a', 'mixed', full('11.35,11.59,12.20,12.50,1.05'), ''),
  ('No464', '464', 'up', 'Sun', 'a', 'mixed', {4:'1.00', 0:'2.30'}, ''),
  ('No474', '474', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '5.45,6.00,f6.35,f7.00,7.15'), '')],
 ['Mixed. Miles from Crivitz. The Coleman and Pound rows and the left-hand columns are cut off in the image (Table 20: Coleman, Pound, Crivitz on the Channing line): not entered.',
  'No. 464 Menominee section sign 1.00 a.m. - Crivitz 2.30 a.m. (Sundays), no intermediate times.'])
one('milw_t107.csv', 107, 'Hilbert - Appleton', 'milw_t107.png', '0 Hilbert*\n4 St. John\n6 Sherwood\n16 Menasha*\n20 Appleton*', WI,
 [('No269', '269', 'down', 'ex Sun', 'a', 'mixed', full('5.45,f6.00,f6.10,7.00,7.30'), ''), ('No274', '274', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '5.00,5.40,f6.07,-,6.30'), '')],
 ['Mixed. Hilbert - Menasha is the line the Soo Line uses by trackage rights (Soo Table 16).'])
one('milw_t109.csv', 109, 'Lone Rock - Richland Center', 'milw_t109.png', '0 Lone Rock*\n6 Gotham\n10 Twin Bluffs\n16 Richland Center*', WI,
 [('No333', '333', 'down', 'ex Sun', 'p', 'mixed', full('12.03,f12.18,12.28,12.48'), ''), ('No395', '395', 'down', 'ex Sun', 'p', 'mixed', full('3.15,f3.30,3.40,3.55'), ''),
  ('No396', '396', 'up', 'ex Sun', 'a', 'mixed', lambda ST: rev(ST, '9.10,9.25,f9.35,9.50'), ''), ('No318', '318', 'up', 'ex Sun', 'p', 'mixed', lambda ST: rev(ST, '2.00,2.15,f2.30,2.45'), '')],
 ['Mixed (diamond). No. 333\'s day sign at Lone Rock 12.03 is unclear (dagger or double dagger): entered dagger. The five "Bus." columns are buses (Lone Rock *11.15 p.m., *3.55 p.m.,',
  'dagger 7.40 a.m.; Richland Center dagger 7.00 a.m., *3.00 p.m., *10.20 p.m.): not entered.'])
