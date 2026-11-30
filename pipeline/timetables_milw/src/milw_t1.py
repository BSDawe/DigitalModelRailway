import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Chicago*
3 Western Avenue
24 Deerfield
62 Sturtevant*
85 Milwaukee*
90 Wauwatosa
95 Elm Grove
99 Brookfield
102 Duplainville
105 Pewaukee
110 Hartland
113 Nashotah
115 Okauchee
118 Oconomowoc*
124 Ixonia
131 Watertown*
135 Richwood
141 Reeseville
146 Astico
150 Columbus*
153 Fall River
159 Doylestown
164 Rio
169 Wyocena
178 Portage*
195 Wisconsin Dells*
203 Lyndon
214 Mauston
221 New Lisbon*
227 Camp Douglas
233 Oakdale
240 Tomah*
243 Tunnel City
249 Camp McCoy
256 Sparta*
263 Rockland
266 Bangor
271 West Salem
281 La Crosse*
283 Bridge Switch
288 Dresbach
290 Dakota
299 Lamoille
303 Homer
308 Winona*
314 Minnesota City
324 Minneiska
327 Weaver
334 Kellogg
340 Wabasha*
353 Lake City*
359 Frontenac
370 Red Wing*
390 Hastings*
397 Langdon
402 Newport
410 St. Paul*
421 Minneapolis*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i < 3 else ('Wis.', 'WI') if i < 40 else ('Minn.', 'MN'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 1, March 1948'
T = [
 train(ST, 'No17', '17', 'down', 'daily', 'p', 'The Columbian', {0:'11.15',4:'ar 12.45 / lv 12.55',19:'2.11',24:'ar 2.42 / lv 2.52',28:'ar 3.43 / lv 3.43',38:'ar 4.50 / lv 5.00',44:'5.42',50:'6.30',52:'6.55',53:'7.20',56:'8.00',57:'8.50'}, SRC, links='has section 17 (The Tomahawk, Table 21) at New Lisbon; same 17 at Minneapolis (Table 2)'),
 train(ST, 'No1', '1', 'down', 'daily', 'p', 'The Pioneer Limited', {0:'10.15',4:'ar 11.45 / lv 11.55',13:'12.35',15:'12.52',24:'ar 1.47 / lv 1.58',27:'n2.38',28:'ar 2.57 / lv 2.57',31:'3.23',34:'4.01',38:'ar 4.40 / lv 4.50',49:'6.09',56:'7.40',57:'8.20'}, SRC),
 train(ST, 'No15', '15', 'down', 'daily', 'p', 'The Olympian Hiawatha', {0:'3.30',4:'ar 4.45 / lv 4.45',24:'ar 6.05 / lv 6.07',38:'ar 7.28 / lv 7.33',56:'9.45',57:'10.15'}, SRC, links='same 15 at Minneapolis (Table 2)'),
 train(ST, 'No101', '101', 'down', 'daily', 'p', 'The Afternoon Hiawatha', {0:'1.00',4:'ar 2.15 / lv 2.15',24:'ar 3.32 / lv 3.34',28:'ar 4.11 / lv 4.11',38:'ar 5.00 / lv 5.05',44:'5.34',52:'6.32',56:'7.15',57:'7.45'}, SRC, links='101-5: No. 5 leaves Minneapolis 9.30 p.m. (Table 2)'),
 train(ST, 'No5', '5', 'down', 'daily', 'a', 'The Morning Hiawatha', {0:'10.30',4:'ar 11.45 / lv 11.52',13:'12.28',15:'12.44',19:'1.04',24:'ar 1.30 / lv 1.35',25:'1.50',27:'2.07',28:'ar 2.24 / lv 2.24',31:'2.42',34:'3.07',38:'ar 3.32 / lv 3.37',44:'4.09',49:'4.41',50:'4.55',52:'5.15',53:'5.35',56:'6.05',57:'6.45'}, SRC),
 train(ST, 'No55', '55', 'down', 'daily', 'a', '', {0:'1.30',4:'ar 3.05 / lv 3.25',9:'f3.52',11:'f4.01',13:'4.15',15:'4.50',17:'5.05',18:'5.14',19:'5.28',20:'5.35',21:'5.44',22:'5.53',23:'6.01',24:'ar 6.14 / lv 6.30',25:'6.56',26:'7.07',27:'7.25',28:'ar 7.43 / lv 7.43',29:'7.55',30:'8.04',31:'8.20',32:'8.27',33:'8.37',34:'8.54',35:'9.03',36:'9.10',37:'9.20',38:'ar 9.35 / lv 9.45',40:'9.55',41:'10.01',42:'10.11',43:'10.16',44:'10.26',45:'10.37',46:'10.47',47:'10.53',48:'11.03',49:'11.15',50:'11.32',51:'11.40',52:'11.57',53:'12.23',56:'1.00',57:'1.45'}, SRC),
 train(ST, 'No16', '16', 'up', 'daily', 'a', 'The Olympian Hiawatha', {57:'7.00',56:'7.30',38:'ar 9.35 / lv 9.40',24:'ar 11.00 / lv 11.02',4:'ar 12.25 / lv 12.30',0:'1.45'}, SRC, links='same 16 at Minneapolis (Table 2)'),
 train(ST, 'No6', '6', 'up', 'daily', 'a', 'The Morning Hiawatha', {57:'7.50',56:'8.25',52:'9.03',44:'9.59',38:'ar 10.28 / lv 10.33',34:'10.55',24:'ar 11.54 / lv 11.56',19:'12.20',4:'ar 1.20 / lv 1.25',0:'2.40'}, SRC),
 train(ST, 'No14', '14', 'up', 'daily', 'a', '', {57:'10.00',56:'10.40',53:'11.05',52:'11.31',51:'11.44',50:'11.52',49:'12.09',48:'12.17',47:'12.25',46:'f12.30',45:'12.43',44:'12.57',43:'f1.04',42:'f1.11',41:'f1.22',40:'f1.26',38:'ar 1.43 / lv 1.53',37:'2.05',36:'2.12',34:'2.28',33:'2.40',32:'f2.51',31:'2.59',29:'3.14',28:'ar 3.25 / lv 4.05',27:'4.18',26:'4.33',25:'4.46',24:'ar 5.05 / lv 5.15',23:'f5.28',22:'f5.36',21:'f5.43',20:'f5.50',19:'5.59',18:'f6.04',17:'f6.12',16:'f6.19',15:'6.30',13:'6.50',4:'ar 7.40 / lv 8.05',3:'8.30',2:'9.04',0:'9.40'}, SRC, extra=' (No. 58 from Portage)', links='same 58 at Portage'),
 train(ST, 'No100', '100', 'up', 'daily', 'p', 'The Afternoon Hiawatha', {57:'12.30',56:'1.00',52:'1.38',44:'2.34',38:'ar 3.03 / lv 3.08',28:'ar 3.57 / lv 3.57',24:'ar 4.30 / lv 4.32',15:'5.10',4:'ar 5.55 / lv 6.00',0:'7.15'}, SRC),
 train(ST, 'No56', '56', 'up', 'daily', 'p', 'Fast Mail', {57:'8.40',56:'9.20',53:'9.46',52:'10.13',50:'10.34',49:'10.50',44:'11.34',38:'ar 12.10 / lv 12.22',34:'12.52',31:'1.18',29:'1.34',28:'ar 1.53 / lv 1.53',24:'ar 2.39 / lv 2.48',15:'3.38',4:'ar 4.32 / lv 4.45',3:'u5.12',2:'u5.47',1:'6.20',0:'6.30'}, SRC, links='joined by 56 (The Tomahawk, Table 21) at New Lisbon'),
 train(ST, 'No18', '18', 'up', 'daily', 'p', 'The Columbian', {57:'11.00',56:'12.01',52:'12.51',44:'2.01',38:'ar 2.45 / lv 2.55',34:'3.25',28:'ar 4.05 / lv 4.05',24:'ar 4.46 / lv 4.56',15:'5.49',4:'ar 6.55 / lv 7.05',2:'v8.03',0:'8.45'}, SRC, links='same 18 at Minneapolis (Table 2)'),
 train(ST, 'No4', '4', 'up', 'daily', 'p', 'The Pioneer Limited', {57:'11.10',56:'11.59',44:'1.41',38:'ar 2.20 / lv 2.25',24:'ar 4.08 / lv 4.15',4:'ar 6.00 / lv 6.10',1:'v7.49',0:'8.00'}, SRC),
]
head = ['Milwaukee Road (Chicago, Milwaukee, St. Paul & Pacific), Table 1, Chicago - Milwaukee - St. Paul - Minneapolis (Official Guide, May 1948; table dated March 1948;',
 "Brendan's images, 30 Nov 2026; scans in the private repo, scans/og1948_milw/milw_t001a/b.png). CENTRAL TIME (Union Station, Chicago). Miles from Chicago. All trains daily (*). NOT BUILT YET.",
 'Milwaukee, Portage, New Lisbon and La Crosse print arrive and leave rows: entered as one row (ar / lv). Up trains read the lower row as the arrival.',
 'No. 17 runs as The Tomahawk and The Columbian combined to New Lisbon (two columns, same times); The Tomahawk goes on by Table 21 ("See Table 21"): entered once, as The Columbian.',
 'No. 56 likewise: The Tomahawk (from Table 21) and the Fast Mail, the same times New Lisbon - Chicago: entered once, as the Fast Mail.',
 'No. 57, Fast Mail and Express (Chicago 9.00 p.m., stops at Milwaukee, Portage, New Lisbon, Camp Douglas, Sparta, La Crosse, Winona, Red Wing; St. Paul 5.40 a.m., Minneapolis',
 '6.15 a.m.) does not carry passengers or baggage: not entered. No. 14 is No. 58 east of Portage (column heading changes): one column.',
 'Nos. 3-103 and 118 (The Minnesota Marquette, via Janesville, Madison, Calmar, Austin, Owatonna, Faribault, Northfield, Table 14) and 122-22 (The Sioux, same route) show only',
 'their Chicago, St. Paul and Minneapolis times here (and No. 122-22 Western Avenue 8.40, Deerfield #8.14): left to Table 14.',
 'The Madison rows (lve. Madison *10.30 p.m. for Nos. 17 and 1, *2.00 p.m. for Nos. 15 and 101; arr. *6.05 p.m. No. 100, *8.05 a.m. No. 18) are connections from Tables 16-17: not entered.',
 'Signs kept as printed where a letter: f stops on signal; m, n, u, v, y conditional stops (see the legend); stops printed with a sign and no time are not entered',
 '(b at Deerfield, Nos. 17; n with a dot, No. 1, and diamond, No. 6, and square-root sign, No. 101, at Wisconsin Dells; m, y, g, o rows of Nos. 14/58, 56 and 18;',
 'Psi and circle-dot, No. 56, Wisconsin Dells; squares, No. 18, Hastings and Wabasha). Signs by times entered as the plain time: natural sign (No. 55 Dresbach 9.55, Homer 10.16),',
 'reversed C (No. 55 Lamoille 10.11), colon (No. 14 Deerfield 9.04).',
 'Through running: Nos. 15, 16, 17, 18 continue by Table 2; No. 101 connects at Minneapolis with No. 5 west (column headed 101-5).']
write('milw_t001.csv', head, ST, T)
