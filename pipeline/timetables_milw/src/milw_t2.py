import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''421 Minneapolis*
429 St. Louis Park
431 Hopkins
439 Chanhassen
448 Augusta
453 Cologne
456 Bongards
460 Norwood
466 Plato
471 Glencoe*
477 Sumter
482 Brownton
488 Stewart
495 Buffalo Lake
500 Hector
509 Bird Island
513 Olivia*
519 Danube
525 Renville
531 Sacred Heart
541 Granite Falls*
549 Wegdahl
554 Montevideo*
560 North Watson
569 Milan
577 Appleton*
584 Correll
593 Odessa
599 Ortonville*
600 Big Stone City
610 Milbank*
618 Twin Brooks
625 Marvin
633 Summit
640 Ortley
646 Waubay
657 Webster*
663 Holmquist
668 Bristol*
678 Andover
687 Groton
693 James
698 Bath
706 Aberdeen*
720 Mina
728 Craven
733 Ipswich
741 Beebe
748 Roscoe
757 Gretna
763 Bowdle
776 Java
784 Selby
792 Sitka
796 Glenham
805 Mobridge*
808 Moreau Junction
817 Wakpala
828 Mahto
835 McLaughlin*
843 Cadillac
850 Walker
863 McIntosh*
873 Watauga
882 Morristown
886 Keldron
894 Thunder Hawk
903 Lemmon*
909 Petrel
913 White Butte
919 Haynes
927 Hettinger*
936 Bucyrus
944 Reeder
951 Gascoyne
955 Scranton
959 Buffalo Springs
967 Bowman*
974 Griffin
980 Rhame
985 Ives
995 Marmarth*
1009 Kingmont
1015 Baker*
1028 Plevna
1035 Westmore
1043 Ismay
1050 Lacomb
1058 Mildred
1066 Whitney
1073 Bluffport
1080 Terry*
1086 Calypso
1093 Susan
1099 Bonfield
1104 Kinsey
1110 Tusler
1119 Miles City*
1127 Paragon
1135 Sheffield
1144 Thurlow
1152 Carterville
1159 Orinoco
1164 Forsyth*
1176 Antwerp
1181 Vananda
1191 Ahles
1196 Thebes
1204 Ingomar
1210 Galbraith
1214 Sumatra
1224 Bascom
1231 Melstone*
1236 Keene
1243 Musselshell
1249 Delphia
1258 Gage
1265 Roundup*
1282 Bundy
1290 Lavina
1296 Slayton
1306 Ryegate
1312 Barber
1319 Shawmut
1335 Harlowton*
1347 Two Dot
1360 Martinsdale
1364 Groveland
1371 Lennep
1381 Loweth
1392 Ringling*
1403 Sixteen
1411 Francis
1417 Maudlow
1423 Deer Park
1428 Cardinal
1430 Lombard
1433 Barron
1441 Eustis
1450 Three Forks*
1456 Willow Creek
1463 Sappington
1474 Jefferson Island
1484 Piedmont
1489 Vendome
1493 Cedric
1498 Grace
1505 Donald
1511 Janney
1515 Newcomb
1522 Butte*
1528 Silver Bow
1562 Deer Lodge*
1573 Garrison
1581 Gold Creek
1593 Drummond
1604 Bearmouth
1614 Ravenna
1626 Clinton
1636 Bonner Junction
1642 Missoula*'''
def st(i):
    nm = S.split('\n')[i]
    if i <= 28: return ('Minn.', 'MN')
    if i <= 67 or i == 69: return ('S. Dak.', 'SD')
    if i <= 81: return ('N. Dak.', 'ND')
    return ('Mont.', 'MT')
ST = stations(S, st, lambda i: 'C' if i < 55 else 'C/M' if i == 55 else 'M')
SRC = 'Official Guide, May 1948, Table 2, February 22, 1948'
def seq(start, vals):  # consecutive rows from start
    return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
T = [
 train(ST, 'No5', '5', 'down', 'daily', 'p', '', seq(0, '9.30,f9.50,f9.54,f10.05,f10.14,f10.20,f10.24,f10.29,f10.35,10.49,-,f11.01,f11.08,f11.15,11.20,11.31,11.45,f11.52,11.58,f12.06,12.30,f12.45,ar 1.00 / lv 1.15,-,1.44,1.57,2.07,2.17,2.27,2.41,3.14,3.27,3.44,4.06,4.17,4.32,4.55,5.02,5.24,5.44,5.59,f6.08,f6.15,6.35'), SRC, links='connection from 101 at Minneapolis (Table 1, column 101-5); same 5x at Aberdeen (ex Sun)'),
 train(ST, 'No5x', '5', 'down', 'ex Sun', 'a', '', seq(43, '7.20,7.40,f7.50,8.02,8.13,8.28,f8.40,8.54,9.17,f9.38,f9.50,9.59,ar 10.15a / lv 10.15a,-,10.35,10.50,11.20,f11.40,11.55,12.20,12.35,12.50,12.59,1.15,1.35,f1.45,1.55,2.05,2.30,2.45,3.05,3.15,3.30,3.45,4.15,f4.25,4.40,f4.50,5.10'), SRC, extra=' Mountain time', links='same 5 at Aberdeen'),
 train(ST, 'No15', '15', 'down', 'daily', 'p', 'The Olympian Hiawatha', {0:'10.30',22:'ar 12.45 / lv 12.50',43:'ar 3.15 / lv 3.30',55:'ar 5.05a / lv 4.10a',71:'6.10',81:'ar 7.20 / lv 7.23',97:'ar 9.45 / lv 9.45',117:'11.59',124:'ar 1.00 / lv 1.05',139:'ar 3.57 / lv 3.59',150:'ar 5.48 / lv 5.51',152:'ar 6.40 / lv 6.55',160:'8.18'}, SRC, extra=' Mountain time', links='same 15 at Minneapolis (Table 1) and at Missoula (Table 3)'),
 train(ST, 'No17', '17', 'down', 'daily', 'a', 'The Columbian', {0:'9.15',9:'10.27',16:'11.16',20:'z11.46',22:'ar 12.05 / lv 12.10',25:'z12.36',28:'1.03',30:'1.25',36:'2.30',38:'2.50',43:'ar 3.40 / lv 3.55',46:'y4.27',48:'u4.46',50:'y5.05',52:'5.30',55:'ar 6.00p / lv 5.15p',62:'6.34',67:'7.28',71:'8.03',73:'x8.31',77:'9.05',79:'x9.24',81:'ar 9.45 / lv 9.58',83:'10.33',88:'x11.21',91:'f11.46',97:'ar 12.45 / lv 12.45',103:'e1.40',105:'x2.01',112:'ar x3.09 / lv x3.09',117:'4.00',119:'x4.31',120:'4.42',121:'x4.57',124:'ar 5.45 / lv 6.00',125:'6.18',126:'6.37',130:'7.36',136:'8.40',139:'ar 9.08 / lv 9.18',143:'f10.10',150:'ar 11.44 / lv 11.55',152:'ar 12.50 / lv 1.05',160:'2.50'}, SRC, extra=' Mountain time', links='same 17 at Minneapolis (Table 1) and at Missoula (Table 3)'),
 train(ST, 'No16', '16', 'up', 'daily', 'a', 'The Olympian Hiawatha', {160:'5.50',152:'ar 7.20 / lv 7.35',150:'ar 8.35 / lv 8.38',139:'ar 10.28 / lv 10.30',124:'ar 1.25 / lv 1.30',117:'2.35',97:'ar 4.50 / lv 4.50',81:'ar 7.15 / lv 7.18',71:'8.31',55:'ar 10.45p / lv 11.50p',43:'ar 1.30 / lv 1.45',22:'ar 4.17 / lv 4.22',0:'6.45'}, SRC, extra=' Central time', links='same 16 at Missoula (Table 3) and at Minneapolis (Table 1)'),
 train(ST, 'No18', '18', 'up', 'daily', 'p', 'The Columbian', {160:'4.01',152:'ar 5.45 / lv 6.00',150:'ar 7.10 / lv 7.23',139:'ar 9.15 / lv 9.20',136:'9.50',130:'11.06',126:'12.01',125:'12.18',124:'ar 12.36 / lv 12.50',121:'1.24',120:'1.38',119:'1.45',117:'2.16',112:'ar 2.50 / lv 2.50',105:'3.48',103:'e4.09',97:'ar 4.58 / lv 4.58',91:'f5.55',88:'6.23',83:'7.25',81:'ar 8.00 / lv 8.10',79:'8.35',77:'8.54',73:'8.54',71:'9.50',67:'10.23',62:'11.13',55:'ar 12.35p / lv 1.50p',52:'2.18',50:'y2.43',48:'v3.01',46:'y3.18',43:'ar 3.55 / lv 4.10',38:'5.07',36:'5.25',30:'6.19',28:'6.36',22:'ar 7.32 / lv 7.42',16:'8.32',9:'9.20',0:'10.35'}, SRC, extra=' Central time', links='same 18 at Missoula (Table 3) and at Minneapolis (Table 1)'),
 train(ST, 'No6x', '6', 'up', 'ex Sun', 'a', '', seq(43, 'ar 8.20,7.48,f7.36,7.27,7.14,6.54,f6.44,6.36,6.07,5.50,f5.38,5.28,ar 3.20p / lv 5.15p,3.01,2.45,2.30,2.15,f1.50,1.40,1.20,1.05,12.50,12.42,12.30,12.15,f11.57,11.50,11.40,11.25,11.10,10.59,10.50,10.43,10.35,10.25,f10.09,9.59,f9.50,9.30'), SRC, extra=' Central time', links='same 6 at Aberdeen (daily)'),
 train(ST, 'No6', '6', 'up', 'daily', 'p', '', seq(0, '7.15,f6.38,f6.30,6.13,f5.59,5.55,5.32,5.25,5.12,5.00,f4.43,4.36,4.23,4.11,f4.01,3.45,3.25,3.10,3.00,2.44,2.20,2.02,ar 1.45 / lv 1.55,-,1.22,1.12,12.43,12.32,12.23,12.15,12.01,11.40,q11.28,11.18,11.08,11.00,10.44,f10.32,10.25,9.58,9.43,f9.33,f9.27,9.15'), SRC, links='same 6x at Aberdeen; same 6 (The Morning Hiawatha) at Minneapolis (Table 1)'),
]
head = ['Milwaukee Road, Table 2, Chicago - Milwaukee - St. Paul - Minneapolis - Gallatin Gateway - Butte - Spokane - Seattle - Tacoma (Official Guide, May 1948; table dated',
 "February 22, 1948; Brendan's images, 30 Nov 2026; scans in the private repo, scans/og1948_milw/milw_t002a/b.png). Minneapolis - Missoula. CENTRAL TIME to Mobridge, MOUNTAIN TIME",
 'from Mobridge (Mobridge tz C/M: arrival Central, departure Mountain, both printed). Miles from Chicago. NOT BUILT YET.',
 'The Chicago, Milwaukee and St. Paul rows at the head of the table repeat Table 1 (with older times: No. 101 St. Paul 7.18, No. 17 St. Paul 8.20): not entered; Table 1 has them.',
 'Arrive / leave rows (Montevideo, Aberdeen, Mobridge, Marmarth, Miles City, Melstone, Harlowton, Three Forks, Butte, Deer Lodge, Minneapolis) entered as one row; up trains read',
 'the lower row as the arrival.',
 'Column 101-5: No. 101 (Table 1) to Minneapolis, then No. 5 from Minneapolis 9.30 p.m. daily to Aberdeen (*6.35 a.m.), then daily except Sunday (dagger) Aberdeen 7.20 a.m. -',
 'Marmarth 5.10 p.m.: two trips, No5 and No5x. No. 6 likewise: Marmarth (dagger) 9.30 a.m. - Aberdeen 8.20 p.m., then daily (*) Aberdeen 9.15 p.m. - Minneapolis 7.15 a.m.; it',
 'goes on as Table 1\'s No. 6 (The Morning Hiawatha, Minneapolis 7.50 a.m.).',
 'Gallatin Gateway (1482, branch from Three Forks) has rows marked with a triangle: "During Yellowstone Park season only"; no times: not entered.',
 'The Lewistown and Great Falls rows under Harlowton (No. 17 column: arr. Lewistown 9.10, Great Falls 2.00; No. 18 column: lve. Great Falls *4.35, Lewistown 9.15) are branch',
 'connections: not entered.',
 'Signs kept as printed where a letter (the cell parser takes one letter): f stops on signal; e (stops on signal only to take or leave revenue passengers); q (stops daily, except',
 'Sunday); u, v, x, y, z conditional stops per the legend. Signs without a letter are dropped from the time and listed here: square (stops to leave or take revenue passengers',
 'from or for beyond Harlowton or for or from Spokane or beyond): No. 18 Mildred 6.23, Vananda 3.48, Melstone 2.50, Lavina 1.45, Ryegate 1.24, McIntosh 11.13, Reeder 8.54, Rhame',
 '8.35; natural sign (stops to leave or take revenue passengers from or for Aberdeen or beyond or to leave revenue passengers for Marmarth or beyond): Selby, Nos. 17 and 18.',
 'Stops with a sign and no time are not entered: squares (No. 18, between Harlowton and Missoula), triangles (stops to leave or take revenue passengers from or for Othello or',
 'beyond; No. 18, Silver Bow and Garrison - Bonner Junction), x and double dagger at McLaughlin (Nos. 17, 18), b and flat sign (No. 18 Appleton), reversed moon (No. 18,',
 'Granite Falls: stops at North Granite Falls to let off revenue passengers from Spokane and west).',
 'As printed: No. 18 Reeder 8.54 a.m. (the same as Bowman, 23 miles on); No. 6 Bongards 5.32 a.m. after Cologne 5.55 a.m. reading up (3 miles).']
write('milw_t002.csv', head, ST, T)
