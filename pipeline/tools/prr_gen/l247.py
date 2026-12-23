from l246 import *
C2=mk('JA=Jamaica=11.3;MI=Mineola=20.5;WY=Westbury=23.4;HI=Hicksville=26.8;BG=Bethpage=29.9;BB=Babylon=38.2')+E[1:]
o=T('l246k','246 Montauk Division (continued)',[('m','Montauk - Babylon - Jamaica',R(E)[:-1]+R(M)),('b','Jamaica - Brooklyn',RB),('n','Jamaica - New York',RN)],'''103 mf|a >BB 7.01 - 07 10 13 15 - - 20 23 27 32 >RC 36|-|a >PE 8.16
107 mf|a >BB 7.07 12 - 16 - - 22 25 28 31 35 40 44 - - - >SA 55|-|a >PE 8.22
109 mf|a >BB 7.22 - - 30 - 34 - - - - 43 - >RC 48|-|a >PE 8.24
45 xs|a >PA 6.41 44 47 52 56 00 05 11 19/27 32 35 37 39 42 44 47 50 53 58 02 d05 - - - - 20|a 8.26 d31 38 43 49|a 8.23 - - - 42
117 mf|a >BB 7.52 57 00 02 05 07 - 11 14 17 20 23 26 >LY 30|-|a >PE 9.04
119 mf|a >BB 7.57 02 05 07 - 12 14 - 18 21 24 27 30 >LY 34|a >EN 8.58 03 09|-
51 xs|a >PA 8.48 51 54 58 02 06 11 17 25/27 - - 34 - - - - - - 45 48 51 - - - - 10.06|a 10.10 15 21 26 30|a 10.07 - - - 23
53 xs|a >PA 11.16 - 20 24 28 - 34 39 47/49 53 56 58 01 03 05 08 10 13 16 19 22 - - - - 37|p 12.40 44 50 55 59|p 12.38 - - - 54
55 xs|a >PA 11.56 59 02 06 14 18 23 28 36/39 43 46 49 - 54 56 59 01 04 09 14 20 24 - - - 37|p 1.40 44 50 55 59|p 1.39 - - - 55
57 mf|p >PA 2.05 08 11 15 19 23 28 33 41/44 48 51 54 57 00 02 05 08 11 15 18 22 - - - - 37|p 3.40 44 50 55 59|p 3.38 - - - 54
49 sat|p >PA 2.11 - - 18 22 - 28 33 41/44 48 51 54 57 00 02 05 08 11 15 18 22 - - - - 37|p 3.40 44 50 55 59|p 3.38 - - - 54
159 xs|p >BB 3.59 04 07 09 12 14 16 19 22 25 28 31 34 37 - d46 d47 52|p 4.54 58 04 09 13|p 4.54 - - - 11
63 xs|p >PA 5.10 13 16 21 26 31 36 43 55/58 02 05 07 10 12 14 17 20 23 27 30 33 - - 43 47 52|p 6.54 58 04 09 13|p 6.54 - - 04 13
67 xs|p >PA 7.27 - 31 35 39 - 46 52 00/02 06 09 11 - 16 18 21 23 26 29 32 35 38 - 46 49 54|p 8.57 02 08 13 17|p 8.58 - - 08 17
69 xs|p >PA 8.10 13 16 20 24 28 33 39 47/49 53 56 58 - 03 05 08 10 13 16 19 22 - - - - 37|p 9.42 46 52 57 01|p 9.39 - - - 55
179 xs|p >BB 11.09 13 16 18 - 23 25 28 30 33 36 39 42 - - 52 56 01|a 12.05 09 15 20 24|a 12.05 08 10 16 25
73 d|p >PA 11.20 23 26 30 34 38 42 47 55/57 01 04 06 08 11 13 16 18 21 24 27 30 - - 41 45 50|a 12.54 58 04 09 13|a 12.54 57 59 05 14
4185 sun|a >BB 7.00 04 07 09 - 14 16 19 22 25 28 31 34 38 - - 48 53|a 8.00 05 11 16 22|a 7.56 - - - 14
4005 sun|a 6.54 f10 f16 24 - 34 44 51 57 05 f09 f13 17 f21 f26 31 39 42 45 49 53 57 02 07 15/15 >JA 9.52|a 9.54 58 04 09 13|a 9.54 57 59 05 14
4045 sun|a >PA 10.49 52 55 59 03 07 12 17 25/27 31 34 37 - 41 43 46 48 51 55 58 02 05 - 13 16 21|p 12.23 28 34 39 43|p 12.23 - - - 40
4049 sun|p >PA 3.48 - 52 56 00 - 06 11 19/21 25 28 30 32 35 37 40 42 45 48 51 54 57 - 06 09 14|p 5.17 - 27 32 36|p 5.16 19 21 27 36''')
o+=T('l246l','246 Montauk Division (continued)',[('c','Montauk - Babylon - Jamaica by the Central Branch',R(C2)),('b','Jamaica - Brooklyn',RB),('n','Jamaica - New York',RN)],'''47 mf|a >PA 7.23 27 31 36 40 44 49 55 03 - - - z31 43|a 8.44 - 54 59 05|a 8.47 - - - 06
35 sat|a >SP 6.45 49 54 58 03 10 15 23 27 31 36 40 44 49 55 03 - - - z31 43|a 8.44 - 54 59 05|a 8.52 - - - 10
37 mf|a >SP 7.11 15 20 24 29 36 41 48 - - 56 - - 05 11 >JA 8.50|a 8.54 59 05 10 16|a 8.52 - - - 10
21 xs|a 6.31 47 56 04 - 12 22 30 36 46 - - 54 - - - 11 >BS d8.28 >JA 9.09|a 9.12 - 21 26 32|a 9.13 - - - 31
27 xs|a 8.29 45 56 08 13 19 29 36 42 51 55 00 04 09 15 20 29 - - 37 - - 46 52 00 - - 23 - 41|a 11.43 - 52 57 01|a 11.45 - - - 02
59 xs|p >PA 3.10 13 16 24 31 35 40 49 57 - 18 - - 39|p 4.51 - 00 05 09|p 4.45 - - 54 03
5 xs|p 2.40 56 05 18 f23 28 39 46 53 03 07 11 15 21 26 31 47 >BS 5.10 >JA 5.53|p 5.56 00 06 11 15|p 6.02 - - - 18
9 xs|p >SP 8.44 48 52 56 01 f06 11 20 - 24 28 32 - 39 45 - - 12 18 24 37|p 10.40 45 51 56 00|p 10.40 43 45 51 00
39 xs|p >SP 10.00 04 08 12 17 - 24 32 35 38 42 46 50 54 59 07 >JA 11.42|p 11.43 48 53 58 02|p 11.43 46 48 54 03
4041 sun|a >SP 5.47 51 55 59 04 f09 14 22 25 28 32 36 40 45 50 58 15 22 28 - 44|a 8.00 05 11 16 22|a 7.56 - - - 14
4007 sun|p 3.28 44 53 04 - 17 29 36 43 53 58 02 06 12 18 23 31 >JA 6.30|p 6.34 38 44 49 53|p 6.35 - - - 52
4053 sun|p >PA 6.06 09 13 18 22 26 31 37 45 >JA 7.21|p 7.26 30 36 41 45|p 7.26 - - - 43
4013 sun|p 6.17 33 42 51 - 04 14 23 30 40 - - - 54 >JA 9.05|p 9.10 14 20 25 29|p 9.10 - - - 27
4059 sun|p >SP 7.58 02 06 10 16 24 29 38 42 46 51 55 59 04 10 18 >JA 9.55|p 9.57 - 06 11 15|p 9.58 - - 08 17
4015 sun|p 7.29 45 54 05 - 18 30 37 44 54 >JA 10.17|p 10.21 26 32 37 41|p 10.23 - - - 39''')
if __name__=='__main__':
    save('p347_t246.txt',HEAD%('page 347','Table 246 (Montauk Division), inward, continued')+'''# May 3, 1948. 4011 (last trip May 9) is left out. 21 The Cannon Ball, 27 The South Shore Express, 5 The New York Express.
# Two numbers: 45-109 (Mon. - Fri.) and 45-113 (ex Sun), 59-159, 39-179, 4041-4185: at Babylon the train of the first number makes two, or a train of the second connects: entered as 109, 159, 179, 4185 from Babylon; 45 as 45-113. 57-153, 49-153, 51-129, 53-139, 55-143, 63-165, 67-169, 69-171, 73-181, 4045-4077, 4049-4089 one train, by the first number.
# 5 prints dashes in the Montauk line's rows between Babylon and Jamaica: its way is not printed (by the Central Branch taken; Claude). 4005 the same rows, dashes: by Lynbrook, as printed.
# Signs: d Saturdays only; z (47, 35 at Mineola) to discharge; f on signal. In 21 at Bay Shore Saturdays only.
# Additional trains, ends only: leave Patchogue for New York and Brooklyn Sundays 2.01, 4.29, 7.11, 9.59 p.m. (7.43 May 31 only); leave Babylon Sundays 5.58, Sat. 7.00, 7.55, Sun. 8.02, ex Sun 8.15, 9.01, Sun. 9.27, ex Sun 9.48, Sun. 10.31, ex Sun 10.45 a.m., Sun. 12.31, 1.31, ex Sun 1.47, Sun. 2.39, ex Sun 3.07, Sun. 3.22, ex Sun 4.53, Sun. 5.09, 5.37, 6.29, 6.51, ex Sun 6.55, Sun. 7.19, 7.51, 8.23, 8.56, 9.23, 10.00, ex Sun 10.01, Sun. 10.37, 11.09 p.m. (8.15 May 31 only).
''',o)
    open('timetables_lirr/src/p347_t247a.csv','w').write('''# Long Island Rail Road, Official Guide, May 1948, page 347 (Brendan's image, 22 Dec 2026): Table 247a, West Hempstead Branch (Valley Stream, Westwood, Malverne, Lake View, Hempstead Gardens, West Hempstead). DAYLIGHT SAVING TIME (take an hour off). Only leaving times are printed. days: w week-days, y Mon. - Fri., k Saturday, s Sunday.
# x: 6.44 p.m. from New York leaves 5 minutes earlier on Saturday.
from,days,to,times
New York,w,WH,12.41a 6.19a 6.51a 7.52a 9.03a 9.56a 10.58a 3.27p 4.20p 4.44p 5.32p x6.44p 7.23p 7.56p 8.56p 9.58p 10.55p 11.36p
New York,y,WH,11.58a 12.55p 1.58p 5.07p 6.01p
New York,k,WH,12.25p 1.20p 2.30p
New York,s,WH,12.41a 4.49a 6.19a 9.14a 11.17a 1.08p 4.51p 6.14p 7.17p 9.30p 11.36p
Brooklyn,w,WH,12.38a 6.20a 6.53a 7.52a 9.01a 9.58a 10.58a 3.25p 4.18p 4.40p 5.26p 6.42p 7.23p 7.58p 8.58p 9.58p 10.59p 11.41p
Brooklyn,y,WH,11.58a 12.55p 1.58p 5.08p 5.58p
Brooklyn,k,WH,12.24p 1.22p 2.32p
Brooklyn,s,WH,12.38a 4.50a 6.20a 9.14a 11.22a 1.10p 4.52p 6.06p 7.13p 9.28p 11.41p
West Hempstead,w,NY and Brooklyn,12.04a 6.17a 6.39a 7.13a 7.47a 8.16a 8.50a 10.12a 11.19a 4.29p 5.31p 6.58p 8.12p 9.12p 10.12p 11.14p
West Hempstead,y,NY and Brooklyn,12.12p 1.12p 2.12p 3.10p 7.34p
West Hempstead,k,NY and Brooklyn,12.09p 1.39p 2.43p 3.39p
West Hempstead,s,NY and Brooklyn,6.44a 8.25a 10.52a 12.54p 3.01p 5.54p 7.15p 8.40p 10.42p
''')
