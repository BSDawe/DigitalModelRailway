import json,math,sys
from collections import defaultdict
V=json.load(open('viz_data.json'))['lines']; K={l['key']:l for l in V}; o=json.load(open('tools/out/track_scan.json'))
D=lambda p,q: math.hypot((p[0]-q[0])*math.cos(math.radians(p[1])),p[1]-q[1])*111195
G=defaultdict(list)
for l in V:
    if l.get('water'): continue
    for i,s in enumerate(l['stations']): G[s['gid']].append((l['key'],s['lon'],s['lat']))
g=[]
for r in o['back']:
    if not r['main']: continue
    for q in g:
        if abs(q[0]['lon']-r['lon'])<.02 and abs(q[0]['lat']-r['lat'])<.015: q.append(r); break
    else: g.append([r])
rows=[]
for q in g:
    best=None
    for r in q:
        l=K[r['key']]; S=[s for s in l['stations'] if isinstance(s.get('mile'),(int,float))]; c=r['chain']; L=r['length']
        A=[s for s in S if s['chain']<c-L-30]; B=[s for s in S if s['chain']>c+L+30]
        if not A or not B: continue
        # up to two stations each side
        for a,b in ((A[-1],B[0]),(A[-min(2,len(A))],B[min(1,len(B)-1)])):
            m=abs(b['mile']-a['mile']); t=(b['chain']-a['chain'])/1609.344
            if m<=0: continue
            w=t-m; wo=t-2*L/1609.344-m
            if best is None or m<best[0]: best=(round(m,1),round(w,2),round(wo,2),a['name'],b['name'],r['key'],2*L/1609.344)
    r=max(q,key=lambda r:r['length']); far=max((D((r['lon'],r['lat']),x[1:]) for x in G[r['gid']]),default=0)
    rows.append((r,best,far,q))
json.dump([[r,b,f,q] for r,b,f,q in rows],open('tools/out/spur.json','w'))
for name,test in (('SPUR WRONG (miles fit better without)',lambda b,L: b and abs(b[2])+.12<abs(b[1])),('SPUR RIGHT',lambda b,L: b and abs(b[1])+.12<abs(b[2])),('UNDECIDED',lambda b,L: not b or abs(abs(b[1])-abs(b[2]))<=.12)):
    R=[x for x in rows if test(x[1],x[0]['length'])]; print('##',name,len(R))
    if name=='SPUR RIGHT': 
        print('; '.join(f"{x[0]['station']} {x[0]['length']}" for x in sorted(R,key=lambda x:-x[0]['length']))); continue
    for r,b,f,q in sorted(R,key=lambda x:-x[0]['length']): print(f"{r['label'][:18]}|{r['station'][:28]} off{r['off']}|L{r['length']}|twin {round(f)}|{b[:3] if b else None}|calls {r['call']}/{r['trips']}|{r['lat']},{r['lon']}|{','.join(sorted({x['key'] for x in q})[:3])}")
