import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
from t176 import *
if __name__=='__main__':
    X.D.update(sw8='Wed,Sat',sw9='Tue,Fri',xsun='Mon,Tue,Wed,Thu,Fri,Sat')
    A=mk('CO=Columbus=0;PC=Plain City=17.7;MC=Milford Centre=28;UR=Urbana=47;SP=St. Paris=58;PQ=Piqua=73.1;CV=Covington=79.3;BF=Bradford=83.3;UC=Union City=104;RD=Ridgeville=117.5;RK=Red Key=125.1;DU=Dunkirk, Ind.=128.6;HC=Hartford City=138.3;UP=Upland=145.4;GC=Gas City=152.5;MA=Marion=157.6;CN=Converse=168.9;BH=Bunker Hill=183.9;LG=Logansport=197.7;WI=Winamac=225.2;NJ=North Judson (Bass Lake)=239.9;HB=Hebron=265.4;CP=Crown Point=276.3;EG=Englewood=307.3;CH=Chicago (Union Station)=314.3')
    o=T('t200w','200 Columbus - Logansport - Chicago','''109 d p|11.50 >UR 1.00 >PQ 55 >UC 1.50 >DU 2.35 f55 >MA 3.40 >LG 4.35/45 >EG d6.55 10
115 d a|8.45 - r26 52 - 25 - 47 >UC 10.12 30 - 50 05 f15 f24 33 f54 10 32/45 15 33 - 25 d10 25''',A,('Union City','C'))
    o+=T('t200x','200 Marion - Chicago (No. 203)','203 d a|>MA 1.40 >LG 2.30/40 >EG d4.55 10',A,('Union City','C','C'))
    o+=T('t200e','200 Chicago - Logansport - Columbus','''216 d a|9.30 45 25 - 10 28 01/20 42 f59 18 f30 f38 50 02 - 18 38 >BF 4.10 - 25 - 05 q26 - 00
110 d p|10.45 00 f39 >LG 1.05/13 >MA 2.05 >HC 40 00 >UC f3.40 >PQ 5.35 - 6.20 - - 7.30''',R(A),('Bradford','E','C'))
    B=mk('SF=Springfield=0;YS=Yellow Springs=9.2;XE=Xenia=19.2;DY=Dayton=35.2;BV=Brookville=48.3;WM=West Manchester=60.8;NP=New Paris=71.2;RI=Richmond=76.7;MA=Marion=150;LG=Logansport=184.3;EG=Englewood=293.9;CH=Chicago (Union Station)=300.9')
    o+=T('t201w','201 Springfield - Xenia - Richmond - Chicago (No. 203)','203 d p|10.20 40 11.10/10 54 t14 t29 - 11.53/05 1.40 2.30/40 >EG d4.55 10',B,('Richmond','C'))
    o+=T('t201e','201 Chicago - Richmond - Xenia - Springfield (No. 204)','204 d p|10.30 45 12.45/50 1.45 3.45/10 >WM 5.32 45 59/35 57 35 55',R(B),('New Paris','E','C'))
    save('p340_tables200_201.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 340 (Brendan's image, 22 Dec 2026): Tables 200 (Columbus - Logansport - Chicago) and 201 (Springfield - Dayton - Richmond - Chicago), April 25, 1948. EASTERN STANDARD TIME to Bradford / New Paris, CENTRAL from Union City / Richmond.
# 109 The Ohioan, 110 The Ohioan; 115-215 and 216-116 The Fort Hayes (115 / 116 Bradford - Columbus also in Table 174); The Union: 907-207, 208-908 (Table 173 and 206), 906 (174). 203 and 204 go Richmond - Marion - Logansport (by Ridgeville, on the G.R.&I. line: Claude's reading). 236 and 237: Table 206.
# 215 / 216 Cincinnati sections: Table 206: one train Logansport - Chicago with 115 / 116. At Logansport 216's Columbus section leaves 12.20, the Cincinnati and Louisville sections 12.10.
# Tables 202 (Indianapolis - Vincennes), 203 (Columbus - Madison), 204 (Lebanon, Hempstead, Middletown): freight service only: nothing. Marion's miles in 201 are approximate.
''',o)
    C=mk('CH=Chicago (Union Station)=0;EG=Englewood=7;CP=Crown Point=38;HB=Hebron=48.9;NJ=North Judson (Bass Lake)=74.4;WI=Winamac=89.1;LG=Logansport=116.6;KO=Kokomo=139.3;EL=Elwood=161;AN=Anderson=175.9;NC=New Castle, Ind.=197.4;HG=Hagerstown, Ind.=208.5;RI=Richmond=224.2;EA=Eaton=240.5;CA=Camden, Ohio=249.3;HA=Hamilton=268.1;NO=Norwood (Cincinnati)=288.8;WP=Winton Place (Cincinnati)=293.3;CI=Cincinnati (Union Terminal)=298')
    o=T('t206s','206 Chicago - Logansport - Cincinnati','''216 d a|9.30 45 25 - 10 28 12.01/10 52 20 50 22 f38 2.59/10 4.35 45 25 d55 d01 15
