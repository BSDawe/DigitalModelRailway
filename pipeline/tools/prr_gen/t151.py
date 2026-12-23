import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
L=[('HA','Harrisburg',0),('DA','Dauphin',8.9),('HX','Halifax',21.2),('ML','Millersburg',27.0),('DL','Dalmatia',37.0),('HE','Herndon',41.9),('SU','Sunbury',53.4),('NO','Northumberland',55.3),('MO','Montandon',62.1),('MI','Milton',65.9),('WT','Watsontown',70.4),('DW','Dewart',72.6),('MG','Montgomery',77.0),('MU','Muncy',80.9),('WI','Williamsport',93.3),('JS','Jersey Shore',104.9),('MC','McElhattan',113.0),('LH','Lock Haven',117.8),('FA','Farrandsville',123.4),('HY','Hyner',139.2),('NB','North Bend',142.5),('RE','Renovo',145.8),('SH','Shintown',148.7),('WP','Westport',151.6),('KE','Keating',158.2),('SI','Sinnemahoning',170.1),('DR','Driftwood',173.1),('SR','Sterling Run',182.5),('EM','Emporium',191.0)]
X.D['s5']='Mon,Sun'
w='''575 d p|11.38 >SU 12.51 >WI 1.42/57 >LH 2.36 >RE 3.16/32 >EM 4.32
581 d p|11.00 >ML 36 >SU 12.13 >MI 30 >WI 1.09/29 >LH 2.05 >RE 40/03 >EM 4.04
525 s5 p|8.54 >HX f9.22 30 >SU 10.04 >MO 14 21 f27 - f36 f44 11.10
527 ts p|7.44 >HX f8.12 20 >SU 54 >MO 9.04 11 f17 - f26 f34 00
511 d p|>WI 5.40 f55 - 12
501 xs p|2.20 f34 51 05 19 27 55 01 11 24 34 f39 50 58 17
571 d a|10.50 >HX g11.18 25 >SU 12.00 >MI 18 >MU 37 >WI 56/10 33 - 56 >RE 2.36/43 >WP f52 e00 f13 f18 >EM 43
503 xs a|4.05 >ML 49 04 13 52 59 07 23 30 f35 46 56 20
579 sun a|4.00 >ML 44 >SU 5.36 52 01 11 19 f23 35 44 07/30 53 05 19 f29 f53 58 05
577 xs a|3.20 >SU 4.34 >MI 55 >WI 5.32/55 17 28 40 f50 f10 15 27'''
e='''580 d p|11.03 >RE 12.15/40 >LH 1.15 >WI 50/30 >MI 3.14 >SU 48 >HA 4.58
574 d a|f1.11 >RE 2.16/24 >LH 3.00 >WI 34/46 >SU 4.39 >HA 5.50
526 xs a|>WI 5.40 58 f03 - 14 22 29 - 44 >ML 7.17 f27 >HA 54
500 xs a|>WI 10.10 28 35 - 46 54 01 13 25 40 49 03 12 30 50
510 d a|>LH 11.20 28 40 01
570 d p|12.12 f23 f37 - - f05 e11 19/23 >LH 2.00 >JS 15 34/47 f06 >MI 26 >SU 47 >ML 4.20 >HA 5.00
578 d p|>RE 5.36 42 47 f07 29 38 50 10/50 08 16 23 30 40 f47 58 24 41 f49 06 f17 >HA 50'''
G=[('EM','Emporium',191.0),('SM','St. Marys',212.7),('DG','Daguscahonda',218.0),('RI','Ridgway',223.1),('JB','Johnsonburg',230.8),('WL','Wilcox',237.3),('SG','Sergeant',242.1),('KA','Kane',246.3),('LU','Ludlow',255.5),('SF','Sheffield',261.9),('CL','Clarendon',268.4),('WA','Warren',275.3),('IR','Irvineton',280.9),('YO','Youngsville',283.7),('PF','Pittsfield',286.9),('GA','Garland',291.0),('SC','Spring Creek',297.0),('CO','Corry',303.9),('EG','Elgin',309.5),('UC','Union City',314.9),('WF','Waterford',322.6),('ER','Erie',340.3)]
w2='''581 d a|4.04 46 - 16 36 n48 - 15 f30 43 - 16 - f33 >CO 8.05/17 - 35 50 30
973 sun p|4.00 37 f44 54 09 20 f28 44 00 11 f20 36 f55 f00 f05 f11 f20 40/50 f58 06 f17 45
971 xs p|3.55 32 f40 58 13 24 f32 54 16 25 f35 03 f16 f21 f26 f32 f52 05/25 f38 50 f05 45'''
e2='''580 d p|6.00 - 42 - 00/08 >YO f7.44 - 18 - 42 - 13 - h28 39 56 - 15 03
970 d a|6.00 f35 50 f57 05/25 f36 f45 f52 01 07 30 f45 01 13 35 f43 56 11 30 f39 54 30'''
C=[('WI','Williamsport',93.3),('TR','Trout Run',106.5),('RA','Ralston',117.0),('RB','Roaring Branch',121.1),('CA','Canton',131.3),('CW','Cowley',138.2),('TY','Troy',143.5),('CX','Columbia Cross Roads',148.1),('EL','Elmira',168.1),('HH','Horseheads',173.4),('MF','Montour Falls',186.4),('WG','Watkins Glen',189.7),('RS','Rock Stream',195.9),('GL','Glenora',198.1),('ST','Starkey',200.6),('HI','Himrod',204.6),('PY','Penn Yan',212.2),('BE','Benton',216.2),('BL','Bellona',218.1),('HL','Hall',222.0),('SN','Stanley',224.6),('CN','Canandaigua',236.4)]
w3='''595 d a|3.05 - f44 - 12 - 34 - 15/24 36 58 08 - - f32 f40 58 - - f15 20 50
597 xs p|2.55 16 f32 f38 56 f07 19 27 01/09 19 40 52 f04 f08 17 f25 50 - f59 04 10 35'''
e3='''596 xs p|8.55 f15 f19 - - 37 - f53 - - 12 18 f44 55/20 - 08 - 34 - f59 - 47
598 sun p|9.10 f29 f34 - - 51 - f07 - - 26 32 f57 08/18 - 01 - 21 - f44 - 25
594 xs a|7.55 17 22 f27 f32 44 f56 04 f09 f14 26 33 55 05/20 55 05 f24 47 f05 f13 31 05'''
if __name__=='__main__':
    H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 327 and 328 (Brendan's images, 22 Dec 2026): Table 151 (Harrisburg - Williamsport - Emporium - Erie) and Table 155 (Harrisburg - Williamsport - Elmira - Canandaigua), April 25, 1948. EASTERN STANDARD TIME. Written by tools/prr_gen/t151.py.
# Harrisburg - Williamsport is printed in both tables, the same times; Dauphin, Dalmatia and Herndon are from 155.
# New York, Philadelphia, Washington and Pittsburgh rows: the trains and connections of Tables 90, 93 and 103 (581 and 580, 527 and 526 run Philadelphia - Harrisburg there; 571, 575 and 574 from and to Washington, 503 likewise, by Tables 76 / 90).
# 061 / 060 Harrisburg - Millersburg: buses (the black triangle): left out.
# Emporium - Buffalo (its own table to come): 575 Emporium 4.32 a.m. - Olean 6.00 - Buffalo 7.55; 571 3.43 p.m. - 5.29 - 7.25; 574 Buffalo 10.00 p.m. - Olean 11.51 - Emporium f1.11; 570 Buffalo 8.45 a.m. - 10.37 - 12.12.
# Corry - Oil City (its own table to come): from 581 at 8.25 a.m., Oil City 9.55; Oil City 5.00 p.m. - Corry 6.37 to 580.
# Canandaigua: New York Central connections to and from Rochester, Buffalo and Niagara Falls.
# 510 / 511 run on west of Lock Haven by Table 111. 971 / 973 continue 571 from Emporium; 970 continues as 570. 595 continues 575 and 597 571 from Williamsport; 596 / 598 run into 580 (596 arrives Williamsport daily except Monday, 598 Mondays), 594 into 570.
# Days: 525 also runs July 5; 527 does not. Signs: e (the black dot) on signal Sundays only; f on signal; g (g and the natural sign) Saturdays and Sundays only; h, n on signal for passengers to or from beyond Corry or Renovo.
'''
    o=emit('t151w','151 Harrisburg - Williamsport - Emporium',P(w,K(L)),L,False,{'527':'The Susquehannock'})[0]+emit('t151e','151 Emporium - Williamsport - Harrisburg',P(e,K(R(L))),R(L),False,{'526':'The Susquehannock'})[0]
    o+=emit('t151x','151 Emporium - Erie',P(w2,K(G)),G,False,{})[0]+emit('t151y','151 Erie - Emporium',P(e2,K(R(G))),R(G),False,{})[0]
    o+=emit('t155w','155 Williamsport - Elmira - Canandaigua',P(w3,K(C)),C,False,{})[0]+emit('t155e','155 Canandaigua - Elmira - Williamsport',P(e3,K(R(C))),R(C),False,{})[0]
    open('timetables_prr/src/p327_328_tables151_155.txt','w').write(H+'\n'.join(o))
