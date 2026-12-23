import sys;sys.path.insert(0,'tools')
import prr_t22 as X
from prr_t22 import emit
X.OPT|={'PB','SP'}
A=[('MW','Philadelphia (Market Street Wharf)',0),('CA','Camden',1.0),('BW','Broadway (Camden)',1.6),('WM','West Merchantville',5.1),('ME','Merchantville',5.7),('PE','Pensauken',6.6),('MS','Maple Shade',8.2),('LE','Lenola',9.3),('WO','West Moorestown',10.8),('MO','Moorestown',11.4),('SA','Stanwick Avenue (Moorestown)',12.1),('HA','Hartford',14.1),('MA','Masonville',15.4),('HP','Hainesport',17.9),('MH','Mt. Holly',19.7),('SM','Smithville',22.2),('EW','Ewansville',23.1),('BI','Birmingham',24.3),('PB','Pemberton',25.8),('SP','South Pemberton',25.8),('NL','New Lisbon',29.0),('BM','Browns Mills',31.2),('UP','Upton',34.6),('WH','Whitings',42.8),('KG','Keswick Grove',44.6),('TR','Toms River',52.3),('BE','Beachwood',52.9),('PI','Pine Beach',54.3),('OG','Ocean Gate',55.9),('BP','Barnegat Pier',57.4)]
s='''991 sun 6.40a|MW 6.40 CA 6.48 BW 6.51 ME f7.00 MO f7.10 MH 7.23 BI f7.30 SP f7.32 NL f7.39 UP f7.48 WH f8.01 KG f8.04 TR 8.20 BE f8.23 PI f8.27 OG f8.42 BP 8.45
993 xs 8.25a|MW 8.25 CA 8.33 BW 8.36 ME 8.48 MS f8.53 WO 9.01 MO 9.05 MA f9.15 MH 9.27 SM 9.32 BI 9.37 SP 9.40 NL f9.47 BM f9.51 UP f9.57 WH 10.10 KG f10.13 TR 10.29 BE f10.32 PI f10.35 OG f10.50 BP 10.53
977 sat 11.40a|MW 11.40 CA 11.50 BW 11.53 WM 12.02 ME 12.04 PE f12.07 MS 12.10 LE 12.13 WO 12.17 MO 12.19 SA 12.22 HA 12.26 MA 12.30 HP 12.34 MH 12.39 SM f12.44 EW f12.46 BI f12.49 PB 12.53
979 sat 12.35p|MW 12.35 CA 12.43 BW 12.46 WM f12.53 ME 12.55 PE f12.58 MS 1.01 LE 1.04 WO 1.08 MO 1.11 SA 1.14 HA 1.18 MA 1.22 HP 1.26 MH 1.31 SM f1.36 EW f1.38 BI f1.41 PB 1.46
997 xs 3.10p|MW 3.10 CA 3.23 BW 3.26 ME 3.38 MS f3.43 LE f3.46 WO 3.50 MO 3.54 SA f3.56 HA f4.00 MA f4.04 HP f4.08 MH 4.14 SM f4.19 EW f4.22 BI 4.25 SP 4.28 NL f4.35 BM f4.39 UP f4.45 WH 4.57 KG f5.00 TR 5.14 BE f5.17 PI f5.20 OG f5.23 BP 5.25
983 mf 4.10p|MW 4.10 CA 4.20 BW 4.23 WM 4.30 ME 4.32 PE 4.34 MS 4.37 LE 4.40 WO 4.44 MO 4.46 SA 4.49 HA 4.53 MA 4.57 HP 5.01 MH 5.06 SM f5.11 EW f5.13 BI f5.16 PB 5.21
987 xs 4.35p|MW 4.35 CA 4.43 BW 4.46 WM 4.53 ME 4.55 PE 4.57 MS 5.00 LE 5.03 WO 5.07 MO 5.09 SA 5.12 HA 5.16 MA 5.20 HP 5.24 MH 5.29 SM f5.34 EW f5.36 BI f5.39 PB 5.44
989 mf 5.05p|MW 5.05 CA 5.14 BW 5.17 WM 5.24 ME 5.26 PE 5.28 MS 5.31 LE 5.34 WO 5.38 MO 5.40 SA 5.43 HA f5.47 MA f5.51 HP f5.55 MH 6.00 SM f6.05 EW f6.07 BI f6.10 PB 6.15'''
n='''980 xs 5.11a|PB 5.11 BI f5.16 EW f5.19 SM f5.22 MH 5.27 HP f5.31 MA f5.35 HA 5.38 SA 5.43 MO 5.45 WO 5.47 LE 5.50 MS 5.53 PE f5.56 ME 5.59 WM 6.01 BW 6.09 CA 6.12 MW 6.20
982 xs 5.47a|PB 5.47 BI f5.52 EW f5.55 SM f5.58 MH 6.03 HP 6.07 MA 6.11 HA 6.14 SA 6.19 MO 6.21 WO 6.22 LE 6.26 MS 6.29 PE 6.32 ME 6.35 WM 6.37 BW 6.45 CA 6.48 MW 6.55
984 xs 6.15a|PB 6.15 BI f6.20 EW f6.23 SM f6.26 MH 6.31 HP 6.35 MA 6.39 HA 6.42 SA 6.47 MO 6.49 WO 6.51 LE 6.55 MS 6.58 ME 7.02 WM f7.04 BW 7.12 CA 7.15 MW 7.25
988 xs 6.46a|BP 6.46 OG f6.49 PI f6.52 BE f6.55 TR 6.58 KG f7.11 WH 7.14 UP f7.26 BM f7.32 NL f7.36 SP f7.43 BI 7.46 EW f7.49 SM f7.52 MH 7.57 SA f8.08 MO 8.11 WO 8.14 LE f8.17 MS f8.20 ME 8.25 BW 8.34 CA 8.37 MW 8.45
992 xs 2.10p|BP 2.10 OG f2.12 PI f2.15 BE f2.18 TR 2.21 KG f2.37 WH 2.43 UP f2.55 BM f3.01 NL f3.05 SP 3.12 BI 3.17 SM f3.21 MH 3.35 MA f3.42 HA f3.45 MO 3.58 WO 4.01 LE f4.05 MS f4.09 ME 4.16 BW 4.25 CA 4.28 MW 4.35
996 sun 5.00p|BP 5.00 OG f5.03 PI f5.09 BE f5.12 TR 5.22 KG f5.33 WH f5.37 UP f5.49 NL f5.58 SP f6.05 BI f6.08 MH 6.15 MO f6.29 ME 6.39 BW 6.49 CA 6.53 MW 7.00'''
fix=lambda t,a,b:t.replace(a+' ',b+' ')
def R(L):
    m=max(x[2] for x in L); return [(k,nm,m-d) for k,nm,d in L[::-1]]
