import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
X.OPT|={'NP'};X.OPT.add('SU')
L=[('NP','North Philadelphia',-1),('BS','Philadelphia (Broad St.)',0),('SU','Philadelphia (Broad St. Suburban Station)',0),('TH','Philadelphia (30th St.)',.9),('FS','52nd Street',4.1),('OV','Overbrook',5.6),('ME','Merion',6.1),('NA','Narberth',7.0),('WY','Wynnewood',7.6),('AR','Ardmore',8.6),('HV','Haverford',9.3),('BM','Bryn Mawr',10.3),('RO','Rosemont',11.0),('VI','Villanova',12.1),('RA','Radnor',13.1),('SD','St. Davids',13.9),('WA','Wayne',14.6),('ST','Strafford',15.5),('DV','Devon',16.6),('BW','Berwyn',17.7),('DF','Daylesford',18.7),('PA','Paoli',20.0),('MA','Malvern',21.7),('FR','Frazer',24.0),('GL','Glen Loch',25.5),('SR','Ship Road',26.8),('WL','Whiteland',27.5),('WF','Whitford',28.5),('DO','Downingtown',32.6),('TD','Thorndale',35.0),('CO','Coatesville',38.6),('PB','Parkesburg',44.3),('AT','Atglen',47.1),('CH','Christiana',48.5),('GA','Gap',51.1),('LP','Leaman Place',56.6),('GO','Gordonville',58.0),('BH','Bird-in-Hand',61.1),('LA','Lancaster',67.9),('MJ','Mount Joy',79.4),('FL','Florin',80.6),('EL','Elizabethtown',86.2),('MI','Middletown',93.7),('HA','Harrisburg',103.2)]
W='''605 xs a|>SU 1.40 45 - - - 55 - 02 04 09 - - - - 18 - f22 f24 - 28 f33 - - - - - 48 - 02 12 17 22 26 31 35 42 56
13 d a|4.19 >LA 5.55 08 12 22 33 45
619 ts a|>SU 5.00 03 08 11 13 15 18 21 23 25 27 29 31 33 35 37 39 41 - 45 f48 f52 f54 f56 f58 f00 07 f11 16 25
601 tf a|>BS 6.40 . 44 >PA 08 >CO 25 >LA 52 >HA 8.25
615 sun a|>BS 7.10 . 14 >PA 39 >GL f45 >DO 53 - 01 09 >LA 32 44 - 53 03 15
15 xs a|>BS 7.10 . 15 >PA 42 >GL e48 >DO 56 - 05 14 >LA 43 55 - 07 21 35
25 d a|8.35 >PA 9.07 >DO 21 - 30 >LA 10.00 >HA 34
19 d a|>BS 11.10 . 17 >PA 45 - n50 >DO 59 - 08 16 >LA 43 >HA 1.25
75 d a|11.32 12.05 . 09 >PA 38 >CO 57 >LA 1.26 >HA 2.00
33 d p|c1.49 >PA 2.16 >LA 3.00 >HA 34
609 ts p|>SU 2.45 48 53 56 58 00 02 04 06 08 10 12 14 16 18 20 22 24 - 29 >DO 47 - 55 04
617 xs p|>SU 3.45 50 56 59 01 04 06 09 11 15 17 19 21 23 25 27 29 32 f34 38 f42 f46 f49 f51 f53 f55 01 f04 11 20
5 d p|c3.56 >PA 4.24 >CO 42 >LA 5.11 >HA 45
631 d p|>BS 4.03 . 07 >PA 33 >DO 47 - 55 03 >LA 29 43 - 54 05 20
77 d p|i4.34 >PA i5.05 >LA y50 >HA y6.25
621 tf p|>SU 4.50 53 >PA 17 f19 f22 f24 f26 f28 f30 35 f38 44 51
49 d p|c5.09 >PA 36 >LA 6.20 >HA 54
527 ts p|>BS 5.40 . 44 >PA 6.12 >CO 30 >LA 59 >HA 7.36
29 d p|g6.21 >PA g46 >HA g8.01
69 d p|c6.43 >PA 7.10 >LA 53 >HA 8.28
41 d p|c6.55 >PA 7.22 >LA 8.05 >HA 40
71 d p|c7.14 >PA 42 >LA 8.28 >HA 9.04
31 d p|c7.38 >PA 8.03 >LA 46 >HA 9.20
65 d p|t7.46 >PA t8.11 >LA 55 >HA y9.30
581 d p|>BS 8.10 . 15 >PA 47 >DO 00 - 08 15 >LA 37/57 - - 21 s29 44
39 d p|t9.07 >PA t35 >LA 10.19 >HA g54
67 d p|c9.19 >PA 46 >HA 11.06
23 d p|c9.31 >PA 58 >HA 11.18
35 d p|>BS 10.25 . 30 >PA 57 >DO 11 - 20 >LA 54 >HA 12.34
37 d p|c11.51 >LA 1.02 >HA 40
61 d a|c12.29 >HA 2.16
79 d a|g1.08 >HA 2.51
11 d a|1.29 >HA 3.19'''
NM={'601':'The Governor','25':'The Metropolitan','75':'The Duquesne','33':'The St. Louisan','5':'Pennsylvania Limited','77':'The Trail Blazer','49':'The General','527':'The Susquehannock','29':'Broadway Limited','69':'The Red Arrow','41':'Cincinnati Limited','71':'The Admiral','31':'Spirit of St. Louis','65':'The Jeffersonian','39':'The Clevelander','67':'The American','23':'Manhattan Limited, The Akronite','35':'Pittsburgh Night Express','37':'Iron City Express','61':'The Pittsburgher','79':'The Pennsylvanian'}
Y=[('LA','Lancaster',0),('MO','Mountville',7.2),('CO','Columbia',11.6),('YO','York',24.7)]
YW='''15y xs a|8.50 00 10 38
25y sun a|10.05 - 25 53
75y xs p|1.35 45 55 23
631y d p|5.38 - 58 26
65y xs p|9.03 - 23 51
39y sun p|10.24 - 44 12'''
HW='''# Pennsylvania Railroad, Official Guide, May 1948, page 314 (Brendan's image, 22 Dec 2026): Table 93, Philadelphia Division, Philadelphia - Harrisburg, April 25, 1948. EASTERN STANDARD TIME. New York times: Table 22; beyond Harrisburg: Table 13. Local service Philadelphia - Paoli: Table 94.
# Every stop between Philadelphia and Harrisburg: use these rows for the trains also in Table 13. The electric engines run through; motor trains: 605, 609, 617, 619, 621 (to Parkesburg or Lancaster).
# Signs: c to receive; d to discharge; e Saturdays to discharge; g for points west of Pittsburgh; i for Altoona and beyond; n Sundays on signal; s Sundays only; t for Lancaster, Pittsburgh and beyond; y for Pittsburgh and beyond.
# Lancaster - Columbia - York: the connecting trains are in Table 102 with their numbers (551 - 565). 61's York time is that of a sleeping car by Harrisburg.
'''
if __name__=='__main__':
    o=emit('t093w','93 Philadelphia - Harrisburg',P(W,[x[0] for x in L]),L,False,NM)[0]
    open('timetables_prr/src/p314_table93w.txt','w').write(HW+'\n'.join(o))
    # ---- page 315, eastward
    T=[(k,m,103.2-d) for k,m,d in L[::-1]]
    i=[x[0] for x in T].index('TH');T=T[:i]+[('TH','Philadelphia (30th St.) ar',102.3),('SU','Philadelphia (Broad St. Suburban Station) ar',103.2),('BS','Philadelphia (Broad St.) ar',103.2),('NP','North Philadelphia ar',103.3)]
    X.OPT|={'BS','TH'}
    S='''16 d a|2.40 >NP d4.35
22 d a|2.50 >NP d4.44
60 d a|2.58 >NP d5.21
38 d a|3.06 >PA z4.35 >NP d5.02
70 d a|3.49 >PA z5.18 >NP d47
36 d a|3.50 >PA 5.10 >TH d36 . 40
604 d a|3.55 >LA 4.29/48 >PB 5.14 22 - 31 - - f39 - f45 h55 00 >TH d25 . 30
66 d a|4.22 >PA z5.50 >NP d6.15
48 d a|4.40 >LA 5.22 >PA d6.07 >NP d34
40 d a|4.53 >PA 6.17 >NP d44
76 d a|5.11 >PA z6.57 >NP z7.20
28 d a|5.17 >PA n6.38 >NP d7.03
618 xs a|>LA 5.40 f50 f54 01 f11 f17 f22 30 39 43 47 55 f58 f00 03 f06 14 19 - 23 25 - 28 - 31 33 - 36 38 - 41 - - 45 - 52 55
68 d a|5.27 >LA 6.00 >PA d49 >NP d7.16
620 ts a|>PB 6.41 48 - 56 >PA 7.14 >TH 37 40
580 d a|5.37 50 01 - 10 25/40 >PB s7.04 11 - 20 >PA 38 >TH d8.02 . 10
30 d a|6.28 >LA 7.07 >PA z53 >NP d8.21
600 d a|6.45 >LA 7.18 >CO 48 >PA 8.07 >TH d31 . 35
64 d a|6.51 >LA 7.36 >PA z8.23 >NP d52
42 d a|7.39 >LA 8.13 >CO 43 >PA 9.03 >NP d31
2 d a|8.07 >LA 41 >PA z9.27 >NP d53
526 xs a|8.12 24 33 - 41 55 >PB 9.19 28 - 37 >PA 52 >TH d10.16 . 20
14 d a|9.30 >LA 10.07 >PA 55 >NP d11.19
32 d p|1.00 >LA 45 >PA 2.30 >NP d55
72 d p|1.42 >LA 2.17 >CO 48 >PA 3.07 >NP d32
54 d p|1.49 >LA 2.30 >PA 3.17 >NP d41
610 ts p|>PB 4.18 25 - 33 >PA 49 f51 53 55 57 59 01 03 05 07 09 11 13 15 17 19 21 24 30 33
624 xs p|4.15 28 38 44 49 12 >PB 44 57 - 07 >PA 25 >TH d51 . 55
622 tf p|>PB 6.00 07 f13 17 f24 f26 f29 f31 f33 f37 55 f57 59 01 03 05 07 09 11 13 15 17 19 21 23 25 27 30 36 39
570 d p|5.15 27 36 - 44 58 >PB s6.20 28 - 37 >PA 53 >TH d7.17 . 21
74 d p|6.15 >LA 50 >PA 7.37 >NP 8.05
24 d p|6.25 >LA 7.05 >CO 36 - s44 >PA 57 >TH d8.21 . 30
46 d p|8.48 - 9.06 >LA 28 >CO 10.00 >PA 23 >TH d47 . 55 11.44
18 d a|12.51 >LA 1.33 >CO 2.04 >NP 54'''
    N2={'16':'Iron City Express','22':'Manhattan Limited','60':'The Pittsburgher','38':'The Clevelander','70':'The Admiral, The Akronite','36':'Philadelphia Night Express','66':'The American','48':'The General','40':'Cincinnati Limited','76':'The Trail Blazer','28':'Broadway Limited','68':'The Red Arrow','30':'Spirit of St. Louis','600':'The Governor','64':'The Jeffersonian','42':'The Rainbow','2':'Pennsylvania Limited','526':'The Susquehannock','32':'The St. Louisan','72':'The Juniata','54':'Gotham Limited','74':'The Duquesne','46':'The New Englander'}
    Z=[(k,m,24.7-d) for k,m,d in Y[::-1]]
    YE='''600y d a|6.22 50 - 10
32y xs p|12.33 01 11 21
624y xs p|4.15 43 - 03
570y sun p|4.47 15 - 35
46y d p|7.50 18 - 38'''
    HE='''# Pennsylvania Railroad, Official Guide, May 1948, page 315 (Brendan's image, 22 Dec 2026): Table 93, Harrisburg - Philadelphia, April 25, 1948. EASTERN STANDARD TIME. New York times: Table 22; west of Harrisburg: Table 13. Local service Paoli - Philadelphia: Table 94.
# 604 from Pittsburgh is No. 16's section (9.00 p.m. both, Altoona 11.53). Dots: New York passengers change at 30th Street.
# Signs: d to discharge; f on signal; h stops week-days only; n (natural) on notice to discharge from west of Pittsburgh; s Sundays only; z to leave passengers from Pittsburgh and points west.
# York - Columbia - Lancaster: the connecting trains are in Table 102 with their numbers (550 - 564).
'''
    o=emit('t093e','93 Harrisburg - Philadelphia',P(S,[x[0] for x in T]),T,False,N2)[0]
    open('timetables_prr/src/p315_table93e.txt','w').write(HE+'\n'.join(o))
