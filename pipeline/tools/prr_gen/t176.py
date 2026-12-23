import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
from t170 import tz,R,K
def mk(s):
    out=[]
    for x in s.split(';'):
        k,n,d=x.split('=');out.append((k.strip(),n,float(d)))
    return out
def T(key,title,txt,L,z=None):
    o=emit(key,title,P(txt.strip(),K(L)),L,False,{})[0]
    return tz(o,*z) if z else o
def save(f,h,o): open('timetables_prr/src/'+f,'w').write(h+'\n'.join(o))
if __name__=='__main__':
    A=mk('PI=Pittsburgh (Penna. Station)=0;FS=Federal Street (Pittsburgh)=1;WR=Woods Run=3.4;BE=Bellevue=5.1;WB=West Bellevue=5.5;AV=Avalon=6;BA=Ben Avon=6.5;EM=Emsworth=7;CL=Clifton=7.7;DI=Dixmont=8.4;GF=Glenfield=9.4;HA=Haysville=11;GO=Glen Osborne=11.9;SW=Sewickley=12.5;ED=Edgeworth=13.4;SH=Shields=14.1;LE=Leetsdale=14.9;AM=Ambridge=16.5;EC=Economy=18;BD=Baden=20.6;FR=Freedom=23.9;RO=Rochester=25.8;NB=New Brighton=29;BF=Beaver Falls=30.3;MO=Morado=32.8')
    w='''421 ts a|5.10 14 19 22 - 25 - 28 - 31 33 - - 39 - - 45 50 f55 59 10 25 f30 38
447 sat a|11.30 34 - 41 f42 44 46 48 50 - 52 f54 56 58 00 f02 04 08 f12 16 21 25 30 35
423 ts p|12.10 14 19 22 b24 26 b27 29 b30 - - - b36 41 b43 b45 48 53 - 58 05 15 20 28
425 ts p|2.45 49 54 57 59 01 03 05 07 - 10 13 15 17 19 21 24 27 f30 34 42 46 51 57 f00
427 tf p|4.10 14 - - - - - 24 - - - - 30 33 35 37 40 43 - 49 54 58 02 06
429 ts p|4.20 24 29 33 35 37 39 41 43 - 46 49 - 52 - - 58 01 - 07 13 17 21 25
431 ts p|5.00 04 - 11 - 13 15 17 19 - 22 24 26 28 30 f32 34 36 - 41 47 50 55 59'''
    e='''420 ts a|>BF 5.20 23 28 32 38 42 46 49 - 53 55 57 59 02 f04 06 08 10 12 14 16 19 - 30
422 ts a|>BF 5.48 51 56 00 09 14 17 21 f24 27 30 32 34 37 - 41 44 47 49 51 53 57 - 08
424 ts a|>BF 6.24 27 31 34 - - 43 - - - 49 - - - - 57 59 - - - - - - 14
426 tf a|>BF 6.30 33 38 - 47 51 54 57 59 01 03 05 - 08 - 11 13 15 17 19 21 - - 35
428 ts a|>BF 7.35 38 43 46 51 - 57 00 02 04 06 - - 11 - - 15 - 18 - - - - 33
430 ts p|>BF 2.58 01 07 10 18 22 25 28 - - 32 - - 36 - 39 - 41 43 - 46 49 - 00'''
    W=mk("PI=Pittsburgh (Penna. Station)=0;FA=Fourth Avenue (Pittsburgh)=.6;SM=Smithfield Street (Pittsburgh)=1.3;CO=Corliss=4.5;IN=Ingram=5.4;CR=Crafton=6;ID=Idlewood=6.8;RS=Rosslyn=7.8;CG=Carnegie=8.5;WV=Woodville=10.2;BH=Bower Hill=11.1;KI=Kirwan=11.7;BR=Bridgeville=12.4;MV=Mayview=14.8;BY=Boyce=16;HL=Hills=17;MZ=Morganza=20.9;RF=Richfol=21.5;CN=Canonsburg=22.6;HO=Houston=23.8;ML=Meadow Lands=26.4;AR=Arden=28.3;TY=Tylerdale=30.2;CH=Washington, Pa. (Chestnut Street)=31.2;MA=Washington, Pa. (Main Street)=31.9")
    o=T('t176w','176 Pittsburgh - Beaver Falls',w,A)+T('t176e','176 Beaver Falls - Pittsburgh',e,R(A))
    o+=T('t177w','177 Pittsburgh - Washington, Pa.','''765 ts p|4.52 55 57 05 08 11 13 16 20 f25 27 f29 33 40 f43 46 f53 55 01 04 f10 f13 17 22 25
763 tf p|4.25 28 - - - 38 - - 45 - - - 51 - - - - - 09 12 - - 23 26 30
761 sat p|12.01 04 06 13 16 20 22 25 30 35 37 - 42 47 f49 52 f57 f59 03 06 f11 - 17 20 25''',W)
    o+=T('t177e','177 Washington, Pa. - Pittsburgh','''760 ts a|5.45 48 50 - 58 04 10 f12 15 22 24 28 35 37 39 f41 50 - - 56 59 - 09 - 15
762 ts a|6.38 41 - - - 52 55 - - - - - 11 - - - 18 - - - - - - - 38''',R(W))
    save('p335_tables176_177.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 335 (Brendan's image, 22 Dec 2026): Table 176 (Pittsburgh - Beaver Falls - Enon; printed "Additional trains, see Tables 170, 178, 179 and 181") and Table 177 (Pittsburgh - Washington, Pa.), April 25, 1948. EASTERN STANDARD TIME.
