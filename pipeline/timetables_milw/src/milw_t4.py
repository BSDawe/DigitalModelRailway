import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''423 Manilla*
433 Buck Grove
437 Arion
449 Charter Oak
456 Ute
466 Mapleton*
476 Rodney
480 Grant Center
488 Hornick
498 Luton
509 Morningside
513 Sioux City*
525 Jefferson
534 Elk Point
542 Burbank
548 Vermillion*
557 Meckling
563 Gayville
575 Yankton*
584 Utica
591 Lesterville
602 Scotland
609 Kaylor
616 Tripp
628 Parkston
633 Dimock
638 Ethan
650 Mitchell*
657 Loomis
665 Letcher
672 Cuthbert
678 Woonsocket
688 Alpena
696 Virgil
704 Wolsey
717 Bonilla
722 Spottswood
728 Tulare
738 Redfield*
749 Ashton
751 Gallup
757 Mellette
763 Duxbury
769 Warner
778 Aberdeen*'''
ST = stations(S, lambda i: ('Iowa', 'IA') if i <= 11 else ('S. Dak.', 'SD'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 4, February 22, 1948'
T = [
 train(ST, 'No103', '103', 'down', 'daily', 'p', 'The Midwest Hiawatha', {0:'7.59',3:'8.36',5:'9.02',11:'10.08'}, SRC, links='103-133: section of 103 at Manilla (Chicago - Omaha, Table 6: arr. Manilla 7.46, the Omaha section leaves 7.56); same 133 at Sioux City (Table 5)'),
 train(ST, 'No123', '123', 'down', 'daily', 'p', '', {11:'2.30',12:'2.50',13:'3.03',14:'3.15',15:'3.25',16:'3.35',17:'3.48',18:'4.30',19:'4.46',20:'4.57',21:'5.13',22:'f5.24',23:'5.38',24:'5.58',25:'f6.08',26:'6.18',27:'ar 6.40 / lv 7.00',29:'7.20',30:'f7.30',31:'7.40',32:'7.55',33:'8.07',34:'8.25',35:'8.45',37:'9.02',38:'9.15',39:'9.30',41:'9.50',44:'10.45'}, SRC),
 train(ST, 'No217', '217', 'down', 'daily', 'a', 'The Arrow', {0:'5.48',1:'6.05',2:'6.14',3:'6.39',4:'p6.49',5:'7.10',8:'p7.43',11:'8.25'}, SRC, links='107-217-115: from Chicago as No. 107 (Table 6) to Manilla; same 217 at Sioux City (Table 5, to Sioux Falls); cars 115 at Sioux City'),
 train(ST, 'No115', '115', 'down', 'daily', 'a', '', {11:'8.50',12:'f9.08',13:'9.18',15:'9.41',18:'10.20',21:'10.57',23:'11.19',24:'11.36',27:'ar 12.10 / lv 12.30',31:'1.05',34:'1.37',38:'2.18',44:'3.15'}, SRC, links='107-217-115: connection from 217 at Sioux City'),
 train(ST, 'No108', '108', 'up', 'daily', 'a', '', {44:'7.30',43:'7.50',42:'f8.00',41:'8.10',40:'f8.20',39:'8.32',38:'8.52',37:'9.10',36:'f9.22',35:'9.37',34:'10.07',33:'10.23',32:'10.43',31:'11.10',30:'11.25',29:'11.42',28:'11.58',27:'ar 12.25 / lv 12.50',26:'1.07',25:'1.14',24:'1.24',23:'1.41',22:'1.55',21:'2.10',20:'2.25',19:'2.34',18:'3.00',17:'3.20',16:'3.35',15:'3.45',14:'3.56',13:'4.07',12:'f4.25',11:'4.55'}, SRC, links='108-218-108: connection to 218 at Sioux City'),
 train(ST, 'No218', '218', 'up', 'daily', 'p', 'The Arrow', {11:'7.10',5:'8.22',4:'r8.45',3:'8.57',0:'9.45'}, SRC, links='108-218-108: from Sioux Falls (Table 5); same 108 at Manilla (Table 6, to Chicago)'),
 train(ST, 'No116', '116', 'up', 'daily', 'p', '', {44:'4.20',41:'4.52',38:'5.26',34:'6.22',31:'7.01',27:'ar 7.40 / lv 8.00',24:'8.31',23:'8.48',21:'9.11',18:'9.50',15:'10.27',11:'11.25'}, SRC),
 train(ST, 'No132', '132', 'up', 'daily', 'a', 'The Midwest Hiawatha', {11:'11.40',5:'12.40',0:'1.35'}, SRC, links='132-102: from Sioux Falls (Table 5); same 102 at Manilla (Table 6, to Chicago)'),
]
head = ['Milwaukee Road, Table 4, Chicago - Sioux City - Yankton - Mitchell - Aberdeen (Official Guide, May 1948, page 985; table dated February 22, 1948; Brendan\'s image,',
 '30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t004.png). CENTRAL TIME. Miles from Chicago (via Savanna). All trains daily (*). NOT BUILT YET.',
 'The Chicago - Elgin - Savanna - Manilla rows and the Omaha - Manilla rows at the head of the table are the Chicago - Omaha main line (Table 6, "For complete service between',
 'Chicago and Manilla, see Table 6"): not entered here. As printed there: No. 103-133 Chicago *12.50 p.m., Elgin 1.30 (natural sign), Savanna 3.18, Manilla 7.46 p.m.; No. 107',
 'Chicago *6.25 p.m., Elgin x7.16, Savanna 10.20, Manilla 5.23 a.m.; Omaha *8.10, arr. Manilla 9.50 (column 107-217-115); No. 108 Manilla 10.20 p.m., Savanna 5.28, Elgin v8.10,',
 'Chicago 9.10 a.m.; No. 102 Manilla 1.59 p.m., Savanna 6.39, Elgin (sharp sign) 8.21, Chicago 9.10 p.m.',
 'Sioux City and Mitchell print arrive and leave rows: entered as one row. Columns with two or three numbers (103-133, 107-217-115, 108-218-108, 132-102) are entered as one trip',
 'per section, numbered as the section between the junctions: No. 103 Manilla - Sioux City (arr. 10.08 p.m.; No. 133 leaves at 10.18 by Table 5); No. 217 Manilla - Sioux City',
 '(on to Sioux Falls by Table 5); No. 115 Sioux City 8.50 a.m. - Aberdeen; No. 108 Aberdeen - Sioux City (arr. 4.55 p.m.); No. 218 Sioux City 7.10 p.m. - Manilla, then No. 108',
 'to Chicago (Table 6); No. 132 Sioux City 11.40 a.m. - Manilla, then No. 102.',
 'Signs kept as printed where a letter: f stops on signal; p (stops to leave passengers from beyond Manilla and pick up for Sioux City and beyond); r (stops to leave passengers',
 'from Sioux City and beyond and pick up for beyond Manilla); t, u, w, z conditional (legend). Stops with a sign and no time are not entered: t, tz, uz (No. 115), t, w, circle-dot',
 '(No. 116), reversed moon (No. 218 Hornick: stops to leave from Sioux City or beyond). Double bar (No. 116 Mitchell 7.40): Meals.']
write('milw_t004.csv', head, ST, T)
