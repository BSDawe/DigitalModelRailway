"""Official Guide page 375, the Central R.R. of New Jersey, Table 1 westward: writes timetables_cnj/src/p375_table1w.txt. .24 = the same or the next hour; - = no call; -3 = three stations without a call; . = not on this part."""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prr_gen.li8 import T,R
W='Tue,Wed,Thu,Fri,Sat';Y='Tue,Wed,Thu,Fri';K='Sat';S='Mon,Sun';D='daily'
E_=R('0.0 New York (Liberty Street)|1.0 Jersey City|7.6 West 8th Street (Bayonne)|10.6 Elizabethport|12.5 Elizabeth|15.0 Roselle-Roselle Park|17.2 Cranford|19.5 Westfield|21.6 Fanwood-Scotch Plains|24.0 Plainfield|26.9 Dunellen|31.2 Bound Brook|35.6 Somerville|36.8 Raritan|40.3 North Branch|45.2 White House|49.0 Lebanon|51.4 Annandale|53.2 High Bridge|56.1 Glen Gardner|57.6 Hampton|61.0 Ludlow-Asbury|65.7 Bloomsbury|73.1 Phillipsburg|73.8 Easton|82.4 Freemansburg|85.3 Bethlehem|90.3 Allentown ar')
P_=R('90.3 Allentown lv|94.2 Catasauqua|96.3 Northampton|97.3 Siegfried|101.6 Treichler|104.2 Lockport|106.4 Walnutport (Slatington)|109.3 Lehigh Gap|109.9 Palmerton|112.8 Bowmanstown|113.8 Parryville|115.7 Weissport|116.5 Lehighton|119.6 Mauch Chunk|144.1 White Haven|157.1 Penobscot|171.0 Ashley|174.3 Wilkes-Barre|182.7 Pittston|192.8 Scranton')
A=lambda ex:f'12.10 .23 .34 {ex} 1.00 - .08 .14 .20 .29 .32 .39 .48 .55 2.01 .05 .12 .17 .23 .31 .44 .49 3.02 .10 .20'
B=lambda c:f'3.20 .32 -2 .52 - {c} 4.04 .09 .14 .21 .29 .39 .42 .48 .56 5.03 .10 .15 .39 .43'
C=lambda p:f'4.00 .13 - {p} f4.32 -4 f4.46 - f4.56 f5.03 -2 .15 -2 .27 -4 .54 .58 - 6.18 .28'
e=[('101',W,'a','2.00 .30 .54 3.01 .10 .23 .33 .44 .49 4.00 .10 .26 .43 .46 .52 5.04 .11 .19 .25 .32 .37 .43 .50 6.00 .10 .23 .33 .42'),
('193',W,'a','7.52 8.04 -2 .20 -4 .35 - .45 .52 -5 9.13 -4 .40 .44 - 10.03 .14'),
('251',K,'a','11.20 .32 -5 .58 - 12.09 .15 .23 .32 .35 .41 .50 .57 1.03 .07 .13 .18'),
('107',Y,'p',A('- .44 .50 .55')),('107-k',K,'p',A('.40 .44 - .55')),
('205',Y,'p',B('-')),('205-k',K,'p',B('4.00')),
('199',W,'p',C('-')),('199-s',S,'p',C('4.29')),
('207',Y,'p','4.10 .23 -7 .59 - 5.11 .20 .24 .32 .42 .50 .57 6.01 .09 .13'),
('209',W,'p','5.00 .13 -2 .33 .39 .45 .52 - 6.02 .08 .16 .23 .26 .38 .46 .52 .57 7.01 .07 .11'),
('2101','Mon','a','2.00 .30 .53 3.00 .09 .22 .32 .43 .48 .59 4.09 .25 .41 .45 .51 5.02 .09 .17 .24 .31 .36 .42 .50 6.00 .10 .23 .33 .42'),
('275',S,'a','3.00 .16 .35 .42 .48 .55 4.01 .09 .14 .22 .30 .38 .49 .52 .59 5.08 .15 .23 .29 .36 .42'),
('2193',S,'a','7.52 8.04 -2 .20 -4 .35 - .45 .52 -5 9.13 .18 -3 .41 .45 - 10.03 .14'),
('277',S,'p','2.00 .13 .24 .31 .35 .42 .47 .54 .59 3.05 .13 .20 .30 .33 .39 .47 .53 .58 4.02 .08 .12')]
p=[('301',D,'a','12.40 -12 1.38 -3 3.32 - 4.33'),
('101',W,'a','7.35 .45 .51 .54 8.01 f8.05 .10 f8.14 .19 .25 .28 .32 .40 .50'),
('107',W,'p','3.30 .39 .45 .49 .57 f4.02 .07 f4.11 .16 .24 .27 .31 .37 .45'),
('327',D,'p','6.47 - f6.57 -5 7.16 -3 .26 .33 8.13 - 9.01 .11 - .55'),
('2101','Mon','a','7.35 .45 .51 .54 8.01 f8.05 .10 f8.14 .19 .25 .28 .32 .40 .47'),
('143',S,'a','10.32 - .43 - .51 - .59 - 11.07 .13 -2 .19 .25')]
o='''# Central Railroad Company of New Jersey, Official Guide, May 1948, page 375 (Brendan's image, 23 Dec 2026; private repo scans/og1948_cnj/): Table 1, New York - Easton - Allentown - Mauch Chunk - Scranton, westward, April 25, 1948. EASTERN STANDARD TIME.
# HOLIDAYS: 'days celebrated as' Independence Day ... are holidays: Monday July 5 has the Sunday trains ('also runs holidays'), none that 'will not run holidays', and 2101, which runs on holidays only (the day of the week it replaces 101).
# New York is Liberty Street and Cortlandt Street: the railway's ferry to Jersey City. Beyond Allentown it is the Central Railroad of Pennsylvania (so printed; its Easton - Allentown stations too).
# 193, 199, 2193 run through to Reading and Harrisburg over the Reading (its Table 9: 193, 195 at 3.30 p.m. with 107's cars, 199). 199-327 and 2193-143: 327 and 143 are entered from Allentown.
# 301 and 327 come from Philadelphia (Reading Terminal 10.45 p.m., 4.40 p.m.) by the Reading's Bethlehem Branch, Bethlehem (Reading station) 12.18 a.m. / 6.33 p.m.: table c1wp. So the Philadelphia - Scranton sleeper goes by Allentown and Mauch Chunk.
# Signs: a, k Saturday only; n except Saturday; natural sign (207, the Hunterdon Hills Express) except Saturday and Sunday; x Sunday and holidays only; f on notice; y to leave passengers from Philadelphia, High Bridge and east; i, t, black dot (199) on notice
# week-days, regular on Sundays and holidays (entered f). Not entered, being connections by another train: q, o, u, h, c, black square (West 8th Street and Newark, change at Elizabeth, Elizabethport or Plainfield), b in 199's column at Glen Gardner and Hampton
# (change at High Bridge to 205, which waits there), 2193's Philadelphia 8.00 a.m. (change of station at Bethlehem).
# Readings: Mauch Chunk 8.50 in 101's column, 8.47 in 2101's, as printed.
'''.rstrip().split('\n')+['']
T('c1w','New York - Easton - Allentown',E_,e,o);T('c1wp','Philadelphia trains, Bethlehem - Allentown',R('0.0 Bethlehem (Reading Sta.)|5.0 Allentown ar'),[('301',D,'a','12.18 .40'),('327',D,'p','6.33 .47')],o)
T('c1ws','Allentown - Mauch Chunk - Scranton',P_,p,o)
open(os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'timetables_cnj','src','p375_table1w.txt'),'w').write('\n'.join(o)+'\n')