# Only the locals: 319, 323, 329, 45, 363, 53, 113, 105, 405 and 318, 322, 328, 362, 404, 106, 144, 44, 22, 70 stand in their own tables (404: here Leetsdale 7.20, Glenfield 7.33, Emsworth 7.36 on holidays (v: May 31, July 5, Sept. 6 only: 404 stops there on Monday July 5), Shields 7.22, Edgeworth 7.24, Glen Osborne 7.29; 405: Avalon 4.48, Emsworth 4.51, Glen Osborne 4.59, Edgeworth 5.05, Leetsdale 5.09, Economy 5.16, Baden 5.20, Freedom 5.27).
# The triangle = will not run July 5; the black square = daily except Saturday and Sunday. 761 has no triangle (Saturday only). The sharp sign at Federal Street = regular stop to discharge (no time printed).
''',o)
    # ---- 178 - 180
    C=mk("AL=Alliance=82.7;AT=Atwater=90.9;RT=Rootstown=97.1;RV=Ravenna=100.8;BL=Brady's Lake=104.1;EA=Earlville=106.3;HU=Hudson=112.7;HS=Highland Springs=114.5;MC=Macedonia=118.8;BD=Bedford=124.3;HV=Harvard Avenue (Cleveland)=130.6;WD=Woodland Avenue (Cleveland)=133.5;EU=Euclid Avenue (Cleveland)=134.9;CV=Cleveland (Penna. Station)=138.1")
    o=T('t178n','178 Alliance - Ravenna - Cleveland','''39 d a|6.02 >RV f24 >HU 38 >HV 7.00 >EU 10 20
363 d p|6.17 >RV 37 >HU 52 >HV 7.11 >EU 20 30
353 ts a|5.10 25 37 47 f51 f54 05 f07 13 21 30 35 40 50''',C)
    o+=T('t178s','178 Cleveland - Ravenna - Alliance','''362 d a|7.00 08 - 15 >HU 41 >RV 56 >AL 8.17
