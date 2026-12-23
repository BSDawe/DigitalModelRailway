import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
A=[('PI','Pittsburgh (Penna. Station)',0),('SY','Shadyside',3.2),('RO','Roup',3.7),('EL','East Liberty',4.6),('NA','Nadine',8.7),('SC','Sandy Creek',9.9),('VE','Verona',11.4),('ED','Edgewater',12.0),('OA','Oakmont',12.2),('HU','Hulton',12.8),('BL',"Black's Run",14.0),('BK','Barking',16.3),('LF',"Logan's Ferry",17.5),('PS','Parnassus',18.5),('NK','New Kensington',19.2),('AR','Arnold',20.0),('EC','Edgecliff',23.2),('BB','Braeburn',23.9),('MK','McKean',26.7),('GF',"Garver's Ferry",28.2),('KJ','Kiskiminetas Junction',29.8),('SH','Schenley',30.2),('AL','Aladdin',30.9),('GO','Godfrey',33.1),('JO','Johnetta',34.2),('KE','Kelly',35.9),('LG','Logansport',37.8),('RS','Rosston',40.3),('FC','Ford City',42.0),('MV','Manorville',43.4),('KI','Kittanning',45.6),('MG','Mosgrove',50.6),('TE','Templeton',54.7),('MA','Mahoning',55.8),('HK','Hooks',58.0),('RI','Rimerton',60.6),('RB','Red Bank',64.5),('PH','Phillipston',67.1),('EB','East Brady',69.9),('SF','Sarah Furnace',67.7),('WM','West Monterey',73.9),('PL','Parkers Landing',78.5),('FX','Foxburg',81.2),('EM','Emlenton',85.0),('RK','Rockland',91.4),('KD','Kennerdell',98.2),('FR','Franklin',112.2),('OC','Oil City',121.6)]
X.OPT|={'PH','EB'}
n='''932 tf a|5.15 - - 28 - - 47 - 52 54 - f00 f03 06 17 27 f31 35 - f43 47 50 53
904 d a|9.10 - - 22 - - 38 - 42 - - s49 - - 06 - - 14 - 21 25 28 f30 - - f38 f41 - 51 f54 10 - 22 f25 f28 f33 39 - - f50 01 12 22 29 f37 47 26 45
938 sat p|12.10 - - 20 f30 - 36 38 40 42 - f48 f50 52 55 58 - 05 - f12 15 18
936 tf p|3.20 28 - 31 f40 - 47 49 51 53 - 59 02 06 10 12 - 18 f21 25 29 32
912 xs p|4.20 28 30 33 f41 - 49 51 54 56 - 02 05 09 16 19 - 25 - 31 35 38 f41 f44 f46 49 f52 f55 02 - 15 f22 29 32 - f39 48 01 10
934 tf p|4.52 00 02 04 f13 f16 19 21 23 25 - f32 34 36 38'''
s='''937 ts a|>SH 5.23 26 30 - - - - 48 - - - - - 00 - 03 - f08 18 - - 30
931 tf a|>NK 6.20 22 24 26 f29 33 35 37 39 - f45 58 00 02 10
913 xs a|>EB 4.45 55 06 f12 - f20 23 f30 41 - 49 f53 58 f01 - - 11 16 20 24 f29 34 f36 41 45 47 50 f53 - f58 01 04 06 - - 23 25 27 35
933 tf p|>AL 3.10 12 15 f18 - 26 - - 38 - - - - - 49 f51 53 - - 09 - 12 20
935 tf p|>KJ 4.10 f13 - 20 f22 26 32 34 f36 f38 - - 45 - 48 - - 05 - - 15
901 d p|3.45 05 f38 f50 01 11 18 26 f38 - - 56 f02 f06 f11 f14 f20 39 - 56 f00 f03 f06 - - f15 17 21 f25 - f31 - f37 46 f48 f52 f55 - - 02 - f05 - - 23 - - 35'''
B=[('PI','Pittsburgh (Penna. Station)',0),('SY','Shadyside',3.2),('RO','Roup',3.7),('EL','East Liberty',4.6),('AS','Aspinwall',7.7),('BL','Blawnox',9.8),('GL','Glenover',10.7),('HF','Hulton Ferry',12.7),('HA','Harmarville',13.2),('CH','Cheswick',15.2),('CO','Colfax',16.5),('SP','Springdale',17.3),('WK','West New Kensington',18.9),('GM','Glassmere',19.9),('CR','Creighton',20.5),('WT','West Tarentum',21.4),('TA','Tarentum',22.1),('BR','Brackenridge',23.2),('NA','Natrona',24.1),('FR','Freeport',28.9),('KJ','Kiskiminetas Junction',30.2),('SH','Schenley',30.6),('AL','Aladdin',31.3),('BA','Bagdad',32.7),('LE','Leechburg',35.3),('HP','Hyde Park',36.6),('VA','Vandergrift',40.6),('WA','West Apollo',43.3),('AP','Apollo',44.7)]
X.OPT|={'SH','AL'} 
n2='''922 ts a|4.45 - 55 57 f05 11 - - - 23 f26 31 f34 36 41 f43 54 00 05 21 d35 d39 41
924 ts p|2.40 48 50 53 03 08 - - f14 20 f22 25 28 31 34 f37 42 46 50 02 05
926 tf p|3.45 53 55 57 06 10 f13 f16 18 23 f25 28 31 f33 f35 f37 40 43 46 55 58 00
942 xs p|4.45 53 55 57 06 10 12 - f16 21 f23 26 - - 32 34 38 42 45 53 59 - - f05 11 f15 23 f30 37'''
s2='''941 xs a|5.10 - 22 28 32 f39 - - 45 48 56 59 02 f04 f06 f08 f11 15 18 21 f25 - - 32 38 50 52 54 02
921 ts a|>KJ 6.24 26 34 37 40 42 45 f47 f50 53 56 59 f03 - f07 10 17 26 28 30 38
923 ts p|>AL 3.40 42 45 50 59 05 11 f13 17 20 f23 28 f31 36 f40 - - 51 57 08 - - 18'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 326 (Brendan's images, 22 Dec 2026): Table 135 (Conemaugh Division, Pittsburgh - Oil City, the Allegheny Valley line) and Table 141 (Pittsburgh - Apollo by the west bank), April 25, 1948. EASTERN STANDARD TIME.
# Days: the black dot = will not run July 5; the black square = daily except Saturday and Sunday; k Saturday only. s stops Sundays only.
# Phillipston and East Brady are on a branch from Red Bank (912 and 913 only). 943, Apollo - Avonmore - Blairsville - Torrance: freight service only.
'''
o=emit('t135n','135 Pittsburgh - Oil City',P(n,K(A)),A,False,{})[0]+emit('t135s','135 Oil City - Pittsburgh',P(s,K(R(A))),R(A),False,{})[0]+emit('t141n','141 Pittsburgh - Apollo',P(n2,K(B)),B,False,{})[0]+emit('t141s','141 Apollo - Pittsburgh',P(s2,K(R(B))),R(B),False,{})[0]
open('timetables_prr/src/p326_tables135_141.txt','w').write(H.replace(' 943, Apollo',' Apollo')+'\n'.join(o))
