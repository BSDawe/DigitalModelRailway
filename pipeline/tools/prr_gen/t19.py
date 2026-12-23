# columns, top to bottom, -> rows
S=['0 New York (Penna. Station)','10.0 Newark','15.5 Elizabeth','32.7 New Brunswick','58.1 Trenton','85.9 North Philadelphia','91.4 Philadelphia (Broad St.)','90.5 Philadelphia (30th St.)','104.8 Chester','118.1 Wilmington','136.0 Elkton','150.3 Perryville','151.5 Havre de Grace','186.5 Baltimore (Penna. Station) ar','226.6 Washington (Union Station) ar']
D=dict
s=[
('431','Wed,Thu,Fri,Sat,Sun','1.00a a','. . . . . . 1.00 1.14 1.40 2.17 2.41 2.58 - 3.32 5.00'),
('449','Mon,Tue','2.05a a','. . . . . . 2.05 2.12 2.29 2.47 - - - 4.00 4.50'),
('101','daily','12.30a a','12.30 12.47 12.55 1.21 1.52 2.24 . 2.43 2.59 3.17 - - - 4.21 5.15'),
('107','daily','12.50a a','12.50 1.08 - 1.36 2.08 2.42 . - - 4.21 4.43 5.05 5.12 6.00 7.10'),
('103','Tue,Wed,Thu,Fri,Sat','12.55a a','12.55 - - - - - . - - - - - - 5.35 6.50'),
('119','daily','3.10a a','3.10 3.27 - - 4.19 4.56 . 5.18 - 5.57 - - - 7.05 8.00'),
('401','Tue,Wed,Thu,Fri,Sat','6.05a a','. . . . . . 6.05 6.09 6.26 6.45 7.04 7.23 7.29 8.15 9.00'),
('117','daily','5.30a a','5.30 5.44 - 6.06 6.31 7.01 . 7.11 - 7.40 - - - 8.40 9.20'),
('131','daily','6.30a a','6.30 6.45 - - 7.31 8.00 . 8.12 a8.27 8.45 9.08 9.25 - 10.02 10.45'),
('109','daily','7.30a a','7.30 7.45 - - 8.30 9.00 . 9.10 - 9.39 - - - 10.43 11.25'),
('169','daily','7.35a p','7.35 7.50 7.58 8.15 8.40 9.11 . 9.27 9.45 10.02 10.23 10.42 10.47 11.22 12.10'),
('111','daily','8.30a p','8.30 8.45 - - 9.31 10.00 . 10.11 - 10.45 - - - 11.48 12.30'),
('115','daily','9.30a p','9.30 9.45 - - 10.31 11.00 . 11.10 - 11.39 - - - 12.43 1.25'),
('121','daily','10.30a p','10.30 10.45 - - 11.31 12.01 . 12.10 - 12.39 - - - 1.42 2.25'),
('123','daily','11.30a p','11.30 11.45 - - 12.30 12.59 . 1.09 1.25 1.42 - - - 2.45 3.25'),
('125','daily','12.30p p','12.30 12.45 - c1.07 1.32 2.00 . 2.09 - 2.38 - - - 3.43 4.25'),
('175','daily','1.30p p','1.30 1.45 - - - 2.58 . 3.09 - 3.39 - - - 4.45 5.30'),
('129','daily','2.30p p','2.30 2.45 - - 3.32 4.02 . 4.12 4.29 4.44 - 5.15 - 5.50 6.30'),
('153','daily','3.30p p','3.30 c3.44 - - - 4.49 . 4.57 - 5.24 - - - 6.24 7.05'),
('177','daily','4.30p p','4.30 4.44 - - - 6.01 . 6.11 - 6.40 - - - 7.42 8.25'),
('429','exSat','6.40p p','. . . . . . . 6.40 6.58 7.17 7.36 7.53 7.56 8.35 9.25'),
('155','daily','5.30p p','5.30 5.45 - - 6.33 7.02 . 7.18 - 7.48 - - - 8.53 9.35'),
('137','daily','6.30p p','6.30 6.45 - - 7.32 8.00 . 8.10 - 8.40 - - - 9.42 10.25'),
('171','daily','6.55p p','6.55 t7.10 - - - 8.24 . 8.34 - 9.03 - - - 10.04 10.45'),
('143','daily','7.30p p','7.30 7.45 - - 8.29 8.57 . 9.07 9.23 9.38 - - - 10.40 11.20'),
('135','daily','8.30p a','8.30 8.46 - - 9.32 10.08 . 10.27 - 11.02 - o11.39 - 12.16 1.10'),
('141','daily','9.30p a','9.30 9.45 - - 10.37 11.11 . 11.22 11.38 11.55 - - - 12.57 1.45'),
('145','Sun,Mon','10.25p a','10.25 10.40 - - 11.28 11.58 . 12.10 12.28 12.45 1.05 1.21 - 2.13 3.00'),
('161','Mon,Sun','11.30p a','11.30 c11.44 - - - c1.03 . c1.12 1.28 1.44 - - - 2.54 3.35'),
]
N=['0 Washington (Union Station)','40.1 Baltimore (Penna. Station)','75.1 Havre de Grace','76.3 Perryville','90.6 Elkton','108.5 Wilmington','121.8 Chester','136 Philadelphia (30th St.) ar','137 Philadelphia (Broad St.) ar','140.7 North Philadelphia ar','168.5 Trenton ar','193.9 New Brunswick ar','211.1 Elizabeth ar','216.6 Newark ar','226.6 New York (Penna. Station) ar']
n=[
('440','Mon','12.35a a','12.35 1.31 2.09 2.16 2.37 2.59 - 3.38 3.43 . . . . . .'),
('400','Tue,Wed,Thu,Fri,Sat,Sun','1.30a a','1.30 2.45 3.24 3.42 4.09 5.00 - d5.41 5.45 . . . . . .'),
('108','daily','2.10a a','2.10 2.55 - - - 4.05 - 4.36 . 4.50 - - - 6.08 6.25'),
('Adv.118','daily','4.45a a','4.45 5.30 - - - 6.35 - d7.25 . d7.39 d8.10 - - d8.59 9.15'),
('116','daily','6.00a a','6.00 6.42 - - - 7.44 - 8.15 . 8.25 8.53 d9.17 - 9.40 9.55'),
('120','daily','7.00a a','7.00 7.43 - - - 8.45 - 9.15 . 9.25 9.53 - - 10.42 11.00'),
('124','daily','8.00a p','8.00 8.42 - - 9.29 9.48 10.04 10.23 . 10.33 11.01 d11.27 - 11.49 12.05'),
('174','daily','9.00a p','9.00 9.41 - - - 10.43 - 11.12 . 11.21 - - - 12.28 12.45'),
('126','daily','10.00a p','10.00 10.42 - 11.18 - 11.47 - 12.16 . 12.26 12.58 - - 1.43 2.00'),
('130','daily','11.00a p','11.00 11.43 - - 12.30 12.48 1.03 1.21 . 1.31 1.58 - - 2.43 3.00'),
('176','daily','12.00p p','12.00 12.42 - - - 1.44 - 2.13 . 2.22 - - - 3.29 3.45'),
('132','daily','1.00p p','1.00 1.43 - 2.18 - 2.50 - 3.18 . 3.33 4.01 - - 4.49 5.05'),
('170','daily','2.00p p','2.00 2.42 - - - 3.44 - 4.13 . 4.22 - - - 5.29 5.45'),
('152','daily','3.00p p','3.00 3.41 - - - 4.41 - 5.08 . 5.16 - - - 6.20 6.35'),
('168','daily','3.10p p','3.10 3.57 - - - 5.04 - 5.34 . 5.48 6.16 - - 7.03 7.20'),
('142','daily','4.00p p','4.00 4.45 - - - 5.47 6.02 6.19 . 6.29 6.58 - - 7.43 8.00'),
('154','daily','5.00p p','5.00 5.43 - - - 6.52 - 7.23 . 7.34 8.01 - - 8.48 9.05'),
('156','daily','6.00p p','6.00 6.43 - - - 7.46 - 8.15 . 8.25 8.52 - - 9.40 9.55'),
('100','Sun','7.00p p','7.00 7.42 8.15 8.19 8.35 8.57 9.12 9.29 . 9.39 10.06 10.30 10.47 10.55 11.10'),
('158','exSun','7.00p p','7.00 7.48 8.22 8.26 8.42 9.06 9.21 9.38 . 9.55 10.23 10.51 11.10 11.18 11.35'),
('198','Sun','8.00p p','8.00 8.41 - - - 9.42 - 10.10 . 10.20 10.48 - - 11.33 11.50'),
('160','exSun','8.00p a','8.00 8.51 - - - 10.00 - 10.30 . 10.44 11.13 11.36 - 11.59 12.15'),
('150','daily','9.00p a','9.00 9.43 - - - 10.50 11.05 11.22 . 11.35 12.02 - - 12.47 1.05'),
('172','daily','10.00p a','10.00 10.43 - - - 11.46 - 12.18 . 12.27 12.55 - - 1.41 1.58'),
('102','daily','11.59p a','11.59 12.55 - - - 2.04 2.23 2.42 . 2.56 3.26 3.53 - 4.25 4.50'),
]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 287 (Brendan's images, 22 Dec 2026): Table 19, New York - Philadelphia - Baltimore - Washington, April 25, 1948. EASTERN STANDARD TIME. "For Express Service between New York, Philadelphia, Baltimore, Washington and Richmond, see following page" (288).
# The Hudson Terminal and Jersey City (Exchange Place) rows are Hudson & Manhattan trains connecting at Newark: not entered (the H.&M. is a railway of its own).
# Days in the target week (Monday July 5 - Sunday July 11): 431 (daily ex Mon., not July 6) Wed. - Sun.; 449 (Mondays, also July 6) Mon., Tue.; 103 and 401 (h: ex Sun. and July 5) Tue. - Sat.; 145 (Sundays, also July 5) Mon., Sun.; 161 (Monday July 5 instead of July 4) Mon., Sun.
# Signs kept with the times: a stops Sat. and Sun. only; c to receive; d to discharge; o ex Sun.; t to receive for points south of Philadelphia. 103: No Coaches; only New York, Baltimore and Washington are printed. 108: its Washington - Philadelphia sleeping car reaches Broad Street at 5.35 a.m. (s), not a train time of 108.
# 30th Street has no printed mileage (90.5 is Claude's). Adv. 118 = "Advance" 118.
'''
def tab(key,title,R,C,o):
    o.append('@table %s %s'%(key,title));o.append('@cols '+' '.join(c[0] for c in C));o.append('@days '+' '.join(c[1] for c in C))
    o.append('@start '+' '.join(c[2].split()[0] for c in C));o.append('@end '+' '.join(c[2].split()[1] for c in C));o.append('@section A E')
    g=[c[3].split() for c in C]
    for c,x in zip(C,g): assert len(x)==len(R),(c[0],len(x))
    idx=range(len(R))
    if key.endswith('s'): idx=[*range(6),7,*range(8,15)]; idx=[0,1,2,3,4,5,6,7]+list(range(8,15))
    for i in idx:
        m,nm=R[i].split(' ',1); o.append('%s | %s | %s'%(m,nm,' '.join(x[i] for x in g)))
    o.append('')
o=[H.rstrip()];tab('t019s','19 New York - Washington',S,s,o);tab('t019n','19 Washington - New York',N,n,o)
open('timetables_prr/src/p287_table19.txt','w').write('\n'.join(o))
