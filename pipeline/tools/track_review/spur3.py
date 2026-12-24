import json,math,numpy as np
V=json.load(open('viz_data.json'))['lines']; K={l['key']:l for l in V}; Z=json.load(open('tools/out/spur2.json')); KY=111195.
def at(l,C):
    R=np.array([p[:3] for p in l['route']],float); k=np.r_[True,np.diff(R[:,2])>.05]; R=R[k]; C=np.clip(C,R[0,2],R[-1,2]); return np.interp(C,R[:,2],R[:,0]),np.interp(C,R[:,2],R[:,1])
def ang(l,c):
    # retrace length, finely
    k=math.cos(math.radians(at(l,c)[1])); end=l['route'][-1][2]
    L=0; bad=0
    for m in range(5,20000,5):
        if c-m<0 or c+m>end: break
        a,b=at(l,c-m),at(l,c+m); d=math.hypot((a[0]-b[0])*k,a[1]-b[1])*KY
        if d<25: L=m; bad=0
        else:
            bad+=1
            if bad>12: break
    P=[at(l,x) for x in (c-L-160,c-L-20,c+L+20,c+L+160)]
    if c-L-160<0 or c+L+160>end: return L,None
    u=((P[1][0]-P[0][0])*k,P[1][1]-P[0][1]); w=((P[3][0]-P[2][0])*k,P[3][1]-P[2][1])
    n=math.hypot(*u)*math.hypot(*w); return L,round(math.degrees(math.acos(max(-1,min(1,(u[0]*w[0]+u[1]*w[1])/n))))) if n else None
out=[]
for cat in 'WUSR':
    for r,q in Z[cat]:
        for x in q:
            L,a=ang(K[x['key']],x['chain']); out.append(dict(x,cat=cat,L=L,ang=a))
json.dump(out,open('tools/out/spur3.json','w'))
def pr(t,f):
    X=[x for x in out if f(x)]; S={}
    for x in X: S.setdefault((x['station'],x['label']),[]).append(x)
    print('##',t,len(S)); print('; '.join(f"{k[0]}[{k[1][:4]}] {v[0]['cat']}{max(x['L'] for x in v)}m {sorted({x['ang'] for x in v if x['ang'] is not None})}" for k,v in S.items()))
pr('through, cut',lambda x:x['ang'] is not None and x['ang']<45 and x['cat'] in 'WUS')
pr('turning',lambda x:x['ang'] is not None and x['ang']>=45 and x['cat'] in 'WUS')
pr('right but through',lambda x:x['ang'] is not None and x['ang']<45 and x['cat']=='R')
pr('right turning',lambda x:x['ang'] is not None and x['ang']>=45 and x['cat']=='R')
pr('no ang',lambda x:x['ang'] is None)
