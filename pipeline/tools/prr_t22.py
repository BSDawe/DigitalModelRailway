import re
D={'d':'daily','xs':'exSun','ts':'Tue,Wed,Thu,Fri,Sat','sj':'Sun,Mon','tf':'Tue,Wed,Thu,Fri','sat':'Sat','mf':'Mon,Tue,Wed,Thu,Fri','fri':'Fri','sun':'Sun','smt':'Sun,Mon,Tue','sm':'Sat,Sun','tu':'Tue,Wed,Thu,Fri,Sat,Sun','ns':'Tue,Wed,Thu,Fri,Sun'}
OPT={'JC','SU'}  # rows that are not on every train's way: '.' and not '-' where nothing is printed
# code: name, miles southward
R=[('NY','New York (Penna. Station)',0),('JC','Jersey City (Exchange Place)',1.0),('NK','Newark',10.0),('SS','Newark (South Street)',11.0),('EL','Elizabeth',15.5),('LI','Linden',18.7),('RA','Rahway',20.8),('CO','Colonia',22.9),('IS','Iselin',24.1),('MP','Menlo Park',25.4),('ME','Metuchen',27.2),('ST','Stelton',30.3),('NB','New Brunswick',32.7),('AD','Adams',36.9),('DE','Deans',39.9),('MJ','Monmouth Junction',42.4),('PL','Plainsboro',46.9),('PJ','Princeton Junction',48.4),('TR','Trenton',58.1),('MO','Morrisville',59.5),('BR','Bristol',67.8),('CH','Cornwells Heights',73.5),('TO','Torresdale',75.6),('HJ','Holmesburg Junction',78.1),('TY','Tacony',79.2),('BB','Bridesburg',81.1),('FR','Frankford',81.8),('FJ','Frankford Junction',82.7),('NP','North Philadelphia',85.9),('TH','Philadelphia (30th St.)',90.5),('SU','Philadelphia (Broad St. Suburban Station)',91.4),('BS','Philadelphia (Broad St.)',91.4)]
S='''11 d 12.01a|NK c12.16 NP 1.29
3813 smt 12.25a|NK 12.40 EL 12.48 LI 12.53 RA 12.57 ME 1.05 NB 1.14 PJ b1.33 TR 1.44/
101 d 12.30a|NK 12.47 EL 12.55 NB 1.21 TR 1.52 BR b2.02 NP 2.21 TH 2.33
107 d 12.50a|NK 1.08 NB 1.36 TR 2.08 NP 2.39
13 d 2.45a|NK 3.00 TR n3.49 NP 4.19
119 d 3.10a|NK 3.27 RA b3.41 TR 4.19 NP 4.51 TH 5.05
253 ts 4.10a|NK 4.29 EL 4.39 LI 4.45 RA 4.50 IS 4.55 ME 5.01 ST 5.05 NB 5.15 PJ 5.43 TR 5.54/6.08 MO 6.11 BR 6.25 CH 6.35 TO 6.41 HJ 6.46 TY 6.48 BB 6.53 FR 6.56 FJ 6.58 NP 7.05 TH 7.15 BS 7.19
283 sj 4.25a|NK 4.40 EL 4.48 LI 4.52 RA 4.55 ME 5.02 ST 5.06 NB 5.11 TR 5.37 BR 5.48 FJ f6.05 NP 6.11 TH 6.19 SU 6.22
187 d 5.00a|NK 5.15 TR 6.06 NP d6.35 TH d6.45 BS 6.50
117 d 5.30a|NK 5.44 NB 6.06 TR 6.31 NP 7.01 TH 7.11
255 ts 5.50a|NK 6.07 EL 6.15 LI 6.21 RA 6.25 ME 6.34 NB 6.41 MJ 6.52 PJ 7.00 TR 7.13 BR 7.25 CH 7.32 TO 7.36 NP 7.50 TH 8.00 BS 8.05
201 ts 6.00a|NK 6.14 PJ 6.50 TR 7.01 NP d7.28 TH d7.36 BS 7.40
131 d 6.30a|NK 6.45 TR 7.31 NP 8.00 TH 8.10
805 ts 7.26a|=MJ 7.26 PL 7.32 PJ 7.35 TR 7.46/
257 ts 6.55a|NK 7.12 SS 7.15 EL 7.22 LI 7.27 RA 7.33 IS f7.38 ME 7.43 NB 7.50 PJ 8.11 TR 8.22/8.42 BR 8.55 CH 9.03 TO 9.09 HJ f9.14 TY f9.16 FJ f9.20 NP 9.25 TH 9.33 BS 9.38
203 d 7.00a|NK 7.14 TR 7.58 NP d8.26 TH d8.35 BS 8.39
25 d 7.00a|NK c7.17 TR c8.05 NP 8.35
285 sj 7.05a|NK 7.21 EL 7.29 LI 7.32 RA 7.36 IS f7.41 ME 7.45 ST 7.49 NB 7.54 MJ 8.04 PJ 8.11 TR 8.21/8.43 BR 8.54 CH 9.01 TO 9.05 NP 9.18 TH 9.26 SU 9.29
109 d 7.30a|NK 7.45 TR 8.30 NP 9.00 TH 9.10
169 d 7.35a|NK 7.50 EL 7.58 NB 8.15 TR 8.40 NP 9.11 TH 9.20
205 d 8.00a|NK 8.15 TR 9.00 NP d9.29 TH d9.37 BS 9.41
3821 ts 8.15a|NK 8.32 EL 8.42 LI 8.49 RA 8.55 IS 9.01 ME 9.05 ST 9.09 NB 9.17 MJ 9.28 PJ 9.38 TR 9.48/
111 d 8.30a|NK 8.45 TR 9.31 NP 10.00 TH 10.11
207 d 9.00a|NK 9.14 TR 9.57 NP d10.24 TH d10.34 BS 10.40
1073 d 9.15a|NK 9.30 EL 9.38 NB 9.54 TR 10.19/
4203 sj 9.25a|NK 9.40 EL 9.48 LI 9.53 RA 9.57 CO f10.01 IS 10.04 ME 10.08 ST 10.12 NB 10.16 AD f10.22 MJ 10.29 PJ 10.36 TR 10.47/
115 d 9.30a|NK 9.45 TR 10.31 NP 11.00 TH 11.10
75 d 10.00a|NK 10.15 PJ 10.50 TR 11.02 NP 11.32 TH d11.41 BS 11.45
3823 ts 10.03a|=JC 10.03 NK 10.18 EL 10.26 LI 10.32 RA 10.37 IS 10.42 ME 10.47 ST f10.51 NB 10.58 TR 11.24/
121 d 10.30a|NK 10.45 TR 11.31 BR •11.41 NP 12.01 TH 12.10
211 d 11.00a|NK 11.15 NB 11.37 TR 12.01 NP d12.28 TH d12.36 BS 12.40
3827 ts 11.15a|NK 11.32 SS 11.34 EL 11.42 LI 11.50 RA 11.56 CO t12.00 IS 12.03 ME 12.08 ST t12.12 NB 12.18 DE t12.27 MJ f12.31 PL f12.36 PJ 12.41 TR 12.52/
123 d 11.30a|NK 11.45 TR 12.30 NP 12.59 TH 1.09
2507 sat 11.50a|NK 12.04 SS 12.06 EL 12.13 LI 12.18 RA 12.22 TR 1.37/
213 d 12.00p|NK 12.14 EL s12.21 TR 12.58 TO l1.14 NP d1.25 TH d1.33 BS 1.37
1075 sat 12.10p|NK 12.25 NB 12.48 PJ 1.03 TR 1.14/
125 d 12.30p|NK 12.45 NB c1.07 TR 1.32 NP 2.00 TH 2.09
261 ts 12.55p|NK 1.10 EL 1.18 LI 1.24 RA 1.29 CO t1.34 IS 1.36 ME 1.40 NB 1.48 AD 1.54 MJ 2.01 PJ 2.08 TR 2.18/3.02 BR 3.17 CH 3.28 TO 3.33 HJ 3.38 TY 3.41 BB 3.46 FR 3.49 FJ 3.51 NP 3.58 TH 4.08 BS 4.12
215 d 1.00p|NK 1.14 TR 2.00 NP d2.29 TH d2.38 BS 2.42
175 d 1.30p|NK 1.45 NP 2.58 TH 3.09
4205 sj 1.55p|NK 2.11 EL 2.21 LI 2.26 RA 2.30 ME 2.40 NB 2.48 PJ 3.06 TR 3.17/
217 d 2.00p|NK 2.14 TR 2.58 NP d3.28 TH d3.36 BS 3.40
1077 xs 2.05p|NK 2.20 NB 2.43 PJ 3.00 TR 3.10/
263 ts 2.15p|NK 2.32 EL 2.43 LI 2.51 RA 2.58 IS 3.05 ME 3.09 NB 3.18 AD 3.23 DE 3.27 MJ 3.31 PJ 3.38 TR 3.49/4.06 MO f4.09 BR 4.19 CH 4.29 TO 4.33 HJ 4.37 TY 4.39 BB f4.43 FR f4.44 FJ 4.46 NP 4.54 TH 5.04 BS 5.08
129 d 2.30p|NK 2.45 TR 3.32 NP 4.02 TH 4.12
3833 ts 2.52p|=JC 2.52 NK 3.06 SS 3.08 EL 3.15 LI 3.22 RA 3.29 CO 3.33 IS 3.36 ME 3.40 ST 3.44 NB 3.48 MJ 3.59 TR 4.17/
219 d 3.00p|NK 3.14 PJ 3.49 TR 4.00 NP d4.28 TH d4.36 BS 4.40
153 d 3.30p|NK c3.44 NP 4.49 TH 4.57
287 sj 3.50p|NK 4.06 EL 4.15 LI 4.22 RA 4.27 CO f4.31 IS 4.33 ME 4.37 ST 4.41 NB 4.47 AD f4.53 DE f4.57 MJ 5.01 PJ 5.08 TR 5.19 BR 5.31 CH 5.40 TO 5.43 TY f5.48 FR f5.52 NP 5.59 TH 6.07 SU 6.10
221 d 4.00p|NK 4.15 TR 5.01 NP d5.29 TH d5.38 BS 5.42
271 ts 4.05p|NK 4.20 EL 4.28 RA 4.36 NB 4.50 PJ 5.07 TR 5.19 BR 5.29 TO 5.38 NP d5.52 TH d6.01 BS 6.05
2509 mf 4.20p|NK 4.36 EL 4.45 LI 4.51 RA 4.55 TR 6.35/
3837 tf 4.28p|=JC 4.28 NK 4.41 EL 4.50 RA 4.57 ME 5.06 NB 5.13 AD 5.18 DE 5.22 MJ 5.26 TR 5.42/
177 d 4.30p|NK 4.44 NP 6.01 TH 6.11
157 xs 4.35p|NK 4.51 ME 5.11 NB 5.19 PJ 5.36 TR 5.47/
223 d 5.00p|NK 5.17 NB 5.41 PJ 5.57 TR 6.08 NP d6.36 TH d6.45 BS 6.49
155 d 5.30p|NK 5.45 TR 6.33 NP 7.02 TH 7.18
1079 fri 5.40p|NK 5.55 TR 6.41/
225 d 6.00p|NK 6.14 NB 6.36 PJ 6.52 TR 7.03 NP d7.32 TH d7.42 BS 7.46
815 ts 7.04p|=MJ 7.04 PJ 7.13 TR 7.24/
137 d 6.30p|NK 6.45 TR 7.32 NP 8.00 TH 8.10
275 ts 6.50p|NK 7.06 EL 7.17 LI 7.23 RA 7.28 IS 7.33 ME 7.38 NB 7.46 MJ b7.56 PJ 8.04 TR 8.14/8.37 BR 8.50 TO f9.00 HJ f9.05 TY f9.07 NP d9.21 TH d9.30 SU 9.33
171 d 6.55p|NP 8.24 TH 8.34
227 d 7.00p|NK 7.15 TR 8.06 NP d8.38 TH d8.48 BS 8.55
835 sj 8.09p|=PJ 8.09 TR 8.20/
143 d 7.30p|NK 7.45 TR 8.29 NP 8.57 TH 9.07
289 sj 7.55p|NK 8.10 EL 8.19 LI 8.26 RA 8.32 ME 8.41 ST 8.45 NB 8.50 TR 9.17/9.34 BR 9.45 CH f9.53 TO 9.57 HJ f10.02 TY f10.04 BB f10.08 FJ f10.11 NP 10.16 TH 10.25 SU 10.28
3843 ts 7.55p|NK 8.11 SS 8.13 EL 8.19 LI 8.26 RA 8.31 IS 8.37 ME 8.41 ST 8.45 NB 8.49 TR 9.15/
229 d 8.00p|NK 8.18 PJ 8.58 TR 9.09 NP d9.38 TH d9.48 BS 9.52
183 d 8.20p|NK 8.34 EL 8.42 ME 8.54 NB 9.01 TR 9.25 NP d9.53 TH d10.01 BS 10.05
135 d 8.30p|NK 8.46 TR 9.32 NP 10.04 TH 10.17
3845 d 8.55p|NK 9.11 EL 9.20 LI 9.26 RA 9.30 IS 9.36 ME 9.40 ST 9.44 NB 9.48 DE f9.57 MJ b10.01 PJ 10.08 TR 10.19/
469 d 9.00p|NK 9.15 TR 10.05 NP 10.35 TH 10.45
141 d 9.30p|NK 9.45 TR 10.37 NP 11.11 TH 11.22
233 d 10.00p|NK 10.15 TR 11.01 BR 11.11 NP d11.32 TH d11.41 BS 11.45
145 sj 10.25p|NK 10.40 TR 11.28 NP 11.58 TH 12.08
189 d 10.30p|NK 10.45 NB 11.11 PJ 11.26 TR 11.37 NP d12.03 TH d12.13 BS 12.17
3847 d 10.55p|NK 11.12 EL 11.22 LI 11.28 RA 11.34 CO 11.39 IS 11.41 ME 11.46 ST f11.50 NB 11.54 MJ 12.06 PJ 12.14 TR 12.25/
61 d 11.00p|NK c11.15 NP d12.29
3811 d 11.35p|NK 11.50 EL 11.58 LI 12.04 RA 12.08 IS 12.14 ME 12.18 ST 12.22 NB 12.26 MJ b12.37 PJ 12.45 TR 12.56/'''
N='''172 d 12.18a|TH 12.18 NP 12.27 TR 12.55 NK 1.41 NY 1.58
162 d 2.10a|NP 2.10 BR 2.32 TR 2.43/2.56 NB 3.31 RA 3.49 EL 4.01 NK 4.15 NY 4.40
102 d 2.46a|TH 2.46 NP 2.56 TR 3.26 NB 3.53 NK 4.25 NY 4.50
18 d 2.54a|NP 2.54 TR d3.39/ EL 4.22 NK 4.30 NY 4.55
2500 xs 4.25a|TR 4.25 RA 6.07 LI 6.12 EL 6.19 SS 6.26 NK 6.29 NY 6.45
3812 ts 4.45a|TR 4.45 PJ 4.56 PL 4.59 MJ 5.05 DE 5.09 AD 5.13 NB 5.18 ST 5.21 ME 5.26 MP 5.29 IS 5.32 CO 5.34 RA 5.39 LI 5.44 EL 5.50 NK 5.59 NY 6.15
22 d 5.24a|TR 5.24 NK 6.12 NY 6.30
38 d 5.31a|TR 5.31 NK 6.21 NY 6.40
254 ts 4.42a|BS 4.42 TH 4.46 NP 4.55 FJ 5.02 FR 5.05 BB 5.08 TY 5.12 HJ 5.15 TO f5.18 CH 5.21 BR 5.30 MO f5.41 TR 5.44/5.54 PJ 6.05 PL 6.08 MJ 6.14 DE 6.17 AD 6.21 NB 6.27 ST 6.30 ME 6.35 MP t6.37 IS 6.39 CO 6.41 RA 6.47 LI t6.51 EL 6.58 SS 7.05 NK 7.08 JC 7.21
468 d 5.25a|TH 5.25 NP 5.35 TR 6.05 NK 6.59 NY 7.15
256 ts 5.46a|BS 5.46 TH 5.50 NP 6.00 TR 6.26 PJ 6.37 NB 6.53 ME t7.00 NK 7.19 NY 7.34
3816 tf 6.30a|TR 6.30 MJ 6.47 NB 6.58 ME 7.05 IS 7.09 CO 7.12 RA 7.16 LI 7.21 EL 7.26 SS 7.33 NK 7.36 JC 7.50
200 ts 6.00a|BS 6.00 TH 6.04 NP 6.12 BR 6.30 TR 6.41 PJ 6.51 RA 7.19 NK 7.31 NY 7.47
66 d 6.47a|TR 6.47 NK 7.38 NY 7.55
3818 ts 6.50a|TR 6.50 PJ 7.03 MJ 7.09 NB 7.19 ME 7.26 RA 7.34 EL 7.41 SS 7.47 NK 7.50 JC 8.03
202 xs 7.00a|BS 7.00 TH 7.04 NP 7.12 NK 8.19 NY 8.34
182 d 7.05a|BS 7.05 TH 7.09 NP 7.17 TR 7.43 PJ 7.53 NB 8.08 EL s8.24 NK 8.30 NY 8.45
68 d 7.48a|TR 7.48 NK 8.34 NY 8.50
3822 ts 7.59a|TR 7.59 PJ 8.10 MJ 8.17 NB 8.27 ST 8.31 ME 8.35 IS 8.39 RA 8.45 LI 8.50 EL 8.56 NK 9.04 NY 9.20
832 sj 8.00a|TR 8.00 PJ 8.12
4202 sj 8.18a|TR 8.18 PJ 8.28 MJ 8.35 DE f8.38 NB 8.47 ME 8.54 IS 8.58 RA 9.04 LI 9.09 EL 9.16 NK 9.25 NY 9.40
258 ts 7.20a|BS 7.20 TH 7.24 NP 7.34 FJ 7.39 FR 7.42 BB 7.44 TY 7.51 HJ 7.55 TO 7.58 CH 8.04 BR 8.17 TR 8.30/8.55 PJ 9.06 MJ 9.13 AD f9.20 NB 9.29 ME 9.36 IS 9.40 CO 9.42 RA 9.50 LI 9.57 EL 10.03 NK 10.12 NY 10.40
204 d 8.00a|BS 8.00 TH 8.04 NP 8.12 NK 9.19 NY 9.35
188 d 8.05a|BS 8.05 TH 8.09 NP 8.17 TR 8.43 PJ 8.53 NK 9.29 NY 9.45
116 d 8.15a|TH 8.15 NP 8.25 TR 8.53 NB d9.17 NK 9.40 NY 9.55
206 d 9.00a|BS 9.00 TH 9.04 NP 9.12 BR s9.29 TR 9.38 NK 10.20 NY 10.35
120 d 9.15a|TH 9.15 NP 9.25 TR 9.53 NK 10.42 NY 11.00
1070 xs 10.02a|TR 10.02 NB 10.28 EL 10.46 NK 10.54 NY 11.10
3826 d 10.05a|TR 10.05 PJ 10.16 NB 10.34 ME 10.41 RA 10.49 LI 10.52 EL 10.57 NK 11.05 NY 11.20
208 d 10.00a|BS 10.00 TH 10.04 NP 10.12 TR 10.38 NK 11.20 NY 11.35
124 d 10.23a|TH 10.23 NP 10.33 TR 11.01 NB d11.27 NK 11.49 NY 12.05
210 d 11.00a|BS 11.00 TH 11.04 NP 11.12 TR 11.38 PJ 11.48 NK 12.23 NY 12.39
266 d 11.03a|SU 11.03 TH 11.08 NP 11.17 FJ 11.22 FR h11.25 BB f11.27 TY f11.31 HJ f11.34 TO f11.37 CH f11.41 BR 11.50 TR 12.03 PJ 12.16 MJ 12.23 DE 12.26 AD f12.30 NB 12.41 ME 12.49 IS 12.53 RA 1.02 LI 1.10 EL 1.18 NK 1.28 NY 1.45
174 d 11.12a|TH 11.12 NP 11.21 NK 12.28 NY 12.45
212 d 12.00p|BS 12.00 TH 12.04 NP 12.12 TR 12.38 NK 1.21 NY 1.37
822 sat 12.40p|TR 12.40 PJ 12.51 MJ 12.58
126 d 12.16p|TH 12.16 NP 12.26 TR 12.58 NK 1.43 NY 2.00
262 sat 12.19p|SU 12.19 TH 12.22 NP 12.31 FJ 12.36 FR 12.38 TY 12.42 HJ f12.44 TO 12.47 CH 12.53 BR 1.03 MO f1.15 TR 1.18/1.40 PJ 1.52 MJ 1.59 NB 2.11 ME 2.19 RA 2.28 LI 2.33 EL 2.40 NK 2.49 NY 3.05
214 d 1.00p|BS 1.00 TH 1.04 NP 1.12 TR 1.38 PJ s1.48 NK 2.23 NY 2.38
3828 tf 1.40p|TR 1.40 PJ 1.52 MJ 1.59 NB 2.11 ME 2.19 RA 2.28 LI 2.33 EL 2.40 NK 2.49 NY 3.05
130 d 1.21p|TH 1.21 NP 1.31 TR 1.58 NK 2.43 NY 3.00
814 ts 2.00p|TR 2.00 PJ 2.12 MJ 2.20
216 d 2.00p|BS 2.00 TH 2.04 NP 2.12 BR s2.28 TR 2.37 NK 3.21 NY 3.37
272 ts 2.04p|BS 2.04 TH 2.08 NP 2.16 FJ 2.23 FR 2.25 BB 2.28 TY 2.32 HJ f2.35 TO 2.38 CH 2.42 BR 2.51 TR 3.05 PJ 3.16 NB 3.33 EL 3.53 NK 4.03 NY 4.20
176 d 2.13p|TH 2.13 NP 2.22 NK 3.29 NY 3.45
32 d 3.27p|TR 3.27 NK 4.14 NY 4.30
218 d 3.00p|BS 3.00 TH 3.04 NP 3.13 TR 3.40 NK 4.23 NY 4.39
1072 ts 3.44p|TR 3.44 PJ 3.56 EL 4.32 NK 4.40 NY 4.55
132 d 3.23p|TH 3.23 NP 3.33 TR 4.01 NK 4.49 NY 5.05
4204 sj 4.13p|TR 4.13 PJ 4.24 NB 4.42 ME 4.49 CO 4.54 RA 4.59 LI 5.03 EL 5.10 NK 5.18 NY 5.35
3840 ts 4.13p|TR 4.13 PJ 4.25 PL 4.28 MJ 4.34 NB 4.49 ME 4.59 IS 5.03 CO f5.06 RA 5.13 LI 5.23 EL 5.29 NK 5.38 NY 5.55
812 tf 4.18p|TR 4.18 PJ 4.30 MJ 4.37
268 ts 3.25p|BS 3.25 TH 3.29 NP 3.37 FJ 3.44 FR 3.47 BB 3.50 TY 3.53 HJ 3.56 TO 3.59 CH 4.05 BR 4.15 TR 4.28/4.51 MJ f5.07 NB 5.18 ST 5.22 ME 5.26 RA 5.33 EL 5.40 NK 5.49 NY 6.05
220 d 4.00p|BS 4.00 TH 4.04 NP 4.13 TR 4.39 PJ 4.49 NK 5.25 NY 5.40
286 sj 4.05p|SU 4.05 TH 4.08 NP 4.17 FJ 4.23 FR f4.25 BB f4.27 TY 4.31 HJ f4.34 TO 4.37 CH 4.40 BR 4.47 TR 4.59 PJ 5.10 MJ 5.17 AD f5.23 NB 5.29 ST 5.32 ME 5.36 IS 5.40 RA 5.45 LI 5.49 EL 5.55 NK 6.04 NY 6.20
170 d 4.13p|TH 4.13 NP 4.22 NK 5.29 NY 5.45
270 ts 4.16p|BS 4.16 TH 4.20 NP 4.30 FJ 4.37 FR 4.40 BB 4.44 TY 4.50 HJ 4.53 TO 4.57 CH 5.03 BR 5.13 MO 5.26 TR 5.30/5.54 PJ 6.06 MJ 6.13 NB 6.28 ME 6.36 IS 6.40 RA 6.46 LI 6.51 EL 6.59 SS 7.05 NK 7.10 NY 7.25
152 d 5.08p|TH 5.08 NP 5.16 NK 6.20 NY 6.35
222 d 5.00p|BS 5.00 TH 5.05 NP 5.16 BR 5.37 TR 5.47 PJ 5.57 NB 6.13 NK 6.35 NY 6.50
1078 sj 5.50p|TR 5.50 NK 6.40 NY 6.55
168 d 5.38p|TH 5.38 NP 5.48 TR 6.16 NK 7.03 NY 7.20
224 d 6.00p|BS 6.00 TH 6.04 NP 6.12 TR 6.38 PJ 6.49 NK 7.24 NY 7.40
142 d 6.19p|TH 6.19 NP 6.29 TR 6.58 NK 7.43 NY 8.00
4206 sj 7.00p|TR 7.00 PJ 7.11 MJ f7.18 DE f7.21 NB 7.30 ME 7.37 IS 7.41 RA 7.46 LI 7.50 EL 7.56 NK 8.04 NY 8.20
226 d 7.00p|BS 7.00 TH 7.04 NP 7.12 TR 7.39 NK 8.24 NY 8.40
3844 d 7.43p|TR 7.43 PJ 7.53 NB 8.11 ME 8.18 RA 8.27 LI 8.31 EL 8.37 NK 8.45 NY 9.00
154 d 7.25p|TH 7.25 NP 7.34 TR 8.01 NK 8.48 NY 9.05
1080 sj 8.08p|TR 8.08 NK 8.53 NY 9.10
74 d 8.05p|NP 8.05 NK 9.19 NY 9.35
228 d 8.00p|BS 8.00 TH 8.05 NP 8.15 BR 8.34 TR 8.44 NK 9.29 NY 9.45
290 sj 8.05p|BS 8.05 TH 8.09 NP 8.19 TR 8.48 NB 9.13 ME 9.20 RA 9.27 EL 9.35 NK 9.44 NY 10.00
156 d 8.15p|TH 8.15 NP 8.25 TR 8.52 PJ s9.03 NK 9.40 NY 9.55
3846 ts 8.55p|TR 8.55 PJ 9.06 NB 9.24 ME 9.32 RA 9.40 LI 9.44 EL 9.50 NK 9.59 NY 10.15
276 sj 8.35p|BS 8.35 TH 8.39 NP 8.47 FJ 8.54 FR 8.56 BB 8.58 TY 9.02 TO 9.08 CH f9.12 BR 9.22 TR 9.35/9.42 PJ 9.52 MJ f10.00 AD f10.06 NB 10.13 ME 10.20 IS 10.24 CO f10.26 RA 10.31 LI 10.35 EL 10.41 NK 10.50 NY 11.05
274 ts 8.40p|BS 8.40 TH 8.45 NP 8.59 FJ 9.05 FR 9.08 BB 9.11 TY 9.13 TO 9.19 CH f9.23 BR 9.33 TR 9.45/9.55 PJ 10.06 NB 10.25 ME 10.32 IS 10.36 RA 10.43 LI 10.47 EL 10.54 NK 11.04 NY 11.20
294 sj 9.00p|BS 9.00 TH 9.04 NP 9.13 TR 9.40 NK 10.24 NY 10.40
100 sun 9.29p|TH 9.29 NP 9.39 TR 10.06 NB 10.30 EL 10.47 NK 10.55 NY 11.10
158 xs 9.44p|TH 9.44 NP 9.55 TR 10.23 NB 10.51 EL 11.10 NK 11.18 NY 11.35
198 sun 10.10p|TH 10.10 NP 10.20 TR 10.48 NK 11.33 NY 11.50
160 xs 10.35p|TH 10.35 NP 10.44 BR f11.02 TR 11.13 NB 11.36 NK 11.59 NY 12.15
252 d 10.45p|BS 10.45 TH 10.52 NP 11.01 FJ 11.06 FR 11.09 BB 11.12 TY f11.15 HJ f11.18 TO f11.22 CH f11.26 BR 11.35 TR 11.48/12.15 PJ 12.25/12.27 NB 12.52 ME 1.00 RA 1.11 LI 1.16 EL 1.27 NK 1.35 NY 2.05
150 d 11.26p|TH 11.26 NP 11.35 TR 12.02 NK 12.47 NY 1.05
186 d 11.25p|BS 11.25 TH 11.33 NP 11.44 TR 12.12 NK 12.57 NY 2.15'''
NAMES={'187':'The Quaker','131':'The Legion','25':'The Metropolitan','109':'The Speaker','169':'The Washingtonian','111':'The Legislator','172':'The Federal','102':'The Edison','22':'Manhattan Limited','38':'The Clevelander','468':'The Cavalier','66':'The American','182':'The William Penn','68':'The Red Arrow','115':'The President','75':'The Duquesne','121':'The Representative','123':'The Judiciary','125':'The Executive','175':'The Colonial','129':'The Potomac','153':'The Congressional','188':'The Pilgrim','120':'The Speaker','124':'The President','174':'The Colonial','126':'The Legislator','130':'The Judiciary','176':'The Senator','32':'The St. Louisan','177':'The Senator','155':'The Embassy','137':'The Mount Vernon','171':'The Patriot','143':'The Arlington','183':'The Pilgrim','469':'The Cavalier','132':'The Executive','170':'The Patriot','152':'The Congressional','168':'The Montrealer','142':'The Executive','154':'The Embassy','74':'The Duquesne','141':'Havana Special','189':'The William Penn','156':'The Mount Vernon','100':'The Arlington','158':'The Arlington','198':'The Constitution','160':'The Constitution','150':'The Potomac','186':'The Quaker'}
def emit(key,title,txt,rows,south,names,fam=True):
    cols=[];out=[]
    for l in txt.splitlines():
        h,b=l.split('|');no,dy,st=h.split()
        if south and not b.startswith('='): b='NY '+st[:-1]+' '+b
        b=b.lstrip('=').split();c={}
        for k,t in zip(b[::2],b[1::2]):
            assert k not in c,(no,k)
            a,_,d=t.partition('/'); c[k]=(a, d if '/' in t else a)
        assert set(c)<={r[0] for r in rows},(no,set(c)-{r[0] for r in rows})
        cols.append((no,dy,st,c))
    out.append('@table %s %s'%(key,title));out.append('@cols '+' '.join(c[0] for c in cols));out.append('@days '+' '.join(D[c[1]] for c in cols))
    for c in cols:
        if c[0] in names: out.append('@name %s %s'%(c[0],names[c[0]]))
    out.append('@start '+' '.join(c[2] for c in cols));out.append('@section A E')
    order=[r[0] for r in rows]; L=[]
    for c in cols:
        i=[order.index(k) for k in c[3]]; assert i==sorted(i),(c[0],[order[x] for x in i]); L.append((min(i),max(i)))
    for j,(k,nm,m) in enumerate(rows):
        two=any(k in c[3] and c[3][k][0]!=c[3][k][1] for c in cols) or k in('TR',)
        for w in ((0,1) if two else (0,)):
            cell=[]
            for c,(a,z) in zip(cols,L):
                if k in c[3]:
                    v=c[3][k][w]
                    if w==0 and j==a and two: v='.'
                    if w==1 and j==z: v='.'
                    cell.append(v or '.')
                else: cell.append('-' if a<j<z and k not in OPT else '.')
            out.append('%s | %s%s | %s'%(round(m,1),nm,(' ar',' lv')[w] if two else '',' '.join(cell)))
    out.append('')
    return out,cols
