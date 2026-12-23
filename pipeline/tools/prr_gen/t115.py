import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
A=[('PI','Pittsburgh (Penna. Station)',0),('FO','Fourth Avenue (Pittsburgh)',.5),('TH','Thirtieth Street (Pittsburgh)',3.0),('HA','Hays',5.8),('ME','Mesta',6.6),('HO','Homestead',7.4),('MU','Munhall',8.2),('DU','Duquesne',11.7),('SD','South Duquesne',12.6),('DR','Dravosburg',15.4),('WI','Wilson',18.4),('CL','Clairton',20.0),('WE','West Elizabeth',21.8),('FL','Floreffe',23.4),('EL','Elrama',23.8),('CO','Courtney',28.0),('MO','Monongahela',30.7),('DO','Donora',35.2),('WC','West Columbia',35.9),('WM','West Monessen',39.4),('CH','Charleroi',40.5),('BV','Belle Vernon',41.9),('AL','Allenport',44.5),('ST','Stockdale',45.6),('RO','Roscoe',46.6),('CC','Coal Centre',49.3),('CA','California',49.9),('WB','West Brownsville Junction',52.8),('BR','Brownsville',54.3)]
s='''806 xs a|8.10 13 - - f24 33 - 45 - 52 f56 01 09 13 16 - 33 46 - - 56 08 - - - - 22 27 35
804 sat p|1.00 02 09 - f15 19 f21 29 f31 37 42 45 51 - 55 f02 08 15 - f21 25 f27 f30 - f35 f40 42 47 55
812 tf p|4.19 21 28 - 35 38 f40 48 50 56 01 04 08 - 12 - 25 32 - f39 43 f45 - - f53 - 00 05 14
814 mon p|4.19 22 29 b35 b38 45 f48 56 f58 04 10 16 20 f23 26 f34 43 53 - f59 08 f11 f14 - f20 f28 35 40 49
810 ts p|4.47 50 - b01 b04 11 f14 22 f24 30 36 42 46 f49 52 f00 10 20 - f26 35 f38 f41 - f47 f55 02 07 17'''
n='''807 ts a|4.50 57 02 04 10 - f14 19 22 25 30 33 42 48 57 f59 02 07 10 15 21 24 29 33 f35 - 45 - 55
801 xs a|5.55 03 08 - - - - - 23 - - 33 40 - - - 55 00 03 08 f13 17 - 25 - - - - 45
815 xs p|5.20 - 30 - 35 f38 42 48 52 - - 09 24 - 38 - 42 47 - 58 - 09 - 18 - - - - 40'''
X.D['mon']='Mon'
B=[('PI','Pittsburgh (Penna. Station)',0),('SH','Shadyside',3.2),('EL','East Liberty',4.6),('HO','Homewood',5.6),('WK','Wilkinsburg',6.6),('ED','Edgewood',7.3),('SW','Swissvale',8.1),('HA','Hawkins (Rankin)',9.0),('CO','Copeland',9.6),('BR','Braddock',10.1),('BE','Bessemer',10.9),('EP','East Pittsburgh',12.2),('TC','Turtle Creek',12.7),('WI','Wilmerding',13.8),('PC','Pitcairn',15.4),('TR','Trafford',17.0),('NT','North Trafford',17.4)]
e='''512 tf a|5.10 18 23 26 29 31 34 36 39 41 44 47 50 53 57
520 tf a|5.30 38 43 46 49 51 54 56 58 01 03 07 09 13 16 20 22
522 xs a|5.55 03 07 10 13 15 18 21 24 27 30 34 36 38 42 46 48
526 tf p|1.30 38 42 45 48 50 52 55 57 59 01 04 - 09 13 17 20
502 tf p|4.10 18 22 25 28 31 36
528 tf p|4.25 33 38 41 45 47 49 52 54 56 58 01 03 06 10 13 16
514 xs p|9.05 13 17 20 23 25 28 31 34 36 f38 41 - 44 48'''
w='''513 tf a|>PC 6.23 27 30 32 - 37 39 - 44 47 50 53 - - 05
521 tf a|6.40 43 46 50 52 54 - 59 01 03 06 09 12 15 18 22 30
523 tf a|7.26 29 32 36 - 40 - 45 47 49 52 55 57 00 03 07 15
519 mf p|>PC 3.15 20 - 26 30 32 35 37 40 43 46 49 53 57 05
527 tf p|3.18 20 23 26 28 31 37 39 41 43 45 48 51 54 58 02 10
529 tf p|3.50 53 57 01 04 12 15 17 19 - 22 25 27 30 33 37 45'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 322 (Brendan's image, 22 Dec 2026): Table 115 (Monongahela Division, Pittsburgh - Brownsville) and Table 116 (additional trains Pittsburgh - North Trafford), April 25, 1948. EASTERN STANDARD TIME.
# Days: the natural sign = will not run July 5; the black square = daily except Saturday and Sunday; the trident (814) = runs May 31, July 5 and Sept. 6 only: here Monday July 5. 519 has no natural sign: Monday - Friday, July 5 too.
# 801, 807 and 815 also stop at Fourth Avenue to discharge (no time printed). b = on notice to discharge.
# 806 and 815 meet the Monongahela Railway at Brownsville (its own trains, daily except Sunday): Brownsville 10.45 a.m. - Morgantown 12.20 - Fairmont 1.10 p.m.; Fairmont 2.50 - Morgantown 3.38 - Brownsville 5.10 p.m.: to build with the Monongahela Railway.
# Numbers 502, 512, 514 - 529 here are not the trains of the same numbers east of Altoona.
# Freight service only: Tables 117 (Cresson Branch), 118 (Turtle Creek), 119 (Brownsville - Uniontown), 120 (Windber), 121 (Southwest Branch), 122 (Watsontown - Millville): nothing.
'''
o=emit('t115s','115 Pittsburgh - Brownsville',P(s,K(A)),A,False,{})[0]+emit('t115n','115 Brownsville - Pittsburgh',P(n,K(R(A))),R(A),False,{})[0]
o+=emit('t116e','116 Pittsburgh - North Trafford',P(e,K(B)),B,False,{})[0]+emit('t116w','116 North Trafford - Pittsburgh',P(w,K(R(B))),R(B),False,{})[0]
open('timetables_prr/src/p322_tables115_116.txt','w').write(H+'\n'.join(o))
