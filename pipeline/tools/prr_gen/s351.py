from t176 import mk,R,K,X,emit,P,T
import re
OUT='timetables_prsl/src/'
E=mk('BS=Philadelphia (Broad St.)=-6;TH=Philadelphia (30th St.)=-5.1;NP=North Philadelphia=-.5;FJ=Frankford Junction=2.7;AP=Absecon - Pleasantville=52;AC=Atlantic City=58.5')
C=mk('MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;AP=Absecon - Pleasantville=51;AC=Atlantic City=58')
H=mk('MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6')
if __name__=='__main__':
    X.D.update(sm='Sat,Sun',wk='Mon,Tue,Wed,Thu,Fri,Sat')
    o=T('s351a','Philadelphia (Broad St.) - Atlantic City','''1003 wk a|7.15 20 30 36 40 50
1011 d a|9.30 36 47 53 50 00
1017 sm a|11.30 34 44 49 - 1.00
1021 wk p|12.30 36 48 f53 57 07
1029 d p|3.40 44 54 00 00 10
1031 wk p|4.25 29 38 44 45 55
1035 d p|7.40 45 56 - 05 15
1041 d p|10.59 03 14 - 25 35
1007 sun a|8.30 34 44 49 50 00'''.replace('4.25 29 38 44 45 55','4.25 29 38 44 5.45 55').replace('54 00 00 10','54 4.00 5.00 10').replace('47 53 50 00','47 53 10.50 00').replace('44 49 50 00','44 49 9.50 00').replace('30 36 40 50','30 36 8.40 50').replace('56 - 05 15','56 - 9.05 15').replace('03 14 - 25 35','03 14 - 12.25 35').replace('48 f53 57 07','48 f53 1.57 07'),E)
    o+=T('s351b','Philadelphia (Market Street Wharf) - Camden - Atlantic City','''105 wk a|5.50 58 01 44 55
125 sat p|12.00 08 11 05 15
133 mf p|3.00 07 10 - 4.05
135 wk p|4.05 13 16 5.08 20
137 wk p|5.00 08 11 10 20
111 sun a|8.00 08 11 05 15
117 sun a|10.00 08 11 00 10
129 sun p|1.00 08 11 05 15'''.replace('58 01 44 55','58 01 7.44 55').replace('08 11 05 15\n117','08 11 9.05 15\n117').replace('08 11 05 15\n133','08 11 1.05 15\n133').replace('08 11 10 20','08 11 6.10 20').replace('129 sun p|1.00 08 11 05 15','129 sun p|1.00 08 11 2.05 15').replace('08 11 00 10','08 11 11.00 10'),C)
    o+=T('s351c','Philadelphia (Market Street Wharf) - Camden: change at Haddonfield','''503 wk a|7.25 33 36
573 wk a|10.45 53 56
521 mf p|12.40 48 51
535 d p|7.50 58 01''',H)
    o+=T('s351d','Atlantic City - Philadelphia (Broad St.)','''1002 wk a|6.30 40 7.40 46 55 00
1008 wk a|7.35 45 8.47 54 04 08
1014 wk a|9.30 40 - 10.50 59 03
1018 d p|12.30 - - 1.44 56 00
1022 d p|3.35 45 4.51 58 10 15
1026 d p|5.30 a40 d6.39 46 56 02
1038 wk p|9.00 - f10.12 20 31 35
s835 sun a|8.35 45 - 9.51 00 05
s740 sun p|7.40 - - 8.51 01 05
s840 sun p|8.40 - - 9.57 07 11''',R(E))
    o+=T('s351e','Atlantic City - Camden - Philadelphia (Market Street Wharf)','''e525 wk a|5.25 35 6.39 42 50
e610 mf a|6.10 - 7.05 08 15
e620 wk a|6.20 30 7.29 32 40
e230 wk p|2.30 40 4.19 22 30
s500 sun p|5.00 10 6.02 05 15
s720 sun p|7.20 f30 8.24 27 35
s930 sun p|9.30 - 10.29 32 40''',R(C))
    o+=T('s351f','Camden - Philadelphia (Market Street Wharf): change at Haddonfield','''f740 wk a|7.40 43 50
f845 wk a|8.45 48 55
f918 wk a|9.18 21 30
f1040 wk a|10.40 43 50
f139 d p|1.39 42 50
f450 mf p|4.50 53 00
f1007 wk p|10.07 10 20
f944 sun a|9.44 47 55''',R(H))
    open(OUT+'p351_atlantic_city.txt','w').write('''# Pennsylvania-Reading Seashore Lines, Official Guide, May 1948, page 351 (Brendan's images, 22 Dec 2026): Philadelphia - Atlantic City, both ways. EASTERN STANDARD TIME.
# The page prints no train numbers: 1002 - 1041 are from the Pennsylvania's Tables 47 / 48 (same North Philadelphia and Atlantic City times); outward the rest are from Table 2 (page 352), which agrees with every time here: use Table 2; inward some are Claude's labels (the leaving time with a letter) until the detailed tables come. The through New York trains 1070 - 1080 are in the Pennsylvania's Tables 22 and 33.
# The two tables are "Week-days, except May 31" and "Sundays, and May 31": Monday July 5 has the week-day service.
# Connections by Camden printed with sign t change at Haddonfield: here with their Camden times only (s351c, s351f); the Haddonfield times are in the detailed tables. The 8.15 a.m. from Atlantic City (Absecon - Pleasantville 8.25) has only a Camden connection: Camden (Broadway) 9.18.
# Left out: sign g, Monday May 31 only (4.05 p.m. from the Wharf on Sundays; 6.30, 8.15 a.m. and 9.00 p.m. from Atlantic City on Sundays).
# Days: k Saturday (11.30 a.m. from Broad Street, also in the Sunday table: Saturday and Sunday; 12.00 noon from the Wharf); y, p except Saturdays from May 21 / 24 (3.00 p.m., 6.10 a.m.); s and z except Saturday (connections). m accommodation train (5.50 a.m., 2.30 p.m.). Parlor cars to Broad Street marked in print.
# Philadelphia (Market Street Wharf) - Camden (Federal Street) is the Pennsylvania's ferry. Miles are Claude's, for the checks.
'''+'\n'.join(o))
