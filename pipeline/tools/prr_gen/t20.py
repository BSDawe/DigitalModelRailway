S=['0 New York (Penna. Station)','10.0 Newark','15.5 Elizabeth','58.1 Trenton','85.9 North Philadelphia','90.5 Philadelphia (30th St.) ar','91.4 Philadelphia (Broad St.)','90.5 Philadelphia (30th St.)','104.8 Chester','118.1 Wilmington','186.5 Baltimore (Penna. Station) ar','186.5 Baltimore (Penna. Station) lv','226.6 Washington (Union Station) ar','226.6 Washington (R.F.&P.) lv','234.8 Alexandria','281 Fredericksburg','342 Richmond (Main Street, S.A.L.) ar','342 Richmond (Broad Street, R.F.&P.) ar']
s=[
('431','Wed,Thu,Fri,Sat,Sun','1.00a a','. . . . . . 1.00 1.14 1.40 2.17 3.32 4.07 5.00 5.35 5.53 6.58 . 8.15'),
('449','Mon,Tue','2.05a a','. . . . . . 2.05 2.12 2.29 2.47 4.00 4.00 4.50 5.35 5.53 6.58 . 8.15'),
('101','daily','12.30a a','12.30 12.47 12.55 1.52 2.24 2.33 . 2.43 2.59 3.17 4.21 4.30 5.15 5.35 5.53 6.58 . 8.15'),
('103','Tue,Wed,Thu,Fri,Sat','12.55a a','12.55 - - - - - . - - - 5.35 5.50 6.50 7.45 8.05 9.30 . 11.05'),
('119','daily','3.10a a','3.10 3.27 - 4.19 4.56 5.05 . 5.18 - 5.57 7.05 7.12 8.00 8.45 9.03 10.08 11.40 .'),
('117','daily','5.30a p','5.30 5.44 - 6.31 7.01 7.11 . 7.11 - 7.40 8.40 8.40 9.20 10.25 10.43 11.48 . 1.05'),
('109','daily','7.30a a','7.30 7.45 - 8.30 9.00 9.10 . 9.10 - 9.39 10.43 10.43 11.25 . . . . .'),
('115','daily','9.30a p','9.30 9.45 - 10.31 11.00 11.10 . 11.10 - 11.39 12.43 12.43 1.25 . . . . .'),
('127','daily','11.05a p','u11.05 u11.20 - u12.08 u12.41 u12.51 . u12.58 - u1.35 u2.37 u2.50 u3.30 4.00 4.18 5.19 6.45 .'),
('125','daily','12.30p p','12.30 12.45 - 1.32 2.00 2.09 . 2.09 - 2.38 3.43 3.43 4.25 . . . . .'),
('197','daily','12.45p p','u12.45 u1.00 - u1.49 u2.19 u2.30 . u2.30 - u3.00 u4.04 u4.04 u4.45 5.10 - t6.29 7.54 .'),
('195','daily','1.20p p','u1.20 u1.35 - u2.23 u2.51 u3.02 . u3.02 - u3.33 u4.40 u4.40 u5.20 5.50 - - . 8.20'),
('113','daily','1.45p p','x1.45 x2.00 - x2.47 x3.19 x3.29 . x3.29 - x4.00 x5.08 x5.08 x5.50 x6.10 - - y8.57 .'),
('149','daily','1.50p p','u1.50 u2.05 - u2.52 u3.25 u3.35 . u3.38 - u4.10 u5.13 u5.19 u6.00 . . . . .'),
('105','daily','2.35p p','u2.35 u2.49 - u3.38 u4.09 u4.19 . u4.22 - u4.51 u6.02 u6.02 u6.45 7.05 - - . 9.35'),
('133','daily','2.50p p','u2.50 u3.05 - u3.54 u4.22 u4.32 . u4.32 - u5.07 u6.08 u6.08 u6.50 7.15 - - . 9.45'),
('133b','daily','2.50p p','u2.50 u3.05 - u3.54 u4.22 u4.32 . u4.32 - u5.07 u6.08 u6.08 u6.50 7.30 7.48 8.53 . 10.10'),
('153','daily','3.30p p','3.30 c3.44 - - 4.49 4.57 . 4.57 - 5.24 6.24 6.24 7.05 8.00 8.18 9.23 10.55 .'),
('157','daily','4.35p p','u4.35 u4.51 - u5.47 u6.14 u6.23 . u6.23 - u6.52 u7.53 u7.53 u8.35 . . . . .'),
('137','daily','6.30p p','6.30 6.45 - 7.32 8.00 8.10 . 8.10 - 8.40 9.42 9.42 10.25 . . . . .'),
('139','daily','6.35p p','u6.35 u6.50 - u7.38 u8.07 u8.16 . u8.23 - u8.54 u9.55 u10.10 u11.00 . . . . .'),
('143','daily','7.30p a','7.30 7.45 - 8.29 8.57 9.07 . 9.07 9.23 9.38 10.40 10.40 11.20 12.05 12.23 1.28 3.00 .'),
('141','daily','9.30p a','9.30 9.45 - 10.37 11.11 11.22 . 11.22 11.38 11.55 12.57 1.03 1.45 2.20 2.38 3.55 . 5.25'),
]
N=['0 Richmond (Broad Street, R.F.&P.) lv','0 Richmond (Main Street, S.A.L.) lv','61 Fredericksburg','107 Alexandria','115.4 Washington (R.F.&P.) ar','115.4 Washington (Union Station)','155.5 Baltimore (Penna. Station) ar','155.5 Baltimore (Penna. Station)','223.9 Wilmington ar','237.2 Chester','251.5 Philadelphia (30th St.) ar','252 Philadelphia (Broad St.) ar','251.5 Philadelphia (30th St.) lv','256.1 North Philadelphia ar','283.9 Trenton ar','326.5 Elizabeth ar','332 Newark ar','342 New York (Penna. Station) ar']
W='. . . . . '
n=[
('Adv.118','daily','1.15a a','. 1.15 2.41 - 4.05 4.45 5.30 5.30 6.35 - d7.25 . d7.29 d7.39 d8.10 - d8.59 9.15'),
('118','daily','4.55a a',W+'v4.55 v5.40 v5.40 v6.49 - v7.25 . v7.29 v7.39 v8.10 - v8.59 v9.15'),
('114','daily','3.25a a','. r3.25 - - p6.10 p6.30 p7.13 p7.13 p8.14 - p8.47 . p8.51 p9.01 p9.29 - p10.14 p10.30'),
('104','daily','3.55a a','3.55 . - - 6.25 v6.45 v7.27 v7.27 v8.29 - v9.07 . v9.11 v9.21 v9.48 - v10.37 v10.55'),
('122','daily','4.25a a','4.25 . 5.40 6.48 7.10 v7.30 v8.15 v8.15 v9.16 - v9.48 . v9.51 v10.01 v10.27 v11.05 v11.14 v11.30'),
('194','daily','5.35a p','5.35 . 6.44 - 8.05 v8.40 v9.22 v9.22 v10.24 - v10.55 . v10.55 v11.05 v11.33 - v12.18 v12.35'),
('174','daily','5.45a p','. 5.45 7.12 - 8.40 9.00 9.41 9.41 10.43 - 11.12 . 11.12 11.21 - - 12.28 12.45'),
('148','daily','9.35a p',W+'v9.35 v10.17 v10.17 v11.18 - v11.48 . v11.48 v11.59 v12.27 - v1.14 v1.30'),
('196','daily','6.45a p','. 6.45 - - 9.25 v9.50 v10.32 v10.32 v11.33 - v12.05 . v12.05 v12.15 v12.45 - v1.34 v1.50'),
('106','daily','7.40a p','7.40 . - - 10.10 v10.30 v11.12 v11.12 v12.13 - v12.45 . v12.45 v12.55 v1.23 - v2.13 v2.30'),
('2d176','daily','8.40a p','. 8.40 10.07 - 11.30 v12.00 v12.42 v12.42 v1.44 - v2.13 . v2.13 v2.22 - - v3.29 v3.45'),
('132','daily','1.00p p',W+'1.00 1.43 1.43 2.47 - 3.18 . 3.23 3.33 4.01 - 4.49 5.05'),
('152','daily','12.20p p','12.20 . 1.24 2.15 2.35 3.00 3.41 3.41 4.41 - 5.08 . 5.08 5.16 - - 6.20 6.35'),
('154','daily','1.30p p','1.30 . 2.40 - 4.05 5.00 5.43 5.43 6.44 - 7.23 . 7.25 7.34 8.01 - 8.48 9.05'),
('100','Sun','7.00p p',W+'7.00 7.42 7.42 8.54 9.12 9.29 . 9.29 9.39 10.06 10.47 10.55 11.10'),
('158','exSun','7.00p p',W+'7.00 7.48 7.48 9.01 9.21 9.38 . 9.44 9.55 10.23 11.10 11.18 11.35'),
('198','Sun','5.15p p','5.15 . 6.19 7.13 7.35 8.00 8.41 8.41 9.41 - 10.10 . 10.10 10.20 10.48 - 11.33 11.50'),
('160','exSun','5.15p a','5.15 . 6.19 7.13 7.35 8.00 8.40 8.51 9.54 - 10.30 . 10.35 10.44 11.13 - 11.59 12.15'),
('172','daily','6.15p a','. 6.15 7.56 9.18 9.40 10.00 10.43 10.43 11.45 - 12.18 . 12.18 12.27 12.55 - 1.41 1.58'),
('102','daily','8.30p a','8.30 . 9.45 10.48 11.10 11.59 12.44 12.55 2.01 2.23 2.42 . 2.46 2.56 3.26 - 4.25 4.50'),
('110','daily','10.10p a','10.10 . 11.28 - 1.05 v1.45 v2.28 v2.38 v3.45 - v4.22 . v4.30 v4.40 v5.09 - v6.01 v6.20'),
('108','daily','10.10p a','10.10 . 11.28 - 1.05 2.10 2.55 2.55 4.02 - 4.36 . 4.41 4.50 - - 6.08 6.25'),
]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 288 (Brendan's images, 22 Dec 2026): Table 20, Express Service New York - Philadelphia - Baltimore - Washington - Richmond, April 25, 1948. EASTERN STANDARD TIME.
# Miles south of Washington are Claude's approximations (none printed). Washington - Richmond is the R.F.&P. (Broad Street) and the S.A.L. from Richmond (Main Street): those trains belong to the R.F.&P. / S.A.L. / A.C.L. tables; here for the joins at Washington. Times there under a Pennsylvania number are connecting or through cars.
# Trains only for passengers to or from beyond Washington (signs u, v; p, x beyond Richmond; r, y Columbia and beyond) are those of the southern railways: 127, 197, 195, 113, 149, 105, 133, 157, 139; 118, 114, 104, 122, 194, 148, 196, 106, 2d 176, 110. COLOUR RULE: a train that goes on to another railway bears that railway's colour the whole way. Which is whose (names) from Table 11 / 14 and pages 289 - 291 (car service, not sent).
# 133 is printed twice, one Pennsylvania train with two trains south of Washington (7.15 and 7.30 p.m.): 133b is the second. 194 and 108 are also printed twice, the second column from Washington only (194) or without Richmond (108): the same times.
# Hudson Terminal and Exchange Place rows (Hudson & Manhattan) not entered. Days in the target week as in Table 19.
'''
def tab(key,title,R,C,o):
    o.append('@table %s %s'%(key,title));o.append('@cols '+' '.join(c[0] for c in C));o.append('@days '+' '.join(c[1] for c in C))
    o.append('@start '+' '.join(c[2].split()[0] for c in C));o.append('@end '+' '.join(c[2].split()[1] for c in C));o.append('@section A E')
    g=[c[3].split() for c in C]
    for c,x in zip(C,g): assert len(x)==len(R),(c[0],len(x))
    for i in range(len(R)):
        m,nm=R[i].split(' ',1); o.append('%s | %s | %s'%(m,nm,' '.join(x[i] for x in g)))
    o.append('')
o=[H.rstrip()];tab('t020s','20 New York - Washington - Richmond',S,s,o);tab('t020n','20 Richmond - Washington - New York',N,n,o)
open('timetables_prr/src/p288_table20.txt','w').write('\n'.join(o))