208 d p|1.00 15 52 - f29 - 3.15/20 54 19 46 18 - 5.50/55 >HA 7.50 d15 d24 35
236 d p|9.20 35 14 - f07 f25 11.59/15 55 25 05 40 - 3.15/30 4.54 f02 40 d10 d19 30
200 d a|>RI 4.30/40 >HA 6.40 d09 d19 30
520 xsun a|>RI 5.40/45 >HA 7.45 d15 d24 35''',C,('Eaton','E','C'))
    o+=T('t206n','206 Cincinnati - Logansport - Chicago','''215 d a|8.50 00 10 40 f08 24 9.48/58 f19 34 05 27 05 12.35/45 15 33 - 25 d10 25
207 d p|3.00 10 20 45 >RI 3.40/40 - 23 55 21 50 6.18/30 - f13 - 50 d35 50
519 xsat p|5.40 50 00 25 >RI 6.25/30
237 d p|10.00 10 20 55 r20 35 10.58/20 - 01 55 25 20 2.55/05 35 52 - 40 d30 45
201 d p|11.40 50 59 27 >RI 12.30/30''',R(C),('Richmond','C'))
    E=mk('CH=Chicago (Union Station)=0;EG=Englewood=7;CP=Crown Point=38;NJ=North Judson (Bass Lake)=74.4;WI=Winamac=89.1;LG=Logansport=116.6;CA=Camden, Ind.=131;FL=Flora, Ind.=135.3;FR=Frankfort=154.1;LE=Lebanon, Ind.=170.4;IN=Indianapolis=202;GW=Greenwood=212.6;FK=Franklin, Ind.=222.3;ED=Edinburg=232.5;CO=Columbus, Ind.=243;SE=Seymour=261;CR=Crothersville=272.5;AU=Austin=276.5;SC=Scottsburg=281.1;JE=Jeffersonville (New Albany)=309.1;LO=Louisville (10th and Broadway)=313.1')
    o+=T('t207s','207 Chicago - Indianapolis - Louisville','''308 sw8 a|8.10 23 >IN 11.45/48 >LO 1.55
306 d p|11.00 15 >FR 2.12 >IN 3.25/40 >SE 4.53 >JE 5.47 10
208 d p|1.00 15 52 f29 - 3.15/20 f39 f45 05 - 5.00/15 - - f57 12 42 - - 06 37 50
216 d a|9.30 45 25 10 28 12.01/10 37 42 10 28 2.05/15 - 42 - 21 45 - f01 09 37 45
326 d a|>IN 9.40 - 16 - 40 05 - 26 36 07 20''',E,('Zzz','C','C'))
    o+=T('t207n','207 Louisville - Indianapolis - Chicago','''315 d a|8.30 40 08 f14 - 31 50 - 16 - 10.40/50 - 47 08 f15 12.38/45 15 33 25 d10 25
319 d p|2.00 11 40 - - 02 21 f35 50 - 4.18/30 a10 29 f51 f56 6.20/30 - f13 50 d35 50
309 sw9 p|5.00 >IN 7.03/05 >EG d10.40 55
327 d p|8.00 12 43 - - 05 27 >IN 10.20
307 d p|11.30 42 >SE 12.37 00 >IN 1.50/00 >FR 3.07 >WI 4.50 - 5.55 d40 00''',R(E),('Zzz','C','C'))
    save('p341_tables206_207.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 341 (Brendan's image, 22 Dec 2026): Tables 206 (Chicago - Cincinnati) and 207 (Chicago - Indianapolis - Louisville), April 25, 1948. CENTRAL STANDARD TIME; Eaton - Cincinnati EASTERN.
# 200 / 201 The Southland, 519 / 520 The Northern Arrow: by Fort Wayne (Tables 170 and 192). 520's days here are the mornings of its arrival (June 24 - September 8 on this page). 207 / 208 The Union, 306 / 307 The Kentuckian, 308 / 309 The South Wind, 327 The St. Louisan.
# The South Wind in the target week: from Chicago July 7 and 10; from Louisville July 6 and 9 (Table 11).
# 216-316 and 208-320, 315-215 and 319-207: through trains to and from Louisville, one train with the Cincinnati section Chicago - Logansport.
# Tables 208 (Logansport - South Bend) and the Shelbyville one: freight service only: nothing. Jeffersonville - New Albany: bus.
''',o)
