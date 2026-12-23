import sys;sys.path.insert(0,'tools');sys.path.insert(0,'/tmp/wk')
from prr_t22 import emit
import io,contextlib
exec(open('tools/prr_gen/t26s.py').read().split("m='''")[0])
def rev(L):
    m=max(x[2] for x in L); r=[(k,n,m-d) for k,n,d in L[::-1]]
    r[-2],r[-1]=r[-1],r[-2]; return r[:-2]+[r[-1],r[-2]]
m='''3750 d 4.44a|NB 4.44 ME 4.51 IS 4.55 CO 4.57 RA 5.02 NR h5.04 LI 5.07 SE h5.11 EL 5.13 NE 5.16 SS h5.20 NK 5.23 NY 5.40
3752 tf 6.03a|NB 6.03 ST 6.06 ME 6.11 MP 6.14 IS 6.17 CO 6.19 RA 6.24 LI 6.29 EL 6.36 NK 6.44 JC 6.58
3756 tf 6.21a|NB 6.21 ME 6.29 RA 6.38 LI 6.42 EL 6.47 NK 6.55 JC 7.08
3754 tf 6.48a|NB 6.48 ME 6.55 NK 7.15 NY 7.30
3758 tf 6.59a|RA 6.59 NR 7.01 LI 7.04 SE 7.08 EL 7.10 NE 7.13 SS 7.17 NK 7.20 JC 7.34
708 tf 7.46a|EL 7.46 NK 7.54 NY 8.10
4244 sj 7.15a|NB 7.15 ST 7.20 ME 7.24 IS 7.28 RA 7.34 LI 7.39 EL 7.46 NE 7.49 NK 7.55 NY 8.10
3760 ts 7.38a|NB 7.38 ST 7.42 ME 7.46 MP f7.49 IS 7.52 CO 7.55 RA 8.00 NR 8.03 LI 8.08 EL 8.16 NE 8.19 NK 8.25 JC 8.38
3768 d 11.32a|NB 11.32 ST h11.35 ME 11.40 IS 11.44 CO h11.46 RA 11.50 NR y11.52 LI 11.55 EL 12.00 NE 12.03 SS h12.07 NK 12.10 NY 12.25
3770 d 12.10p|NB 12.10 ME 12.17 IS f12.21 RA 12.26 LI 12.30 EL 12.36 NK 12.44 NY 1.00
3772 ts 1.30p|NB 1.30 RA 1.43 EL 1.50 NK 1.58 NY 2.15
4252 sj 2.30p|NB 2.30 ST f2.34 ME 2.38 IS 2.42 RA 2.47 LI 2.50 EL 2.55 NE 2.58 NK 3.04 NY 3.20
3776 ts 2.46p|NB 2.46 ST 2.49 ME 2.53 IS 2.57 CO 3.00 RA 3.05 NR 3.07 LI 3.10 EL 3.16 NE 3.19 SS 3.23 NK 3.28 JC 3.42
3778 tf 3.37p|NB 3.37 ST 3.40 ME 3.45 RA 3.53 NR 3.55 LI 3.59 EL 4.06 NE 4.09 SS 4.13 NK 4.16 JC 4.30
4254 sj 3.42p|NB 3.42 ST 3.45 ME 3.49 IS 3.53 RA 3.59 LI 4.04 EL 4.11 NE 4.14 NK 4.20 NY 4.35
3786 tf 4.08p|NB 4.08 EL 4.27 NK 4.35 NY 4.50
3780 ts 4.17p|NB 4.17 ST 4.20 ME 4.24 IS 4.28 CO 4.30 RA 4.34 NR 4.37 EL 4.44 NE 4.47 SS 4.51 NK 4.54 NY 5.10
784 sj 5.26p|EL 5.26 NK 5.34 NY 5.50
286 sj 5.29p|NB 5.29 ST 5.32 ME 5.36 IS 5.40 RA 5.45 LI 5.49 EL 5.55 NK 6.04 NY 6.20
4256 sj 6.29p|NB 6.29 ME 6.37 IS 6.41 RA 6.47 LI 6.52 EL 6.59 NK 7.08 NY 7.25
3784 ts 7.29p|NB 7.29 ME 7.36 IS 7.40 RA 7.45 LI 7.49 EL 7.55 NE 7.58 NK 8.04 NY 8.20
4206 sj 7.30p|NB 7.30 ME 7.37 IS 7.41 RA 7.46 LI 7.50 EL 7.56 NK 8.04 NY 8.20
788 sj 8.00p|EL 8.00 NK 8.09 NY 8.25'''
p='''3702 ts 4.38a|SA g4.38 PA g4.42 WO g4.48 AV g4.51 RA 5.02
3706 tf 5.34a|SA 5.34 PA 5.38 WO 5.44 ED 5.46 AV 5.48 RA 5.52 NR 5.54 LI 5.57 SE 6.01 EL 6.03 NE 6.06 NK 6.12 JC 6.26
2500 xs 5.49a|PA 5.49 WO 5.56 ED 5.58 AV 6.01 RA 6.07 NR 6.09 LI 6.12 SE 6.16 EL 6.19 NE 6.22 SS 6.26 NK 6.29 NY 6.45
700 sat 6.02a|SA 6.02 PA 6.07 EL 6.26 NK 6.34 NY 6.50
702 tf 6.05a|SA 6.05 NK 6.34 NY 6.50
3708 tf 6.10a|SA 6.10 PA 6.15 WO 6.23 RA 6.31 EL 6.40 NE 6.43 SS 6.47 NK 6.49 NY 7.05
3710 ts 6.20a|SA 6.20 PA 6.24 GE f6.29 WO 6.32 ED 6.34 AV 6.36 RA 6.42 NR 6.44 LI 6.47 SE 6.51 EL 6.54 SS 7.00 NK 7.02 JC 7.16
704-732 tf 6.48a|SA 6.48 NK 7.14 JC 7.29
740 sat 6.52a|SA 6.52 PA 6.56 EL 7.19 NK 7.27 NY 7.43
706-736 tf 6.57a|PA 6.57 EL 7.19 NK 7.27 NY 7.43
3718 tf 6.59a|SA 6.59 PA 7.03 GE f7.08 WO 7.10 ED 7.13 AV 7.15 RA 7.20 NR 7.22 LI 7.25 SE 7.28 EL 7.30 NE 7.33 SS 7.38 NK 7.41 JC 7.55
742 sat 8.00a|PA 8.00 WO 8.06 NK 8.23 NY 8.38
3722 tf 8.14a|SA 8.14 PA 8.18 WO 8.24 ED f8.26 AV 8.28 RA 8.33 LI 8.36 EL 8.41 NE 8.44 NK 8.50 JC 9.03
714 ts 9.17a|SA 9.17 NK 9.46 NY 10.05
3724 ts 9.21a|SA 9.21 PA 9.25 WO 9.32 RA 9.38 EL 9.45 SS 9.51 NK 9.54 NY 10.10
750 sj 9.33a|SA 9.33 NK 10.04 NY 10.20
4224 sj 9.46a|SA 9.46 PA 9.50 WO 9.58 RA 10.06 EL 10.15 NK 10.23 NY 10.40
3726 sat 11.17a|SA 11.17 PA 11.21 WO 11.27 ED 11.29 AV 11.31 RA 11.36 NR 11.38 LI 11.41 EL 11.47 NE 11.50 SS 11.54 NK 11.57 JC 12.10
744 tf 12.30p|PA 12.30 NK 12.54 NY 1.10
752 sj 12.27p|SA 12.27 PA 12.30 NK 12.54 NY 1.10
746 sat 12.41p|PA 12.41 NK 1.04 NY 1.20
718 ts 1.25p|SA 1.25 NK 1.53 NY 2.10
3728 ts 1.30p|SA 1.30 PA 1.35 WO 1.42 AV f1.45 RA 1.49 EL 1.56 NK 2.04 NY 2.20
782 sj 1.43p|PA 1.43 NK 2.05 NY 2.20
4232 sj 1.44p|SA 1.44 PA 1.49 WO 1.56 RA 2.03 EL 2.10 NK 2.18 NY 2.34
720 ts 3.03p|SA 3.03 PA 3.06 RA 3.17 EL 3.25 NK 3.34 NY 3.50
4234 sj 3.15p|SA 3.15 PA 3.19 WO 3.25 AV f3.28 RA 3.32 LI 3.35 EL 3.40 NK 3.48 NY 4.05
3730 tf 3.48p|SA 3.48 PA 3.52 GE 3.57 WO 4.00 ED 4.02 AV 4.04 RA 4.11 NR 4.13 LI 4.16 SE 4.20 EL 4.22 NE 4.25 SS 4.30 NK 4.33 JC 4.46
3734 tf 4.28p|SA 4.28 PA 4.32 GE 4.37 WO 4.40 ED f4.42 AV 4.44 RA 4.49 NR 4.51 LI 4.54 SE 4.58 EL 5.01 NE 5.04 SS 5.08 NK 5.11 JC 5.24
722 ts 5.19p|SA 5.19 NK 5.54 NY 6.10
3736 ts 5.30p|SA 5.30 PA 5.34 WO 5.41 RA 5.47 LI 5.50 EL 5.55 NK 6.03 NY 6.20
786 sj 5.34p|SA 5.34 PA 5.38 NK 6.09 NY 6.25
4236 sj 5.40p|SA 5.40 PA 5.44 WO 5.50 RA 5.58 LI 6.01 EL 6.07 NK 6.15 NY 6.30
726 ts 7.44p|PA 7.44 EL 8.01 NK 8.09 NY 8.25
4238 sj 8.30p|SA 8.30 PA 8.34 WO 8.40 AV 8.43 RA 8.48 LI 8.51 EL 8.56 NE 8.59 NK 9.05 NY 9.20
728 ts 9.58p|SA 9.58 PA 10.01 WO 10.07 RA 10.14 EL 10.21 NK 10.29 NY 10.45
780 sj 10.02p|SA 10.02 NK 10.29 NY 10.45
4240 sj 10.08p|SA 10.08 PA 10.12 WO 10.17 RA 10.24 LI 10.27 EL 10.32 NK 10.40 NY 10.55'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 299 (Brendan's image, 22 Dec 2026): Table 26, New York Division, local trains, inward: New Brunswick and South Amboy - Perth Amboy - Rahway - New York, April 25, 1948. EASTERN STANDARD TIME.
# Trains under a sharp sign end at Jersey City (Exchange Place): their Pennsylvania Station time is another train's, change at Newark (left out). Hudson & Manhattan rows not entered.
# 3702 runs South Amboy - Rahway (g: passengers change at Rahway to 3750). 786 runs June 27 - Sept. 19, "also July 5". 4206 prints the daily-except-Sunday dagger at New Brunswick with the sign "also runs May 31, July 5": Table 22 has it Sundays: Sundays and July 5 here. h stops daily except Sunday; y not Saturday or Sunday.
'''
o=emit('t026mi','26 New Brunswick - New York locals',m,rev(M),False,{})[0]+emit('t026pi','26 South Amboy - Perth Amboy - New York',p,rev(P),False,{})[0]
open('timetables_prr/src/p299_table26.txt','w').write(H+'\n'.join(o))