352 sat p|12.15 22 25 32 42 51 f56 03 f12 b16 23 28 35 50
354 tf p|4.25 32 35 42 54 03 f08 15 f23 b26 32 38 47 00
38 d p|7.05 15 >HU 43 >AL 8.16''',R(C))
    Y=mk('PI=Pittsburgh (Penna. Station)=0;FS=Federal Street (Pittsburgh)=1;SW=Sewickley=12.5;AM=Ambridge=16.5;RO=Rochester=25.8;NB=New Brighton=29;BF=Beaver Falls=30.3;NJ=New Castle Junction=47.6;LW=Lowellville=57.1;YO=Youngstown=65.2;NI=Niles=74.7;NF=Newton Falls=85.9;RV=Ravenna=100.8;HU=Hudson=112.7;MC=Macedonia=118.8;BD=Bedford=124.3;HV=Harvard Avenue (Cleveland)=130.6;EU=Euclid Avenue (Cleveland)=134.9;CV=Cleveland (Penna. Station)=138.1')
    o+=T('t179n','179 Pittsburgh - Youngstown - Cleveland','''329 d p|7.45 49 04 - 19 - 26 58 - 25 45 - 17 33 - - 53 03 15
323 d p|2.00 04 18 - 33 - 39 06 - 33 51 07 23 38 - f48 57 06 15
319 d a|7.40 44 00 07 19 - 27 59 - 29 48 04 20 36 - - 56 05 15''',Y)
    o+=T('t179s','179 Cleveland - Youngstown - Pittsburgh','''318 d a|9.15 23 30 - - 54 09 25 43 03 - 29 56 00 06 - 21 d36 40
