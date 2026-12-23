import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
B=[('BA','Baltimore (Penna. Station)',0),('ED','Edmondson (Baltimore)',2.7),('FR','Frederick Road (Baltimore)',4.1),('HA','Halethorpe',7.2),('HM','Harman',12.9),('OD','Odenton',17.8),('PX','Patuxent',20.6),('BO','Bowie',24.8),('GD','Glenndale',27.3),('SB','Seabrook',28.9),('LM','Lanham',30.3),('LO','Landover',33.0),('CV','Cheverly',34.5),('WA','Washington (Union Station) ar',40.1)]
s='''135 d a|12.30 >WA 1.10
141 d a|1.03 >WA 45
145 mt a|2.13 >OD 34 >WA 00
161 mt a|2.54 >WA 35
449 mt a|4.00 >WA 50
431 ws a|4.07 >WA 00
101 d a|4.30 >WA 15
407 ts a|4.35 41 44 f48 f56 f03 f07 15 19 22 25 29 - 40
405 ts a|5.30 37 41 45 - 55 - 03 f05 08 - - - 25
411 xs a|5.37 44 - - 57 06 f10 18 23 26 29 33 36 45
538 d a|6.07 >WA 55
107 d a|6.15 22 26 31 - 42 - 50 >WA 10
504 d a|6.57 n04 >WA 40
119 d a|7.12 >WA 00
568 d a|7.47 >WA 30
401 ts a|8.15 >OD 34 - 41 >WA 00
117 d a|8.40 >WA 20
574 d a|8.55 >WA 35
530 d a|9.28 >WA 10
131 d a|10.02 >BO s27 - s30 >WA 45
109 d a|10.43 >WA 25
502 d a|10.50 >BO 18 >WA 35
169 d a|11.27 >OD 48 >WA 10
111 d a|11.48 >WA 30
115 d p|12.43 >WA 25
121 d p|1.42 >WA 25
123 d p|2.45 >WA 25
125 d p|3.43 >BO 09 >WA 25
419 ts p|4.20 26 28 31 42 50 f55 13 f19 f23 f27 - - 40
554 d p|4.29 >WA 10
175 d p|4.45 >WA 30
129 d p|5.50 >WA 30
153 d p|6.24 >WA 05
177 d p|7.42 >WA 25
562 d p|7.59 >WA 40
429 xf p|8.40 >OD 00 - 07 >WA 25
544 d p|8.48 >WA 30
155 d p|8.53 >WA 35
137 d p|9.42 >WA 25
171 d p|10.04 >WA 45
143 d p|10.40 >WA 20'''
n='''440 mon a|12.35 >BO f53 - 01 >BA 21
400 tu a|1.30 >BO f48 - 55 >BA 15
Adv.118 d a|4.45 >BA 30
404 ts a|5.48 - - 01 04 07 12 19 25 31 43 50 53 01
116 d a|6.00 >BA 42
120 d a|7.00 >BA 43
571 d a|7.10 >BO 27 - 36 >BA 56
124 d a|8.00 >BA 42
174 d a|9.00 >BA 41
126 d a|10.00 >BA 42
130 d a|11.00 >BA 43
176 d p|12.00 >BA 42
47 d p|12.30 >BA 10
132 d p|1.00 >BA 43
412 xs p|1.05 - f16 f20 f24 f27 32 - 42 f49 >BA 05
170 d p|2.00 >BA 42
152 d p|3.00 >BA 41
168 d p|3.10 >BA 57
420 d p|3.30 >BO s46 - 54 - - v08 11 19
142 d p|4.00 >ED v36 45
422 ts p|4.10 19 21 25 28 31 37 f44 50 57 08 13 18 25
428 tf p|4.48 >ED 25 33
154 d p|5.00 >BA 43
424 xs p|5.23 f31 f34 38 41 43 48 f55 59 f05 f13 17 20 27
569 d p|5.30 >BA 10
156 d p|6.00 >BA 43
531 d p|6.20 >BA 00
100 sun p|7.00 >BA 42
158 xs p|7.00 >BA 48
523 d p|7.20 >BA 01
539 d p|7.50 >BA 30
160 xs p|8.00 >BA 40
198 sun p|8.00 >BA 41
575 d p|8.25 >BA 05
162 d p|8.30 - - f43 f47 f51 56 - 04 >BA 25
150 d p|9.00 >BA 43
172 d p|10.00 >BA 43
51 d p|10.25 >BA 05
102 d p|11.59 >BA 44'''
NM=dict(X.NAMES);NM.update({'538':'Manhattan Limited, The Sunshine Special, The Clevelander','504':'The American','568':'The Red Arrow','530':'Spirit of St. Louis','502':'Pennsylvania Limited','554':'Gotham Limited','544':'The Duquesne','47':'The St. Louisan','569':'The Red Arrow','531':'Spirit of St. Louis, The Jeffersonian','539':'The Clevelander, Manhattan Limited, The American','575':'The Sunshine Special, Dominion Express','51':'The Statesman, The Pennsylvania[n]'})
nm={'BA':'Baltimore (Penna. Station) ar','WA':'Washington (Union Station)'}
Q=[(k,nm.get(k,m),40.1-d) for k,m,d in B[::-1]]
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 309 (Brendan's image, 22 Dec 2026): Table 76, Baltimore - Washington, April 25, 1948. EASTERN STANDARD TIME. Every stop; the Fort George G. Meade rows are buses from Odenton (left out).
# The 500s are the Washington sections of the western trains, Harrisburg - Washington (Table 90).
# Days: as printed at Baltimore. 145 (x Mondays, also July 6), 449 the same; 161 runs Tuesday July 6 instead of Monday July 5 (it left New York on July 5): Mondays otherwise. 431 not July 6.
# Baltimore is the leaving time southward (Table 73 the arriving time) and the arriving time northward. n (natural sign) 504 at Edmondson: daily except Saturday and Sunday; s Sundays only; v to discharge, daily except Sunday; f on signal.
# 160 arrives Baltimore 8.40 here and in Table 20; 102 12.44.
'''
if __name__=='__main__':
    o=emit('t076s','76 Baltimore - Washington',P(s,[x[0] for x in B]),B,False,NM)[0]+emit('t076n','76 Washington - Baltimore',P(n,[x[0] for x in Q]),Q,False,NM)[0]
    open('timetables_prr/src/p309_table76.txt','w').write(H+'\n'.join(o))
