import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
X.D['tu']='Tue,Wed,Thu,Fri,Sat,Sun'
L=[('AL','Altoona',0),('GA','Gallitzin',11.8),('CR','Cresson',14.5),('LI','Lilly',17.5),('CS','Cassandra',19.3),('PO','Portage',21.4),('WL','Wilmore',23.9),('SU','Summerhill',26.2),('SF','South Fork',28.1),('CN','Conemaugh',35.0),('JO','Johnstown',37.5),('SE','Seward',46.8),('NF','New Florence',50.9),('LK','Lockport',54.9),('BO','Bolivar',56.5),('TO','Torrance',61.6),('GR','Gray',63.5),('HS','Hillside',65.5),('MW','Millwood',67.3),('DE','Derry',68.9),('LA','Latrobe',73.8),('DN','Donohoe',79.0),('GB','Greensburg',83.1),('RB','Radebaugh',85.0),('GV','Grapeville',86.7),('JE','Jeannette',87.2),('PN','Penn',88.7),('MA','Manor',90.2),('SH','Shafton',91.6),('IR','Irwin',92.5),('LR','Larimer',93.6),('AR','Ardara',94.8),('TR','Trafford',96.9),('PC','Pitcairn',98.5),('WI','Wilmerding',100.1),('TC','Turtle Creek',101.2),('EP','East Pittsburgh',101.7),('BE','Bessemer',103.0),('BR','Braddock',103.8),('CO','Copeland',104.3),('HA','Hawkins (Rankin)',104.9),('SW','Swissvale',105.8),('ED','Edgewood',106.6),('WK','Wilkinsburg',107.3),('HW','Homewood',108.3),('EL','East Liberty',109.3),('RO','Roup',110.2),('SY','Shadyside',110.7),('PI','Pittsburgh (Penna. Station)',113.9)]
w='''541 tf a|>GB 4.47 51 54 56 00 04 07 11 15 18 22 25 29 32 34 37 39 41 43 46 49 52 55 58 00 02 10
631 d a|>DE 4.45 59 - 15 f20 f24 26 30 34 37 40 43 46 50 53 57 00 03 06 09 11 14 17 19 22 25 28 30 32 40
35 d a|3.30 >JO 4.40 >TO 5.08 >GB 35 >EL 6.23 >PI 35
633 tf a|>DE 5.20 31 >GB 45 >JE 52 >MA 58 >IR 6.02 >EP 15 >WK 28 >EL 33 >PI 45
37 d a|4.12 >EL 6.42 >PI 55
543 ts a|>GB 5.49 54 58 00 04 08 11 14 19 22 26 29 33 36 39 42 44 46 49 52 54 57 00 03 05 07 15
635 ts a|>DE 5.37 50 f58 06 f10 z14 17 20 24 26 30 33 - 38 z41 45 - 49 - 54 - - 00 z02 04 - 09 - - 20
51 d a|4.22 >JO 5.28 >LA 6.10 >GB 28 >EP b7.00 >EL 13 >PI 25
545 tf a|>GB 6.29 f33 - 37 40 44 47 50 53 56 00 03 07 - 11 14 16 18 - 22 24 27 30 33 35 37 45
637 ts a|>DE 6.22 33 >GB 49 >JE 56 >MA 7.02 >IR 06 >EL 29 >PI 40
61 d a|d5.01 >EL d7.39 >PI 50
79 d a|5.18 >PI 7.55
13 d a|9.55 s31 37 >JO 11.08 >TO y36 >LA 52 >GB 12.09 >EL 48 >PI 1.00
639 ts p|>DE 1.37 49 - 05 09 12 16 20 24 - 32 35 - 42 48 54 - 01 - 05 - - 12 14 17 - 23 - - 35
25 d p|1.17 >JO 2.19 >GB 3.10 >EL 49 >PI 4.00
675 sun p|1.25 >CR 56 >PO 2.06 >SF 14 >JO 29 42 48 >BO 55 03 >DE 13 21 >GB 34 >JE 43 >MA 49 >IR 54 >PC 4.02 05 >WK 20 >EL 24 >PI 35
15 xs p|1.25 >CR 56 >PO 2.06 >SF 14 >JO 31 44 50 >BO 57 07 >DE f18 27 >GB 44 >JE 53 >MA 59 >IR 4.04 >PC 12 15 >WK 30 >EL 37 >PI 50
551 sat p|>GB 5.00 >JE 09 >MA 14 >IR 19 22 >TR 26 29 33 >EP 37 >BR 41 43 >SW 47 >WK 52 55 58 >PI 6.10
553 mf p|>GB 5.00 >JE 10 >MA 15 >IR 20 23 >TR 28 32 38 >EP 46 >BR 53 55 >SW 6.03 >WK 10 13 18 >PI 30
75 d p|4.41 >JO 5.41 >LA 6.20 >GB 34 >EL 7.12 >PI 25
19 d p|5.25 43 51 56 l59 02 l05 08 12 - 40 54 01 - 09 21 >DE 29 43 >GB 8.20 >JE 42 >MA 48 >IR 55 >PC 9.05 10 >BR 18 >SW 23 >WK 28 >EL 35 >PI 50
33 d p|6.06 >PI 8.36
47 d p|6.33 >JO 7.37 >LA 8.18 >GB 32 >EL 9.08 >PI 20
5 d p|8.19 >PI 10.55
77 d p|8.50 >PI 11.21
49 d p|9.21 >PI 11.52
59 d p|9.50 >PI 12.19
69 d p|10.56 >JO 11.57 >PI 1.30
41 d p|11.06 >PI 1.37
71 d p|11.35 >PI 2.06
31 d p|x11.48 >PI 2.18
65 d a|12.02 >PI 2.31
39 d a|x1.26 >PI 4.00
67 d a|1.43 >PI 4.15
23 d a|2.11 >JO 3.13 >PI 4.43'''
e='''68 d a|12.09 >AL 2.40
76 d a|12.18 >AL 2.48
28 d a|12.26 >AL d2.56
58 d a|12.54 >AL 3.24
30 d a|1.31 >AL 4.06
64 d a|1.51 >AL 4.29
42 d a|2.33 >AL 5.08
2 d a|2.56 >AL 5.26
14 d a|3.08 >GB 51 >JO 4.50 >CR 5.35 >AL 6.06
670 xs a|3.15 >EL 25 >WK 30 >BR 41 >EP 46 >WI 51 56 >IR 4.11 >MA 17 >JE 32 >GB 58 >LA 5.24 41 f44 48 f52 29 38 41 49 56 30 38 54 00 05 13 - 23 50 59 25
542 ts a|6.05 13 15 18 21 25 27 30 33 35 38 - 46 - 58 05 09 - - 20 27 30 - 38 40 44 50
32 d a|8.05 >JO 9.34 >AL 10.37
72 d a|8.15 >EL 26 >GB 58 >LA 9.10 >JO 52 >AL 10.55
54 d a|8.55 >JO 10.24 >AL 11.25
24 d a|9.05 >EL 17 >WK 23 >BR 30 >EP 35 >WI 42 >IR 55 >JE 10.05 >GB 23 >LA 40 51 >TO 11.05 15 >JO 12.05 >SF 22 >PO 34 >CR 55 y03 30
630 sat p|12.20 >EL 31 34 37 39 41 - 44 46 >EP 50 >WI 53 56 59 >IR 1.07 >MA 11 >JE 17 >GB 27 >LA 39 47
74 d p|1.00 >EL 11 >GB 44 >LA 56 >JO 2.36 >AL 3.40
548 ts p|2.10 >EL 21 24 28 30 33 - 36 39 f41 48 - 54 58 02 - 08 12 f14 17 21 28 31 - 40
550 mf p|2.30 38 40 42 45 48 50 52 55 57 59 01 04 - 08 15 19 23 26 29 32 35 39 42 44 f48 52
552 tu p|2.52 >EL 3.03 06 09 11 14 16 18 20 22 28 30 33 37 41 45 48 52 54 57 01 05 f07 f12 16
46 d p|3.00 >EL c11 >GB 45 >LA 58 >TO 4.12 >JO 42 >CR 5.18 >AL 50
632 tf p|3.30 >EL 41 >EP 53 >WI 57 >IR 4.09 >MA 13 >JE 18 >GB 28 >LA 40 50
554 tf p|3.40 48 50 52 55 58 00 02 05 07 09 11 14 16 20 24 27 31 34 37 40 43 47 51 f53 57 01
634 ts p|4.18 >EL 28 k30 k32 k33 k35 >BR 38 >WI k44 k46 k48 >LR 52 55 >MA 59 >JE 5.05 >GB 14 >LA 28 38
556 tf p|4.50 >EL 5.02 05 08 11 14 17 20 22 - 28 30 32 36 39 43 46 50 - 54 58 02 f04 f08 12
674 d p|5.30 38 40 44 47 50 52 55 57 59 04 - w08 - 15 19 23 - 30 35 - 40 43 50 - f55 07 >LA 24 35 >TO 50 58 - 05 12 33 >SF 51 >PO 9.02 >CR 26 34 00
18 d p|5.40 >EL 52 >WK s55 >EP 6.06 >WI s10 >GB 38 >LA 56 06 >TO 23 s30 - s40 >JO 8.00 >CR 50 >AL 9.27
16 d p|9.00 >EL c11 >GB 45 >LA 59 >JO 10.42 >AL 11.53
22 d p|9.40 >AL 12.15
60 d p|10.00 >EL c10 >AL 12.33
38 d p|10.10 >AL 12.40
36 d p|10.30 >EL c41 >GB 11.13 >JO 12.08 >AL 1.15
70 d p|10.47 >AL 1.25
66 d p|11.13 >AL 1.58
638 xs p|>PC 11.20 >IR 34 38 41 44 48 50 f57 59 - 10 20
48 d p|11.42 >AL 2.16
40 d p|11.50 >AL 2.30'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 323 - 325 (Brendan's images, 22 Dec 2026): Table 133, Pittsburgh Division, Altoona - Pittsburgh, both ways, April 25, 1948. EASTERN STANDARD TIME.
# Every stop: use these rows for the trains also in Table 13. Additional trains Pittsburgh - North Trafford: Table 116.
# Days: "will not run holidays" (Note: May 31, July 5, Sept. 6) = Tuesday on. The sharp sign here = daily except Saturday and Sunday; 550 and 553 have no holiday note: Monday - Friday. 552 has the daily sign with the holiday note.
# 638 leaves Pitcairn daily except Sunday; Latrobe and Derry after midnight. 51 is one train (columns 51, 37-51, 35-51: cars from Nos. 37 and 35).
# x = 31 and 39 print a dash at Altoona here: the time is Table 103's.
# Signs: b on notice to discharge; c to receive; d to discharge; f on signal; k (the black square, page 325) and z Saturdays only; l regular stop daily except Sunday; s Sundays only; w weekdays only; y Sundays only on signal westward (13 at Torrance), Saturdays only eastward (24 at Gallitzin).
'''
if __name__=='__main__':
    o=emit('t133w','133 Altoona - Pittsburgh',P(w,K(L)),L,False,{})[0]+emit('t133e','133 Pittsburgh - Altoona',P(e,K(R(L))),R(L),False,{})[0]
    open('timetables_prr/src/p323_325_table133.txt','w').write(H+'\n'.join(o))
