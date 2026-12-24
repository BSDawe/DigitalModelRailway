"""Official Guide page 381, the Central R.R. of New Jersey, Table 13 continued: writes timetables_cnj/src/p381_table13.txt. Notation as c375.py."""
from coast import *
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 381 (Brendan's image, 23 Dec 2026): Table 13 continued: the evening trains southbound on week-days, and the Sunday and holiday trains, April 25, 1948. EASTERN STANDARD TIME.
# Monday July 5 is a holiday: the Sunday trains run. 'First trip July 4 / July 5, will not run September 5': on both days of the week shown that have Sunday service (Monday July 5, Sunday July 11).
# Signs as page 380. Through trains from and to Newark: 4313 (Bay Shore Special), 3561, 4351, 3563; 3562, 4352, 3566. 4251 and 4268 are in Table 3. Readings: 4053 Port Reading printed 11.50, 11.59 on page 384: 11.59.
# The stops at West 8th Street, Bayonne, are from Table 14 (page 382).
'''.rstrip().split('\n')+['']
T('c13t','New York - Bay Head Junction, week-day evenings',NYS,south('''3325 Y p 4.10 .22 .39 -13 5.09 .15 -2 .24 .27 .30 .33 .35 .37 .40 .43 .45 .48 .52 .55 .58 6.02 .05
3327 Y p 4.30 .42 .58 -7 5.14 -3 .25 .29 .34 .41 .45 .49 .53 .56 .59 - 6.03 - .07 - .11 .14 .18 .21 .23 .27 .30
4019 K p 4.30 .42 .58 -7 5.15 .20 -2 .29
4015 Y p 4.38 .50 5.09 -11 .34
3105 W p 4.45 .59 5.27 .30 -2 f5.36 .40 .43 .45 .51 .57 6.01 .05 .10
3331 W p 5.30 .42 f5.58 -11 6.23 - .30 .36 .40 .44 .47 - .51 - .55 .58 7.01 .04 - .08 .12 - .16 .20 .23
3333 W p 8.30 .42 .59 -7 9.16 .20 f9.23 - .29 - f9.36 .42 .46 .50 .54 - f9.58 - 10.02 .05 .08 .11 f10.14 .17 .21 .24 .27 .31 .34'''),o)
T('c13tn','Newark - Matawan, week-days',NW,cols('4313 Y p 4.37 - .41 - .52 -11 5.19'),o)
T('c13u','New York - Bay Head Junction, Sundays and holidays',NYS,south('''3373 S a 2.30 .47 3.03 .07 -3 .15 .18 - .32 .41 -2 .52 -2 4.12 .17 - .30 - .36 - .41 .44 .56 5.00 - .05 .09 f5.12 .15 .22 .30
3377 S a 8.20 .33 .50 -11 9.16 -2 .28 .32 - .40 - .44 - .49 .52 .55 .58 10.01 .04 .08 .11 .14 .18 .21
4051 S a 8.40 .53 9.09 -11 .36
3275 S a 10.00 .14 .38 .41 - f10.45 f10.48 .51 .53 f10.55 11.01 .07 -2 .17 -2 .29
3375 S a 10.35 .47 11.04 -17 .51 -5 12.01 .04 - .10 .14 - .18 .22 .25
4053 S a 11.20 .32 .50 -4 .59 12.03 - .09 .13 f12.16 f12.19 .22
3379 S p 3.10 .22 .38 -7 .54 .58 -2 4.07 -2 .20 .25 - .31 - .35 - .39 - .43 .46 - .50 .54 .57 5.00 .04 .07
3175 S p 3.35 .48 4.18 .21 - f4.25 f4.28 .32 .34 .36 .42 .48 f4.51 f4.54 .58
4055 S p 8.15 .28 .54 .57 -3 9.05 .09 - .16 .22 f9.25 f9.28 .32
3381 S p 8.45 .58 9.15 -11 .41 - f9.48 .55 .59 - 10.06 - f10.10 - .14 .17 .20 .23 - .27 .30 - .35 .39 .42'''),o)
T('c13un','Newark - Bay Head Junction, Sundays and holidays',NW,cols('''3561 S a 7.30 -21 8.28 -5 .40 .43 - .49 .53 - .58 9.02 .05
4351 S a 7.55 .57 -2 8.09 -11 .35
3563 S a 11.00 -3 .15 -14 .53 -2 12.03 -5 .13 .16 - .21 .25 - .29 .33 .36'''),o)
T('c13v','Bay Head Junction - New York, Sundays and holidays',rv(NYS),north('''3270 S a -17 5.35 .41 .47 .52 f5.56 f6.00 .04 .09 - .15 .18 -4 .28 .48 7.00
3376 S a 7.13 .16 .20 .23 .26 .30 .33 .36 .39 .42 .45 - .49 - .54 - 8.00 .05 -2 .19 -2 .29 .34 -7 .51 9.07 .20
4050 S p -20 3.30 -2 .41 .46 -7 4.03 .21 .33
3380 S p 2.50 .54 .59 3.02 .05 .09 .12 .15 .19 .22 .25 - .29 - .34 -2 .44 -14 4.21 .38 .50
3176 S p -20 5.33 f5.36 f5.40 .44 .49 .54 .57 6.00 f6.03 f6.06 f6.09 .13 .16 .40 .54
3394 S p 5.22 .25 .29 .32 .35 .38 - .43 .48 -5 .58 -2 6.07 -15 .59 7.12
3384 S p 5.38 .41 .45 .48 .51 .55 .58 6.01 .05 .08 .11 - .15 - .20 -2 .32 -2 .45 -11 7.12 .29 .41
4060 S p -20 8.15 -11 .41 .58 9.10
3386 S p 7.20 .23 .27 .30 .33 .37 .40 .43 .47 -5 .59 -2 8.09 -6 .32 -7 .48 9.04 .16
4070 S p -20 9.46 -11 10.13 .31 .43'''),o)
T('c13vn','Bay Head Junction - Newark, Sundays and holidays',rv(NW),cols('''3562 S p 5.28 .32 .37 .40 .43 .47 - .52 .56 -5 6.06 -2 .16 -18 7.08
4352 S p -20 7.35 -15 8.16
3566 S p 7.15 .18 .22 - .26 .31 - .35 .39 -5 .51 -2 8.01 -18 .50'''),o)
open(os.path.join(OUT,'p381_table13.txt'),'w').write('\n'.join(o)+'\n')
