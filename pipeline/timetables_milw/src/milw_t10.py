import os; exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'milw_gen.py')).read())
S = '''0 Cedar Rapids*
9 Fairfax
12 Walford
19 Amana
26 South Amana
29 Conroy
34 Williamsburg
40 Parnell
46 North English
54 Webster
62 Sigourney*
68 Hayesville
77 Hedrick
81 Highland
86 Rutledge
89 Ottumwa (Sherman St.)
90 Ottumwa*'''
ST = stations(S, lambda i: ('Iowa', 'IA'), lambda i: 'C')
SRC = 'Official Guide, May 1948, Table 10, February 22, 1948'
def seq(start, vals): return {start + k: v for k, v in enumerate(vals.split(',')) if v != '-'}
T = [
 train(ST, 'No197', '197', 'down', 'ex Sun', 'a', '', seq(0, '3.30,f4.00,f4.10,f4.40,f4.54,f5.05,6.15,f6.30,f7.10,f7.30,8.15,f8.30,f8.50,f9.20,f9.44,10.00'), SRC, kind='mixed'),
 train(ST, 'No103', '103', 'down', 'ex Sun', 'a', '', seq(0, '7.45,f8.07,8.16,8.30,8.44,8.52,9.09,9.21,9.34,9.54,10.10,10.25,10.44,10.53,f11.05,11.12,11.19'), SRC, kind='motor',
   links='connection to No. 3 (motor, Ottumwa Jefferson St. lv. 11.40 a.m. to Kansas City 6.40 p.m., Table 8; column 103-3)'),
 train(ST, 'No108', '108', 'up', 'ex Sun', 'p', '', seq(0, '6.55,f6.32,6.24,6.11,5.58,5.51,5.39,5.28,5.14,4.59,4.44,4.30,4.15,4.05,f3.55,3.45,3.30'), SRC, kind='motor',
   links='connection from No. 8 (motor, Kansas City 9.00 a.m., arr. Ottumwa Jefferson St. 3.22 p.m., Table 8; column 8-108)'),
]
head = ['Milwaukee Road, Table 10, Cedar Rapids - Ottumwa - Excelsior Springs - Kansas City (Official Guide, May 1948, page 987; table dated February 22, 1948; Brendan\'s image,',
 '30 Nov 2026; scan in the private repo, scans/og1948_milw/milw_t010.png). CENTRAL TIME. Miles from Cedar Rapids. NOT BUILT YET.',
 'No. 197 mixed (Mix.), Nos. 103 and 108 motor cars (boxed sign), all dagger (daily except Sunday).',
 'Ottumwa prints four rows: arr. Sherman St. (89), arr. Jefferson St. (90), lve. Jefferson St., lve. Sherman St. No. 103 arr. Sherman St. 11.12, Jefferson St. 11.19 a.m.; the',
 'column goes on as No. 3 (Jefferson St. 11.40, Sherman St. 11.46, Seymour 1.25, Galt 2.53, Chillicothe 3.38, Excelsior Springs 5.25, Kansas City 6.40 p.m.: Table 8). Up, No. 8',
 '(Table 8) arr. Sherman St. 3.16, Jefferson St. 3.22; No. 108 lve. Jefferson St. 3.30, Sherman St. 3.45 p.m. No. 197 ends at Sherman St. 10.00 a.m.',
 'The Seymour - Kansas City rows are No. 3 / No. 8 (Table 8): not entered. f stops on signal.']
write('milw_t010.csv', head, ST, T)
