import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
X.OPT|={'CV','WN'}
L=[('WN','Washington (Union Station)',-40.1),('CV','Baltimore (Calvert Station)',-1.3),('BA','Baltimore (Penna. Station)',0),('WO','Woodberry',2.3),('MW','Mt. Washington',5.0),('BH','Bare Hills',5.6),('LA','Lake',6.8),('RU','Ruxton',7.4),('RI','Riderwood',8.2),('LU','Lutherville',9.5),('TI','Timonium',10.7),('PD','Padonia',11.9),('TX','Texas',12.5),('CO','Cockeysville',13.9),('AS','Ashland',14.8),('PH','Phoenix',16.8),('SP','Sparks',18.6),('GL','Glencoe',19.5),('CB','Corbett',21.3),('MO','Monkton',22.0),('BM','Blue Mount',24.0),('WH','White Hall',25.5),('GR','Graystone',26.2),('PK','Parkton',27.8),('FR','Freeland',33.3),('NF','New Freedom',36.1),('SH','Shrewsbury',37.6),('GK','Glen Rock',40.8),('LR','Larue',43.3),('SM','Smyser',46.0),('YO','York',56.2),('EM','Emigsville',60.6),('MF','Mount Wolf',63.9),('YH','York Haven',67.4),('CL','Cly',68.8),('GO','Goldsboro',71.3),('NC','New Cumberland',80.1),('HA','Harrisburg',83.3)]
n='''513 d a|. . 3.45 - - - - 59 - 04 - - - f11 - - - - - f24 - f30 f34 44 f56 04 f08 13 f16 f23 57 f04 11 17 21 26 38 50
535 d a|. e6.00 07 f14 19 f20 25 27 29 33 36 f38 39 43 f45 50 54 f57 f01 04 f08 11 f13 17
571 d a|. . 8.03 >NF 9.05 >GK 14 >YO 39 >HA 25
521 sat p|. 12.25 29 f35 40 - f45 47 49 52 55 f57 59 02 f04 f08 12 14 f19 21 f25 29 31 35
47 d p|. . 1.17 >YO 2.47 >HA 30
505 xs p|. . 2.18 24 29 - f33 35 37 40 f43 f45 48 52 f54 f57 01 f04 f07 10 f15 20 f22 27 f40 47 f50 56 f01 f08 28 f47 52 58 01 06 18 30
529 tf p|. 3.28 32 f38 43 f44 f47 49 51 55 58 f00 02 05 f07 f11 f14 f17 f21 f24 f27 f31 f33 38
541 d p|. e4.25 34 f40 45 f46 f49 51 54 58 01 f03 05 09 f11 f15 19 22 26 29 f33 37 f39 43
59 d p|q4.30 . q15 >YO q6.45 >HA q25
543 ts p|. 5.35 39 f45 50 f52 - 57 59 02 f05 f09 11 12 f14 f17 f21 f23 f27 f29 f32 f36 f38 42
569 d p|. . 6.15 >YO 7.45 >HA 26
531 d p|. . 7.05 >YO 8.35 >HA 16
523 d p|. . 8.10 >YO 9.39 >HA 25
539 d p|. . 8.37 >NF y36 >YO 06 >HA 50
575 d p|. . 9.12 >YO 10.41 >HA 25
545 d p|. e10.15 20 f26 f31 - f37 f39 f40 f43 f46 f48 f49 f52 - f58 f02 f04 - f09 - f14 - 20
51 d p|. . 11.22 >YO 12.53 >HA 35'''
s='''538 d a|3.35 >YO 16 >BA 6.00
532 ts a|>PK 5.25 f27 30 f33 36 38 41 43 46 f49 52 55 f57 00 03 06 09 f11 f14 f17 f24 d31 35
504 d a|4.35 >YO 11 >BA 6.50
534 xs a|>PK 6.23 f26 29 32 35 38 41 43 46 49 52 55 f57 00 03 06 09 f11 f15 17 f23 d30 40
568 d a|5.20 >YO 57 >BA 7.40
58 d a|5.46 >YO 27 >BA d8.04 . 50
536 d a|>PK 7.30 f33 36 f39 42 f45 f48 50 f53 f56 59 02 f04 07 10 13 16 f18 f21 23 f29 d36 e40
574 d a|6.15 >YO 55 >BA 8.46
530 d a|7.05 >YO 42 >BA 9.23
502 d a|8.10 >YO 47 >GK 20 >NF 31 >PK 48 >GL f03 >CO 13 >LU f21 >RU f25 >BA 40
540 ts p|>PK 2.45 f47 f49 f52 55 57 00 02 05 f08 11 f14 f16 19 22 25 27 f29 f32 34 f40 d46 50
554 d p|2.00 z08 z19 z24 z27 z32 z38 43 - - z10 - 21 >BA 4.22
528 d p|>PK 6.04 f07 09 f12 15 17 21 24 27 30 33 36 f38 41 43 46 48 f50 f53 55 f00 d06 e10
562 d p|5.13 21 32 37 40 47 f54 02 - - 32 - 42 - f58 >CO s22 >BA 48
544 d p|6.14 >YO 52 >GK f22 >NF f32 >PK f48 >RU f21 >BA 35
518 d a|1.00 >GO f19 >YO 45 >GK f19 >NF f27 >PK 40 >BA 25'''
R=[(k,m,83.3-d) for k,m,d in L[::-1]];R=[(k,m+(' ar' if k in('WN','CV','BA') else ''),d) for k,m,d in R]
NM={'47':'The St. Louisan','59':'Liberty Limited','569':'The Red Arrow','531':'Spirit of St. Louis, The Jeffersonian','539':'The Clevelander, The Manhattan Limited, The American','575':'The Sunshine Special, Dominion Express','51':'The Statesman, The Pennsylvanian','538':'The Sunshine Special, The Clevelander, Manhattan Limited','504':'The American','568':'The Red Arrow','58':'Liberty Limited','530':'Spirit of St. Louis','554':'Gotham Limited'}
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 313 (Brendan's image, 22 Dec 2026): Table 90, Baltimore - Harrisburg (the Northern Central), April 25, 1948. EASTERN STANDARD TIME. Table 92 (Georgetown - Rehoboth): freight service only: nothing.
# Baltimore - Washington of the 500s, 47 and 51 is in Table 76; 58 and 59 (Liberty Limited, for Pittsburgh passengers only: q) are not there, so their Washington times are here. 513, 521, 535, 541 ...: the Washington times are connecting trains.
# Baltimore, Calvert Station: the locals start and end there, daily except Sunday (e at the time); on Sundays they start and end at Pennsylvania Station. Its miles are Claude's.
# q receives for Pittsburgh and beyond; y Saturday only (539); z Saturday only to discharge (554); s Sunday only; d to discharge; f on signal. 529, 532, 540, 543 do not run July 5.
# 540 prints the daily sign with "Will not run July 5" and the daily-except-Sunday sign at Calvert Station: entered Tue. - Sat.; Sunday to settle (532 has the daily-except-Sunday sign).
'''
X.D['tu']='Tue,Wed,Thu,Fri,Sat,Sun'
s=s.replace('540 ts','540 tu');H=H.replace('entered Tue. - Sat.; Sunday to settle (532 has the daily-except-Sunday sign).','entered daily but July 5, on Sundays to Pennsylvania Station.')
s=s.replace('f40 d46 50\n554','f40 d46 e50\n554')
o=emit('t090n','90 Baltimore - York - Harrisburg',P(n,[x[0] for x in L]),L,False,NM)[0]+emit('t090s','90 Harrisburg - York - Baltimore',P(s,[x[0] for x in R]),R,False,NM)[0]
open('timetables_prr/src/p313_table90.txt','w').write(H+'\n'.join(o))
