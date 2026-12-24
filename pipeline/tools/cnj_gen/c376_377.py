"""Official Guide pages 376 (Table 1 eastward) and 377 (Table 2 westward), the Central R.R. of New Jersey: writes timetables_cnj/src/p376_table1e.txt and p377_table2w.txt. Notation as c375.py."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prr_gen.li8 import T,R
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'timetables_cnj','src')
W='Tue,Wed,Thu,Fri,Sat';Y='Tue,Wed,Thu,Fri';K='Sat';S='Mon,Sun';D='daily'
def cols(s,V): return [(n,V[d],h,t) for n,d,h,t in (l.strip().split(' ',3) for l in s.strip().split('\n'))]
V=dict(W=W,Y=Y,K=K,S=S,D=D,M='Mon',H='Mon,Sat',U='Sun')
P1=R('0.0 Scranton|10.1 Pittston|18.5 Wilkes-Barre|21.8 Ashley|35.7 Penobscot|48.7 White Haven|73.2 Mauch Chunk|76.3 Lehighton|77.1 Weissport|79.0 Parryville|80.0 Bowmanstown|82.9 Palmerton|83.5 Lehigh Gap|86.4 Walnutport (Slatington)|88.6 Lockport|91.2 Treichler|95.5 Siegfried|96.5 Northampton|98.6 Catasauqua|102.5 Allentown ar')
P2=R('102.5 Allentown lv|107.5 Bethlehem|110.4 Freemansburg|119.0 Easton|119.7 Phillipsburg|127.1 Bloomsbury|131.8 Ludlow-Asbury|135.2 Hampton|136.7 Glen Gardner|139.6 High Bridge|141.4 Annandale|143.8 Lebanon|147.6 White House|152.5 North Branch|156.0 Raritan|157.2 Somerville|161.6 Bound Brook|165.9 Dunellen|168.7 Plainfield|171.2 Fanwood-Scotch Plains|173.3 Westfield|175.6 Cranford|177.8 Roselle-Roselle Park|180.3 Elizabeth|182.2 Elizabethport|185.2 West 8th Street (Bayonne)|191.8 Jersey City|192.8 New York (Liberty Street)')
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 376 (Brendan's image, 23 Dec 2026; private repo scans/og1948_cnj/): Table 1, Scranton - Mauch Chunk - Allentown - Easton - New York, eastward, April 25, 1948. EASTERN STANDARD TIME.
# Monday July 5 is a holiday (days celebrated as such): the Sunday trains run, and 2106, on holidays only.
# 306 and 316 go to Philadelphia (Reading Terminal 6.45, 11.23 a.m.; Sunday 11.12) by the Reading's Bethlehem Branch: table c1ep. 192, 194, 2194 come from Harrisburg over the Reading (Harrisburg 7.05 a.m., 3.50 p.m.), 104 carries 190's cars (3.25 a.m.).
# Combined columns: 200-404, change at Raritan: 4.54 there is 404's, 200 itself leaves 5.03 (Table 2). 202-7700, 202-450, 202-416, change at Somerville: 202 has a column of its own; the others are in Table 2. 276-472, change at Raritan: 276 ends there,
# its arrival estimated (~7.28; 7.30 is 472's leaving time).
# Signs: k (250) Saturday only; natural sign (204, the Hunterdon Hills Express) except Saturday and Sunday; u, f on notice. Not entered: a, b, r, black dot (Newark and West 8th Street by another train), black square (local connections), z (106 to Philadelphia, Saturday, change of station at Bethlehem).
'''.rstrip().split('\n')+['']
T('c1es','Scranton - Mauch Chunk - Allentown',P1,cols('''306 D a 12.35 - 1.54 -3 3.40 -12 4.21
104 W a -6 6.05 .11 .14 .18 .21 .30 - .38 - .46 .54 .58 7.06 .15
316 D a 6.20 - 7.00 .08 - .50 8.27 .32 -3 .42 -5 f9.02 - .13
106 W a -6 11.10 .17 .20 .24 .27 .34 f11.36 .41 f11.44 .48 .55 12.01 .07 .15
2106 M a -6 11.10 .17 .20 .24 .27 .34 f11.36 .41 f11.44 .48 .55 12.01 .07 .15
144 S p -6 5.05 .10 -2 .16 .22 - .29 - .38 - .48 - .58''',V),o)
T('c1ep','Philadelphia trains, Allentown - Bethlehem',R('0.0 Allentown lv|5.0 Bethlehem (Reading Sta.)'),cols('306 D a 4.38 .51\n316 D a 9.13 .28',V),o)
T('c1e','Allentown - Easton - New York',P2,cols('''200 W a -7 3.55 .59 4.05 .09 .14 .21 .30 5.03
202 W a -7 5.35 .39 .46 .50 .55 6.01 .09 .16 .20 .29 - .42 -7 7.17 .29
250 K a -7 6.02 .06 .12 .17 .22 .29 .37 .43 .46 .56 7.03 .12 .19 .24 .30 - .38 -2 .57 8.10
204 Y a -7 6.14 .18 .24 .29 .34 .41 .49 .56 .59 7.09 .15 .22 -7 .52 8.04
104 W a 7.30 .44 - 8.11 .14 .25 .32 .38 .41 .48 .52 .57 9.03 .11 .18 .21 .29 .35 .41 - .49 .54 .59 10.06 .10 .17 .31 .43
192 D a 9.24 .40 - .59 10.02 -4 .28 -5 .48 .55 - 11.04 -4 .17 .21 - .35 .47
106 W p 12.30 .49 .54 1.19 .22 .32 .39 .44 .47 .53 .57 2.02 .08 .16 .21 .24 -2 .39 -4 .54 .58 - 3.13 .25
2106 M p 12.30 .49 .54 1.16 .20 .30 .37 .42 .45 .51 .55 2.00 .06 .14 .19 .23 -2 .39 -4 .54 .58 - 3.13 .25
194 W p 6.15 .33 - .55 .58 -4 7.24 -5 .45 .52 - 8.02 -4 .17 - .26 .36 .50
276 S a -7 6.50 .53 .59 7.03 .07 .13 .21 ~7.28
278 S p -7 6.15 .18 .24 .27 .31 .37 .45 .51 .54 7.03 .10 .15 - .22 .27 - .34 .38 .45 .56 8.08
2194 S p 6.13 .29 - .48 .51 -4 7.16 -5 .37 .44 - .54 -4 8.09 .13 - .28 .40''',V),o)
open(os.path.join(OUT,'p376_table1e.txt'),'w').write('\n'.join(o)+'\n')
L=R('0.0 New York (Liberty Street)|1.0 Jersey City|5.4 East 45th Street (Bayonne)|6.0 East 33d Street (Bayonne)|6.8 East 22d Street (Bayonne)|7.6 West 8th Street (Bayonne)|10.6 Elizabethport|12.5 Elizabeth|13.5 Elmora Avenue|14.2 Lorraine|15.0 Roselle-Roselle Park|16.0 Aldene|17.2 Cranford|18.3 Garwood|19.5 Westfield|21.6 Fanwood-Scotch Plains|22.8 Netherwood|24.0 Plainfield|25.1 Grant Avenue|25.8 Clinton Avenue|26.9 Dunellen|29.0 Middlesex|31.2 Bound Brook|33.9 Manville-Finderne|35.6 Somerville|36.8 Raritan')
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 377 (Brendan's image, 23 Dec 2026): Table 2, New York and Newark - Elizabeth - Plainfield - Somerville - Raritan, westward, April 25, 1948. EASTERN STANDARD TIME.
# Week-day trains do not run on holidays: Monday July 5 has the Sunday and holiday trains (443 is in both lists; 467 on Saturdays and holidays; 487 with the Sunday sign, not on holidays).
# Signs: h except Saturday and Sunday; k Saturday only; f on notice; c, a Saturday only and z except Saturday (107, 205: separate columns). Newark times with a black square, o, t, u or an open square are connections (change at Elizabethport, Plainfield, Elizabeth): left out.
# Trains of the Newark branch: 7651, 7601, 7503 run through from Newark; 713 and 721 start at Kearny (3.00, 4.33 p.m.; h).
# 107 is not repeated here (Table 1 has all its stops). 633 is the Reading's (its Table 1), left out; this page adds stops at Westfield 11.43 and Dunellen 11.57.
# Additional trains: New York 2.00 a.m. - Raritan 4.45 on holidays is 2101 (Table 1); Sundays and holidays 7.15 a.m. - Cranford 8.08 and 1.30 p.m. - Cranford 2.24: no numbers; the times between are estimated from 473, which takes the same time.
'''.rstrip().split('\n')+['']
r205='3.20 .32 -5 .52 -4 {} - 4.04 .09 - .14 -2 .21 .25 .29 .35 .39 .42'
T('c2w','New York - Raritan, week-days',L,cols('''443 D a 12.01 .13 -3 .23 .29 .33 -2 .38 - .43 .46 .50 .55 .58 1.01 .04 .06 .09 f1.12 .16 f1.21 .25 .28
413 Y a 1.15 .30 -5 2.02 -9 .35 -4 3.02 - .10 .13
101 W a 2.00 .30 .42 .44 .47 .54 3.01 .10 .15 f3.17 .23 f3.26 .33 .37 .44 .49 .53 4.00 .03 .06 .10 f4.15 .26 f4.32 .43 .46
401 W a 5.00 .12 - .24 .26 .32 .40 .45 -2 .50 .52 .56 .59 6.09 .14 .17 .23 .26 .28 .32 .35 .40 .50 7.00 .15
703 W a 5.25 .37 .50 .52 .55 .59 6.07 .11 .14 - .18 - .24 .28 .32 .37 - .42 .45 .47 .51
405 W a 6.00 .13 -3 .26 .34 .41 .45 .47 .50 .55 .59 7.03 .08 .13 .16 .20 .23 .25 .28 .32 .37 .50 .54 .58
407 W a 7.00 .12 -5 .29 -9 .43 -4 .53 - 8.03 .06
705 W a 7.05 .17 .30 .32 .35 .38 .45 .49 .52 - .56 - 8.01 .04 .08 .13 .16 .19 .22 .24 .27
707 W a 8.00 .13 - .25 - .29 .36 .40 .43 - .47 - .52 .55 .58 9.03 .06 .09 .12 .14 .17
409 W a 9.00 .14 -2 .23 .27 .34 .39 -2 .45 - .50 .54 .59 10.06 .09 .14 .17 .20 .24 .28 .32 f10.37 .44 .48
411 W a 10.15 .28 -3 .40 .47 .52 -2 .58 - 11.03 .06 .10 .15 .18 .24 .27 .30 .33 - .43 .50 .56 .59
451 K a 11.00 .14 -3 .26 - .36 -4 .44 - .49 -2 .57 -2 12.02 - .09 - .17 .20
251 K a 11.20 .32 -12 .58 - 12.05 .09 -2 .15 .19 .23 f12.28 .32 .35
709 W a 11.30 .43 -3 .56 12.03 .07 .10 - .16 - .21 .25 .29 .34 .37 .40 .43 .45 .49
455 K a 11.55 12.07 -5 .24 -2 .29 - .35 - .39 .44 .47 .50 -2 .56 .59 1.03 - .12 .15
457 K p 12.30 .42 -5 1.00 .03 - .08 - .13 .17 .21 .26 .29 .33 .36 .38 .41 .45 .49 - .57 2.01
711 W p 1.15 .27 -3 .38 .47 .52 .55 - .59 - 2.05 .09 .13 .18 .21 .26 .29 .31 .34
415 W p 2.00 .12 -3 .23 .30 .34 -2 .39 - .45 - .51 -2 3.00 -2 .06 - .12 .17 .21 .24
417 W p 2.40 .53 -3 3.04 .10 .14 -4 .22 - .28 - .36 .40 -2 .46 - .53 - 4.02 .06
715 W p 3.00 .13 -2 .25 .28 .34 .39 .42 .44 .47 - .53 .57 4.01 .06 .09 .12 .16 .19 .23
205 Y p '''+r205.format('-')+'''
205-k K p '''+r205.format('4.00')+'''
851 K p 3.20 .33 .48 .51 .54 .58 4.05 .11 .14 .17 .19 .23 .28
811 Y p 3.20 .33 .48 .51 .53 .57 4.09 .14 .17 .20 .22 .26 .31
717 Y p 3.35 .48 -4 4.07 .11 -2 .16 - .21 - .27 - .34 .37 .40 .42 .45
467 H p 3.50 4.02 -3 .13 .20 .24 .27 - .31 - .36 .40 .44 .49 .52 .55 .58 5.00 .03 .06 .10 - .17 .20
419 Y p 3.50 4.03 -3 .14 - .24 -4 .33 - .39 - .46 .49 .52 .54 .58 5.01 .04 .10 .15 .18
207 Y p 4.10 .23 -14 .55 .59 -4 5.11 - .20 .24
853 K p 4.10 .22 -3 .34 .40 .44 .47 .50 .52 - .57
815 Y p 4.10 .22 -3 .35 - .44 .47 - .53 - 5.01
817 Y p 4.15 .27 .41 .44 .47 .51 .58 5.03 .06 .09 .12 .15
719 Y p 4.15 .28 -12 5.00 .06
423 Y p 4.20 .33 -14 5.05 .09 .13 .16 .20 .23 .27 - .36 .40
469 K p 4.30 .43 -3 .54 5.01 .05 .08 - .12 - .18 .21 .25 .30 .33 .37 .40 .42 .45 .49 .53 - 6.02 .05
725 Y p 4.30 .43 -10 5.10 -3 .20 .24 .27 .30 .34
723 Y p 4.30 .44 -3 .58 - 5.08 .12 .15 .18 .22 .27 .31 .35 .40 .43 .46 .49 .52 .56
825 Y p 4.30 .45 .59 5.02 .04 .07 .15 .20 .24 .27 .29 .32
827 Y p 4.45 .58 -5 5.18 .22 - .26 - .31
427 Y p 4.45 .58 -12 5.26 .32 .35 .40 .43 .46 .49 - .56 6.01 .07 .10
209 W p 5.00 .13 -5 .33 -2 .39 - .45 .48 .52 -2 6.02 -2 .08 .11 .16 - .23 .26
829 Y p 5.07 .20 .32 .34 .36 .40 .47 .51 .54 .57 .59 6.03 .06
429 Y p 5.15 .27 -5 .46 -2 .51 - .56 6.00 .04 .09 .12 .16 .19 .22 .25 f6.29 .33 f6.38 .42 .45
727 Y p 5.30 .42 .50 .53 .55 .58 6.05 .09 .12 - .16 .19 .22 .25 .29 .34 .37 .40 .43 .45 .49
431 W p 6.00 .12 -3 .23 .30 .34 .37 - .41 - .47 - .53 - .59 7.03 -2 .09 .13 .17 f7.22 .27 .30
729 W p 6.30 .42 - .54 - .58 7.05 .09 .12 .14 .17 - .24 .28 .32 .37 .40 .48 .51 .54 .58
437 W p 7.35 .48 - .56 - 8.01 .07 .11 .14 - .18 - .22 .25 .28 .33 .36 .39 .42 .44 .46 f8.50 .54 f8.59 9.03 .06
731 W p 8.20 .33 .44 .46 .48 .51 .58 9.02 .05 - .09 - .14 - .20 -2 .28 .31 .34 .37
439 W p 9.00 .12 -3 .22 .29 .33 -2 .39 - .45 - .51 .56 .59 10.03 .06 .08 .11 - .17 - .25 .28
441 W p 10.00 .12 -3 .23 .30 .34 .37 - .41 - .47 .50 .54 .59 11.02 .07 .10 .13 .16 f11.20 .24 f11.29 .33 .36
701 W p 11.15 .28 -3 .40 .47 .53 .58 - 12.03 - .09 .13 .17 .22 .25 .33 .36 .39 .43''',V),o)
NW=R('0.0 Newark (Broad Street)|7.0 Elizabeth|8.0 Elmora Avenue|8.7 Lorraine|9.5 Roselle-Roselle Park|10.5 Aldene|11.7 Cranford|12.8 Garwood|14.0 Westfield|16.1 Fanwood-Scotch Plains|17.3 Netherwood|18.5 Plainfield|19.6 Grant Avenue|20.3 Clinton Avenue|21.4 Dunellen')
o.append('# Newark and Kearny through trains: no miles printed for Newark and Kearny: Newark - Elizabeth 7.0 and Kearny - Elizabethport 6.0 are guesses until the Newark table comes.')
T('c2wn','Newark - Dunellen through trains',NW,cols('''7651 K a 11.20 .39 -2 .43 - .48 - .53 .58 12.01 .04 .07 .09 .12
7601 W p 4.12 .29 -2 .35 - .41 .45 .49 .54 .58 5.02 .05 .07 .11
7503 W p 4.57 5.14 .17 - .21 - .26''',V),o)
T('c2wk','Kearny - Dunellen through trains',[(0.0,'Kearny')]+[(round(m-4.6,1),n) for m,n in L[6:21]],cols('''713 Y p 3.00 .12 .18 .21 .23 .25 .29 .32 .36 .40 .45 .48 .52 .55 .57 4.00
721 Y p 4.33 - .51 -4 5.00 .03 .07 .12 .16 .20 .23 .25 .29''',V),o)
T('c2ws','New York - Raritan, Sundays and holidays',L,cols('''275 S a 3.00 .16 .27 .29 .32 .35 .42 .48 .51 - .55 - 4.01 .05 .09 .14 .17 .22 .25 .27 .30 f4.34 .38 f4.43 .49 .52
473 S a 6.00 .12 .22 .25 .27 .30 .37 .41 .44 - .48 - .54 .57 7.01 .06 .09 .12 .15 .18 .21 - .28 .34 .39 .43
A715x S a 7.15 ~7.27 ~7.37 ~7.40 ~7.42 ~7.45 ~7.52 ~7.56 ~7.59 - ~8.03 - 8.08
477 S a 8.30 .43 -3 .53 9.00 .04 .07 - .11 - .16 - .21 .26 .29 .32 .35 .37 .40 f9.44 .48 f9.53 .57 10.00
479 S a 10.00 .13 -3 .24 .31 .36 -2 .42 - .48 - .53 -2 11.01 .04 .07 .10 - .17 f11.22 .26 .30
481 S a 11.15 .28 -3 .39 .45 .49 .52 - .56 - 12.01 .04 .07 .12 .15 .18 .21 .23 .26 .29 .33 .38 .42 .45
485 S p 12.30 .42 -3 .53 1.00 .04 .07 - .11 - .16 - .22 - .28 .31 .34 - .38 - .45 - .53 .56
A130x S p 1.30 ~1.42 ~1.52 ~1.55 ~1.57 ~2.00 ~2.07 ~2.11 ~2.14 - ~2.18 - 2.24
277 S p 2.00 .13 -3 .24 .31 .35 .38 - .42 - .47 .50 .54 .59 3.02 .05 .08 .10 .13 f3.16 .20 f3.25 .30 .33
777 S p 3.00 .12 -3 .22 .29 .33 .36 - .40 - .45 .48 .54 .59 4.02 .06 .09 .11 .15
487 U p 4.38 .52 -3 5.03 .10 .14 -2 .19 - .24 .27 .30 .35 .38 .42 .45 .47 .50 f5.53 .57 f6.02 .06 .10
489 S p 5.30 .42 -3 .54 6.01 .06 .09 - .13 - .18 .21 .25 .30 .33 .37 .41 .44 .47 f6.51 .56 f7.01 .05 .08
491 S p 6.50 7.02 -3 .13 .20 .24 .27 - .32 - .38 .42 .46 .51 .54 .57 8.00 .03 .06 f8.10 .14 f8.19 .23 .27
493 S p 8.00 .12 -3 .23 .30 .34 -2 .39 - .44 - .49 -2 .57 -2 9.02 f9.05 .09 f9.14 .18 .21
495 S p 8.37 .49 -3 9.00 .07 .11 .14 .16 .18 - .23 .26 .30 .35 .38 .41 .44 .47 .50 f9.54 .58 f10.03 .08 .11
763 S p 9.00 .12 -3 .23 .30 .34 .37 - .41 - .46 .49 .53 .58 10.01 .04 .07 .10 .14
497 S p 10.00 .12 -3 .23 .30 .35 .38 - .42 - .47 .50 .53 .58 11.01 .04 .07 .09 .12 f11.16 .20 f11.25 .29 .32
785 S p 11.15 .28 .39 .41 .43 .46 .53 .57 12.00 f12.02 .04 - .10 .13 .17 .22 .25 .28 .31 .34 .37''',V),o)
open(os.path.join(OUT,'p377_table2w.txt'),'w').write('\n'.join(o)+'\n')
