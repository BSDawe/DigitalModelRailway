"""Official Guide page 379, the Central R.R. of New Jersey, Tables 3, 4, 6, 7, 8 (branches): writes timetables_cnj/src/p379_branches.txt. Notation as c375.py."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prr_gen.li8 import T,R
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'timetables_cnj','src')
V=dict(W='Tue,Wed,Thu,Fri,Sat',Y='Tue,Wed,Thu,Fri',K='Sat',S='Mon,Sun',D='daily',F='Fri',N='Tue,Wed,Thu')
def cols(s): return [(n,V[d],h,t) for n,d,h,t in (l.strip().split(' ',3) for l in s.strip().split('\n'))]
rv=lambda L:[(round(L[-1][0]-m,1),n) for m,n in L[::-1]]
B=R('39.1 Red Bank|40.9 Shrewsbury|42.4 Eatontown|49.1 Earle|51.8 Farmingdale|54.5 Maxim|59.0 Lakewood ar|59.0 Lakewood lv|62.3 South Lakewood|66.9 Lakehurst ar|66.9 Lakehurst lv|74.3 Toms River|75.2 Beachwood|78.4 Pinewald|80.4 Lanoka Harbor|82.6 Forked River|86.0 Waretown|89.0 Barnegat')
def flip(L): return [(m,n[:-2]+('lv' if n.endswith(' ar') else 'ar') if n.endswith((' ar',' lv')) else n) for m,n in rv(L)]
A=R('0.0 New York (Liberty Street)|1.0 Jersey City|10.6 Elizabethport|22.1 Perth Amboy|29.3 Matawan')
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 379 (Brendan's images, 23 Dec 2026): Tables 3 (Red Bank - Lakewood - Lakehurst - Barnegat), 4 (Newark - Kearny), 6 (Sound Shore Branch), 7 (South Branch, Somerville - Flemington), 8 (Matawan - Freehold), April 25, 1948. EASTERN STANDARD TIME.
# Lakehurst - Vineland - Bridgeton - Bowentown: freight service only. Monday July 5 is a holiday: the trains signed 'also runs holidays' (4251, 4268) run, those that 'will not run holidays' do not.
# Combined columns: the second number (4625, 4623, 4509, 4505, 4606, 4516, 4522) is the branch train, change at Red Bank (z, u): the main-line trains are in Table 13. 4251, 4227 and 4268 run through (4227 on Fridays only, July 2 to September 3; 4625 not on those Fridays).
# y: Public Service motor coach from Lakewood to Barnegat with 4509, 4505, 4522: left out. u, f: on notice.
# Table 6: 7309 and 7312 run through from and to Newark; New York and Elizabeth times of the others are connections. Table 7: change at Somerville; 2709 has two columns (Saturdays, other days) with the same times. Table 8: change at Matawan but 4927 and 4902, through (Table 13).
# Table 4: only the leaving times are printed (Broad Street, Ferry Street 2 and East Ferry Street 4 minutes later): the rest is estimated. Mondays to Fridays, not on holidays.
'''.rstrip().split('\n')+['']
T('c3s','Red Bank - Barnegat',A+B,cols('''4251 S a 7.15 .30 .46 8.03 .14 .26 -2 f8.43 .48 f8.53 9.03 .03 f9.09 .16 .22 .41 .44 .51 .56 10.02 .10 .19
4625 N p -5 5.25 - .32 f5.43 .48 f5.52 6.03 .03 f6.10 .16 .20 .35 .37 .43 f6.48 .53 .59 7.06
4227 F p 4.05 .17 .33 -2 5.09 - .21 f5.32 .39 f5.43 .52 .52 f5.59 6.05 .09 .24 .26 .32 f6.37 .42 .48 .55
4623 W p -5 4.55 - 5.03 f5.14 .19 f5.23 .34 .34 f5.41 .47 .51 6.06 .08 .14 f6.19 .24 .30 .37
4509 K p -5 12.39 - .46 f12.56 1.01 - .16 .16 f1.22 .28
4505 W a -5 8.55 9.01 .08 f9.18 .25 f9.29 .35 .45 f9.51 .57'''),o)
T('c3n','Barnegat - Red Bank',flip(B)+[(59.7,'Matawan'),(66.9,'Perth Amboy'),(78.4,'Elizabethport'),(88.0,'Jersey City'),(89.0,'New York (Liberty Street)')],cols('''4606 W a 5.02 .09 .15 f5.20 .25 .31 .33 .48 .52 f5.59 6.06 .06 f6.12 .17 f6.21 .31 f6.34 .40
4516 K a -8 10.17 - .29 .29 - .39 -2 .54 - 11.02
4522 W p -8 2.47 f2.55 3.05 .05 f3.11 .17 f3.21 .32 - .38
4268 S p 5.46 .53 6.01 .07 .12 .19 .22 .36 .40 f6.47 .55 .55 f7.01 .06 f7.12 -2 .28 -2 8.07 .24 .40'''),o)
K_=R('0.0 Newark (Broad Street)|0.6 Newark (Ferry Street)|1.3 Newark (East Ferry Street)|2.5 Newark Transfer|3.3 Kearny')
T('c4e','Newark - Kearny',K_,[(f'K{i}x',V['Y'],'a',f'{h}.{m:02d} ~{h}.{m+2:02d} ~{h}.{m+4:02d} ~{h}.{m+8:02d} ~{h}.{m+11:02d}') for i,(h,m) in enumerate(((5,29),(6,2),(6,30)),1)]+[('K4x',V['Y'],'a','6.58 ~7.00 ~7.02 ~7.06 ~7.09'),('K5x',V['Y'],'a','7.25 ~7.27 ~7.29 ~7.33 ~7.36')],o)
T('c4w','Kearny - Newark',rv(K_),[('K6x',V['Y'],'p','2.56 ~2.59 ~3.03 ~3.05 ~3.07'),('K7x',V['Y'],'p','3.50 ~3.53 ~3.57 ~3.59 ~4.01'),('K8x',V['Y'],'p','4.27 ~4.30 ~4.34 ~4.36 ~4.38')],o)
S6=[(5.6,'Newark (Broad Street)')]+R('10.6 Elizabethport|14.2 Grasselli|15.4 Warners|16.7 Carteret|17.2 Liebigs Lane|17.7 Chrome')
T('c6s','Elizabethport - Chrome',S6,cols('''7309 W p 2.10 .34 .44 .48 .53 f2.58 3.00
1205 Y p - 2.07 .17 .21 .26 - .36
1203 W a - 6.36 .55 .59 7.06 f7.16 .18
1201 W a - 5.26 .41 .46 .53 f5.58 6.00'''),o)
T('c6n','Chrome - Elizabethport',rv(S6),cols('''1200 W a 6.13 f6.14 .18 .24 .28 .40
1202 W a 7.37 f7.38 .42 .48 .53 8.04
1402 Y p 3.08 f3.09 .12 .17 .21 .33
7312 W p 4.00 f4.01 .05 .10 .16 .27 5.01'''),o)
S7=R('35.6 Somerville|38.2 Royce|41.0 Flagtown|43.3 Neshanic|47.5 Three Bridges|51.1 Flemington')
T('c7w','Somerville - Flemington',S7,cols('2709 W p 5.26 f5.32 .37 .42 .51 .58\n2705 K p 1.33 .39 .44 .49 .59 2.06'),o)
T('c7e','Flemington - Somerville',rv(S7),cols('2700 W a 5.42 .49 .59 6.04 f6.09 .20\n2706 K p 3.04 .11 .21 .26 f3.31 .40'),o)
S8=R('29.3 Matawan|30.9 Freneau|32.5 Morganville|34.6 Wickatunk|35.8 Bradevelt|37.3 Marlboro|41.4 Freehold')
T('c8s','Matawan - Freehold',S8,cols('4919 K p 5.31 .34 .38 f5.42 f5.45 .49 .58\n4927 Y p 5.28 .31 .35 f5.39 f5.42 .46 .55'),o)
T('c8n','Freehold - Matawan',rv(S8),cols('4902 W a 5.59 f6.07 f6.11 f6.14 f6.17 .21 .34'),o)
open(os.path.join(OUT,'p379_branches.txt'),'w').write('\n'.join(o)+'\n')
