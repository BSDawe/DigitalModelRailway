import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Chicago*
3 Western Avenue
37 Elgin*
45 Pingree Grove
51 Hampshire
55 New Lebanon
59 Genoa
63 Kingston
68 Kirkland
75 Monroe Center
80 Davis Junction*
85 Stillman Valley
89 Byron
97 Leaf River
107 Forreston
117 Kittredge
120 Lanark
128 Mount Carroll
138 Savanna*
141 Sabula
153 Green Island
161 Preston
173 Delmar
180 Elwood
185 Lost Nation
192 Oxford Junction
198 Hale
202 Olin
208 Morley
214 Martelle
219 Paralta
227 Marion*
242 Atkins
247 Newhall
254 Van Horne
259 Keystone
265 Elberon
269 Vining
281 Tama*
293 Pickering
296 Ferguson
301 Haverhill
308 Melbourne
313 Rhodes
320 Collins
325 Maxwell
332 Cambridge
336 Huxley
340 Slater
347 Madrid*
352 Woodward
357 Bouton
362 Perry*
368 Dawson
372 Jamaica
374 Herndon
379 Bagley
385 Bayard
392 Coon Rapids
406 Templeton
412 Manning
423 Manilla*
431 Defiance
436 Earling
441 Panama
447 Portsmouth
453 Persia
463 Neola
484 Council Bluffs*
485 U. P. Transfer
488 Omaha*'''
ST = stations(S, lambda i: ('Ill.', 'IL') if i <= 18 else ('Neb.', 'NE') if i == 70 else ('Iowa', 'IA'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 6, April 25, 1948'
T = [
 train(ST, 'No107', '107', 'down', 'daily', 'p', 'The Arrow', {0:'6.25',2:'d7.16',4:'7.37',6:'f7.48',8:'f7.58',10:'8.22',12:'f8.35',13:'f8.45',14:'f8.57',16:'9.18',17:'9.31',18:'ar 9.50 / lv 10.20',22:'11.07',24:'h11.18',25:'11.30',27:'h11.42',31:'ar 12.14 / lv 12.26',32:'12.43',34:'12.57',35:'1.02',38:'1.42',40:'2.00',44:'r2.30',45:'r2.35',46:'2.43',49:'ar 3.09 / lv 3.27',52:'3.58',57:'v4.28',58:'4.37',60:'5.06',61:'ar 5.23 / lv 5.55',62:'6.06',63:'6.16',64:'6.25',65:'6.33',66:'6.41',67:'6.59',68:'7.29',69:'7.39',70:'8.00'}, SRC,
   links='has section 107 (The Southwest Limited, to Kansas City, Table 8) at Savanna; cars 217 at Manilla (Table 4, column 107-217-115)'),
 train(ST, 'No103', '103', 'down', 'daily', 'p', 'The Midwest Hiawatha', {0:'12.50',2:'b1.30',10:'2.09',17:'a2.53',18:'ar 3.10 / lv 3.18',20:'3.36',22:'3.56',31:'ar 4.45 / lv 4.45',38:'5.33',49:'ar 6.33 / lv 6.33',52:'6.53',61:'ar 7.46 / lv 7.56',68:'8.56',70:'9.20'}, SRC,
   links='has section 103 at Manilla (to Sioux City and Sioux Falls, Tables 4 and 5, column 103-133)'),
 train(ST, 'No102', '102', 'up', 'daily', 'p', 'The Midwest Hiawatha', {70:'12.40',68:'12.54',61:'ar 1.52 / lv 1.59',52:'2.53',49:'ar 3.16 / lv 3.16',38:'4.17',31:'ar 5.08 / lv 5.08',22:'5.53',20:'6.12',18:'ar 6.32 / lv 6.39',17:'i6.51',10:'7.44',2:'y8.21',0:'9.10'}, SRC,
   links='joined by 132 at Manilla (from Sioux Falls and Sioux City, Tables 5 and 4, column 132-102)'),
 train(ST, 'No108', '108', 'up', 'daily', 'p', 'The Arrow', {70:'8.10',68:'8.26',67:'8.49',66:'f9.00',65:'f9.07',64:'f9.15',63:'f9.22',62:'f9.28',61:'ar 9.50 / lv 10.20',60:'10.39',59:'p10.50',58:'11.08',55:'11.29',52:'11.53',49:'ar 12.15 / lv 12.32',45:'12.56',44:'c1.02',42:'1.16',38:'1.47',35:'2.19',34:'2.25',32:'2.36',31:'ar 2.52 / lv 3.04',27:'n3.27',25:'3.37',22:'4.05',20:'4.36',18:'ar 5.00 / lv 5.28',16:'6.02',14:'f6.17',13:'f6.29',12:'f6.39',10:'7.05',8:'f7.21',6:'f7.32',4:'7.47',2:'q8.10',0:'9.10'}, SRC,
   links='joined by 218 at Manilla (from Sioux City, Table 4, column 108-218-108); joined by 108 (The Southwest Limited, from Kansas City, Table 8) at Savanna'),
]
head = ['Milwaukee Road, Table 6, Chicago - Savanna - Cedar Rapids (Marion) - Des Moines (Madrid) - Sioux City - Sioux Falls - Council Bluffs - Omaha (Official Guide, May 1948, page 986;',
 "table dated April 25, 1948; Brendan's image, 30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t006.png, printed sideways; the left edge of the title is cut off).",
 'CENTRAL TIME. Miles from Chicago. All trains daily (*). NOT BUILT YET.',
 'Columns: 107 "The Arrow", 107 The Southwest Limited ("To Kansas City, see Table 8"), 103 The Midwest Hiawatha; up 102 The Midwest Hiawatha, 108 The Southwest Limited ("From',
 'Kansas City, see Table 8"), 108 "The Arrow". The two No. 107 columns are the same train Chicago - Savanna (Southwest Limited leaves Savanna 10.15 p.m., The Arrow 10.20): entered',
 'once, as The Arrow; the two No. 108 columns likewise Savanna - Chicago (Southwest Limited arr. Savanna 4.45 a.m. via Sabula *4.36, The Arrow arr. 5.00, both leave 5.28).',
 'Connection rows not entered: Rockford (Bus) from Davis Junction (Nos. 107 arr. 8.55, 103 arr. 2.40; lv. Rockford *7.40, *1.30 p.m.; Nos. 102, 108 lv. Rockford *7.00, *6.25,',
 'arr. 8.15, 7.35); Milwaukee - Savanna (Nos. 107 *5.15 p.m. - 9.30; up: Savanna *5.25 a.m. - Milwaukee 9.30, Table 9); Dubuque (No. 107 lv. *7.10 p.m.; No. 103 arr. 4.30 p.m.,',
 'lv. (square) 2.10; No. 102 arr. (square) 7.08, lv. *5.05; No. 108 lv. x6.00 / z6.00 a.m.); Cedar Rapids (diamond: connection made by bus, Nos. 103, 102); Des Moines (No. 107 arr.',
 '4.35, lv. *10.50; No. 103 arr. 7.35, lv. *5.25; No. 102 lv. *2.05, arr. 4.10; No. 108 lv. *10.50, arr. 4.35; "For complete service between Madrid and Des Moines, see Table 46");',
 'Sioux City and Sioux Falls (through times of the Manilla sections, Tables 4 and 5). Woodward rows carry a triangle: "Passengers traveling to Woodward, Iowa, will use trains at',
 'South Woodward to and from Madrid where connection is made with main line trains. See Table 46."',
 'No. 103 leaves Manilla for Omaha at 7.56 p.m.; its Sioux City section (Table 4) leaves at 7.59.',
 'Signs kept as printed where a letter (legend, page 986): a, b, c, d, h, i, n, p, q, r, v, y conditional stops; f stops on signal. Dropped from the time: double dagger',
 '(No. 107 Atkins 12.43, Van Horne 12.57, Keystone 1.02, Ferguson 2.00, Cambridge 2.43: stops to leave revenue passengers from Savanna and beyond and to take for beyond Madrid);',
 'square (No. 108 Atkins 2.36, Van Horne 2.25, Keystone 2.19, Melbourne 1.16, Maxwell 12.56: stops to leave from beyond Madrid and take for beyond Green Island); bullet (No. 108',
 'Green Island 4.36: daily connection made via Green Island).']
write('milw_t006.csv', head, ST, T)
