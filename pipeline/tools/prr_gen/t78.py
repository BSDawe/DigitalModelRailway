import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
L=[('WI','Wilmington',0),('NC','New Castle',6.3),('BR','Bear',11.7),('KI','Kirkwood',16.4),('MP','Mt. Pleasant',20.6),('MI','Middletown',24.8),('TO','Townsend',29.0),('CL','Clayton (Smyrna)',36.8),('CW','Cheswold',42.4),('DO','Dover',47.6),('WY','Wyoming',50.7),('WO','Woodside',54.1),('VI','Viola',56.1),('FE','Felton',58.3),('HA','Harrington (Milford)',64.4),('FA','Farmington',68.1),('GR','Greenwood',72.4),('BV','Bridgeville',77.0),('CA','Cannon',79.9),('SE','Seaford',84.2),('LA','Laurel',90.4),('DE','Delmar',97.3),('SA','Salisbury',103.2),('FR','Fruitland',107.0),('ED','Eden',110.2),('PA','Princess Anne',116.3),('CO','Costen',124.6),('PO','Pocomoke',128.2),('BD','Beaver Dam',132.1),('NW','New Church',134.6),('LE','Lecato',137.6),('OH','Oak Hall',138.7),('MK','Makemie Park',140.0),('HW','Hallwood',142.3),('ME','Mears',144.0),('BL','Bloxom',146.1),('HO','Hopeton',147.8),('PK','Parksley',149.7),('GB','Green Bush',152.9),('TA','Tasley',155.3),('ON','Onley',157.0),('MF','Melfa',160.0),('KE','Keller',162.5),('PT','Painter',165.0),('BH','Belle Haven',167.9),('EX','Exmore',169.3),('NS','Nassawadox',173.6),('WE','Wierwood',174.9),('BI','Birdsnest',176.4),('MC','Machipongo',179.2),('EA','Eastville',183.3),('CB','Cobbs',186.2),('CH','Cheriton',187.7),('CC','Cape Charles',192.3)]
X.D['sm2']='Mon,Sun'
s='''451 xs 7.10a|WI 7.10 NC 7.23 BR 7.31 KI 7.38 MP 7.46 MI 7.55 TO 8.05 CL 8.20 CW 8.28 DO 8.39 WY 8.44 WO 8.51 VI 8.55 FE 8.59 HA 9.17 FA 9.22 GR 9.30 BV 9.38 CA f9.43 SE 10.15 LA 10.25 DE 10.38/10.45 SA 11.01 FR 11.08 ED 11.14 PA 11.24 CO f11.35 PO 11.45 BD f11.50 NW 11.55 LE 12.08 OH 12.12 MK 12.17 HW 12.21 ME 12.25 BL 12.30 HO 12.33 PK 12.41 GB 12.47 TA 12.57 ON 1.02 MF 1.07 KE 1.12 PT 1.18 BH f1.23 EX 1.30 NS 1.38 WE 1.42 BI 1.47 MC 1.53 EA 2.02 CB 2.08 CH 2.12 CC 2.25
461 sun 7.15a|WI 7.15 NC 7.25 MI f7.54 TO 8.04 CL 8.19 CW f8.25 DO 8.34 WY f8.38 VI f8.45 FE f8.49 HA 8.58 GR f9.07 BV f9.13 SE 9.25 LA 9.34 DE 9.45
455 d 10.50a|WI 10.50 MI 11.28 CL 11.47 DO 12.03 HA 12.26 BV 12.42 SE 12.53 LA 1.03 DE 1.13/1.20 SA 1.33 PA 1.50 PO 2.07 LE 2.18 PK 2.32 TA 2.43 ON d2.45 KE 2.53 EX 3.03 EA d3.20 CC 3.35
463 xs 3.50p|WI 3.50 NC 4.02 KI f4.17 MI 4.29 TO 4.37 CL 4.49 CW f4.56 DO 5.06 WY 5.12 WO f5.16 FE 5.23 HA 5.36 GR 5.45 BV 5.54 SE 6.06 LA 6.16 DE 6.26 SA 6.38
459 sm2 10.30p|WI 10.30 MI 11.13 SE 12.26 DE 12.42/12.49 SA 1.00 LE d1.37 TA 2.00 CC 2.45
469 d 12.01a|WI 12.01 MI 12.39 CL 12.58 DO 1.15 HA 1.41 BV 1.59 SE 2.16 LA 2.26 DE 2.36/2.43 SA 3.07 PA 3.31 PO 3.53 LE 4.11 HW 4.21 BL y4.27 PK 4.34 TA 4.48 KE 5.01 EX 5.13 EA 5.32 CC 5.56'''
n='''462 xs 5.20a|SA 5.20 DE 5.29 LA 5.37 SE 5.47 BV 5.57 GR 6.04 HA 6.15 FE 6.23 VI f6.27 WO f6.31 WY 6.36 DO 6.43 CW f6.49 CL 6.58 TO 7.07 MI 7.15 MP f7.22 KI f7.27 BR f7.36 NC 7.45 WI 7.54
454 d 1.40p|CC 1.40 EA 1.55 EX 2.13 KE 2.24 TA 2.36 PK 2.46 LE 3.00 PO 3.13 PA 3.29 SA 3.49 DE 3.59/4.06 LA 4.16 SE 4.29 BV d4.40 HA 4.56 DO 5.18 CL 5.31 TO h5.41 WI 6.30
D-16 xs 4.50p|DE 4.50 LA 5.00 SE 5.25 BV 5.36 GR 5.43 HA 6.10 FE 6.19 WY 6.32 DO 6.47 CL 7.28 TO f7.38 MI 7.50 WI 8.41
460 sun 6.15p|DE 6.15 LA 6.24 SE 6.34 BV 6.43 GR 6.50 HA 7.00 FE 7.07 WY f7.16 DO 7.24 CL 7.46 TO 7.55 MI 8.03 NC 8.27 WI 8.38
498 xs 6.10p|PA 6.10 SA 6.35 DE 6.50
450 xs 3.20p|CC 3.20 CH 3.39 CB 3.42 EA 3.49 MC 4.02 BI 4.08 WE f4.13 NS 4.18 EX 4.31 BH f4.35 PT 4.39 KE 4.49 MF 4.55 ON 5.00 TA 5.08 GB f5.13 PK 5.21 HO 5.25 BL 5.29 ME f5.32 HW 5.40 MK 5.45 OH 5.49 LE 6.01 NW 6.07 BD f6.12 PO 6.21 CO f6.26 PA 6.41 SA 7.17 DE 7.37/7.45 LA 7.57 SE 8.14 BV 8.27 HA 8.46 DO 9.12 CW f9.21 CL 9.32 MI 9.52 WI 10.32
468 d 11.25p|CC 11.25 EX 11.55 KE 12.05 TA 12.20 PK f12.30 LE f12.45 PO 12.59 PA 1.16 SA 1.37 DE 1.49/1.56 LA f2.07 SE 2.20 HA f2.48 DO f3.11 CL f3.27 MI f3.48 WI 4.25'''
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
NM={'455':'Del-Mar-Va Express','454':'Del-Mar-Va Express','469':'The Cavalier','468':'The Cavalier','459':'The Furlough'}
o=emit('t078s','78 Wilmington - Delmar - Cape Charles',s,L,False,NM)[0]+emit('t078n','78 Cape Charles - Delmar - Wilmington',n,R(L),False,NM)[0]
def T(key,title,out,inn,rows):
    global o
    L=[(k,m,d) for k,m,d in rows];ks=[x[0] for x in L]
    o+=emit(key+'o',title,P(out,ks),L,False,{})[0]+emit(key+'i',title+' (return)',P(inn,ks[::-1]),R(L),False,{})[0]
