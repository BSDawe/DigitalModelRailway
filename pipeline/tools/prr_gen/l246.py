from li import *
N=mk('PE=New York (Penna. Station)=0;WO=Woodside=5.1;FH=Forest Hills=8.7;KG=Kew Gardens=9.7;JA=Jamaica=11.3')
B=mk('FL=Brooklyn (Flatbush Avenue)=0;NO=Brooklyn (Nostrand Avenue)=1.6;EN=East New York=4.0;WH=Woodhaven=7.2;JA=Jamaica=9.3')
M=mk('JA=Jamaica=11.3;SA=St. Albans=14;SG=Springfield Gardens=15.3;VS=Valley Stream=17.7;LY=Lynbrook=19.5;RC=Rockville Centre=20.9;BA=Baldwin=22.9;FR=Freeport=24.1;ME=Merrick=25.9;BE=Bellmore=27.2;WA=Wantagh=28.2;SF=Seaford=29.4;MS=Massapequa=30.3;MP=Massapequa Park=31.1;AM=Amityville=32.9;CO=Copiague=34;LI=Lindenhurst=35.5;BB=Babylon=38.2')
E=mk('BB=Babylon=38.2;BS=Bay Shore=42.3;IS=Islip=44.8;GR=Great River=46.9;OA=Oakdale=49;SV=Sayville=51.5;BP=Bayport=53.2;BL=Blue Point=54.2;PA=Patchogue=55.6;BT=Bellport=59.4;BH=Brookhaven=61.3;MA=Mastic=65.3;CM=Center Moriches=68;EM=East Moriches=69.4;EP=Eastport=71.5;SP=Speonk=73.1;WE=Westhampton=75.9;QU=Quogue=78.7;HB=Hampton Bays=83.7;SO=Southampton=90.9;WM=Watermill=93.2;BR=Bridgehampton=96.1;EH=East Hampton=102.6;AG=Amagansett=105.9;MK=Montauk=117.4')
C=mk('JA=Jamaica=11.3;MI=Mineola=20.5;HI=Hicksville=26.8;BG=Bethpage=29.9;BB=Babylon=38.2')+E[1:]
OUT=[('n','New York - Jamaica',N),('b','Brooklyn - Jamaica',B),('m','Jamaica - Babylon - Montauk',M+E[1:])]
OC=OUT[:2]+[('c','Jamaica - Babylon - Montauk by the Central Branch',C)]
o=T('l246o','246 Montauk Division',OUT,'''80 d|a 12.41 - - - 58|a 12.38 43 48 54 58|a 1.02 06 09 - 16 19 23 26 29 32 35 37 40 42 45 48 51 55/57 05 10 14 18 22 26 29 32
82 d|a 1.46 - - - 04|a 1.38 43 48 54 58|a 2.06 11 14 - - 24 27 30 33 36 38 40 43 45 48 50 53 57
4 xs|a 2.45 - - - 03|a 2.39 44 49 55 59|a 3.15 >BS 4.00 16 - - 30 - - 45 55 01 07 12 17 45 50
86 xs|a 3.45 56 02 04 07|a 3.48 53 58 04 08|a 4.11 16 19 23 27 33 37 44 50 54 57 59 02 04 07 10 13 25
88 mf|a 5.18 30 36 38 42|a 5.21 26 31 37 41|a 5.52 57 00 - 07 11 15 19 22 25 28 31 34 36 40 43 46 51/04 13 18 23 28 33 37 40 43
88s sat|a 5.18 30 36 38 42|a 5.21 26 31 37 41|a 5.52 57 00 - 07 11 15 19 22 25 28 31 34 36 40 43 46 51/04 13 28 33 40 54 58 01 04
90 xs|a 6.41 51 57 59 02|a 6.41 46 51 57 01|a 7.08 13 16 - 24 28 32 36 39 42 44 46 49 52 55 58 01 05/07 15 20 24 28 33 37 40 43
94 xs|a 8.02 12 18 20 23|a 8.01 06 11 17 21|a 8.26 31 34 - 41 45 49 52 55 58 01 04 07 09 12 15 18 22
96 xs|a 8.26 36 42 45 48|a 8.26 31 36 42 47|a 8.51 56 59 - 06 10 14 17 20 23 26 29 32 34 37 40 43 47
98 xs|a 9.03 - - - 21|a 9.01 06 11 17 21|a 9.24 - - - - 39 42 46 49 52 54 56 59 - 04 06 09 14/17 25 30 34 38 43 47 50 53
102 xs|a 10.03 - - - 20|a 9.58 03 08 14 18|a 10.22 - - - - 37 40 43 46 49 51 53 56 - 01 03 06 10
106 xs|a 11.03 - - - 20|a 10.58 03 08 14 18|a 11.24 - - - - 40 43 49 52 55 58 01 04 06 09 11 14 20/27 35 40 45 50 55 59 02 05
110 xs|p 12.03 - - - 20|a 11.58 03 08 14 18|p 12.22 - - - - 37 40 43 46 49 51 53 56 - 01 03 06 10
120 sat|p 12.49 - - - 06|p 12.35 40 45 - 54|p 1.08 12 - - - 24 27 30 33 36 39 41 44 46 49 51 54 58/00 08 13 17 21 25 29 32 35
124 mf|p 12.58 - - - 15|p 12.55 00 05 10 14|p 1.17 - - - - 32 35 38 41 44 46 48 51 - 56 58 01 05/07 15 20 24 28 32 36 39 42
122 sat|p 1.01 - - - 18|p 12.56 01 06 12 16|p 1.21 26 29 - 37 41 44 47 50 53 55 57 00 - 05 07 10 14
130 sat|p 1.35 - - - 52|p 1.31 36 41 47 51|p 1.54 - - - - 11 14 17 20 23 25 27 30 32 35 37 40 44
134 xs|p 2.03 - - - 20|p 1.58 03 08 14 18|p 2.22 - - - - 37 40 43 46 49 52 55 58 00 03 06 09 13/20 30 36 40 44 50 54 57 00
140 sat|p 2.37 - - - 55|p 2.32 37 42 - 51|p 2.56 01 04 - 11 15 18 21 24 27 29 31 34 - 39 41 44 48
142 xs|p 3.03 - - - 20|p 2.58 03 08 14 18|p 3.22 27 30 - 37 41 45 48 51 54 56 59 02 05 08 11 15 19
36 xs|p 3.57 - - - 15|p 3.47 52 57 - 07|p 4.18 >BB 53 01 06 10 14 19 23 26 30 37 42 47 52 56 00 04
148 xs|p 4.14 - - - 31|p 4.03 08 13 - 22|p 4.33 - - - - 48 52 55 58 01 03 05 08 - 13 15 18 22
150 xs|p 4.36 46 - - 56|p 4.30 35 40 - 49|p 4.58 - - - 11 15 20 24 28 31 34 36 39 41 44 46 50 54
152 mf|p 4.49 - - - 07|p 4.45 50 55 - 04|p 5.09 - - - - 25 29 33 37 40 42 44 - - 49 - 54 58
156 mf|p 5.07 - - - 25|p 5.02 07 12 19 24|p 5.27 32 - - - 44 48 52 55 58 - - 04 06 09 - - 17
4156 sat|p 5.07 - - - 25|p 5.02 07 12 19 24|p 5.27 32 36 - 44 49 53 56 59 02 05 07 10 12 15 17 20 24
158 mf|-|p 5.11 16 21 - -|p >SA 5.36 - - - 48 52 55 58 01 03 05 08 - 13 15 18 22
170 mf|p 6.05 - - - 22|p 5.58 03 08 14 18|p 6.25 - - - - 40 - 46 - - - - - - 58 - - 06/08 16 21 25 29 33 37 40 43
172 sat|p 6.05 - - - 22|p 5.58 03 08 14 18|p 6.24 29 32 - 40 44 47 50 53 56 58 00 03 - 08 10 13 17/19 27 31 35 39 43 47 50 53
182 xs|p 7.16 26 - - 36|p 7.09 14 19 25 29|p 7.38 43 46 - 54 58 02 05 08 12 14 16 19 21 24 26 29 33/35 43 48 52 56 00 04 07 10
184 xs|p 8.03 - - - 20|p 7.58 03 08 14 18|p 8.22 27 30 - 38 42 46 51 54 57 00 03 06 08 11 13 16 20/22 30 35 39 43 47 51 54 57
192 xs|p 10.03 - - - 20|p 9.58 03 08 14 18|p 10.22 - - - - 36 40 43 46 49 52 55 58 00 03 06 09 13/15 23 28 32 36 40 44 47 50
196 d|p 11.15 - - - 30|p 11.12 17 22 28 32|p 11.34 38 41 s45 50 54 58 02 05 08 11 13 16 18 21 23 26 30
198 d|p 11.54 04 - - 13|p 11.41 46 51 56 00|a 12.15 19 - - 29 33 37 41 44 47 50 53 56 58 01 03 06 10
4082 sun|p 1.47 - - - 04|p 1.46 51 56 - 05|p 2.08 13 16 - 23 26 29 32 35 38 40 43 46 48 51 53 56 00/02 10 15 19 23 27 31 34 37
4182 sun|p 7.17 27 - - 36|p 7.13 18 23 29 33|p 7.38 - - - 50 54 58 01 04 07 09 11 14 16 19 21 24 28/30 38 43 47 51 55 59 02 05''')
o+=T('l246c','246 Montauk Division',OC,'''8 xs|a 8.31 - - - 51|a 8.26 31 36 42 47|a 8.54 >BS 9.39 - - - - - - 58 07 15 23 28 32 36 42 50 56 07 26 31 38 48 55 12
32 sat|p 12.19 - - - 37|p 12.17 22 27 - 36|p 12.40 >BB 1.18 26 31 35 39 44 48 52 56
12 sat|p 12.55 - - - 12|p 12.50 55 00 - 09|p 1.16 >CM 2.21 - - 32 38 43 51 03 - 18 28 35 51
34 sat|p 1.35 - - - 52|p 1.31 36 41 47 51|p 1.54 >BB 2.29 37 42 46 50 55 59 03 07 14 19 24 29 33 37 41
20 mf|p 3.50 - - - 07|p 3.47 52 57 - 07|p 4.11 >EP n5.22 30 36 41 50 03 - 12 22 29 45
24 xs|p 4.30 - - - 47|p 4.30 35 40 - 49|p 4.51 >BS s5.30 s33 - - 40 - - 48 55 f58 03 08 11 15 22 28 36 44 56 - 05 14 22 38
66 mf|p 4.47 - - - 04|p 4.45 50 55 - 04|p 5.08 c21 - - 46 54 59 03 07 12 16 20 25
68 mf|p 5.13 23 30 32 36|p 5.15 20 25 - 34|p 5.38 >BS 6.19 24 28 32 37 41 45 49
42 sat|p 5.23 32 - - 41|p 5.23 28 33 39 44|p 5.46 - 6.07 - 27 35 40 44 48 53 57 01 06 13 18 23 28 32 36 40
38 mf|p 5.37 - - - 54|p 5.39 44 49 55 59|p 6.02 >BB 37 48 54 59 04 09 13 17 22 29 34 39 44 48 52 57
46 d|p 11.36 50 56 58 01|p 11.41 46 51 56 00|a 12.04 - - - 47 55 00 04 08 12 16 19 23 30 35 40 45 49 53 57
46m mon|-|-|a 12.04 16 25 31 47
4002 sun|a 8.05 - - - 23|a 7.52 57 02 08 12|a 8.25 >BS 9.08 >PA 27 34 - 43 48 52 56 02 08 13 21 33 - 43 53 00 16
4006 sun|a 8.35 - - - 52|a 8.29 34 39 - 49|a 8.57 >BB 9.34 44 49 53 57 02 06 09 15 22 27 34 39 43 47 53 59 04 12 24 f29 36 46 53 09
4014 sun|a 9.47 - - - 04|a 9.47 52 57 - 07|a 10.09 >BB 47 55 00 - 06 11 15 - 22 29 f32 38 43 47 51 57 05 12 20 32 - 42 50 57 13
4022 sun|p 4.51 01 07 09 12|p 4.52 57 02 08 13|p 5.15 >BS 57 02 06 10 15 19 23 28 35 40 45 50 54 58 04 10 23 30 42 - 50 15 23 39
4058 sun|p 9.19 - - - 38|p 9.18 23 28 34 38|p 9.41 - 10.02 - 22 30 35 39 43 47 51 54 57''')
RB,RN=R(B),R(N)
o+=T('l246i','246 Montauk Division',[('m','Montauk - Babylon - Jamaica',R(E)[:-1]+R(M)),('b','Jamaica - Brooklyn',RB),('n','Jamaica - New York',RN)],'''183 d|a >BB 1.18 22 24 27 30 32 34 37 39 42 45 48 51 - - 01 04 09|a 2.13 17 23 28 32|a 2.13 16 18 24 33
75 d|a >BB 3.29 33 35 38 - 43 45 48 50 53 56 59 02 - - 12 15 20|a 4.25 29 35 40 44|a 4.25 28 30 36 45
77 xs|a >BB 5.02 06 08 11 13 15 17 20 22 25 28 31 34 37 - 46 49 54|a 5.56 00 06 11 15|a 5.56 59 01 07 16
79 xs|a >BB 5.33 37 39 42 - 47 49 52 55 58 01 04 07 - - 18 21 26|a 6.28 32 38 43 47|a 6.28 31 33 39 48
41 xs|a >PA 5.13 16 19 23 27 31 36 41 49/51 55 57 00 02 05 07 10 13 16 19 22 25 28 - - - 41|a 6.43 47 53 58 04|a 6.43 46 48 54 05
43 mf|a >PA 5.42 45 48 52 56 00 05 10 18/20 24 26 29 32 34 36 39 42 45 48 51 54 - - - - 09|a 7.11 - 21 26 32|a 7.11 - - - 29
89 xs|a >BB 6.29 34 36 39 42 44 46 49 52 55 58 01 04 - - 15 19 25|a 7.27 32 38 43 49|a 7.26 - - - 46
91 mf|a >BB 6.43 - - - 53 55 57 00 - 04 - 10 13 - - 24 - 33|a 7.35 40 46 51 57|a 7.35 - - - 56
93 sat|a >BB 6.41 46 49 52 54 57 59 02 05 08 11 14 18 22 - - 33 38|a 7.40 - 52 57 03|a 7.40 43 - - 02
95 mf|a >BB 6.46 51 54 57 - - - - 07 - 11 14 18 >LY 22|a >EN 7.49 54 00|-
97 mf|a >BB 6.51 56 59 02 - - - 10 13 - 18 - 23 - - - >SA 36|-|a >KG 7.43 - - 02
101 mf|a >BB 6.56 01 - 05 - 10 12 15 18 21 25 - 31 - - 41 45 51|a 7.53 - 05 10 16|a 7.54 57 - - 14''')
o+=T('l246j','246 Montauk Division',[('c','Montauk - Babylon - Jamaica by the Central Branch',R(C)[:0]+R(C)),('b','Jamaica - Brooklyn',RB),('n','Jamaica - New York',RN)],'''31 xs|a >SP 5.35 39 44 48 53 01 06 14 18 22 27 32 36 41 47 >JA 7.33|a 7.35 40 46 51 57|a 7.38 - - - 57''')
if __name__=='__main__':
    save('p345_346_t246.txt',HEAD%('pages 345 and 346','Table 246 (Montauk Division), outward, and inward as far as No. 101 (the rest: page 347)')+'''# May 3, 1948. Trains "via Central Branch" run Jamaica - Mineola - Hicksville - Bethpage - Babylon. 36 prints dashes between Jamaica and Babylon on the Montauk line.
# 8 The Hampton Express, 12 The Shinnecock Express, 20 The Cannon Ball, 24 The South Shore Express. 88s: No. 88-62, Saturdays (88-48 Mon. - Fri.). Two numbers (as 80-52): the train changes number at Babylon (electric to steam).
# 46 stops at Mineola 12.16, Hicksville 12.25 and Bethpage 12.31 a.m. on Mondays only (46m). 196 connects with 46 at Babylon, 4156 with 42; 196 leaves New York 11.09 on Sundays and stops at Woodside 11.19, Forest Hills 11.25, Kew Gardens 11.27 and Valley Stream 11.45 Sundays only.
# Signs: a (31) on Saturday 5 minutes later Jamaica - Brooklyn; c to receive; n Fridays only; s (z in print) Saturdays only for 24, Sundays for 196; f on signal.
# Additional trains, ends only: for Patchogue, Sundays New York 11.17 a.m., 4.01, 6.14 p.m. / Brooklyn 11.22, 3.57, 6.06. For Babylon: New York Sundays 3.45, 4.49, 6.19, 7.50, 9.07, 9.51, 10.30 a.m., 12.08, 12.57, 3.03, 4.51 p.m., Mon. - Fri. 5.28, 5.41, ex Sun 5.43, Mon. - Fri. 6.13, 6.27, Sat. 6.39, Mon. - Fri. 6.44, Sun. 8.07, daily 9.03, Sun. 9.30, ex Sun 10.28, Sun. 10.30 p.m.;
#   Brooklyn Sundays 3.48, 4.50, 6.20, 7.52, 9.01, 9.47, 10.22 a.m., 12.07, 12.56, 3.02, 4.52 p.m., Mon. - Fri. 5.30, ex Sun 5.42, Mon. - Fri. 6.23, Sat. 6.42, Mon. - Fri. 6.42, Sun. 8.07, daily 8.58, Sun. 9.28, 10.19, ex Sun 10.29 p.m.
''',o)
    open('timetables_lirr/src/p345_346_t247.csv','w').write('''# Long Island Rail Road, Official Guide, May 1948, pages 345 and 346 (Brendan's images, 22 Dec 2026): Table 247, North Side Division, New York - Port Washington. DAYLIGHT SAVING TIME (take an hour off). Only leaving times are printed: no arrivals.
# Miles: Woodside 5.1, Elmhurst 6.6, Corona 7.4, United Nations 8.7, Flushing (Main Street) 9.5, Murray Hill 10.3, Broadway 11.0, Auburndale 11.7, Bayside 12.6, Douglaston 13.9, Little Neck 14.5, Great Neck 15.7, Manhasset 17.2, Plandome 18.3, Port Washington 19.9.
# days: w week-days, y Mon. - Fri., k Saturday, s Sunday. GN = to or from Great Neck only.
from,days,to,times
New York,w,PW,12.12a 12.45a 1.42a 3.12a 5.45a 7.47a 8.37a 9.12a 9.42a 10.12a 10.42a 11.12a 11.42a 12.12p 12.42p 1.12p 1.42p 2.12p 2.42p 3.12p 3.42p 6.42p 7.12p 7.42p 8.12p 8.42p 9.12p 9.42p 10.12p 10.42p 11.12p 11.42p
New York,y,PW,6.48a 4.28p 4.55p 5.11p 5.19p 5.25p 5.37p 5.39p 5.55p 6.21p
New York,k,PW,6.59a 4.12p 4.42p 5.12p 5.42p 6.12p
New York,y,GN,7.18a 8.07a 4.09p 4.32p 5.59p 6.03p
New York,s,PW,12.12a 12.45a 1.42a 3.12a 6.45a 8.12a 9.12a 10.12a 11.12a 11.42a 12.12p 12.42p 1.12p 1.42p 2.12p 2.42p 3.12p 3.42p 4.12p 4.42p 5.12p 5.42p 6.12p 6.42p 7.12p 7.42p 8.12p 8.42p 9.12p 9.42p 10.12p 10.42p 11.12p 11.42p
Port Washington,w,NY,12.02a 1.10a 2.02a 4.25a 5.00a 6.00a 6.30a 6.59a 8.12a 9.32a 10.02a 10.32a 11.02a 11.32a 12.02p 12.32p 1.02p 1.32p 2.02p 2.32p 3.02p 3.32p 4.02p 7.32p 8.02p 8.32p 9.02p 9.32p 10.02p 10.32p 11.02p 11.32p
Port Washington,y,NY,7.14a 7.37a 7.57a 8.04a 8.39a 9.00a 4.35p 5.17p 6.40p
Port Washington,k,NY,7.26a 7.50a 8.36a 9.02a 4.32p 5.32p 6.02p 6.32p
Great Neck,y,NY,7.35a 7.52a 8.00a 8.30a 8.54a 9.14a 5.55p 6.40p 7.10p
Port Washington,s,NY,12.02a 1.10a 2.02a 6.00a 6.59a 8.02a 9.02a 10.02a 11.02a 11.32a 12.02p 12.32p 1.02p 1.32p 2.02p 2.32p 3.02p 3.32p 4.02p 4.32p 5.02p 5.32p 6.02p 6.32p 7.02p 7.32p 8.02p 8.32p 9.02p 9.32p 10.02p 10.32p 11.02p 11.32p
''')
