import sys;sys.path.insert(0,'tools')
import prr_t22 as X
from prr_t22 import emit
X.OPT|={'BS','SU'};X.D.update(ws='Wed,Thu,Fri,Sat,Sun',mt='Mon,Tue',mon='Mon',xf='Mon,Tue,Wed,Thu,Fri,Sun')
L=[('BS','Philadelphia (Broad St.)',0),('SU','Philadelphia (Broad St. Suburban Station)',0),('TH','Philadelphia (30th St.)',.9),('DA','Darby',6.1),('SH','Sharon Hill',7.2),('FO','Folcroft',7.7),('GL','Glenolden',8.3),('NW','Norwood',9.0),('MO','Moore (Prospect Park)',9.5),('RP','Ridley Park',10.4),('CR','Crum Lynne',11.1),('BW','Baldwin',11.7),('ED','Eddystone',12.3),('CH','Chester',13.4),('LA','Lamokin Street (Chester)',14.3),('HI','Highland Avenue (Chester)',15.4),('MH','Marcus Hook',17.1),('NA','Naaman',18.5),('CL','Claymont',19.5),('EM','Edge Moor',23.9),('WI','Wilmington ar',26.7)]
def P(txt,ks):
    out=[]
    for l in txt.strip().splitlines():
        a,b=l.split('|');no,dy,ap=a.split();r=[];cur=last=None
        for x in b.split():
            q=x[0] if x[0].isalpha() or x[0] in '~' else '';y=x[1:] if q else x
            if x in '-.':r.append(None);continue
            if x[0]=='>':r+= [None]*(ks.index(x[1:])-len(r));continue
            if '/' in y:
                p1,p2=y.split('/')
                if '.' in p1:cur,p1=p1.split('.');cur=int(cur);last=0
                a=int(p1)
                if a<last:cur=cur%12+1
                c1=cur
                if '.' in p2:cur,p2=p2.split('.');cur=int(cur);a0=a;a=-1
                b=int(p2)
                if b<a:cur=cur%12+1
                last=b;r.append('%s%d.%02d/%d.%02d'%(q,c1,int(p1),cur,b));continue
            if '.' in y:cur,m=map(int,y.split('.'))
            else:
                m=int(y)
                if m<last:cur=cur%12+1
            last=m;r.append('%s%d.%02d'%(q,cur,m))
        assert len(r)<=len(ks),(no,len(r))
        v=[(k,t) for k,t in zip(ks,r) if t]
        out.append('%s %s %s%s|%s'%(no,dy,v[0][1].split('/')[-1].lstrip('abcdefghijklmnopqrstuvwxyz~'),ap,' '.join(k+' '+t for k,t in v)))
    return '\n'.join(out)
