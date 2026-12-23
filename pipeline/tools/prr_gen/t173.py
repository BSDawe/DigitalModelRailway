import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
from t170 import tz,R,K
L=[('PI','Pittsburgh (Penna. Station)',0),('CG','Carnegie',8.5),('ST','Steubenville',43.2),('MJ','Mingo Junction',46.3),('BD','Broadacre',57.7),('UN','Unionport',61.4),('JE','Jewett, O.',69.9),('SC','Scio',75.1),('BO','Bowerston',81.2),('DN','Dennison, O. (Uhrichsville)',90.5),('GN','Gnadenhutten',96.9),('PW','Port Washington',101.8),('NC','Newcomerstown',108.1),('WL','West Lafayette',115.8),('CS','Coshocton',122.4),('TR','Trinway',136.1),('FZ','Frazeysburg',141.9),('HN','Hanover',149.8),('NK','Newark, O. (Granville)',157.8),('HE','Heath',161.8),('OU','Outville',169.1),('PT','Pataskala',173.3),('SU','Summit',177.4),('BL','Black Lick',180.6),('CO','Columbus',190.9),('LO','London',216.0),('SO','South Charleston',226.9),('XE','Xenia',245.6),('DY','Dayton',261.6),('TW','Trotwood',268.9),('BV','Brookville',274.7),('WM','West Manchester',287.2),('EL','Eldorado',289.8),('NP','New Paris',297.6),('RI','Richmond',303.1),('CC','Cambridge City',318.5),('GF','Greenfield',350.6),('IN','Indianapolis',371.3),('GC','Greencastle',410.2),('BZ','Brazil',428.2),('TH','Terre Haute',443.3),('MA','Marshall, Ill.',461.6),('MV','Martinsville',472.3),('CY','Casey',478.7),('GP','Greenup',488.9),('JW','Jewett',493.5),('MO','Montrose',501.6),('TE','Teutopolis',507.0),('EF','Effingham',511.2),('AL','Altamont',522.8),('SE','St. Elmo',528.5),('AV','Avena',532.5),('BR','Brownstown',534.5),('VA','Vandalia',542.8),('HA','Hagarstown',546.8),('MG','Mulberry Grove',552.6),('SM','Smithboro',556.9),('GV','Greenville',560.9),('PO','Pocahontas',570.3),('PR','Pierron',574.5),('HI','Highland',579.7),('SJ','St. Jacob',584.6),('CV','Collinsville',597.3),('ES','East St. Louis',608.0),('SL','St. Louis',611.3)]
w='''31 d a|2.18 >CO 6.17 >DY 7.39 >RI 7.32 >IN 8.50 >TH 10.19 >EF 11.24 >ES b12.57 1.15
65 d a|2.31 >DN 4.49 >NK 6.01 >CO 46 >DY 8.10 >RI 8.07 >IN 9.25 >TH 10.50 >EF 11.55 >ES b1.32 50
67 d a|4.25 >ST f5.33 >DN f6.32 >NC f52 >CS 7.08 24 >NK 51 >CO 8.35 >DY 9.57 >RI 9.50 >IN 11.07 q58 >TH 12.37 >EF 1.49 >ES b3.22 40
3 d a|5.03 >CO n9.05 >DY n10.27 >RI n10.20 >IN n11.37 >TH n1.01 >SL 4.00
907 d p|>CO 2.10 a37 - 3.06 27/30 - f46 f01 >RI 3.25
267 d a|9.30 >ST 10.42 >JE 11.18 >DN 47 >NC 12.08 >CS 26 43 >NK 1.15 >CO 2.00/15 55 10 35
13 d p|1.45 >ST 2.55 c01 >DN 57 >CS 4.35 53 >NK 5.25 >CO 6.10/25 y57 y12 32 54/20 >RI 8.15/30 - p9.30 55/20 14 >TH 12.25 >EF 2.00 26 >GV 3.19 >HI 52 >CV 4.25 55 15
213 xsat p|>CO 6.49 f09 f21 43
155 d p|5.15 >ST 6.24 >SC 7.04 >DN 26 >NC 47 >CS 8.04 f20 >NK 48 >CO 9.32/45 >DY 11.06/25 >RI 11.15
203 d p|>XE 11.10 30/54 - t14 t29 >RI 11.53
33 d p|8.49 >ST j56 >CO 12.42 >DY 2.04 >RI 1.53 >IN 3.10 >TH 4.35 >EF 5.38 >ES b7.15 35
227 d p|10.45 >ST 12.06 >DN 1.10 >CS 50 >NK 2.45 >CO 3.35/00 >XE 5.15
41 d a|1.37 >CO 5.45 >XE p6.48'''.replace('>ST j56','>ST j9.56')
wr='''11 d p|>RI 3.30 >IN 4.55/20 >BZ 6.29 00 >EF 8.30 >VA f9.12 >ES 10.40 00
27 d a|>RI 4.45 p05 40 10/30 22 u42 20 - u57 u08 u23 - - f49 10 f32 f42 - - 08 >GV 39 f49 - 12.04 >CV 28 40 00'''
e='''4 d a|9.30 >TH n12.24 >GC y59 >IN n1.45 >RI n3.00 >DY n4.51 >CO n6.15 >PI n10.17
66 d a|10.00 a15 >EF 11.50 >TH 12.58 >IN 2.20/30 >RI 3.40 >DY 5.31 >CO 6.57 >NK 7.48 >TR f8.13 32 >DN 9.08 >ST 10.05 >PI 11.13
40 d p|>XE 6.51 >CO 7.50 >NK 8.37 >ST 10.43 >PI 11.50
908 d p|>RI 6.00 >DY 7.43/45 8.09 >LO b39 05
30 d p|12.30 a45 >TH 3.22 >IN 4.40/50 >RI 6.05 >DY 7.56 >CO 9.20 >NK 10.10 >ST t12.19 >PI 1.31
64 d p|1.00 a15 >EF y2.44 >TH 3.52 >IN 5.07 >RI 6.21 >DY 8.12 >CO 9.35 >NK 10.25 >CS z11.02 >DN 38 >ST e12.38 >PI 1.51
202 d a|>XE 1.10 >CO 2.10/25 >NK 3.20 >DN 4.38 >ST 5.45 >PI 7.00
26 d p|3.45 00 u15 - 36 - - 02 - - - 23 - - 40 49 19 - - - u46 02 16 f38 15 38 04 00/20 - - 11.31 - - - - - 1.44/10 b38 - - 3.50/25 50 f57 08 f16 f28 38 51 05 13 37 46 59 f07 f13 32 f47 56 06 f20 f28 44 00 10.04 25
32 d p|6.30 a45 >EF 8.20 >TH 9.30 >IN 10.50/00 >RI 12.10 >DY 2.01/05 >CO 3.30/45 >NK 4.30 >ST 6.43 >PI 7.55
204 d a|>RI 4.10 >WM 5.32 45 - 59/35 57
6 d a|12.27 42 >VA 1.43 >EF 2.40 >CY 3.13 >TH 4.15 42 >IN 6.00/45 >RI 8.00/10 >DY 9.59/20 49 12 27 59/30 >NK 1.20 >FZ 41 >CS 2.06 >NC 24 >DN 51 >ST 3.57 u51 10
206 xs a|>XE 11.10 b33 b47 12.15
222 d p|>XE 2.43 >LO f3.17 47/53 >NK 4.43 >TR 5.08 28 >NC 47 >DN 6.13 >SC 32 >ST 7.22 >PI 8.30
916 d p|11.00 15 >GV 59 >VA 12.22 >AL 46 20 >TH 2.55 >IN 4.35/05 u38 u28 49'''
e=e.replace('9.04 00/20','9.04 10.00/20').replace('9.59/20 49','9.59/20 49')
A=[('CO','Columbus',0),('PC','Plain City',17.7),('MC','Milford Centre',28.0),('UR','Urbana',47.0),('SP','St. Paris',58.0),('PQ','Piqua',73.1),('CV','Covington',79.3),('BF','Bradford',83.3),('GT','Gettysburg',87.1),('GR','Greenville',94.5),('NM','New Madison',104.8),('RI','Richmond',119.6)]
pw='''27 d a|2.20 >PQ u4.00 >GR 4.45 >RI 4.20
115 d a|8.45 >UR 9.52 >PQ 10.25 >BF 47
11 d p|1.45 >UR 2.42 >PQ 3.15 >GR 48 >RI 3.20
109 d p|11.50 >UR 1.00 >PQ 55'''
pe='''110 d a|>PQ 5.35 >UR 6.20 >CO 7.30
916 d a|7.10 >GR u9.00 >PQ 45 >UR 10.30 >CO 11.40
116 d p|>BF 4.10 >PQ 25 >UR 5.05 >CO 6.00
906 d p|6.40 >GR 8.18 >PQ 45 >UR 9.20 >CO 10.15'''
NM={'31':'Spirit of St. Louis','65':'The Jeffersonian','67':'The American','3':'The Sunshine Special','33':'The St. Louisan','41':'Cincinnati Limited','4':'The Sunshine Special','66':'The American','40':'Cincinnati Limited','30':'Spirit of St. Louis','64':'The Jeffersonian','32':'The St. Louisan','115':'The Ft. Hayes','109':'The Ohioan','110':'The Ohioan','116':'The Ft. Hayes'}
H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 333 and 334 (Brendan's images, 22 Dec 2026): Table 173, Pittsburgh - Columbus - Indianapolis - St. Louis, and Table 174, Columbus - Richmond via Piqua, April 25, 1948. EASTERN STANDARD TIME to New Paris / New Madison, CENTRAL STANDARD TIME from Richmond.
# 27 / 33: 27 from Columbus goes on from 33 (cars), 11 and 27 run Columbus - Richmond via Piqua and are given west of Richmond in t173r; 11 from Pittsburgh 9.10 a.m. (z), Steubenville 10.20, Dennison 11.23, Newark 12.44 p.m., Columbus 1.30 p.m.; 116 from Columbus is 66; 916 is St. Louis - Columbus, on to Pittsburgh as 6.
# 155 runs Pittsburgh - Richmond and is joined at Richmond and Indianapolis to 33 (11.24 p.m. - Indianapolis 12.35, 3.10 a.m.): "155-33". 213 (from 13 at Columbus) daily except Saturday; 206 (to 6) daily except Sunday; 203 / 204, 907 / 908 and the like connect with the Cincinnati trains at Xenia (their own table).
# Table 174a (Trinway - Zanesville): buses. Tables 175 (Waynesburg & Washington, narrow gauge) and 175a (Sandusky Branch): freight service only: nothing.
# Signs: a, b, c, e, j, n, p, q, t, u, v, y, z: stops for some passengers or some days only (p, u regular but not Sundays; y Saturdays only westward); f on signal.
'''
if __name__=='__main__':
    Q=tz
    o=Q(emit('t173w','173 Pittsburgh - Columbus - St. Louis',P(w,K(L)),L,False,NM)[0],'Richmond','C')
    o+=Q(emit('t173p','173 Pittsburgh - Columbus (No. 11)',P('11 d a|9.10 >ST z10.20 >DN z11.23 >NK z12.44 >CO 1.30',K(L)),L,False,{})[0],'Richmond','C')
    o+=Q(emit('t173q','173 Richmond - Indianapolis (No. 155)',P('155 d p|>RI 11.24 >IN 12.35',K(L)),L,False,{})[0],'Richmond','C','C')
    o+=Q(emit('t173r','173 Richmond - St. Louis',P(wr,K(L)),L,False,NM)[0],'Richmond','C','C')
    E2=[l for l in e.splitlines()]
    o+=Q(emit('t173e','173 St. Louis - Columbus - Pittsburgh',P(e,K(R(L))),R(L),False,NM)[0],'New Paris','E','C')
    o+=Q(emit('t174w','174 Columbus - Richmond via Piqua',P(pw,K(A)),A,False,NM)[0],'Richmond','C')
    o+=Q(emit('t174e','174 Richmond - Columbus via Piqua',P(pe,K(R(A))),R(A),False,NM)[0],'New Madison','E','C')
    open('timetables_prr/src/p333_334_tables173_174.txt','w').write(H+'\n'.join(o))
