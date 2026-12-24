"""Official Guide page 382, the Central R.R. of New Jersey, Table 14: writes timetables_cnj/src/p382_table14.txt. Notation as c375.py."""
from coast import *
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 382 (Brendan's image, 23 Dec 2026): Table 14, New York and Newark - Matawan - Keansburg - Atlantic Highlands - Highlands, April 25, 1948. EASTERN STANDARD TIME.
# Only the branch beyond Matawan is entered here: the 4000s run through (black diamond Jersey City, square Newark, triangle Kearny) and are in Table 13 to Matawan; the 5000s are branch trains, change at Matawan (e, t). 4057 and 4052 do not call at Matawan: entered whole.
# Monday July 5 is a holiday: the Sunday trains run. 4351, 4057, 4352, 4070: from July 4 or 5, not September 5. The column headed 3351 is Table 13's 3551.
'''.rstrip().split('\n')+['']
A=R('29.3 Matawan|30.9 Keyport|32.6 Union Beach|34.7 Keansburg|36.6 Port Monmouth|37.4 Belford|39.1 Leonardo|40.2 Atlantic Highlands|41.6 Hiltons|42.8 Water Witch|43.7 Highlands')
F=R('0.0 New York (Liberty Street)|1.0 Jersey City|7.6 West 8th Street (Bayonne)|10.6 Elizabethport')+A
T('c14s','Matawan - Highlands',A,cols('''5005 W a 8.35 .41 .45 .53 .57 9.00 .04 .12 f9.16 .19 .22
5013 K a 11.59 12.04 .07 .12 .16 .19 .23 .28 f12.32 .35 .37
5007 Y p 12.03 .08 .12 .17 .21 .24 .28 .33 f12.37 .40 .42
4005 K p 1.21 .26 .29 .34 .37 .40 .45 .49 f1.53 .56 .58
4017 K p 3.09 .13 .17 .23 .27 .30 .37 .41 f3.45 .48 .50
4009 Y p 4.17 .21 .25 .30 - .34 .38 .42 f4.46 .48 .50
4309 Y p 4.31 .35 .39 .45 .49 .52 .56 .59
4011 Y p 4.47 .51 .55 5.01 .05 .08 .11 .16 f5.19 .22 .25
4313 Y p 5.20 .24 .28 .34 .37 .39 .43 .47 f5.50 .53 .55
4019 K p 5.30 .34 .38 .44 .48 .51 .55 6.00 f6.04 .07 .10
4015 Y p 5.35 .39 .42 .47 .50 .53 .56 6.01 f6.05 .08 .10
5031 W p 6.26 .31 .34 .39 .42 .44 .48 .52 f6.56 .59 7.01
5033 W p 9.32 .37 .40 .45 .48 .51 .54 .58 f10.02 .05 .07
4351 S a 8.36 .40 .43 .48 .52 .55 9.00 .04 - .11 .14
4051 S a 9.38 .42 .45 .49 .52 .55 .59 10.03 - .10 .13
4053 S p 12.23 .27 .30 .35 .38 .41 .45 .50 - .57 1.00
4055 S p 9.43 .47 .50 .54 .58 10.00 .04 .08 - .15 .18'''),o)
T('c14w','New York - Highlands',F,cols('4057 S a 9.00 .14 f9.24 .30 - 10.01 .05 .10 .14 .17 .21 .26 - .33 .36'),o)
T('c14n','Highlands - Matawan',rv(A),cols('''4012 W a -3 4.13 .16 .20 .22 .26 .31 .35 .39
4000 W a 4.31 .34 - .40 .43 .48 .51 .56 5.01 .05 .10
4300 W a 4.51 .54 - 5.00 .04 .08 .10 .16 .21 .25 .31
4002 Y a 5.37 .40 - .47 .51 .55 .58 6.03 .08 .13 .18
4004 W a 6.20 .23 f6.26 .30 .33 .37 .40 .46 .51 .56 7.00
4008 Y a 6.54 .57 f7.00 .05 .08 .11 - .16 .21 .25 .29
5016 W a 10.37 .40 f10.42 .49 .52 .56 .58 11.04 .09 .13 .20
5022 W p 3.15 .18 f3.20 .25 .28 .32 .35 .41 .47 .53 4.02
5030 W p 8.00 .03 - .10 .13 .17 .19 .23 .28 .32 .39
5076 S a 7.36 .39 - .48 .51 .55 .58 8.03 .07 .11 .15
4050 S p 2.51 .54 - 3.02 .05 .10 .13 .17 .21 .25 .29
4352 S p 6.47 .51 - 7.01 .04 .09 .12 .19 .24 .28 .33
4060 S p 7.23 .27 - .35 .38 .44 .48 .56 8.04 .10 .14
4070 S p 9.02 .06 - .14 .17 .21 .24 .29 .36 .40 .44'''),o)
T('c14e','Highlands - New York',rv(F),cols('4052 S p 5.54 .58 - 6.06 .09 .13 .16 .23 .28 -2 7.02 f7.08 .18 .30'),o)
open(os.path.join(OUT,'p382_table14.txt'),'w').write('\n'.join(o)+'\n')
