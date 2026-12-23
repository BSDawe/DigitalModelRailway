import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
A=[('BU','Buffalo (Central Terminal)',0),('LS','Buffalo (Lord Street)',1.5),('EB','Ebenezer',6.7),('EL','Elma',12.9),('JR','Jamison Road',14.7),('EA','East Aurora',17.2),('BL','Blakeley',19.6),('SW','South Wales',22.0),('HO','Holland',26.7),('PR','Protection',30.3),('CH','Chaffee',32.9),('AR','Arcade',35.8),('DE','Delevan',38.9),('MA','Machias',44.5),('FR','Franklinville',49.7),('HI','Hinsdale',63.3),('OL','Olean',70.3),('ED','Eldred',84.4),('PA','Port Allegany',96.7),('EM','Emporium',121.1)]
s='''574 d p|10.00 >EA 32 >FR 11.17 >OL 51 >PA 12.26 f11
570 d a|8.45 >EA 9.18 >AR 44 >MA 57 05 >OL 37 55 15 04'''
s=s.replace('>PA 12.26 f11','>PA 12.26 f1.11').replace('37 55 15 04','37 55 11.15 12.04')
n='''575 d a|4.36 5.17 - 6.00 >FR 22 >CH f41 - 50 f55 - 05 >LS b33 55
571 d p|3.55 40 58 29 >FR 56 >AR 6.14 >EA 40 >BU 7.25'''
B=[('OC','Oil City',0),('RO','Rouseville',2.9),('PC','Petroleum Center',7.0),('MF','Miller Farm',11.4),('TI','Titusville',17.0),('HY','Hydetown',20.4),('TR','Tryonville',25.6),('CE','Centerville',27.8),('GL','Glynden',31.1),('SP','Spartansburg',35.0),('CO','Corry',44.5),('CL','Clymer',52.2),('SH','Sherman',64.1),('MA','Mayville (Chautauqua Lake)',73.6),('BR','Brocton',87.9),('DU','Dunkirk',96.4),('BU','Buffalo (Central Terminal)',138.7)]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 330 (Brendan's images, 22 Dec 2026): Table 157 (Buffalo - Emporium; south of there Table 151 has every stop) and Table 160 (Oil City - Corry - Buffalo), April 25, 1948. EASTERN STANDARD TIME.
# 574 runs on as 574-604 / 574-600; 575 and 571 come from Harrisburg (Table 151). 575 stops b at Lord Street on notice to discharge.
# Corry, with 581 / 580 to and from Emporium (Table 151). Pittsburgh - Oil City of Table 160 is 904 / 901 of Table 135.
# Brocton - Dunkirk - Buffalo: on the Pennsylvania's own track (in the traces).
# Connections at Buffalo to and from Toronto (the T.H.&B. pool trains) and Niagara Falls (N.Y.C.): on the map from their own tables.
'''
o=emit('t157s','157 Buffalo - Emporium',P(s,K(A)),A,False,{})[0]+emit('t157n','157 Emporium - Buffalo',P(n,K(R(A))),R(A),False,{})[0]
o+=emit('t160n','160 Oil City - Corry - Buffalo',P('980 d p|5.00 07 f17 f27 41 f48 f57 03 f09 16 37/57 10 f28 43 f07 19 9.35',K(B)),B,False,{})[0]+emit('t160s','160 Buffalo - Corry - Oil City',P('981 d a|5.25 6.29 f40 7.09 f25 45 00/25 41 f47 53 57 04 10 f22 f32 40 55',K(R(B))),R(B),False,{})[0]
open('timetables_prr/src/p330_tables157_160.txt','w').write(H+'\n'.join(o))
