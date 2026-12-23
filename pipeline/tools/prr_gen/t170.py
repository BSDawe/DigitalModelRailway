import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
X.D.update(xsat='Mon,Tue,Wed,Thu,Fri,Sun',s5='Mon,Sun')
def tz(o,at,z,first='E'):
    """put a change of zone before the first row whose name starts with at"""
    r=[]
    done=False
    for l in o:
        if l.startswith('@section'): l='@section A '+first; done=False
        if not done and '|' in l and l.split('|')[1].strip().startswith(at): r.append('@tz '+z); done=True
        r.append(l)
    return r
L=[('PI','Pittsburgh (Penna. Station)',0),('FS','Federal Street (Pittsburgh)',1.0),('SW','Sewickley',12.5),('AM','Ambridge',16.5),('FR','Freedom',23.9),('RO','Rochester',25.8),('NB','New Brighton',29.0),('BF','Beaver Falls',30.3),('HL','Highland',36.5),('NG','New Galilee',40.2),('EN','Enon',45.2),('EP','East Palestine',49.9),('NW','New Waterford',54.3),('CB','Columbiana',59.7),('LE','Leetonia',63.1),('SA','Salem',69.6),('GF','Garfield',75.6),('BE','Beloit',77.7),('SE','Sebring',79.0),('AL','Alliance',83.0),('CA','Canton',101.7),('MS','Massillon',109.5),('NL','North Lawrence',116.6),('OR','Orrville',124.0),('SM','Smithville',129.5),('WO','Wooster',135.1),('SH','Shreve',144.5),('LV','Loudonville',156.5),('MA','Mansfield',175.3),('CR','Crestline',188.8),('BU','Bucyrus',201.2),('US','Upper Sandusky',218.0),('DU','Dunkirk',236.8),('AD','Ada',246.1),('LI','Lima',260.9),('DE','Delphos',275.1),('VW','Van Wert',288.0),('FW','Fort Wayne',320.4),('CC','Columbia City',339.3),('WR','Warsaw (Winona Lake)',359.7),('PL','Plymouth',384.6),('VA','Valparaiso',424.8),('WE','Wheeler',431.4),('HO','Hobart',435.3),('BR','Broadway (Gary)',441.0),('GA','Gary',443.4),('IH','Indiana Harbor (East Chicago, Hammond)',448.5),('WH','Whiting',451.6),('SC','South Chicago',455.9),('EG','Englewood',461.4),('CH','Chicago (Union Station)',468.4)]
w='''59 d a|12.19 >CR p3.50 >FW p4.58 >PL 6.02 >GA p7.00 >EG d20 35
29 d a|12.52 >CR d4.24 >FW d5.32 >EG d7.45 8.00
71 d a|2.06 >CR 5.53 >LI 7.07 >VW f33 >FW 7.07 32 >PL 8.14 >GA i9.09 >EG d30 45
23 d a|4.58 >AL 6.37 7.06 t19 >OR e35 >WO 52 >MA 8.46 9.07/14 30 >DU 10.06 18 42 >FW 10.38/43 >WR 11.24 53 12.31 >GA 55 >EG d1.20 35
79 d a|8.05 >CA 10.04 >MA 11.30 53 >FW 1.00 >WR 43 >EG d3.23 40
53 d a|8.30 >SW 49 >RO 9.05 >BF 14 >EP 42 >SA 10.06 >AL 27 53 11.06 >OR 24 >WO 40 >MA 12.26 45/51 1.07 >AD 50 2.07 >VW 35 >FW 2.12/17 >PL 3.17 57 >GA 4.20 >EG d41 5.00
43 d a|9.50 >SW 10.10 >RO 28 >EP 11.01 >SA 25 >AL 49 12.23 39 >OR 59 >WO 1.16 >LV e41 2.19 40/50 >US 3.23 >AD s51 4.10 o24 40 >FW 4.18/28 >WR 5.10 40 6.22 >GA 48 54 >EG d7.10 30
123 sun p|1.30 >SW 50 >RO 2.07 >SA 3.00 >AL 20 52 4.07 >OR 25 >WO 39 >MA 5.35 55/01 17 37 >LI 7.20 >FW 7.22/27 >WR 8.10 40 >GA 9.40 >EG 10.00 15
113 xs p|1.30 >SW 50 58 >RO 2.10 >NG f28 >NW 44 50 55 3.07 f14 >AL 30 4.06 23 >OR 51 >WO 5.13 29 47 6.35 55/10 27 47 >LI 8.42 >VW 9.10 >FW 8.47/02 >WR 51 10.21 >GA 11.22 >EG 44 12.05
45 d p|6.00 04 20 29 >RO 43 >BF 54 >AL 9.06 42 59 >OR 10.20 >WO 35 >MA 11.44 12.05/20 >LI 1.45 >VW f2.14 >FW 1.52/12 >PL 3.14 54 >GA 4.20 28 >EG 45 5.00
63 d p|10.00 >SW f18 >RO 34 >BF a40 >SA 11.30 >AL 48 >OR 12.38 >CR d2.07 >FW 3.30 >GA v5.40 >EG d6.05 30
105 d p|10.10 >SW 29 >RO 45 >BF 51 >SA 11.39 >AL 56 12.23 >OR a53 >MA 2.15
5 d p|10.55 >CR d2.48 >FW 3.57 >GA z5.59 >EG d6.23 40
77 d p|11.21 >MA 2.47 3.10 >LI 4.27 >FW 4.25 >GA d6.25 >EG d47 7.05
49 d p|11.52 >CR d3.34 >FW 4.43 >EG d7.05 20
69 d a|1.30 >MA 4.56
39 d a|4.20 >SA f5.40 >AL 6.02
363 d p|4.15 19 35 >RO 51 >BF 58 >EP 5.24 >SA 50 >AL 6.13'''
w2='''451 d a|>VA 4.45 53 59 08 12 21 32 40 48 05
455 ts a|>VA 5.25 33 39 48 53 06 16 25 33 50
201 d a|>FW 3.25 >GA v5.30 v37 >EG d53 6.30
1 d a|>FW 10.00 >GA v11.49 >EG d12.10 25
7 d p|>FW 6.43 >GA v8.33 >EG d55 9.10'''
e='''52 d a|8.30 45 >GA 9.07 >VA 29 10.12 40 >FW 11.18/25 1.01 19 45 57 >US 2.27 52 3.12/19 42 >WO 4.27 >OR 45 >MS 5.03 22 50 >SA 6.06 >EP 32 >BF b58 >AM o7.15 21 >PI 45
22 d a|11.30 45 >IH u12.01 a09 >FW 1.56/01 >LI 3.59 >DU 4.22 >CR 5.13/20 39 >WO 6.21 >OR 38 >MS 56 7.13 36 >BF 8.35 >RO 44 >SW 59 >PI 9.20
70 d p|1.30 c45 >FW 3.51 5.27 >LI 56 >CR 7.07 32 >CA 8.51 >BF 10.11 >PI 47
48 d p|2.30 45 >GA y3.07 >PL 4.02 >FW 59 >CR 8.10 >PI 11.42
76 d p|3.00 15 >GA a37 >PL 4.31 >FW 5.28 >LI 7.30 >CR 8.37 9.02 >CA 10.23 >PI 12.18
28 d p|3.30 45 >FW 5.51 >CR 8.59 >PI 12.26
58 d p|3.50 05 >GA n25 >PL n5.21 >FW n6.18 >LI 8.20 >CR n9.27 >PI 12.54
42 d p|4.30 45 >GA a5.07 >VA y26 6.07 35 >FW 7.12/17 >LI 9.20 >US 10.04 >CR 40 11.08 >OR 12.03 >CA 33 >PI 2.33
2 d p|6.00 15 >FW 8.21 >CR 11.29 >PI 2.56
34 d p|7.00 15 >IH u31 38 >VA 8.01 >WR 9.07 30 53/15 12.06 >LI 50 >BU 1.54 2.15/45 3.09 >WO 55 >OR 4.15/40 >MS 7.06 40 8.30 >RO 10.55 >AM 11.09 18 d34 40
62 d p|9.15 30 >GA u51 >FW 11.39 >LI 1.47 >CR 3.00 >AL 5.13 >BF v6.14 >SW b36 >PI 7.00
54 d p|11.15 30 >IH z45 z52 >FW 1.43 >CR d5.03 >CA 6.46 >SA 7.23 >PI 8.48
144 sat p|11.45 59 >VA 12.44 1.33 >FW 2.30/55 4.31 >LI 5.20 >US 6.04 27 45/10 40 06 >WO 41 >OR 9.06 >MS 29 53 10.27 f37 39 >SA 52 f03 f13 >EP f29 >HL f51 04 >RO 16 >AM 30 47 >PI 1.15
44 xsat p|11.45 59 >VA 12.44 1.33 >FW 2.30/55 4.31 >LI 5.20 >US 6.04 27 45/10 40 06 25 43 55 9.15 f24 41 07 43 55 57 >SA 11.16 28 35 >EP 54 f02 12 f18 33 38 48 >AM 1.03 13 >PI 35'''
e=e.replace('4.15/40 >MS','4.15/6.40 >MS')
e2='''106 d a|>MA 2.35 >OR 3.39 >CA 4.12 38 >SA 55 >EP 5.17 >BF 45 >RO 53 >SW q6.13 >PI 40
362 d a|>AL 8.21 >SA 39 >EP 9.01 >BF 27 >RO 34 >SW 51 d10.09 15
38 d p|>AL 8.16 >SA 32 >SW 9.40 >PI 10.00
68 d p|>MA 8.48 >CA 10.08 f31 >PI 12.09'''
e3='''8 d a|9.15 30 >GA u52 >FW 11.41
14 d p|4.15 c30 >GA u52 >FW 6.36
200 d p|11.30 45 >GA u12.07 >FW 1.57
460 sat a|11.35 50 58 08 16 24 29 39 45 55
458 s5 p|2.32 45 53 04 09 15 20 31 37 47
454 tf p|3.32 46 53 05 14 26 31 42 50 00
456 ts p|4.35 50 58 08 15 23 28 38 45 55'''
NM={'59':'Liberty Limited','29':'Broadway Limited','71':'The Admiral','23':'Manhattan Limited','79':'The Pennsylvanian','53':'The Fort Pitt','63':'The Golden Triangle','5':'Pennsylvania Limited','77':'The Trail Blazer','49':'The General','69':'The Red Arrow','201':'The Southland','1':'The Chicago Arrow','7':'The Red Bird','39':'The Clevelander','52':'The Fort Pitt','22':'Manhattan Limited','70':'The Admiral','48':'The General','76':'The Trail Blazer','28':'Broadway Limited','58':'Liberty Limited','42':'The Rainbow','2':'Pennsylvania Limited','34':'Valley Special','62':'The Golden Triangle','54':'Gotham Limited','38':'The Clevelander','8':'The Red Bird','68':'The Red Arrow','14':'The Detroit Arrow','200':'The Southland, Mid-City Express'}
H='''# Pennsylvania Railroad, Official Guide, May 1948, pages 331 and 332 (Brendan's images, 22 Dec 2026): Table 170, Pittsburgh - Chicago, both ways, April 25, 1948. EASTERN STANDARD TIME Pittsburgh - Van Wert, CENTRAL STANDARD TIME Fort Wayne - Chicago.
# Additional trains Pittsburgh - Enon: Table 175 (another of that number, not the Waynesburg one). Table 171 (Alliance - East Liverpool): freight service only: nothing.
# 45 and 34 run between Beaver Falls / Rochester and Alliance by Youngstown and Niles (not by Salem); 34 stands at Orrville 4.15 - 6.40 a.m.
# 105 and 106, 69 and 68: to and from Detroit from Mansfield. 201 / 200 (The Southland, Florida), 1 / 7 and 8 / 14 (Detroit, with the Wabash): Fort Wayne - Chicago here. 201 takes 37 minutes from Englewood to Chicago as printed. 39 / 38 and 363 / 362: Cleveland trains to and from Alliance.
# Days: 455, 454, 456 do not run July 5; 458 (Sundays) does. 44 daily except Saturday and 144 Saturdays, the days they leave Chicago. 144 also stops on signal at New Brighton (no time printed).
# Signs: a to receive on signal; b, d to discharge; c to receive; e, i, p, t, u, v, y, z, n for long-distance passengers on signal or notice; f on signal; o daily except Sunday; q (the black square) for passengers from Toledo and beyond; s Sundays only.
'''
if __name__=='__main__':
    o=tz(emit('t170w','170 Pittsburgh - Chicago',P(w,K(L)),L,False,NM)[0],'Fort Wayne','C')
    o+=tz(emit('t170x','170 Fort Wayne / Valparaiso - Chicago',P(w2,K(L)),L,False,NM)[0],'Fort Wayne','C','C')
    o+=tz(emit('t170e','170 Chicago - Pittsburgh',P(e,K(R(L))),R(L),False,NM)[0],'Van Wert','E','C')
    o+=emit('t170y','170 Mansfield / Alliance - Pittsburgh',P(e2,K(R(L))),R(L),False,NM)[0]
    o+=tz(emit('t170z','170 Chicago - Valparaiso / Fort Wayne',P(e3,K(R(L))),R(L),False,NM)[0],'Van Wert','E','C')
    open('timetables_prr/src/p331_332_table170.txt','w').write(H+'\n'.join(o))