322 d p|1.10 18 25 - - 49 04 20 38 58 - 25 52 - 00 f11 18 d35 40
328 d p|4.00 08 15 - s31 43 58 - 31 50 - 16 44 - 53 - 09 - 35''',R(Y))
    B=[y for y in Y if y[2]<101 and y[0]!='HU']+mk('CU=Cuyahoga Falls=120.5;AK=Akron=125.5')
    o+=T('t179a','179 Pittsburgh - Youngstown - Akron (The Akronite)','9 d a|5.05 >NJ 6.09 >YO 40 01 >RV f7.35 b06 20',B)+T('t179b','179 Akron - Youngstown - Pittsburgh (The Akronite)','10 d p|7.35 a45 12 >NI 8.44 03 >NJ 9.30 >RO 10.01 >PI 35',R(B))
    D=[y for y in Y if y[2]<75]+mk('AL=Alliance=102.1')
    o+=T('t179x','179 Pittsburgh - Youngstown - Alliance (No. 45)','45 d p|6.00 04 20 29 43 - 54 26 - 00 18 9.01',D)+T('t179y','179 Alliance - Youngstown - Pittsburgh (No. 34)','34 d a|8.30 9.16 45 03 19 >RO 55 09 18 d34 40',R(D))
    S=mk('PI=Pittsburgh (Penna. Station)=0;FS=Federal Street (Pittsburgh)=1;AV=Avalon=6;EM=Emsworth=7;GF=Glenfield=9.4;GO=Glen Osborne=11.9;SW=Sewickley=12.5;ED=Edgeworth=13.4;SH=Shields=14.1;LE=Leetsdale=14.9;AM=Ambridge=16.5;EC=Economy=18;BD=Baden=20.6;FR=Freedom=23.9;RO=Rochester=25.8;NB=New Brighton=29;BF=Beaver Falls=30.3;HJ=Homewood Junction=34.8;KO=Koppel=36.3;CH=New Castle (Cherry Street)=47.5;NC=New Castle=49.7;PU=Pulaski=60;WM=West Middlesex=64.6;FA=Farrell=68.5;SN=Sharon=69.8')
    o+=T('t180w','180 Pittsburgh - New Castle - Sharon','405 xs p|4.35 39 48 51 - 59 03 05 - 09 12 16 20 27 32 36 41 f53 55 13 25 f39 f45 56 00',S)+T('t180e','180 Sharon - New Castle - Pittsburgh','404 xs a|5.40 44 f52 f59 17 22 40 f46 54 57 03 07 - - 18 v20 22 24 27 29 v33 v36 - d45 50',R(S))
    save('p336_tables178_180.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 336 (Brendan's image, 22 Dec 2026): Tables 178 (Pittsburgh - Cleveland via Salem), 179 (via Youngstown) and 180 (Pittsburgh - New Castle - Sharon), April 25, 1948. EASTERN STANDARD TIME.
# Pittsburgh - Alliance of 39, 363, 362, 38 is in Table 170 (one train; 362 leaves Alliance 8.21, 363 6.17). Hudson - Akron: Table 182. 45 and 34: Pittsburgh - Youngstown - Alliance, then Table 170.
# New Castle Junction - New Castle connections (the black square): buses (Table 184a, page 337). Table 180a (Sharon - Erie): freight service only: nothing.
# Days: 353, 354 will not run July 5; 354 daily except Saturday and Sunday; 352 Saturday only. 328 at Macedonia Saturdays only (s). v (404) stops July 5 only. 404 and 405 with the stops of Table 176.
''',o)
    # ---- 337
    H=mk('MA=Mansfield=175.3;TI=Tiro=192.6;NW=New Washington=198.7;CA=Carrothers=202.4;BL=Bloomville=208.6;TF=Tiffin=218.6;MG=Maple Grove=226.1;BE=Bettsville=228;BU=Burgoon=229.8;HE=Helena=235.3;GI=Gibsonburg=238.7;WO=Woodville=243.8;TO=Toledo (Summit Street Station)=261.1;MO=Monroe=281.6;DE=Detroit (Fort Street Station)=317.3')
    o=T('t181n','181 Mansfield - Toledo - Detroit','''69 d a|4.56 >TF 5.45 >TO 6.35 n03 55
105 d a|2.18 >TF 3.31 >TO 4.55 f29 6.40
453 d p|12.45 >NW 17 >TF 42 >BE f55 >GI 07 >TO 48 f16 10''',H)+T('t181s','181 Detroit - Toledo - Mansfield','''452 d a|11.40 n34 10 >GI 41 f45 >BE 56 >TF 16 30 - 46 f55 42
68 d p|5.45 n30 02 >TF 51 >MA 48
106 d p|11.00 a56 35 >TF 1.35 >MA 2.35''',R(H))
    J=mk('HU=Hudson=25.4;CU=Cuyahoga Falls=33.2;AK=Akron=38.2')
    o+=T('t182s','182 Hudson - Akron','''3530 ts a|6.15 29 37
3620 d a|7.46 58 06
3190 d a|10.50 04 15
3220 d p|2.00 15 25
3280 d p|4.50 02 10
3630 d p|7.00 12 22
3290 d p|10.40 52 00''',J)+T('t182n','182 Akron - Hudson','''3531 ts a|5.30 39 52
3621 d a|7.10 19 30
3181 d a|9.25 34 47
3221 d p|1.20 29 42
3231 d p|4.00 09 20
3631 d p|6.20 29 42
3291 d p|9.45 53 08''',R(J))
    Q=mk('CV=Cleveland (Penna. Station)=0;EU=Euclid Avenue (Cleveland)=3.2;WD=Woodland Avenue (Cleveland)=4.6;HV=Harvard Avenue (Cleveland)=6.9;BD=Bedford=13.8;MC=Macedonia=19.3;HU=Hudson=25.4;CU=Cuyahoga Falls=33.2;AK=Akron=38.2;BB=Barberton=45.6;CL=Clinton=51.8;WK=Warwick=52.6;MR=Marshalville=57.6;OR=Orrville=62.4;AC=Apple Creek=70.3;FR=Fredericksburg=76.2;HO=Holmesville=80.5;MI=Millersburg=86.1;KI=Killbuck=92;GL=Glenmont=98.1;BH=Brink Haven=106.3;DA=Danville=110.5;HW=Howard=115.2;GA=Gambier=119.6;MV=Mt. Vernon=125.3;BA=Bangs=130;ML=Mount Liberty=134.2;CE=Centerburg=138.7;CD=Condit=144.5;SU=Sunbury=148.6;GN=Galena=150.4;WE=Westerville=157.4;CO=Columbus=169.7')
    o+=T('t184s','184 Cleveland - Akron - Columbus','624 d p|8.45 53 - - - f15 25 f37 48/00 17 f25 f28 f38 47/12 f25 f35 f41 53 f03 - f34 f42 f49 f57 11 f19 f25 f30 f39 f44 f48 f01 30',Q)+T('t184n','184 Columbus - Akron - Cleveland','625 d a|3.05 >MV 4.20 >GL f5.08 >MI 28 >OR 6.00/15 >BB 43 55/15 27 42 >HV 8.08 >EU 19 30',R(Q))
    save('p337_tables181_184.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 337 (Brendan's image, 22 Dec 2026): Tables 181 (Pittsburgh - Toledo - Detroit, from Mansfield), 182 (Hudson - Akron), 184 (Cleveland - Akron - Columbus), April 25, 1948. EASTERN STANDARD TIME.
