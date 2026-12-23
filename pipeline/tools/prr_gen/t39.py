import sys;sys.path.insert(0,'tools')
import prr_t22 as X
from prr_t22 import emit
L=[('T1','Trenton',33.3),('PJ','Princeton Junction',43.0),('MJ','Monmouth Junction',49.0),('JB','Jamesburg',54.6),('EN','Englishtown',61.4),('FH','Freehold',66.1),('FA','Farmingdale',73.6),('AW','Allenwood',78.6),('MA','Manasquan (P.R.R.)',81.5),('SG','Sea Girt',82.1),('SL','Spring Lake - Spring Lake Heights',83.5),('BE','Belmar',85.6),('AV','Avon-by-the-Sea (Neptune City)',86.4),('BB','Bradley Beach',87.3),('AP','Asbury Park and Ocean Grove',88.2),('NA','North Asbury Park',88.9),('AL','Allenhurst',89.7),('EB','Elberon',91.7),('LB','Long Branch',93.9),('RB','Red Bank',99.9)]
e='''812 tf 4.18p|T1 4.18 PJ 4.30 MJ 4.37 JB 4.46 EN 4.56 FH 5.06 FA 5.16 AW f5.22 MA 5.27 SG 5.29 SL 5.32 BE 5.36 BB 5.40 AP 5.43 NA 5.46 AL 5.51 LB 5.58 RB 6.10
822 sat 12.40p|T1 12.40 PJ 12.51 MJ 12.58 JB 1.07 EN 1.18 FH 1.26 FA f1.38 AW f1.44 MA 1.49 SG 1.52 SL 1.55 BE 1.59 BB 2.04 AP 2.08 NA 2.10 AL 2.14 LB 2.21 RB 2.30
832 sj 8.00a|T1 8.00 PJ 8.12 JB 8.27 FH 8.45 FA f8.57 MA f9.07 SG 9.09 SL 9.12 BE 9.16 AV 9.19 BB 9.22 AP 9.26 LB 9.35'''
w='''805 ts 5.47a|RB 5.47 LB 6.01 AL 6.07 NA 6.10 AP 6.13 BB 6.16 AV 6.18 BE 6.21 SL 6.25 SG 6.28 MA 6.30 AW f6.34 FA 6.41 FH 6.56 EN 7.05 JB 7.17 MJ 7.26 PJ 7.35 T1 7.46
835 sj 6.40p|LB 6.40 AP 6.50 BB 6.54 BE 7.00 SL 7.05 SG 7.09 MA 7.11 FA f7.21 FH 7.33 JB 7.52 PJ 8.09 T1 8.20'''
Y=[('SG','Sea Girt',0),('PP','Point Pleasant',2.7),('BH','Bay Head Junction',3.8)]
y1='832x sj 9.35a|SG 9.35 PP 9.42 BH 9.45'
y2='''805x xs 6.15a|BH z6.15 PP z6.18 SG z6.25
835x sj 6.29p|BH 6.29 PP 6.32 SG 6.38'''
R=lambda L:[(k,nm,max(x[2] for x in L)-d) for k,nm,d in L[::-1]]
H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 303 and 304 (Brendan's images, 22 Dec 2026): Tables 39, 46, 47, 48. EASTERN STANDARD TIME.
# Table 39 (Philadelphia - Long Branch by Trenton): "Schedule effective April 25 to June 26, inclusive": the July schedule is not in this Guide; used as the nearest (Table 34 has 814 and 815 from June 28, so the summer service was larger: no times beyond Jamesburg). Days: Table 34's.
# Only the branch's own trains; the New York, Washington and Philadelphia rows are connecting trains. 2500 is printed at Jamesburg 4.51 a.m. (arriving; Table 34 leaves 5.15). The Sea Girt - Bay Head Junction connecting trains are 832x, 805x, 835x (numbers Claude's; on Saturdays 805x leaves Bay Head Jct. 5.53, Point Pleasant 5.56, arrives Sea Girt 6.04). p, y: those meeting 812 and 822 are Jersey Central trains (its table).
# Table 46 (New York - Ocean City, Wildwood, Cape May): change at North Philadelphia or Market Street Wharf to trains of the Pennsylvania-Reading Seashore Lines (pages 351 - 356): nothing of its own to draw. Sea Isle City and Stone Harbor by bus.
# Table 47 / 48: New York - Atlantic City through trains 1070 - 1080, in Tables 22 and 33; Absecon-Pleasantville: 1073 11.55 a.m., 1075 2.50 p.m., 1077 4.53 p.m., 1070 8.25 a.m., 1072 2.10 p.m. (1078 not printed, 1080 6.30 p.m.). The others change at North Philadelphia to P.-R.S.L. 1003 - 1041 and 1002 - 1038:
#   1003 No. Phila. 7.30 a.m. - Atlantic City 8.50; 1011 9.47 - 11.00; 1017 11.44 - 1.00; 1021 12.48 - 2.07; 1029 3.54 - 5.10; 1031 4.38 (1035, 1041 likewise); 1002 6.30 - 7.46; 1008 7.35 - 8.54; 1014 9.30 - 10.50; 1018 12.30 - 1.44; 1022 3.35 - 4.58; 1026 5.30 - 6.46; 1038 9.00 - 10.20. To be taken from the P.-R.S.L. tables.
'''
o=emit('t039e','39 Trenton - Jamesburg - Long Branch - Red Bank',e,L,False,{})[0]+emit('t039w','39 Red Bank - Long Branch - Jamesburg - Trenton',w,R(L),False,{})[0]+emit('t039a','39 Sea Girt - Bay Head Junction',y1,Y,False,{})[0]+emit('t039b','39 Bay Head Junction - Sea Girt',y2,R(Y),False,{})[0]
open('timetables_prr/src/p303_304_table39.txt','w').write(H+'\n'.join(o))
# --- page 305
G=[('SU','Philadelphia (Broad St. Suburban Station)',0),('TH','Philadelphia (30th St.)',.9),('NP','North Philadelphia',5.5),('WE','Westmoreland',6.2),('QL','Queen Lane',7.7),('CH','Chelten Avenue (Germantown)',8.2),('TU','Tulpehocken',8.7),('UP','Upsal',9.2),('CA','Carpenter',9.8),('AL','Allen Lane',10.3),('SM','St. Martins',11.1),('HI','Chestnut Hill',12.0)]
def cols(txt,ks):
    out=[]
    for l in txt.splitlines():
        a,b=l.split('|');no,dy,ap=a.split();h=b.split();r=[]
        H0,_=h[0].split('.');cur=int(H0)
        for x in h:
            if x=='-': r.append(x);continue
            if '.' in x: cur=int(x.split('.')[0]);r.append(x)
            else:
                m=int(x)
                if m<last: cur=cur%12+1
                r.append('%d.%02d'%(cur,m))
            last=int(r[-1].split('.')[1])
        assert len(r)==len(ks),(no,len(r))
        out.append('%s %s %s%s|%s'%(no,dy,r[0],ap,' '.join(k+' '+v for k,v in zip(ks,r) if v!='-')))
    return '\n'.join(out)
up='''802 ts a|6.07 10 18 20 22 24 25 27 29 31 33 37
806 xs a|6.40 43 51 53 56 59 01 03 05 08 10 14
810 tu a|7.10 13 21 23 25 27 28 30 32 34 36 40
812 xs a|7.24 27 35 37 39 41 42 44 46 48 50 54
814 ts a|8.04 07 15 17 19 21 22 24 26 28 30 34
816 d a|8.34 37 45 47 49 51 52 54 56 58 00 04
818 sun a|9.25 28 36 38 40 42 43 45 47 49 51 55
820 xs a|9.34 37 45 47 49 51 52 54 56 58 00 04
822 ts a|10.04 07 15 17 19 21 22 24 26 28 30 34
824 d a|10.34 37 45 47 49 51 52 54 56 58 00 04
826 tf a|11.07 10 18 20 22 24 25 27 29 31 32 37
828 sat a|11.11 14 22 24 27 29 30 32 34 36 38 42
830 d a|11.34 37 45 47 49 51 52 54 56 58 00 04
832 ts p|12.04 07 15 17 19 21 22 24 26 28 30 34
834 d p|12.34 37 45 47 49 51 52 54 56 58 00 04
836 ts p|1.04 07 16 18 20 22 23 25 27 29 31 34
838 d p|1.34 37 45 47 49 51 52 54 56 58 00 04
840 ts p|2.06 09 17 19 21 23 24 26 28 30 32 36
842 d p|2.34 37 45 47 49 51 52 54 56 58 00 04
844 ts p|3.10 13 21 23 25 27 28 30 32 34 36 40
846 d p|3.29 32 40 42 44 46 47 49 51 53 55 59
848 ts p|3.51 54 02 04 06 08 09 11 13 15 17 21
850 tf p|4.02 05 15 17 19 21 22 24 26 28 30 34
852 d p|4.12 15 23 25 27 29 30 32 34 36 38 42
854 tf p|4.24 27 35 - 38 40 41 43 45 47 49 53
858 d p|4.32 35 43 45 47 49 50 52 54 56 58 02
860 tf p|4.43 46 54 56 58 00 01 03 05 07 09 13
862 d p|4.54 57 05 07 09 11 12 14 16 18 20 24
866 tf p|5.06 09 17 19 21 23 24 26 28 30 32 36
868 d p|5.25 28 36 38 40 42 43 45 47 49 51 55
870 ns p|5.54 57 05 07 09 11 12 14 16 18 20 24
872 d p|6.29 32 40 42 44 46 47 49 51 53 55 59
874 tu p|7.04 07 15 17 19 21 22 24 26 28 30 34
876 d p|7.34 37 45 47 49 51 52 54 56 58 00 04
878 d p|8.34 37 45 47 49 51 52 54 56 58 00 04
880 d p|9.10 13 21 23 25 27 28 30 32 34 36 40
882 d p|10.01 04 12 14 16 18 19 21 23 25 27 31
884 d p|10.57 00 08 10 12 14 15 17 19 21 23 27
800 d p|11.35 38 46 48 50 52 53 55 57 59 01 05'''
dn='''801 ts a|5.39 41 43 44 46 48 50 52 55 57 05 08
803 d a|6.05 07 09 10 12 14 16 18 21 23 32 35
807 ts a|6.29 31 33 34 36 38 40 42 45 47 55 58
809 d a|6.46 48 50 51 53 55 57 59 02 04 12 15
811 ts a|7.00 02 04 05 07 09 11 13 16 18 26 29
815 ts a|7.12 14 16 17 19 21 23 25 28 31 39 42
817 ts a|7.22 24 26 27 29 31 33 35 38 40 48 51
819 tf a|7.36 38 40 41 43 45 47 49 52 54 03 06
821 d a|7.49 51 53 54 56 58 00 02 05 07 15 18
823 ts a|8.03 05 07 08 10 12 14 16 19 21 29 32
825 tf a|8.28 30 32 33 35 37 39 41 44 46 54 57
827 d a|8.44 46 48 49 51 53 55 57 00 03 11 14
829 ts a|9.15 17 19 20 22 24 26 28 31 33 41 44
831 d a|9.47 49 51 52 54 56 58 00 03 05 13 16
833 ts a|10.17 19 21 22 24 26 28 30 33 35 43 46
835 d a|10.47 49 51 52 54 56 58 00 03 05 13 16
837 ts a|11.17 19 21 22 24 26 28 30 33 35 43 46
839 d a|11.47 49 51 52 54 56 58 00 03 05 13 16
841 ts p|12.17 19 21 22 24 26 28 30 33 35 43 46
843 d p|12.47 49 51 52 54 56 58 00 03 05 13 16
845 ts p|1.17 19 21 22 24 26 28 30 33 35 43 46
847 d p|1.47 49 51 52 54 56 58 00 03 05 13 16
849 ts p|2.17 19 21 22 24 26 28 30 33 35 43 46
851 d p|2.47 49 51 52 54 56 58 00 03 05 13 16
853 tf p|3.17 19 21 22 24 26 28 30 33 35 43 46
855 d p|3.48 50 52 53 55 57 59 01 04 06 14 17
857 ts p|4.07 09 11 12 14 16 18 20 23 25 33 36
861 d p|4.40 43 46 47 49 51 53 55 58 00 08 11
865 tf p|5.21 23 25 26 28 30 32 34 37 39 47 50
867 d p|5.47 49 51 52 54 56 58 00 03 05 13 16
869 ts p|6.15 17 19 20 22 24 26 28 31 33 41 44
871 d p|6.48 50 52 53 55 57 59 01 04 06 14 17
873 ts p|7.17 19 21 22 24 26 28 30 33 35 44 47
875 d p|7.47 49 51 52 54 56 58 00 03 05 13 16
879 d p|8.47 49 51 52 54 56 58 00 03 05 13 16
881 d p|9.47 49 51 52 54 56 58 00 03 05 13 16
883 d p|10.58 00 02 03 05 07 09 11 14 16 24 27'''
k=[x[0] for x in G]
X.OPT-={'SU'}
W=[('AL','Allen Lane',10.3),('GR','Germantown Road',11.0),('EA','East Lane',11.8),('WY','Wyndmoor',12.1),('HC','Hill Crest',12.7),('LA','Laverock',13.4),('EN','Enfield',14.3),('SB','Sunnybrook',15.6),('WM','White Marsh',16.8)]
P=[('BO','Bowie',0),('MB','Marlboro',13.8),('BD','Brandywine',25.0),('WF','Waldorf',31.1),('IH','Indian Head Junction',34.0),('LP','La Plata',38.8),('PC',"Pope's Creek",48.7)]
o=emit('t069o','69 Philadelphia - Chestnut Hill',cols(up,k),G,False,{})[0]+emit('t069i','69 Chestnut Hill - Philadelphia',cols(dn,k[::-1]),R(G),False,{})[0]
o+=emit('t071o','71 Allen Lane - White Marsh','804 ts 6.38a|AL 6.38 GR f6.40 EA f6.42 WY f6.43 HC f6.45 LA f6.47 EN f6.49 SB f6.51 WM 6.53\n856 tf 4.50p|AL 4.50 GR f4.52 EA f4.54 WY f4.55 HC f4.57 LA f4.59 EN f5.01 SB f5.03 WM 5.05',W,False,{})[0]
o+=emit('t071i','71 White Marsh - Allen Lane','813 ts 6.56a|WM 6.56 SB f6.58 EN f7.00 LA f7.02 HC f7.04 WY f7.06 EA f7.07 GR f7.09 AL 7.11\n863 tf 5.07p|WM 5.07 SB f5.09 EN f5.11 LA f5.13 HC f5.15 WY f5.17 EA f5.18 GR f5.20 AL 5.22',R(W),False,{})[0]
o+=emit('t072s',"72 Bowie - Pope's Creek",'409 ts 7.40a|BO 7.40 MB f8.32 BD f9.28 WF f9.54 IH f10.20 LP f10.45 PC 11.15',P,False,{})[0]
o+=emit('t072n',"72 Pope's Creek - Bowie",'416 ts 11.30a|PC 11.30 LP f12.15 IH f12.40 WF f12.55 BD f1.35 MB f2.40 BO 3.20',R(P),False,{})[0]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 305 (Brendan's image, 22 Dec 2026): Tables 69 (Germantown and Chestnut Hill Branch), 71 (Fort Washington Branch), 72 (Pope's Creek Branch), April 25, 1948. EASTERN STANDARD TIME.
# Table 70 (Octoraro Branch, Wawa - Oxford): passenger service discontinued May 1, 1948: nothing. Table 72a (Catonsville Branch): freight only: nothing.
# The Chestnut Hill and Fort Washington branches are electric: motor trains. The sharp sign = will not run May 31, July 5 or Sept. 6. 804, 813, 856, 863 are separate trains Allen Lane - White Marsh; the rows above Allen Lane are connections of Table 69 (804's is 802, 813's 815, 856's 854, 863's 865).
# 409 / 416 (Pope's Creek): the Baltimore and Washington rows are connecting trains. 12 miles an hour: a mixed train by its speed, but no sign says so.
'''
open('timetables_prr/src/p305_tables69_71_72.txt','w').write(H+'\n'.join(o))