s='''431 ws a|1.00 . 14 >CH 40 >WI 57
449 mt a|2.05 . 12 >CH 29 >WI 45
415 xs a|4.00 . 05 - 15 17 19 22 26 29 - - - 40 - - 48 - 52 57 04
901 tf a|. 4.44 47 55 58 00 02 04 06 08 09 11 13 16 18 20 23 f25 27 f33 40
909 sat a|. 4.50 53 01 04 06 08 10 12 14 16 18 20 22 24 26 30 32 34 f40 45
903 tf a|. 5.19 22 30 33 35 37 39 41 43 44 46 48 51 53 55 58 - f01 f07 14
977 tf a|5.30 . 34 >CR 47 50 52 55 57
905 d a|5.35 . 39 47 51 53 55 57 59 01 03 05 07 09 11 13 17 19 21 f30 37
971 tf a|5.50 . 54 >CR 10 14 17 20 23
451 xs a|5.55 . 02 >RP 21 >CH 31 >WI 50
907 xf a|. 6.10 13 21 24 26 28 30 32 34 36 38 40 42 44 46 49 51 53 f58 03
935 sat a|. 6.25 28 36 40 42 44 46 48 50 52 54 56 58 00 02 06 08 10 f16 20
461 sun a|6.35 . 40 >WI 11
911 tf a|. 6.38 41 49 53 55 57 59 01 03 05 07 09 11 13 15 19 21 23 30 34
913 tf a|. 6.56 59 07 11 13 15 17 19 21 - 24 26 28 30 32 36 - - - 47
915 tf a|. 7.20 23 >BW 37 - 41 >WI 56
917 d a|. 7.35 38 46 50 52 54 56 58 00 02 04 06 08 10 12 16 f18 20 27 33
919 xs a|. 8.45 49 58 02 04 06 08 10 12 14 16 18 27 29 31 35 f37 40 48 W919
961 sun a|. 8.58 01 09 12 14 16 18 20 22 23 25 27 29 31 33 36 f38 41 49 54
455 d a|9.50 . 57 >CH 15 >WI 31
979 tf a|. 10.30 33 41 45 47 49 51 53 55 57 59 01 02 04
417 sat a|10.33 . 37 f45 48 50 52 54 56 58 00 - 04 07 09 - 13 - - f21 27
921 sat a|. 11.26 29 - 38 - - 42 44 46 - 48 - 51 - - 57 - f00 - 09
923 xs a|. 11.32 37 45 49 51 53 55 57 59 00 02 04 13 15 17 21 f23 25 34 41
967 sun a|. 11.34 37 45 48 50 52 54 56 58 59 01 03 05 07 09 13 f15 17 23 30
925 ts p|. 12.20 23 31 35 37 39 41 43 45 47 49 51 53 55 57 00 f02 05 - 17
963 sun p|. 1.20 23 31 35 37 39 41 43 45 47 49 51 53 55 57 01 f03 05 f11 16
421 xs p|1.20 . 24 33 37 39 41 43 45 47 48 50 52 57 59 01 05 f08 f10 f18 28
927 d p|. 2.20 23 32 36 38 40 42 44 46 48 50 52 55 57 59 02 f04 06 f14 22
463 xs p|3.08 . 13 >CH 30 >WI 47
929 xs p|. 3.14 17 25 29 31 33 35 37 39 41 43 46 49 51 53 56 - - - 06
425 xs p|3.27 . 32 >CR 47 49 - 53 55 58 01 f03 05 12 21
427 sun p|3.30 . 34 42 45 47 49 51 53 55 57 - 01 04 06 08 12 f14 f17 f24 30
931 xs p|3.43 . 47 55 59 01 03 05 07 09 11 13 16 19 21 23 27 f29 31 39 47
973 ts p|4.04 . 08 17 21 - 24 - 27 - 30 32 34 37 40
933 ts p|4.14 . 19 - - 31 - 35 - 38 - - - 44 - - - - 53 - 04
937 d p|4.22 . 26 34 38 40 42 44 46 48 50 52 54 56 58 00 04 - 07 14 19
975 tf p|4.40 . 44 53 56 58 00 02 04 07 09 11 13 16 19
939 ts p|4.56 . 00 09 13 15 17 20 22 25 27 29 31 34 37 40 45 f47 50 58 03
955 d p|. 5.25 28 36 40 42 44 46 48 50 52 54 56 59 01 03 06 f08 10 17 21
941 d p|. 6.13 16 24 26 28 30 32 34 36 38 40 42 45 47 49 53 - f56 - 05
429 xf p|. . 6.40 >CH 58 >WI 14
943 d p|. 7.23 26 34 38 40 42 44 46 48 49 51 53 56 58 00 03 f05 f07 13 18
945 xs p|. 8.11 15 25 28 30 32 34 36 38 39 41 43 51 53 55 59 f01 f04 10 18
965 sun p|. 8.17 20 28 31 33 35 37 39 41 43 45 47 50 52 54 58 f00 02 08 13
947 d p|. 9.08 11 19 23 25 27 29 31 33 35 37 39 42 44 46 49 f51 f53 f59 04
949 d p|. 9.38 41 49 52 54 56 58 00 02 04 06 08 11 13 15 19 f21 f23 f30 35
981 d p|. 10.14 17 25 29 31 33 35 37 39 41 43 45 47 49
951 d p|. 10.48 51 59 02 04 06 08 10 12 14 16 18 20 f22 f24 27 - f30 f37 42
953 d p|. 11.48 51 59 02 04 06 08 10 12 14 16 18 20 22 24 27 f29 f31 f37 42'''.replace('W919','55')
n='''440 mon a|2.59 >TH 38 . 43
468 d a|4.33 >CH 52 >TH 10
902 xs a|4.50 55 02 04 06 10 12 14 16 18 20 22 24 26 28 30 32 35 44 47
400 tu a|5.00 >TH d41 . 45
904 ts a|5.25 f32 40 f42 45 50 53 56 58 00 02 05 08 10 13 16 19 25 34 . 38
906 d a|5.56 01 08 f10 12 16 18 21 23 25 27 29 31 33 35 37 39 41 50 53
908 ts a|6.17 - c25 >CH 33 >NW 40 43 >TH 54 . 58
974 ts a|>LA 6.37 40 42 44 46 48 50 52 54 56 58 02 11 14
976 ts a|>CH 7.02 >RP 07 10 12 14 16 >TH 27 . 31
910 ts a|6.45 50 f57 f59 01 05 07 10 12 14 16 18 20 - - - 25 28 37 40
962 sj a|6.45 49 f55 f57 59 03 05 07 09 11 13 15 17 19 21 23 25 29 38 41
912 ts a|7.00 05 10 12 14 - 19 21 23 25 - 28 30 32 34 36 38 41 50 . 54
914 ts a|7.22 - c30 >CH 37 >TH 53 . 57
918 xs a|7.35 - 43 - 46 - - 51 53 - - 56 58 00 02 04 06 09 18 21
462 xs a|8.00 >CH 16 >TH 38 . 43
408 sun a|8.00 f04 11 f13 15 18 20 23 25 27 f29 31 33 35 37 39 41 45 54 . 58
406 xs a|8.05 10 17 f19 21 26 29 33 35 37 39 42 45 47 50 53 56 01 13 . 18
920 xs a|9.00 04 11 f13 15 18 20 23 25 27 29 31 33 35 37 39 41 46 55 58
922 d a|10.00 04 09 f11 13 16 18 20 22 24 26 28 30 32 34 36 38 41 50 53
924 d a|11.00 04 09 f11 13 17 19 21 23 25 f26 28 30 32 34 36 38 44 53 56
928 d a|11.55 00 06 f08 11 15 17 24 26 28 30 32 34 36 38 40 42 45 56 00
978 d p|>LA 1.06 10 12 14 16 18 20 22 24 26 28 33 42 45
930 d p|2.00 05 12 f14 16 18 20 28 30 32 33 35 37 39 41 43 45 48 57 05
932 d p|2.53 59 06 f08 10 14 16 18 20 22 24 26 28 30 32 34 36 42 51 54
972 tf p|>BW 3.15 18 >TH 38 . 43
934 tf p|3.20 >CH 37 >TH 56 59
936 ts p|3.30 - - 41 43 46 48 51 53 55 57 59 01 03 05 07 09 13 22 25
938 tf p|3.48 - - - 59 - 03 05 - 09 - 12 - - 16 - - - 27 30
940 d p|3.55 00 07 09 11 15 17 20 23 25 27 29 31 33 35 37 39 44 53 56
942 tf p|4.10 >TH 41 44
944 mf p|4.20 - - f29 - f33 - 36 - 39 - 41 43 45 47 49 51 54 03 06
946 ts p|4.50 - 00 - 03 06 - 10 12 14 f16 18 20 22 24 26 28 32 41 44
412 xs p|5.10 >CH 32 >TH 53 . 57
948 d p|5.15 21 f27 f29 32 f36 39 42 f44 46 48 51 55 58 01 04 07 13 23 . 27
960 xs p|6.23 28 f33 - 36 39 f41 44 46 48 50 53 56 58 01 03 05 09 18 . 22
454 d p|6.37 >TH 07 . 15
964 sun p|7.00 f04 f10 f12 14 17 19 21 23 25 27 29 31 33 35 37 39 43 52 55
950 xs p|7.18 22 28 f30 32 35 37 40 42 44 45 47 49 51 53 55 56 59 08 . 12
966 sun p|8.16 20 f25 f27 29 33 35 37 39 41 43 45 47 48 50 52 54 56 05 08
952 xs p|8.36 40 45 f47 49 52 55 57 59 01 02 04 06 08 10 12 14 18 27 30
460 sun p|8.40 >TH 11 . 20
968 sun p|9.12 f16 f22 f24 26 30 32 34 36 38 40 42 44 46 48 50 52 55 04 07
956 d p|10.28 f33 f40 f42 45 49 51 53 55 57 59 01 03 05 07 09 12 16 25 28
970 tf p|>LA 11.37 41 43 45 47 49 51 53 55 57 59 02 10 13'''
R=[(k,m if k!='WI' else 'Wilmington',26.7-d) for k,m,d in L[::-1]];i=[r[0] for r in R].index('TH')
R=R[:i]+[('TH','Philadelphia (30th St.) ar',R[i][2]),('SU','Philadelphia (Broad St. Suburban Station) ar',26.7),('BS','Philadelphia (Broad St.) ar',26.7)]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 308 (Brendan's image, 22 Dec 2026): Table 75, "Additional trains between Philadelphia and Wilmington", April 25, 1948. EASTERN STANDARD TIME.
# Every local stop: use these rows for the trains also in Table 73 (415, 417, 421, 425, 427, 429, 431, 449; 400, 406, 408, 412, 440), which prints fewer stops. Wilmington here is the arriving time southward, a few minutes before the leaving time of Table 73.
# The 900s run to or from Broad Street Station or Broad Street Suburban Station. Electric (Philadelphia - Wilmington): the 900s are motor trains. The 400s run on beyond Wilmington (the Delmarva tables and Table 73): 451, 455, 461, 463; 454, 460, 462, 468.
# Days: the trident = will not run July 5; only 962 "also runs July 5" among the Sunday trains, so the daily-except-Sunday trains without a trident run on Monday July 5. 944 has the Mon. - Fri. sign and no trident: Mon. - Fri.
# 919 at Wilmington is blotted: 9.55 read (it could be 9.53).
# 468's 5.35 a.m. is North Philadelphia (Table 22). 922 - 924 and the like: f on signal, c to receive, d to discharge.
'''
if __name__=='__main__':
    k=[x[0] for x in L]
    o=emit('t075s','75 Philadelphia - Wilmington locals',P(s,k),L,False,{})[0]+emit('t075n','75 Wilmington - Philadelphia locals',P(n,[x[0] for x in R]),R,False,{})[0]
    open('timetables_prr/src/p308_table75.txt','w').write(H+'\n'.join(o))