# Pittsburgh - Mansfield of 69, 105, 53 and 68, 106, 52 is in Table 170; 105 arrives Mansfield 2.15; 452 waits there for 52 (leaves 3.42). Names: 69 / 68 The Red Arrow, 105 Detroit Express, 106 Pittsburgh Express, 453 / 452 with The Fort Pitt.
# The four-figure trains connect at Hudson with the train of the first three figures. 3530, 3531: not July 5 (the black square).
# Table 183 (Pittsburgh - Columbus - Cincinnati via Youngstown, 45-624, 625-34): trains of Tables 170, 179 and 184, changing at Orrville. Table 184a (New Castle Junction - New Castle): bus: nothing.
# Beyond Toledo: the Pere Marquette / C.&O. or the P.R.R.'s own line to Detroit: see the trace.
''',o)
    # ---- 338
    M=mk("CO=Columbus=0;LO=London=25.1;SC=South Charleston=36;XE=Xenia=54.7;MR=Morrow=83.2;KM=King's Mills=90.2;LV=Loveland=96.7;MI=Miamiville=102.2;MF=Milford=105.6;TP=Terrace Park=106.4;NO=Norwood (Cincinnati)=115.7;WP=Winton Place (Cincinnati)=120.2;CI=Cincinnati (Union Terminal)=124.9")
    o=T('t185s','185 Columbus - Cincinnati','''213 xsat p|6.40 f09 f21 43 17 >NO d9.04 d13 25
267 d p|2.15 55 10 35 10 - 35 - b55 - d10 d19 30
41 d a|5.45 >XE g6.48 >KM t7.30 >TP t53 d10 d19 30
227 d a|4.00 >XE 5.15 55 - 18 x31 x45 - d02 d14 25''',M)+T('t185n','185 Cincinnati - Columbus','''206 xs a|9.20 30 40 - 56 - 10 21 34 10 b33 b47 15
222 d p|1.00 10 20 - - e40 >XE 2.43 - f17 47
40 d p|5.15 25 35 >XE 6.51 >CO 7.50
202 d p|11.20 30 40 >XE 1.10 >CO 2.10''',R(M))
    X.D.update(xsun='Mon,Wed,Thu,Fri,Sat,Sun'.replace('Mon,Wed','Mon,Tue,Wed').replace(',Sun',''),tth='Tue,Thu,Sat',tus='Tue,Thu,Sun')
    X.OPT|={'B2'}
    G=mk("PI=Pittsburgh (Penna. Station)=0;FA=Fourth Avenue (Pittsburgh)=.5;SM=Smithfield Street (Pittsburgh)=1.3;CO=Corliss=4.5;IN=Ingram=5.4;CR=Crafton=6;ID=Idlewood=6.8;RS=Rosslyn=7.8;CG=Carnegie=8.5;WM=Walker's Mill=11;RE=Rennerdale=11.8;GR=Gregg=13.5;OA=Oakdale=14.8;NB=Noblestown=15.6;ST=Sturgeon=16.8;MD=McDonald=18.3;PR=Primrose=19.8;MW=Midway=21.5;BG=Bulger=23.7;RA=Raccoon=25.5;BT=Burgettstown=27.5;B2=Burgettstown (Center Avenue)=28;BE=Bertha=29.9;HA=Hanlin=32.1;CL=Collier=35.6;WJ=Weirton Junction=41.2;ES=East Steubenville=43.5;FO=Follansbee=45.9;WB=Wellsburg=49.5;WW=Warwood=62;WH=Wheeling=65.8")
    X.OPT|={'BT'}
    o+=T('t186w','186 Pittsburgh - Burgettstown - Wheeling','''719 ts p|5.25 28 31 37 40 42 44 47 51 f56 58 f01 04 06 09 13 f16 20 24 28 - 35
