import sys;sys.path.insert(0,'tools')
import prr_t22 as X
from prr_t22 import emit
X.OPT|={'BS'}
L=[('NP','North Philadelphia',-5.5),('BS','Philadelphia (Broad St.)',0),('TH','Philadelphia (30th St.)',.9),('SH','Sharon Hill',7.2),('GL','Glenolden',8.3),('MO','Moore (Prospect Park)',9.5),('RP','Ridley Park',10.4),('CH','Chester',13.4),('LA','Lamokin Street (Chester)',14.3),('MH','Marcus Hook',17.1),('CL','Claymont',19.5),('EM','Edge Moor',23.9),('WI','Wilmington',26.7),('NE','Newport',30.5),('ST','Stanton',32.9),('RU','Ruthby',35.9),('NK','Newark (Delaware)',38.7),('IH','Iron Hill',41.4),('EL','Elkton',44.6),('NO','North East',50.9),('CT','Charlestown',53.5),('PR','Principio',56.7),('PE','Perryville',58.9),('HG','Havre de Grace',60.1),('AB','Aberdeen',64.9),('PM','Perryman',68.5),('BU','Bush River',71.3),('OP','Otter Point',72.0),('ED','Edgewood',74.6),('MG','Magnolia',76.6),('GU','Gunpowder',77.8),('HP','Harewood Park',79.4),('CS','Chase',80.5),('BE','Bengies',82.9),('MR','Middle River',84.8),('SR',"Stemmer's Run",86.4),('BI','Biddle Street (Baltimore)',93.8),('BA','Baltimore (Penna. Station) ar',95.1),('WA','Washington (Union Station) ar',135.2)]
X.D['mt']='Mon,Tue';X.D['ws']='Wed,Thu,Fri,Sat,Sun'
s='''449 mt 2.05a|BS 2.05 TH 2.12 CH 2.29 WI 2.47 BA 4.00 WA 4.50
101 d 2.24a|NP 2.24 TH 2.43 CH 2.59 WI 3.17 BA 4.21 WA 5.15
107 d 2.42a|NP 2.42 WI 4.21 EL 4.43 NO 4.51 PE 5.05 HG 5.12 AB 5.23 BA 6.00 WA 7.10
415 xs 4.00a|BS 4.00 TH 4.05 SH 4.15 GL 4.19 MO 4.26 RP 4.29 CH 4.40 MH 4.48 CL 4.52 EM 4.57 WI 5.12 NE 5.19 ST 5.24 RU f5.28 NK 5.33 IH f5.36 EL 5.41 NO 5.52 CT 5.56 PE 6.08 HG 6.12 AB 6.21 PM 6.27 BU f6.30 OP f6.32 ED 6.36 MG 6.39 GU f6.42 HP f6.44 CS 6.47 BE f6.50 MR f6.53 SR f6.56 BI 7.07 BA 7.10
119 d 4.56a|NP 4.56 TH 5.18 WI 5.57 BA 7.05 WA 8.00
401 ts 6.05a|BS 6.05 TH 6.09 CH 6.26 WI 6.45 NK 6.59 EL 7.04 NO 7.12 PE 7.23 HG 7.29 AB 7.38 PM 7.44 ED 7.52 BA 8.15 WA 9.00
117 d 7.01a|NP 7.01 TH 7.11 WI 7.40 BA 8.40 WA 9.20
131 d 8.00a|NP 8.00 TH 8.12 CH z8.27 WI 8.45 NK 8.58 EL 9.08 PE 9.25 BA 10.02 WA 10.45
109 d 9.00a|NP 9.00 TH 9.10 WI 9.39 BA 10.43 WA 11.25
169 d 9.11a|NP 9.11 TH 9.27 CH 9.45 WI 10.02 EL 10.23 PE 10.42 HG 10.47 BA 11.22 WA 12.10
111 d 10.00a|NP 10.00 TH 10.11 WI 10.45 BA 11.48 WA 12.30
417 sat 10.33a|BS 10.33 TH 10.37 SH 10.48 GL 10.52 MO 10.56 RP 10.58 CH 11.07 LA 11.09 MH 11.13 EM f11.21 WI 11.28 NE f11.34 NK 11.43 IH f11.46 EL 11.49 NO 12.02 CT 12.04 PE 12.12 HG 12.16 AB 12.23 PM 12.27 OP f12.31 ED 12.35 GU f12.41 HP f12.43 CS 12.45 BE f12.48 MR f12.51 BI 1.03 BA 1.07
115 d 11.00a|NP 11.00 TH 11.10 WI 11.39 BA 12.43 WA 1.25
121 d 12.01p|NP 12.01 TH 12.10 WI 12.39 BA 1.42 WA 2.25
123 d 12.59p|NP 12.59 TH 1.09 CH 1.25 WI 1.42 BA 2.45 WA 3.25
421 xs 1.20p|BS 1.20 TH 1.24 SH 1.37 GL 1.41 MO 1.45 RP 1.47 CH 1.57 LA 1.59 MH 2.05 CL f2.10 EM f2.18 WI 2.32 NE f2.38 NK 2.51 EL 3.00 NO 3.08 CT 3.12 PE 3.22 HG 3.27 AB 3.34 PM 3.40 OP f3.45 ED 3.51 MG 3.57 HP f4.01 CS 4.04 BE f4.07 MR f4.10 BI 4.23 BA 4.26
125 d 2.00p|NP 2.00 TH 2.09 WI 2.38 ED n3.22 BA 3.43 WA 4.25
175 d 2.58p|NP 2.58 TH 3.09 WI 3.39 BA 4.45 WA 5.30
425 xs 3.27p|BS 3.27 TH 3.32 CH 3.53 LA 3.55 MH 4.01 CL 4.05 EM 4.12 WI 4.24 NE 4.30 ST 4.33 RU f4.36 NK 4.41 IH f4.45 EL 4.49 NO 4.57 CT 5.01 PR f5.04 PE 5.17 HG 5.21 AB 5.28 PM 5.34 BU f5.37 OP f5.39 ED 5.43 MG 5.46 GU f5.49 HP f5.51 CS f5.53 BE f5.56 MR f5.59 BI 6.12 BA 6.15
427 sun 3.30p|BS 3.30 TH 3.34 SH 3.45 GL 3.49 MO 3.53 RP 3.55 CH 4.04 LA 4.06 MH 4.12 CL f4.17 EM f4.24 WI 4.35 NE f4.41 ST f4.44 NK 4.52 IH f4.56 EL 5.00 NO 5.08 CT f5.12 PE 5.21 HG 5.25 AB 5.31 PM 5.37 BU f5.40 OP f5.42 ED 5.45 MG 5.47 GU f5.50 HP f5.53 CS f5.55 BE f5.58 MR f6.01 BI 6.14 BA 6.17
129 d 4.02p|NP 4.02 TH 4.12 CH 4.29 WI 4.44 PE 5.15 BA 5.50 WA 6.30
153 d 4.49p|NP 4.49 TH 4.57 WI 5.24 BA 6.24 WA 7.05
177 d 6.01p|NP 6.01 TH 6.11 WI 6.40 BA 7.42 WA 8.25
429 ns 6.40p|TH 6.40 CH 6.58 WI 7.17 NK 7.30 EL 7.36 PE 7.53 HG 7.56 AB 8.05 ED 8.15 BA 8.35 WA 9.25
155 d 7.02p|NP 7.02 TH 7.18 WI 7.48 BA 8.53 WA 9.35
137 d 8.00p|NP 8.00 TH 8.10 WI 8.40 BA 9.42 WA 10.25
171 d 8.24p|NP 8.24 TH 8.34 WI 9.03 BA 10.04 WA 10.45
143 d 8.57p|NP 8.57 TH 9.07 CH 9.23 WI 9.38 BA 10.40 WA 11.20
135 d 10.08p|NP 10.08 TH 10.27 WI 11.02 NK b11.17 PE u11.39 AB u11.48 BA 12.16 WA 1.10
141 d 11.11p|NP 11.11 TH 11.22 CH 11.38 WI 11.55 BA 12.57 WA 1.45
145 mt 11.58p|NP 11.58 TH 12.10 CH 12.28 WI 12.45 NK 12.58 EL 1.05 PE 1.21 AB 1.32 ED 1.44 BA 2.13 WA 3.00
161 mt 1.03a|NP c1.03 TH c1.12 CH 1.28 WI 1.44 AB 2.20 ED 2.32 BA 2.54 WA 3.35
431 ws 1.00a|BS 1.00 TH 1.14 CH 1.40 WI 2.17 EL 2.41 PE 2.58 BA 3.32 WA 5.00'''
s=s.replace('145 mt','145 sj').replace('161 mt','161 sj').replace('429 ns','429 xf')
X.D['xf']='Mon,Tue,Wed,Thu,Fri,Sun'
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 306 (Brendan's image, 22 Dec 2026): Table 73, Philadelphia - Baltimore - Washington, southward, April 25, 1948. EASTERN STANDARD TIME.
# Every stop between Philadelphia and Baltimore: use these rows for the trains also in Tables 19 and 20. New York times are left to Table 22. 103 (The Edison) prints only Baltimore and Washington.
# Days in the target week as in Table 19; 145 and 161 are named by the day they leave New York (Sunday, July 5): south of North Philadelphia it is the next morning. 415, 417, 421, 425, 427 are only here.
# 415 arrives Washington 8.30 a.m. only by a connecting train. Local trains to Wilmington: page 308.
# n = stops week-days except July 5, only to receive (125 at Edgewood); z = Sat. and Sun. only (131 at Chester); u = week-days only (135 at Perryville and Aberdeen); b to discharge, c to receive; f on signal. Perryville (Bainbridge): a bus to the Naval Training Station, not a train.
'''
o=emit('t073s','73 Philadelphia - Wilmington - Baltimore - Washington',s,L,False,{})[0]
open('timetables_prr/src/p306_table73s.txt','w').write(H+'\n'.join(o))
