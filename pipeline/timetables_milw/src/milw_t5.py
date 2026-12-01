import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''513 Sioux City*
534 East Wye Switch
540 Westfield
546 Akron
558 Hawarden*
568 Hudson
575 Fairview
583 Canton*
595 Harrisburg
604 Sioux Falls*
611 Renner
619 Baltic
624 Dell Rapids
631 Trent
636 Sioux Falls Junction
644 Colman
652 Wentworth
659 Madison*
669 Ramona
679 Oldham
689 Lake Preston*
699 Erwin
706 Bryant
715 Vienna
720 Naples
728 Elrod
733 Garden City
743 Bradley
750 Lily
756 Butler
762 Bristol*'''
ST = stations(S, lambda i: ('Iowa', 'IA') if i <= 4 else ('S. Dak.', 'SD'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 5, March 1948'
T = [
 train(ST, 'No133', '133', 'down', 'daily', 'p', 'The Midwest Hiawatha', {0:'10.18',1:'f10.43',3:'f10.57',4:'11.14',7:'11.46',9:'12.25'}, SRC, links='same 103 at Sioux City (Table 4, column 103-133)'),
 train(ST, 'No217', '217', 'down', 'daily', 'a', 'The Arrow', {0:'8.35',1:'f9.01',2:'9.11',3:'9.22',4:'9.45',5:'10.00',6:'10.15',7:'10.38',9:'11.15'}, SRC, links='same 217 at Sioux City (Table 4)'),
 train(ST, 'No11', '11', 'down', 'daily', 'a', 'The Sioux', {7:'10.10',8:'10.26',9:'10.45'}, SRC, links='from Chicago via Janesville (Chicago *6.45 p.m.), joining this line at Canton'),
 train(ST, 'No303', '303', 'down', 'daily', 'p', '', {7:'5.20',8:'5.36',9:'5.55'}, SRC),
 train(ST, 'No315', '315', 'down', 'ex Sun', 'a', '', {9:'8.50',10:'9.02',11:'9.16',12:'9.30',13:'9.44',14:'ar 9.59 / lv 10.00',15:'10.19',16:'10.35',17:'10.55',18:'11.15',19:'11.33',20:'11.53',21:'12.13',22:'12.28',23:'12.43',24:'12.53',25:'1.10',26:'1.20',27:'1.38',28:'1.54',29:'2.03',30:'2.20'}, SRC, kind='motor'),
 train(ST, 'No395', '395', 'down', 'ex Sun', 'a', '', {9:'8.30',10:'f8.50',11:'9.30',12:'10.00',13:'11.55',14:'12.10'}, SRC, extra=' (Egan 12.15 p.m., Table 73)', links='goes on to Egan (Table 73)', kind='mixed'),
 train(ST, 'No304', '304', 'up', 'daily', 'a', '', {9:'8.20',8:'f8.39',7:'9.00'}, SRC),
 train(ST, 'No132', '132', 'up', 'daily', 'a', 'The Midwest Hiawatha', {9:'9.25',7:'9.55',4:'10.27',3:'f10.45',1:'f11.00',0:'11.35'}, SRC, links='same 132 at Sioux City (Table 4, column 132-102)'),
 train(ST, 'No396', '396', 'up', 'ex Sun', 'p', '', {14:'3.00',13:'3.20',12:'3.45',11:'4.01',10:'4.20',9:'4.45'}, SRC, extra=' (leaves Egan 2.50 p.m., Table 73)', links='from Egan (Table 73)', kind='mixed'),
 train(ST, 'No22', '22', 'up', 'daily', 'p', 'The Sioux', {9:'4.05',8:'f4.21',7:'4.50'}, SRC, links='to Chicago via Janesville (Chicago 8.50 a.m.), leaving this line at Canton'),
 train(ST, 'No218', '218', 'up', 'daily', 'p', 'The Arrow', {9:'4.40',7:'5.10',6:'f5.21',5:'f5.31',4:'5.43',3:'6.04',2:'f6.14',1:'f6.24',0:'7.00'}, SRC, links='same 218 at Sioux City (Table 4)'),
 train(ST, 'No316', '316', 'up', 'ex Sun', 'p', '', {30:'5.10',29:'5.23',28:'5.34',27:'5.47',26:'6.06',25:'6.15',24:'6.34',23:'6.45',22:'7.04',21:'7.20',20:'7.40',19:'8.00',18:'8.20',17:'8.45',16:'8.58',15:'9.11',14:'ar 9.23 / lv 9.23',13:'9.33',12:'9.45',11:'9.56',10:'10.12',9:'10.30'}, SRC, kind='motor'),
]
head = ['Milwaukee Road, Table 5, Chicago - Sioux City - Sioux Falls - Madison - Bristol (Official Guide, May 1948, page 985; table dated March 1948; Brendan\'s image, 30 Nov 2026;',
 'scan in the private repo, scans/og1948_milw/milw_t005.png). CENTRAL TIME. Miles from Chicago. NOT BUILT YET.',
 'The Chicago row (Nos. 133 *12.50 p.m., 217 *6.25 p.m., 11 *6.45 p.m.; arr. Nos. 132 9.10 p.m., 22 8.50 a.m., 218 9.10 a.m.) is the through time: Chicago - Sioux City by Tables 6',
 'and 4, Nos. 11 and 22 via Janesville, Wis. (Tables 11-12): not entered. Sioux Falls (lv. / ar.) and Sioux Falls Junction (lv. / ar.) print two rows: entered as one row.',
 'Nos. 315 and 316 are motor trains; Nos. 395 and 396 mixed. Daggers: Nos. 315, 316, 395, 396 daily except Sunday; others daily (*).',
 'Signs kept as printed where a letter: f stops on signal. Bullet (No. 395 Sioux Falls Junction 12.10 p.m.): "Arrives Egan 12.15 p.m., see Table 73"; square (No. 396 Sioux Falls',
 'Junction 3.00 p.m.): "Leaves Egan 2.50 p.m., see Table 73". "For connections at Madison, see Table 12. For connections at Bristol, see Table 2."']
write('milw_t005.csv', head, ST, T)
