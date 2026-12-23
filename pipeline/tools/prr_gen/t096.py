from t176 import mk,R,K,X,emit,P,T,save
L=mk("NO=Norristown (Bridgeport)=17.6;HA=Haws Avenue (Norristown)=18.2;PI=Port Indian=20.1;BE=Betzwood=21.8;PR=Protectory=23.2;OA=Oaks=24.8;PV=Port Providence=26.6;MC=Mont Clare=27.4;PH=Phoenixville=28.1;SC=Spring City=32.2;PE=Pennhurst=33.1;PF=Parker Ford=35.1;FL=Frick's Lock=36.8;PO=Pottstown=40.2;DO=Douglassville=44.4;MO=Monocacy=46.7;BI=Birdsboro=49;RE=Reading (Front and Penn Streets)=58.4")
if __name__=='__main__':
    o=T('t096w','96 Norristown - Reading','''695 mf a|11.45 f48 f52 f55 f59 f03 f07 f09 12 19 f21 f25 f29 35 f42 f46 51 1.07
685 sun p|12.02 04 f08 f11 f15 f19 - f25 28 35 f37 f41 f45 51 f58 f02 07 23
697 sat p|12.19 f22 f26 f29 f33 f37 f41 f43 46 53 f55 f59 f03 09 f16 f20 25 41''',L)
    o+=T('t096e','96 Reading - Norristown','''696 xs p|2.42 55 f59 f03 10 f16 f19 - 26 34 f36 f38 f41 f45 - f52 f56 58
686 sun p|2.45 58 f02 f06 13 f19 f22 f26 29 37 f39 f41 f44 f48 - f55 59 01''',R(L))
    save('p357_360_table96.txt','''# Reading Railway System / Pennsylvania Railroad consolidated time-tables, Official Guide, May 1948, pages 357 - 360 (Brendan's images, 22 Dec 2026), April 25, 1948: the Pennsylvania's own trains Norristown - Reading (its Table 96). EASTERN STANDARD TIME.
# The Reading's trains and the buses on these pages wait for the Reading's tables (page 361 on). Norristown, DeKalb Street is the Norristown (Bridgeport) of Table 95: 695 leaves two minutes after 663 comes in, 697 two after 689; 696 arrives as 680 leaves in 3 minutes; 685 and 686 (Sundays) run through to and from Broad Street Station.
# n daily, except Saturday and Sunday; k Saturday; no sign about holidays on these trains (the triangle, will not run holidays, is not printed): Monday July 5 has the week-day trains.
''',o)