H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 300 and 301 (Brendan's images, 22 Dec 2026): Tables 32, 33 and 34, April 25, 1948. EASTERN STANDARD TIME. Table 37 (Kinkora Branch) is freight service only: nothing.
# Table 32: "Schedule effective April 25 to June 26, inclusive": the July schedule is not in this Guide; used as the nearest. The buses Toms River - Island Heights / Seaside Park - Point Pleasant are left out. The wharf at Market Street, Philadelphia, is the P.R.R. ferry's: Philadelphia - Camden across the Delaware is a boat (8 - 10 minutes).
# Table 33: trains to and from Philadelphia, Broad Street run by Frankford Junction and the Delair bridge; those to and from Market Street Wharf by Camden (boat). 2566 and 2571 do not run June 14 to September 7: left out. The Trenton - New York rows are connecting trains except for 1070 - 1080, which are in Table 22 (Trenton leaving times there).
# p = discharges (receives) passengers from (for) Bordentown, Palmyra and intermediate points only; z on Saturday...: 1070 at Haddonfield, "will not stop July 5 or September 6".
'''
T=lambda t:t.replace('TR ','TM ')
A2=[(('TM' if k=='TR' else k),nm,d) for k,nm,d in A]
o=emit('t032e','32 Philadelphia - Pemberton - Toms River - Barnegat Pier',T(s),A2,False,{})[0]+emit('t032w','32 Barnegat Pier - Toms River - Pemberton - Philadelphia',T(n),R(A2),False,{})[0]
X.OPT|={'BS','TH','NP','FJ','MW','CA','BW','PV','AC','HF','DA'}
B=[('BS','Philadelphia (Broad St.)',-6),('TH','Philadelphia (30th St.)',-5.1),('NP','North Philadelphia',-.5),('FJ','Frankford Junction',2.7),('MW','Philadelphia (Market Street Wharf)',0),('CA','Camden',1),('BW','Broadway (Camden)',1.6),('PV','Pavonia',3.3),('AC','Atlantic City',-49),('HF','Haddonfield',3),('DA','Delair',5.9),('PM','Palmyra',8.6),('RT','Riverton',9.2),('CB','Cambridge',11.9),('RS','Riverside',12.7),('DL','Delanco',13.3),('PK','Perkins',14.6),('BV','Beverly',15.6),('EP','Edgewater Park',16.5),('BU','Burlington',18.8),('EB','East Burlington',19.3),('FL','Florence',23.3),('RO','Roebling',24.2),('FI','Fieldsboro',27.0),('BO','Bordentown',28.0),('LS','Trenton (Lalor St.)',32.7),('TB','Trenton (Broad St.)',33.4),('T1','Trenton',34.1)]
s='''2552 ts 4.50a|MW 4.50 CA 5.03 BW 5.06 PV 5.10 DA f5.14 PM 5.20 RT 5.22 RS 5.28 DL 5.31 BV 5.36 EP 5.38 BU 5.45 EB 5.48 FL f5.54 RO 5.57 BO 6.08 LS f6.16 TB 6.18 T1 6.20
2554 ts 6.10a|MW 6.10 CA 6.18 BW 6.21 PV f6.25 DA f6.29 PM 6.34 RT 6.37 RS 6.45 DL 6.48 BV 6.55 EP 6.57 BU 7.04 EB 7.07 FL f7.13 RO 7.16 BO 7.24 TB 7.33 T1 7.35
1070 xs 8.15a|AC 8.15 HF z9.07 BU 9.33 T1 9.56
2590 sat 11.25a|BS 11.25 TH 11.29 NP 11.38 FJ f11.43 PM 11.57 RT 11.59 RS 12.04 DL 12.06 PK f12.08 BV 12.11 EP f12.13 BU 12.17 FL f12.26 RO f12.29 BO 12.35 T1 p12.45
2560 sat 12.20p|MW 12.20 CA 12.28 BW 12.31 PV f12.36 DA 12.40 PM 12.46 RT 12.48 RS 12.54 DL 12.56 BV 1.00 EP f1.02 BU 1.06 EB 1.09 RO 1.15 FI f1.19 BO 1.22 TB f1.31 T1 1.33
1072 ts 2.00p|AC 2.00 BU 3.16 T1 3.38
2592 tf 3.48p|BS 3.48 TH 3.52 NP 4.01 FJ 4.06 PM 4.20 RT 4.22 CB f4.26 RS 4.28 DL 4.31 BV 4.35 EP 4.37 BU 4.41 RO 4.50 BO 4.56 TB p5.05 T1 p5.07
2568 tf 4.10p|MW 4.10 CA 4.18 BW 4.21 PV f4.25 DA 4.29 PM 4.34 RT 4.37 RS 4.43 DL 4.46 PK f4.48 BV 4.52 EP 4.55 BU 4.59 FL 5.08 RO 5.11 FI f5.15 BO 5.19 TB f5.29 T1 5.31
2594 tf 4.20p|BS 4.20 TH 4.24 NP 4.35 FJ f4.40 PM 4.54 RT 4.57 CB f5.01 RS 5.04 DL 5.07 PK f5.09 BV 5.12 EP 5.14 BU 5.18 FL f5.27 RO f5.29 BO 5.35 T1 p5.45
1078 sj 4.00p|AC 4.00 BU 5.18 T1 5.42
2570 ts 4.50p|MW 4.50 CA 4.58 BW 5.01 DA 5.08 PM 5.15 RT 5.18 RS 5.26 DL 5.29 PK f5.31 BV 5.34 EP 5.36 BU 5.40 FL b5.52 RO 5.54 BO 6.02 T1 6.12
1080 sj 6.20p|AC 6.20 BU 7.39 T1 8.02
2582 ts 9.30p|MW 9.30 CA 9.38 BW 9.41 PV f9.46 DA f9.50 PM 9.54 RT 9.56 RS 10.02 DL 10.04 PK f10.06 BV 10.09 EP f10.11 BU 10.15 FL f10.24 RO 10.26 BO 10.32 T1 10.42'''
n='''2557 ts 4.37a|T1 4.37 BO 4.46 FI f4.48 RO 4.52 FL f4.54 BU 5.02 EP f5.06 BV 5.08 DL 5.15 RS 5.18 RT 5.24 PM 5.27 DA 5.33 PV 5.38 BW 5.43 CA 5.46 MW 5.55
2559 ts 5.30a|T1 5.30 TB f5.32 BO 5.40 RO 5.46 BU 5.57 EP f6.01 BV 6.04 PK f6.06 DL 6.09 RS 6.11 RT 6.16 PM 6.18 DA 6.24 PV 6.28 BW 6.33 CA 6.36 MW 6.45
2591 tf 5.50a|T1 p5.50 BO 5.59 RO 6.05 FL f6.07 BU 6.17 EP f6.21 BV 6.23 DL 6.27 RS 6.29 RT 6.34 PM 6.37 FJ f6.50 NP 6.56 TH 7.06 BS 7.10
2561 ts 6.00a|T1 6.00 TB 6.02 LS f6.04 BO 6.13 RO 6.19 FL f6.21 BU 6.31 EP 6.35 BV 6.38 DL 6.42 RS 6.47 RT 6.53 PM 6.56 DA f7.01 BW 7.09 CA 7.12 MW 7.20
2593 ts 6.29a|T1 p6.29 TB f6.31 BO 6.39 RO f6.45 BU 6.54 EP f6.58 BV 7.00 DL 7.04 RS 7.06 CB f7.07 RT 7.12 PM 7.15 FJ f7.28 NP 7.33 TH 7.43 BS 7.47
1073 d 10.24a|T1 10.24 BU 10.46 HF 11.12 AC 12.05
2569 sat 11.20a|T1 11.20 TB 11.22 BO 11.30 RO 11.36 FL f11.38 BU 11.47 BV 11.52 DL f11.56 RS 11.59 RT 12.04 PM 12.07 PV f12.14 BW 12.19 CA 12.22 MW 12.35
1075 sat 1.19p|T1 1.19 BU 1.41 AC 3.00
1077 xs 3.16p|T1 3.16 BU 3.38 HF 4.11 AC 5.04
2577 ts 4.18p|T1 4.18 TB 4.20 LS f4.22 BO 4.31 RO 4.39 FL f4.41 BU 4.54 EP f4.58 BV 5.00 DL 5.04 RS 5.12 RT 5.17 PM 5.21 DA f5.26 PV f5.30 BW 5.35 CA 5.38 MW 5.45
1079 fri 6.46p|T1 6.46 BU 7.08 AC 8.25'''
o+=emit('t033e','33 Philadelphia - Camden - Burlington - Trenton',s,B,False,{})[0]
m2=[(k,nm,34.1-d) for k,nm,d in B]
main=m2[10:][::-1]; tail=[m2[7],m2[6],m2[5],m2[4],m2[3],m2[2],m2[1],m2[0],m2[9],m2[8]]
o+=emit('t033w','33 Trenton - Burlington - Camden - Philadelphia',n,main+tail,False,{})[0]
C=[('NY','New York (Penna. Station)',0),('NK','Newark',10.0),('EL','Elizabeth',15.5),('RA','Rahway',20.8),('WO','Woodbridge',24.5),('PA','Perth Amboy',28.0),('OB','Old Bridge',37.2),('ES','East Spotswood',38.1),('SW','Spotswood',39.4),('OC','Outcalt',40.3),('HE','Helmetta',41.6),('JB','Jamesburg',43.4),('MJ','Monmouth Junction',49.0),('T1','Trenton',64.7)]
s='''805 ts 7.17a|JB 7.17 MJ 7.26 T1 7.46
2507 sat 11.50a|NY 11.50 NK 12.04 EL 12.13 RA 12.22 WO 12.31 PA 12.38 OB 12.51 ES f12.53 SW 12.55 OC f12.57 HE 1.00 JB 1.10 T1 1.37
2509 mf 4.20p|NY 4.20 NK 4.36 EL 4.45 RA 4.55 WO 5.03 PA 5.10 OB 5.25 ES f5.27 SW 5.30 OC f5.32 HE 5.36 JB 6.08 T1 6.35
815 ts 6.55p|JB 6.55 MJ 7.04 T1 7.24
835 sj 7.52p|JB 7.52 T1 8.20'''
n='''2500 xs 4.25a|T1 4.25 JB 5.15 HE 5.19 OC f5.21 SW 5.24 ES f5.26 OB 5.31 PA 5.49 WO 5.56 RA 6.07 EL 6.19 NK 6.29 NY 6.45
832 sj 8.00a|T1 8.00 JB 8.27
822 sat 12.40p|T1 12.40 MJ 12.58 JB 1.07
814 ts 2.00p|T1 2.00 MJ 2.20 JB 2.29
812 tf 4.18p|T1 4.18 MJ 4.37 JB 4.46'''
H+='''# Table 34: New York - Trenton by Perth Amboy and Jamesburg (the old Camden & Amboy, South Amboy - Jamesburg - Monmouth Junction).
'''
o+=emit('t034s','34 New York - Jamesburg - Trenton',s,C,False,{})[0]+emit('t034n','34 Trenton - Jamesburg - New York',n,R(C),False,{})[0]
open('timetables_prr/src/p300_301_tables32_33_34.txt','w').write(H+'\n'.join(o))
