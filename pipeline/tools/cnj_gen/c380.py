"""Official Guide page 380, the Central R.R. of New Jersey, Table 13, week-days: writes timetables_cnj/src/p380_table13.txt. Notation as c375.py."""
from coast import *
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 380 (Brendan's image, 23 Dec 2026): Table 13, New York and Newark - Red Bank - Asbury Park - Bay Head Junction, week-days, April 25, 1948. EASTERN STANDARD TIME.
# Week-day trains do not run on holidays: Monday July 5 has the trains of page 381. South of Perth Amboy it is the New York & Long Branch (owned by the C.R.R. of N.J. and the Pennsylvania): pages 383 - 386 print the same trains, and the Pennsylvania's.
# Signs: a except Saturday and Sunday; k Saturday only; f, g on notice; natural sign (3308 at Perth Amboy and Sewaren) Saturday only: 3308-k. Newark, Kearny and Elizabeth times with a dot or a letter are connections (change at Elizabethport ...): left out.
# Through trains from and to Newark: 3501, 3551 (Essex Special), 3503 (The Newarker), 4309, 4300, 3550; to Kearny 4012. 3501, 3551, 3550 from June 26. East Ferry Street times from pages 383 and 385; Newark Airport 3.54 (4309) a note.
# 4227 (Fridays July 2 - September 3) is in Table 3. 4927 goes on to Freehold except Saturday (Table 8). Readings: 3303 Bay Head Junction 6.34 here, 6.24 on page 383: 6.24. Brielle (3306, 5.59, page 385) left out.
# The stops at West 8th Street, Bayonne, are from Table 14 (page 382).
'''.rstrip().split('\n')+['']
T('c13s','New York - Bay Head Junction, week-days',NYS,south('''3303 W a 2.00 .32 .53 -4 3.05 -2 .34 .48 -2 4.03 .07 .14 .37 .42 - 5.05 - .09 - .15 - .37 .40 .44 .49 .54 .57 6.04 .21 .24
3201 W a 6.08 .20 .44 .47 .49 .53 .56 7.00 .03 .06 .15 .30 f7.34 .38 .42
3305 W a 7.25 .38 .58 -7 8.15 .20 -2 .31 -2 .47 -2 9.01 - .05 - .09 - .16 .19 .22 .25 .30 - .35 .40 .43
3103 W a 9.35 .48 10.13 .17 - f10.21 .24 .28 .32 .35 .45 .51 f10.54 f10.58 11.03
3313 K a 11.00 .12 .27 -7 .43 -3 .55 -2 12.07 -2 .17 -5 .28 .31 - .35 -2 .41 .45 .48
3307 Y a 11.00 .12 .30 -7 .46 -3 12.00 -2 .14 -2 .25 - .29 - .33 - .39 .42 .45 .48 .52 .55 .58 1.02 .05
3309 K a 11.30 .42 f11.58 -14 12.33 -2 .43 - .47 - .51 .54 .57 1.00 - .04 .08 .11 .14 .18 .21
4005 K p 12.25 .38 .55 -11 1.20
3315 K p 12.40 .52 1.09 -7 .25 - .32 - .40 - .47 .55 .59 - 2.08 - .13 - .17 - .24 .27 .30 .34 .39 .42 .45 .49 .52
4017 K p 2.10 .22 .39 -7 .55 -3 3.07
3319 Y p 2.40 .52 f3.06 -14 .42 -2 .52 - .56 -3 4.03 -2 .09 .13 .16 .19 .23 .26
3203 W p 2.45 .58 3.16 .19 -3 .28 .31 .34 .40 .45 .48 .51 .55 .59 4.05 .12
4009 Y p 3.20 .33 f3.51 -11 4.16
3323 W p 3.40 .52 f4.09 -14 .48 .52 .56 5.00 - .05 - .09 .12 .17 .20 - .24 .28 .31 .34 .38 .41
4011 Y p 3.45 .57 f4.13 -5 .24 - .32 .37 -2 .46
4927 W p 4.00 .12 .42 .45 -2 .51 .54 .56 - 5.02 .06 .09 .12 .16'''),o)
T('c13sn','Newark - Bay Head Junction, week-days',NW,cols('''3501 K a 7.36 .38 -2 .50 -11 8.17 -2 .30 -2 .40 -5 .52 .55 .58 9.01 .05 .08 .11 .15 .18
3551 K a 11.03 .05 -14 .44 -2 .56 -2 12.06 - .10 - .14 - .18 .21 - .25 .29 -2 .36 .39
3503 W p 3.30 - .33 - .43 -7 4.00 -3 .11 -2 .24 .28 .32 .37 - .41 - .45 .48 .51 .54 .57 5.00 .04 .07 .10 .14 .17
4309 Y p 3.44 .46 .48 .54 4.00 -4 .10 -2 .18 -3 .30'''),o)
b='6.27 .30 .34 - .39 .43 .45 - .50 .52 .55 - .59 - 7.03 - .09 .13 -2 .25 '
T('c13n','Bay Head Junction - New York, week-days',rv(NYS),north('''4000 W a -20 5.11 f5.14 .18 .21 .26 - .32 .35 -3 .43 .47 6.03 .16
3302 W a 4.19 .22 .26 - .30 .33 .35 .38 .41 .43 .46 - .50 - .54 .57 5.01 .06 .13 .19 .23 -11 .51 6.09 .21
3200 W a -17 5.49 .55 - 6.05 - .11 .14 .19 - .26 .28 - f6.33 - .38 .42 .59 7.15
4002 Y a -20 6.19 -11 .48 7.06 .22
3304 Y a 5.18 .21 .25 - .30 .34 .37 .40 .43 .45 .48 - .52 .55 .58 6.01 .06 .11 .17 .23 .28 -12 7.09 .22
4902 W a -20 6.34 .37 .40 .43 .48 .53 .56 .59 f7.03 f7.06 .09 .13 .17 .37 .50
3306 W a 5.53 .56 6.02 .04 .07 .11 .13 .16 .19 .21 .24 .26 .29 .32 .35 -2 .45 .51 -13 f7.22 .37 .50
4004 W a -20 7.01 -2 .10 -8 .28 .44 .56
3308 Y a '''+b+'''-11 f7.50 8.08 .20
3308-k K a '''+b+'''-3 .36 - .39 -5 f7.50 8.08 .20
4008 Y a -20 7.30 -3 .43 - .49 -5 8.01 .18 .31
3314 W a 7.15 .18 .22 .25 .28 .32 - .36 .39 .42 .45 - .50 .53 .57 8.00 .05 .11 -2 .24 -2 .33 .38 -7 .54 9.12 .24
3316 W a 10.22 .25 .29 .31 .34 .38 - .42 .47 - .51 - .55 - .59 - 11.06 .13 -2 .25 -2 .34 .39 -7 .54 12.11 .24
3106 W p -20 3.16 -2 .29 .36 .41 .44 .47 f3.50 f3.53 .59 4.03 .06 .34 .46
3322 W p 2.56 3.00 .04 .07 .10 .14 - .18 .23 - .28 - .33 - .38 - .45 .52 -2 4.06 -2 .18 .23 .29 -6 .44 .59 5.11
3324 W p 5.33 .36 .40 .42 .46 .50 - .54 .57 - 6.02 - .07 - .11 - .16 .21 -2 .33 -2 .42 .46 -7 7.01 .17 .30
3204 W p -17 6.35 f6.41 f6.47 .50 f6.55 f6.59 7.03 .08 - .15 .19 -3 .27 .30 .49 8.01
3326 W p -17 8.00 .08 .15 .22 -2 .31 .45 - f8.51 -5 9.03 .22 .35
3330 W p 7.47 .50 .54 - .58 8.02 - .05 .08 - .11 - .15 - .19 -2 .28 -2 .42 -2 .51 .56 -7 9.12 .29 .42'''),o)
T('c13nn','Bay Head Junction - Newark, week-days',rv(NW),cols('''4300 W a -20 5.33 - .39 -9 6.05 - .16 .18 .21
3550 K a 10.11 .14 .18 .21 .24 .28 - .32 .35 - .41 - .46 - .51 - .59 11.06 -2 .20 -11 .50 -2 12.01 .04'''),o)
T('c13nk','Matawan - Kearny',rv(KE),cols('4012 W a -20 4.40 .43 .46 .50 .55 5.00 .03 .06 -3 .15 .19 .41'),o)
open(os.path.join(OUT,'p380_table13.txt'),'w').write('\n'.join(o)+'\n')
