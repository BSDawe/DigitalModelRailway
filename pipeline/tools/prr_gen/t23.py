import sys;sys.path.insert(0,'tools')
from prr_t22 import emit,R as R22,NAMES
B=[('BS','Philadelphia (Broad St.)',0),('SU','Philadelphia (Broad St. Suburban Station)',0),('TH','Philadelphia (30th St.)',0.9),('NP','North Philadelphia',5.5),('PN','North Penn',6.6),('FJ','Frankford Junction',8.7),('FR','Frankford',9.6),('BB','Bridesburg',10.3),('WI','Wissinoming',11.1),('TY','Tacony',12.2),('HJ','Holmesburg Junction',13.3),('TO','Torresdale',15.8),('AN','Andalusia',16.8),('CH','Cornwells Heights',17.9),('ED','Eddington',19.1),('CR','Croydon',20.8),('BR','Bristol',23.6),('EG','Edgely',25.7),('TU','Tullytown',26.9),('MO','Morrisville',31.9),('TR','Trenton',33.3)]
N='''254 ts 4.42a|BS 4.42 TH 4.46 NP 4.55 PN 4.57 FJ 5.02 FR 5.05 BB 5.08 WI 5.10 TY 5.12 HJ 5.15 TO f5.18 CH 5.21 CR 5.25 BR 5.30 TU f5.35 MO f5.41 TR 5.44
3854 ts 6.05a|SU 6.05 TH 6.08 NP 6.16 PN 6.18 FJ 6.21 FR 6.23 BB 6.25 WI 6.27 TY 6.29 HJ 6.31 TO 6.34 CH 6.37 ED 6.39 CR 6.41 BR 6.45 EG f6.48 TU 6.50 MO f6.56 TR 6.59
258 ts 7.20a|BS 7.20 TH 7.24 NP 7.34 PN 7.36 FJ 7.39 FR 7.42 BB 7.44 WI 7.47 TY 7.51 HJ 7.55 TO 7.58 AN 8.01 CH 8.04 ED f8.07 CR 8.10 BR 8.17 TU f8.22 TR 8.30
266 d 11.03a|SU 11.03 TH 11.08 NP 11.17 FJ 11.22 FR h11.25 BB f11.27 WI f11.29 TY f11.31 HJ f11.34 TO f11.37 AN f11.39 CH f11.41 ED h11.43 CR f11.45 BR 11.50 EG f11.53 TR 12.03
262 sat 12.19p|SU 12.19 TH 12.22 NP 12.31 FJ 12.36 FR 12.38 WI f12.41 TY 12.42 HJ f12.44 TO 12.47 AN f12.50 CH 12.53 ED 12.56 CR 12.59 BR 1.03 EG f1.06 TU f1.09 MO f1.15 TR 1.18
272 ts 2.04p|BS 2.04 TH 2.08 NP 2.16 FJ 2.23 FR 2.25 BB 2.28 WI 2.30 TY 2.32 HJ f2.35 TO 2.38 AN 2.40 CH 2.42 ED f2.44 CR 2.47 BR 2.51 EG 2.54 TU f2.56 TR 3.05
268 ts 3.25p|BS 3.25 TH 3.29 NP 3.37 PN 3.39 FJ 3.44 FR 3.47 BB 3.50 WI 3.52 TY 3.53 HJ 3.56 TO 3.59 AN 4.02 CH 4.05 ED 4.08 CR 4.11 BR 4.15 EG f4.18 TU 4.20 TR 4.28
286 sj 4.05p|SU 4.05 TH 4.08 NP 4.17 FJ 4.23 FR f4.25 BB f4.27 WI f4.29 TY 4.31 HJ f4.34 TO 4.37 CH 4.40 CR 4.43 BR 4.47 EG 4.50 TU 4.52 TR 4.59
270 ts 4.16p|BS 4.16 TH 4.20 NP 4.30 PN 4.33 FJ 4.37 FR 4.40 BB 4.44 WI 4.47 TY 4.50 HJ 4.53 TO 4.57 AN 5.00 CH 5.03 ED 5.06 CR 5.09 BR 5.13 EG 5.17 TU 5.20 MO 5.26 TR 5.30
3878 ts 5.15p|SU 5.15 TH 5.18 NP 5.27 FJ 5.32 FR 5.34 BB 5.36 TY f5.39 TO 5.44 AN 5.46 CH 5.48 ED 5.50 CR 5.53 BR 5.57 EG 6.00 TU f6.02 TR 6.11
276 sj 8.35p|BS 8.35 TH 8.39 NP 8.47 FJ 8.54 FR 8.56 BB 8.58 TY 9.02 TO 9.08 AN f9.10 CH f9.12 ED f9.15 CR f9.18 BR 9.22 EG f9.25 TU f9.28 TR 9.35
274 ts 8.40p|BS 8.40 TH 8.45 NP 8.59 FJ 9.05 FR 9.08 BB 9.11 TY 9.13 TO 9.19 AN f9.21 CH 9.23 ED f9.26 CR f9.29 BR 9.33 EG f9.37 TU f9.39 TR 9.45
252 d 10.45p|BS 10.45 TH 10.52 NP 11.01 FJ 11.06 FR 11.09 BB 11.12 WI f11.13 TY f11.15 HJ f11.18 TO f11.22 CH f11.26 CR 11.31 BR 11.35 EG f11.38 TU f11.40 TR 11.48'''
S='''3853 ts 5.15a|TR 5.15 MO f5.18 TU f5.24 EG 5.27 BR 5.32 CR 5.36 ED 5.39 CH 5.42 AN 5.44 TO 5.47 HJ 5.52 TY 5.54 WI 5.56 BB 5.58 FR 6.01 FJ 6.03 PN 6.08 NP 6.12 TH 6.21 BS 6.25
253 ts 6.08a|TR 6.08 MO 6.11 TU 6.17 EG 6.20 BR 6.25 CR 6.28 ED 6.32 CH 6.35 AN 6.38 TO 6.41 HJ 6.46 TY 6.48 WI 6.51 BB 6.53 FR 6.56 FJ 6.58 PN 7.02 NP 7.05 TH 7.15 BS 7.19
3857 tf 6.37a|TR 6.37 MO 6.40 TU f6.46 EG 6.48 BR 6.51 CR 6.55 ED f6.58 CH 7.00 AN 7.02 TO 7.05 HJ 7.09 WI 7.12 FR 7.15 FJ 7.17 NP 7.23 TH 7.32 SU 7.35
255 ts 7.13a|TR 7.13 TU f7.20 BR 7.25 CH 7.32 TO 7.36 NP 7.50 TH 8.00 BS 8.05
285 sj 8.43a|TR 8.43 BR 8.54 CR 8.58 CH 9.01 TO 9.05 NP 9.18 TH 9.26 SU 9.29
257 ts 8.42a|TR 8.42 TU f8.49 EG f8.51 BR 8.55 CR 8.59 CH 9.03 AN 9.06 TO 9.09 HJ f9.14 TY f9.16 FJ f9.20 NP 9.25 TH 9.33 BS 9.38
3859 ts 11.10a|TR 11.10 TU f11.18 EG f11.20 BR 11.23 CR 11.27 ED 11.30 CH 11.33 AN f11.35 TO 11.38 HJ f11.42 BB f11.47 FR f11.49 FJ f11.51 NP 11.56 TH 12.05 SU 12.08
261 ts 3.02p|TR 3.02 TU 3.09 EG 3.11 BR 3.17 CR 3.21 ED f3.24 CH 3.28 TO 3.33 HJ 3.38 TY 3.41 WI f3.43 BB 3.46 FR 3.49 FJ 3.51 PN 3.54 NP 3.58 TH 4.08 BS 4.12
263 ts 4.06p|TR 4.06 MO f4.09 BR 4.19 CR 4.23 ED 4.26 CH 4.29 TO 4.33 HJ 4.37 TY 4.39 WI f4.41 BB f4.43 FR f4.44 FJ 4.46 NP 4.54 TH 5.04 BS 5.08
287 sj 5.19p|TR 5.19 TU f5.26 EG 5.28 BR 5.31 CR 5.35 ED 5.37 CH 5.40 TO 5.43 TY f5.48 FR f5.52 NP 5.59 TH 6.07 SU 6.10
275 ts 8.37p|TR 8.37 BR 8.50 CR f8.54 TO f9.00 HJ f9.05 TY f9.07 WI f9.09 NP d9.21 TH d9.30 SU 9.33
289 sj 9.34p|TR 9.34 TU f9.41 BR 9.45 CR f9.49 CH f9.53 TO 9.57 HJ f10.02 TY f10.04 WI f10.06 BB f10.08 FJ f10.11 NP 10.16 TH 10.25 SU 10.28'''
H='''# Pennsylvania Railroad, Official Guide, May 1948, page 297 (Brendan's images, 22 Dec 2026): Table 23, New York Division, additional trains between Philadelphia and Trenton, and Table 24, Belvidere Branch, April 25, 1948. EASTERN STANDARD TIME.
# Table 23 prints every stop between Trenton and Philadelphia, more than Table 22: the trains in both take these rows. 3853, 3854, 3857, 3859, 3878 are only here.
'''
rs=[(k,n,33.3-m) for k,n,m in B[::-1]]; rs[-2],rs[-1]=rs[-1],rs[-2]
def T(rows): return [r if r[0]!='TR' else ('T1',)+r[1:] for r in rows]
def fx(s): return s.replace('TR ','T1 ')
o=emit('t023n','23 Philadelphia - Trenton',fx(N),T(B),False,{})[0]+emit('t023s','23 Trenton - Philadelphia',fx(S),T(rs),False,{})[0]
V=[('TC','Trenton (Clinton St.)',0),('WS','Warren Street',1.6),('WC','Washington Crossing',9.4),('LA','Lambertville',16.2),('SK','Stockton',19.3),('RR','Raven Rock',22.6),('BY','Byram',24.3),('FT','Frenchtown',31.5),('ML','Milford',35.0),('RV','Riegelsville',41.8),('PH','Phillipsburg',50.5),('BE','Belvidere',64.5),('MC','Manunka Chunk',67.7),('DE','Delaware',69.5),('PO','Portland',72.9),('WG','Water Gap',78.1),('SR','Stroudsburg',82.5),('CC','Cresco',95.5),('PS','Pocono Summit',103.5),('SC','Scranton',134.0)]
U='''2372 ts 4.16p|TC 4.16 WS 4.21 WC 4.32 LA 4.48 SK 4.55 RR f5.01 BY f5.06 FT 5.18 ML 5.25 RV f5.36 PH 5.50
586 sj 8.46a|TC 8.46 LA 9.15 SK f9.20 BY f9.27 FT 9.37 ML f9.43 PH 10.09 BE f10.33 DE f10.44 PO 10.48 WG 10.56 SR 11.05/11.26 CC 11.49 PS r12.08 SC 12.47'''
W='''2359 ts 5.19a|PH 5.19 ML 5.44 FT 5.52 BY 6.03 RR f6.06 SK 6.11 LA 6.17 WC 6.27 WS 6.39 TC 6.45
585 sj 2.00p|SC 2.00 PS r2.44 CC 2.56 SR 3.14/3.30 WG 3.38 PO 3.46 DE f3.50 BE 4.02 PH 4.25 ML 4.48 FT 4.55 BY f5.05 SK 5.13 LA 5.20 WS 5.43 TC 5.50'''
W=W.replace('PH 4.25 ML','PH 4.25 RV f4.39 ML')
H+='''# Table 24: only the trains of the branch itself (2372, 586, 2359, 585); the Washington, New York and Philadelphia rows above are connecting trains of Table 22. New Hope and Easton are across the river by bridge from Lambertville and Phillipsburg (no station of the P.R.R.).
# 585 / 586 run through to Scranton by the D.L.&W., on the map from its table as far as Manunka Chunk. r = stops on notice for passengers to or from points on the P.R.R.
'''
o+=emit('t024n','24 Trenton - Phillipsburg - Scranton',U,V,False,{})[0]+emit('t024s','24 Scranton - Phillipsburg - Trenton',W,[(k,n,134.0-m) for k,n,m in V[::-1]],False,{})[0]
open('timetables_prr/src/p297_tables23_24.txt','w').write(H+'\n'.join(o))
