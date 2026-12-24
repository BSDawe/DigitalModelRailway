"""Stations of the Jersey Central's coast line (Table 13, page 380) and helpers for pages 380 - 382"""
import os,sys
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from prr_gen.li8 import T,R,ex
OUT=os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))),'timetables_cnj','src')
V=dict(W='Tue,Wed,Thu,Fri,Sat',Y='Tue,Wed,Thu,Fri',K='Sat',S='Mon,Sun',D='daily',M='Mon',U='Sun',F='Fri',H='Mon,Sat')
def cols(s): return [(n,V[d],h,t) for n,d,h,t in (l.strip().split(' ',3) for l in s.strip().split('\n'))]
C=R('10.6 Elizabethport|11.5 Elizabeth Avenue|12.4 Bayway|14.5 Tremley|15.9 West Carteret|17.9 Port Reading|19.0 Sewaren|20.2 Barber|22.1 Perth Amboy|24.1 South Amboy|25.8 Morgan (Laurence Harbor)|28.1 Cliffwood|29.3 Matawan|31.1 Hazlet|35.3 Middletown|39.1 Red Bank|41.5 Little Silver-Oceanport|44.0 Branchport|45.1 Long Branch|45.9 West End-West Long Branch|47.3 Elberon-Oakhurst|48.8 Deal|49.3 Allenhurst|50.1 North Asbury Park|50.8 Asbury Park-Ocean Grove|51.7 Bradley Beach|52.6 Avon-by-the-Sea|53.4 Belmar|55.5 Spring Lake|56.9 Sea Girt|57.6 Manasquan|59.6 Point Pleasant|60.7 Bay Head Junction')
NY=R('0.0 New York (Liberty Street)|1.0 Jersey City')+C
NW=R('4.4 Newark (Broad Street)|5.0 Newark (Ferry Street)|5.7 Newark (East Ferry Street)|7.4 Newark Airport')+C
KE=R('5.8 Kearny')+C
rv=lambda L:[(round(L[-1][0]-m,1),n) for m,n in L[::-1]]
# West 8th Street, Bayonne: printed in Table 14 (page 382) only
W8='West 8th Street (Bayonne)';S8W={'3305':'7.50','3307':'f11.23','4017':'2.33','3333':'f8.53','4051':'f9.03','4053':'11.43','3381':'f9.09','3316':'12.00','3330':'f9.18','3376':'f8.57','4050':'f4.10','4060':'f8.47','4070':'10.20'}
NYS=NY[:2]+[(7.6,W8)]+C;NYN=rv(NYS)
def south(s): return [(n,d,h,' '.join((l:=ex(t).split())[:2]+[S8W.get(n,'-')]+l[2:])) for n,d,h,t in cols(s)]
def north(s): return [(n,d,h,' '.join((l:=ex(t).split())[:33]+[S8W.get(n,'-')]+l[33:])) for n,d,h,t in cols(s)]