if __name__=='__main__':
    H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 293 - 296 (Brendan's images, 22 Dec 2026): Table 22, New York Division, through service New York - Trenton - Philadelphia, April 25, 1948. EASTERN STANDARD TIME. Written by tools/prr_t22.py (the transcription is there).
# Days are those of the target week, Monday July 5 - Sunday July 11: trains that will not run July 5 start Tuesday; Sunday trains that also run July 5 have both.
# Hudson Terminal / Jersey City (H.&M.) columns not entered. 254, 3816, 3818 run to, and 3823, 3833, 3837 from, Jersey City (Exchange Place) itself: their Pennsylvania Station times are another train's, change at Newark (left out).
# 1073, 1075, 1077, 1079 to and 1070, 1072, 1078, 1080 from Atlantic City by Trenton (their own table). 2500, 2507, 2509 run by Jamesburg between Rahway and Trenton.
# 101 stops at Trenton 1.52. 13 stops at Trenton Mondays only (n); 121 at Bristol Sundays and July 5; s Sundays only; t Saturdays only; l Sundays on signal; h weekdays; f on signal; b on notice to discharge; c to receive; d to discharge.
# 262 (Saturdays) and 3828 (Mon. - Fri., not July 5) have the same times from Trenton to New York.
# The Princeton - Princeton Junction trains are in p293_296_princeton.csv.
'''
    a,c1=emit('t022s','22 New York - Trenton - Philadelphia',S,R,True,NAMES)
    rn=[(k,n,91.4-m) for k,n,m in R[::-1]]; rn=rn[1:2]+rn[:1]+rn[2:]; rn=[rn[1],rn[0]]+rn[2:]
    b,c2=emit('t022n','22 Philadelphia - Trenton - New York',N,rn,False,NAMES)
    open('timetables_prr/src/p293_296_table22.txt','w').write(H+'\n'.join(a+b))
    print(len(c1),len(c2))
