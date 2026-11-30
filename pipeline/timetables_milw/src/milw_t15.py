import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''138 Savanna*
141 Sabula
153 Green Island*
162 Bellevue
185 Dubuque*
187 Dubuque Shops
197 Specht's Ferry
205 Waupeton
209 North Buena Vista
213 Turkey River
220 Guttenberg
229 Clayton
238 McGregor*
240 Marquette*
247 Waukon Junction
251 Harpers Ferry
266 Lansing
278 New Albin
285 Reno
292 Brownsville
301 La Crescent
305 La Crosse*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i == 0 else ('Minn.', 'MN') if 18 <= i <= 20 else ('Wis.', 'WI') if i == 21 else ('Iowa', 'IA'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 15, March 28, 1948'
def full(s): return {k: v for k, v in enumerate(s.split(',')) if v != '-'}
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
T = [
 train(ST, 'No35', '35', 'down', 'daily', 'p', '', full('4.20,4.40,5.00,5.15,ar 6.00 / lv 6.20,ar 6.25 / lv 6.27,-,7.03,7.11,7.20,7.35,7.55,8.09,8.17'), SRC, kind='motor', links='same 37 at Marquette (ex Sun; column 35-37)'),
 train(ST, 'No37', '37', 'down', 'ex Sun', 'p', '', seq(13, '8.25,-,8.47,9.15,9.38,9.55,f10.08,10.29,10.44'), SRC, kind='motor', links='same 35 at Marquette'),
 train(ST, 'No23', '23', 'down', 'daily', 'p', '', {2:'6.15',3:'f6.29',4:'7.08'}, SRC, links='connection from 102 (The Midwest Hiawatha) at Green Island (arr. 6.12 p.m., Table 6; column 102-23)'),
 train(ST, 'No21', '21', 'down', 'daily', 'p', '', {2:'3.37',3:'f3.53',4:'4.30'}, SRC, links='section of 103 (The Midwest Hiawatha, Chicago *12.50, Savanna 3.18 p.m., Table 6) at Green Island (column 103-21)'),
 train(ST, 'No22', '22', 'up', 'daily', 'p', '', {4:'2.10',3:'f2.47',2:'3.05'}, SRC, links='joins 103 (The Midwest Hiawatha, lv. Green Island *3.36 p.m., Table 6) at Green Island (column 22-103)'),
 train(ST, 'No24', '24', 'up', 'daily', 'p', '', {4:'5.05',3:'f5.42',2:'6.12'}, SRC, links='joins 102 (The Midwest Hiawatha, Green Island 6.12, Savanna 6.32, Chicago 9.10 p.m., Table 6) at Green Island (column 24-102)'),
 train(ST, 'No38', '38', 'up', 'ex Sun', 'p', '', seq(4, '6.55,ar 6.50 / lv 6.51,-,6.17,-,-,5.50,5.28,5.14,ar 4.59 / lv 5.07,f4.45,4.39,4.15,3.36,3.22,f3.10,2.53,2.45'), SRC, kind='motor', links='same 38x at Dubuque (daily)'),
 train(ST, 'No38x', '38', 'up', 'daily', 'p', '', {4:'7.10',3:'8.00',2:'f8.20',1:'f8.36',0:'8.45'}, SRC, kind='motor', links='same 38 at Dubuque'),
 train(ST, 'No36', '36', 'up', 'Sun', 'p', '', seq(4, '4.40,ar 4.30 / lv 4.35,4.08,3.54,3.46,f3.38,3.28,f3.10,2.55,2.50'), SRC, kind='motor', links='connection to 24 at Dubuque (lv. 5.05 p.m.; column 36-24-102)'),
]
head = ['Milwaukee Road, Table 15, Chicago - Savanna - Dubuque - La Crosse - St. Paul - Minneapolis (Official Guide, May 1948, page 989; table dated March 28, 1948; Brendan\'s',
 "image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t015.png). CENTRAL TIME. Miles from Chicago (via Savanna). NOT BUILT YET.",
 'Savanna - Dubuque - La Crosse only. Not entered: Chicago - Savanna (No. 103 *12.50 - 3.10 p.m.; No. 102 6.39 - 9.10 p.m.: Table 6); the Sioux Falls / Sioux City / Omaha /',
 'Des Moines - Green Island through times (Tables 4-6); La Crosse - St. Paul - Minneapolis "Via L.C.-Riv. Div." (lve. La Crosse dagger 3.37 p.m. - St. Paul 6.05, Minneapolis',
 'dagger 6.45 p.m.; Minneapolis dagger 10.00 a.m. - St. Paul 10.40 - La Crosse 1.43 p.m.: the main-line Nos. 5 and 14, Table 1).',
 'Nos. 35-37, 38 and 36 are motor trains (crescent sign). Days: No. 35 Savanna *4.20 - Marquette *8.17 p.m. daily, No. 37 Marquette dagger 8.25 - La Crosse dagger 10.44 p.m.;',
 'No. 38 La Crosse dagger 2.45 - Dubuque dagger 6.55 p.m., then *7.10 - Savanna *8.45 p.m. daily; No. 36 Marquette section sign (Sunday) 2.50 - Dubuque 4.40 p.m.',
 'Dubuque, Dubuque Shops and Marquette print arr. / lve. rows: one row each; up trains read the lower row as the arrival.',
 'Signs: f stops on signal. Dropped from the time (legend, page 989): Psi (No. 35 Sabula 4.40: waits not exceeding 20 minutes for No. 26, Table 8); natural sign (No. 35',
 'Green Island 5.00: waits not exceeding 30 minutes for No. 108, Table 6); the anchor-like sign (No. 35 Turkey River 7.20: stops on signal Sunday only); u (No. 38 column,',
 'connection made at Savanna) on the Sioux Falls - Des Moines rows.']
write('milw_t015.csv', head, ST, T)
