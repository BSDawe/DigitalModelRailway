from t176 import mk,R,K,X,emit,P,T
from s352 import A
OUT='timetables_prsl/src/'
C=mk('MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;HM=Hammonton=31;EL=Elwood=37.2;EH=Egg Harbor=42.1;PO=Pomona=47.3;AP=Absecon - Pleasantville=52.8;AC=Atlantic City=58.9')
if __name__=='__main__':
    X.D.update(sm='Sat,Sun',wk='Mon,Tue,Wed,Thu,Fri,Sat');X.OPT|={'BS','TH','NP','FJ','MW','FS','BW'}
    o=T('s2d','2 Atlantic City - Philadelphia, week-days (and daily trains with the same stops)','''652 wk a|>HM 4.20 - f27 30 32 34 f36 40 f43 46 f47 49 52 55 58 f00 03 05 10 12 f14 16 18 24 27 35
654 mf a|>HM 5.15 - f22 25 f27 f29 f31 35 f38 41 f42 44 47 50 f53 f55 58 00 05 07 09 11 13 19 22 30
656 wk a|>HM 5.35 f40 f43 46 f48 f50 f52 56 f00 04 f05 07 f10 13 16 f18 21 23 28 30 32 34 36 44 47 55
542 wk a|>HA 6.45 47 49 51 53 59 02 10
104 mf a|6.10 >BW 7.05 08 15
304 wk a|>HA 7.16 >BW 25 28 35
1002 wk a|6.30 40 >HM 7.01 >HA 25 >FJ 40 46 55 00
502 wk a|>HA 7.27 29 f30 f32 34 40 43 50
1008 wk a|7.35 45 - 57 - 09 >HA 33 >FJ 47 54 04 08
508 wk a|>HA 8.36 >BW 45 48 55
1070 wk a|8.15 25 >HA 9.07
570 wk a|>HA 9.10 >BW 18 21 30
1014 wk a|9.30 40 - 52 - 05 >HA 30 >NP 50 59 03
514 wk a|>HA 10.32 >BW 40 43 50
1018 d p|12.30 >HA 1.25 >NP 44 56 00
518 d p|>HA 1.30 >BW 39 42 50
116 wk p|2.30 40 47 56 03 12 17 - 24 f26 f28 f30 35 f38 41 f42 44 47 50 53 f55 58 f00 06 f08 f10 f11 13 19 22 30
314 wk p|>HA 4.26 >BW 35 38 45
1022 wk p|3.35 45 >HM 4.11 >HA 36 >FJ 51 58 10 15
522 mf p|>HA 4.40 >BW 50 53 00
1026 d p|5.30 a40 >FJ d6.39 46 56 02
1038 wk p|9.00 >HM 31 >HA 56 >FJ f10.12 20 31 35
538 wk p|>HA 9.58 >BW 10.07 10 20''',R(A))
    o+=T('s2e','2 Atlantic City - Philadelphia, Sundays','''1010 sun a|8.35 45 - 56 - 08 >HA 32 >NP 51 00 05
510 sun a|>HA 9.35 >BW 44 47 55
1022 sun p|3.35 45 >HA 4.36 >FJ 51 58 10 15
120 sun p|5.00 10 >HM 32 >BW 6.02 05 15
126 sun p|7.20 f30 - f41 - 53 >BW 8.24 27 35
1032 sun p|7.40 >NP 8.51 01 05
1036 sun p|8.40 >NP 9.57 07 11
134 sun p|9.30 >HM 10.00 >BW 29 32 40''',R(A))
    o+=T('s2f','2 Atlantic City - Hammonton - Philadelphia by Clementon','''602 mf a|>HM 4.25 5.30 33 40
604 mf a|>HM 5.08 6.14 17 25
606 wk a|>HM 5.23 6.29 32 40
102 wk a|5.25 35 - 47 - 01 39 42 50
108 wk a|6.20 30 - 42 - 54 29 32 40''',R(C))
    open(OUT+'p353_table2_inward.txt','w').write('''# Pennsylvania-Reading Seashore Lines, Official Guide, May 1948, page 353 (Brendan's image, 22 Dec 2026): Table 2, Atlantic City - Philadelphia, April 25, 1948. EASTERN STANDARD TIME.
# "Schedule in effect April 25 to June 26, 1948, inclusive": used as the nearest, as with page 352. "Week-days, except May 31": Monday July 5 has the week-day service.
# Left out of the Sunday table: 1002 (502), 1070 (570), 1038, May 31 only; 314, last trip May 23. 1010, 510, 1036: Sunday only.
# The columns 1002-502, 1008-508, 1070-570, 1014-514, 1018-518, 1022-522, 1038-538, 1010-510 print the 1000 train with sign q (change at Haddonfield) and then the local on to Camden: here the locals stand by themselves from Haddonfield.
# 1070 goes on from Haddonfield to New York (the Pennsylvania's tables); 304, 314 and 542 begin at Haddonfield here (304 and 314 come from other branches: later tables).
# By Clementon (Table 4): 602, 604, 606, 102, 108.
# Signs: a stops to receive; b daily, except Saturday and Sunday; d stops only to discharge; f on signal; section "Daily, except Saturday and Sunday": 602, 604, 654, 104 (first trip May 24), 522. Camden (Federal Street) - Market Street Wharf is the Pennsylvania's ferry.
'''+'\n'.join(o))
