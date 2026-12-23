from t176 import mk,R,K,X,emit,P,T
OUT='timetables_prsl/src/'
M=mk("MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;SC=South Camden=3.6;YS=Yorkship=4.1;GC=Gloucester=5.4;SG=South Gloucester=5.9;BR=Brooklawn=6.6;WV=Westville=7.2;SW=South Westville=7.7;NW=North Woodbury=8.9;WY=Woodbury=9.8;WH=Woodbury Heights=11.2;WN=Wenonah=12.9;SE=Sewell=14.7;PI=Pitman=17.3;GL=Glassboro=19.3;SO=South Glassboro=20;CL=Clayton=22.9;FR=Franklinville=25.6;IO=Iona=26.8;MA=Malaga=29.2;NF=Newfield=31.5;NV=North Vineland=32.8;VI=Vineland=35.6;SV=South Vineland=38.4;ML=Millville=41.4")
A=mk("NF=Newfield=31.5;FG=Forest Grove=34.4;MI=Minotola=36;BU=Buena=37.2;RI=Richland=40.6;MZ=Mizpah=42.4;MY=May's Landing=48.7;RE=Reega=52.3;MK=McKee City=55;CA=Cardiff=56.8;MC=Mount Calvary=58.9;PL=Pleasantville=60.4;AC=Atlantic City=65.5")
if __name__=='__main__':
    X.D.update(sm='Sat,Sun',wk='Mon,Tue,Wed,Thu,Fri,Sat');X.OPT|={'MW','FS','BW'}
    o=T('s9a','9 Philadelphia - Millville','''301 wk a|3.30 45 a48 - - 56 - - 01 - - 09 22 26 30 36 46 f48 53 59 f02 f06 15 f18 35 f40 55
753 wk a|6.05 15 18 22 f25 28 f29 f31 34 f36 f38 46 f49 52 56 01 07 f09 14 19 f22 f25 30 f33 45 f50 55
755 d a|7.05 13 16 20 23 26 28 31 33 35 38 41 44 48 52 57 00 02 06 10 f13 f17 23 f27 34 39 44
759 wk a|11.10 18 21 f25 f27 30 f31 f33 34 f35 f37 42 f45 48 f51 56 03 f04 09 14 f16 f19 24 f27 34 f39 45
701 sat a|11.35 43 46 - - 54 - 56 58 59 02 05 08 11 15 20 25
705 sat p|12.10 19 22 f26 f28 31 f33 f36 38 f40 f43 46 f49 f53 f56 00 04 f07 12
763 sat p|12.45 54 57 - f02 f05 f06 f08 f09 f10 f12 15 f18 21 f24 29 33 f34 39 f47 f49 f52 59 f02 09 f15 20
765 mf p|1.45 53 56 f00 f02 f05 f06 f08 f09 f10 f12 15 f18 21 f24 29 33 f34 39 f43 f45 f48 53 f56 04 f09 15
707 sat p|1.45 53 56 f00 f02 f05 f06 f08 f09 f10 f12 15 f18 21 f24 29 33
769 d p|3.05 13 16 f20 22 f25 f26 f28 f29 f32 f34 37 f40 44 f47 52 57 f59 04 09 f11 f15 20 f23 30 f35 40
709 mf p|3.40 48 51 f54 56 59 f00 f02 03 04 07 10 13 17 21 26 30
771 sat p|3.55 03 06 f10 12 f15 f16 f18 19 f20 22 25 f29 32 f36 41 46 f48 53 58 f01 f04 10 f13 20 f25 30
773 mf p|4.05 13 16 - 21 f24 26 27 28 - 31 36 39 44 48 53 58 f00 05 10 f13 f17 23 f27 34 f39 45
711 mf p|4.15 23 26 >SW 36 39 42 45 50 54 59 04
715 sat p|4.25 33 36 f39 f41 44 f45 f47 48 f49 52 55 58 01 04 09 12
713 mf p|4.25 33 36 f39 f41 44 f46 f49 51 f53 56 59 02 06 09 13 17 f20 25
775 wk p|4.50 58 01 f05 f07 10 f11 f13 14 f15 17 20 f23 26 f29 34 38 f40 45 f50 f52 f56 01 f03 10 f15 20
779 wk p|6.00 08 11 f15 f17 20 f21 f23 24 f25 f27 29 f32 35 f38 43 46 f47 52 f56 f58 f00 05 f08 15 f20 25
751 d p|11.10 18 21 f25 27 f29 f30 f32 f33 f34 f36 38 f41 f44 f47 51 54 f55 00 f04 f06 f09 14 f17 24 f29 35''',M)
    o+=T('s9b','9 Millville - Philadelphia','''750 wk a|4.00 f05 10 f15 17 21 f24 26 31 f35 39 43 46 49 52 56 58 f00 01 f02 f04 06 f09 f11 15 18 25
704 wk a|>GL 5.15 18 22 25 28 32 34 37 38 f39 f41 43 f46 f48 53 56 05
754 mf a|4.55 f00 05 f11 14 f19 f23 26 32 f35 39 43 47 50 53 58 >YS f06 - 12 15 25
752 sm a|4.55 f00 05 f11 14 f19 f23 26 32 f35 39 43 47 50 53 58 00 03 04 f05 f07 09 f12 f15 19 22 30
706 mf a|>WY 6.01 03 06 08 10 12 13 15 17 21 24 35
708 wk a|>CL 5.50 f55 58 02 06 09 13 16 19 22 24 f26 28 30 33 f35 39 42 50
710 wk a|>GL 6.25 28 32 36 40 43 45 48 50 52 53 55 58 f00 04 07 15
756 wk a|6.05 f10 15 f21 24 f28 f32 34 39 f42 47 51 55 58 02 05 07 >YS 13 15 19 22 30
758 wk a|6.30 f34 40 - 46 - - f53 56 f00 02 05 08 11 14 18 - - 22 f23 - 26 29 - 35 38 45
760 wk a|7.10 f15 20 f26 29 f33 f37 f39 44 f48 53 56 f00 03 f06 11 f13 f15 f17 f18 f19 f21 f23 - 29 32 40
764 wk a|10.15 f20 26 f32 35 f39 f42 f44 48 f51 55 58 02 05 f08 13 f15 f17 19 f20 f22 24 27 f29 34 37 45
766 d p|1.00 f05 10 f16 20 f25 f28 31 39 f44 48 51 54 57 00 04 07 f09 11 f12 f14 17 20 22 27 30 40
768 wk p|2.30 f35 41 f47 50 f55 f58 00 05 f08 13 17 21 24 f27 33 f35 f38 40 f41 f43 45 f48 f50 54 57 05
308 wk p|4.40 45 53 f58 09 f24 f28 f31 45 f48 56 00 05 09 - 19 - - 24 - - 31 - - 40 43 50
776 d p|9.25 f30 35 f41 44 f48 f51 f53 f57 f00 04 07 f10 13 f16 20 f22 f24 f25 f26 f28 f30 f33 f35 39 42 50''',R(M))
    o+=T('s10a','10 Newfield - Atlantic City','''811 wk a|6.25 f31 f35 f38 f45 f49 02 f10 16 f20 f24 33 45
813 wk a|>MY 11.25 f33 f39 f43 - 53 05
815 wk p|5.25 f31 f37 f40 f47 f51 04 f12 f17 f21 f25 33 45''',A)+T('s10b','10 Atlantic City - Newfield','''810 wk a|4.55 08 f12 f16 f20 f25 33 f46 50 f57 00 f06 12
812 wk a|7.55 07 f11 f16 f20 f26 35
814 wk p|3.35 47 f51 f55 f59 f04 12 f25 29 f36 39 f45 51''',R(A))
    open(OUT+'p356_tables9_10.txt','w').write('''# Pennsylvania-Reading Seashore Lines, Official Guide, May 1948, page 356 (Brendan's images, 22 Dec 2026), the last page of the Pennsylvania's section: Table 9 (Philadelphia - Millville) and Table 10 (Philadelphia - Atlantic City by Newfield), April 25, 1948. EASTERN STANDARD TIME. No end date.
# "Will not run May 31": nothing about July 5; week-day service.
# Here the square = no checked baggage handled (in Tables 5 - 8 it means change cars). y daily except Saturday and Sunday; k Saturday only; the sign at 752 (barred p) = Saturday, Sunday and May 31 only.
# Table 10: passengers change cars at Newfield: the trains run Newfield - Atlantic City; the connections are 301 (811), 773 Monday to Friday and 771 Saturday (815), 756 (810), 308 (814).
# Connections of the branches (page 355): 709 (829, 853), 763 (827), 775 (831), 701 (851, 879), 715 (855, 885), 765 (881), 711 (883), 301 (877); 708 (828), 756 (852, 878), 750 (876), 308 (880).
# 765 and 707 are the same train as far as Glassboro, Monday to Friday and Saturday; 754 and 752 to Woodbury.
'''+'\n'.join(o))