T('t080','80 Crisfield Branch: Princess Anne - Crisfield','499 xs a|11.34 05 20 45 20 50','498 xs p|4.30 35 07 20 35 10',[('PA','Princess Anne',0),('WE','Westover',5.5),('KI','Kingston',9.2),('MA','Marion',12.7),('PS','Pine Street (Crisfield)',18.6),('CR','Crisfield',19.2)])
T('t081','81 Delaware, Maryland and Virginia Branch: Harrington - Franklin City','487 xs a|9.35 45 57 05 13 34 45 00 11 19 35 41 46 06 19 32 f42 f47 58','486 xs p|1.30 f38 f43 53 06 21 f29 f34 47 56 01 10 f19 35 50 58 10 21 40',
 [('HA','Harrington (Milford)',0),('HO','Houston',4.3),('MI','Milford',8.3),('LC','Lincoln City',11.3),('EL','Ellendale',15.7),('GE','Georgetown',23.9),('ST','Stockley',28.4),('MB','Millsboro',32.9),('DA','Dagsboro',36.6),('FR','Frankford',38.8),('SE','Selbyville',43.0),('BI','Bishop',45.0),('SH','Showell',47.0),('BE','Berlin',52.0),('QU','Queponco',58.5),('SN','Snow Hill',65.7),('GI','Girdletree',71.5),('HU','Hursley',74.3),('FC','Franklin City',78.2)])
