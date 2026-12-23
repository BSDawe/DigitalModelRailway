from t176 import mk,R,K,X,emit,P,T
OUT='timetables_prsl/src/'
H='MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;'
C4=mk(H+'SC=South Camden=3.6;SY=Ship Yard=4;WL=West Collingswood=5.5;OA=Oaklyn=6.1;AU=Audubon=6.9;OR=Orston=7.3;HH=Haddon Heights=7.9;BA=Barrington=8.7;MA=Magnolia=10.2;SO=Somerdale=11.3;ST=Stratford=12.3;LS=Laurel Springs=13;GL=Garden Lake=13.5;CL=Clementon=14.4;PV=Pine Valley=15.8;AL=Albion=17.1;PN=Penbryn=18.4;WT=Williamstown Junction=19.3;FL=Florence=20.7;CE=Cedar Brook=22.3;BR=Braddock=23.5;BL=Blue Anchor=24.3;WJ=Winslow Junction=26.9;HM=Hammonton=30;EH=Egg Harbor=41.1;AP=Absecon - Pleasantville=51.8;AC=Atlantic City=57.9')
PG=mk('WY=Woodbury=9.8;WE=West End=10.7;TF=Thoroughfare=12.6;PB=Paulsboro=15.3;GB=Gibbstown=18.1;RE=Repaupo=19.6;BP=Bridgeport=22;PR=Prospect=22.9;CS=Centre Square=24.4;JU=Jumbo=25.2;PD=Pedricktown=26;OL=Oldman=27.1;PK=Perkintown=28.1;FR=Friendship=29.4;PG=Penns Grove=30.1')
SA=mk('WY=Woodbury=9.8;PA=Parkville=12.4;MR=Mount Royal=13.7;CB=Clarksboro=14.7;MI=Mickleton=15.8;WF=Wolfert=16.9;TO=Tomlin=17.6;RR=Rulon Road=19.6;SW=Swedesboro=20.5;WD=Woodstown=27.4;SD=South Woodstown=28.1;FE=Fenwick=29.6;AJ=Alloway Junction=33.1;PE=Penton=34.7;SA=Salem=38.5')
BT=mk('GL=Glassboro=19.3;AU=Aura=21.7;MO=Monroeville=24.8;EL=Elmer=27.4;PL=Palatine=30.2;HU=Husted=32.1;FI=Finley=35.6;IR=Irving Avenue=38.7;CO=Commerce Street=39.3;BT=Bridgeton=40')
G=mk(H+'WY=Woodbury=9.8;PI=Pitman=17.3;GL=Glassboro=19.3')
W=mk(H+'WY=Woodbury=9.8;PI=Pitman=17.3;GL=Glassboro=19.3;NF=Newfield=31.5;VI=Vineland=35.6;ML=Millville=41.4;ME=Menantico=44.7;MK=Manumuskin=47.8;BE=Belleplain=54.6;WO=Woodbine=57.9;WB=Woodbine Junction=60.7;DE=Dennisville=64.1;SD=South Dennis=65.4;GO=Goshen=68.6;CH=Cape May Court House=71.6;WH=Whitesboro=74.8;WX=Wildwood Junction=75.8;WW=West Wildwood=78.6;WI=Wildwood=79.8')
if __name__=='__main__':
    X.D.update(sm='Sat,Sun',wk='Mon,Tue,Wed,Thu,Fri,Sat');X.OPT|={'MW','FS','BW'}
    o=T('s4a','4 Philadelphia - Hammonton by Clementon','''603 sat a|11.45 55 58 f02 f04 07 09 11 13 15 17 20 f22 25 27 f28 31 - f35 f37 39 f42 f45 f48 f50 f54 00
607 mf p|3.30 39 42 f46 48 52 54 56 58 00 02 05 f07 10 12 f14 16 f19 f22 f25 27 f30 33 f36 f38 41 50
609 wk p|4.05 15 18 f22 f24 27 29 31 33 36 38 42 f44 47 49 f51 55 f58 f00 f03 06 f09 f13 f16 f18 24
611 mf p|4.25 35 38 f41 43 46 48 50 52 54 56 59 01 04 06 b07 09 b12 b14 b16 b18 b21 f24 b27 b29 f33 38
613 wk p|5.00 10 13 f17 f19 22 24 26 28 30 32 36 f38 41 43 f45 48 f51 f53 f55 f57 f00 f03 f06 f08 f13 20''',C4)
    o+=T('s4b','4 Hammonton - Philadelphia by Clementon','''602 mf a|>HM 4.25 32 f35 f37 f40 f43 f46 f47 f50 f53 56 f58 00 02 f04 06 10 12 14 16 18 20 f24 f26 30 33 40
604 mf a|>HM 5.08 15 f18 f20 f23 f26 29 f31 f33 f36 39 f41 43 45 f47 50 54 56 58 00 02 04 08 f10 14 17 25
606 wk a|>HM 5.23 30 f33 f35 f38 f41 44 f46 f48 f51 54 f56 58 00 f02 05 09 11 13 15 17 19 23 f25 29 32 40
102 wk a|5.25 35 47 01 >SY 6.34 - 39 42 50
608 wk a|>WJ 6.10 f14 f16 19 f22 25 f27 f29 f32 36 f38 40 42 f44 47 51 55 57 59 01 03 07 f09 13 16 25''',R(C4))
    o+=T('s5a','5 Woodbury - Penns Grove','''827 sat p|1.18 f20 f23 29 f35 f38 f43 - f48 f50 f53 - f57 f00 05
829 mf p|4.14 f16 f19 25 f31 f34 f39 f41 f44 f46 f49 f51 f53 f56 02
831 sat p|5.23 f25 f28 34 f40 f43 f48 f51 f54 f56 f58 f00 f02 f05 10''',PG)+T('s5b','5 Penns Grove - Woodbury','828 wk a|5.25 f30 f32 f34 36 f38 f41 f43 45 f51 54 59 f04 f07 11',R(PG))
    o+=T('s7a','7 Woodbury - Salem','''851 sat p|12.10 - f16 19 f21 - - f26 29 40 f42 f46 f52 - 02
853 mf p|4.13 f17 20 22 f24 f26 f28 f30 33 44 f46 f49 f56 f59 05
855 sat p|4.58 f02 f05 08 f10 f12 f13 - 19 30 f32 f36 f41 f44 52''',SA)+T('s7b','7 Salem - Woodbury','852 wk a|6.15 f20 f24 f28 f31 34 45 f47 f49 f51 f52 54 56 f59 04',R(SA))
    o+=T('s6a','6 Glassboro - Bridgeton','''877 wk a|4.55 f00 f05 12 f19 f24 f30 f45 - 50
879 sat p|12.26 f30 35 41 f45 f49 f54 03 f05 08
881 mf p|2.38 f43 48 55 f59 f03 f08 20 f22 25
883 mf p|5.06 f10 15 21 f25 f29 f34 43 f45 48
885 sat p|5.16 f20 25 31 f35 f39 f44 f53 f55 58''',BT)+T('s6b','6 Bridgeton - Glassboro','''876 wk a|3.50 f52 f54 f01 f06 f10 15 f21 f26 30
878 wk a|6.05 f07 09 f16 f21 f25 30 35 f40 45
880 wk p|4.00 - f04 f11 f17 f21 27 f34 f39 45''',R(BT))
    o+=T('s8a','8 Philadelphia - Millville - Wildwood','301 wk a|3.30 45 a48 09 36 46 5.15 35 55 f04 f09 f22 31 - f48 f51 f56 03 f09 12 - 25',W)
    o+=T('s8b','8 Wildwood - Millville - Philadelphia','308 wk p|2.20 - f29 f32 38 f46 f51 f55 - 3.16 f24 50 f57 4.40 53 09 56 00 19 40 43 50',R(W))
    o+=T('s6c','5 - 7 Philadelphia - Woodbury - Glassboro: the connecting trains (change cars)','''c827 sat p|12.45 54 57 15
c829 mf p|3.40 48 51 10
c831 sat p|4.50 58 01 20
c879 sat a|11.35 43 46 05 20 25
c881 mf p|1.45 53 56 15 29 33
c883 mf p|4.15 23 26 42 59 04
c885 sat p|4.25 33 36 55 09 12''',G)
    o+=T('s6d','5 - 7 Glassboro - Woodbury - Philadelphia: the connecting trains (change cars)','''c876 wk a|4.39 43 56 15 18 25
c828 wk a|>WY 6.16 39 42 50
c878 wk a|6.47 51 05 19 22 30''',R(G))
    open(OUT+'p355_tables4_8.txt','w').write('''# Pennsylvania-Reading Seashore Lines, Official Guide, May 1948, page 355 (Brendan's images, 22 Dec 2026): Tables 4 (Philadelphia - Hammonton by Clementon), 5 (Penns Grove Branch), 6 (Bridgeton Branch), 7 (Salem Branch), 8 (Millville and Wildwood), April 25, 1948. EASTERN STANDARD TIME. No end date on these tables.
# "Will not run May 31": nothing about July 5; week-day service.
# The square = passengers change cars: the Bridgeton trains run Glassboro - Bridgeton, the Penns Grove and Salem trains Woodbury - Penns Grove / Salem. The trains between Philadelphia and those junctions are other trains: here with c and the number of the column (c829 also serves 853, c879 serves 851, c885 serves 855, c878 serves 852, 301 serves 877, 308 serves 880): their own numbers and stops should be on page 356.
# 602: Table 4 says daily except Sunday, Table 2 says twice daily except Saturday and Sunday: Monday to Friday used.
# 102 stops at Ship Yard; 137 and 108 (Table 2) are not in Table 4: no stops between Hammonton and Broadway. 609 ends and 608 begins at Winslow Junction.
# 301 and 308 joined with their stops in Table 3 (Dennisville, South Dennis, Goshen, Whitesboro, Wildwood Junction); miles after Woodbine by Table 8's Court House. 308 stands at Millville: 3.57 at Menantico, 4.40 at Millville, both arrival and leaving, as printed.
'''+'\n'.join(o))