717 ts p|4.30 33 36 44 47 h49 51 54 57 03 05 08 12 14 17 22 25 30 34 37 - 43
715 tf p|4.10 14 16 24 27 30 32 35 39 b45 48 b52 56 59 03 08 11 17 22 25 - 32
713 ts p|2.30 33 36 42 45 47 49 52 55 01 04 08 13 16 20 27 30 35 39 42 - 48
711 sat p|12.15 18 21 27 30 32 34 37 40 45 f47 f50 53 55 58 02 f04 08 12 16 - 22
701 d a|5.20 >CG 50 >OA 6.04 x06 x09 15 - 21 - f26 38 - 43 47 54 07 12 18 29 b50 00''',G)
    o+=T('t186e','186 Wheeling - Burgettstown - Pittsburgh','''710 ts a|>B2 4.15 - f21 f25 30 f33 36 39 f42 45 f48 - f54 59 01 03 06 08 11 18 - 25
712 ts a|>B2 5.18 - 24 28 33 36 39 42 44 47 50 53 55 02 04 07 10 13 16 23 - 30
714 ts a|>B2 6.10 - 16 20 25 28 31 34 37 40 43 46 48 55 57 00 - - 07 13 - 20
740 ts a|>CG 7.04 05 08 11 13 16 23 - 30
716 ts a|>B2 6.35 - 41 45 50 f53 56 59 03 07 c10 13 15 23 25 28 31 34 37 43 - 50
702 d p|9.00 - 26 - 37 - x49 >BT 10.05 - f13 f16 >MD 22 >OA 28 >PI 11.00''',R(G))
    save('p338_tables185_186.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 338 (Brendan's image, 22 Dec 2026): Tables 185 (Columbus - Cincinnati) and 186 (Pittsburgh - Burgettstown - Wheeling), April 25, 1948. EASTERN STANDARD TIME.
# 213 leaves Columbus 6.40 p.m. here and in Table 7, 6.49 in Table 173: 6.40 taken. Pittsburgh - Columbus of 267, 41, 227 and 222, 40, 202, 206-6: Table 173. 203 / 204 and 907 / 908 meet the Cincinnati trains at Xenia.
# The black square = no checked baggage; the trident = will not run July 5. 717 at Crafton Saturdays only (h); 715 daily except Saturday and Sunday. d at Fourth Avenue inward: to discharge, no time printed. The miles of Center Avenue are Claude's.
# g, t, x, b, c, d, e: stops for some passengers or days; x regular, not Sundays; e Saturdays only.
''',o)
    # ---- 339
    N=mk('RI=Richmond=73.8;FC=Fountain City=82.7;LY=Lynn=89.1;WI=Winchester=98.3;RD=Ridgeville=106.8;PO=Portland=117;BR=Briant=124.1;GE=Geneva=128;BE=Berne=132.6;MN=Monroe=138.6;DE=Decatur=144.5;HO=Hoagland=153.4;FW=Fort Wayne=165.8;KE=Kendallville=194;RC=Rome City=201.1;LG=La Grange=212.2;HW=Howe=217.5;ST=Sturgis=222.9;VI=Vicksburg=246.8;KA=Kalamazoo=259.2;WY=Wayland=286.8;GR=Grand Rapids=307.8;RK=Rockford=321.7;CS=Cedar Springs=329;HC=Howard City=341.7;ML=Morley=348.1;BI=Big Rapids=363.7;RE=Reed City=376.5;LR=Le Roy=389;TU=Tustin=393.6;CA=Cadillac=405.5;MT=Manton=417.8;FL=Fife Lake=431.5;SB=South Boardman=437.2;KK=Kalkaska=445.3;MC=Mancelona=458.7;AL=Alba=465.2;EL=Elmira, Mich.=473.9;BF=Boyne Falls=482.8;WL=Walloon Lake=490;PE=Petoskey=498.5;AN=Alanson=508.7;PL=Pellston=516.4;LV=Levering=522.4;CP=Carp Lake=526.5;MK=Mackinaw City=533.5')
    o=T('t192n','192 Richmond - Fort Wayne - Grand Rapids - Mackinaw City','''519 xsat p|6.30 >WI f7.04 >PO f25 >DE f52 >FW 8.25/35 >KA f11.44 >GR 12.59 >RE f3.10 >CA 4.00 >KK f5.30 f55 >WL 6.47 30 f50 f06 - f28 45''',N,('Sturgis','E','C'))
    o+=T('t192p','192 Richmond - Fort Wayne - Grand Rapids','537 d a|12.30 >FW 2.53/30 22 s37 55 05 6.15 51 25 15 50',N[:22],('Sturgis','E','C'))
    o+=T('t192q','192 Grand Rapids - Mackinaw City','509 xs a|9.10 46 01 21 31 58 23 52 01 40 19 42 52 10 35 45 59 17 29 08 30 - 52 - 20',N[21:])
    r=R(N);i=K(r).index('GR')
    o+=T('t192s','192 Mackinaw City - Grand Rapids - Fort Wayne - Richmond','520 xsat p|5.40 f52 - f09 f21 7.05 27 >MC f8.22 f47 - f08 >CA 10.10 >RE f58 >GR 12.59 >KA f2.19 >FW 3.35/40 >DE t4.15 >PO t45 >WI t5.07 >RI 40',r,('Howe','C'))
    o+=T('t192r','192 Mackinaw City - Grand Rapids','510 xs a|8.45 - 09 17 32 55 19 31 54 08 20 50 02 12 34 30 50 58 20 50 18 32 57 13 50',r[:i+1])
    o+=T('t192t','192 Grand Rapids - Fort Wayne - Richmond','506 d p|10.00 >KA 11.44 05 39 >LG 11.58 >KE 12.33 23/27 >RI 4.30',r[i:],('Howe','C'))
    V=mk('PE=Petoskey=498.5;BV=Bay View=499.5;WQ=Wequetonsing=505.2;HS=Harbor Springs=506.4')
    o+=T('t192h','192 Petoskey - Harbor Springs (with 519)','519h xsun a|7.35 f37 f00 05',V)+T('t192i','192 Harbor Springs - Petoskey (with 520)','520h xsat p|6.05 f10 f33 35',R(V))
    U=mk('CA=Cadillac=405.5;TC=Traverse City=452')
    o+=T('t192v','192 Cadillac - Traverse City (with 519)','519t tth a|4.00 6.30',U)+T('t192w','192 Traverse City - Cadillac (with 520)','520t tus p|7.40 10.10',R(U))
    Z=mk('TH=Terre Haute=0;WT=West Terre Haute=2.4;FA=Farrington=7.9;FE=Ferrell=10.8;NE=Nevins=14.8;PA=Paris, Ill.=20.3;MA=Mays=26;RE=Redmon=30;BO=Borton=34.1;IS=Isabel=34.8;OA=Oakland=38.6;HI=Hindsboro=45;KE=Kemp=48.1;FI=Filson=50.5;AR=Arcola=54.6;CH=Chesterville=59.1;AT=Arthur=63.6;FB=Fairbanks=66.6;WB=Williamsburg=69;LO=Lovington=72.1;UL=Ullrich=75.2;LC=Lake City=77.5;PH=Prairie Hall=81;HC=Hervey City=84.7;MZ=Mt. Zion=86.3;DE=Decatur, Ill.=94.4')
    o+=T('t193w','193 Terre Haute - Decatur (mixed)','M909 ts a|5.50 56 f05 f11 f19 37 f51 01 f11 f14 27 47 f55 f01 14 f25 41 f49 f55 08 f15 f21 f28 40 44 00',Z,('Terre','C','C'))
    o+=T('t193e','193 Decatur - Terre Haute (mixed)','M910 ts p|6.15 f30 f35 f42 f49 f54 03 f09 f14 24 f34 45 f54 f03 10 24 f33 f36 45 f53 11 f25 f36 f45 - 00',R(Z),('Decatur','C','C'))
    I=mk('GR=Grand Rapids=0;CO=Conklin=17.2;RA=Ravenna, Mich.=22.4;SU=Sullivan=27.2;MU=Muskegon=39.7')
    o+=T('t194w','194 Grand Rapids - Muskegon','521 xs a|9.00 35 44 f52 15\n523 ts p|12.55 f30 f39 - 10\n515 xs p|8.10 f41 f53 - 20',I)+T('t194e','194 Muskegon - Grand Rapids','516 xs a|6.20 - f44 f54 30\n522 ts a|10.50 - - f24 59\n524 xs p|3.45 f03 13 23 00',R(I))
    save('p339_tables192_194.txt','''# Pennsylvania Railroad, Official Guide, May 1948, page 339 (Brendan's image, 22 Dec 2026): Tables 192 (Cincinnati - Mackinaw City, from Richmond; Cincinnati - Richmond: Table 206), 193 (Terre Haute - Decatur) and 194 (Grand Rapids - Muskegon), April 25, 1948. CENTRAL STANDARD TIME to Howe, EASTERN from Sturgis (192); CENTRAL (193); EASTERN (194).
# 519 / 520, The Northern Arrow: runs June 22 / 23 to September 6 / 7, daily except Saturday (the days named are those of leaving Cincinnati and Mackinaw City). Its sections (numbers with h, t: Claude's): Petoskey - Harbor Springs; Cadillac - Traverse City, northward Tuesday, Thursday and Saturday mornings from June 24, southward Tuesday, Thursday and Sunday evenings: the train leaves the main line south of Fife Lake. 519t's leaving Cadillac and 520t's arriving are 519's and 520's times.
# Steamers Mackinaw City - Mackinac Island: arrive the Island 9.40 a.m.; leave 4.45 p.m. (‡): the Arnold line, on the map (compare).
# Fort Wayne - Chicago through cars: 519 leaves Chicago 6.00 p.m., 520 arrives 6.40 a.m.; 537 from Chicago 11.45 p.m.: with trains of Table 170 or their own? 519's Fort Wayne section Chicago 6.00, Englewood 6.15, Fort Wayne 8.21 is No. 2 (Pennsylvania Limited); 520's Fort Wayne 3.57, Englewood d6.23, Chicago 6.40 is No. 5; 506's Fort Wayne 2.12, Plymouth 3.14, Gary 4.20, Englewood 4.45, Chicago 5.00 is No. 45.
# 909, 910: "Mixed train, subject to delay"; not July 5. 523, 522 not July 5. Table 197 (Missaukee Branch) freight service only; Table 198 (Muskegon - Milwaukee car ferry) "Daily Freight Service only": nothing.
# s stops Sundays only (Rome City); t for passengers to or from north of Grand Rapids.
''',o)
