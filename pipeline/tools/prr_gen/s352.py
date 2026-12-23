from t176 import mk,R,K,X,emit,P,T
OUT='timetables_prsl/src/'
A=mk('BS=Philadelphia (Broad St.)=-9.4;TH=Philadelphia (30th St.)=-8.5;NP=North Philadelphia=-3.9;FJ=Frankford Junction=-.7;MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;CO=Collingswood=5.1;CU=Cuthbert=5.8;WE=Westmont=6.5;WH=West Haddonfield=7;HA=Haddonfield=7.5;WC=Woodcrest=9.6;AS=Ashland=10.5;OS=Osage=11.2;KI=Kirkwood=12.2;LI=Lindenwold=13.3;LU=Lucaston=14.6;WB=West Berlin=16;RC=Reed Crossing=16.8;BE=Berlin=17.2;BB=Bishops Bridge=18.4;AT=Atco=19.8;DU=Dunbarton=21.4;FI=Fisher=22;CH=Chesilhurst=22.8;WF=Waterford=23.5;AN=Ancora=25.5;WJ=Winslow Junction=27.9;HM=Hammonton=31;EL=Elwood=37.2;EH=Egg Harbor=42.1;PO=Pomona=47.3;AP=Absecon - Pleasantville=52.8;AC=Atlantic City=58.9')
if __name__=='__main__':
    X.D.update(sm='Sat,Sun',wk='Mon,Tue,Wed,Thu,Fri,Sat');X.OPT|={'BS','TH','NP','FJ','MW','FS','BW'}
    o=T('s2a','2 Philadelphia - Atlantic City','''105 wk a|>MW 5.50 58 01 08 f10 f12 f14 16 f20 22 f23 26 29 32 35 f37 39 f41 45 f49 f50 f52 55 f58 01 08 16 26 33 44 55
503 wk a|>MW 7.25 33 36 >HA 45
1003 wk a|7.15 20 30 36 >HA 52 >HM 8.17 - 28 - 40 50
311 wk a|>MW 7.40 48 51 >HA 8.00
1011 d a|9.30 36 47 53 >AP 10.50 00
573 wk a|>MW 10.45 53 56 >HA 11.04
1073 d a|>HA 11.12 >AP 55 05
1017 sm a|11.30 34 44 49 >HA 12.05 >HM 30 >AC 1.00
125 sat p|>MW 12.00 08 11 >HM 42 - 53 - 1.05 15
651 sat p|>MW 12.00 09 12 18 20 22 24 26 30 32 f34 37 40 f43 46 f48 50 52 56 f59 f01 f03 05 >HM 16
521 mf p|>MW 12.40 48 51 >HA 59
1021 wk p|12.30 36 48 f53 >HA 1.08 >HM 33 - 45 - 57 07
655 mf p|>MW 2.15 23 26 32 f34 f36 f38 40 f44 46 f48 50 f53 f56 59 f01 03 f05 09 f12 f13 f15 f17 - f23 28
133 mf p|>MW 3.00 07 10 >AC 4.05
1077 wk p|>HA 4.11 >AP 53 04
1029 d p|3.40 44 54 00 >HA v4.16 >AP 5.00 10
135 wk p|>MW 4.05 13 16 >HM 46 - 57 - 5.08 20
509 mf p|>MW 4.20 28 31 38 40 42 45 47 f50 53
1031 wk p|4.25 29 38 44 >HA 59 >HM 5.23 >AP 45 55
663 wk p|>MW 4.50 00 03 09 11 13 15 17 f21 23 25 28 31 34 37 39 41 43 47 f51 53 55 57 f00 - 10
665 mf p|>MW 5.25 33 36 42 44 46 48 50 54 56 f58 f01 f04 f07 10 f12 14 f16 19 f22 f24 f26 f28 f31 f35 40
535 d p|>MW 7.50 58 01 >HA 09
1035 d p|7.40 45 56 >HA 8.17 >HM 42 - 54 - 9.05 15
1041 d p|10.59 03 14 >HA 36 >HM 12.01 - 13 - 25 35
111 sun a|>MW 8.00 08 11 >HM 42 - 53 - 9.05 15
1007 sun a|8.30 34 44 49 >HA 9.04 >AP 50 00
117 sun a|>MW 10.00 08 11 >AP 11.00 10
129 sun p|>MW 1.00 08 11 >HM 42 - 53 - 2.05 15''',A)
    C=mk('MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;HM=Hammonton=31;EL=Elwood=37.2;EH=Egg Harbor=42.1;PO=Pomona=47.3;AP=Absecon - Pleasantville=52.8;AC=Atlantic City=58.9')
    o+=T('s2c','2 Philadelphia - Hammonton - Atlantic City by Clementon','''603 sat a|11.45 55 58 1.00
607 mf p|3.30 39 42 4.50
611 mf p|4.25 35 38 5.38
137 wk p|5.00 08 11 45 f50 59 - 6.10 20
613 wk p|5.00 10 13 6.20''',C)
    open(OUT+'p352_table2.txt','w').write('''# Pennsylvania-Reading Seashore Lines, Official Guide, May 1948, page 352 (Brendan's image, 22 Dec 2026): Table 2, Philadelphia - Atlantic City, April 25, 1948. EASTERN STANDARD TIME.
# "Schedule in effect April 25 to June 26, 1948, inclusive": the July schedule is not in this Guide; used as the nearest (as with the Pennsylvania's Tables 32 and 39).
# "Week-days, except May 31" and "Sundays and May 31": Monday July 5 has the week-day service. 135 and 1077 in the Sunday table run May 31 only; 315 ended May 23: left out.
# The table prints the connections of 1003 (503), 1073 (573), 1021 (521) and 1035 (535) in the same columns, with sign q (change at Haddonfield for points east): here the local trains Market Street Wharf - Haddonfield stand by themselves. 1073 and 1077 come from New York (the Pennsylvania's Tables 22 and 33).
# By Clementon (the Reading side: Table 4): 603, 607, 611, 613, 137.
# Signs: a Mon. - Fri.; k Saturday; f on signal; v (1029 at Haddonfield) on Sundays does not stop (May 31 only). Market Street Wharf - Camden is the Pennsylvania's ferry. Miles west of Camden by Frankford Junction are Claude's.
'''+'\n'.join(o))