T('t083','83 Oxford Branch: Clayton - Easton - Oxford','''479 xs p|4.55 - f08 f15 f20 f25 f30 38 f44 f51 04
481 xs a|8.50 59 07 16 21 28 38 48 57 06 39 f52 59
483 sun a|8.20 29 f36 f45 f52 f58 07 17 25 f33 56 f09 15''','''478 xs a|>EA 5.39 f51 f57 04 f11 f18 f23 f28 f37 - 50
480 xs p|2.40 47 08 22 33 43 57 06 14 21 31 40 50
482 sun p|5.55 f03 18 f30 f38 46 54 f02 - f11 f20 - 35''',[('CL','Clayton (Smyrna)',0),('KE','Kenton',4.7),('HA','Hartly',9.6),('MA','Marydel',13.8),('HE','Henderson',16.6),('GO','Goldsboro',19.6),('GR','Greensboro',23.8),('RI','Ridgely',28.1),('QA','Queen Anne',32.3),('CO','Cordova',36.1),('EA','Easton',44.2),('TR','Trappe',50.5),('OX','Oxford',54.2)])
T('t084','84 Chestertown Branch: Townsend - Chestertown','471 xs a|8.25 f31 f37 19 f26 f32 39 f44 f48 f53 35','470 xs p|4.00 f16 f22 f28 36 f45 f55 05 f13 f17 35',[('TO','Townsend',0),('VA','Vandyke',3.8),('GO','Golt',5.9),('MA','Massey',9.2),('LA','Lambson',12.8),('BL','Black',15.1),('KE','Kennedyville',18.3),('SP','Still Pond',20.7),('LY','Lynch',22.2),('WO','Worton',24.4),('CH','Chestertown',29.4)])
T('t085','85 Cambridge Branch: Seaford - Cambridge','493 xs a|10.40 05 f13 23 32 41 f46 f52 f57 01\n495 sun a|9.30 47 f54 04 12 20 f25 f30 f35 38','492 d p|2.50 f52 f58 f03 08 15 30 f35 47 10',[('SE','Seaford',0),('FE','Federalsburg',9.7),('WI','Williamsburg',13.5),('HU','Hurlock',15.8),('EN','East New Market',19.9),('LI','Linkwood',24.3),('AI','Airey',27.0),('TH','Thompson',29.5),('WS','Washington Street (Cambridge)',32.1),('CA','Cambridge',32.8)])
H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 311 and 312 (Brendan's images, 22 Dec 2026): Tables 78 (Delmarva Division), 79 (Virginia Ferry Corporation), 80, 81, 83, 84, 85 (branches; 86, the Centreville Branch, freight service only: nothing), April 25, 1948. EASTERN STANDARD TIME.
# Philadelphia - Wilmington: 451, 461, 455, 463 and 462, 454, 460, 468 are in Table 75 (one train). 459 and 469 from Philadelphia 9.55 and 11.10 p.m., Wilmington 10.24 and 11.46; 469 New York 9.00 p.m. (Table 22). 450 on from Wilmington 10.55, Philadelphia (30th St.) 11.32, Broad Street 11.37 p.m. (d); D-16 on 9.06, Chester 9.21, 30th St. 9.38 p.m.
# 459 (The Furlough): Sundays, but Monday July 5 instead of July 4. No sign says that any train here does not run on July 5.
# D-16: a train by the diesel? printed so. h = stops week-days only (454 at Townsend); d to discharge; y to discharge from Wilmington and beyond and to receive for Cape Charles and beyond.
# The P.R.R.'s own steamer, Cape Charles - Old Point Comfort - Norfolk: Cape Charles 3.55 p.m. - Old Point Comfort 5.55 - Norfolk 6.50 p.m.; Cape Charles 6.55 a.m. - 8.55 - Norfolk 9.45 a.m.; Norfolk 10.20 a.m. - Old Point Comfort 11.20 - Cape Charles 1.20 p.m.; Norfolk 7.45 p.m. - 8.40 - Cape Charles 10.40 p.m.: daily. 24.0 and 36.0 miles.
# Table 79, Virginia Ferry Corporation, Cape Charles - Little Creek (bus to Norfolk), daily. Leave Cape Charles 3.00 (arr. 4.45), 5.45 (7.30), 7.15, 8.45, 10.15, 11.45 a.m., 1.15, 2.45, 4.15, 5.45, 7.15, 8.45, 10.15, 11.45 p.m.: 1 h 45 min each.
#   Leave Little Creek 3.30 a.m. (additional, no arrival printed), 5.00 (arr. 6.45), 6.30, 8.00, 9.30, 11.00 a.m., 12.30, 2.00, 3.30, 5.00, 6.30, 8.00, 9.30, 11.00 p.m.: 1 h 45 min each.
# 498 is one train, Crisfield 4.30 p.m. - Princess Anne 6.10 - Delmar 6.50.
'''
open('timetables_prr/src/p311_312_delmarva.txt','w').write(H.replace("D-16: a train by the diesel? printed so.","D-16 is printed so.")+'\n'.join(o))
