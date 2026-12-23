from t176 import mk,R,K,X,emit,P,T
OUT='timetables_prsl/src/'
HD='BS=Philadelphia (Broad St.)=-9.4;TH=Philadelphia (30th St.)=-8.5;NP=North Philadelphia=-3.9;FJ=Frankford Junction=-.7;MW=Philadelphia (Market Street Wharf)=0;FS=Camden (Federal Street)=1;BW=Broadway (Camden)=1.6;HA=Haddonfield=7.5;'
OCS='PE=Petersburg=57.5;PA=Palermo=60.5;O5=Ocean City (51st Street)=62.9;O3=Ocean City (34th Street)=64.7;O2=Ocean City (24th Street)=65.8;O1=Ocean City (14th Street)=66.8;O0=Ocean City (10th Street)=67.3;O4=Ocean City (4th Street)=67.9;OG=Ocean City (Gardens)=68.4'
M=mk(HD+'TU=Tuckahoe=54.3;WB=Woodbine Junction=58.4;DE=Dennisville=61.8;SD=South Dennis=63.1;GO=Goshen=66.3;CH=Cape May Court House=69.3;WH=Whitesboro=72.5;WJ=Wildwood Junction=73.5;WW=West Wildwood=76.3;WI=Wildwood=77.5;AA=Andrews Avenue (Wildwood)=78.1;WC=Wildwood Crest=78.8')
O=mk('TU=Tuckahoe=54.3;'+OCS)
OD=mk(HD+'TU=Tuckahoe=54.3;'+OCS)
C=mk('WJ=Wildwood Junction=73.5;RG=Rio Grande=74.8;ER=Erma (Bennett)=77.1;CB=Cape May Harbor=80.5;CM=Cape May=81.1')
if __name__=='__main__':
    X.D.update(sm='Sat,Sun',wk='Mon,Tue,Wed,Thu,Fri,Sat',fs='Fri,Sat');X.OPT|={'BS','TH','NP','FJ','MW','FS','BW'}
    o=T('s3a','3 Philadelphia - Wildwood Crest','''311 wk a|>MW 7.40 48 51 00 8.50 f58 >CH 9.12 - 21 b27 32 36 39
1055 sm a|8.25 29 39 45 >TU 9.48 >CH 10.09 - 18 24 28 32 35
325 sat a|>MW 11.45 53 56 >TU 12.54 b1.00 >CH 14 - 23 b29 34 38 41
331 wk p|>MW 4.10 18 21 >TU 5.17 f23 >CH 40 - 50 b55 00 04 07
1063 wk p|4.08 12 21 28 >TU 5.33 >CH 53 - 02 06 10 14 17
1065 wk p|5.10 14 24 30 >TU 6.35 f42 >CH 56 - 04 10 14 18 21
337 fs p|>MW 7.30 38 41 >TU 8.37 f44 >CH 58 - 08 14 18 22 25
305 sun a|>MW 6.50 58 01 >TU 7.58 f06 >CH 20 - 29 b35 40 44 47
317 sun a|>MW 9.00 07 10 >TU 10.06 f12 >CH 26 - 35 41 45 49 52''',M)
    o+=T('s3b','3 Philadelphia - Tuckahoe - Ocean City: the Ocean City part from Tuckahoe','''311 wk a|8.55 f00 f04 09 f13 16 20 23 27 30
1055 sm a|9.53 f58 f03 08 f12 15 18 21 25 28
325 sat p|12.59 f04 f08 13 f17 20 f24 27 31 34
331 wk p|5.22 f27 f31 36 f39 42 f46 49 53 56
1063 wk p|5.39 f44 f49 54 f58 01 04 07 09 14
1065 wk p|6.40 f45 f50 55 f59 02 05 08 12 15
337 fs p|8.42 f47 f52 57 f01 04 07 10 14 17
305 sun a|8.03 f08 f12 17 f21 24 28 31 35 38
317 sun a|10.11 - f21 26 f30 33 36 39 43 46''',O)
    o+=T('s3c','3 Philadelphia - Ocean City (No. 243)','243 mf p|>MW 3.10 18 21 >PA b4.23 28 f32 f34 f36 40 43 47',OD)
    o+=T('s3d','3 Wildwood Junction - Cape May: the Cape May part','''311 wk a|9.24 28 f32 - 39
1055 sat a|10.21 f25 - - 36
325 sat p|1.26 f29 f33 - 41
331 wk p|5.53 f57 f01 - 08
1063 wk p|6.05 f08 f12 - 20
1065 wk p|7.07 f10 - - 20
337 fs p|9.11 - - - 26
305 sun a|8.32 36 - - 47
317 sun a|10.38 - - - 53''',C)+T('s3e','3 Wildwood Junction - Cape May, No. 1055 on Sundays','1055 sun a|10.21 f25 - - 35',C)
    o+=T('s3f','3 Wildwood Crest - Philadelphia','''304 wk a|5.38 41 45 a48 57 - 03 >WB f17 26 >HA 7.16 25 28 35
1052 wk a|7.43 46 50 a54 02 - 10 >WB f24 35 >FJ f9.36 42 52 56
314 wk p|2.43 46 50 a52 02 - 10 >WB f24 36 >HA 4.26 35 38 45
1054 sun p|1.33 36 40 a43 52 - 00 >TU 25 >FJ 3.25 33 42 47
322 sun p|4.55 58 02 a05 15 - 23 >WB f37 49 >BW 6.46 49 00''',R(M))+T('s3g','3 Wildwood Crest - Philadelphia, No. 314 on Sundays','314 sun p|2.43 46 50 a52 02 - 10 >WB f24 36 >BW 4.35 38 45',R(M))
    o+=T('s3h','3 Ocean City - Tuckahoe: the Ocean City part','''304 sat a|5.46 49 53 f56 00 f03 07 f12 f16 21
1052 wk a|7.55 58 02 04 07 f10 14 f19 - 30
314 d p|2.56 59 03 06 10 f13 17 f22 f26 31
1054 sun p|1.45 48 52 54 57 f00 04 f09 f14 20
322 sun p|5.09 12 16 19 23 f26 30 f35 f39 44''',R(O))
    o+=T('s3i','3 Ocean City - Philadelphia (No. 242)','242 mf a|5.46 49 53 f56 00 f03 07 f12 f16 21 >BW 7.12 15 25',R(OD))
    o+=T('s3j','3 Cape May - Wildwood Junction: the Cape May part','''304 wk a|5.38 - f45 49 53
1052 wk a|7.43 - f50 f54 58
314 d p|2.43 - f50 54 58
1054 sun p|1.33 - - - 48
322 sun p|4.55 - - f06 10''',R(C))
    open(OUT+'p354_table3.txt','w').write('''# Pennsylvania-Reading Seashore Lines, Official Guide, May 1948, page 354 (Brendan's image, 22 Dec 2026): Table 3, Philadelphia - Ocean City, Wildwood and Cape May, April 25, 1948. EASTERN STANDARD TIME.
# "Schedules in effect April 25 to June 26, 1948, inclusive": used as the nearest. "Week-days, except May 31": Monday July 5 has the week-day service.
# Each train divides at Tuckahoe (Ocean City) and at Wildwood Junction (Cape May): the Wildwood part leaves first (same minute as the arrival) and is taken as the train; the Ocean City part follows 5 minutes later, the Cape May part 3 minutes later. Inward they join at the same places.
# 304 and 242 are printed with the same times Ocean City - Tuckahoe 6.21: one train there; Monday to Friday it is 242, which runs on to Philadelphia; so 304's Ocean City part is Saturday only here.
# Left out: 315 (last trip May 23), 301 and 308 on Sundays (May 31 only), signs y, z, i, x (connections at Haddonfield, stops until May 20 / 23: 331 at Haddonfield 4.30, 314 at Haddonfield on Sundays 4.26). In force by July: 243, 1063 (from May 21), 242, 1052 (May 24), 1055 (May 29 / 30), 1054, 317 (May 30), 1065, 337 (June 25).
# Days: 1055, Saturday and Sunday; 325 Saturday; 243, 242 daily except Saturday and Sunday; 337 Friday and Saturday. 301 / 308 by Millville: Table 8, page 355.
# Buses (not drawn): Ocean City - Strathmere - Sea Isle City - Townsend Inlet; Cape May Court House - Stone Harbor - Avalon.
# Miles as printed, by Clementon; one mile more by Haddonfield (those north of Tuckahoe are Claude's).
'''+'\n'.join(o))
