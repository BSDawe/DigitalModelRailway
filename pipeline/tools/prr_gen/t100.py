import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
A=[('HA','Harrisburg',0),('ME','Mechanicsburg',8.0),('NK','New Kingston',11.8),('CA','Carlisle',18.3),('GR','Greason',23.6),('NE','Newville',30.0),('OA','Oakville',34.0),('SH','Shippensburg',40.6),('SC','Scotland',47.1),('CH','Chambersburg',51.6),('MA','Marion',57.5),('GC','Greencastle (Waynesboro)',62.5),('MV','Maugansville',69.6),('HG','Hagerstown',73.3)]
B=[('HG','Hagerstown',73.3),('WS','Williamsport Station',79.9),('FW','Falling Waters',84.5),('BE','Bedington',87.3),('BK','Berkeley',89.3),('MB','Martinsburg',93.2),('TA','Tablers',97.8),('IN','Inwood',101.1),('BH','Bunker Hill',102.9),('RI','Ridgeway',105.6),('CB','Clearbrook',108.7),('WI','Winchester',115.3)]
w='''645 d p|11.45 59 - 15 - 32 - 49 - 05 - f34 - 55
643 mf p|4.14 31 f39 53 04 14 20 35 48 55
637 sat p|12.05 21 f29 43 54 04 10 25 38 45
639 xs a|5.45 12 22 48 59 10 15 30 42 50 18 40 53 15'''
e='''638 d a|1.45 - 01 - 14 - 40 - - - 13 - 31 50
640 xs a|>CH 5.05 f13 24 f34 39 f50 01 f12 19 35
644 xs p|4.30 37 51 59 09 33 47 00 07 20 40 52 08 30'''
o=emit('t100w','100 Harrisburg - Hagerstown',P(w,K(A)),A,False,{})[0]+emit('t100e','100 Hagerstown - Harrisburg',P(e,K(R(A))),R(A),False,{})[0]
o+=emit('t100b','100 Hagerstown - Winchester',P('647 ts a|8.20 35 46 52 59 07 f17 37 44 50 57 20',K(B)),B,False,{})[0]+emit('t100c','100 Winchester - Hagerstown',P('648 ts p|4.00 17 f23 29 38 f44 55 14 24 31 43 00',K(R(B))),R(B),False,{})[0]
C=[('LA','Lancaster',0),('MO','Mountville',7.2),('CO','Columbia',11.6),('WR','Wrightsville',12.8),('ST','Strickler',14.7),('HE','Hellam',17.7),('YO','York',24.7)]
w='''551 xs a|8.50 00 10 14 f19 f24 38
559 sun a|10.05 - 25 29 f34 f39 53
553 xs p|1.35 45 55 59 f04 f09 23
555 xs p|5.38 - 58 02 f06 f11 26
561 sun p|5.55 - 15 19 f24 f29 43
557 xs p|9.03 - 23 27 f32 f37 51
565 sun p|10.24 - 44 48 f53 f58 12'''
e='''550 d a|6.22 f26 f31 36 50 - 10
552 xs p|12.33 f47 f51 56 01 11 21
556 xs p|4.15 f30 f34 39 43 - 03
560 sun p|4.47 f01 f05 10 15 - 35
558 xs p|7.50 f03 f07 12 18 - 38
564 sun p|8.30 f44 f49 54 58 - 18'''
F=[('YO','York',0),('SG','Spring Grove',10.1),('HN','Hanover',18.6),('LI','Littlestown',25.7),('KI','Kingsdale',27.7),('TA','Taneytown',33.4),('KE','Keymar',38.8),('LD','Ladiesburg',41.1),('NM','New Midway',43.0),('LG','Le Gore',44.2),('WO','Woodsboro',45.3),('WA','Walkersville',49.7),('FR','Frederick',55.7)]
o2=emit('t102w','102 Lancaster - Columbia - York',P(w,K(C)),C,False,{})[0]+emit('t102e','102 York - Columbia - Lancaster',P(e,K(R(C))),R(C),False,{})[0]
o2+=emit('t102f','102 York - Frederick',P('563 xs a|7.25 46 12 44 f52 02 15 f22 f27 31 35 47 02',K(F)),F,False,{})[0]+emit('t102g','102 Frederick - York',P('566 xs p|12.00 12 22 26 30 33 40 52 04 15 31 10 35',K(R(F))),R(F),False,{})[0]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 318 (Brendan's image, 22 Dec 2026): Table 100 (Harrisburg - Hagerstown - Winchester) and Table 102 (Lancaster - York - Frederick), April 25, 1948. EASTERN STANDARD TIME.
# 645 and 638 are the through trains with the Norfolk & Western (Hagerstown - Roanoke): Hagerstown leaves N.&W. 2.05 a.m., arrives from it 1.37 a.m.; 639 meets 9.45 a.m., 644 from 2.50 p.m. The N.&W. rows wait for its own tables.
# 643 Monday - Friday, 637 Saturday only. 647 and 648 do not run July 5.
# Table 101 (South Penn Branch, Chambersburg - Mercersburg): trains only at the opening and closing of Mercersburg Academy: nothing. Table 101a (Chambersburg - Waynesboro): freight only (a taxi from Greencastle).
# 550 as printed: York 6.22, Hellam f6.26 (7 miles in 4 minutes): York 6.12 meant, by the other trains' time; Table 93 prints 6.22 too.
# Table 102's trains to York are the connections of Table 93. Miles from Lancaster and from York are worked out from the printed ones.
'''
open('timetables_prr/src/p318_tables100_102.txt','w').write(H+'\n'.join(o+o2))
