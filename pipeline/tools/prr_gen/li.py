"""The Long Island Rail Road's tables: each train's column is in parts (New York - Jamaica, Brooklyn - Jamaica, the line beyond), joined at Jamaica."""
import sys;sys.path.insert(0,'tools');sys.path.insert(0,'tools/prr_gen')
import prr_t22 as X
from prr_t22 import emit
from t75 import P
X.D.update(sm='Sun,Mon',mon='Mon')
def mk(s):
    out=[]
    for x in s.split(';'):
        k,n,d=x.split('=');out.append((k.strip(),n,float(d)))
    return out
R=lambda L:[(k,m,max(x[2] for x in L)-d) for k,m,d in L[::-1]]
K=lambda L:[x[0] for x in L]
def T(key,title,parts,txt):
    """parts: [(letter, name, rows)]; txt: 'no days|a times|p times|...' one section a part, '-' for none"""
    o=[]
    for i,(q,nm,L) in enumerate(parts):
        ls=[]
        for l in txt.strip().splitlines():
            h,*b=l.split('|');assert len(b)==len(parts),l
            if b[i].strip()=='-':continue
            ap,v=b[i].split(' ',1);ls.append(h+' '+ap+'|'+v)
        if ls:
            X.OPT-=set(K(L));o+=emit(key+q,title+': '+nm,P('\n'.join(ls),K(L)),L,False,{})[0]
    return o
def save(f,h,o): open('timetables_lirr/src/'+f,'w').write(h+'\n'.join(o))
HEAD='''# Long Island Rail Road (owned by the Pennsylvania), Official Guide, May 1948, %s (Brendan's image, 22 Dec 2026): %s.
# PRINTED IN DAYLIGHT SAVING TIME: one hour later than Eastern Standard Time. The build takes an hour off.
# "Holidays" are only February 23 and May 31: Monday July 5 has the weekday service.
# Each train's column is in parts: New York (Pennsylvania Station) - Jamaica, Brooklyn (Flatbush Avenue) - Jamaica, and the line beyond. Passengers of one of the two changed at Jamaica: which part is the through train is not printed.
'''
