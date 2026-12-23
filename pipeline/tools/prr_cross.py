"""Compare the Pennsylvania's Table 13 (New York / Washington - Pittsburgh) with the division tables: same train, same station."""
import sys,re,glob,os
HERE=os.path.dirname(os.path.abspath(__file__));sys.path.insert(0,HERE);import prr_check as c
A={}
for f in ['p276_277_table13.txt','p314_table93w.txt','p315_table93e.txt','p319_table103w.txt','p320_tables103e_107.txt','p323_325_table133.txt']:
    for t in c.load(os.path.join(HERE,'..','timetables_prr','src',f)):
        for i,n in enumerate(t['cols']):
            for r in t['rows']:
                x=r['cells'][i]
                if isinstance(x,tuple):A.setdefault((n,re.sub(r' \(.*| (lv|ar)$','',r['st'])),{}).setdefault(f[:4],set()).add(c.hm(x[1]))
k=0
for (n,s),v in sorted(A.items()):
    if 'p276' in v and len(v)>1:
        k+=1
        for f,b in v.items():
            if f!='p276' and not b&v['p276']:print(n,s,v)
print(k,'compared')
