exec(open('tools/prr_gen/t73.py').read().split("s='''")[0])
m={k:(n,d) for k,n,d in L}
nm={'WA':'Washington (Union Station)','BA':'Baltimore (Penna. Station)','TH':'Philadelphia (30th St.) ar','BS':'Philadelphia (Broad St.) ar','NP':'North Philadelphia ar'}
Q=[(k,nm.get(k,n),135.2-d) for k,n,d in L[::-1]]
X.D['mon']='Mon'
s='''440 mon 12.35a|WA 12.35 BA 1.31 ED 1.52 AB 2.02 HG 2.09 PE 2.16 EL 2.37 NK 2.44 WI 2.59 TH 3.38 BS 3.43
400 tu 1.30a|WA 1.30 BA 2.45 ED 3.06 AB 3.17 HG 3.24 PE 3.42 NO 3.56 EL 4.09 NK 4.18 WI 5.00 TH d5.41 BS 5.45
108 d 2.10a|WA 2.10 BA 2.55 WI 4.05 TH 4.36 NP 4.50
402 xs 4.45a|BA 4.45 BI 4.49 MR f5.00 BE f5.03 CS f5.06 HP f5.08 GU f5.10 MG f5.12 ED 5.17 OP f5.19 PM 5.24 AB 5.31 HG 5.37 PE 5.42 PR f5.46 CT f5.50 NO 5.55 EL 6.05 IH f6.11 NK 6.17 RU f6.22 ST f6.27 NE 6.32 WI 6.45
Adv.118 d 4.45a|WA 4.45 BA 5.30 WI 6.35 TH d7.25 NP d7.39
406 xs 6.05a|BA 6.05 BI 6.08 MR 6.22 BE 6.25 CS 6.29 HP f6.32 GU f6.34 MG 6.37 ED 6.41 OP f6.44 BU f6.46 PM 6.49 AB 6.57 HG 7.04 PE 7.17 CT 7.24 NO 7.28 EL 7.35 IH f7.39 NK 7.43 ST f7.50 NE f7.54 WI 8.05 EM 8.10 CL 8.17 MH 8.21 LA 8.29 CH 8.33 RP 8.42 MO 8.45 GL 8.50 SH 8.56 TH 9.13 BS 9.18
408 sun 6.17a|BA 6.17 BI 6.20 MR f6.32 BE f6.35 CS 6.38 HP f6.41 GU f6.43 MG f6.46 ED 6.49 OP f6.52 BU f6.54 PM 6.57 AB 7.02 HG 7.09 PE 7.16 CT 7.20 NO 7.24 EL 7.32 IH f7.36 NK 7.40 ST f7.48 NE f7.52 WI 8.00 EM f8.04 CL 8.11 MH 8.15 LA 8.20 CH 8.23 RP 8.31 MO 8.33 GL 8.37 SH 8.41 TH 8.54 BS 8.58
116 d 6.00a|WA 6.00 BA 6.42 WI 7.44 TH 8.15 NP 8.25
120 d 7.00a|WA 7.00 BA 7.43 WI 8.45 TH 9.15 NP 9.25
124 d 8.00a|WA 8.00 BA 8.42 EL 9.29 WI 9.48 CH 10.04 TH 10.23 NP 10.33
174 d 9.00a|WA 9.00 BA 9.41 WI 10.43 TH 11.12 NP 11.21
126 d 10.00a|WA 10.00 BA 10.42 PE 11.18 WI 11.47 TH 12.16 NP 12.26
130 d 11.00a|WA 11.00 BA 11.43 EL 12.30 WI 12.48 CH 1.03 TH 1.21 NP 1.31
430 sat 11.47a|BA 11.47 BI 11.50 MR f12.05 BE f12.07 CS 12.11 HP f12.13 GU f12.15 ED 12.22 OP f12.25 PM 12.30 AB 12.37 HG 12.44 PE 12.49 CT f12.55 NO 12.59 EL 1.06 NK 1.14 NE f1.22 WI 1.30
176 d 12.00p|WA 12.00 BA 12.42 WI 1.44 TH 2.13 NP 2.22
132 d 1.00p|WA 1.00 BA 1.43 PE 2.18 WI 2.50 TH 3.18 NP 3.33
412 xs 1.05p|WA 1.05 BA 2.29 CS f2.47 GU f2.52 MG f2.56 ED 3.05 OP f3.09 BU f3.12 PM 3.16 AB 3.28 HG 3.38 PE 3.47 CT 3.55 NO 4.01 EL 4.15 NK 4.35 NE 4.43 WI 5.10 CH 5.32 TH 5.53 BS 5.57
170 d 2.00p|WA 2.00 BA 2.42 WI 3.44 TH 4.13 NP 4.22
152 d 3.00p|WA 3.00 BA 3.41 WI 4.41 TH 5.08 NP 5.16
168 d 3.10p|WA 3.10 BA 3.57 WI 5.04 TH 5.34 NP 5.48
420 d 3.30p|WA 3.30 BA 4.19 ED 4.40 AB 4.51 HG 4.58 PE 5.02 NO f5.11 EL 5.18 WI 5.36
142 d 4.00p|WA 4.00 BA 4.45 WI 5.47 CH 6.02 TH 6.19 NP 6.29
418 xs 4.50p|BA 4.50 BI 4.54 SR 5.05 MR f5.09 BE f5.12 CS 5.15 HP f5.17 GU f5.19 MG f5.22 ED 5.26 OP f5.29 BU f5.31 PM 5.34 AB 5.42 HG 5.48 PE 5.52 PR f5.55 CT f5.59 NO 6.02 EL 6.10 IH f6.14 NK 6.18 ST f6.27 NE f6.30 WI 6.38
154 d 5.00p|WA 5.00 BA 5.43 WI 6.52 TH 7.23 NP 7.34
156 d 6.00p|WA 6.00 BA 6.43 WI 7.46 TH 8.15 NP 8.25
100 sun 7.00p|WA 7.00 BA 7.42 HG 8.15 PE 8.19 EL 8.35 WI 8.57 CH 9.12 TH 9.29 NP 9.39
158 xs 7.00p|WA 7.00 BA 7.48 HG 8.22 PE 8.26 EL 8.42 WI 9.06 CH 9.21 TH 9.38 NP 9.55
198 sun 8.00p|WA 8.00 BA 8.41 WI 9.42 TH 10.10 NP 10.20
160 xs 8.00p|WA 8.00 BA 8.51 WI 10.00 TH 10.30 NP 10.44
162 d 8.30p|WA 8.30 BA 9.50 CS b10.06 ED 10.12 OP b10.16 PM f10.18 AB 10.23 HG 10.29 PE 10.33 EL 10.48 NK s10.54 WI 11.06
150 d 9.00p|WA 9.00 BA 9.43 WI 10.50 CH 11.05 TH 11.22 NP 11.35
172 d 10.00p|WA 10.00 BA 10.43 WI 11.46 TH 12.18 NP 12.27
102 d 11.59p|WA 11.59 BA 12.55 WI 2.04 CH 2.23 TH 2.42 NP 2.56'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 307 (Brendan's image, 22 Dec 2026): Table 73, Washington - Baltimore - Philadelphia, northward, April 25, 1948. EASTERN STANDARD TIME. Tables 74 (Oxford - Perryville) and 74a (Sparrow's Point Branch): freight service only: nothing.
# Every stop between Baltimore and Philadelphia: use these rows for the trains also in Tables 19 and 20. New York times are left to Table 22.
# 402 is printed as 402-910 (not July 5) and 402-962 (July 5), "Connects at Wilmington": 402 to Wilmington is entered here; 910 and 962, Wilmington - Philadelphia (Broad St. Suburban), are on page 308. Printed here: 910 Wilmington 6.45, Edge Moor 6.50, Claymont f6.57, Marcus Hook 7.01, Lamokin St. 7.07, Chester 7.10, Ridley Park 7.18, Moore 7.20, Sharon Hill 7.25, 30th St. 7.37, Suburban 7.40; 962 6.45, 6.49, f6.55, 6.59, 7.05, 7.07, 7.15, 7.17, Glenolden 7.21, 7.25, 7.38, 7.41.
# 162 ends at Wilmington here; Table 22 has a 162 from North Philadelphia 2.10 a.m. 412 and 162 are long on the way Washington - Baltimore (84 and 80 min): local stops in the Baltimore - Washington table, if it comes.
# 440 Monday; 400 ex Monday; days otherwise as in Table 19. s Sundays only; b, d to discharge; f on signal. 108's Broad Street time is that of its sleeping car (left out).
'''
o=emit('t073n','73 Washington - Baltimore - Wilmington - Philadelphia',s,Q,False,{})[0]
open('timetables_prr/src/p307_table73n.txt','w').write(H+'\n'.join(o))
