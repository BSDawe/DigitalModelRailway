import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
L=[('HA','Harrisburg',0),('MV','Marysville',7.2),('PE','Perdix',9.7),('CO','Cove',10.7),('DU','Duncannon',14.8),('AQ','Aqueduct',18.0),('NP','Newport',27.4),('ML','Millerstown',32.7),('TH','Thompsontown',37.7),('TU','Tuscarora',43.0),('PR','Port Royal',46.2),('MI','Mifflin',49.0),('HW','Hawstone',55.9),('LE','Lewistown (State College)',60.6),('MC','McVeytown',72.5),('RY','Ryde',76.7),('NH','Newton Hamilton',82.5),('MU','Mount Union',85.1),('MP','Mapleton',88.4),('HU','Huntingdon',97.0),('PB','Petersburg',103.3),('BA','Barree',106.6),('TY','Tyrone',116.6),('BE','Bellwood',124.0),('AL','Altoona',130.8)]
w='''51 d a|2.00 >AL 4.22
61 d a|2.16 >AL d5.01
79 d a|2.51 >AL 5.18
623 ts a|4.45 59 - - 09 - 29 39 46 - 58 04 18 45 00 f05 12 25 35 00 09 15 40 53 05
13 d a|7.05 >DU 27 >NP 43 >MI 8.06 >LE 22 >MU 48 >HU 9.05 >TY 32 >AL 55
15 xs a|9.55 >DU 10.17 >NP 31 >PR 50 57 - 15 >MU 44 >HU 12.05 >TY 34 >AL 1.00
25 d a|10.44 >TY 12.50 >AL 1.17
19 d p|1.35 >DU 57 >NP 2.14 >MI 33 >LE 50 05 >MU 21 >HU 39 >TY 4.30 >AL 5.10
75 d p|2.00 >TY 4.14 >AL 41
33 d p|3.34 >AL 6.06
47 d p|3.51 >LE 5.00 >MU 26 >HU 42 >TY 6.08 >AL 33
607 xs p|4.05 17 f22 f24 31 f35 47 54 00 f08 12 16 - 30
5 d p|5.45 >LE 7.01 >AL 8.19
511 d p|>TY 8.10 >AL 35
77 d p|t6.25 >AL 8.50
49 d p|6.54 >AL 9.21
59 d p|t7.25 >AL 9.50
29 d p|u8.01 >AL u10.24
69 d p|8.28 >AL 10.56
41 d p|8.40 >AL 11.06
71 d p|9.05 >AL 11.35
31 d p|9.20 >AL 11.48
65 d p|t9.42 >AL 12.02
39 d p|u10.54 >AL u1.26
67 d p|11.20 >AL 1.43
23 d p|11.30 >LE 12.37 >HU 1.16 >TY 46 >AL 2.11
35 d a|1.00 >AL 3.30
37 d a|1.50 >AL 4.12'''
HW='''# Pennsylvania Railroad, Official Guide, May 1948, page 319 (Brendan's image, 22 Dec 2026): Table 103, Middle Division, Harrisburg - Altoona, April 25, 1948. EASTERN STANDARD TIME. Every stop: use these rows for the trains also in Table 13. Tables 105 and 106 (Roaring Spring, Clearfield branches): freight service only: nothing.
# 47 is the Pittsburgh section of The St. Louisan (33-47). 511 is the train from Bellefonte and Lock Haven (Table 111). 623 does not run July 5.
# Signs: d to discharge; t (sharp) for Pittsburgh and points west; u for west of Pittsburgh; f on signal.
'''
if __name__=='__main__':
    o=emit('t103w','103 Harrisburg - Altoona',P(w,K(L)),L,False,{})[0]
    open('timetables_prr/src/p319_table103w.txt','w').write(HW+'\n'.join(o))
    s='''48 d a|2.16 >HA 4.40
40 d a|2.30 >HA 4.53
68 d a|2.40 >HA 5.04
76 d a|z2.48 >HA z5.11
28 d a|d2.56 >HA d5.17
58 d a|3.24 >HA 5.46
30 d a|4.06 >HA 6.28
64 d a|4.29 >HA d6.51
608 xs a|>LE 5.23 - 40 47 f52 01 08 21 f36 44 f52 f55 02 17
42 d a|5.08 >HA 7.32
2 d a|5.26 >HU 6.09 >LE 48 >HA 8.00
14 d a|6.16 >TY 36 >HU 7.10 >MU 25 >LE 8.02 >HA 9.15
510 d a|8.30 - 50
32 d a|10.37 >HA 1.00
72 d a|10.55 >TY 11.15 >HU 41 >LE 12.19 >HA 1.32
54 d a|11.25 >HA 1.49
24 d p|1.40 - 2.03 f20 24 35 - 53 >LE 3.26 - 53 4.00 >NP 32 >DU 55 >HA 5.45
74 d p|3.40 >LE 4.58 >HA 6.07
46 d p|5.50 >TY 6.10 >HU 37 >MU 53 >LE 7.23 >MI 40 >HA 8.38
18 d p|9.27 >TY 56 >HU 10.23 >LE 11.03 >HA 12.21
16 d p|11.53 >TY 12.18 >HU 43 >LE 1.20 >HA 2.40
22 d a|12.15 >HA 2.50
60 d a|12.33 >HA 2.58
38 d a|12.40 >HA 3.06
36 d a|1.15 >HA 3.39
70 d a|1.25 >HA 3.49
66 d a|1.58 >HA 4.22'''
    G=[('HU','Huntingdon',0),('MD','Mt. Dallas',44.0),('LU','Lutzville',47.2),('BE','Bedford',52.0)]
    HE='''# Pennsylvania Railroad, Official Guide, May 1948, page 320 (Brendan's image, 22 Dec 2026): Table 103, Middle Division, Altoona - Harrisburg, and Table 107 (Mt. Dallas - Bedford), April 25, 1948. EASTERN STANDARD TIME.
# 510 goes on from Tyrone to Bellefonte and Lock Haven (Table 111). z = only to discharge from Pittsburgh and points west; d to discharge; f on signal.
# Table 107: Huntingdon - Mt. Dallas is the Huntingdon & Broad Top Mountain R.R.; the Pennsylvania's part is Mt. Dallas - Bedford, 8.0 miles (the 44 miles before it are approximate). The same trains, by the numbers printed.
'''
    o=emit('t103e','103 Altoona - Harrisburg',P(s,K(R(L))),R(L),False,{})[0]
    o+=emit('t107o','107 Huntingdon - Mt. Dallas - Bedford',P('776 xs a|9.00 f10.53 f11.04 18\n780 sun a|9.40 f11.19 f27 41',K(G)),G,False,{})[0]+emit('t107i','107 Bedford - Mt. Dallas - Huntingdon',P('777 xs p|12.35 f49 f00 2.49\n779 sun p|12.40 f54 f02 2.48',K(R(G))),R(G),False,{})[0]
    open('timetables_prr/src/p320_tables103e_107.txt','w').write(HE+'\n'.join(o))
    # page 321
    W=[('WB','Wilkes-Barre',0),('SW','South Wilkes-Barre',1.3),('NA','Nanticoke',7.0),('RE','Retreat',12.3),('MQ','Mocanaqua (Shickshinny)',16.8),('WA','Wapwallopen',21.8),('NE','Nescopeck (Berwick)',27.3),('CR','Creasy',32.3),('EB','East Bloomsburg (Bloomsburg)',39.6),('CA','Catawissa',43.0),('SD','South Danville (Danville)',52.1),('SU','Sunbury',64.0)]
    M=[('SU','Sunbury',-9),('NO','Northumberland',-7),('MO','Montandon',0),('LE','Lewisburg',1.6),('VI','Vicksburg',7.1),('MI','Mifflinburg',10.9),('SW','Swengel',15.4),('ML','Millmont',16.3),('GI','Glen Iron',19.7),('PA','Pardee',23.7),('WE','Weiker',24.9),('IN','Ingleby',34.0),('CO','Coburn',36.7),('RS','Rising Springs',43.5),('CH','Centre Hall',49.4),('LM','Lemont (State College)',58.4),('RO','Rockview',62.3),('PG','Pleasant Gap',64.0),('BE','Bellefonte',67.6)]
    M=[(k,m,d+9) for k,m,d in M]
    T=[('AL','Altoona',0),('TY','Tyrone',14.2),('PM','Port Matilda',28.0),('JU','Julian',35.6),('UN','Unionville',40.1),('MB','Milesburg (to Bellefonte)',45.0),('BE','Bellefonte',47.6),('M2','Milesburg',50.2),('HO','Howard',59.1),('EA','Eagleville',63.7),('MH','Mill Hall',70.7),('LH','Lock Haven',73.6)]
    o=emit('t108w','108 Wilkes-Barre - Sunbury',P('509 d a|8.50 - 11 20 30 f38 50 f58 12 18 37 05',K(W)),W,False,{})[0]+emit('t108e','108 Sunbury - Wilkes-Barre',P('512 d p|4.05 30 44 53 f04 18 f27 38 46 00 f10 14',K(R(W))),R(W),False,{})[0]
    o+=emit('t109w','109 Sunbury - Montandon - Bellefonte',P('589 sun a|6.20 f25 35 42 - 01 f10 f12 f19 f26 f29 f52 59 14 28 51 f59 f03 15\n587 xs a|6.05 f11 f22 32 f47 55 f04 07 15 f21 f25 f48 54 09 23 56 f04 f09 25',K(M)),M,False,{})[0]
    o+=emit('t109e','109 Bellefonte - Montandon - Sunbury',P('586 xs a|10.00 f11 f17 25 45 15 55 f01 f21 f24 f34 f44 f47 57 f05 20 25 f33 40\n588 sun a|10.10 f21 f25 36 f55 f20 f35 f41 f01 f05 f12 f20 f23 f33 f42 55 00 f08 13',K(R(M))),R(M),False,{})[0]
    o+=emit('t111e','111 Altoona - Tyrone - Bellefonte - Lock Haven',P('510 d a|8.30 50 10 19 27 36 9.42/9.48 - 10.12 37 11.12 18',K(T)),T,False,{})[0]+emit('t111w','111 Lock Haven - Bellefonte - Tyrone - Altoona',P('511 d p|6.12 18 29 38 51 6.59/7.08 - 26 33 43 10 35',K(R(T))),R(T),False,{})[0]
    HX='''# Pennsylvania Railroad, Official Guide, May 1948, page 321 (Brendan's image, 22 Dec 2026): Table 108 (the Wilkes-Barre - Sunbury part, 509 and 512), 109 (Sunbury - Montandon - Bellefonte), 111 (Tyrone - Lock Haven), April 25, 1948. EASTERN STANDARD TIME.
# Table 108's other trains: the D.L.&W.'s own Nos. 1702 / 1705 Scranton - Northumberland - Sunbury (on the map from its tables); Sunbury - Harrisburg - Pittsburgh and Sunbury - Williamsport - Lock Haven (501, 509, 570 and others) in the P.R.R.'s own tables of those divisions; the Laurel Line (L.&W.V.) Scranton - Wilkes-Barre 7.30 - 8.10 a.m. and 6.45 - 7.25 p.m.
# 510 and 511 go into Bellefonte and out again by Milesburg (reversing).
# Freight service only or bus: Tables 110 (Mount Carmel), 112 (Millersburg - Lykens, bus), 113 (Butler), 114 (Bedford Branch): nothing.
'''
    open('timetables_prr/src/p321_tables108_111.txt','w').write(HX+'\n'.join(o))
