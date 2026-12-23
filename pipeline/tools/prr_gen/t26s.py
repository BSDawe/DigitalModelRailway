import sys;sys.path.insert(0,'tools')
from prr_t22 import emit
A=[('NY','New York (Penna. Station)',0),('JC','Jersey City (Exchange Place)',1.0),('NK','Newark',10.0),('SS','Newark (South Street)',11.0),('NE','North Elizabeth',14.4),('EL','Elizabeth',15.5),('SE','South Elizabeth',16.1),('LI','Linden',18.7),('NR','North Rahway',20.2),('RA','Rahway',20.8)]
M=A+[('CO','Colonia',22.9),('IS','Iselin',24.1),('MP','Menlo Park',25.4),('ME','Metuchen',27.2),('ST','Stelton',30.3),('NB','New Brunswick',32.7)]
P=A+[('AV','Avenel',23.0),('ED','Edgar',23.7),('WO','Woodbridge',24.5),('GE','Genasco',25.5),('PA','Perth Amboy',28.0),('SA','South Amboy',30.0)]
m='''3753 tf 5.40a|NY 5.40 NK 5.54 NE 6.00 EL 6.03 IS 6.13 ME 6.17 ST 6.21 NB 6.25
4241 sj 5.50a|NY 5.50 NK 6.05 EL 6.12 LI 6.16 RA 6.19 IS 6.24 ME 6.28 ST 6.32 NB 6.36
3751 tf 6.10a|JC 6.10 NK 6.27 SS 6.29 NE 6.33 EL 6.38 SE 6.40 LI 6.45 NR 6.52 RA 6.57 CO 7.00 IS 7.03 MP 7.06 ME 7.12 ST 7.16 NB 7.21
3755 tf 6.40a|NY 6.40 NK 6.55 EL 7.03 LI 7.07 NR 7.10 RA 7.13 ME 7.20 ST 7.24 NB 7.29
781 sj 7.45a|NY 7.45 NK 7.59 EL 8.07 RA 8.14
3767 ts 12.05p|NY 12.05 NK 12.19 SS 12.21 EL 12.27 LI 12.32 RA 12.37 ME 12.46 NB 12.53
4247 sj 12.05p|NY 12.05 NK 12.20 EL 12.28 LI 12.33 RA 12.37 IS 12.42 ME 12.46 NB 12.53
3769 ts 3.08p|NY 3.08 NK 3.22 EL 3.31 ME 3.45 NB 3.52
4251 sj 3.08p|NY 3.08 NK 3.23 EL 3.31 LI 3.35 RA 3.38 IS 3.43 ME 3.47 NB 3.54
3771 tf 3.40p|JC 3.40 NK 3.53 SS 3.55 NE 3.59 EL 4.02 LI 4.07 NR 4.10 RA 4.13 CO 4.16 IS 4.19 ME 4.23 ST 4.27 NB 4.31
3775 tf 4.15p|JC 4.15 NK 4.28 EL 4.36 IS 4.47 ME 4.51 ST 4.55 NB 4.59
3779 ts 4.33p|JC 4.33 NK 4.46 SS 4.48 NE 4.52 EL 4.56 SE 4.58 LI 5.02 NR 5.04 RA 5.07 CO 5.10 IS 5.13 MP 5.15 ME 5.18 ST 5.22 NB 5.26
3787 ts 5.06p|JC 5.06 NK 5.20 NE 5.26 EL 5.29 SE z5.31 LI 5.34 NR 5.36 RA 5.39 CO 5.42 IS 5.45 MP 5.47 ME 5.50 ST 5.54 NB 5.58
4255 sun 5.05p|NY 5.05 NK 5.21 EL 5.29 LI 5.34 RA 5.38 ME 5.46 NB 5.53
3789 d 6.10p|NY 6.10 NK 6.25 EL 6.33 LI 6.39 RA 6.44 CO 6.48 IS 6.50 ME 6.54 NB 7.01
4259 sj 7.05p|NY 7.05 NK 7.21 EL 7.30 LI 7.36 RA 7.40 IS 7.45 ME 7.49 ST 7.53 NB 7.57
3795 d 9.55p|NY 9.55 NK 10.10 NE 10.16 EL 10.19 LI 10.24 NR 10.27 RA 10.29 IS 10.34 ME 10.38 ST 10.42 NB 10.46'''
p='''703 xs 5.15a|NY 5.15 NK 5.29 EL 5.37 PA 6.01 SA 6.05
3703 ts 5.33a|JC 5.33 NK 5.48 SS 5.50 NE 5.54 EL 5.57 SE 5.59 LI 6.03 NR 6.05 RA 6.09 AV 6.13 WO 6.17 GE 6.20 PA 6.25 SA 6.30
3707 ts 6.34a|JC 6.34 NK 6.48 SS 6.50 NE 6.55 EL 6.58 SE 7.00 LI 7.03 NR 7.05 RA 7.08 AV 7.12 ED 7.14 WO 7.16 GE 7.19 PA 7.24 SA 7.29
783 sj 6.35a|NY 6.35 NK 6.49 EL 6.57 LI 7.02 RA 7.06 PA 7.21 SA 7.25
785 sj 8.25a|NY 8.25 NK 8.39 EL 8.47 RA 8.53 WO 9.07 PA 9.14
709 ts 8.40a|NY 8.40 NK 8.54 EL 9.02 RA 9.08 WO 9.14 PA 9.22 SA 9.26
711 d 9.40a|NY 9.40 NK 9.54 EL 10.02 PA 10.19
4231 sj 10.40a|NY 10.40 NK 10.55 NE 11.01 EL 11.04 LI 11.08 RA 11.12 AV 11.16 WO 11.19 PA 11.25 SA 11.30
745 sat 11.10a|NY 11.10 NK 11.25 SA 11.51
767 sj 11.35a|NY 11.35 NK 11.49 SA 12.16
717 sat 11.35a|NY 11.35 NK 11.49 EL 11.57 RA 12.04 PA 12.17 SA 12.21
2507 sat 11.50a|NY 11.50 NK 12.04 SS 12.06 NE 12.10 EL 12.13 LI 12.18 RA 12.22 AV 12.26 ED f12.28 WO 12.31 PA 12.38
3713 tf 11.55a|NY 11.55 NK 12.09 EL 12.17 RA 12.23 AV f12.27 WO 12.30 PA 12.38 SA 12.43
719 tf 12.10p|NY 12.10 NK 12.25 SA 12.49
787 sj 12.35p|NY 12.35 NK 12.49 EL 12.57 RA 1.04 WO 1.11 PA 1.19 SA 1.23
3715 sat 12.51p|JC 12.51 NK 1.04 NE 1.10 EL 1.13 SE 1.15 LI 1.18 NR 1.21 RA 1.23 AV 1.27 ED f1.29 WO 1.31 GE f1.33 PA 1.38 SA 1.43
3717 tf 1.34p|JC 1.34 NK 1.48 EL 1.56 LI 2.00 RA 2.03 WO 2.09 PA 2.15 SA 2.20
723 ts 1.40p|NY 1.40 NK 1.54 EL 2.02 PA 2.21 SA 2.25
725 ts 2.45p|NY 2.45 NK 3.00 PA 3.24
3719 ts 3.16p|JC 3.16 NK 3.29 SS 3.31 NE 3.35 EL 3.38 LI 3.42 RA 3.45 AV 3.49 ED 3.51 WO 3.54 GE 3.56 PA 4.02 SA 4.06
727 tf 3.25p|NY 3.25 NK 3.39 SA 4.12
3723 tf 3.49p|JC 3.49 NK 4.02 SS 4.04 NE 4.08 EL 4.11 SE 4.13 LI 4.17 NR 4.19 RA 4.21 AV 4.25 ED f4.27 WO 4.29 PA 4.35 SA 4.40
733 tf 4.07p|JC 4.07 NK 4.20 SA 4.47
3727 tf 4.20p|JC 4.20 NK 4.33 EL 4.41 LI 4.46 NR 4.48 RA 4.51 AV 4.54 ED 4.56 WO 4.59 PA 5.06 SA 5.10
2509 mf 4.20p|NY 4.20 NK 4.36 NE 4.42 EL 4.45 LI 4.51 RA 4.55 AV f4.59 WO 5.03 PA 5.10
3731 d 4.40p|NY 4.40 NK 4.54 EL 5.02 RA 5.08 WO s5.14 PA 5.20 SA 5.24
737 ts 4.50p|NY 4.50 NK 5.04 SA 5.30
797 sj 4.50p|NY 4.50 NK 5.05 SA 5.31
3735 tf 4.52p|JC 4.52 NK 5.05 SS 5.07 NE 5.11 EL 5.14 SE 5.16 LI 5.19 NR 5.21 RA 5.24 AV 5.28 ED 5.30 WO 5.32 GE 5.34 PA 5.39 SA 5.44
3739 ts 5.35p|NY 5.35 NK 5.50 NE 5.56 EL 5.59 LI 6.03 NR 6.05 RA 6.08 AV 6.12 ED f6.14 WO 6.16 PA 6.22 SA 6.27
3741 ts 6.25p|NY 6.25 NK 6.40 SS 6.42 EL 6.48 LI 6.53 RA 6.57 WO 7.03 PA 7.11 SA 7.15
741 ts 6.40p|NY 6.40 NK 6.55 SA 7.20
799 sj 7.15p|NY 7.15 NK 7.29 PA 7.52 SA 7.55
3743 ts 8.25p|NY 8.25 NK 8.40 NE 8.46 EL 8.49 LI 8.53 RA 8.57 AV 9.01 ED f9.03 WO 9.05 PA 9.11 SA 9.16
4239 sj 8.40p|NY 8.40 NK 8.55 EL 9.03 LI 9.08 RA 9.12 AV 9.16 ED f9.18 WO 9.20 PA 9.26 SA 9.31
743 ts 9.25p|NY 9.25 NK 9.41 PA 10.05 SA 10.08
791 sj 10.10p|NY 10.10 NK 10.25 EL c10.33 SA 10.51
701 d 11.15p|NY 11.15 NK 11.30 EL 11.38 RA 11.46 AV f11.51 WO 11.55 PA 12.02 SA 12.06'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 298 (Brendan's images, 22 Dec 2026): Table 26, New York Division, local trains, outward: New York - Rahway - New Brunswick and - Perth Amboy - South Amboy, April 25, 1948. EASTERN STANDARD TIME.
# Trains under a sharp sign start at Jersey City (Exchange Place): their Pennsylvania Station time is another train's, change at Newark (left out). Hudson & Manhattan rows not entered. South Amboy is on the New York & Long Branch: most of the 700s and 3700s run on (its tables).
# 729 left out (does not run June 11 - Sept. 10). 727 runs June 11 - Sept. 10, not July 5. z stops week-days except Saturday. 2507 / 2509 run on by Jamesburg to Trenton (Table 34).
'''
o=emit('t026mo','26 New York - New Brunswick locals',m,M,False,{})[0]+emit('t026po','26 New York - Perth Amboy - South Amboy',p,P,False,{})[0]
open('timetables_prr/src/p298_table26.txt','w').write(H+'\n'.join(o))
